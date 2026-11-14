# General Mathematics

Engineering runs on a compact core of mathematics that predates calculus: algebra, progressions, trigonometry, mensuration, and coordinate geometry. These are the tools for expressing physical relationships, sizing real objects, and solving for unknowns — the working vocabulary that thermodynamics, mechanics, and machine design all assume without comment. The material traces back further than any other part of the curriculum: Babylonian clay tablets carry quadratic problems, Euclid organized geometry into a deductive system around 300 BC, and the word *algebra* comes from al-Khwarizmi's ninth-century treatise on restoring and balancing equations.

In the Mechanical Engineer Licensure Examination, this foundational mathematics anchors the Mathematics, Engineering Economics and Basic Engineering Services subject, worth 35% of the total grade — and it supplies more questions than calculus itself. The exam's style rewards pattern recognition: the same handful of problem families return year after year with fresh numbers, so the sensible preparation is to master each family's setup until it is automatic, then drill for speed. A general weighted average of 70% with no subject below 50% is required to pass, which makes this high-volume subject the most reliable place to bank points.

## Algebra and equations

> [!summary]
> Algebra manipulates unknown quantities by the same rules as known ones. Nearly every algebra question on the exam is one of four moves: set up a proportion, solve a polynomial, translate words into equations, or apply the laws of exponents and logarithms.

### Ratio, proportion and variation

A **ratio** compares two quantities by division. A **proportion** states that two ratios are equal:

$$\frac{a}{b} = \frac{c}{d} \quad\Longleftrightarrow\quad ad = bc$$

The cross-product rule on the right does most of the work — one multiplication turns any proportion into an ordinary equation.

**Variation** statements translate directly into equations with a constant of proportionality $k$:

- *y varies directly as x*: $y = kx$
- *y varies inversely as x*: $y = \dfrac{k}{x}$
- *y varies jointly as x and z*: $y = kxz$
- combined variation: $y = \dfrac{kx}{z}$

The solving procedure is always the same two steps: **use the first data set to find $k$, then answer the question with the second.** Physical laws are variation statements in disguise — Hooke's law is direct variation, Boyle's law is inverse, Newton's gravitation is combined with an inverse square — which is why examiners treat variation as engineering literacy.

> [!example] Inverse variation with a twist
> If 8 workers can finish a job in 15 days, how long will 10 workers take?
>
> Worker-days is the invariant: $8 \times 15 = 120$ worker-days of effort exist in the job. Ten workers therefore need
> $$t = \frac{120}{10} = 12 \text{ days}$$
> Deciding **which quantity stays constant** — the product (inverse variation) or the quotient (direct) — is the entire difficulty. More workers, fewer days: the product is fixed.

> [!warning] Squares change the scaling
> "$y$ varies directly as the **square** of $x$" means $y = kx^2$ — doubling $x$ **quadruples** $y$. Examiners write the square into the words and count on haste to miss it.

### Equations, roots and polynomials

A polynomial equation of degree $n$ has exactly $n$ roots, counting multiplicity — the Fundamental Theorem of Algebra. For the quadratic $ax^2 + bx + c = 0$:

$$x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}$$

The expression under the radical, the **discriminant** $D = b^2 - 4ac$, classifies the roots before any solving:

- $D > 0$ — two distinct real roots;
- $D = 0$ — one repeated real root;
- $D < 0$ — a conjugate pair of complex roots.

Two shortcuts answer many questions with no solving at all. For a quadratic, the **sum of the roots** is $-\dfrac{b}{a}$ and the **product of the roots** is $\dfrac{c}{a}$ — Vieta's formulas.

> [!example] Sum of roots, no quadratic formula needed
> What is the sum of the roots of $2x^2 + 5x + 5 = 0$?
>
> $$x_1 + x_2 = -\frac{b}{a} = -\frac{5}{2} = -2.5$$
> The roots themselves are complex ($D = 25 - 40 < 0$), but their sum is real and immediate. Reading the question before reflexively solving saves a minute.

The **remainder theorem** says dividing a polynomial $f(x)$ by $(x - r)$ leaves remainder $f(r)$; the **factor theorem** is the case $f(r) = 0$, which makes $(x - r)$ a factor. **Synthetic division** carries out the division in one line of arithmetic and is the fastest route to evaluating polynomials and hunting rational roots under time pressure.

### Word problems

Word problems test translation, not computation. The reliable method is rigid: **define variables with units, write one equation per stated fact, solve, check against the words.** Each classical family has one governing idea.

- **Age problems.** Age *differences* never change. "Five years ago" subtracts five from every person in the problem.
- **Work problems.** Rates add. A pipe that fills a tank in 4 hours works at $\frac{1}{4}$ tank per hour; two workers finishing alone in $a$ and $b$ hours finish together in $t$ where $\frac{1}{t} = \frac{1}{a} + \frac{1}{b}$.
- **Mixture problems.** Track the pure substance, not the mixture: $V_1 c_1 + V_2 c_2 = (V_1 + V_2)\,c$.
- **Motion problems.** $d = vt$, with relative speed doing the real work — speeds add for approach, subtract for pursuit.
- **Digit problems.** A two-digit number with tens digit $t$ and units digit $u$ is $10t + u$; reversed, it is $10u + t$.

> [!example] A work problem, start to finish
> Pipe A fills a tank in 6 hours; pipe B fills it in 4. With both open, how long to fill the tank?
>
> Rates add:
> $$\frac{1}{t} = \frac{1}{6} + \frac{1}{4} = \frac{2 + 3}{12} = \frac{5}{12}
> \quad\Rightarrow\quad t = \frac{12}{5} = 2.4 \text{ hours}$$
> The answer must be shorter than the faster pipe alone (4 h) — a one-second sanity check that catches inverted setups.

> [!tip] The setup is the answer
> Board word problems are built to fall in one equation with one unknown. If the setup produces three equations, a fact in the words was missed — reread before grinding algebra.

### Logarithms and exponents

A logarithm **is** an exponent: $\log_b x = y$ means $b^y = x$. Everything else follows from the exponent laws:

- $\log_b(MN) = \log_b M + \log_b N$
- $\log_b\left(\dfrac{M}{N}\right) = \log_b M - \log_b N$
- $\log_b(M^p) = p\,\log_b M$
- change of base: $\log_b x = \dfrac{\ln x}{\ln b}$
- anchors: $\log_b b = 1$, $\log_b 1 = 0$

Two bases matter in practice. Base 10 runs the decibel, pH, and earthquake-magnitude scales; base $e$ governs anything that grows or decays at a rate proportional to itself — compound interest, radioactive decay, RC circuits, all through $e^{rt}$.

> [!example] Solving an exponential equation
> Solve $3^{x} = 20$.
>
> Take logarithms of both sides and pull the exponent down:
> $$x \ln 3 = \ln 20 \quad\Rightarrow\quad x = \frac{\ln 20}{\ln 3} = \frac{2.9957}{1.0986} \approx 2.727$$
> Any base works as long as both sides use the same one — the calculator's ln button settles it.

## Sequences, series and progressions

> [!summary]
> A progression is a list of numbers built by a fixed rule; a series is its sum. Identify what stays constant between consecutive terms — a difference, a ratio, or a reciprocal pattern — and the formulas do the rest.

### Arithmetic progressions

The **common difference** $d$ is constant. With first term $a_1$:

- $n$th term: $a_n = a_1 + (n-1)d$
- sum of $n$ terms: $S_n = \dfrac{n}{2}(a_1 + a_n) = \dfrac{n}{2}\big(2a_1 + (n-1)d\big)$

The sum formula is $n$ copies of the *average term* — pair the first with the last, the second with the second-to-last, and every pair totals the same. Board questions hide arithmetic progressions in words: theater seats increasing per row, pipe layers in a stack, salaries stepping by a fixed raise. The tell is a fixed *amount* of increase.

> [!example] Pipes in a stack
> Pipes are stacked with 20 in the bottom row, 19 in the next, and so on to a single pipe on top. How many pipes are in the stack?
>
> Arithmetic series with $a_1 = 20$, $a_n = 1$, $n = 20$:
> $$S = \frac{n}{2}(a_1 + a_n) = \frac{20}{2}(20 + 1) = 210$$

### Geometric and harmonic progressions

In a **geometric progression** the **common ratio** $r$ is constant:

- $n$th term: $a_n = a_1 r^{\,n-1}$
- sum of $n$ terms: $S_n = a_1\dfrac{1 - r^n}{1 - r} \quad (r \neq 1)$
- infinite sum, when $|r| < 1$: $S_\infty = \dfrac{a_1}{1 - r}$

The infinite-sum formula prices repeating decimals, total bounce distances, and the multiplier effect in economics. Growth by a fixed *percentage* is geometric — the mathematics of compound interest met again in engineering economics.

A **harmonic progression** is a sequence whose reciprocals form an arithmetic progression. Questions rarely go past finding a term: take reciprocals, work the arithmetic progression, take the reciprocal again.

> [!warning] Percent steps are ratios, not differences
> A salary scale where each level is "5% greater than the one below" is **geometric** with $r = 1.05$, not arithmetic with $d$ = 5% of the base. Percentage language always signals a ratio.

## Trigonometry

> [!summary]
> Trigonometry converts between angles and lengths. Force resolution, phasors, gear geometry — all of it reduces to sine and cosine, and the board tests the conversions, the identities, and the two laws that solve any triangle.

### Angles and angular measure

Four units of angle share the circle, and conversion between them is pure proportion:

- **degree** — $360$ per revolution
- **radian** — $2\pi$ per revolution; defined so that arc length $s = r\theta$
- **gradian (gon)** — $400$ per revolution, from surveying
- **mil** — $6400$ per revolution, from artillery, sized so one mil subtends about one meter at one kilometer

$$1 \text{ rad} = \frac{180}{\pi} \approx 57.296^\circ$$

> [!example] Mils to degrees
> Convert 4800 mils to degrees.
> $$4800 \text{ mils} \times \frac{360^\circ}{6400 \text{ mils}} = 270^\circ$$
> The mil count and the degree count are proportional; the ratio $\frac{360}{6400} = 0.05625$ converts in one multiplication.

The radian is not merely a convention. It is the unit that makes arc length and angle numerically interchangeable, and every calculus formula involving trigonometric functions is true only in radians. Angular speed arrives in rpm but computes in rad/s; the factor is worth memorizing outright:

$$\omega\,[\text{rad/s}] = \frac{2\pi N}{60}, \quad N \text{ in rpm}$$

### Trigonometric functions and identities

On a right triangle, $\sin\theta$ = opposite/hypotenuse, $\cos\theta$ = adjacent/hypotenuse, $\tan\theta$ = opposite/adjacent, with cosecant, secant, and cotangent as their reciprocals. The unit circle extends all six to every angle. The working identity list is short:

- Pythagorean: $\sin^2\theta + \cos^2\theta = 1$, with divided forms $1 + \tan^2\theta = \sec^2\theta$ and $1 + \cot^2\theta = \csc^2\theta$
- sum and difference: $\sin(A \pm B) = \sin A\cos B \pm \cos A \sin B$, $\cos(A \pm B) = \cos A\cos B \mp \sin A \sin B$
- double angle: $\sin 2\theta = 2\sin\theta\cos\theta$, $\cos 2\theta = \cos^2\theta - \sin^2\theta$

For triangles that are not right triangles, two laws finish the job:

- **Sine law**: $\dfrac{a}{\sin A} = \dfrac{b}{\sin B} = \dfrac{c}{\sin C}$ — use with a known side-angle pair.
- **Cosine law**: $c^2 = a^2 + b^2 - 2ab\cos C$ — use with two sides and the included angle. Set $C = 90^\circ$ and it collapses to the Pythagorean theorem, which is the sanity check to remember it by.

A polygon fact that recurs constantly: each interior angle of a regular $n$-gon is $\dfrac{(n-2)\,180^\circ}{n}$ — for a pentagon, $\dfrac{3 \times 180^\circ}{5} = 108^\circ$.

## Plane and solid geometry (mensuration)

> [!summary]
> Mensuration is the geometry a working engineer actually uses — areas, perimeters, volumes. The formulas are a catalog to be commanded, and the exam's twists are composite shapes, unit discipline, and scaling.

### Plane figures

The area catalog:

- triangle: $A = \frac{1}{2}bh$, or Heron's formula $A = \sqrt{s(s-a)(s-b)(s-c)}$ with $s = \frac{a+b+c}{2}$
- parallelogram: $A = bh$; trapezoid: $A = \frac{1}{2}(b_1 + b_2)\,h$
- circle: $C = 2\pi r$, $A = \pi r^2$
- circular sector: $A = \frac{1}{2}r^2\theta$ ($\theta$ in radians); circular segment: sector minus triangle
- regular $n$-gon with side $s$ and apothem $a$: $A = \frac{1}{2} \times \text{perimeter} \times a$

**Composite figures are handled by decomposition** — cut the shape into primitives, add and subtract. The shaded-region problem (a square minus quarter circles, an annulus, an inscribed circle) is always subtraction, never a new formula. The circular segment is the standard route to partially-filled horizontal tank problems.

### Solids and volumes

The volume catalog, by family:

- prism / cylinder: $V = A_{base}\,h$
- pyramid / cone: $V = \frac{1}{3}A_{base}\,h$
- sphere: $V = \frac{4}{3}\pi r^3$, surface $A = 4\pi r^2$
- frustum of a cone or pyramid: $V = \frac{h}{3}\left(A_1 + A_2 + \sqrt{A_1 A_2}\right)$
- prismatoid (general): $V = \frac{h}{6}\left(A_{top} + 4A_{mid} + A_{bot}\right)$

The prismatoid formula generalizes nearly all of the others and is mensuration's version of Simpson's rule. Two more facts do heavy exam duty:

- **Displacement**: an irregular solid's volume equals the fluid volume it displaces; packed objects leave the container volume minus their total volume as void.
- **Scaling**: similar solids scale volumes as the **cube** of the linear ratio, areas as the **square**. Doubling a tank's diameter multiplies its capacity by eight.

> [!example] Marbles in a box — unit discipline
> A cubical box measures 50.8 mm on a side and holds eight identical marbles, each 25.4 mm in diameter, tightly packed. What void volume remains, in cubic centimeters?
>
> Work in centimeters from the start: the box is $5.08$ cm on a side, each marble has radius $1.27$ cm.
> $$V_{box} = 5.08^3 = 131.10 \text{ cm}^3 \qquad
> V_{marbles} = 8 \times \frac{4}{3}\pi (1.27)^3 = 68.64 \text{ cm}^3$$
> $$V_{void} = 131.10 - 68.64 = 62.5 \text{ cm}^3$$
> Converting **before** cubing is the entire game: $1\ \text{cm}^3 = 1000\ \text{mm}^3$, so a lengths-in-mm slip inflates the answer a thousandfold.

> [!warning] The one-third belongs to points
> Cones and pyramids carry the $\frac{1}{3}$ because they taper to a point; frustums do not taper to a point and take the three-term frustum formula instead. Using $\frac{1}{3}A h$ on a bucket is a classic mis-key.

## Analytic geometry

> [!summary]
> Coordinates turn geometry into algebra: every curve becomes an equation, every geometric question a computation. Distance, slope, and the conic catalog cover the exam's demands.

### Coordinates and distance

For points $(x_1, y_1)$ and $(x_2, y_2)$:

- distance: $d = \sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2}$ — the Pythagorean theorem in coordinates
- midpoint: $\left(\dfrac{x_1 + x_2}{2},\ \dfrac{y_1 + y_2}{2}\right)$

Small tools, but they open larger problems — a circle's radius from center and a point, a polygon's side from its vertices.

### Lines and slopes

The **slope** $m = \dfrac{y_2 - y_1}{x_2 - x_1}$ measures steepness as rise over run. The useful forms of a line:

- slope-intercept: $y = mx + b$
- point-slope: $y - y_1 = m(x - x_1)$
- general: $Ax + By + C = 0$

**Parallel lines share slope; perpendicular slopes multiply to $-1$.** The distance from point $(x_0, y_0)$ to the line $Ax + By + C = 0$ is the formula this cluster most often demands:

$$d = \frac{|Ax_0 + By_0 + C|}{\sqrt{A^2 + B^2}}$$

An equation of the form $y = a_1 + a_2 x$ — however the constants are dressed — is a **straight line**; recognizing standard forms on sight is tested directly.

### Conic sections

Slicing a cone with a plane yields four curves, and each is a second-degree equation classified at a glance in the axis-aligned cases the exam uses:

- both squared terms, equal coefficients — **circle**: $(x-h)^2 + (y-k)^2 = r^2$
- both squared terms, same sign, unequal — **ellipse**: $\dfrac{x^2}{a^2} + \dfrac{y^2}{b^2} = 1$
- one squared term — **parabola**: $y^2 = 4px$ (or $x^2 = 4py$)
- squared terms of opposite sign — **hyperbola**: $\dfrac{x^2}{a^2} - \dfrac{y^2}{b^2} = 1$

Each has a locus definition that questions quote verbatim: the **parabola** is equidistant from focus and directrix (headlight reflectors, projectile paths); the **ellipse** keeps the *sum* of focal distances constant (orbits, whispering galleries); the **hyperbola** keeps the *difference* constant (navigation, cooling-tower profiles). **Completing the square** reduces any given equation to standard form and reads off center, vertices, and foci.

> [!example] Classify and locate
> Identify the conic $x^2 + y^2 - 6x + 4y - 12 = 0$ and find its center and radius.
>
> Equal coefficients on both squared terms: a circle. Complete the square in each variable:
> $$(x^2 - 6x + 9) + (y^2 + 4y + 4) = 12 + 9 + 4$$
> $$(x - 3)^2 + (y + 2)^2 = 25$$
> Center $(3, -2)$, radius $5$. The same two completions handle every conic reduction on the exam.

## Further study

Books, in the order a reviewer would reach for them:

- **Tiong and Rojas, *1001 Solved Problems in Engineering Mathematics*** — the board-review staple; the algebra, trigonometry, and geometry chapters mirror the families above. Drill against a timer.
- **Capote and Mandawe, *Engineering Mathematics*** volumes — formula-dense references organized the way review centers teach.
- **Swokowski and Cole, *Algebra and Trigonometry with Analytic Geometry*** — the standard classroom treatment when a full re-derivation is wanted.
- **Kern and Bland, *Solid Mensuration with Proofs*** — the classic source for the solid-geometry catalog, frustums and prismatoids included.

Video, for topics that resist reading:

- **The Organic Chemistry Tutor** — systematic worked examples across algebra, trigonometry, and geometry; ideal drill-alongside material.
- **MATHalino** — Philippine engineering-mathematics site and channel keyed to the local board style; strongest on mensuration and progressions.
- **Michel van Biezen** — short single-topic lectures; the trigonometry and conic-section playlists are tight and complete.
- **Professor Leonard** — full-length lectures when a topic needs rebuilding from the ground up.
