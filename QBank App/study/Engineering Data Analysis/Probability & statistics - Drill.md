---
type: drill-set
generated: drill_to_md
drill: eda-probability-and-statistics
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Engineering Data Analysis
semester: 2nd Year - 2nd Semester
topic: "Probability & statistics"
companion: "[[Probability & statistics - Reviewer]]"
tags:
  - drill
---
# Probability & statistics - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Probability & statistics - Reviewer]].

## Formulas from memory

> [!question]- PS1F1. Linear permutation $P(n, r)$, repeated-element permutation, circular permutation, and necklace permutation ($n \ge 3$)
> $$P(n, r) = \frac{n!}{(n - r)!}, \quad P_{\text{rep}} = \frac{n!}{n_1!\,n_2!\cdots n_k!}, \quad P_{\text{circle}} = (n - 1)!, \quad P_{\text{necklace}} = \frac{(n - 1)!}{2}$$

> [!question]- PS1F2. Combination $C(n, r)$, non-empty subsets ("at least one" from $n$ distinct items), and 3-set Inclusion-Exclusion
> $$C(n, r) = \frac{n!}{r!(n - r)!}, \quad N_{\ge 1} = 2^n - 1, \quad |A \cup B \cup C| = \sum|A| - \sum|A \cap B| + |A \cap B \cap C|$$

> [!question]- PS1F3. Classical probability, complement rule, general addition rule, and odds conversion ($a:b$ in favor vs. $b:a$ against)
> $$P(E) = \frac{n(E)}{n(S)}, \quad P(E) = 1 - P(E'), \quad P(A \cup B) = P(A) + P(B) - P(A \cap B)$$ For odds $a:b$ in favor (or $b:a$ against), $P(E) = \frac{a}{a + b}$ and $P(E') = \frac{b}{a + b}$.

> [!question]- PS1F4. Conditional probability $P(B \mid A)$, Law of Total Probability, and Bayes' theorem
> $$P(B \mid A) = \frac{P(A \cap B)}{P(A)}, \quad P(A) = \sum_{i=1}^{k} P(B_i)P(A \mid B_i), \quad P(B_j \mid A) = \frac{P(B_j)P(A \mid B_j)}{\sum_{i=1}^{k} P(B_i)P(A \mid B_i)}$$

> [!question]- PS1F5. Series and parallel reliability for $n$ independent components, and the birthday problem probability of $k$ distinct birthdays
> $$R_{\text{series}} = R_1 R_2 \cdots R_n, \quad R_{\text{parallel}} = 1 - (1 - R_1)(1 - R_2)\cdots(1 - R_n), \quad P(\text{all distinct}) = \frac{P(365, k)}{365^k}$$

> [!question]- PS1F6. Expected value $\mu$, computational variance $\sigma^2$, and linear transformation rules for $Y = aX + b$
> $$\mu = E[X] = \sum x\,p(x), \quad \sigma^2 = E[X^2] - \mu^2, \quad E[aX + b] = aE[X] + b, \quad \text{Var}(aX + b) = a^2\text{Var}(X)$$

> [!question]- PS1F7. Binomial PMF, mean, and variance, plus Hypergeometric PMF for sampling $n$ without replacement from lot $N$ with $K$ successes
> $$P_{\text{Bin}}(X = x) = \binom{n}{x}p^x q^{n-x} \; (\mu = np,\, \sigma^2 = npq), \quad P_{\text{Hyp}}(X = x) = \frac{\binom{K}{x}\binom{N - K}{n - x}}{\binom{N}{n}}$$

> [!question]- PS1F8. Poisson PMF, mean, and variance (plus rare-defect Binomial approximation) and Geometric PMF, mean, and variance
> $$P_{\text{Pois}}(X = x) = \frac{\lambda^x e^{-\lambda}}{x!} \; (\mu = \sigma^2 = \lambda \approx np), \quad P_{\text{Geom}}(X = x) = q^{x-1}p \; \left(\mu = \frac{1}{p},\, \sigma^2 = \frac{q}{p^2}\right)$$

> [!question]- PS1F9. Continuous Uniform $U(a, b)$ PDF, mean, and variance, and Exponential $\text{Exp}(\lambda)$ PDF, reliability $R(t)$, and mean
> $$U(a, b): f(x) = \frac{1}{b - a},\; \mu = \frac{a + b}{2},\; \sigma^2 = \frac{(b - a)^2}{12} \qquad \text{Exp}(\lambda): f(x) = \lambda e^{-\lambda x},\; R(t) = e^{-\lambda t},\; \mu = \frac{1}{\lambda}$$

> [!question]- PS1F10. Normal standard score ($Z$-score), Empirical Rule percentages ($\pm 1\sigma, \pm 2\sigma, \pm 3\sigma$), and key $\Phi(z)$ anchors
> $$Z = \frac{x - \mu}{\sigma}$$ Bands: $\pm 1\sigma = 68.27\%$, $\pm 2\sigma = 95.45\%$, $\pm 3\sigma = 99.73\%$. Anchors: $\Phi(1) = 0.8413$, $\Phi(1.645) = 0.9500$, $\Phi(1.96) = 0.9750$, $\Phi(2) = 0.9772$, $\Phi(3) = 0.9987$.

> [!question]- PS1F11. Arithmetic mean, Root Mean Square (RMS), Geometric Mean (GM), Harmonic Mean (HM), and their ordering inequality
> $$\bar{x} = \frac{1}{n}\sum x_i, \quad x_{\text{rms}} = \sqrt{\frac{1}{n}\sum x_i^2}, \quad \text{GM} = (x_1\cdots x_n)^{1/n}, \quad \text{HM} = \frac{n}{\sum(1/x_i)}$$ For positive data: $\text{HM} \le \text{GM} \le \text{AM} \le \text{RMS}$.

> [!question]- PS1F12. Population variance $\sigma^2$, sample variance $s^2$, coefficient of variation $\text{CV}$, and Pearson correlation $r$
> $$\sigma^2 = \frac{1}{N}\sum(x_i - \mu)^2, \quad s^2 = \frac{1}{n - 1}\sum(x_i - \bar{x})^2, \quad \text{CV} = \frac{s}{\bar{x}}\times 100\%, \quad r = \frac{S_{xy}}{\sqrt{S_{xx} S_{yy}}}$$


## Problems with fresh numbers

### PS1P1

In a lot of 600 machined parts, 23 have insufficient tensile strength ($T$), 20 have a burr ($B$), and 26 have an unacceptable diameter ($D$). Further, 9 have both $T$ and $B$, 12 have $T$ and $D$, 11 have $B$ and $D$, and 4 have all three defects.

> [!question]- Part 1. Find the total number of defective parts (having at least one defect).
> **Hint**
>
> Use 3-set Inclusion-Exclusion: $|T \cup B \cup D| = |T| + |B| + |D| - |T \cap B| - |T \cap D| - |B \cap D| + |T \cap B \cap D|$.
>
> **Work**
>
> $|T \cup B \cup D| = 23 + 20 + 26 - 9 - 12 - 11 + 4 = 41\text{ parts}$
>
> **Answer:** $N_def = 41.00$ parts

> [!question]- Part 2. Find the number of parts with no defects.
> **Hint**
>
> $N_{\text{good}} = N_{\text{lot}} - |T \cup B \cup D|$
>
> **Work**
>
> $N_{\text{good}} = 600 - 41 = 559\text{ parts}$
>
> **Answer:** $N_good = 559.0$ parts

> [!question]- Part 3. Find the number of parts that have insufficient tensile strength ($T$) only.
> **Hint**
>
> Subtract pairwise-only overlaps and the triple overlap from $|T|$: $|T_{\text{only}}| = |T| - |T \cap B| - |T \cap D| + |T \cap B \cap D|$.
>
> **Work**
>
> $|T_{\text{only}}| = 23 - 9 - 12 + 4 = 6\text{ parts}$
>
> **Answer:** $T_only = 6.000$ parts

### PS1P2

The odds against Engineer A solving a diagnostic fault are 6 : 3, and the odds in favor of Engineer B solving the same fault are 6 : 2. They work independently.

> [!question]- Part 1. Find the probability $P(A)$ that Engineer A solves the fault.
> **Hint**
>
> Odds against $a_1 : a_2$ means $a_1$ unfavorable to $a_2$ favorable, so $P(A) = a_2 / (a_1 + a_2)$.
>
> **Work**
>
> $P(A) = \frac{3}{6 + 3} = 0.3333$
>
> **Answer:** $P(A) = 0.3333$

> [!question]- Part 2. Find the probability that the fault is solved (by at least one engineer).
> **Hint**
>
> Use the complement rule: $P(\text{solved}) = 1 - P(A')P(B')$, where $P(B') = b_2 / (b_1 + b_2)$.
>
> **Work**
>
> $P(A') = \frac{6}{6 + 3} = 0.6667,\; P(B') = \frac{2}{6 + 2} = 0.2500$; $P(\text{solved}) = 1 - (0.6667)(0.2500) = 0.8333$
>
> **Answer:** $P(solved) = 0.8333$

### PS1P3

A maintenance technician has 6 master keys, only 1 of which unlocks a specific pump room. Historically, 40% of pump rooms are left unlocked. The technician selects 4 keys at random and tries to enter the room.

> [!question]- Part 1. Using the Law of Total Probability, find the probability $P(\text{Enter})$ that the technician can enter the room.
> **Hint**
>
> $P(\text{Enter}) = P(U)(1) + P(L)\frac{k}{N_{\text{key}}}$
>
> **Work**
>
> $P(\text{Enter}) = (0.40)(1) + (0.60)\left(\frac{4}{6}\right) = 0.8000$
>
> **Answer:** $P(Enter) = 0.8000$

> [!question]- Part 2. Given that the technician successfully entered the room, find the posterior probability $P(L \mid \text{Enter})$ that the room was actually locked.
> **Hint**
>
> Apply Bayes' theorem: $P(L \mid \text{Enter}) = \frac{P(L)P(\text{Enter} \mid L)}{P(\text{Enter})}$.
>
> **Work**
>
> $P(L \mid \text{Enter}) = \frac{(0.60)(4/6)}{0.8000} = 0.5000$
>
> **Answer:** $P(L|Enter) = 0.5000$

### PS1P4

An inspection bin contains 9 black (defective) bolts and 11 white (good) bolts. Two bolts are drawn consecutively at random without replacement.

> [!question]- Part 1. Find the probability of drawing 1 black bolt and 1 white bolt in either order.
> **Hint**
>
> Add both orderings $(B, W)$ and $(W, B)$: $P = 2\left(\frac{n_B}{N}\right)\left(\frac{n_W}{N - 1}\right)$.
>
> **Work**
>
> $P(1B, 1W) = \left(\frac{9}{20}\right)\left(\frac{11}{20 - 1}\right) + \left(\frac{11}{20}\right)\left(\frac{9}{20 - 1}\right) = 0.5211$
>
> **Answer:** $P(1B, 1W) = 0.5211$

> [!question]- Part 2. Find the probability that both drawn bolts are black.
> **Hint**
>
> $P(B_1 \cap B_2) = \left(\frac{n_B}{N}\right)\left(\frac{n_B - 1}{N - 1}\right)$
>
> **Work**
>
> $P(2B) = \left(\frac{9}{20}\right)\left(\frac{9 - 1}{20 - 1}\right) = 0.1895$
>
> **Answer:** $P(2B) = 0.1895$

### PS1P5

In a game using one fair 6-sided die, a player wins 18 PHP if one of 1 designated winning faces appears, and loses 10 PHP on any other face.

> [!question]- Part 1. Find the expected net winning $E[X]$ per roll in PHP (use a negative sign if the player loses on average).
> **Hint**
>
> $E[X] = (+W)P(\text{win}) + (-L)P(\text{lose})$
>
> **Work**
>
> $E[X] = (18)\left(\frac{1}{6}\right) + (-10)\left(\frac{6 - 1}{6}\right) = -5.33\text{ PHP}$
>
> **Answer:** $E[X] = -5.333$ PHP

> [!question]- Part 2. Find the standard deviation $\sigma$ of the net winning per roll in PHP.
> **Hint**
>
> $\sigma = \sqrt{E[X^2] - (E[X])^2}$ where $E[X^2] = W^2 P(\text{win}) + (-L)^2 P(\text{lose})$.
>
> **Work**
>
> $E[X^2] = 137.33,\; \sigma = \sqrt{137.33 - (-5.33)^2} = 10.43\text{ PHP}$
>
> **Answer:** $sigma = 10.43$ PHP

### PS1P6

A bolt-heading machine averages 5 defective bolt(s) per 1,000 produced ($p = 0.0050$). A customer places a random order for 375 bolts.

> [!question]- Part 1. Using the exact Binomial model, find the probability that the order contains at least one defective bolt.
> **Hint**
>
> $P(X \ge 1) = 1 - P(X = 0) = 1 - (1 - p)^n$
>
> **Work**
>
> $P_{\text{Bin}}(X \ge 1) = 1 - (1 - 0.0050)^{375} = 0.8474$
>
> **Answer:** $P_Bin(X>=1) = 0.8474$

> [!question]- Part 2. Compute the Poisson mean $\lambda = np$ and the Poisson approximation for $P(X \ge 1)$.
> **Hint**
>
> $\lambda = np$ and $P_{\text{Pois}}(X \ge 1) = 1 - e^{-\lambda}$.
>
> **Work**
>
> $\lambda = (375)(0.0050) = 1.875$; $P_{\text{Pois}}(X \ge 1) = 1 - e^{-1.875} = 0.8466$
>
> **Answer:** $lambda = 1.875$; $P_Pois(X>=1) = 0.8466$

### PS1P7

A CNC lathe turns shafts with normally distributed diameters having mean $\mu = 68.00\text{ mm}$ and standard deviation $\sigma = 0.05\text{ mm}$.

> [!question]- Part 1. Find the signed $Z$-score of a shaft measured at $x = 68.050\text{ mm}$.
> **Hint**
>
> $Z = (x - \mu)/\sigma$ (keep the sign: negative if $x < \mu$).
>
> **Work**
>
> $Z = \frac{68.050 - 68.00}{0.05} = 1.00$
>
> **Answer:** $Z = 1.0000$

> [!question]- Part 2. Using the Empirical Rule ($\mu \pm 2\sigma$), find the lower and upper diameter limits enclosing the middle $95.45\%$ of shafts.
> **Hint**
>
> $L = \mu - 2\sigma$ and $U = \mu + 2\sigma$
>
> **Work**
>
> $L = 68.00 - 2(0.05) = 67.90\text{ mm},\; U = 68.00 + 2(0.05) = 68.10\text{ mm}$
>
> **Answer:** $L_95 = 67.90$ mm; $U_95 = 68.10$ mm

### PS1P8

Four inspection readings (in mm) are recorded in sorted order: $9,\; 12,\; 17,\; 28$.

> [!question]- Part 1. Find the arithmetic mean $\bar{x}$ and the root mean square value $x_{\text{rms}}$.
> **Hint**
>
> $\bar{x} = \frac{1}{4}\sum x_i$ and $x_{\text{rms}} = \sqrt{\frac{1}{4}\sum x_i^2}$.
>
> **Work**
>
> $\bar{x} = \frac{9 + 12 + 17 + 28}{4} = 16.500\text{ mm}$; $x_{\text{rms}} = \sqrt{\frac{9^2 + 12^2 + 17^2 + 28^2}{4}} = 18.014\text{ mm}$
>
> **Answer:** $mean = 16.500$ mm; $RMS = 18.014$ mm

> [!question]- Part 2. Find the population standard deviation $\sigma$ ($\div 4$) and the sample standard deviation $s$ ($\div 3$).
> **Hint**
>
> Compute $SS = \sum(x_i - \bar{x})^2$, then $\sigma = \sqrt{SS/4}$ and $s = \sqrt{SS/3}$.
>
> **Work**
>
> $SS = 209.000$; $\sigma = \sqrt{209.000/4} = 7.228\text{ mm}$; $s = \sqrt{209.000/3} = 8.347\text{ mm}$
>
> **Answer:** $sigma = 7.228$ mm; $s = 8.347$ mm

> [!question]- Part 3. Find the sample coefficient of variation $\text{CV} = (s / \bar{x}) \times 100\%$.
> **Hint**
>
> Divide sample SD $s$ by the mean $\bar{x}$ and multiply by $100$.
>
> **Work**
>
> $\text{CV} = \frac{8.347}{16.500}\times 100\% = 50.59\%$
>
> **Answer:** $CV = 50.59$ %


## Terms

> [!question]- PS1T1. Sample space ($S$) vs. Event ($E$)
> The sample space $S$ is the set of all possible outcomes of a random experiment; an event $E$ is any subset of $S$.

> [!question]- PS1T2. Permutation vs. Combination
> A permutation is an ordered arrangement where swapping two chosen items creates a different outcome; a combination is an unordered selection where order is irrelevant.

> [!question]- PS1T3. Mutually exclusive (disjoint) events
> Two events $A$ and $B$ that cannot occur simultaneously ($A \cap B = \emptyset$, so $P(A \cap B) = 0$).

> [!question]- PS1T4. Statistically independent events
> Two events where knowing one occurred does not change the probability of the other: $P(B \mid A) = P(B)$, equivalently $P(A \cap B) = P(A)P(B)$.

> [!question]- PS1T5. Odds in favor ($a:b$) vs. Odds against ($b:a$)
> Odds express the ratio of favorable ($a$) to unfavorable ($b$) outcomes rather than favorable to total ($a + b$). Odds $a:b$ in favor is identical to $b:a$ against, both giving $P(E) = a/(a + b)$.

> [!question]- PS1T6. Random variable ($X$): discrete vs. continuous
> A function mapping sample-space outcomes to real numbers. Discrete $X$ takes countable isolated values (described by a PMF $p(x)$); continuous $X$ spans an interval (described by a PDF $f(x)$ with $P(X = c) = 0$).

> [!question]- PS1T7. Expected value ($E[X]$) and fair game
> The probability-weighted long-run mean of a random variable, $\mu = E[X] = \sum x\,p(x)$. A game is fair when $E[\text{net winning}] = 0$.

> [!question]- PS1T8. Memoryless property (Exponential distribution)
> The remaining waiting time does not depend on how much time has already elapsed: $P(T > s + t \mid T > s) = P(T > t)$.

> [!question]- PS1T9. Parameter vs. Statistic
> A parameter (such as $\mu, \sigma$) summarizes an entire population; a statistic (such as $\bar{x}, s$) is computed from a sample drawn from that population.

> [!question]- PS1T10. Stevens' four measurement scales (Nominal, Ordinal, Interval, Ratio)
> Nominal = unordered categories (defect type); Ordinal = ranked categories (Mohs hardness); Interval = equal gaps with arbitrary zero ($^\circ\text{C}$); Ratio = equal gaps with true absolute zero (Kelvin, kg, absolute kPa).

> [!question]- PS1T11. Ogive and Box-and-whisker plot (Tukey outlier fences)
> An ogive plots cumulative frequency against upper class boundaries (median at 50%). A boxplot shows the five-number summary ($\text{Min}, Q_1, Q_2, Q_3, \text{Max}$) and flags outliers outside $[Q_1 - 1.5\,\text{IQR},\, Q_3 + 1.5\,\text{IQR}]$.

> [!question]- PS1T12. Bessel's correction and Coefficient of Variation (CV)
> Bessel's correction divides sample sum of squares by $n - 1$ instead of $n$ to make $s^2$ unbiased. CV ($s/\bar{x} \times 100\%$) is a dimensionless percentage spread used to compare datasets with different units or means.


## Theory check

> [!question]- PS1C1. When seating 5 boys and 5 girls alternately around a round table, why is the answer $(5-1)! \times 5!$ instead of $(5-1)! \times (5-1)!$?
> Once the 5 boys are seated in $(5-1)! = 24$ circular ways, rotational symmetry is broken and the 5 gaps between them become distinguishable seats, so the 5 girls fill them in $5! = 120$ ways.

> [!question]- PS1C2. Can two events with nonzero probabilities be both mutually exclusive and statistically independent? Explain.
> No. If $A$ and $B$ are mutually exclusive, $P(A \cap B) = 0$, whereas independence requires $P(A \cap B) = P(A)P(B) > 0$. Knowing $A$ occurred guarantees $B$ did not, making them strongly dependent.

> [!question]- PS1C3. In a standard 52-card deck, why is $P(\text{King or Diamond}) = 16/52$ instead of $17/52$, and how many face cards are in the deck?
> The King of Diamonds belongs to both events, so the general addition rule subtracts the $1/52$ overlap: $4/52 + 13/52 - 1/52 = 16/52 = 4/13$. There are 12 face cards (J, Q, K across 4 suits); Aces are not face cards.

> [!question]- PS1C4. When should you switch from the Binomial model to the Hypergeometric model, and when can you approximate the Binomial with the Poisson?
> Use Hypergeometric when sampling without replacement from a finite lot and the sample exceeds $5\%$ of the lot ($n > 0.05 N$). Use Poisson ($\lambda = np$) to approximate Binomial when $n$ is large ($n \ge 20$) and $p$ is small ($p \le 0.05$).

> [!question]- PS1C5. For a continuous random variable $X$, why does $P(a \le X \le b) = P(a < X < b)$?
> Because the probability of any single exact point is zero ($P(X = c) = \int_c^c f(x)\,dx = 0$), so including or excluding the endpoints does not change the area under the PDF.

> [!question]- PS1C6. Does a Pearson correlation coefficient of $r = 0$ prove that $X$ and $Y$ are statistically independent?
> No. $r = 0$ only indicates zero linear correlation; a strong nonlinear relationship (such as a symmetric parabola $y = x^2$) can have $r = 0$ while $Y$ is completely determined by $X$.

> [!question]- PS1C7. Why is $40^\circ\text{C}$ not twice as hot as $20^\circ\text{C}$, whereas $400\text{ K}$ is twice as hot as $200\text{ K}$?
> Celsius is an interval scale with an arbitrary zero point ($0^\circ\text{C}$ is water's freezing point), so ratios are meaningless. Kelvin is a ratio scale with a true absolute zero ($0\text{ K}$ = zero thermal energy).

> [!question]- PS1C8. How do the Mean, Median, and Mode order themselves in a right-skewed (positively skewed) unimodal distribution, and why?
> $\text{Mean} > \text{Median} > \text{Mode}$. Extreme high values in the long right tail pull the arithmetic mean furthest to the right, while the median stays resistant near the center and the mode stays at the peak.

> [!question]- PS1C9. Why is the sample variance $s^2$ divided by $n - 1$ instead of $n$, and what is the board exam convention when a question asks only for "standard deviation"?
> Deviations around the sample mean $\bar{x}$ are smaller than around the true mean $\mu$, so dividing by $n - 1$ (Bessel's correction) removes downward bias. On Philippine board exams, "sample variance/SD" always uses $n - 1$, while generic "standard deviation" often uses $\div n$ (check both in STAT mode).

> [!question]- PS1C10. What happens to the mean and variance of a random variable $X$ if every observation is shifted by $+b$ and scaled by $a$ ($Y = aX + b$)?
> The mean shifts and scales ($E[Y] = aE[X] + b$), while the variance scales by $a^2$ and ignores the shift ($\text{Var}(Y) = a^2\text{Var}(X)$, $\text{SD}(Y) = |a|\sigma_X$).
