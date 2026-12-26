---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Calculus 2
topic: "Infinite sequences & series"
drill: calc2-sequences-and-infinite-series
board-subject: MESL
tags:
  - calculus-2
  - infinite-sequences-and-series
  - reviewer
---

# Sequences and Infinite Series - Reviewer

> [!abstract] What this lesson asks for
> - Evaluate sequence limits using algebra, the Squeeze Theorem, and the Monotonic Sequence Theorem.
> - Classify numerical series as absolutely convergent, conditionally convergent, or divergent.
> - Find exact sums of geometric, telescoping, and differentiated power series.
> - Compute remainder bounds and the minimum term count $N$ for a given error tolerance.
> - Find the radius $R$ and full interval of convergence of a power series, including endpoint tests.
> - Build Taylor, Maclaurin, and binomial series to approximate values, resolve $0/0$ limits, and integrate non-elementary functions.

Full treatment, derivations, and all worked steps: [[Sequences and Infinite Series]].

## 1. Terms

- **Infinite sequence ${a_n}$:** a function on positive integers (or ${0,1,2,\dots}$); converges to $L$ if $\lim_{n\to\infty} a_n = L$, else diverges.
- **Squeeze Theorem:** if $b_n \le a_n \le c_n$ for $n \ge N_0$ and both outer sequences tend to $L$, then $a_n \to L$.
- **Monotonic Sequence Theorem:** every bounded, monotonic sequence converges to a finite limit.
- **Partial sum $S_N$:** $S_N = \sum_{n=1}^N a_n$; the series $\sum a_n$ converges to $S$ iff $\lim_{N\to\infty} S_N = S$ is finite.
- **Geometric series:** $\sum_{n=0}^\infty ar^n$; converges iff $|r|<1$.
- **Telescoping series:** partial sums collapse by pairwise interior cancellation after partial fractions.
- **Harmonic and $p$-series:** $\sum 1/n^p$ converges iff $p>1$; the harmonic series ($p=1$) diverges though $1/n \to 0$.
- **Absolute convergence:** $\sum |a_n|$ converges; implies convergence and preserves the sum under rearrangement.
- **Conditional convergence:** $\sum a_n$ converges while $\sum |a_n|$ diverges; rearrangement can alter its sum.
- **Power series, $R$, and interval of convergence:** $\sum c_n(x-c)^n$ converges absolutely on $|x-c|<R$; test $c \pm R$ separately.
- **Taylor / Maclaurin series:** derivative expansion about $x=a$ (Taylor) or $a=0$ (Maclaurin).
- **Lagrange remainder $R_n(x)$:** truncation error $f(x)-T_n(x)$ bounded via $|f^{(n+1)}(\xi)|$ for $\xi$ between $a$ and $x$.

![[c2-5-01.png|420]]
*(a) Squeeze Theorem trapping $\sin(n^2)/n$ between $\pm 1/n$. (b) Geometric partial sums ($r=1/2$) approaching $1$ versus divergent $H_N$.*

## 2. Formulas

All series variables, indices, and error bounds are dimensionless.

### Sequences and Benchmark Series

- Factorial: $n! = 1 \cdot 2 \cdots n$ ($n \ge 1$), $0! = 1$.
- Growth hierarchy ($n \to \infty$, $p,q > 0$, $c > 1$): $(\ln n)^p \ll n^q \ll c^n \ll n! \ll n^n$.
- Geometric sequence: $r^n \to 0$ if $|r|<1$, equals $1$ if $r=1$, diverges if $r \le -1$ or $r>1$.

$$\sum_{n=0}^{\infty} ar^n = \frac{a}{1-r} \quad (|r|<1), \qquad \sum_{n=1}^{\infty} \frac{1}{n^p} \text{ conv iff } p>1$$

### Convergence Tests and Remainders

- **$n$-th Term Test:** if $\lim_{n\to\infty} a_n \neq 0$ (or DNE), $\sum a_n$ diverges.
- **Integral Test** ($a_n=f(n)$ continuous, positive, decreasing on $[k,\infty)$): $\sum a_n$ and $\int_k^\infty f(x),dx$ share the same fate, with $\int_{N+1}^\infty f(x),dx \le R_N \le \int_N^\infty f(x),dx$.
- **Direct Comparison** ($0 \le a_n \le b_n$): $\sum b_n$ conv $\implies \sum a_n$ conv; $\sum a_n$ div $\implies \sum b_n$ div.
- **Limit Comparison** ($a_n, b_n > 0$): $L = \lim (a_n/b_n)$; if $0 < L < \infty$, both share the same fate.
- **Alternating Series Test** ($\sum (-1)^{n-1}b_n$, $b_n > 0$): converges if $b_{n+1} \le b_n$ eventually and $b_n \to 0$. Remainder:

$$|R_N| = |S - S_N| \le b_{N+1}$$

- **Ratio / Root Test:** $L = \lim |a_{n+1}/a_n|$ or $L = \lim \sqrt[n]{|a_n|}$; $L<1$ abs. conv, $L>1$ div, $L=1$ inconclusive.

![[c2-5-02.png|420]]
*(a) Right-endpoint rectangles beneath $y=1/x^2$ (Integral Test). (b) Remainder $R_N$ of $\sum 1/n^3$ bounded by $1/[2(N+1)^2]$ and $1/(2N^2)$.*

![[c2-5-03.png|420]]
*(a) Partial sums of $\sum(-1)^{n-1}/n$ oscillating around $\ln 2$. (b) Error decay for $\sum(-1)^{n-1}/n^4$ crossing $0.0005$ at $N=6$.*

### Power, Taylor, Maclaurin, and Binomial Series

- Power series $\sum c_n(x-c)^n$: $R = \lim |c_n/c_{n+1}| = 1/\lim \sqrt[n]{|c_n|}$ (when limits exist); test $c \pm R$ separately.

![[c2-5-04.png|420]]
*Radius $R=2$ about $c=3$ and interval $[1,5)$ for $\sum_{n=1}^\infty \frac{(x-3)^n}{n\cdot 2^n}$.*

$$f(x) = \sum_{n=0}^{\infty} \frac{f^{(n)}(a)}{n!}(x-a)^n, \qquad |R_n(x)| \le \frac{M}{(n+1)!}|x-a|^{n+1}$$

where $M = \max |f^{(n+1)}(\xi)|$ for $\xi$ between $a$ and $x$ (Maclaurin sets $a=0$).

- $\frac{1}{1-x} = \sum_{n=0}^\infty x^n$ ($|x|<1$)
- $e^x = \sum_{n=0}^\infty \frac{x^n}{n!}$ (all $x$)
- $\sin x = \sum_{n=0}^\infty \frac{(-1)^n x^{2n+1}}{(2n+1)!}$ (all $x$)
- $\cos x = \sum_{n=0}^\infty \frac{(-1)^n x^{2n}}{(2n)!}$ (all $x$)
- $\ln(1+x) = \sum_{n=1}^\infty \frac{(-1)^{n-1} x^n}{n}$ ($-1 < x \le 1$)
- $\arctan x = \sum_{n=0}^\infty \frac{(-1)^n x^{2n+1}}{2n+1}$ ($-1 \le x \le 1$)
- $(1+x)^k = 1 + kx + \frac{k(k-1)}{2!}x^2 + \frac{k(k-1)(k-2)}{3!}x^3 + \cdots$ ($|x|<1$, real $k$)

![[c2-5-05.png|420]]
*(a) Maclaurin polynomials converging globally to $\sin x$ ($R=\infty$). (b) $\ln(1+x)$ polynomials converging on $(-1,1]$ and diverging for $x>1$.*

## 3. Worked answers

All quantities are dimensionless.

**1. Geometric sum** $\sum_{n=2}^\infty \frac{3^{n-1}}{4^n}$: At $n=2$: $a = 3/16$, $r = 3/4$ ($|r|<1$). $S = \frac{3/16}{1-3/4} = \boxed{\dfrac{3}{4}}$.

**2. Telescoping sum** $\sum_{n=1}^\infty \frac{1}{n(n+2)}$: $\frac{1}{n(n+2)} = \frac{1}{2}\left(\frac{1}{n}-\frac{1}{n+2}\right)$. $S_N = \frac{1}{2}\left(1+\frac{1}{2}-\frac{1}{N+1}-\frac{1}{N+2}\right)$. $S = \lim_{N\to\infty} S_N = \boxed{\dfrac{3}{4}}$.

**3. Integral Test bound** for $S = \sum_{n=1}^\infty 1/n^3$ at $N=4$: $S_4 = 1 + \frac{1}{8} + \frac{1}{27} + \frac{1}{64} = \frac{2035}{1728} \approx 1.177662$. $\int_5^\infty x^{-3},dx = \frac{1}{50} = 0.02000$; $\int_4^\infty x^{-3},dx = \frac{1}{32} = 0.03125$. $\boxed{0.02000 \le R_4 \le 0.03125}$, $\boxed{1.19766 \le S \le 1.20891}$.

**4. Alternating error bound** for $\sum_{n=1}^\infty (-1)^{n-1}/n^4$, $|R_N| < 0.0005$: $b_{N+1} = \frac{1}{(N+1)^4} < \frac{1}{2000} \implies (N+1)^4 > 2000$. $6^4 = 1296 < 2000 < 2401 = 7^4 \implies \boxed{N=6}$. $S_6 = 1 - \frac{1}{16} + \frac{1}{81} - \frac{1}{256} + \frac{1}{625} - \frac{1}{1296} \approx \boxed{0.946768}$.

**5. Ratio Test** on $\sum_{n=1}^\infty \frac{(2n)!}{(n!)^2 \cdot 5^n}$: $L = \lim_{n\to\infty} \frac{(2n+2)(2n+1)}{5(n+1)^2} = \frac{4}{5} < 1$. Answer: $\boxed{\text{Converges absolutely}}$.

**6. Interval of convergence** for $\sum_{n=1}^\infty \frac{(x-3)^n}{n\cdot 2^n}$: $L = \frac{|x-3|}{2} < 1 \iff 1 < x < 5$ ($R=2$). $x=1$: $\sum (-1)^n/n$ converges by AST (included). $x=5$: $\sum 1/n$ diverges as harmonic (excluded). Answer: $\boxed{R=2}$, $\boxed{[1, 5)}$.

**7. Differentiated series** $\sum_{n=1}^\infty n(1/3)^n$: $\sum_{n=1}^\infty nx^n = \frac{x}{(1-x)^2}$ at $x=1/3$: $S = \frac{1/3}{(2/3)^2} = \boxed{\dfrac{3}{4}}$.

**8. Taylor bound** for $e^{0.5}$, $|R_n(0.5)| < 10^{-5}$ ($M=2$ on $[0,0.5]$): $n=5$: $\frac{2(0.5)^6}{6!} \approx 4.340\times 10^{-5} > 10^{-5}$. $n=6$: $\frac{2(0.5)^7}{7!} \approx 3.100\times 10^{-6} < 10^{-5}$. Answer: $\boxed{n=6}$, $T_6(0.5) \approx \boxed{1.64871962}$.

**9. Non-elementary integral** $\int_0^{0.5} e^{-x^2},dx$ (4 nonzero terms): $\left[x - \frac{x^3}{3} + \frac{x^5}{10} - \frac{x^7}{42}\right]_0^{0.5} = \boxed{\dfrac{4133}{8960} \approx 0.46127232}$. Error bound (5th term): $\frac{(1/2)^9}{9\cdot 4!} = \frac{1}{110592} \approx \boxed{9.042\times 10^{-6}}$.

## 4. Traps

1. **Assuming $a_n \to 0$ proves convergence.** Harmonic series $\sum 1/n$ diverges despite $a_n \to 0$.
2. **Reading Capote & Mandawe's `r < 1` literally.** Infinite geometric and arithmetic-geometric sums require $|r| < 1$.[^1]
3. **Confusing sequence and series convergence.** Sequence: $a_n \to L$ (any finite $L$). Series: $S_N \to S$ (forces $a_n \to 0$).
4. **Equating the Integral Test value with the series sum.** $\int_1^\infty x^{-2},dx = 1$, but $\sum n^{-2} = \pi^2/6 \approx 1.6449$.
5. **Reversing Direct Comparison.** $a_n \le b_n$ with $\sum b_n$ divergent proves nothing; $a_n \ge b_n$ with $\sum b_n$ convergent proves nothing.
6. **Using Ratio/Root Test on $p$-series or rational terms.** Always yields $L=1$ (inconclusive). Use LCT or Integral Test.
7. **Skipping $b_{n+1} \le b_n$ in AST.** Both monotonic decrease and $b_n \to 0$ are required.
8. **Solving $b_N < \varepsilon$ instead of $b_{N+1} < \varepsilon$.** Remainder is bounded by the first omitted term $b_{N+1}$.
9. **Rearranging a conditionally convergent series.** Only absolute convergence preserves the sum under reordering.
10. **Skipping endpoint checks.** Ratio and Root Tests never decide $x = c \pm R$.
11. **Forgetting to divide by $|k|$ in $(kx-b)^n$.** For $\sum (2x-6)^n/n$, $R = 1/2$, not $1$.
12. **Assuming endpoints survive differentiation.** Integration may gain endpoints; differentiation may lose them.
13. **Dropping $n!$ in Taylor coefficients.** The $x^n$ coefficient is $f^{(n)}(a)/n!$.
14. **Copying the misprinted $2/\pi$ prefactor on $\operatorname{erf}(a)$.** The true prefactor is $2/\sqrt{\pi}$.[^2]

[^1]: Capote & Mandawe (p. 266) prints `where ; r < 1`; negative ratios with $r \le -1$ diverge.

[^2]: Capote & Mandawe (p. 268) defines $\operatorname{erf}(a) = \frac{2}{\sqrt{\pi}}\int_0^a e^{-x^2},dx$ but prints $2/\pi$ on the right. At $a=0.5$, true value is $\approx 0.52050$, versus $0.29366$ with the misprint.
