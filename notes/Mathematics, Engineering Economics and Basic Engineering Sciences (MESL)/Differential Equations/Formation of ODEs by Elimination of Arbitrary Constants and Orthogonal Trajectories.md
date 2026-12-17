---
type: reading-pack
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Differential Equations
semester: 2nd Year - 1st Semester
topic: "Differential equations"
subtopic:
  - "Types, order & solution methods"
  - "First-order equations"
concepts:
  - essential vs redundant arbitrary constants
  - elimination of arbitrary constants and eliminant determinant
  - geometric families of plane curves (lines, circles, parabolas, conics)
  - orthogonal trajectories in Cartesian coordinates
  - self-orthogonal families and physical field pairs
  - orthogonal trajectories in polar coordinates
  - isogonal (oblique) trajectories
sources:
  - "Differential Equations 1 Lecture Problems, Day 14 (items 5-8, 18, p. 1)"
  - "Differential Equations 1 Take-Home Problems, Day 14 (items 3-4, 8-10, 16, 24, 30, 39, 43, 79-81, 87, 89, 93-95, pp. 1-3)"
  - "Differential Equations 2 Take-Home Problems, Day 15 (items 17, 21, 75, pp. 1, 3)"
  - "Capote & Mandawe, Complete Engineering Mathematics & Sciences, Ch. 9 Differential Equations (book pp. 221-222, PDF p. 122)"
  - "Kohler & Johnson, Elementary Differential Equations with Boundary Value Problems (2nd ed.), Ch. 1-2 (context cross-reference)"
status: unread
board-subject: MESL
tags:
  - differential-equations
  - elimination-of-arbitrary-constants
  - families-of-curves
  - orthogonal-trajectories
  - isogonal-trajectories
  - polar-trajectories
  - reading-pack
needs:
  - "[[ODE Fundamentals and Qualitative Analysis]]"
---

# Formation of ODEs by Elimination of Arbitrary Constants and Orthogonal Trajectories

> [!abstract] Overview
> - **Section 1 (Essential arbitrary constants and systematic elimination):** distinguishing essential from redundant constants, the Wronskian linear-independence test, isolate-then-differentiate, sequential elimination via the eliminant determinant, and the characteristic-operator shortcut (Worked Example 1).
> - **Section 2 (Geometric families of plane curves):** translating verbal descriptions of lines, circles, parabolas, and conics into canonical equations, parameter counts, and lowest-order ODEs (Worked Example 2).
> - **Section 3 (Orthogonal trajectories in Cartesian coordinates):** physical field pairs (isotherms and heat flux, equipotentials and streamlines), the differential-form swap $M\,dx + N\,dy = 0 \to N\,dx - M\,dy = 0$, general power and conic families, and self-orthogonal confocal parabolas (Worked Example 3).
> - **Section 4 (Orthogonal trajectories in polar coordinates):** deriving the radius-tangent angle $\tan\psi = r\,d\theta/dr$, applying the polar replacement $dr/d\theta \to -r^2\,d\theta/dr$, and solving classic circle and cardioid families (Worked Example 4).
> - **Section 5 (Isogonal trajectories):** constant-angle intersection in Cartesian and polar coordinates, the tangent-addition slope transformation, and logarithmic spirals cutting radial rays at a fixed angle (Worked Example 5).
> - **Practice and reference tools:** 6 folded self-checks (Section 6), the Board-Exam Solving Guide (Under 3 Minutes), Appendix A (Formula sheet), Appendix B (Board traps), and Appendix C (Source index). Core ODE classification and existence-uniqueness live in [[ODE Fundamentals and Qualitative Analysis]], first-order solution techniques in [[First-Order ODEs]], broader physical first-order models in [[Applications of First-Order ODEs]], and higher-order linear theory in [[Higher-Order Linear ODEs]].

**Sources.** Differential Equations 1 Lecture Problems, Day 14 (items 5-8 and 18, p. 1), cited as *(DE 1 Lecture Day 14, item N)*; Differential Equations 1 Take-Home Problems, Day 14 (items 3-4, 8-10, 16, 24, 30, 39, 43, 79-81, 87, 89, 93-95, pp. 1-3), cited as *(DE 1 Take-Home Day 14, item N)*; Differential Equations 2 Take-Home Problems, Day 15 (items 17, 21, and 75, pp. 1 and 3), cited as *(DE 2 Take-Home Day 15, item N)*; Roger S. Capote and Joel A. Mandawe, *Complete Engineering Mathematics & Sciences*, Chapter 9 (book pp. 221-222), cited as *(Capote & Mandawe p. 221)*; and Werner E. Kohler and Lee W. Johnson, *Elementary Differential Equations with Boundary Value Problems* (2nd ed., Addison-Wesley), Chapters 1-2, used for notation and scope alignment. Standard collegiate ODE theory supplies Wronskian independence, self-orthogonal confocal conics, polar orthogonal derivations, and isogonal trajectory theory.

**How to read this pack.** Sections 1 and 2 expand the brief introduction in [[ODE Fundamentals and Qualitative Analysis]] into a full toolkit for converting algebraic and geometric families of curves into differential equations. Sections 3 through 5 then reverse that geometric lens: starting from a family's differential equation, they construct a second family that cuts every curve of the first at $90^\circ$ (orthogonal) or at a constant oblique angle $\alpha$ (isogonal). This expands the brief geometry overview in [[Applications of First-Order ODEs]].

**Assumed background.** Order, degree, linearity, and the notion of general versus particular solutions from [[ODE Fundamentals and Qualitative Analysis]]; separable, homogeneous, exact, and linear first-order solution methods from [[First-Order ODEs]]; and standard equations of lines, circles, and conics in Cartesian and polar coordinates.

## 1. Essential arbitrary constants and systematic elimination

### 1.1 Essential versus redundant arbitrary constants

As established in [[ODE Fundamentals and Qualitative Analysis]], an $n$-th order ordinary differential equation has a general solution containing $n$ arbitrary constants *(DE 1 Take-Home Day 14, item 24; Capote & Mandawe p. 221)*. Going in the opposite direction, forming the lowest-order ODE of a family of curves $F(x, y, C_1, \dots, C_n) = 0$ requires knowing how many of the written constants are independent.

A set of arbitrary constants in an equation is **essential** if the equation cannot be rewritten with fewer arbitrary constants. If two or more written constants always appear in the same algebraic combination, they combine into a single essential constant, and differentiating without combining them first yields an ODE whose order is too high.

> [!info] Testing whether constants are essential
> 1. **Algebraic, exponential, and logarithmic reduction:** simplify the formula before counting constants.
>    - $y = C_1 e^{x + C_2} = (C_1 e^{C_2})e^x = K e^x$ has **1** essential constant, not 2.
>    - $y = \ln(C_1 x) + C_2 = \ln x + (\ln C_1 + C_2) = \ln x + K$ has **1** essential constant.
>    - $y = C_1 x + C_2 x + C_3 = (C_1 + C_2)x + C_3 = K_1 x + C_3$ has **2** essential constants, not 3.
> 2. **Trigonometric phase-shift check:** $y = C_1 \sin(x + C_2) = (C_1 \cos C_2)\sin x + (C_1 \sin C_2)\cos x = A\sin x + B\cos x$ has **2** essential constants because $A$ and $B$ vary independently as $C_1$ and $C_2$ range over the real numbers.
> 3. **Linear-independence (Wronskian) test:** for a linear family $y = C_1 f_1(x) + C_2 f_2(x) + \dots + C_n f_n(x)$, all $n$ constants are essential if and only if the functions $f_1, \dots, f_n$ are linearly independent, which is guaranteed when their Wronskian determinant $W(f_1, \dots, f_n)$ is not identically zero.
>
> *(Standard collegiate ODE theory; builds on [[ODE Fundamentals and Qualitative Analysis]])*

Once the family has $n$ essential constants, differentiating the original relation $n$ times with respect to $x$ produces a system of **$n + 1$ equations** in the $n$ arbitrary constants *(DE 1 Take-Home Day 14, item 16)*. Eliminating those $n$ constants from the $n + 1$ equations leaves a single $n$-th order ODE free of arbitrary constants.

![[de-form-01-constant-elimination.webp|560]]
*Geometric meaning of ODE order: (a) in the 1-parameter family $y = mx^2$, a single curve passes through $(1, 1)$ and fixes a unique slope $y' = 2y/x = 2$, so a first-order ODE suffices; (b) in the 2-parameter family $y = C_1 x + C_2 e^x$, infinitely many curves pass through $(0, 1)$ with different slopes, so the second derivative $y''$ is required to eliminate both constants.*

### 1.2 Three systematic elimination methods

Different families yield cleanly to different algebraic tactics. Choosing the right method saves several minutes of algebra.

1. **Isolate-then-differentiate (preferred for 1-parameter families):** Solve the given equation for the constant so that it stands alone on one side, $g(x, y) = C$. Differentiating once gives $\frac{d}{dx}[g(x, y)] = 0$, which eliminates $C$ in a single step without back-substitution. For example, writing $y = mx^2$ as $y/x^2 = m$ and applying the quotient rule gives $(x^2 y' - 2xy)/x^4 = 0$, immediately yielding $x y' - 2y = 0$.
2. **Sequential differentiation and the eliminant determinant (general $n$-parameter linear families):** When $y = C_1 f_1(x) + C_2 f_2(x) + \dots + C_n f_n(x)$ contains $n$ arbitrary constants linearly, differentiating $n$ times gives $n + 1$ equations that are linear in $C_1, \dots, C_n$. Rewriting each equation as $C_1 f_1^{(k)} + \dots + C_n f_n^{(k)} - y^{(k)} = 0$ for $k = 0, 1, \dots, n$, a nontrivial solution for the $n$ constants exists if and only if the $(n + 1) \times (n + 1)$ **eliminant determinant** vanishes *(DE 1 Take-Home Day 14, item 30)*:

$$\begin{vmatrix} y & f_1(x) & f_2(x) & \cdots & f_n(x) \\ y' & f_1'(x) & f_2'(x) & \cdots & f_n'(x) \\ \vdots & \vdots & \vdots & \ddots & \vdots \\ y^{(n)} & f_1^{(n)}(x) & f_2^{(n)}(x) & \cdots & f_n^{(n)}(x) \end{vmatrix} = 0$$

3. **Characteristic-operator shortcut (constant-coefficient exponential and trigonometric families):** When the basis functions are solutions of a constant-coefficient linear ODE, read off the characteristic roots directly and expand the differential operator $(D - r_1)(D - r_2)\cdots y = 0$ (developed fully in [[Higher-Order Linear ODEs]]):
   - $y = C_1 e^{r_1 x} + C_2 e^{r_2 x} \implies (D - r_1)(D - r_2)y = 0 \implies y'' - (r_1 + r_2)y' + r_1 r_2 y = 0$.
   - $y = (C_1 + C_2 x)e^{r x} \implies (D - r)^2 y = 0 \implies y'' - 2r y' + r^2 y = 0$.
   - $y = C_1 \cos(\omega x) + C_2 \sin(\omega x) \implies (D^2 + \omega^2)y = 0 \implies y'' + \omega^2 y = 0$.
   - $y = e^{\alpha x}\bigl(C_1 \cos(\beta x) + C_2 \sin(\beta x)\bigr) \implies y'' - 2\alpha y' + (\alpha^2 + \beta^2)y = 0$.

> [!tip] Quick fact
> In the system of $n + 1$ linear equations in $n$ arbitrary constants, the determinant formed from the coefficients of the constants and the constant-free terms ($y, y', \dots, y^{(n)}$) is called the **eliminant** of the arbitrary constants *(DE 1 Take-Home Day 14, item 30)*. Setting the eliminant to zero produces the exact $n$-th order linear ODE directly.

> [!example] Worked Example 1. Eliminating arbitrary constants by isolation, eliminant, and characteristic roots
> Find the lowest-order differential equation for each family:
> (a) $y = mx^2$, where $m$ is an arbitrary constant *(DE 1 Lecture Day 14, item 5; Take-Home item 93)*.
> (b) $y = C_1 x + C_2 e^x$ *(DE 1 Lecture Day 14, item 8; Take-Home item 80)*.
> (c) $y = C_1 \cos 3x + C_2 \sin 3x$ *(DE 1 Take-Home Day 14, item 10)*.
>
> **Basis:** Essential constant count, isolate-then-differentiate, eliminant determinant, and characteristic-operator identity.
>
> **Part (a) $y = mx^2$ (1 essential constant)**
> Isolate $m$ (for $x \neq 0$):
> $$m = \frac{y}{x^2}$$
> Differentiate both sides with respect to $x$:
> $$0 = \frac{x^2 y' - y(2x)}{x^4} = \frac{x y' - 2y}{x^3}$$
> Setting the numerator to zero gives:
> $$2y - x y' = 0$$
>
> **Part (b) $y = C_1 x + C_2 e^x$ (2 essential constants)**
> Check linear independence: $W(x, e^x) = x e^x - e^x = (x - 1)e^x \not\equiv 0$, so both constants are essential and the ODE is second order.
>
> *Method 1 (Eliminant determinant):* Write $y$, $y'$, and $y''$ in rows with columns $y$, $f_1(x) = x$, and $f_2(x) = e^x$:
> $$\begin{vmatrix} y & x & e^x \\ y' & 1 & e^x \\ y'' & 0 & e^x \end{vmatrix} = 0$$
> Factor $e^x \neq 0$ from the third column and expand along the first column:
> $$y(1 - 0) - y'(x - 0) + y''(x - 1) = 0$$
> $$(x - 1)y'' - x y' + y = 0$$
>
> *Method 2 (Sequential elimination):* Differentiating twice gives $y' = C_1 + C_2 e^x$ and $y'' = C_2 e^x$. Subtracting $y''$ from $y'$ yields $C_1 = y' - y''$. Substituting $C_1$ and $C_2 e^x = y''$ into $y = C_1 x + C_2 e^x$ gives $y = (y' - y'')x + y''$, which rearranges to $(x - 1)y'' - x y' + y = 0$.
>
> **Part (c) $y = C_1 \cos 3x + C_2 \sin 3x$ (2 essential constants)**
> Differentiate twice:
> $$y' = -3C_1 \sin 3x + 3C_2 \cos 3x$$
> $$y'' = -9C_1 \cos 3x - 9C_2 \sin 3x = -9y$$
> Therefore:
> $$y'' + 9y = 0$$
> *(Check by characteristic shortcut: pure harmonic terms with $\omega = 3$ satisfy $(D^2 + \omega^2)y = 0$ and yield $y'' + 9y = 0$.)*
>
> > [!success] Answer
> > - **(a)** $2y - x y' = 0$ (matches Option A in DE 1 Lecture item 5)
> > - **(b)** $(x - 1)y'' - x y' + y = 0$ (matches Option A in DE 1 Lecture item 8)
> > - **(c)** $y'' + 9y = 0$ (matches Option B in DE 1 Take-Home item 10)

## 2. Geometric families of plane curves

### 2.1 Parameter counts and ODE order for geometric families

Board problems frequently describe a family of curves in words rather than giving an explicit equation. The first and most error-prone step is writing the canonical analytic-geometry equation and counting only the **free** parameters (holding any fixed geometric constraint constant).

| Geometric family description | Canonical equation | Free parameters | Order | Resulting ODE |
| :--- | :--- | :---: | :---: | :--- |
| Straight lines through the origin *(DE 1 Lecture item 6)* | $y = mx$ | $m$ (1) | 1 | $x\,dy - y\,dx = 0$ |
| Straight lines with slope equal to $y$-intercept *(DE 1 Lecture item 7)* | $y = mx + m = m(x + 1)$ | $m$ (1) | 1 | $y\,dx - (x + 1)\,dy = 0$ |
| All straight lines in the plane *(DE 1 Take-Home item 4)* | $y = mx + b$ | $m, b$ (2) | 2 | $y'' = 0$ |
| Circles centered at the origin *(DE 1 Take-Home item 89)* | $x^2 + y^2 = r^2$ | $r$ (1) | 1 | $x\,dx + y\,dy = 0$ |
| Circles of fixed radius $r_0$, center on $x$-axis | $(x - h)^2 + y^2 = r_0^2$ | $h$ (1) | 1 | $y^2\bigl(1 + (y')^2\bigr) = r_0^2$ |
| Circles centered on $x$-axis passing through origin | $(x - a)^2 + y^2 = a^2$ | $a$ (1) | 1 | $(x^2 - y^2)\,dx + 2xy\,dy = 0$ |
| Circles with center on the $y$-axis *(DE 1 Take-Home item 43)* | $x^2 + (y - k)^2 = r^2$ | $k, r$ (2) | 2 | $x y'' - (y')^3 - y' = 0$ |
| All circles in the plane | $(x - h)^2 + (y - k)^2 = r^2$ | $h, k, r$ (3) | 3 | $\bigl(1 + (y')^2\bigr)y''' - 3y'(y'')^2 = 0$ |
| Parabolas: vertex at origin, focus on $x$-axis *(DE 1 Take-Home item 87)* | $y^2 = 4px$ | $p$ (1) | 1 | $2x\,dy - y\,dx = 0$ |
| All parabolas with directrix parallel to $x$-axis *(DE 2 Take-Home item 17)* | $(x - h)^2 = 4p(y - k)$ | $h, k, p$ (3) | 3 | $y''' = 0$ |
| All parabolas in the plane (any orientation) | $(ax + by)^2 + cx + dy + e = 0$ | 4 independent ratios | 4 | 4th-order ODE |
| Central conics centered at origin, axes on coordinate axes | $Ax^2 + By^2 = 1$ | $A, B$ (2) | 2 | $x y y'' + x(y')^2 - y y' = 0$ |

> [!tip] Quick fact
> Look closely at the wording for parabolas: "directrix parallel to the $x$-axis" means the axis of symmetry is vertical, so the equation is $y = Ax^2 + Bx + C$ (equivalently $(x - h)^2 = 4p(y - k)$), which has **3** arbitrary constants and yields the 3rd-order ODE $y''' = 0$ *(DE 2 Take-Home Day 15, item 17)*. If the directrix is parallel to the $y$-axis, the parabola opens horizontally ($x = Ay^2 + By + C$), still order 3. Only when the orientation is completely unrestricted does a general parabola require 4 parameters (order 4).

![[de-form-02-geometric-families.webp|560]]
*Constrained geometric families: (a) straight lines with slope equal to $y$-intercept, $y = m(x + 1)$, all pivot through $(-1, 0)$ and leave only 1 free parameter $m$; (b) circles with center on the $y$-axis, $x^2 + (y - k)^2 = r^2$, allow both center height $k$ and radius $r$ to vary and therefore require a second-order ODE.*

### 2.2 Forming the ODE of constrained conic and line families

When a geometric family has two or more parameters (such as circles centered on an axis), differentiating implicitly once removes any additive constant that appears alone (like $r^2$) so that one parameter remains to isolate before the second differentiation. Isolating the remaining parameter before differentiating the second time keeps the algebra short and prevents extraneous factors.

> [!example] Worked Example 2. Differential equations of geometric curve families
> Find the differential equation of each geometric family:
> (a) Straight lines whose slope and $y$-intercept are equal *(DE 1 Lecture Day 14, item 7; Take-Home item 95)*.
> (b) Parabolas with vertices at the origin and foci on the $x$-axis *(DE 1 Take-Home Day 14, item 87)*.
> (c) Circles whose centers lie on the $y$-axis *(DE 1 Take-Home Day 14, item 43)*.
>
> **Basis:** Canonical analytic-geometry representation followed by implicit differentiation and isolation.
>
> **Part (a) Straight lines with slope equal to $y$-intercept**
> A general line is $y = mx + b$. Setting $b = m$ gives a 1-parameter family:
> $$y = mx + m = m(x + 1)$$
> Isolate $m$:
> $$m = \frac{y}{x + 1}$$
> Differentiate with respect to $x$ (or note directly that $y' = m$ and substitute $m = y'$ into $y = m(x + 1)$):
> $$y = y'(x + 1)$$
> Write $y' = dy/dx$ and multiply by $dx$:
> $$y\,dx - (x + 1)\,dy = 0$$
>
> **Part (b) Parabolas with vertices at the origin and foci on the $x$-axis**
> The canonical equation is $y^2 = 4px$ (1 essential constant $4p$). Isolate $4p$:
> $$\frac{y^2}{x} = 4p$$
> Differentiate with respect to $x$:
> $$\frac{x(2y y') - y^2(1)}{x^2} = 0$$
> Cancel $y$ (noting $y = 0$ is the degenerate $p = 0$ case) and multiply by $x^2$:
> $$2x y' - y = 0$$
> Multiply by $dx$ to write in differential form:
> $$2x\,dy - y\,dx = 0$$
>
> **Part (c) Circles with centers on the $y$-axis**
> A circle with center $(0, k)$ and radius $r$ has equation:
> $$x^2 + (y - k)^2 = r^2$$
> Both $k$ and $r$ are free, so there are 2 essential constants (order 2). Differentiate implicitly once to eliminate $r^2$:
> $$2x + 2(y - k)y' = 0 \implies x + (y - k)y' = 0$$
> Isolate $y - k$ before differentiating a second time:
> $$y - k = -\frac{x}{y'}$$
> Differentiate both sides with respect to $x$ (so $k$ vanishes):
> $$y' = -\frac{y'(1) - x y''}{(y')^2}$$
> Multiply both sides by $(y')^2$:
> $$(y')^3 = -y' + x y''$$
> Rearrange to standard form:
> $$x y'' - (y')^3 - y' = 0$$
>
> > [!success] Answer
> > - **(a)** $y\,dx - (x + 1)\,dy = 0$ (matches Option B in DE 1 Lecture item 7)
> > - **(b)** $2x\,dy - y\,dx = 0$ (matches Option B in DE 1 Take-Home item 87)
> > - **(c)** $x y'' - (y')^3 - y' = 0$ (matches Option B in DE 1 Take-Home item 43)

## 3. Orthogonal trajectories in Cartesian coordinates

### 3.1 Geometry and physical field pairs

In engineering field analysis, two families of curves routinely form a perpendicular grid across a domain. In steady-state heat conduction (Fourier's law), heat flux $\mathbf{q}'' = -k\nabla T$ is perpendicular to lines of constant temperature (**isotherms**), so **adiabats** (heat-flow lines) are the orthogonal trajectories of isotherms. In irrotational two-dimensional fluid flow, **streamlines** ($\psi = \text{const}$) intersect **velocity equipotential lines** ($\phi = \text{const}$) at $90^\circ$ everywhere. Similarly, in electrostatics, **electric field lines** cross **equipotential contours** at right angles.

Mathematically, let $F(x, y, C) = 0$ be a one-parameter family of plane curves whose differential equation (after eliminating $C$) is $y' = f(x, y)$. A second one-parameter family $G(x, y, K) = 0$ consists of the **orthogonal trajectories** of $F$ if at every point $(x, y)$ where a curve from $F$ meets a curve from $G$, their tangent lines are perpendicular:

$$m_1 m_2 = -1 \implies \left(\frac{dy}{dx}\right)_{\text{orth}} = -\frac{1}{f(x, y)}$$

> [!info] Differential-form swap shortcut (Cartesian orthogonal trajectories)
> If the differential equation of the given family is written in differential form:
> $$M(x, y)\,dx + N(x, y)\,dy = 0 \quad \Longleftrightarrow \quad \frac{dy}{dx} = -\frac{M}{N}$$
> then replacing $dy/dx$ with $-dx/dy$ gives $\frac{dy}{dx} = \frac{N}{M}$, which rearranges immediately to:
> $$N(x, y)\,dx - M(x, y)\,dy = 0$$
> Swap the coefficients $M$ and $N$ and negate one sign. This eliminates fraction manipulation and lets you inspect separability or exactness immediately.
>
> *(Standard collegiate ODE geometry; complements [[Applications of First-Order ODEs]])*

### 3.2 Three-step Cartesian workflow and general power or conic families

The Cartesian procedure never skips step 1:

1. **Eliminate the arbitrary constant $C$** from $F(x, y, C) = 0$ using the methods of Section 1 to obtain $y' = f(x, y)$ (or $M\,dx + N\,dy = 0$).
2. **Apply the orthogonality replacement:** substitute $y' \to -1/y'$ (or swap $M\,dx + N\,dy = 0$ to $N\,dx - M\,dy = 0$).
3. **Solve the resulting first-order ODE** using the techniques in [[First-Order ODEs]] (separable, homogeneous, exact, or linear) to find the orthogonal family $G(x, y, K) = 0$.

Two general families unify almost all Cartesian board problems:

- **Power curves $y = C x^n$** (fixed $n \neq 0$): differentiating gives $y' = n C x^{n-1} = n y / x$. The orthogonal ODE is $y' = -x / (n y)$, which separates to $n y\,dy + x\,dx = 0$ and integrates to:

$$x^2 + n y^2 = K$$

  For $n = 1$ (radial lines $y = Cx$), this yields concentric circles $x^2 + y^2 = K$ *(DE 2 Take-Home Day 15, item 21)*. Positive exponents with $n \neq 1$ (such as parabolas $y = Cx^2$ or cubics $y = Cx^3$) produce concentric ellipses centered at the origin, while $n = -1$ (rectangular hyperbolas $xy = C$) gives rectangular hyperbolas $x^2 - y^2 = K$.
- **Central conics $a x^2 + b y^2 = C$** (fixed nonzero constants $a, b$): differentiating eliminates $C$ immediately to yield $2a x\,dx + 2b y\,dy = 0$, or $a x\,dx + b y\,dy = 0$. Swapping coefficients and negating one sign yields $b y\,dx - a x\,dy = 0$, which separates to $\frac{dy}{b y} = \frac{dx}{a x}$ and integrates to:

$$y^a = K x^b$$

  Setting $a = b = 1$ recovers radial lines $y = Kx$ orthogonal to concentric circles $x^2 + y^2 = C$ *(DE 1 Take-Home Day 14, items 39 and 94)*. Setting $a = 1, b = -1$ gives $y = K x^{-1}$, or $xy = K$, orthogonal to $x^2 - y^2 = C$.

### 3.3 Self-orthogonal families

A family of curves is **self-orthogonal** if the orthogonal trajectories belong to the very same family. Algebraically, this happens when the differential equation of the family is **invariant** under the replacement $y' \to -1/y'$.

The canonical example is the family of **confocal parabolas** sharing focus $(0, 0)$ and axis along the $x$-axis:

$$y^2 = 4C(x + C)$$

Differentiating gives $2y y' = 4C$, so $C = \frac{1}{2} y y'$. Substituting $C$ back into $y^2 = 4C(x + C)$ yields:

$$y^2 = 2y y'\left(x + \frac{1}{2}y y'\right) = 2x y y' + y^2 (y')^2$$

Dividing by $y$ gives the quadratic first-order ODE:

$$y(y')^2 + 2x y' - y = 0$$

Replacing $y'$ with $-1/y'$ produces $y(-1/y')^2 + 2x(-1/y') - y = 0$. Multiplying by $-(y')^2$ restores $y(y')^2 + 2x y' - y = 0$ identically. Every parabola opening right ($C > 0$) intersects every parabola opening left ($C < 0$) at $90^\circ$.

![[de-form-03-cartesian-orthogonal.webp|560]]
*Cartesian orthogonal trajectory pairs: (a) rectangular hyperbolas $x^2 - y^2 = C$ (solid blue) and their orthogonal family $xy = K$ (dashed orange); (b) self-orthogonal confocal parabolas $y^2 = 4C(x + C)$, where the right-opening curves ($C > 0$) intersect the left-opening curves ($C < 0$) at right angles everywhere.*

> [!example] Worked Example 3. Cartesian orthogonal trajectories and self-orthogonality
> (a) Find the orthogonal trajectories of the family of cubic curves $y = C x^3$.
> (b) Find the orthogonal trajectories of $a x^2 + b y^2 = C$ (with $a, b$ fixed nonzero constants), and specialize to $x^2 - y^2 = C$.
> (c) Find the orthogonal trajectories of the parabolas $y^2 = 2x + C$ *(DE 1 Lecture Day 14, item 18; DE 1 Take-Home item 79; DE 2 Take-Home item 75)*.
>
> **Basis:** Eliminate $C$, apply $y' \to -1/y'$ (or differential-form swap), and integrate via separation of variables.
>
> **Part (a) Cubic curves $y = C x^3$**
> Step 1 (Eliminate $C$): Isolate $C = y/x^3$ and differentiate, or differentiate $y' = 3C x^2$ and substitute $C = y/x^3$:
> $$y' = \frac{3y}{x} \quad \Longleftrightarrow \quad 3y\,dx - x\,dy = 0$$
> Step 2 (Orthogonal ODE): Swap coefficients and negate one sign (or set $y' = -x/(3y)$):
> $$x\,dx + 3y\,dy = 0$$
> Step 3 (Integrate):
> $$\frac{x^2}{2} + \frac{3y^2}{2} = C_1 \implies x^2 + 3y^2 = K$$
>
> **Part (b) Central conics $a x^2 + b y^2 = C$**
> Step 1 (Eliminate $C$): Differentiating directly gives $2a x\,dx + 2b y\,dy = 0$, or $a x\,dx + b y\,dy = 0$.
> Step 2 (Orthogonal ODE): Swap $M = ax$ and $N = by$ and negate one sign:
> $$b y\,dx - a x\,dy = 0$$
> Step 3 (Separate and integrate):
> $$\frac{dy}{b y} = \frac{dx}{a x} \implies \frac{1}{b}\ln|y| = \frac{1}{a}\ln|x| + C_1$$
> Multiply by $ab$ and exponentiate:
> $$a\ln|y| = b\ln|x| + C_2 \implies y^a = K x^b$$
> For $x^2 - y^2 = C$ ($a = 1, b = -1$), this specializes to $y^1 = K x^{-1}$, which is $xy = K$.
>
> **Part (c) Shifted parabolas $y^2 = 2x + C$**
> Step 1 (Eliminate $C$): Differentiate implicitly: $2y y' = 2 \implies y' = 1/y$.
> Step 2 (Orthogonal ODE): Replace $y'$ with $-1/y'$ to get $y' = -y$.
> Step 3 (Separate and integrate):
> $$\frac{dy}{y} = -dx \implies \ln|y| = -x + C_1 \implies y = K e^{-x}$$
>
> > [!success] Answer
> > - **(a)** $x^2 + 3y^2 = K$ (family of ellipses centered at the origin)
> > - **(b)** $y^a = K x^b$; for $x^2 - y^2 = C$, the orthogonal trajectories are $xy = K$
> > - **(c)** $y = K e^{-x}$ (matches Option A in DE 1 Lecture item 18 and DE 2 Take-Home item 75)

## 4. Orthogonal trajectories in polar coordinates

### 4.1 Angle $\psi$ between radius vector and tangent

Many curves (cardioids, lemniscates, logarithmic spirals, and circles tangent to an axis at the origin) have cumbersome Cartesian equations but one-line polar equations $F(r, \theta, C) = 0$. Rather than converting to $x$ and $y$, orthogonality is handled directly in polar coordinates.

Consider an infinitesimal displacement along a polar curve from $P(r, \theta)$ to $Q(r + dr, \theta + d\theta)$. Moving radially by $dr$ and then transversely along a circular arc of length $r\,d\theta$ forms an infinitesimal right triangle whose hypotenuse is the arc length $ds$. Let $\psi$ be the angle measured counterclockwise from the outward radius vector $OP$ to the tangent line at $P$. From the right triangle:

$$\tan\psi = \frac{r\,d\theta}{dr} = r\frac{d\theta}{dr}$$

Two polar curves intersecting at $(r, \theta)$ meet at $90^\circ$ if and only if their radius-tangent angles differ by $90^\circ$, meaning $\psi_2 = \psi_1 \pm \frac{\pi}{2}$ and therefore $\tan\psi_1 \tan\psi_2 = -1$:

$$\left(r\frac{d\theta}{dr}\right)_1 \left(r\frac{d\theta}{dr}\right)_2 = -1 \implies \left(\frac{dr}{d\theta}\right)_2 = -r^2 \left(\frac{d\theta}{dr}\right)_1$$

> [!info] Polar orthogonal replacement rule
> Given a polar family $F(r, \theta, C) = 0$:
> 1. Differentiate with respect to $\theta$ and eliminate $C$ to obtain the family's polar ODE $\dfrac{dr}{d\theta} = f(r, \theta)$.
> 2. Replace $\dfrac{dr}{d\theta}$ with $-r^2 \dfrac{d\theta}{dr}$ (equivalently, set $\left(\dfrac{dr}{d\theta}\right)_{\text{orth}} = -\dfrac{r^2}{f(r, \theta)}$).
> 3. Solve the resulting first-order ODE for $r(\theta)$.
>
> *(Standard collegiate ODE geometry; expands [[Applications of First-Order ODEs]])*

> [!tip] Quick fact
> For any polar family of the separable form $r = C\,g(\theta)$, logarithmic differentiation eliminates $C$ in one line: $\dfrac{1}{r}\dfrac{dr}{d\theta} = \dfrac{g'(\theta)}{g(\theta)}$. Applying the orthogonal replacement $\dfrac{1}{r}\dfrac{dr}{d\theta} \to -r\dfrac{d\theta}{dr}$ gives $\dfrac{dr}{r} = -\dfrac{g(\theta)}{g'(\theta)}\,d\theta$, which is already separated.

![[de-form-04-polar-orthogonal.webp|560]]
*Polar orthogonal geometry: (a) the infinitesimal polar right triangle with legs $dr$ and $r\,d\theta$ yields $\tan\psi = r\,d\theta/dr$; (b) the cardioid family $r = C(1 - \cos\theta)$ (solid blue) and its orthogonal trajectories $r = K(1 + \cos\theta)$ (dashed orange) cross at right angles everywhere.*

### 4.2 Classic polar orthogonal pairs

Applying the logarithmic-derivative shortcut to common polar curves produces symmetric pairs: circles tangent to the $y$-axis at the origin ($r = 2C\cos\theta$) map to circles tangent to the $x$-axis ($r = 2K\sin\theta$); cardioids $r = C(1 - \cos\theta)$ map to reflected cardioids $r = K(1 + \cos\theta)$; and lemniscates $r^2 = C\cos 2\theta$ map to $45^\circ$-rotated lemniscates $r^2 = K\sin 2\theta$.

> [!example] Worked Example 4. Orthogonal trajectories in polar coordinates
> Find the orthogonal trajectories of each polar family:
> (a) Circles tangent to the $y$-axis at the origin: $r = 2C\cos\theta$.
> (b) Cardioids: $r = C(1 - \cos\theta)$.
>
> **Basis:** Polar orthogonal replacement $\dfrac{dr}{d\theta} \to -r^2\dfrac{d\theta}{dr}$ after eliminating $C$.
>
> **Part (a) Circles $r = 2C\cos\theta$**
> Step 1 (Eliminate $C$): Differentiate with respect to $\theta$:
> $$\frac{dr}{d\theta} = -2C\sin\theta$$
> Substitute $2C = r/\cos\theta$:
> $$\frac{dr}{d\theta} = -r\tan\theta$$
> Step 2 (Orthogonal ODE): Replace $dr/d\theta$ with $-r^2\,d\theta/dr$:
> $$-r^2\frac{d\theta}{dr} = -r\tan\theta \implies \frac{dr}{d\theta} = r\cot\theta$$
> Step 3 (Separate and integrate):
> $$\frac{dr}{r} = \cot\theta\,d\theta \implies \ln|r| = \ln|\sin\theta| + C_1 \implies r = 2K\sin\theta$$
> (where $2K = \pm e^{C_1}$ matches the standard diameter form of circles centered on the $y$-axis at $(0, K)$).
>
> **Part (b) Cardioids $r = C(1 - \cos\theta)$**
> Step 1 (Eliminate $C$): Differentiate with respect to $\theta$:
> $$\frac{dr}{d\theta} = C\sin\theta$$
> Substitute $C = \dfrac{r}{1 - \cos\theta}$ and apply the half-angle identity $\dfrac{\sin\theta}{1 - \cos\theta} = \cot\left(\dfrac{\theta}{2}\right)$:
> $$\frac{dr}{d\theta} = r\cot\left(\frac{\theta}{2}\right)$$
> Step 2 (Orthogonal ODE): Replace $dr/d\theta$ with $-r^2\,d\theta/dr$:
> $$-r^2\frac{d\theta}{dr} = r\cot\left(\frac{\theta}{2}\right) \implies \frac{dr}{d\theta} = -r\tan\left(\frac{\theta}{2}\right)$$
> Step 3 (Separate and integrate):
> $$\frac{dr}{r} = -\tan\left(\frac{\theta}{2}\right)d\theta = -\frac{\sin(\theta/2)}{\cos(\theta/2)}\,d\theta$$
> Let $u = \cos(\theta/2)$, so $du = -\frac{1}{2}\sin(\theta/2)\,d\theta$:
> $$\ln|r| = 2\ln\left|\cos\left(\frac{\theta}{2}\right)\right| + C_1 = \ln\left(\cos^2\frac{\theta}{2}\right) + C_1$$
> Using $2\cos^2(\theta/2) = 1 + \cos\theta$ and absorbing the constant factor $2$ into $K$:
> $$r = K(1 + \cos\theta)$$
>
> > [!success] Answer
> > - **(a)** $r = 2K\sin\theta$ (circles tangent to the $x$-axis at the origin)
> > - **(b)** $r = K(1 + \cos\theta)$ (reflected cardioid family)

## 5. Isogonal (oblique) trajectories

### 5.1 Constant-angle intersection in Cartesian coordinates

A curve that intersects every member of a given family at the same constant angle $\alpha$ is called an **isogonal trajectory** (sometimes called an **oblique trajectory** when $\alpha \neq 90^\circ$). Orthogonal trajectories are simply the special case $\alpha = 90^\circ$.

Let $\phi_1$ be the inclination angle of the tangent to the given curve ($\tan\phi_1 = m_1 = f(x, y)$), and let $\phi_2 = \phi_1 + \alpha$ be the inclination angle of the trajectory rotated counterclockwise by $\alpha$ ($\alpha \neq 90^\circ$). By the tangent-addition identity:

$$m_2 = \tan(\phi_1 + \alpha) = \frac{\tan\phi_1 + \tan\alpha}{1 - \tan\phi_1 \tan\alpha}$$

Writing $k = \tan\alpha$, the differential equation of the isogonal trajectories is:

$$\frac{dy}{dx} = \frac{f(x, y) + k}{1 - k\,f(x, y)}$$

Rotating clockwise by $\alpha$ (measuring $\alpha$ in the opposite sense) replaces $k$ with $-k$, yielding the symmetric conjugate family $\frac{dy}{dx} = \frac{f(x, y) - k}{1 + k\,f(x, y)}$. Checking the limit $\alpha \to 90^\circ$ ($|k| \to \infty$) by dividing numerator and denominator by $k$ gives $\frac{dy}{dx} = \frac{f/k + 1}{1/k - f} \to -\frac{1}{f(x, y)}$ and recovers the orthogonal formula continuously.

### 5.2 Isogonal trajectories in polar coordinates

In polar coordinates, rotating the tangent line counterclockwise by a constant angle $\alpha$ increases the radius-tangent angle from $\psi_1$ to $\psi_2 = \psi_1 + \alpha$. Since $\tan\psi = r\frac{d\theta}{dr}$, the polar isogonal transformation is:

$$r\frac{d\theta}{dr} = \frac{\tan\psi_1 + \tan\alpha}{1 - \tan\psi_1 \tan\alpha}$$

This form makes radial-ray problems immediate. Every radial line $\theta = C$ has $\psi_1 = 0$ ($\tan\psi_1 = 0$), so a curve cutting all radial lines at a constant angle $\alpha \in (0, \pi/2)$ satisfies:

$$r\frac{d\theta}{dr} = \tan\alpha \implies \frac{dr}{r} = \cot\alpha\,d\theta \implies r = K e^{\theta\cot\alpha}$$

These curves are **logarithmic (equiangular) spirals**; for $\alpha = 45^\circ$, $\cot 45^\circ = 1$ and the spirals simplify to $r = K e^\theta$.

![[de-form-05-isogonal-trajectories.webp|480]]
*Isogonal trajectories of the radial rays $y = Cx$ at constant angle $\alpha = 45^\circ$: the logarithmic spirals $r = K e^\theta$ cross every ray through the origin at $45^\circ$.*

> [!example] Worked Example 5. Isogonal trajectories in Cartesian and polar forms
> (a) Find the isogonal trajectories that intersect the family of radial lines $y = Cx$ at a constant counterclockwise angle $\alpha = 45^\circ$.
> (b) Find the isogonal trajectories that intersect the family of horizontal lines $y = C$ at a constant counterclockwise angle $\alpha = 60^\circ$.
>
> **Basis:** Tangent-addition slope transformation $m_2 = \dfrac{m_1 + \tan\alpha}{1 - m_1\tan\alpha}$ and homogeneous ODE reduction from [[First-Order ODEs]].
>
> **Part (a) Radial lines $y = Cx$ at $\alpha = 45^\circ$**
> Step 1 (Eliminate $C$): $y' = C = y/x$, so $f(x, y) = y/x$.
> Step 2 (Isogonal ODE): With $k = \tan 45^\circ = 1$:
> $$\frac{dy}{dx} = \frac{(y/x) + 1}{1 - (y/x)} = \frac{x + y}{x - y}$$
> Step 3 (Solve the homogeneous ODE using $y = vx$, $dy/dx = v + x\,dv/dx$):
> $$v + x\frac{dv}{dx} = \frac{1 + v}{1 - v} \implies x\frac{dv}{dx} = \frac{1 + v - v(1 - v)}{1 - v} = \frac{1 + v^2}{1 - v}$$
> Separate variables:
> $$\frac{1 - v}{1 + v^2}\,dv = \frac{dx}{x}$$
> Split the left fraction and integrate:
> $$\arctan v - \frac{1}{2}\ln(1 + v^2) = \ln|x| + C_1$$
> Move the log terms together and substitute $v = y/x$:
> $$\arctan\left(\frac{y}{x}\right) = \ln\left(|x|\sqrt{1 + \frac{y^2}{x^2}}\right) + C_1 = \ln\sqrt{x^2 + y^2} + C_1$$
> In polar coordinates ($r = \sqrt{x^2 + y^2}$, $\theta = \arctan(y/x)$), this is $\ln r = \theta - C_1$, or $r = K e^\theta$, which matches the polar shortcut directly.
>
> **Part (b) Horizontal lines $y = C$ at $\alpha = 60^\circ$**
> Step 1 (Eliminate $C$): $y' = 0$, so $f(x, y) = 0$.
> Step 2 (Isogonal ODE): With $k = \tan 60^\circ = \sqrt{3}$:
> $$\frac{dy}{dx} = \frac{0 + \sqrt{3}}{1 - 0} = \sqrt{3}$$
> Step 3 (Integrate):
> $$y = \sqrt{3}\,x + K$$
>
> > [!success] Answer
> > - **(a)** $\ln\sqrt{x^2 + y^2} = \arctan(y/x) + C_2$, or in polar form $r = K e^\theta$ (logarithmic spirals)
> > - **(b)** $y = \sqrt{3}\,x + K$ (parallel lines inclined at $60^\circ$ to the $x$-axis)

## 6. Self-checks

Work each item before opening its answer.

> [!question]- Self-check 1. Essential constants and order
> Determine the number of essential arbitrary constants and the lowest-order ODE for $y = C_1 e^{2x + C_2} + C_3$.
>
> > [!success]- Answer
> > Rewrite $C_1 e^{2x + C_2} = (C_1 e^{C_2})e^{2x} = K_1 e^{2x}$, so $y = K_1 e^{2x} + C_3$ has **2** essential constants (order 2). Differentiating gives $y' = 2K_1 e^{2x}$ and $y'' = 4K_1 e^{2x} = 2y'$, so the ODE is $y'' - 2y' = 0$.

> [!question]- Self-check 2. Repeated-root linear family
> Form the lowest-order ODE whose general solution is $y = C_1 e^{-x} + C_2 x e^{-x}$.
>
> > [!success]- Answer
> > The basis functions $e^{-x}$ and $x e^{-x}$ correspond to a repeated characteristic root $r = -1$ of multiplicity 2. Expanding $(D + 1)^2 y = 0$ gives $y'' + 2y' + y = 0$.

> [!question]- Self-check 3. Constrained circle family
> Find the differential equation of all circles of fixed radius $5$ whose centers lie on the $x$-axis.
>
> > [!success]- Answer
> > Canonical equation: $(x - h)^2 + y^2 = 25$ (only 1 free parameter $h$, so order 1). Differentiate implicitly: $2(x - h) + 2y y' = 0 \implies x - h = -y y'$. Substitute back: $(-y y')^2 + y^2 = 25$, or $y^2\bigl(1 + (y')^2\bigr) = 25$.

> [!question]- Self-check 4. Cartesian orthogonal trajectories
> Find the orthogonal trajectories of the family of semicubical parabolas $y^2 = C x^3$.
>
> > [!success]- Answer
> > Differentiating $y^2 = C x^3$ gives $2y y' = 3C x^2 = 3(y^2/x^3)x^2 = 3y^2/x$, so $y' = 3y/(2x)$ (or $3y\,dx - 2x\,dy = 0$). Applying the orthogonal swap gives $2x\,dx + 3y\,dy = 0$, which integrates to $2x^2 + 3y^2 = K$ (ellipses centered at the origin).

> [!question]- Self-check 5. Polar orthogonal trajectories
> Find the orthogonal trajectories of the family of lemniscates $r^2 = C\cos 2\theta$.
>
> > [!success]- Answer
> > Differentiating gives $2r\,dr/d\theta = -2C\sin 2\theta = -2r^2\tan 2\theta$, so $dr/d\theta = -r\tan 2\theta$. Replacing $dr/d\theta$ with $-r^2\,d\theta/dr$ gives $-r^2\,d\theta/dr = -r\tan 2\theta \implies dr/r = \cot 2\theta\,d\theta$. Integrating yields $\ln|r| = \frac{1}{2}\ln|\sin 2\theta| + C_1$, or $r^2 = K\sin 2\theta$.

> [!question]- Self-check 6. Isogonal trajectories of concentric circles
> Find the isogonal trajectories that cut the concentric circles $x^2 + y^2 = C^2$ at a constant angle $\alpha = 45^\circ$.
>
> > [!success]- Answer
> > In polar coordinates, concentric circles satisfy $r = C$ ($dr/d\theta = 0$), so $\psi_1 = 90^\circ$ everywhere. Rotating the tangent by $\pm 45^\circ$ gives $\psi_2 = 135^\circ$ or $45^\circ$, so $r\,d\theta/dr = \tan\psi_2 = \mp 1$. Integrating $dr/r = \mp d\theta$ produces the logarithmic spirals $r = K e^{-\theta}$ (counterclockwise $+45^\circ$) and $r = K e^{\theta}$ (clockwise $-45^\circ$).

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Essential constant count and order of a geometric family
- **Spot:** "What is the order of the DE of all [curves] with [constraint]?" or an expression with stacked constants like $C_1 e^{x + C_2}$.
- **Fast path:** Write the canonical equation, fix every stated constraint, and combine any algebraically redundant constants. Count the remaining independent parameters; that integer is the exact ODE order.
- **Check:** For parabolas, remember: vertex at origin + axis on coordinate axis = 1; directrix parallel to an axis = 3; unrestricted in plane = 4.

### Pattern 2: Eliminating 1 or 2 constants from an algebraic/transcendental formula
- **Spot:** "Find the DE of $y = mx^2$", "$y = C_1 x + C_2 e^x$", or "$y = C_1 \cos 3x + C_2 \sin 3x$".
- **Fast path:** For 1 constant, isolate $C$ on one side and differentiate once. For 2 constants in a constant-coefficient exponential/sine/cosine family, write the characteristic polynomial directly. For mixed linear families ($x$ and $e^x$), write $y, y', y''$ and eliminate via the $3 \times 3$ eliminant determinant (or plug a numerical test point into the choices).
- **Check:** Verify the final ODE contains zero arbitrary constants and matches the order to the essential constant count.

### Pattern 3: Geometric family ODE (lines, circles, parabolas)
- **Spot:** "Lines with slope = $y$-intercept", "circles with center on $y$-axis", "parabolas with vertex at origin and focus on $x$-axis".
- **Fast path:** Write the canonical equation with the constraint substituted ($y = m(x + 1)$, $x^2 + (y - k)^2 = r^2$, $y^2 = 4px$). Eliminate additive constants first by one differentiation, isolate any remaining constant, and differentiate again if order 2.
- **Check:** Plug a concrete member (for example, $y = x + 1$ or $x^2 + (y - 1)^2 = 4$) into your candidate ODE to confirm it vanishes identically.

### Pattern 4: Cartesian orthogonal trajectories
- **Spot:** "Find the orthogonal trajectories of $F(x, y, C) = 0$."
- **Fast path:** Eliminate $C$ first, write the ODE as $M\,dx + N\,dy = 0$, swap to $N\,dx - M\,dy = 0$, and integrate. Memorize the two master pairs: $y = C x^n \to x^2 + n y^2 = K$ and $a x^2 + b y^2 = C \to y^a = K x^b$.
- **Check:** Pick a sample intersection point $(x_0, y_0)$, compute $m_1$ and $m_2$, and verify $m_1 m_2 = -1$.

### Pattern 5: Polar orthogonal and isogonal trajectories
- **Spot:** Curves given in $(r, \theta)$ or a problem asking for intersection at a constant angle $\alpha \neq 90^\circ$.
- **Fast path:** In polar coordinates, eliminate $C$ and replace $dr/d\theta$ with $-r^2\,d\theta/dr$ (never drop the $r^2$ factor). For isogonal trajectories in Cartesian coordinates, set $k = \tan\alpha$ and substitute $y' \to (y' + k)/(1 - k y')$ after eliminating $C$.
- **Check:** As $\alpha \to 90^\circ$, the isogonal ODE must reduce to $y' = -1/f(x, y)$.

## Appendix A. Formula sheet

| Concept | Formula / rule | Notes |
| :--- | :--- | :--- |
| Essential constants and ODE order | $n$ essential constants $\Longleftrightarrow$ order $n$ ODE from $n + 1$ equations | Combine redundant constants first |
| Eliminant determinant ($n$ linear constants) | $\det\bigl[y^{(k)},\, f_1^{(k)},\, \dots,\, f_n^{(k)}\bigr]_{k=0}^n = 0$ | Yields $n$-th order linear ODE directly |
| Characteristic shortcuts | $C_1 e^{r_1 x} + C_2 e^{r_2 x} \to y'' - (r_1+r_2)y' + r_1 r_2 y = 0$ | For $\cos\omega x, \sin\omega x$: $y'' + \omega^2 y = 0$ |
| Cartesian orthogonal condition | $m_1 m_2 = -1 \implies y' \to -\dfrac{1}{y'}$ | Eliminate $C$ before replacing $y'$ |
| Differential-form orthogonal swap | $M\,dx + N\,dy = 0 \longrightarrow N\,dx - M\,dy = 0$ | Fastest route to separable/exact form |
| Power-curve orthogonal pair | $y = C x^n \longleftrightarrow x^2 + n y^2 = K$ | $n=1$: rays $\leftrightarrow$ circles; $n=-1$: $xy=C \leftrightarrow x^2-y^2=K$ |
| Central-conic orthogonal pair | $a x^2 + b y^2 = C \longleftrightarrow y^a = K x^b$ | Fixed nonzero $a, b$ |
| Self-orthogonal test | ODE invariant under $y' \to -1/y'$ | Example: confocal parabolas $y^2 = 4C(x + C)$ |
| Polar radius-tangent angle | $\tan\psi = r\dfrac{d\theta}{dr}$ | $\psi$ measured from radius vector to tangent |
| Polar orthogonal replacement | $\dfrac{dr}{d\theta} \longrightarrow -r^2\dfrac{d\theta}{dr}$ | Equivalently $\dfrac{1}{r}\dfrac{dr}{d\theta} \to -r\dfrac{d\theta}{dr}$ |
| Polar separable shortcut | $r = C\,g(\theta) \implies \dfrac{dr}{r} = -\dfrac{g(\theta)}{g'(\theta)}\,d\theta$ | Immediate separation after eliminating $C$ |
| Cartesian isogonal trajectory (angle $\alpha$) | $\dfrac{dy}{dx} = \dfrac{f(x, y) + \tan\alpha}{1 - f(x, y)\tan\alpha}$ | Counterclockwise $+\alpha$; negate $\tan\alpha$ for $-\alpha$ |
| Polar isogonal trajectory (angle $\alpha$) | $r\dfrac{d\theta}{dr} = \dfrac{\tan\psi_1 + \tan\alpha}{1 - \tan\psi_1\tan\alpha}$ | Radial rays ($\psi_1 = 0$) give $r = K e^{\theta\cot\alpha}$ |

## Appendix B. Board traps

1. **Differentiating before combining redundant constants.** Writing a second-order ODE for $y = C_1 e^{x + C_2}$ instead of combining $C_1 e^{C_2} = K$ produces an unnecessarily high order.
2. **Replacing $y'$ with $-1/y'$ before eliminating $C$.** Leaving $C$ inside the slope expression yields curves orthogonal to one specific curve rather than the entire family.
3. **Dropping $r^2$ in polar orthogonal trajectories.** Replacing $dr/d\theta$ with $-d\theta/dr$ instead of $-r^2\,d\theta/dr$ violates the polar metric $ds^2 = dr^2 + (r\,d\theta)^2$ and produces the wrong family.
4. **Confusing the order of parabola families.** "Vertex at origin and focus on $x$-axis" has 1 parameter ($y^2 = 4px$, order 1); "directrix parallel to $x$-axis" has 3 parameters ($(x - h)^2 = 4p(y - k)$, order 3); unrestricted parabolas have 4 parameters (order 4).
5. **Treating a fixed radius as an arbitrary constant.** "Circles of fixed radius $5$ centered on the $x$-axis" has only 1 free parameter ($h$), so its differential equation is first order.
6. **Forgetting to check both free parameters on axis-centered circles.** "Circles with center on the $y$-axis" (no radius restriction) has 2 free parameters ($k$ and $r$), so it requires order 2 ($x y'' - (y')^3 - y' = 0$).
7. **Sign error in the differential-form swap.** Swapping $M\,dx + N\,dy = 0$ to $N\,dx + M\,dy = 0$ without negating one term gives $m_1 m_2 = +1$ instead of $-1$.
8. **Miscounting trigonometric phase-shift constants.** $y = C_1 \sin(x + C_2)$ has 2 essential constants (not 1) because expanding $\sin(x + C_2)$ yields two linearly independent terms, $\sin x$ and $\cos x$.
9. **Assuming orthogonal trajectories must be a different shape.** Self-orthogonal families like confocal parabolas $y^2 = 4C(x + C)$ and reflected cardioids $r = C(1 - \cos\theta)$ map back onto the same curve type.
10. **Mixing up $a$ and $b$ exponents in $a x^2 + b y^2 = C$.** Separating $b y\,dx - a x\,dy = 0$ gives $\frac{1}{b}\ln|y| = \frac{1}{a}\ln|x| + C_1$, which cross-multiplies to $y^a = K x^b$ (not $y^b = K x^a$).
11. **Using the wrong sign for $\tan\alpha$ in isogonal trajectories.** Counterclockwise rotation by $\alpha$ uses $(f + \tan\alpha)/(1 - f\tan\alpha)$; clockwise rotation uses $(f - \tan\alpha)/(1 + f\tan\alpha)$. Check the direction requested in the problem.
12. **Forgetting the $n + 1$ equation count rule.** Eliminating $n$ arbitrary constants requires $n + 1$ equations (the original equation plus $n$ derivatives), not $n$ equations *(DE 1 Take-Home Day 14, item 16)*.

## Appendix C. Source index

### Differential Equations 1 Lecture Problems, Day 14
- **Item 5 (p. 1):** DE of $y = mx^2$ (Worked Example 1a).
- **Item 6 (p. 1):** DE of lines through the origin (Section 2.1 table).
- **Item 7 (p. 1):** DE of straight lines with slope equal to $y$-intercept (Worked Example 2a).
- **Item 8 (p. 1):** DE of $y = C_1 x + C_2 e^x$ (Worked Example 1b).
- **Item 18 (p. 1):** Orthogonal trajectories of $y^2 = 2x + C$ (Worked Example 3c).

### Differential Equations 1 Take-Home Problems, Day 14
- **Items 3-4, 8-10 (p. 1):** Geometric interpretations of $x\,dy - y\,dx = 0$, all straight lines $y = mx + b$, $y^2 = Cx$, and $y = C_1 \cos 3x + C_2 \sin 3x$ (Worked Example 1c, Section 2.1 table).
- **Items 16, 24, 30 (p. 1):** Eliminating $n$ arbitrary constants from $n + 1$ equations, general solution constant count, and definition of the eliminant determinant (Section 1.1, Section 1.2).
- **Items 39, 43 (p. 2):** Orthogonal trajectories of $x^2 + y^2 = C^2$ and DE of circles centered on the $y$-axis (Worked Example 2c, Section 3.2).
- **Items 79-81, 87, 89, 93-95 (p. 3):** Reinforcing items on $y^2 = 2x + C$, $y = C_1 x + C_2 e^x$, lines through the origin, parabolas with vertex at origin and focus on $x$-axis (Worked Example 2b), circles centered at origin, $y = mx^2$, $x^2 + y^2 = C^2$, and lines with slope equal to $y$-intercept.

### Differential Equations 2 Take-Home Problems, Day 15
- **Item 17 (p. 1):** Order of the DE of all parabolas with directrix parallel to the $x$-axis (Section 2.1 table and Quick fact).
- **Item 21 (p. 1):** Orthogonal trajectories of $y - Cx = 0$ (Section 3.2).
- **Item 75 (p. 3):** Orthogonal trajectories of $y^2 = 2x + C$ (Worked Example 3c).

### Capote and Mandawe, *Complete Engineering Mathematics & Sciences*, Chapter 9
- **pp. 221-222 (PDF p. 122):** General, particular, and singular solution definitions and arbitrary constant counts (Section 1.1).

### Kohler and Johnson, *Elementary Differential Equations with Boundary Value Problems* (2nd ed.)
- **Chapters 1-2:** Notation conventions and cross-reference continuity with [[ODE Fundamentals and Qualitative Analysis]], [[First-Order ODEs]], and [[Applications of First-Order ODEs]].

### Figure inventory
- `de-form-01-constant-elimination.webp` (Section 1.1): 1-parameter family $y = mx^2$ versus 2-parameter family $y = C_1 x + C_2 e^x$ illustrating why ODE order equals essential parameter count.
- `de-form-02-geometric-families.webp` (Section 2.1): Constrained geometric families $y = m(x + 1)$ and $x^2 + (y - k)^2 = r^2$.
- `de-form-03-cartesian-orthogonal.webp` (Section 3.3): Orthogonal rectangular hyperbolas ($x^2 - y^2 = C$ and $xy = K$) and self-orthogonal confocal parabolas ($y^2 = 4C(x + C)$).
- `de-form-04-polar-orthogonal.webp` (Section 4.1): Polar differential right triangle ($\tan\psi = r\,d\theta/dr$) and orthogonal cardioid families $r = C(1 - \cos\theta)$ and $r = K(1 + \cos\theta)$.
- `de-form-05-isogonal-trajectories.webp` (Section 5.2): Radial rays $y = Cx$ intersected at constant angle $\alpha = 45^\circ$ by logarithmic spirals $r = K e^\theta$.
