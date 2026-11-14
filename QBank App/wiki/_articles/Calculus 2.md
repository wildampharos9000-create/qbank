# Calculus 2

Integral calculus completes what differential calculus starts. Where the derivative takes a quantity apart into rates, the integral reassembles rates into accumulated quantities — distance out of velocity, work out of force, volume out of cross-sections. The course covers the techniques of integration (integration by parts, trigonometric substitution, partial fractions), improper integrals, the applications of integration (areas, volumes of revolution, arc length, surface area), and closes with sequences, infinite series, and Taylor expansions. Its prerequisite is Calculus 1, and everything rests on the theorem that ended that course: the Fundamental Theorem of Calculus.

The integral is the older half of the subject. Archimedes computed areas and volumes by exhaustion twenty-two centuries ago; Newton and Leibniz mechanized the process by tying it to the antiderivative; Riemann gave the definite integral its modern definition as a limit of rectangle sums. Engineering leans on the result constantly — centroids and moments of inertia in mechanics, work and flow in thermodynamics and fluids, and the series expansions that make hand computation of transcendental functions possible at all.

On the Mechanical Engineer Licensure Examination, integral calculus sits alongside differential calculus in the Mathematics, Engineering Economics and Basic Engineering Services subject (35% of the total grade). The questions favor direct evaluations, areas and volumes of revolution with clean numbers, and the occasional series identity — problems that fall in two or three lines once the right technique is recognized.

## The indefinite integral

> [!summary]
> Integration reverses differentiation: find $F$ whose derivative is the given $f$, and attach the constant $C$ that differentiation erased. Fluency here is a prerequisite for every technique that follows.

The basic catalog, each entry the reverse of a differentiation rule:

- $\displaystyle\int x^n\,dx = \frac{x^{n+1}}{n+1} + C \quad (n \neq -1)$
- $\displaystyle\int \frac{dx}{x} = \ln|x| + C$
- $\displaystyle\int e^x\,dx = e^x + C \qquad \int a^x\,dx = \frac{a^x}{\ln a} + C$
- $\displaystyle\int \sin x\,dx = -\cos x + C \qquad \int \cos x\,dx = \sin x + C$
- $\displaystyle\int \sec^2 x\,dx = \tan x + C \qquad \int \csc^2 x\,dx = -\cot x + C$
- $\displaystyle\int \frac{dx}{\sqrt{1 - x^2}} = \arcsin x + C \qquad \int \frac{dx}{1 + x^2} = \arctan x + C$

**Substitution** extends the catalog to composite integrands: set $u$ equal to the inner function, trade $dx$ for $du$, and the integral collapses to a catalog entry. It is the chain rule run backward, and it is always the first technique to try.

> [!warning] The constant is part of the answer
> An indefinite integral without $+C$ is marked wrong on principle — the antiderivative is a family of curves, not one curve. Definite integrals drop the constant because it cancels in $F(b) - F(a)$.

## Techniques of integration

> [!summary]
> Three techniques crack the integrands substitution cannot: parts trades one integral for an easier one, trigonometric substitution eliminates radicals, and partial fractions split rational functions into catalog pieces.

### Integration by parts

The product rule run backward:

$$\int u\,dv = uv - \int v\,du$$

Choose $u$ as the factor that *simplifies* when differentiated, $dv$ as the factor that integrates cleanly. The mnemonic **LIATE** (Logarithmic, Inverse trig, Algebraic, Trigonometric, Exponential) orders the candidates for $u$ from best to worst.

> [!example] A standard parts integral
> Evaluate $\displaystyle\int x e^x\,dx$.
>
> Take $u = x$ (algebraic — it dies after one derivative) and $dv = e^x dx$:
> $$u = x,\quad du = dx, \qquad v = e^x$$
> $$\int x e^x\,dx = x e^x - \int e^x\,dx = x e^x - e^x + C = (x - 1)e^x + C$$
> Differentiating the answer reproduces $x e^x$ — the check costs five seconds and catches sign slips.

### Trigonometric substitution

Radicals of quadratic expressions vanish under the right trigonometric identity:

- $\sqrt{a^2 - x^2}$ — substitute $x = a\sin\theta$, using $1 - \sin^2\theta = \cos^2\theta$
- $\sqrt{a^2 + x^2}$ — substitute $x = a\tan\theta$, using $1 + \tan^2\theta = \sec^2\theta$
- $\sqrt{x^2 - a^2}$ — substitute $x = a\sec\theta$, using $\sec^2\theta - 1 = \tan^2\theta$

The pattern is worth reading aloud once: each substitution matches the sign structure of its radical to a Pythagorean identity. After integrating in $\theta$, a reference right triangle converts the answer back to $x$.

### Partial fractions

A proper rational function splits into a sum of simpler fractions, one per factor of the denominator:

$$\frac{7x - 1}{(x-1)(x+2)} = \frac{A}{x-1} + \frac{B}{x+2}$$

Multiply through and match coefficients (or substitute the roots directly): here $A = 2$, $B = 5$, and each piece integrates to a logarithm. Repeated factors contribute one term per power; irreducible quadratic factors take $\dfrac{Bx + C}{x^2 + bx + c}$ numerators and lead to logarithms and arctangents. Improper fractions are divided out first.

## The definite integral and its applications

> [!summary]
> The Fundamental Theorem turns accumulation problems into two evaluations: $\int_a^b f\,dx = F(b) - F(a)$. Geometry supplies the integrand — a strip of area, a disk of volume, a sliver of arc — and the integral adds the pieces.

### Areas between curves

The area between an upper curve $y_u$ and a lower curve $y_l$ from $a$ to $b$:

$$A = \int_a^b \big(y_u - y_l\big)\,dx$$

Find the intersection points first — they are the limits. When curves cross inside the interval, split the integral at the crossing or the signed areas cancel.

### Volumes of revolution

Rotating a plane region about an axis sweeps a solid, and two slicing strategies cover every case:

- **Disk / washer** (slices perpendicular to the axis): $V = \pi\displaystyle\int_a^b \big(R^2 - r^2\big)\,dx$, with $R$ the outer and $r$ the inner radius ($r = 0$ for a solid disk)
- **Cylindrical shells** (slices parallel to the axis): $V = 2\pi\displaystyle\int_a^b x\,h(x)\,dx$, radius times height per shell

Choose the method whose slices avoid solving the curve for the awkward variable.

> [!example] A disk-method volume
> The region under $y = \sqrt{x}$ from $x = 0$ to $x = 4$ rotates about the $x$-axis. Find the volume.
>
> Each slice is a solid disk of radius $y = \sqrt{x}$:
> $$V = \pi\int_0^4 \left(\sqrt{x}\right)^2 dx = \pi\int_0^4 x\,dx = \pi\left[\frac{x^2}{2}\right]_0^4 = 8\pi \approx 25.13$$

### Arc length and surface area

For a curve $y = f(x)$ from $a$ to $b$:

- arc length: $\displaystyle L = \int_a^b \sqrt{1 + \left(\frac{dy}{dx}\right)^2}\,dx$
- surface of revolution about the $x$-axis: $\displaystyle S = 2\pi\int_a^b y\sqrt{1 + \left(\frac{dy}{dx}\right)^2}\,dx$

Both come from the Pythagorean theorem applied to an infinitesimal step $ds = \sqrt{dx^2 + dy^2}$ — the same right triangle, integrated.

## Improper integrals

An integral is improper when a limit of integration is infinite or the integrand blows up inside the interval. Both cases are handled the same way: replace the offending endpoint with a variable, integrate, and take the limit.

$$\int_1^\infty \frac{dx}{x^2} = \lim_{b \to \infty}\left[-\frac{1}{x}\right]_1^b = \lim_{b \to \infty}\left(1 - \frac{1}{b}\right) = 1$$

A finite answer means the integral **converges**; an unbounded one means it **diverges**. The benchmark family: $\int_1^\infty x^{-p}\,dx$ converges exactly when $p > 1$ — the $p$-test.

Improper integrals are not a curiosity. The Laplace transforms that solve differential equations later in the program are improper integrals by construction, $\mathcal{L}\{f\} = \int_0^\infty e^{-st} f(t)\,dt$, and radiation view factors, probability distributions, and settling-time calculations all integrate to infinity. The mechanics stay the same in every case: integrate to a variable endpoint, then let the endpoint run.

> [!warning] A hidden blow-up inside the interval
> $\int_{-1}^{1} \frac{dx}{x^2}$ looks harmless, but the integrand is unbounded at $x = 0$ inside the interval. Splitting at the singularity shows each half diverges — the integral does not exist, even though blind evaluation of $[-1/x]$ at the endpoints produces the finite-looking $-2$. Always scan the interval for singularities before integrating.

## Infinite series

> [!summary]
> An infinite series adds infinitely many terms and asks whether the running total settles. Convergence tests answer the question; power series turn functions into polynomials a calculator can evaluate.

A series $\sum a_n$ converges when its partial sums approach a limit. The working test kit:

- **Divergence test**: if $a_n \not\to 0$, the series diverges (the converse says nothing).
- **Geometric series**: $\sum a r^{n}$ converges to $\dfrac{a}{1-r}$ exactly when $|r| < 1$.
- **p-series**: $\sum \dfrac{1}{n^p}$ converges when $p > 1$; the harmonic series ($p = 1$) diverges.
- **Ratio test**: if $\lim\left|\dfrac{a_{n+1}}{a_n}\right| = L$, the series converges for $L < 1$, diverges for $L > 1$.

A **power series** builds a function from powers of $x$; **Taylor and Maclaurin series** are the systematic recipe:

$$f(x) = \sum_{n=0}^{\infty} \frac{f^{(n)}(a)}{n!}(x - a)^n$$

with the Maclaurin case at $a = 0$. Three expansions cover most exam appearances:

$$e^x = 1 + x + \frac{x^2}{2!} + \frac{x^3}{3!} + \cdots \qquad
\sin x = x - \frac{x^3}{3!} + \frac{x^5}{5!} - \cdots \qquad
\cos x = 1 - \frac{x^2}{2!} + \frac{x^4}{4!} - \cdots$$

These are the polynomials inside every calculator, and the reason small-angle approximations like $\sin\theta \approx \theta$ work: they are Taylor series cut after the first term.

## Further study

Books, in the order a reviewer would reach for them:

- **Leithold, *The Calculus 7*** — chapters 4-9 carry the integral calculus above in the standard classroom sequence.
- **Stewart, *Calculus: Early Transcendentals*** — the clearest treatment of solids of revolution and series; strong figures.
- **Love and Rainville, *Differential and Integral Calculus*** — terse, classical, and close to the board's phrasing.
- **Tiong and Rojas, *1001 Solved Problems in Engineering Mathematics*** — drill the integral calculus chapter under time.

Video, for topics that resist reading:

- **MIT OpenCourseWare 18.01** — the second half of the course covers techniques, applications, and series in full lectures.
- **3Blue1Brown, *Essence of Calculus*** — the integration and Taylor-series episodes give the geometric picture behind the formulas.
- **The Organic Chemistry Tutor** — long worked-example playlists on every technique of integration.
- **MATHalino** — Philippine board-style solved problems on areas, volumes, and series.

*Curriculum source: CHED Memorandum Order No. 97, s. 2017 — BSME program.*
