---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Engineering Data Analysis
topic: "Probability & statistics"
drill: eda-probability-and-statistics
board-subject: MESL
tags:
  - engineering-data-analysis
  - probability-and-statistics
  - reviewer
---

# Probability & statistics - Reviewer

> [!abstract] What this lesson asks for
> - Choose between FCP, permutations, combinations, and 3-set Venn inclusion-exclusion.
> - Apply probability axioms, complements ("at least one"), addition rules, and odds conversion.
> - Solve conditional probability, without-replacement draws, Total Probability, and Bayes' theorem.
> - Compute expected value, Binomial probabilities, and Poisson rare-defect approximations.
> - Standardize Normal variables with $Z$-scores and read tail or interval areas.
> - Compute central tendency, RMS, population vs. sample variance/SD, CV, and Pearson $r$.

Full treatment, derivations, and every worked step: [[Probability & statistics]].

## 1. Terms

- **Sample space ($S$) and event ($E$):** $S$ holds all outcomes; $E$ is a subset of $S$.
- **Permutation vs. combination:** Permutations count order; combinations ignore order.
- **Mutually exclusive events:** Zero overlap ($A \cap B = \emptyset$); cannot occur together.
- **Independent events:** $P(B \mid A) = P(B)$. Nonzero mutually exclusive events are never independent.
- **Odds ($a:b$):** Ratio of favorable ($a$) to unfavorable ($b$) outcomes, not to total ($a+b$).
- **Random variable ($X$):** Maps outcomes to real numbers. Discrete $X$ uses PMF $p(x)$; continuous $X$ uses PDF $f(x)$ with $P(X=c)=0$.
- **Expected value ($\mu = E[X]$):** Probability-weighted long-run mean payout or cost.
- **Parameter vs. statistic:** Parameters ($\mu,\sigma$) describe a population; statistics ($\bar{x},s$) describe a sample.
- **Measurement scales:** Nominal (labels), ordinal (ranks), interval (arbitrary zero, $^{\circ}\text{C}$), ratio (true zero, Kelvin or length).
- **Mean, median, mode:** Mean balances values (outlier-sensitive); median splits sorted data (resistant); mode is most frequent.
- **Standard deviation ($\sigma,s$) and CV:** Spread in original units; CV expresses spread as a percentage of the mean.
- **Pearson correlation ($r$):** Strength and direction of a linear relation on $[-1,+1]$.

![[eda-01-counting-decision-tree.webp|420]]
*Counting decision tree and 3-set Venn region counts. Walpole Ch. 2; Day 4 Lec #39.*

## 2. Formulas

### Counting and sets

- FCP: $N=n_1 n_2\cdots n_k$; non-empty subsets ("at least one"): $2^n-1$
- Permutations: $P(n,r)=\frac{n!}{(n-r)!}$; repeated: $\frac{n!}{n_1!,n_2!\cdots n_k!}$; circular: $(n-1)!$; necklace ($n\ge 3$): $\frac{(n-1)!}{2}$
- Combination: $C(n,r)=\binom{n}{r}=\frac{n!}{r!(n-r)!}$
- Inclusion-exclusion: $|A\cup B|=|A|+|B|-|A\cap B|$; $|A\cup B\cup C|=\sum|A|-\sum|A\cap B|+|A\cap B\cap C|$

### Probability rules and Bayes' theorem

$$P(E)=\frac{n(E)}{n(S)}, \quad P(E)=1-P(E'), \quad P(A\cup B)=P(A)+P(B)-P(A\cap B)$$

$$P(B\mid A)=\frac{P(A\cap B)}{P(A)}, \quad P(A)=\sum_i P(B_i)P(A\mid B_i), \quad P(B_j\mid A)=\frac{P(B_j)P(A\mid B_j)}{P(A)}$$

- Odds in favor $a:b$ or against $b:a$: $P(E)=\frac{a}{a+b}$, $P(E')=\frac{b}{a+b}$.
- Birthday problem ($k$ distinct): $P=\frac{P(365,k)}{365^k}$.

![[eda-02-probability-events-and-dice.webp|420]]
*Mutually exclusive vs. overlapping events and two-dice sum matrix. Capote & Mandawe pp. 305-307; Day 5 Lec #3.*

![[eda-03-probability-tree-and-bayes.webp|420]]
*Urn draw tree without replacement and master-key Total Probability tree. Day 5 Lec #11, #34.*

### Discrete and continuous distributions

- Moments: $\mu=E[X]=\sum x,p(x)$, $\sigma^2=E[X^2]-\mu^2$ (use $\int$ for continuous).
- Binomial ($q=1-p$): $P(X=x)=\binom{n}{x}p^xq^{n-x}$, $\mu=np$, $\sigma^2=npq$.
- Hypergeometric (lot $N$, $K$ successes, sample $n$): $P(X=x)=\frac{\binom{K}{x}\binom{N-K}{n-x}}{\binom{N}{n}}$.
- Poisson ($\lambda=np$ approx.): $P(X=x)=\frac{\lambda^x e^{-\lambda}}{x!}$, $\mu=\sigma^2=\lambda$.
- Geometric (1st success): $P(X=x)=q^{x-1}p$, $\mu=1/p$, $\sigma^2=q/p^2$.
- Uniform $U(a,b)$: $f(x)=\frac{1}{b-a}$, $\mu=\frac{a+b}{2}$, $\sigma^2=\frac{(b-a)^2}{12}$.
- Exponential: $f(x)=\lambda e^{-\lambda x}$, $R(t)=e^{-\lambda t}$, $\mu=1/\lambda$.
- Normal: $Z=\frac{x-\mu}{\sigma}$. Bands: $\pm 1\sigma$ ($68.27\%$), $\pm 2\sigma$ ($95.45\%$), $\pm 3\sigma$ ($99.73\%$). Anchors: $\Phi(1)=0.8413$, $\Phi(1.645)=0.95$, $\Phi(1.96)=0.975$, $\Phi(2)=0.9772$, $\Phi(3)=0.9987$.

![[eda-04-discrete-distributions.webp|420]]
*Binomial PMF ($n=7, p=0.48$) and Binomial vs. Poisson rare-defect fit. AERC Day 04 p. 3; Day 5 Lec #7, #32.*

![[eda-05-normal-curve-and-zscore.webp|420]]
*Empirical Rule bands and shaded tail area at $Z=1.375$. Capote & Mandawe p. 316; Walpole Ch. 6.*

### Descriptive statistics and correlation

- Mean and RMS: $\bar{x}=\frac{1}{n}\sum x_i$; $x_{\text{rms}}=\sqrt{\frac{1}{n}\sum x_i^2}$ ($\text{HM}\le\text{GM}\le\text{AM}\le\text{RMS}$).
- Range and IQR: $R=x_{\max}-x_{\min}$; $\text{IQR}=Q_3-Q_1$; fences $Q_1-1.5,\text{IQR}$, $Q_3+1.5,\text{IQR}$.
- Variance: $\sigma^2=\frac{1}{N}\sum(x_i-\mu)^2$; $s^2=\frac{1}{n-1}\sum(x_i-\bar{x})^2$ (Bessel's correction).
- CV: $\frac{\sigma}{\mu}\times 100\%$ or $\frac{s}{\bar{x}}\times 100\%$.
- Pearson $r$: $r=\frac{S_{xy}}{\sqrt{S_{xx}S_{yy}}}$, $S_{xy}=\sum xy-\frac{(\sum x)(\sum y)}{n}$, $S_{xx}=\sum x^2-\frac{(\sum x)^2}{n}$.

![[eda-07-correlation-scatter-and-r.webp|420]]
*Scatter plot ($r=0.9217$) and reference patterns ($r=+1, 0, -1$). Capote & Mandawe p. 316; Montgomery Ch. 11.*

## 3. Worked answers

**1. Permutations** (AERC Day 03 Prob. 1; Day 4 Lec #25)

- `ENGINEERING` ($n=11$: 3E, 3N, 2G, 2I, 1R): $P=\frac{11!}{3!,3!,2!,2!}=\boxed{277{,}200\text{ ways}}$
- 5 boys, 5 girls alternating in circle: $N=(5-1)!\times 5!=24\times 120=\boxed{2{,}880\text{ ways}}$

**2. Combinations and Venn** (AERC Day 04 Prob. 1; Day 4 Lec #39)

- 4 boys of 12, 2 girls of 8: $N=C(12,4)C(8,2)=495\times 28=\boxed{13{,}860\text{ committees}}$
- 500 parts ($|T|=19, |B|=17, |D|=11$, pairs $12,7,5$, triple $2$): $|T\cup B\cup D|=19+17+11-12-7-5+2=25\text{ parts}$
- Good parts: $500-25=\boxed{475\text{ parts}}$

**3. Union and dice** (AERC Day 04 Prob. 1; Day 5 Lec #3)

- Balls 1 to 100, odd or $>80$ (10 overlap): $P=0.50+0.20-0.10=\boxed{0.60}$
- Two dice, sum divisible by 5 (sums 5, 10): $P=\frac{4+3}{36}=\boxed{7/36\approx 0.1944}$

**4. Complement and odds** (AERC Day 04 Prob. 2; Day 5 TH #25)

- Marksman ($p=3/4$, 3 shots): $P(\ge 1)=1-(1/4)^3=\boxed{63/64\approx 0.9844}$
- A (against $3:2\implies 2/5$), B (favor $2:1\implies 2/3$): $P(A\cup B)=1-(3/5)(1/3)=\boxed{4/5=0.80}$[^1]

**5. Bayes and Total Probability** (Day 5 Lec #13, #14, #34)

- $P(M)=0.40, P(W)=0.50, P(M\mid W)=0.70$: $P(M\cap W)=(0.50)(0.70)=\boxed{0.35}$
- Reversed: $P(W\mid M)=\frac{0.35}{0.40}=\boxed{0.875}$
- Keys ($P(U)=0.40, P(L)=0.60$, 3 of 8): $P(\text{Enter})=(0.40)(1)+(0.60)(3/8)=\boxed{5/8=0.625}$

**6. Without replacement** (Day 5 Lec #11, #16)

- Urn (4B, 6W), 2 draws: $P(1B,1W)=\frac{4}{10}\frac{6}{9}+\frac{6}{10}\frac{4}{9}=\boxed{8/15\approx 0.5333}$
- 2 cards from 52, Ace and King: $P=\frac{C(4,1)C(4,1)}{C(52,2)}=\boxed{8/663\approx 0.0121}$

**7. Expected value** (AERC Day 04 Prob. 5)

- Win Php 10 on ${1,6}$, lose Php 5 otherwise: $E[X]=10(1/3)+(-5)(2/3)=\boxed{\text{Php }0.00}$

**8. Binomial and Poisson** (AERC Day 04 Prob. 4; Day 5 Lec #32)

- 7 kittens, $P(\text{female})=0.52\implies p(\text{male})=0.48$: $P(X=2)=\binom{7}{2}(0.48)^2(0.52)^5=\boxed{0.1840}$
- 200 bolts, $p=0.001$: Binomial $1-(0.999)^{200}=0.18135$; Poisson ($\lambda=0.20$) $1-e^{-0.20}=0.18127\implies\boxed{0.181}$

**9. Normal $Z$-score** (Capote & Mandawe p. 316)

- Exam ($\mu=780, \sigma=40$), $x=835$: $Z=\frac{835-780}{40}=\boxed{1.375}$; $P(X>835)=1-0.9154=\boxed{0.0846}$
- Shafts ($\mu=50.00\text{ mm}, \sigma=0.04\text{ mm}$), $50.00\pm 0.08\text{ mm}$: $Z=\pm 2\implies\boxed{95.45\%}$; $P(>50.06\text{ mm})=1-\Phi(1.50)=\boxed{0.0668}$

**10. Pearson $r$** (EE Board Oct. 1999; Capote & Mandawe p. 316)

- $n=6$, $\sum x=546$, $\sum y=56$, $\sum x^2=50{,}084$, $\sum y^2=584$, $\sum xy=5{,}240$
- $S_{xy}=5{,}240-\frac{(546)(56)}{6}=144.0$; $S_{xx}=398.0$; $S_{yy}=61.3333$
- $r=\frac{144.0}{\sqrt{(398.0)(61.3333)}}=\boxed{0.9217}$

**11. Variance, SD, and CV** (Day 5 Lec #41; Day 5 TH #27)

- ${71.3, 74.0, 74.25, 78.54, 80.6}$: $\bar{x}=75.7380$, $SS=56.4209$
- $\sigma=\sqrt{56.4209/5}=\boxed{3.3592}$; $s=\sqrt{56.4209/4}=\boxed{3.7557}$; $\text{CV}_s=\frac{3.7557}{75.7380}\times 100\%=\boxed{4.96\%}$
- ${2, 9, 11, 22}$: $\bar{x}=11.0$, $SS=206.0\implies\sigma=\sqrt{206/4}=\boxed{7.1764}$; $s=\sqrt{206/3}=\boxed{8.2865}$[^2]

## 4. Traps

- **Permutations vs. combinations:** Officers need $P(n,r)$; committees need $C(n,r)$.
- **Alternating round tables:** Apply $(n-1)!$ once; the second group gets $n!$.
- **Reflection factor $1/2$:** Round table is $(n-1)!$; necklace/keyring is $(n-1)!/2$.
- **Non-independent product rule:** $P(A\cap B)=P(A)P(B)$ holds only for independent events.
- **Mutually exclusive vs. independent:** Nonzero mutually exclusive events are completely dependent.
- **Face cards:** 52-card deck has 12 face cards (J, Q, K), not 16.
- **Odds direction:** Odds against $3:2$ means $P=2/5$, not $3/5$.
- **Without-replacement orderings:** Add $P(B,W)+P(W,B)$, or use combinations.
- **Wrong Binomial $p$:** Flip $p$ to match the asked event (female $0.52\implies$ male $0.48$).
- **Unsorted median:** Sort the dataset before reading the middle value.
- **Divisor $n$ vs. $n-1$:** Use $n-1$ for sample SD; check both $\sigma$ and $s$ if unspecified.
- **Left-tail $Z$-table:** Tables give $P(Z\le z)$; subtract from $1$ for "greater than".

[^1]: Day 5 TH #25 choices (`2/13`, `3/7`, `4/15`, `5/6`) omit $4/5=0.80$.

[^2]: Day 5 TH #27 prints `7.176` (population $\sigma$), not sample $s=8.2865$.
