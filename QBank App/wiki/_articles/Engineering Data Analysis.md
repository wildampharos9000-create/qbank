# Engineering Data Analysis

Engineering data arrives noisy, and probability is the mathematics of drawing honest conclusions from it. The course covers counting — permutations and combinations — the probability rules built on counting, descriptive statistics that compress data into location and spread, and the standard distributions through which measurements, defects, and lifetimes are modeled.

The subject was born disreputable: Cardano and Pascal built its foundations settling gamblers' disputes in the sixteenth and seventeenth centuries, Gauss attached the normal curve to measurement error in 1809, and industrial quality control — Shewhart's charts at Bell Labs in the 1920s — made the mathematics a factory tool. The engineer uses it exactly there: tolerances are standard deviations, reliability is probability, sampling plans are combinatorics, and every test report's "mean ± σ" assumes this course was learned.

Board items favor the counting formulas, straightforward probability (dice, cards, defectives from a lot), the mean-median-mode-standard-deviation set, and normal-curve readings — one formula or one table lookup each, inside the mathematics subject's 35%.

## Probability and statistics

> [!summary]
> Count the ways, divide by the total — probability at its most honest and most examinable. Statistics runs the other direction, from observed data back to summary numbers. Four clusters: counting, probability rules, descriptive measures, distributions.

### Permutations and combinations

The **fundamental counting principle** multiplies choices: $m$ ways then $n$ ways is $mn$ ways. Arrangements where **order matters** are permutations:

$$P(n,r) = \frac{n!}{(n-r)!}$$

with the circle variant $(n-1)!$ and the repeated-letters correction $\dfrac{n!}{p!\,q!\cdots}$ (MISSISSIPPI's 34,650). Selections where **order does not matter** are combinations:

$$C(n,r) = \frac{n!}{r!\,(n-r)!}$$

— smaller than the permutation by the $r!$ orderings collapsed. The selection rule is the entire skill: officers of a club are permutation (president differs from treasurer), committees are combination, and the exam alternates them deliberately.

> [!example] Committee versus officers
> From 8 engineers: how many 3-member committees, and how many president-VP-secretary slates?
> $$C(8,3) = \frac{8!}{3!\,5!} = 56 \qquad P(8,3) = \frac{8!}{5!} = 336$$
> Same people, same count of three — but the slate distinguishes its seats, multiplying by $3! = 6$. Asking "does swapping two selections change the outcome?" routes every problem correctly.

### Probability

For equally likely outcomes:

$$P(E) = \frac{\text{favorable outcomes}}{\text{total outcomes}}$$

between 0 and 1, with the complement rule $P(\bar{E}) = 1 - P(E)$ the standing shortcut ("at least one" problems surrender to it instantly). The combining rules:

- **addition**: $P(A \cup B) = P(A) + P(B) - P(A \cap B)$, the overlap subtracted once; mutually exclusive events drop the overlap
- **multiplication**: $P(A \cap B) = P(A)\,P(B|A)$ — independent events multiply plainly; drawing *without replacement* makes the second draw conditional, the distinction the card and defective-lot problems live on
- **conditional probability**: $P(B|A) = \dfrac{P(A \cap B)}{P(A)}$, with Bayes' theorem running it backward from effect to cause

> [!example] Defectives without replacement
> A lot of 20 parts hides 4 defectives. Two parts are drawn. Probability both are good:
> $$P = \frac{16}{20} \times \frac{15}{19} = \frac{240}{380} = 0.632$$
> The second fraction remembers the first draw — 15 good of 19 remaining. With replacement it would be $(0.8)^2 = 0.64$; the difference is small in numbers and decisive in method.

**Expected value** prices uncertainty: $E = \sum x_i p_i$ — the long-run average of a gamble, the fair premium of an insurance, the mean of a distribution — and odds restate probability as favorable-to-unfavorable — 3-to-2 odds meaning probability $\tfrac{3}{5}$ — a translation the questions ask in both directions and reviewers habitually invert. Geometric probability, the last of the family, divides favorable length or area by total: the meeting-time and broken-stick problems that look exotic and compute in one fraction.

### Descriptive statistics

Data compresses into **location**: the **mean** (arithmetic average, distorted by outliers), **median** (middle of the sorted list, robust), **mode** (most frequent — the only measure surviving categorical data); and **spread**: **range**, **variance**, and **standard deviation**:

$$\sigma = \sqrt{\frac{\sum (x_i - \bar{x})^2}{n}}$$

(sample statistics divide by $n-1$ — Bessel's correction, the honest estimate from a sample). The **coefficient of variation** $\dfrac{\sigma}{\bar{x}}$ compares scatter across different scales; skewness leans the distribution (mean dragged toward the tail, so mean > median flags right skew); weighted means price grade averages and blended costs. The exam's data sets are short — five to eight numbers — and the arithmetic is the question.

> [!example] The five-number workout
> Data: 12, 15, 15, 18, 20. Mean $= \dfrac{80}{5} = 16$; median $= 15$; mode $= 15$; range $= 8$.
> $$\sigma = \sqrt{\frac{(-4)^2 + (-1)^2 + (-1)^2 + 2^2 + 4^2}{5}} = \sqrt{\frac{38}{5}} = 2.76$$
> Mean above median — the 20 drags it — a right lean read straight off the summary, which is the interpretive sentence the numbers exist to support.

### Distributions

Three models carry the applied load. The **binomial** counts successes in $n$ independent trials at probability $p$ each:

$$P(x) = C(n,x)\,p^x(1-p)^{n-x}, \qquad \mu = np, \quad \sigma = \sqrt{np(1-p)}$$

— defectives in samples, hits in trials. The **Poisson** governs rare events per interval ($P(x) = \dfrac{\lambda^x e^{-\lambda}}{x!}$) — breakdowns per month, flaws per meter — and approximates the binomial when $n$ is large and $p$ small. The **normal (Gaussian)** curve models measurement itself: symmetric about $\mu$, spread by $\sigma$, standardized through

$$z = \frac{x - \mu}{\sigma}$$

and read from the z-table. The **empirical rule** answers most exam items without the table: ±1σ holds ~68%, ±2σ ~95%, ±3σ ~99.7% — the three numbers behind every tolerance band, control chart, and "six sigma" slogan on a factory banner. Shewhart's control chart applies them directly: a process plotted against ±3σ limits announces its own trouble, since points outside the limits occur by chance only three times in a thousand — a signal, not a fluctuation, and the operator's cue to hunt an assignable cause rather than adjust the machine on noise.

> [!example] A tolerance yield
> Shafts turn to $\mu = 25.00$ mm, $\sigma = 0.02$; the drawing allows 24.96-25.04.
> $$z = \frac{25.04 - 25.00}{0.02} = \pm 2 \quad\Rightarrow\quad \text{yield} \approx 95\%
> $$
> Two standard deviations each side captures ninety-five in a hundred — the empirical rule pricing the scrap rate before the z-table is even opened.

> [!tip] Route by the question's verbs
> "How many ways" — counting. "What is the chance" — probability rules. "Summarize these numbers" — descriptive measures. "What fraction of production falls between" — a distribution. The four clusters never disguise themselves well, and the routing takes five seconds that the formulas then repay.

### Correlation, regression and sampling

Two variables measured together raise the pairing questions. **Correlation** grades the linear association by the coefficient $r$ between $-1$ and $+1$: near the ends, tightly linear; near zero, no linear pattern — with the standing caution that correlation is not causation, a conceptual item the exam asks in exactly those words. **Linear regression** fits the best line through the cloud by least squares:

$$y = a + bx, \qquad b = \frac{n\sum xy - \sum x \sum y}{n\sum x^2 - (\sum x)^2}$$

— the calibration curves, wear-versus-hours trends, and cost estimators of practice are all this fit, and $r^2$ reports the fraction of the scatter the line explains.

**Sampling** closes the loop from data back to populations. A random sample gives every member an equal chance; stratified and systematic sampling structure the draw; and the **central limit theorem** — sample means distribute normally around the population mean with standard error $\sigma/\sqrt{n}$ regardless of the population's own shape — is the quiet theorem licensing every control chart and confidence statement. Precision improves with $\sqrt{n}$: quadruple the sample to halve the error, the diminishing return that budgets every test program. Confidence intervals dress the same arithmetic in brackets ($\bar{x} \pm z\,\sigma/\sqrt{n}$), and hypothesis testing states it as a verdict — vocabulary the exam samples at definition depth: null hypothesis, significance level, Type I versus Type II error.

> [!example] Standard error shrinking
> A process has $\sigma = 0.8$. The mean of a 16-piece sample varies with standard error
> $$\sigma_{\bar{x}} = \frac{0.8}{\sqrt{16}} = 0.2$$
> — four times steadier than a single measurement, which is why acceptance decisions average several pieces and why the control chart's limits tighten as the subgroup grows.

## Further study

Books, in the order a reviewer would reach for them:

- **Walpole, Myers and Myers, *Probability and Statistics for Engineers and Scientists*** — the standard text; the exam's problems are its early chapters.
- **Schaum's *Probability and Statistics*** — drill at board tempo.
- **Montgomery and Runger, *Applied Statistics and Probability for Engineers*** — the quality-control connection.
- **Tiong and Rojas reviewers** — counting and probability items in local phrasing.

Video, for topics that resist reading:

- **The Organic Chemistry Tutor** — permutations through normal curves, worked densely.
- **StatQuest** — the clearest conceptual statistics on the internet.
- **Khan Academy statistics** — patient fundamentals with practice sets.
- **zedstatistics** — descriptive measures and distributions narrated for adults.

*Curriculum source: CHED Memorandum Order No. 97, s. 2017 — BSME program.*
