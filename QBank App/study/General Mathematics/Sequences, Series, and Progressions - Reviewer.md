---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: General Mathematics
topic: "Sequences, series & progressions"
drill: gmath-sequences-series-and-progressions
board-subject: MESL
tags:
  - general-mathematics
  - sequences-series-and-progressions
  - reviewer
---

# Sequences, Series, and Progressions - Reviewer

> [!abstract] What this lesson asks for
> - Distinguish sequences, series, partial sums, absolute convergence, and the MESL conceptual wording for convergent vs. divergent series.
> - Identify named integer sequences: Fibonacci, square, triangular, and square pyramidal numbers.
> - Solve arithmetic progressions (AP): $n$th term, sum $S_n$, multiples in an interval, and inserting $k$ arithmetic means.
> - Solve finite and infinite geometric progressions (GP), $|r|<1$ convergence, inserting $k$ geometric means, and bouncing-ball paths.
> - Solve harmonic progressions (HP) via reciprocal APs, compute $HM$, and apply $GM^2=AM\cdot HM$ and $AM\ge GM\ge HM$.
> - Solve coupled AP-GP three-term systems using the symmetric setup $(m-d), m, (m+d)$.

Full treatment, derivations, and every worked step: [[Sequences, Series, and Progressions]].

## 1. Terms

- **Sequence (${a_n}$):** Ordered list $a_1,a_2,a_3,\dots$ indexed by positive integers $n=1,2,3,\dots$ under a definite rule.
- **Series and partial sum ($S_N$):** Indicated sum of a sequence; the $N$th partial sum is $S_N=\sum_{n=1}^{N} a_n$.
- **Convergence and divergence (calculus):** A sequence converges if $\lim_{n\to\infty} a_n=L$ is finite; a series converges to $S$ if $\lim_{N\to\infty} S_N=S$ is finite, otherwise it diverges.
- **Absolute convergence:** $\sum_{n=1}^{\infty} a_n$ converges absolutely when $\sum_{n=1}^{\infty} |a_n|$ converges.
- **MESL MCQ wording convention:** Older Philippine MESL reviewers define a *divergent series* as an increasing list (succeeding term greater than preceding term) and a *convergent series* as a decreasing list (succeeding term less than preceding term).[^1] Use that phrasing only on direct definition MCQs; use exact calculus tests on all calculations.
- **Arithmetic progression (AP):** Sequence with constant additive step, the common difference $d=a_{k+1}-a_k$.
- **Geometric progression (GP):** Sequence of nonzero terms with constant multiplicative factor, the common ratio $r=a_{k+1}/a_k$.
- **Harmonic progression (HP):** Sequence of nonzero terms whose reciprocals $1/h_1,1/h_2,\dots$ form an AP.
- **Means ($AM, GM, HM$):** Single term placed between $a$ and $b$ so the three numbers form an AP, GP, or HP, respectively.
- **Named sequences:**

| Sequence | Rule | First Six Terms |
| :---- | :---- | :---- |
| Square numbers | $a_n=n^2$ | $1,4,9,16,25,36$ |
| Triangular numbers | $T_n=\frac{n(n+1)}{2}$ | $1,3,6,10,15,21$ |
| Square pyramidal numbers | $P_n=\sum_{k=1}^{n} k^2=\frac{n(n+1)(2n+1)}{6}$ | $1,5,14,30,55,91$ |
| Fibonacci numbers | $F_n=F_{n-1}+F_{n-2},\ F_1=F_2=1$ | $1,1,2,3,5,8$ |

![[2-01-convergent-vs-divergent-series.png|420]]
*Factorial partial sums converging to $e-1$ (left) versus the harmonic series diverging despite decreasing terms (right).*

## 2. Formulas

Index variables $n,m,k$ are positive integers. Quantities are dimensionless unless a physical length unit is attached (as in bouncing-ball height $H$).

### Arithmetic progression (AP)

$$a_n=a_1+(n-1)d=a_m+(n-m)d, \qquad d=\frac{a_n-a_m}{n-m}$$

$$S_n=\frac{n}{2}(a_1+a_n)=\frac{n}{2}\left[2a_1+(n-1)d\right]$$

- Three consecutive AP terms: $2a_2=a_1+a_3$; with a known sum of three terms, use $(m-d),m,(m+d)$ so $3m=\text{sum}$.
- Arithmetic mean: $AM=\frac{a+b}{2}$. Inserting $k$ AMs between $a$ and $b$: $n=k+2$ terms, $d=\frac{b-a}{k+1}$.
- Multiples of $k$ from $a_1$ to $a_n$: $n=\frac{a_n-a_1}{k}+1$.

![[2-02-ap-vs-gp-growth.png|420]]
*Linear step growth of an AP ($+d$ per step) versus exponential growth of a GP ($\times r$ per step), with the arithmetic mean midpoint. Capote & Mandawe, pp. 11-13.*

### Geometric progression (GP) and infinite series

$$a_n=a_1 r^{n-1}=a_m r^{n-m}, \qquad r^{n-m}=\frac{a_n}{a_m}$$

$$S_n=\frac{a_1(1-r^n)}{1-r}=\frac{a_1(r^n-1)}{r-1}=\frac{a_1-r a_n}{1-r}\quad (r\neq 1), \qquad S_n=na_1\quad (r=1)$$

$$S_{\infty}=\frac{a_1}{1-r}\quad (|r|<1), \qquad D_{\text{total}}=H+2\left(\frac{rH}{1-r}\right)=H\left(\frac{1+r}{1-r}\right)$$

where $H$ is initial drop height and $r\in(0,1)$ is the rebound fraction.[^2]

- Geometric mean ($a,b>0$): $GM=\sqrt{ab}$; with a known product of three GP terms, use $m/r,m,mr$.
- Inserting $k$ GMs between $a$ and $b$: $n=k+2$ terms, $r=(b/a)^{1/(k+1)}$.
- Factorial infinite series ($n\ge 1$): $\sum_{n=1}^{\infty}\frac{1}{n!}=e-1\approx 1.7183$.

![[2-03-bouncing-ball-infinite-gp.png|420]]
*Bouncing-ball trajectory for $H=20\text{ m}$ and $r=3/5$, showing the single initial drop ($20\text{ m}$) plus doubled rebound strokes ($60\text{ m}$).*

### Harmonic progression (HP) and mean relations

$$h_n=\frac{1}{a_n}\quad ({a_n}\text{ is an AP},\ a_n\neq 0), \qquad HM=\frac{2ab}{a+b}, \qquad HM_n=\frac{n}{\sum_{i=1}^{n}(1/x_i)}$$

$$GM^2=AM\cdot HM, \qquad AM\ge GM\ge HM\quad (a,b>0,\text{ equality iff }a=b)$$

![[2-04-hp-reciprocals-and-means.png|420]]
*Reciprocal mapping between an HP and its underlying AP (left) and the $AM\ge GM\ge HM$ ordering for positive numbers (right). Capote & Mandawe, p. 14.*

## 3. Worked answers

**1. Factorial infinite series from $n=1$.** Evaluate $\sum_{n=1}^{\infty}\frac{1}{n!}$ and check against $S_6$.

- $e=\sum_{n=0}^{\infty}\frac{1}{n!}=\frac{1}{0!}+\sum_{n=1}^{\infty}\frac{1}{n!}=1+\sum_{n=1}^{\infty}\frac{1}{n!}$
- $\sum_{n=1}^{\infty}\frac{1}{n!}=e-1\approx 1.7183$
- Check: $S_6=1+\frac{1}{2}+\frac{1}{6}+\frac{1}{24}+\frac{1}{120}+\frac{1}{720}=\frac{1237}{720}\approx 1.7181$ (within $0.0002$ of $e-1$)
- Answer: $\boxed{e-1\approx 1.7183}$

**2. AP term and sum from two terms.** Given $a_5=17$ and $a_{12}=52$, find $a_{20}$ and $S_{20}$.

- $d=\frac{a_{12}-a_5}{12-5}=\frac{52-17}{7}=5$
- $a_1=a_5-4d=17-4(5)=-3$
- $a_{20}=a_{12}+(20-12)d=52+8(5)=92$
- $S_{20}=\frac{20}{2}(a_1+a_{20})=10(-3+92)=890$
- Answer: $\boxed{a_{20}=92,\ S_{20}=890}$

**3. Multiples of 7 strictly between 100 and 300.** Find their sum.

- First multiple $>100$: $\lceil 100/7\rceil=15\implies a_1=15(7)=105$
- Last multiple $<300$: $\lfloor 300/7\rfloor=42\implies a_n=42(7)=294$
- $n=\frac{294-105}{7}+1=27+1=28$
- $S_{28}=\frac{28}{2}(105+294)=14(399)=5586$
- Answer: $\boxed{5586}$

**4. Arithmetic mean and inserting 4 means.** (a) AM of $2$ and $6$. (b) Insert $4$ AMs between $3$ and $23$.

- (a) $AM=\frac{2+6}{2}=4$
- (b) $n=4+2=6$, $d=\frac{23-3}{4+1}=4$
- Successive means: $3+4=7,\ 11,\ 15,\ 19$
- Answer: $\boxed{\text{(a) }4;\ \text{(b) }7,11,15,19}$

**5. Finite GP and geometric means.** (a) GM of $2$ and $8$. (b) GP with $a_2=6$, $a_5=162$: find $r,a_1,S_6$. (c) Insert $3$ positive GMs between $4$ and $324$.

- (a) $GM=\sqrt{(2)(8)}=4$
- (b) $r^{5-2}=r^3=\frac{162}{6}=27\implies r=3$; $a_1=\frac{6}{3}=2$
- $S_6=\frac{2(3^6-1)}{3-1}=729-1=728$
- (c) $n=3+2=5$, $r^4=\frac{324}{4}=81\implies r=3$ (positive)
- Means: $4(3)=12,\ 12(3)=36,\ 36(3)=108$
- Answer: $\boxed{\text{(a) }4;\ \text{(b) }r=3,\ a_1=2,\ S_6=728;\ \text{(c) }12,36,108}$

**6. Infinite GP bouncing ball.** Dropped from $H=20\text{ m}$ with rebound fraction $r=3/5$; find total vertical distance.

- $h_1=rH=\left(\frac{3}{5}\right)(20\text{ m})=12\text{ m}$
- $S_{\text{up}}=\frac{h_1}{1-r}=\frac{12\text{ m}}{1-3/5}=30\text{ m}$
- $D_{\text{total}}=H+2S_{\text{up}}=20\text{ m}+2(30\text{ m})=80\text{ m}$
- Answer: $\boxed{80\text{ m}}$

**7. Harmonic progression terms.** (a) 30th term of $\frac{1}{2},\frac{1}{4},\frac{1}{6},\dots$. (b) HP with $h_2=\frac{1}{5}$ and $h_5=\frac{1}{14}$: find $h_8$.

- (a) Reciprocal AP: $2,4,6,\dots$ ($a_1=2,\ d=2$); $a_{30}=2+29(2)=60\implies h_{30}=\frac{1}{60}$
- (b) Reciprocal AP: $a_2=5,\ a_5=14$; $d=\frac{14-5}{5-2}=3$
- $a_8=14+(8-5)(3)=23\implies h_8=\frac{1}{23}$
- Answer: $\boxed{\text{(a) }\frac{1}{60};\ \text{(b) }\frac{1}{23}}$

**8. Coupled AP-GP system and mean check.** (a) Three numbers in AP sum to $24$; adding $1,4,13$ forms a GP. Find the numbers. (b) Verify $AM,GM,HM$ for $a=4,\ b=16$.

- (a) Symmetric AP $(m-d),m,(m+d)$: $3m=24\implies m=8$; GP terms $(9-d),12,(21+d)$
- $12^2=(9-d)(21+d)\implies d^2+12d-45=0\implies (d-3)(d+15)=0\implies d=3$ or $d=-15$
- $d=3\implies 5,8,11$ (GP $6,12,24$); $d=-15\implies 23,8,-7$ (GP $24,12,6$)
- (b) $AM=\frac{4+16}{2}=10$, $GM=\sqrt{4\times 16}=8$, $HM=\frac{2(4)(16)}{4+16}=6.4$; $AM\cdot HM=64=GM^2$
- Answer: $\boxed{\text{(a) }5,8,11\text{ (or }23,8,-7\text{)};\ \text{(b) }AM=10,\ GM=8,\ HM=6.4}$

## 4. Traps

- **Infinite GP requires $|r|<1$, not $r<1$.** Capote & Mandawe p. 14 prints "$r<1$", which admits $r=-2$ even though $\sum a_1(-2)^{n-1}$ diverges. Always require $-1<r<1$.
- **Convergent/divergent wording split.** On conceptual MESL definition MCQs, "succeeding term greater than preceding term" keys to *divergent series* and "lesser than" keys to *convergent series*. In calculations, decreasing terms do not guarantee convergence ($\sum 1/n$ diverges).
- **Factorial series from $1/1!$ equals $e-1$.** Because $e=\frac{1}{0!}+\frac{1}{1!}+\frac{1}{2!}+\dots$ includes $1/0!=1$, omitting $n=0$ leaves $e-1\approx 1.7183$, never $e$.
- **Doubling the first drop on a bouncing ball.** The initial drop $H$ occurs once; only rebounds travel up and down. Using $2H/(1-r)$ overcounts by $H$.
- **Off-by-one when inserting $k$ means.** Inserting $k$ means between $a$ and $b$ creates $n=k+2$ terms and $k+1$ intervals: divide $(b-a)$ by $(k+1)$ for AP, or take the $(k+1)$th root of $(b/a)$ for GP.
- **Off-by-one when counting multiples.** Count with $n=(a_n-a_1)/d+1$, and check strict *"between"* vs. inclusive *"from ... to"* when an endpoint is divisible by $d$.
- **Forgetting to invert back in HP.** Solving the reciprocal AP yields $a_n=1/h_n$; take $h_n=1/a_n$ at the final step.
- **Summing an HP as $1/S_{\text{AP}}$.** The sum of reciprocals is not the reciprocal of the sum; HP has no closed-form elementary sum formula.
- **Even-root sign ambiguity in GP.** Equations like $r^4=81$ give $r=\pm 3$; check whether the problem specifies positive terms or allows alternating signs.
- **Percentage growth and salary-level indexing.** Starting at level $1$ ($L_1$) with rate $p$ per step gives level $n$ as $L_1(1+p)^{n-1}$, not $L_1(1+p)^n$.
- **Pyramidal vs. square numbers.** $1,4,9,16,\dots$ are square numbers; their cumulative sums $1,5,14,30,55,\dots$ are square pyramidal numbers.
- **Harmonic mean is not the midpoint.** For $4$ and $16$, $HM=6.4<GM=8<AM=10$.

[^1]: Philippine MESL conceptual MCQs define "divergent series" as succeeding term $>$ preceding term and "convergent series" as succeeding term $<$ preceding term. Rigorous calculus defines series convergence by whether $\lim_{N\to\infty} S_N$ is finite.

[^2]: Capote & Mandawe p. 14 states "when $r<1$ and $n=\infty$; $r^n=0$." Exact convergence requires $|r|<1$ ($-1<r<1$).
