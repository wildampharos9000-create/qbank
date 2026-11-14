# Numerical Methods

Most engineering equations cannot be solved by algebra — only approached by arithmetic, repeated until the answer stops moving. Numerical methods is the discipline of that repetition: finding roots by iteration, solving linear systems at scale, fitting and interpolating data, integrating what has no antiderivative, and marching differential equations forward step by step, with error itself treated as a quantity to be estimated and controlled.

The subject is older than the computer — Newton iterated roots by hand, Euler stepped orbits, Gauss eliminated unknowns for geodesy — but the machine transformed drudgery into method. Every finite-element stress plot, CFD simulation, and process solver in modern practice is one of a handful of classical algorithms industrialized; knowing them at hand scale is what separates using such software from trusting it blindly. The world's benchmark curricula thread this material through the entire degree, which is precisely why it earns a supplementary place in a board-oriented ladder: the exam touches it lightly, the profession leans on it daily.

What follows keeps each method at working depth — the idea, the formula, one turn of the crank — with the calculus and linear algebra already banked in earlier pages doing the heavy lifting.

## Roots, systems and interpolation

> [!summary]
> Iteration replaces solving: guess, improve, repeat. Root finders improve a guess at a zero; elimination and iteration solve simultaneous equations; interpolation reads between tabulated rows.

### Root finding

An equation rearranged to $f(x) = 0$ surrenders to iteration. **Bisection** brackets a sign change and halves the interval — slow, unconditionally safe, gaining one binary digit per step. **Newton-Raphson** rides the tangent line:

$$x_{n+1} = x_n - \frac{f(x_n)}{f'(x_n)}$$

— doubling correct digits per iteration near a root (quadratic convergence), at the price of a derivative and honest starting point; it is the iteration inside every calculator's solver and the load-flow programs of power systems. The **secant method** replaces the derivative with a finite difference when $f'$ is awkward. Failure modes are part of the syllabus: Newton diverges from poor starts, cycles on some shapes, and shoots to infinity at flat spots — the reason production codes bracket first and polish with Newton after.

> [!example] Newton-Raphson on a familiar constant
> Solve $x^2 - 2 = 0$ from $x_0 = 1.5$:
> $$x_1 = 1.5 - \frac{1.5^2 - 2}{2(1.5)} = 1.5 - \frac{0.25}{3} = 1.4167 \qquad
> x_2 = 1.4167 - \frac{0.0069}{2.8333} = 1.41422$$
> Two iterations deliver $\sqrt{2}$ to five figures — the doubling of correct digits visible between steps, and the same scheme handles friction factors and depth-of-flow equations that have no closed form at all.

### Linear systems

The matrix chapter's $Ax = b$ meets scale. **Gaussian elimination** with partial pivoting is the direct workhorse (the pivot swap that tames round-off was flagged in the mathematics page); LU factorization stores the elimination for reuse against many right-hand sides — the situation of one structure under many load cases. **Iterative methods** — Jacobi and **Gauss-Seidel** — sweep the equations repeatedly, updating each unknown from the current others, and win on the huge sparse systems finite-element meshes produce; diagonal dominance is the classical guarantee they settle. Condition number closes the topic honestly: some systems amplify input error a thousandfold no matter the algorithm, and recognizing an ill-conditioned problem matters more than polishing its solution.

### Interpolation and curve fitting

Tables answer only at their own rows; interpolation answers between them. **Linear interpolation** — the steam-table skill formalized — is exact for straight behavior and the exam's default. **Lagrange** and **Newton divided-difference** polynomials pass exactly through any $n$ points; splines chain low-order pieces to avoid the wiggle high-order polynomials develop. Distinct from all of these, **least-squares fitting** (the regression of the data-analysis page) deliberately does *not* pass through scattered points — interpolation trusts the data exactly, fitting trusts its trend — and choosing the wrong philosophy for the data at hand — forcing a polynomial through noise, or smoothing away exact calibration points — is the standing conceptual error of the whole topic.

## Integration, differential equations and error

> [!summary]
> Areas come from weighted sums of samples; differential equations advance by repeated small steps; and every answer carries truncation and round-off error whose balance sets the step size.

### Numerical integration

Sampled integrands sum by rule. The **trapezoidal rule** joins samples with straight lines; **Simpson's one-third rule** fits parabolas through triples and gains two orders of accuracy for the same points:

$$\int_a^b f\,dx \approx \frac{h}{3}\left[f_0 + 4f_1 + 2f_2 + 4f_3 + \cdots + f_n\right], \qquad h = \frac{b-a}{n}\ (n\ \text{even})$$

— the 1-4-2-4-1 weights worth committing to memory, since the mensuration chapter's prismatoid formula is exactly this rule wearing volume clothes. Simpson's three-eighths variant handles leftover intervals; Gauss quadrature places the samples optimally when the integrand can be evaluated anywhere. Indicated-diagram areas, flow from velocity traverses, and energy from measured power are the plant's daily integrals, computed exactly this way.

> [!example] Trapezoid against Simpson
> Velocity samples across a duct at five equally spaced points: 0, 6, 8, 6, 0 m/s over a 0.4 m width ($h = 0.1$).
> $$\text{Trapezoid: } 0.1\left[\tfrac{0}{2} + 6 + 8 + 6 + \tfrac{0}{2}\right] = 2.00 \qquad
> \text{Simpson: } \frac{0.1}{3}\left[0 + 4(6) + 2(8) + 4(6) + 0\right] = 2.13\ \text{m}^2/\text{s}$$
> The parabolic rule credits the rounded profile the straight chords shave off — a 6% difference that scales directly into the flow measurement.

### Ordinary differential equations

An initial-value problem $\dfrac{dy}{dt} = f(t, y)$, $y(0)$ known, advances by steps. **Euler's method** takes the slope where it stands:

$$y_{n+1} = y_n + h\,f(t_n, y_n)$$

— transparent, first-order, and error-prone at practical step sizes. The **fourth-order Runge-Kutta** method samples the slope four times per step and averages with 1-2-2-1 weights, buying four orders of accuracy and the status of default workhorse in every simulation package. Stability joins accuracy as a constraint: too large a step makes a stiff system's solution explode numerically even though the true solution decays — the thermal and control transients of earlier pages are exactly such systems, and "reduce the step size" is the first remedy every solver manual prescribes.

> [!example] One Euler step, one RK4 comparison
> Cool a body by $\dfrac{dT}{dt} = -0.5(T - 25)$ from $T = 95$°C with step $h = 1$ s. Euler:
> $$T_1 = 95 + 1 \times (-0.5)(95 - 25) = 95 - 35 = 60\ °C$$
> The exact solution gives $T(1) = 25 + 70e^{-0.5} = 67.5$°C — Euler overshot by 7.5 degrees because it rode the initial steep slope the whole step. RK4's four slope samples land at 67.46°C with the same step size; Euler needs steps ten times smaller to match. One computation, and the reason every solver defaults to Runge-Kutta is on the table.

> [!info] Where the classroom methods went industrial
> The **finite element method** is the linear-systems section at scale: a structure meshed into thousands of elements produces exactly the sparse $Kx = F$ stiffness system Gauss-Seidel's descendants solve, with the strength-of-materials chapter supplying each element's physics. **CFD** marches the fluid equations by the time-stepping logic of the ODE section; process simulators iterate flowsheets by root-finding on the recycle streams. None of the packages introduce new mathematics — they introduce bookkeeping at heroic scale, which is why the hand-sized versions above remain the honest way to understand what the license fee purchases.

### Error and the habits of trust

Two error species compete. **Truncation error** comes from the method — chopping the Taylor series — and shrinks with step size; **round-off error** comes from finite machine digits and *grows* as steps multiply. Their sum has a minimum: beyond it, refining the step makes answers worse, the counterintuitive fact that closes the subject. Working habits follow: halve the step and compare (a stable pair of answers is the practical convergence test), check magnitudes against hand estimates, and respect significant figures as the round-off budget. These are the numerical cousins of the estimate-first habits the measurement page taught — and the professional justification is identical: the software will not warn when it is confidently wrong, so the engineer must know how to catch it being so.

> [!warning] Convergence is not correctness
> An iteration that settles has answered *some* equation — not necessarily the intended one. Newton polishing the wrong root, Gauss-Seidel converging on an ill-posed model, RK4 tracking a mistyped equation beautifully: each is precise nonsense. The model check — units, limits, physical sense — outranks the residual check, always.

## Further study

Books, in the order a reviewer would reach for them:

- **Chapra and Canale, *Numerical Methods for Engineers*** — the standard text; every section above is a chapter.
- **Chapra, *Applied Numerical Methods with MATLAB/Python*** — the same material with executable examples.
- **Press et al., *Numerical Recipes*** — the practitioner's classic on what actually works.
- **Schaum's *Numerical Analysis*** — drill problems at hand scale.

Video, for topics that resist reading:

- **3Blue1Brown (Newton's method, Taylor series)** — the geometry under the iterations.
- **NPTEL Numerical Methods** — full derivations and error analysis.
- **Steve Brunton** — numerical ODEs and engineering computation with modern polish.
- **The Organic Chemistry Tutor (numerical integration)** — Simpson and trapezoid drills.

*Supplementary area — beyond CMO 97 s. 2017, per benchmark-curriculum cross-reference.*
