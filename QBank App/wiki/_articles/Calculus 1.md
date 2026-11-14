# Calculus 1

Calculus is the mathematics of change. Algebra relates quantities that stand still; calculus relates quantities in motion — how position changes with time, how volume grows with radius, how cost responds to output. The course covers limits and continuity of functions, differentiation of algebraic and transcendental functions, the applications of the derivative (related rates, optimization, curve tracing), and an introduction to integration up to the Fundamental Theorem of Calculus. It is the mathematical entry point of the mechanical engineering program: three lecture units, first semester, no prerequisite.

The subject was assembled in the late seventeenth century by Isaac Newton and Gottfried Wilhelm Leibniz, working independently. Newton built it to do mechanics; Leibniz gave it the notation still in use today — the $\frac{dy}{dx}$ fraction and the elongated S of the integral. Their priority dispute divided European mathematics for a century, but the subject itself is both older and younger than either man: Archimedes computed areas by exhaustion two thousand years earlier, and the rigorous foundation — the epsilon-delta limit — waited for Cauchy and Weierstrass in the nineteenth century.

Engineering adopted calculus completely. Beam deflection, fluid flow, heat conduction, vibration, control theory — every governing equation met later in the program is a statement about derivatives. A mechanical engineer who cannot differentiate fluently is locked out of thermodynamics and machine design alike, which is why the course sits at the very front of the curriculum.

In the Philippine licensure setting, differential calculus falls under the Mathematics, Engineering Economics and Basic Engineering Services subject of the Mechanical Engineer Licensure Examination, which carries 35% of the total grade; passing requires a general weighted average of 70% with no subject below 50%. Board calculus has a recognizable personality: multiple-choice, calculator-friendly numbers, and a strong preference for optimization and rates-of-change problems that reward a clean setup over a long derivation.

## Limits and continuity

> [!summary]
> The limit asks what value a function **approaches** near a point — a question that has an answer even where the function itself is undefined. Every concept in calculus is built from this single idea.

Algebra evaluates functions *at* points. Calculus needs something subtler: the behavior of a function *near* a point. Consider

$$f(x) = \frac{x^2 - 4}{x - 2}$$

At $x = 2$ the formula gives $\frac{0}{0}$ — undefined. But factor the numerator and something useful appears: for every $x$ except 2, $f(x) = x + 2$. As $x$ creeps toward 2 from either side, $f(x)$ creeps toward 4. That destination is the limit:

$$\lim_{x \to 2} \frac{x^2 - 4}{x - 2} = 4$$

> [!info] Limit
> $\lim_{x \to a} f(x) = L$ means $f(x)$ can be made as close to $L$ as desired by taking $x$ close enough to $a$. The definition never requires $f(a)$ to exist — only the approach matters.

**Evaluating limits follows a fixed strategy.** Try the steps in order:

- **Substitute directly.** If a definite number comes out, that is the limit. Most board questions end here.
- **If substitution gives $\frac{0}{0}$**, the form is *indeterminate* — the answer is hidden, not absent. Factor and cancel, or rationalize (multiply by the conjugate when square roots are involved), then substitute again.
- **If the limit runs to infinity**, compare degrees. A ratio of polynomials tends to the ratio of leading coefficients when degrees are equal, to $0$ when the denominator's degree is higher, and to $\pm\infty$ when the numerator's is. This is also exactly how horizontal asymptotes are found.
- **L'Hôpital's rule** (once derivatives are available): for a $\frac{0}{0}$ or $\frac{\infty}{\infty}$ form, differentiate numerator and denominator separately and take the limit again.

> [!example] A limit at infinity
> Evaluate $\lim_{x \to \infty} \dfrac{3x^2 - 5x + 1}{2x^2 + 7}$.
>
> Both numerator and denominator have degree 2, so the limit is the ratio of the leading coefficients:
> $$\lim_{x \to \infty} \frac{3x^2 - 5x + 1}{2x^2 + 7} = \frac{3}{2}$$
> Dividing every term by $x^2$ shows why: the lower-order terms $\frac{5}{x}$, $\frac{1}{x^2}$, $\frac{7}{x^2}$ all die off, leaving $\frac{3}{2}$.

Two special limits carry the differentiation of trigonometric and exponential functions, and both are worth memorizing outright:

$$\lim_{\theta \to 0} \frac{\sin\theta}{\theta} = 1 \qquad \text{and} \qquad \lim_{n \to \infty}\left(1 + \frac{1}{n}\right)^{n} = e$$

> [!question] Why must the angle be in radians?
> The first limit is **true only in radians**, because the radian is defined to make arc length equal $r\theta$ — a small angle and its sine then agree to first order. Every trigonometric derivative inherits this requirement. Differentiating with degrees silently inserts a factor of $\frac{\pi}{180}$, which is a classic way to lose a board question.

**Continuity** at a point demands three things, checked in order:

1. $f(a)$ exists,
2. $\lim_{x \to a} f(x)$ exists,
3. the two are equal.

Break condition by condition and the discontinuities classify themselves:

- **Removable** — the limit exists but $f(a)$ is missing or mismatched: a hole, like the factored example above.
- **Jump** — the one-sided limits disagree: a step, typical of piecewise functions.
- **Infinite** — the function blows up: a vertical asymptote.

## The derivative

> [!summary]
> The derivative is the **instantaneous rate of change** of a function — geometrically the slope of the tangent line, physically the speedometer reading rather than the trip average.

Average rate of change is elementary: over an interval, it is rise over run, the slope of a secant line through two points on the curve. The derivative answers the harder question — what is the rate *right now*, at a single point? Slide the second point along the curve toward the first, and watch the secant slope settle toward a limiting value. That limiting slope belongs to the **tangent line**, and it is the derivative:

$$f'(x) = \lim_{h \to 0} \frac{f(x+h) - f(x)}{h}$$

The quotient inside the limit is the secant slope over a shrinking interval of width $h$; the limit is where those slopes converge.

> [!example] A derivative from the definition
> Find $f'(x)$ for $f(x) = x^2$.
> $$f'(x) = \lim_{h \to 0} \frac{(x+h)^2 - x^2}{h} = \lim_{h \to 0} \frac{2xh + h^2}{h} = \lim_{h \to 0}\,(2x + h) = 2x$$
> At $x = 3$ the curve climbs with slope 6; at $x = -1$ it descends with slope $-2$; at the origin it is momentarily flat. One formula reports the slope everywhere.

The physical readings of the same number:

- position $s(t)$ — the derivative is **velocity**;
- velocity $v(t)$ — the derivative is **acceleration**;
- energy — the derivative with respect to time is **power**;
- cost — the derivative with respect to output is **marginal cost**.

A slope question and a velocity question are the same question in different clothing, and the board asks it both ways.

**Differentiability implies continuity, but not the reverse.** A function can be continuous at a point and still fail to have a derivative there — the absolute-value function at the origin is the standard example, where the one-sided slopes ($-1$ and $+1$) refuse to agree. Corners, cusps, and vertical tangents are the three standard failure modes.

## Rules of differentiation

The limit definition is used once per lifetime per function; after that, rules do the work. The catalog:

**Algebraic rules**

- Constant: $\dfrac{d}{dx}(c) = 0$
- Power rule: $\dfrac{d}{dx}(x^n) = n\,x^{n-1}$ — valid for every real exponent, including fractions and negatives
- Constant multiple: $\dfrac{d}{dx}\big(c\,u\big) = c\,u'$
- Sum and difference: $\dfrac{d}{dx}(u \pm v) = u' \pm v'$
- Product rule: $\dfrac{d}{dx}(uv) = u'v + uv'$
- Quotient rule: $\dfrac{d}{dx}\left(\dfrac{u}{v}\right) = \dfrac{u'v - uv'}{v^2}$
- Chain rule: $\dfrac{dy}{dx} = \dfrac{dy}{du}\cdot\dfrac{du}{dx}$ — for composite functions, the workhorse of them all

**Transcendental derivatives**

- $\dfrac{d}{dx}(\sin x) = \cos x \qquad \dfrac{d}{dx}(\cos x) = -\sin x$
- $\dfrac{d}{dx}(\tan x) = \sec^2 x \qquad \dfrac{d}{dx}(\cot x) = -\csc^2 x$
- $\dfrac{d}{dx}(\sec x) = \sec x \tan x \qquad \dfrac{d}{dx}(\csc x) = -\csc x \cot x$
- $\dfrac{d}{dx}(e^x) = e^x$ — the property that defines $e$
- $\dfrac{d}{dx}(a^x) = a^x \ln a$
- $\dfrac{d}{dx}(\ln x) = \dfrac{1}{x}$
- $\dfrac{d}{dx}(\arcsin x) = \dfrac{1}{\sqrt{1 - x^2}} \qquad \dfrac{d}{dx}(\arctan x) = \dfrac{1}{1 + x^2}$

> [!example] Chain rule in action
> Differentiate $y = \sin(3x^2)$.
>
> The outer function is $\sin(u)$, the inner is $u = 3x^2$. Differentiate each and multiply:
> $$\frac{dy}{dx} = \cos(3x^2) \cdot 6x = 6x\cos(3x^2)$$
> Reading a nested function from the outside in — differentiate the outer shell, keep the inside intact, multiply by the inside's derivative — handles any depth of nesting.

> [!warning] Constants in disguise
> An expression like $g(x) = 5\sqrt{10} - 35$ contains no $x$ at all — it is a constant, and its derivative is exactly $0$. Examiners dress constants in radicals and products to make them look alive. Before differentiating anything, check whether the variable is actually present.

**Implicit differentiation** extends the rules to curves not solved for $y$. Differentiate both sides term by term, treating $y$ as a function of $x$ (so $\frac{d}{dx}(y^2) = 2y\,\frac{dy}{dx}$ by the chain rule), then solve for $\frac{dy}{dx}$. It is the natural route to slopes of circles and conics, and the machinery inside every related-rates problem.

**Higher-order derivatives** iterate the process: differentiate the derivative. The second derivative $\frac{d^2y}{dx^2}$ is the rate of change of the rate of change — acceleration in motion, concavity in graphs.

> [!tip] Slope at a point, fast
> When a question asks for the slope of a curve at a given point, differentiate, substitute the $x$-coordinate, and stop. There is rarely a need to construct the full tangent-line equation unless the question explicitly asks for it.

## Applications of the derivative

### Maxima, minima and optimization

> [!summary]
> A smooth function can only peak or bottom out where its derivative is zero. Find those points, classify them, and the best possible value of anything — area, volume, cost, range — falls out.

At an interior maximum or minimum, the tangent line is horizontal. This turns optimization into a mechanical procedure:

1. **Express the target** (the quantity to maximize or minimize) as a function of one variable — use the constraint given in the problem to eliminate extra variables.
2. **Differentiate and set to zero.** Solutions are the *critical points*.
3. **Classify** each critical point:
   - second derivative positive → concave up → a **minimum**;
   - second derivative negative → concave down → a **maximum**;
   - or simply compare function values when the second derivative is inconvenient.
4. **Check the endpoints** when the variable lives on a closed interval — extremes can hide there.
5. **Answer the question asked** — the optimizing $x$ and the optimal value are different numbers.

> [!example] The classic fence problem
> A farmer has 100 m of fencing for a rectangular pen against a straight river, with no fence needed along the river. What dimensions give the largest area?
>
> Let $x$ be the side perpendicular to the river. The fencing constraint gives the parallel side as $100 - 2x$, so the area is
> $$A(x) = x(100 - 2x) = 100x - 2x^2$$
> Differentiate and set to zero:
> $$A'(x) = 100 - 4x = 0 \quad\Rightarrow\quad x = 25$$
> The second derivative is $A'' = -4 < 0$, confirming a maximum. The pen is $25\ \text{m} \times 50\ \text{m}$ with area $1250\ \text{m}^2$. Note the pattern: constraint eliminates a variable, one derivative, one classification.

The board recycles a short list of optimization families with fresh numbers. Recognizing the family is most of the speed:

- the largest rectangle inscribed in a circle, triangle, or under a curve;
- the open-top box of maximum volume folded from a cut sheet;
- the cylinder of largest volume inscribed in a cone or sphere;
- the tank or container of minimum surface (minimum cost) for a required volume;
- the shortest ladder over a wall, the closest point on a curve to a given point;
- maximum projectile range, achieved at a launch angle of $45^\circ$.

> [!warning] Two habitual traps
> First: report the quantity the question asked for — if the problem wants the maximum *area*, the answer is $A(25) = 1250$, not $x = 25$. Second: confirm the critical point is physically admissible; a negative length that solves the equation solves nothing.

### Related rates

When several time-dependent quantities are tied together by geometry, differentiating the geometric relation with respect to time ties their *rates* together. The procedure is rigid, and following it in order prevents nearly every error:

1. Draw the configuration and name the changing quantities.
2. Write the **geometric relation** that holds at every instant — the Pythagorean theorem, similar triangles, or a volume formula, in almost every case.
3. **Differentiate implicitly with respect to time** $t$.
4. Substitute the instant's values — **only after differentiating**.
5. Solve for the unknown rate.

> [!example] The sliding ladder
> A 5 m ladder leans against a wall; its base is pulled away at $0.4$ m/s. How fast does the top slide down when the base is 3 m out?
>
> The relation at every instant is $x^2 + y^2 = 25$. Differentiate with respect to $t$:
> $$2x\frac{dx}{dt} + 2y\frac{dy}{dt} = 0$$
> At the instant in question $x = 3$, so $y = 4$, and with $\frac{dx}{dt} = 0.4$:
> $$2(3)(0.4) + 2(4)\frac{dy}{dt} = 0 \quad\Rightarrow\quad \frac{dy}{dt} = -0.3\ \text{m/s}$$
> The top descends at $0.3$ m/s — the sign carries the direction.

> [!important] Why the values wait until after differentiation
> Substituting $x = 3$, $y = 4$ into the relation before differentiating freezes the triangle: both sides become constants, every derivative becomes zero, and the problem evaporates. Quantities keep their symbols precisely because they are still changing when the derivative is taken.

The other stock configurations: the conical tank draining (similar triangles link radius to height, collapsing the volume to one variable before differentiating), two vehicles separating at right angles (distance formula), the lengthening shadow (similar triangles again). Two or three families cover nearly every version asked.

### Curve tracing and rectilinear motion

The first two derivatives read a function's shape the way a profile gauge reads a surface:

- $f' > 0$ — rising; $f' < 0$ — falling; $f' = 0$ — a critical point, candidate peak or valley.
- $f'' > 0$ — concave up (holds water); $f'' < 0$ — concave down (sheds water).
- $f''$ changes sign — an **inflection point**, where the curvature reverses.

With intercepts and the asymptotes found from limits, these facts sketch any curve the exam offers, and they answer the frequent direct questions — where a function is increasing, where its inflection point lies, what its extreme value is.

**Rectilinear motion** is the same analysis wearing physical units. For position $s(t)$:

- velocity $v = \dfrac{ds}{dt}$, acceleration $a = \dfrac{dv}{dt}$;
- the particle is momentarily at rest where $v = 0$;
- it speeds up where $v$ and $a$ share a sign, slows where they differ;
- maximum height in projectile motion happens where $v = 0$ — a critical-point problem in disguise.

## Introduction to integration

Differentiation has an inverse problem: given the rate of change, recover the original quantity. Any function $F$ with $F' = f$ is an **antiderivative** of $f$, written

$$\int f(x)\,dx = F(x) + C$$

The constant $C$ appears because every constant differentiates to zero — a whole family of parallel curves shares the same derivative. The power rule runs in reverse:

$$\int x^n\,dx = \frac{x^{n+1}}{n+1} + C \quad (n \neq -1), \qquad \int \frac{dx}{x} = \ln|x| + C$$

The **definite integral** $\int_a^b f(x)\,dx$ answers a different-looking question — the area under the curve between $a$ and $b$, defined as the limit of sums of thin rectangles. The **Fundamental Theorem of Calculus** joins the two ideas into the most consequential equation of the course:

$$\int_a^b f(x)\,dx = F(b) - F(a)$$

Accumulated area is computed by evaluating any antiderivative at the endpoints. Every accumulated quantity in engineering — work from force, distance from velocity, volume from cross-sectional area — rides on this theorem.

> [!example] Where the cone's one-third comes from
> A cone of base radius $r$ and height $h$ has cross-sections of radius $\frac{r}{h}x$ at distance $x$ from the apex. Summing the disk areas:
> $$V = \int_0^h \pi\left(\frac{r}{h}x\right)^2 dx = \frac{\pi r^2}{h^2}\int_0^h x^2\,dx = \frac{\pi r^2}{h^2}\cdot\frac{h^3}{3} = \frac{1}{3}\pi r^2 h$$
> The mensuration fact usually memorized without justification is one short integral.

Techniques of integration and the applications of the definite integral — areas between curves, volumes of revolution, arc length — are the business of Calculus 2.

## Further study

Books, in the order a reviewer would reach for them:

- **Leithold, *The Calculus 7*** — the standard Philippine classroom text; chapters 1-4 cover limits through the Fundamental Theorem in the same order as above.
- **Stewart, *Calculus: Early Transcendentals*** — clearer on applications and graphical intuition; excellent problem sets for optimization and related rates.
- **Love and Rainville, *Differential and Integral Calculus*** — terse and classical; the style board questions descend from.
- **Tiong and Rojas, *1001 Solved Problems in Engineering Mathematics*** — the board-review staple; drill the differential calculus chapter against a timer.

Video, for topics that resist reading:

- **MIT OpenCourseWare 18.01 (Single Variable Calculus)** — the reference lecture treatment of exactly the span above, free.
- **3Blue1Brown, *Essence of Calculus*** — geometric intuition for why the derivative and integral are what they are; watch once before the course and again after.
- **The Organic Chemistry Tutor** — patient worked examples; strongest for drilling limits and differentiation rules alongside practice.
- **Michel van Biezen** — short single-topic lectures; the related-rates and optimization playlists mirror the standard problem families.
- **MATHalino** — Philippine engineering-mathematics site and channel keyed to the local board style.

*Curriculum source: CHED Memorandum Order No. 97, s. 2017 — BSME program.*
