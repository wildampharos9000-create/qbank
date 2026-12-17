---
type: reading-pack
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Calculus 1
semester: 1st Year - 1st Semester
topic: "Differential calculus"
subtopic: ["Maxima, minima & applications"]
board-subject: MESL
status: unread
sources:
  - "Gelfand, I. M., & Fomin, S. V., Calculus of Variations (Prentice-Hall, 1963; Dover, 2000), Ch. 1-2 (functionals, Euler-Lagrange equation, Beltrami identity, isoperimetric problems)"
  - "Taylor, J. R., Classical Mechanics (University Science Books, 2005), Ch. 6 Calculus of Variations & Ch. 7 Lagrange's Equations"
  - "Weinstock, R., Calculus of Variations with Applications to Physics and Engineering (Dover, 1974), Ch. 1-4 & Ch. 8 (geodesics, catenoid, catenary, Euler-Bernoulli beam)"
  - "Lanczos, C., The Variational Principles of Mechanics, 4th ed. (Dover, 1970), Ch. 1-2 & Ch. 5 (Hamilton's principle, virtual work)"
  - "Troutman, J. L., Variational Calculus and Optimal Control, 2nd ed. (Springer, 1996), Ch. 1-3 (convexity and global sufficiency)"
tags:
  - Differential-calculus
  - Calculus-of-variations
  - Brachistochrone
  - Euler-Lagrange-equation
  - Beltrami-identity
  - Hamiltons-principle
  - Optimization
  - Optional-enrichment
needs:
  - "[[Curve Sketching, Rates and Optimization]]"
---

# Calculus of variations and the brachistochrone problem (optional)

> [!abstract] Overview
> - **Section 1 (From optimizing numbers to optimizing functions):** why ordinary single-variable optimization cannot find an optimal curve shape, definition of a functional $J[y]$, admissible curve spaces, and reducing an infinite-dimensional variation to a 1D Calculus 1 problem $\Phi(\alpha) = J[y^* + \alpha\eta]$.
> - **Section 2 (The Euler-Lagrange equation and its three shortcuts):** derivation via integration by parts and the Fundamental Lemma of the Calculus of Variations, cyclic coordinates ($\partial F/\partial y = 0$), the Beltrami identity ($\partial F/\partial x = 0$), Legendre necessary condition, and convexity sufficiency for global minima.
> - **Section 3 (The Brachistochrone problem and the cycloid):** Johann Bernoulli's 1696 fastest-descent problem, solution via the Beltrami identity, the optical shortcut via Fermat's principle and Snell's law, dipping below the target when $x_2/y_2 > \pi/2$, and Huygens's tautochrone (isochrone) property.
> - **Section 4 (Constrained variations and mechanics applications):** isoperimetric constraints via Lagrange multipliers, the hanging cable (catenary) versus the parabola, natural boundary conditions (transversality) at a free endpoint, Hamilton's Principle ($L = T - V$), and the Euler-Bernoulli beam equation from minimum total potential energy.
> - **Worked examples and review tools:** 7 multi-part worked examples verified numerically, 6 folded self-checks, a 3-Minute Solving Guide, Appendix A (formula sheet), Appendix B (common traps), and Appendix C (source and figure index).

**Sources.** This optional enrichment pack synthesizes five standard mathematical physics and engineering references: Gelfand and Fomin, *Calculus of Variations* (Dover, 2000, cited as *Gelfand & Fomin*); Taylor, *Classical Mechanics* (University Science Books, 2005, cited as *Taylor*); Weinstock, *Calculus of Variations with Applications to Physics and Engineering* (Dover, 1974, cited as *Weinstock*); Lanczos, *The Variational Principles of Mechanics* (4th ed., Dover, 1970, cited as *Lanczos*); and Troutman, *Variational Calculus and Optimal Control* (2nd ed., Springer, 1996, cited as *Troutman*).

**How to read this pack.** Section 1 extends the optimization ideas of [[Curve Sketching, Rates and Optimization]] from single numbers to entire curves. Section 2 derives the Euler-Lagrange equation and its two main first integrals. Section 3 solves the Brachistochrone problem by both the Beltrami identity and Snell's law, then compares exact descent times across competing curves. Section 4 applies variational methods to hanging cables, free endpoints, Lagrangian dynamics, and beam bending. Use the 3-Minute Solving Guide before Appendix A when reviewing solution patterns.

**Assumed background.** Critical numbers, Fermat's Theorem, the Second Derivative Test, and single-variable optimization including Fermat's principle of least time ([[Curve Sketching, Rates and Optimization]]); explicit, implicit, and parametric differentiation ([[Differentiation Fundamentals and Techniques]]); arc length and integration by parts from integral calculus.

---

## 1. From optimizing numbers to optimizing functions

#### 1.1 Single-variable optimization and curve-shape problems

In [[Curve Sketching, Rates and Optimization]], every optimization problem asked for a **single real number** (or a finite tuple of numbers): the ground stake position $x = 6\text{ m}$ that minimizes wire length, the locomotive speed $v = 50\text{ mph}$ that minimizes cost per mile, or the rowing angle $\theta = 90^\circ$ that minimizes crossing time. Once the objective function $f(x)$ was written, you set $f'(x) = 0$ and checked the endpoints.

Many engineering design problems ask a deeper question: instead of picking one number, you must pick an **entire unknown function** $y(x)$ defined over an interval $[x_1, x_2]$. Consider four physical examples that appear across mechanical and civil engineering *(Weinstock, pp. 1-12; Taylor, pp. 215-218)*:

- **Shortest path (geodesic):** Which curve $y(x)$ joining $(x_1, y_1)$ to $(x_2, y_2)$ has the smallest arc length?
- **Fastest gravity chute (Brachistochrone):** Which frictionless track $y(x)$ carries a sliding mass from $A$ to $B$ under gravity in the least time?
- **Hanging cable (catenary):** What profile $y(x)$ does a uniform flexible cable of fixed length $L$ adopt between two towers so that its gravitational potential energy is minimized?
- **Deflected beam:** What deflection curve $w(x)$ does an elastic beam adopt under a distributed load $q(x)$ to minimize total potential energy (bending strain energy minus load work)?

You cannot solve these problems by differentiating with respect to $x$, because $x$ is just the coordinate along the curve. The unknown is the **function $y$ itself**, which lives in an infinite-dimensional space of curves. The mathematical machinery that optimizes quantities depending on an entire function is the **calculus of variations** *(Gelfand & Fomin, pp. 1-4)*.

### 1.2 Functionals and admissible curves

In ordinary calculus, a function $f$ takes a real number $x$ and returns a real number $f(x)$. In the calculus of variations, a **functional** takes an entire function $y(x)$ and returns a single real number, written $J[y]$ with square brackets to distinguish it from an ordinary function *(Gelfand & Fomin, pp. 4-10)*.

> [!info] Functional and admissible curve class
> A **functional** $J[y]$ of the basic single-integral form maps a smooth curve $y(x)$ on $[x_1, x_2]$ to a real number via:
> $$J[y] = \int_{x_1}^{x_2} F(x, y(x), y'(x))\,dx$$
> where $F(x, y, y')$ is a known smooth function called the **integrand** (or **Lagrangian** in mechanics).
>
> The **admissible class** $\mathcal{A}$ consists of all twice continuously differentiable functions $y \in C^2[x_1, x_2]$ that satisfy the prescribed **essential boundary conditions** $y(x_1) = y_1$ and $y(x_2) = y_2$.
>
> *(Gelfand & Fomin, pp. 8-15)*

> [!tip] Quick fact
> - **Function vs. functional:** A function maps $\mathbb{R} \to \mathbb{R}$ (number in, number out). A functional maps a set of curves to $\mathbb{R}$ (entire curve in, single number out).
> - **Boundary pinning:** In the fixed-endpoint problem, every trial curve $y(x)$ must pass through the exact same two endpoints $(x_1, y_1)$ and $(x_2, y_2)$.

### 1.3 Reducing an infinite-dimensional problem to Calculus 1

How can you take a "derivative" with respect to an unknown curve $y(x)$? The key structural idea, introduced by Lagrange, is to restrict the infinite-dimensional curve space to a **one-dimensional family** of curves that passes through the candidate optimum $y^*(x)$ *(Taylor, pp. 218-221; Gelfand & Fomin, pp. 11-15)*.

Suppose $y^*(x)$ is the curve that minimizes $J[y]$ among all admissible curves. Pick **any** smooth perturbation function $\eta(x)$ that vanishes at both endpoints:
$$\eta(x_1) = 0, \qquad \eta(x_2) = 0$$
Now construct a one-parameter family of neighboring curves parameterized by a single real scalar $\alpha$:
$$y(x; \alpha) = y^*(x) + \alpha\,\eta(x)$$
Because $\eta(x_1) = \eta(x_2) = 0$, every member of this family automatically passes through $(x_1, y_1)$ and $(x_2, y_2)$ for every value of $\alpha$. Substituting $y(x; \alpha)$ into the functional produces an **ordinary single-variable function** of the scalar parameter $\alpha$:
$$\Phi(\alpha) = J[y^* + \alpha\,\eta] = \int_{x_1}^{x_2} F\!\left(x,\, y^*(x) + \alpha\eta(x),\, (y^*)'(x) + \alpha\eta'(x)\right) dx$$

Since $y^*(x)$ minimizes $J[y]$ over all admissible curves, $\Phi(\alpha)$ must attain a local minimum at $\alpha = 0$ for **every** choice of the test function $\eta(x)$. By Fermat's Theorem from [[Curve Sketching, Rates and Optimization]], an interior local extremum of a differentiable single-variable function requires its first derivative to vanish:
$$\left.\frac{d\Phi}{d\alpha}\right|_{\alpha = 0} = 0 \qquad \text{for every smooth } \eta(x) \text{ with } \eta(x_1) = \eta(x_2) = 0$$

The quantity $\delta J = \left.\dfrac{d\Phi}{d\alpha}\right|_{\alpha = 0}\delta\alpha$ is called the **first variation** of $J$. Setting $\Phi'(0) = 0$ is the variational analog of setting $f'(c) = 0$.

![[cv-01-variation-family.webp|560]]
*Reduction of a variational problem to 1D calculus: (a) admissible family $y(x;\alpha) = y^*(x) + \alpha\eta(x)$ pinned at both endpoints; (b) the induced 1D function $\Phi(\alpha) = J[y^* + \alpha\eta]$ reaching a stationary point $\Phi'(0) = 0$ at $\alpha = 0$.*

> [!example] Worked Example 1. Evaluating an arc-length functional on competing curves
> Consider the planar arc-length functional joining $(0, 0)$ to $(1, 1)$:
> $$L[y] = \int_0^1 \sqrt{1 + (y'(x))^2}\,dx$$
> Evaluate $L[y]$ for four admissible curves passing through $(0, 0)$ and $(1, 1)$: **(a)** the straight line $y_1(x) = x$, **(b)** the parabola $y_2(x) = x^2$, **(c)** the cubic $y_3(x) = x^3$, and **(d)** the perturbed curve $y_4(x) = x + 0.5\sin(\pi x)$. *(Taylor, pp. 215-218)*
>
> **Basis.** Verify that each curve satisfies $y(0) = 0$ and $y(1) = 1$, compute $y'(x)$, and integrate $\sqrt{1 + (y')^2}$ on $[0, 1]$.
>
> **(a) Straight line $y_1(x) = x$:**
> $$y_1'(x) = 1$$
> $$L[y_1] = \int_0^1 \sqrt{1 + 1^2}\,dx = \sqrt{2} \approx 1.4142\text{ units}$$
>
> **(b) Parabola $y_2(x) = x^2$:**
> $$y_2'(x) = 2x$$
> Using $\int \sqrt{1 + u^2}\,du = \dfrac{u}{2}\sqrt{1 + u^2} + \dfrac{1}{2}\operatorname{arsinh}(u)$ with $u = 2x$ ($dx = du/2$):
> $$L[y_2] = \frac{1}{2}\int_0^2 \sqrt{1 + u^2}\,du = \frac{1}{2}\left[\frac{2\sqrt{5}}{2} + \frac{1}{2}\operatorname{arsinh}(2)\right] = \frac{\sqrt{5}}{2} + \frac{1}{4}\ln(2 + \sqrt{5}) \approx 1.4789\text{ units}$$
>
> **(c) Cubic $y_3(x) = x^3$:**
> $$y_3'(x) = 3x^2$$
> $$L[y_3] = \int_0^1 \sqrt{1 + 9x^4}\,dx \approx 1.5479\text{ units}$$
>
> **(d) Perturbed curve $y_4(x) = x + 0.5\sin(\pi x)$ (here $\alpha = 0.5$, $\eta(x) = \sin(\pi x)$):**
> $$y_4'(x) = 1 + 0.5\pi\cos(\pi x)$$
> $$L[y_4] = \int_0^1 \sqrt{1 + \left(1 + 0.5\pi\cos(\pi x)\right)^2}\,dx \approx 1.6775\text{ units}$$
>
> Every smooth departure from $y_1(x) = x$ increases the functional value above $\sqrt{2}$.
>
> > [!success] Answer
> > (a) $\boxed{L[y_1] = \sqrt{2} \approx 1.4142}$
> > (b) $\boxed{L[y_2] \approx 1.4789}$
> > (c) $\boxed{L[y_3] \approx 1.5479}$
> > (d) $\boxed{L[y_4] \approx 1.6775}$

---

## 2. The Euler-Lagrange equation and its three shortcuts

### 2.1 Deriving the Euler-Lagrange equation

To turn the stationary condition $\Phi'(0) = 0$ into a differential equation for $y^*(x)$, differentiate $\Phi(\alpha) = \int_{x_1}^{x_2} F(x, y^* + \alpha\eta, (y^*)' + \alpha\eta')\,dx$ under the integral sign using the multivariable chain rule *(Gelfand & Fomin, pp. 14-18; Taylor, pp. 218-222)*:

$$\Phi'(0) = \int_{x_1}^{x_2} \left(\frac{\partial F}{\partial y}\eta(x) + \frac{\partial F}{\partial y'}\eta'(x)\right) dx = 0$$

In this integral, $\eta(x)$ appears in the first term while $\eta'(x)$ appears in the second term. To factor out $\eta(x)$ cleanly, integrate the second term **by parts**, choosing $u = \dfrac{\partial F}{\partial y'}$ and $dv = \eta'(x)\,dx$:

$$\int_{x_1}^{x_2} \frac{\partial F}{\partial y'}\eta'(x)\,dx = \left[\frac{\partial F}{\partial y'}\eta(x)\right]_{x_1}^{x_2} - \int_{x_1}^{x_2} \frac{d}{dx}\!\left(\frac{\partial F}{\partial y'}\right)\eta(x)\,dx$$

Because the endpoints are fixed, $\eta(x_1) = 0$ and $\eta(x_2) = 0$, so the boundary bracket vanishes identically. Substituting the remaining integral back into $\Phi'(0) = 0$ gives:

$$\int_{x_1}^{x_2} \left[\frac{\partial F}{\partial y} - \frac{d}{dx}\!\left(\frac{\partial F}{\partial y'}\right)\right]\eta(x)\,dx = 0$$

This equation must hold for **every** smooth function $\eta(x)$ that vanishes at $x_1$ and $x_2$. Suppose the bracketed expression $M(x) = \dfrac{\partial F}{\partial y} - \dfrac{d}{dx}\!\left(\dfrac{\partial F}{\partial y'}\right)$ were nonzero (say, strictly positive) at some interior point $x_0 \in (x_1, x_2)$. By continuity, $M(x) > 0$ on some small subinterval $(a, b)$ around $x_0$. You could then pick a smooth "bump" function $\eta(x)$ that is strictly positive inside $(a, b)$ and zero everywhere outside $(a, b)$. That choice forces $\int_{x_1}^{x_2} M(x)\eta(x)\,dx > 0$ and contradicts $\Phi'(0) = 0$. Therefore, $M(x)$ must be zero at every point of $[x_1, x_2]$.

> [!info] Fundamental Lemma and the Euler-Lagrange equation
> **Fundamental Lemma of the Calculus of Variations:** If $M(x)$ is continuous on $[x_1, x_2]$ and $\int_{x_1}^{x_2} M(x)\eta(x)\,dx = 0$ for every smooth function $\eta(x)$ satisfying $\eta(x_1) = \eta(x_2) = 0$, then $M(x) = 0$ identically on $[x_1, x_2]$.
>
> **Euler-Lagrange equation:** A necessary condition for $y(x) \in C^2[x_1, x_2]$ to make $J[y] = \int_{x_1}^{x_2} F(x, y, y')\,dx$ stationary is that $y(x)$ satisfies the second-order ordinary differential equation:
> $$\frac{\partial F}{\partial y} - \frac{d}{dx}\!\left(\frac{\partial F}{\partial y'}\right) = 0$$
> Solutions of the Euler-Lagrange equation are called **extremals** of $J$.
>
> *(Gelfand & Fomin, pp. 9-18)*

> [!tip] Quick fact
> - **Partial vs. total derivative:** In the Euler-Lagrange equation, $\dfrac{\partial F}{\partial y}$ and $\dfrac{\partial F}{\partial y'}$ treat $x$, $y$, and $y'$ as three **independent** variables. The outer $\dfrac{d}{dx}$ is a **total derivative** along the curve $y(x)$, so it differentiates through $x$, $y(x)$, and $y'(x)$ via the chain rule.
> - **Expanded form:** Carrying out the total derivative gives $F_y - F_{xy'} - F_{yy'}y' - F_{y'y'}y'' = 0$, confirming that Euler-Lagrange is generally a second-order ODE whose two integration constants are fixed by $y(x_1) = y_1$ and $y(x_2) = y_2$.

### 2.2 The three high-speed special cases (first integrals)

Writing out the full second-order ODE is often unnecessary. Whenever the integrand $F(x, y, y')$ is missing one of its variables, the Euler-Lagrange equation integrates immediately to a **first-order** differential equation *(Gelfand & Fomin, pp. 18-20; Taylor, pp. 222-226)*:

| Missing variable | Condition on $F$ | Immediate first integral | Name / Engineering meaning |
|---|---|---|---|
| No explicit $y$ | $F = F(x, y')$ ($\partial F/\partial y = 0$) | $\dfrac{\partial F}{\partial y'} = C$ | **Cyclic (ignorable) coordinate** (conserved generalized momentum) |
| No explicit $x$ | $F = F(y, y')$ ($\partial F/\partial x = 0$) | $F - y'\dfrac{\partial F}{\partial y'} = C$ | **Beltrami identity** (conserved energy / Hamiltonian) |
| Neither $x$ nor $y$ | $F = F(y')$ (with $F_{y'y'} \neq 0$) | $y' = C_1 \implies y = C_1 x + C_2$ | **Straight-line extremal** (geodesics in flat space) |

The **Beltrami identity** (1868) is the single most useful shortcut in variational calculus. Its proof takes three lines by computing the total derivative of $F - y'F_{y'}$ with respect to $x$:

$$\frac{d}{dx}\!\left(F - y'\frac{\partial F}{\partial y'}\right) = \frac{\partial F}{\partial x} + \frac{\partial F}{\partial y}y' + \frac{\partial F}{\partial y'}y'' - y''\frac{\partial F}{\partial y'} - y'\frac{d}{dx}\!\left(\frac{\partial F}{\partial y'}\right)$$

The two $y''$ terms cancel identically, leaving:

$$\frac{d}{dx}\!\left(F - y'\frac{\partial F}{\partial y'}\right) = \frac{\partial F}{\partial x} + y'\underbrace{\left[\frac{\partial F}{\partial y} - \frac{d}{dx}\!\left(\frac{\partial F}{\partial y'}\right)\right]}_{=\,0\text{ by Euler-Lagrange}} = \frac{\partial F}{\partial x}$$

Whenever $F$ does not depend explicitly on $x$ ($\partial F/\partial x = 0$), the right-hand side is zero, so $F - y'\dfrac{\partial F}{\partial y'} = C$ is constant along every extremal *(Weinstock, pp. 20-23)*.

> [!tip] Quick fact
> - **Check for missing variables first:** Before writing the full Euler-Lagrange ODE, inspect $F(x, y, y')$. Missing $y$ drops straight to $F_{y'} = C$; missing $x$ drops straight to the Beltrami identity $F - y'F_{y'} = C$.
> - **Swap independent variable when helpful:** If $x$ appears explicitly in $F(x, y, y')$ but $y$ does not, or vice versa, rewriting the integral as $\int \tilde{F}(y, x, x')\,dy$ with $x' = dx/dy$ can turn a messy second-order ODE into a one-line Beltrami problem.

### 2.3 Stationary vs. minimum: Legendre condition and convexity

In [[Curve Sketching, Rates and Optimization]], Worked Example 10(d) showed a classic trap: setting $T'(\theta) = 0$ gave $\theta = 30^\circ$, which turned out to be a **local maximum** of travel time rather than a minimum. The exact same caution applies to the Euler-Lagrange equation. Because $\Phi'(0) = 0$ is only a first-derivative condition, an extremal curve can be a local minimum, a local maximum, or a saddle point in function space *(Troutman, pp. 34-48; Gelfand & Fomin, pp. 103-106)*.

Computing the second derivative $\Phi''(0)$ leads to two practical tests:

> [!info] Legendre necessary condition and convexity sufficient condition
> 1. **Legendre necessary condition:** If $y^*(x)$ is a local minimum of $J[y] = \int_{x_1}^{x_2} F(x, y, y')\,dx$, then along $y^*(x)$:
>    $$\frac{\partial^2 F}{\partial (y')^2} \ge 0 \qquad \text{for all } x \in [x_1, x_2]$$
>    (Reverse the inequality to $\le 0$ for a local maximum.)
> 2. **Global convexity sufficient condition (Troutman):** If $F(x, y, y')$ is **jointly convex** in the pair $(y, y')$ for every $x \in [x_1, x_2]$, then any smooth extremal $y^*(x)$ satisfying the Euler-Lagrange equation is guaranteed to be a **global minimum** of $J[y]$ over all admissible curves.
>
> *(Troutman, p. 43; Gelfand & Fomin, pp. 103-105)*

For the planar arc-length integrand $F(y') = \sqrt{1 + (y')^2}$, we have $F_{y'y'} = (1 + (y')^2)^{-3/2} > 0$ everywhere and $F$ is independent of $y$, so $F$ is strictly convex in $(y, y')$. That proves the straight line is the unique **global minimum** of arc length.

![[cv-02-geodesic-and-catenoid.webp|560]]
*Two classic extremals: (a) planar geodesic $y = x$ compared against smooth detours on $[0, 1]$; (b) minimal surface of revolution (catenoid) between two coaxial rings of radius $R = 1\text{ m}$ separated by $2a = 1\text{ m}$. The blue profile is the stable lower-area catenoid ($c_1 = 0.848\text{ m}$) and the dashed red profile is the unstable deeper-neck extremal ($c_2 = 0.235\text{ m}$).*

> [!example] Worked Example 2. Planar geodesic and the minimal surface of revolution (catenoid)
> **(a)** Prove using the Euler-Lagrange equation that the shortest smooth plane curve joining $(x_1, y_1)$ to $(x_2, y_2)$ is a straight line *(Taylor, p. 220)*.
> **(b)** A soap film spans two coaxial circular wire rings of radius $R = 1.0\text{ m}$ placed at $x = -a$ and $x = +a$, with $a = 0.5\text{ m}$ (total separation $2a = 1.0\text{ m}$). Minimizing surface tension energy minimizes the area of revolution:
> $$A[y] = 2\pi \int_{-a}^{a} y\sqrt{1 + (y')^2}\,dx$$
> Derive the extremal profile $y(x)$ via the Beltrami identity, find both catenoid neck radii $c$ for $R = 1.0\text{ m}$ and $a = 0.5\text{ m}$, and compare their surface areas against a cylinder and against two flat circular disks *(Taylor, pp. 225-228; Weinstock, pp. 28-31)*.
>
> **Basis.** Use Case 3 ($F$ depends only on $y'$) in (a) and the Beltrami identity ($F$ has no explicit $x$) in (b). Carry units in SI ($\text{m}$, $\text{m}^2$).
>
> **(a) Shortest path in the plane:**
> The functional is $L[y] = \int_{x_1}^{x_2} \sqrt{1 + (y')^2}\,dx$, so $F(y') = \sqrt{1 + (y')^2}$ is independent of both $x$ and $y$.
> By Case 1 ($\partial F/\partial y = 0$):
> $$\frac{\partial F}{\partial y'} = \frac{y'}{\sqrt{1 + (y')^2}} = C$$
> Solving for $y'$ yields a constant slope $m = C/\sqrt{1 - C^2}$:
> $$y'(x) = m \implies y(x) = mx + b$$
> Applying the endpoints $(x_1, y_1)$ and $(x_2, y_2)$ determines the unique straight line. Since $F_{y'y'} = (1 + (y')^2)^{-3/2} > 0$, it is a global minimum.
>
> **(b) Soap film (catenoid) via Beltrami identity:**
> Drop the constant factor $2\pi$ and set $F(y, y') = y\sqrt{1 + (y')^2}$. Because $F$ has no explicit $x$, apply the Beltrami identity $F - y'F_{y'} = c$:
> $$y\sqrt{1 + (y')^2} - y'\left(\frac{y\,y'}{\sqrt{1 + (y')^2}}\right) = c$$
> Combine over the common denominator $\sqrt{1 + (y')^2}$:
> $$\frac{y\left(1 + (y')^2\right) - y(y')^2}{\sqrt{1 + (y')^2}} = \frac{y}{\sqrt{1 + (y')^2}} = c$$
> Square and isolate $y' = dy/dx$:
> $$y^2 = c^2\left(1 + (y')^2\right) \implies \frac{dy}{dx} = \pm\sqrt{\frac{y^2}{c^2} - 1}$$
> Separate variables and integrate using $\int \dfrac{du}{\sqrt{u^2 - 1}} = \operatorname{arcosh}(u)$:
> $$\int \frac{dy}{\sqrt{(y/c)^2 - 1}} = \pm\int dx \implies c\operatorname{arcosh}\!\left(\frac{y}{c}\right) = \pm(x - x_0)$$
> $$y(x) = c\cosh\!\left(\frac{x - x_0}{c}\right)$$
> By symmetry of the equal rings at $x = \pm a$, the neck sits at $x_0 = 0$, giving $y(x) = c\cosh(x/c)$ with boundary condition:
> $$c\cosh\!\left(\frac{a}{c}\right) = R \implies c\cosh\!\left(\frac{0.5\text{ m}}{c}\right) = 1.0\text{ m}$$
> Solving numerically for $c > 0$ gives **two** positive roots:
> - **Stable (shallow-neck) catenoid:** $c_1 = 0.8483\text{ m}$.
> - **Unstable (deep-neck) catenoid:** $c_2 = 0.2351\text{ m}$.
>
> The surface area of a symmetric catenoid is $A(c) = 2\pi \int_{-a}^{a} c\cosh^2(x/c)\,dx = 2\pi c\left[a + \dfrac{c}{2}\sinh\!\left(\dfrac{2a}{c}\right)\right]$:
> - **Stable catenoid ($c_1 = 0.8483\text{ m}$):**
> $$A_1 = 2\pi(0.8483\text{ m})\left[0.5\text{ m} + \frac{0.8483\text{ m}}{2}\sinh\!\left(\frac{1.0}{0.8483}\right)\right] = 5.9918\text{ m}^2$$
> - **Unstable catenoid ($c_2 = 0.2351\text{ m}$):**
> $$A_2 = 2\pi(0.2351\text{ m})\left[0.5\text{ m} + \frac{0.2351\text{ m}}{2}\sinh\!\left(\frac{1.0}{0.2351}\right)\right] = 6.8457\text{ m}^2$$
> - **Cylinder ($y = 1.0\text{ m}$):** $A_{\text{cyl}} = 2\pi(1.0\text{ m})(1.0\text{ m}) = 6.2832\text{ m}^2$.
> - **Two flat disks (Goldschmidt broken film):** $A_{\text{disks}} = 2\pi R^2 = 2\pi(1.0\text{ m})^2 = 6.2832\text{ m}^2$.
>
> Because $A_1 = 5.99\text{ m}^2 < A_{\text{disks}} = 6.28\text{ m}^2 < A_2 = 6.85\text{ m}^2$, the shallow-neck catenoid is the global minimum at $a/R = 0.5$. (If you pull the rings apart past $a/R \approx 0.5277$, two flat disks have smaller area than any catenoid; past $a/R \approx 0.6627$, no catenoid solution exists at all and the soap film snaps into two disks.)
>
> > [!success] Answer
> > (a) $\boxed{y(x) = mx + b}$ (straight line)
> > (b) Profile $\boxed{y(x) = c\cosh(x/c)}$; stable neck $\boxed{c_1 = 0.848\text{ m}}$ with $\boxed{A_1 = 5.992\text{ m}^2}$ (beats cylinder and two disks at $6.283\text{ m}^2$); unstable neck $\boxed{c_2 = 0.235\text{ m}}$ with $\boxed{A_2 = 6.846\text{ m}^2}$.

---

## 3. The Brachistochrone problem and the cycloid

### 3.1 Physical setup and Johann Bernoulli's 1696 challenge

In June 1696, Johann Bernoulli published a challenge to the mathematicians of Europe in *Acta Eruditorum*: given two points $A$ and $B$ in a vertical plane, with $B$ lower than $A$ and not directly beneath it, find the curve joining $A$ to $B$ along which a bead released from rest slides under uniform gravity (without friction) in the **shortest possible time**. He named it the **Brachistochrone** (from Greek *brachistos*, shortest, and *chronos*, time) *(Taylor, pp. 222-225; Weinstock, pp. 24-28)*.

Five solutions arrived: from Johann Bernoulli himself, his brother Jakob Bernoulli, Gottfried Leibniz, Guillaume de l'Hôpital, and Isaac Newton (who solved it in one evening after returning from the Royal Mint and submitted his solution anonymously, though Bernoulli famously recognized him "from the claw of the lion").

To build the travel-time functional, place the origin at the starting point $A(0, 0)$ and point the **$+y$-axis vertically downward** so that $y \ge 0$ everywhere along the track and the target sits at $B(x_2, y_2)$ with $x_2 > 0$ and $y_2 > 0$. By conservation of mechanical energy for a frictionless bead starting from rest at $y = 0$:

$$\frac{1}{2}mv^2 = mgy \implies v(y) = \sqrt{2gy}$$

The bead's speed depends **only** on how far it has dropped vertically, not on the shape of the path it took to get there. An infinitesimal arc segment along the curve has length $ds = \sqrt{dx^2 + dy^2} = \sqrt{1 + (y')^2}\,dx$, so the time $dt = ds/v$ integrated from $A$ to $B$ gives the **Brachistochrone functional**:

$$T[y] = \int_0^{x_2} \frac{ds}{v} = \frac{1}{\sqrt{2g}} \int_0^{x_2} \sqrt{\frac{1 + (y')^2}{y}}\,dx$$

> [!tip] Quick fact
> - **Sign convention:** Always point $+y$ **downward** from the release point $A(0, 0)$ in the Brachistochrone setup so that $v = \sqrt{2gy}$ stays real and clean without minus signs under the radical.
> - **Non-horizontal launch:** Any curve with $y(0) = 0$ and $y'(0) = 0$ (such as $y = kx^2$) gives a bead zero initial acceleration along the track, so the travel-time integral $\int_0^{x_2} dx/x$ diverges to infinity. A fast track must drop steeply at the start.

### 3.2 Solving the Brachistochrone via the Beltrami identity

Drop the constant factor $1/\sqrt{2g}$ and inspect the integrand:

$$F(y, y') = \sqrt{\frac{1 + (y')^2}{y}}$$

Because $x$ does not appear explicitly in $F$, the **Beltrami identity** $F - y'F_{y'} = C$ applies immediately *(Taylor, pp. 222-225; Gelfand & Fomin, pp. 19-20)*:

$$\frac{\partial F}{\partial y'} = \frac{y'}{\sqrt{y\left(1 + (y')^2\right)}}$$

Substitute into $F - y'\dfrac{\partial F}{\partial y'} = C$:

$$\sqrt{\frac{1 + (y')^2}{y}} - \frac{(y')^2}{\sqrt{y\left(1 + (y')^2\right)}} = C$$

Combine over the common denominator $\sqrt{y(1 + (y')^2)}$:

$$\frac{1 + (y')^2 - (y')^2}{\sqrt{y\left(1 + (y')^2\right)}} = \frac{1}{\sqrt{y\left(1 + (y')^2\right)}} = C$$

Square both sides and define a positive geometric constant $2R = \dfrac{1}{C^2}$:

$$y\left(1 + (y')^2\right) = 2R$$

Solve for $y' = dy/dx$ (taking the positive sign on the descending branch):

$$\frac{dy}{dx} = \sqrt{\frac{2R - y}{y}} \implies dx = \sqrt{\frac{y}{2R - y}}\,dy$$

To eliminate the square root cleanly, introduce the parametric angle $\theta \in [0, 2\pi]$ via the substitution:

$$y(\theta) = R(1 - \cos\theta) = 2R\sin^2\!\left(\frac{\theta}{2}\right)$$

Then $dy = R\sin\theta\,d\theta$, and $2R - y = R(1 + \cos\theta) = 2R\cos^2(\theta/2)$, so the radical simplifies to $\tan(\theta/2)$:

$$dx = \sqrt{\frac{2R\sin^2(\theta/2)}{2R\cos^2(\theta/2)}}\,R\sin\theta\,d\theta = \frac{\sin(\theta/2)}{\cos(\theta/2)}\cdot 2R\sin\!\left(\frac{\theta}{2}\right)\cos\!\left(\frac{\theta}{2}\right)d\theta = 2R\sin^2\!\left(\frac{\theta}{2}\right)d\theta = R(1 - \cos\theta)\,d\theta$$

Integrating with $x(0) = 0$ at $\theta = 0$ yields the exact parametric equations of an **inverted cycloid** traced by a point on the rim of a wheel of radius $R$ rolling along the underside of the horizontal line $y = 0$:

> [!info] Brachistochrone curve (inverted cycloid)
> The frictionless curve of fastest descent from $A(0, 0)$ to $B(x_2, y_2)$ under uniform gravity (with $+y$ downward) is the **inverted cycloid**:
> $$x(\theta) = R(\theta - \sin\theta), \qquad y(\theta) = R(1 - \cos\theta)$$
> where the rolling-circle radius $R > 0$ and terminal parameter $\theta_2 \in (0, 2\pi)$ are uniquely determined by the endpoint conditions $x(\theta_2) = x_2$ and $y(\theta_2) = y_2$.
>
> The exact travel time from $\theta = 0$ to $\theta = \theta_2$ is:
> $$T_{\text{cyc}} = \theta_2 \sqrt{\frac{R}{g}}$$
>
> *(Taylor, pp. 222-225; Gelfand & Fomin, pp. 19-20)*

Notice how clean the travel-time formula $T_{\text{cyc}} = \theta_2\sqrt{R/g}$ is! You can verify it directly in two lines: along the cycloid, $ds = \sqrt{dx^2 + dy^2} = R\sqrt{(1 - \cos\theta)^2 + \sin^2\theta}\,d\theta = 2R\sin(\theta/2)\,d\theta$, while $v = \sqrt{2gy} = 2\sqrt{gR}\sin(\theta/2)$. The $\sin(\theta/2)$ factors cancel identically, leaving:

$$dt = \frac{ds}{v} = \sqrt{\frac{R}{g}}\,d\theta \implies T = \int_0^{\theta_2} \sqrt{\frac{R}{g}}\,d\theta = \theta_2\sqrt{\frac{R}{g}}$$

The parameter $\theta$ is literally **proportional to elapsed time**!

### 3.3 Johann Bernoulli's optical shortcut (Fermat's principle and Snell's law)

In [[Curve Sketching, Rates and Optimization]] (Section 4.3), minimizing travel time across two media with speeds $v_1$ and $v_2$ produced **Snell's law**: $\dfrac{\sin\alpha_1}{v_1} = \dfrac{\sin\alpha_2}{v_2}$, where $\alpha$ is the angle measured from the normal (vertical) line.

Johann Bernoulli realized that a falling bead obeys the exact same optical law *(Taylor, pp. 223-224; Lanczos, pp. 3-8)*. Slice the vertical drop into infinitely many thin horizontal layers, where the local wave speed in the layer at depth $y$ is $v(y) = \sqrt{2gy}$. By Fermat's principle of least time, a light ray crossing this stratified medium must satisfy Snell's law continuously at every depth:

$$\frac{\sin\alpha}{v(y)} = \text{const} = \frac{1}{\sqrt{4gR}}$$

Because $\alpha$ is the angle between the tangent to the curve and the vertical ($y$-axis), $\tan\alpha = \dfrac{dx}{dy} = \dfrac{1}{y'}$, which gives $\sin\alpha = \dfrac{1}{\sqrt{1 + (y')^2}}$. Substituting $\sin\alpha$ and $v(y) = \sqrt{2gy}$ into Snell's law gives:

$$\frac{1}{\sqrt{2gy}\sqrt{1 + (y')^2}} = \frac{1}{\sqrt{4gR}} \implies y\left(1 + (y')^2\right) = 2R$$

This is the **exact same first-order differential equation** obtained from the Beltrami identity, derived in three lines directly from Calculus 1 optimization.

### 3.4 Dipping below the target and the tautochrone property

Two physical features of the inverted cycloid surprise almost every student seeing the Brachistochrone for the first time *(Taylor, pp. 222-225; Weinstock, pp. 24-28)*:

1. **The dip threshold ($x_2/y_2 > \pi/2$):** At the bottom of the cycloid arch ($\theta = \pi$), the coordinates are $x(\pi) = \pi R$ and $y(\pi) = 2R$, giving the aspect ratio:
   $$\frac{x(\pi)}{y(\pi)} = \frac{\pi R}{2R} = \frac{\pi}{2} \approx 1.5708$$

| Aspect ratio $x_2/y_2$ | Terminal angle $\theta_2$ | Track geometry |
|---|---|---|
| $x_2/y_2 < \pi/2$ | $0 < \theta_2 < \pi$ | Monotonic descent all the way to $B$ |
| $x_2/y_2 = \pi/2$ | $\theta_2 = \pi$ | Horizontal arrival right at the lowest point ($y_2 = 2R$) |
| $x_2/y_2 > \pi/2$ | $\pi < \theta_2 < 2\pi$ | **Dips below $B$** to $y_{\max} = 2R$ at $x = \pi R$, then climbs up to $B$ |

   Physically, when $x_2/y_2 > \pi/2$, trading a slightly longer total arc for a steeper early plunge gives the bead much higher speed across the middle of the journey.
2. **The tautochrone (isochrone) property:** Suppose a bead is released from rest at **any** starting point $\theta_0 \in [0, \pi)$ along an inverted cycloid of radius $R$, not just at the top cusp $\theta_0 = 0$. What is its travel time to the bottom ($\theta = \pi$)? Starting from depth $y_0 = R(1 - \cos\theta_0)$, its speed at depth $y$ is $v = \sqrt{2g(y - y_0)}$. Evaluating the arc-length integral from $\theta_0$ to $\pi$ using half-angle identities yields:
   $$T(\theta_0 \to \pi) = \sqrt{\frac{R}{g}} \int_{\theta_0}^{\pi} \frac{\sin(\theta/2)}{\sqrt{\cos^2(\theta_0/2) - \cos^2(\theta/2)}}\,d\theta = \pi\sqrt{\frac{R}{g}}$$
   The dependence on $\theta_0$ cancels completely! Every bead released anywhere on the cycloid reaches the bottom in the exact same time $T = \pi\sqrt{R/g}$. In 1659, Christiaan Huygens used this property to build an **isochronous pendulum clock** whose period remained independent of swing amplitude by wrapping the pendulum string against cycloidal cheeks.

> [!tip] Quick fact
> - **Vertical launch:** At $\theta = 0$, $y'(0) = \cot(0) = +\infty$, so every Brachistochrone starts **straight down** (vertical tangent) to maximize initial gravitational acceleration.
> - **Dip rule:** Check $x_2/y_2$ against $\pi/2 \approx 1.5708$. Whenever $x_2/y_2 > \pi/2$, the fastest descent curve goes **lower than the finish line** before rising to meet it.

![[cv-03-brachistochrone-comparison.webp|560]]
*Quantitative Brachistochrone and Tautochrone behavior: (a) descent from $A(0, 0)$ to $B(4\text{ m}, 1\text{ m})$ showing the cycloid dipping to $y_{\max} = 1.50\text{ m}$ and beating the circular arc, parabola, and straight line; (b) three beads released from different heights on a $R = 2.0\text{ m}$ cycloid all reaching the bottom at $T = \pi\sqrt{R/g} = 1.419\text{ s}$.*

> [!example] Worked Example 3. Exact Brachistochrone chute vs. competing tracks
> A frictionless gravity chute connects $A(0, 0)$ to $B(4.0\text{ m}, 1.0\text{ m})$ (with $+y$ downward and $g = 9.81\text{ m/s}^2$).
> **(a)** Determine whether the Brachistochrone dips below $B$, solve for $\theta_2$, $R$, maximum dip depth $y_{\max}$, and exact cycloid descent time $T_{\text{cyc}}$.
> **(b)** Compare $T_{\text{cyc}}$ against a straight-line ramp, a downward-curving parabola $y = \frac{1}{16}(8x - x^2)$, and a circular arc tangent to the vertical at $A$ passing through $B$. *(Taylor, p. 233, Prob. 6.13)*
>
> **Basis.** Use $x(\theta) = R(\theta - \sin\theta)$, $y(\theta) = R(1 - \cos\theta)$, and $g = 9.81\text{ m/s}^2$.
>
> **(a) Brachistochrone parameters and descent time:**
> First check the aspect ratio against $\pi/2$:
> $$\frac{x_2}{y_2} = \frac{4.0\text{ m}}{1.0\text{ m}} = 4.000 > \frac{\pi}{2} \approx 1.5708$$
> Because $4.000 > 1.5708$, we have $\theta_2 > \pi$, so the chute **dips below** $B$.
>
> Eliminate $R$ by dividing $x(\theta_2)$ by $y(\theta_2)$:
> $$\frac{\theta_2 - \sin\theta_2}{1 - \cos\theta_2} = \frac{x_2}{y_2} = 4.000$$
> Solving this transcendental equation numerically (for example, by Newton-Raphson from [[Differentials, Newton-Raphson and Indeterminate Forms]]):
> $$\theta_2 = 4.3761\text{ rad} \quad (250.73^\circ)$$
> Recover the rolling-circle radius $R$ from $y_2 = R(1 - \cos\theta_2)$:
> $$R = \frac{y_2}{1 - \cos(4.3761\text{ rad})} = \frac{1.0\text{ m}}{1 - (-0.3300)} = 0.7519\text{ m}$$
> Maximum dip depth occurs at $\theta = \pi$ ($x = \pi R = 2.362\text{ m}$):
> $$y_{\max} = 2R = 2(0.7519\text{ m}) = 1.5037\text{ m}$$
> Exact cycloid descent time:
> $$T_{\text{cyc}} = \theta_2\sqrt{\frac{R}{g}} = (4.3761\text{ rad})\sqrt{\frac{0.7519\text{ m}}{9.81\text{ m/s}^2}} = 1.2115\text{ s}$$
>
> **(b) Comparison against competing tracks:**
> - **Straight-line ramp:** Length $L = \sqrt{(4.0\text{ m})^2 + (1.0\text{ m})^2} = \sqrt{17}\text{ m} = 4.1231\text{ m}$, constant acceleration along ramp $a = g(y_2/L) = 9.81(1/\sqrt{17}) = 2.3793\text{ m/s}^2$:
> $$T_{\text{line}} = \sqrt{\frac{2L}{a}} = \sqrt{\frac{2L^2}{g y_2}} = \sqrt{\frac{2(17\text{ m}^2)}{(9.81\text{ m/s}^2)(1.0\text{ m})}} = 1.8617\text{ s}$$
> - **Concave-down parabola $y = \frac{1}{16}(8x - x^2)$:** Starts with finite slope $y'(0) = 0.5$ and arrives horizontally at $(4, 1)$. Numerical quadrature of $\int_0^4 \sqrt{1 + (y')^2}/\sqrt{2gy}\,dx$ gives $T_{\text{para}} = 1.5034\text{ s}$.
> - **Circular arc tangent to vertical at $A$:** Center at $(R_a, 0)$ with $(4 - R_a)^2 + 1^2 = R_a^2 \implies R_a = 17/8 = 2.125\text{ m}$ (ending at $\phi_2 = \arccos(1 - 4/2.125) = 151.93^\circ$). Numerical quadrature gives $T_{\text{arc}} = 1.2633\text{ s}$.
>
> The cycloid beats the straight line by $(1.8617 - 1.2115)/1.8617 = 34.9\%$ and still beats the closely matching circular arc by $0.052\text{ s}$.
>
> > [!success] Answer
> > (a) Dips below $B$ to $\boxed{y_{\max} = 1.504\text{ m}}$ ($\theta_2 = 4.376\text{ rad}$, $R = 0.752\text{ m}$); $\boxed{T_{\text{cyc}} = 1.211\text{ s}}$.
> > (b) Straight line: $\boxed{1.862\text{ s}}$; parabola: $\boxed{1.503\text{ s}}$; circular arc: $\boxed{1.263\text{ s}}$ (cycloid is fastest by $34.9\%$ over the straight ramp).

> [!example] Worked Example 4. Tautochrone drop time and Snell's law verification
> An inverted cycloid track has rolling-circle radius $R = 2.0\text{ m}$ ($g = 9.81\text{ m/s}^2$).
> **(a)** Find the time for a bead released from rest at any point on the descending half-arch to reach the bottom ($\theta = \pi$).
> **(b)** At depth $y = 1.0\text{ m}$ on the track, compute the angle $\alpha$ between the tangent and the vertical, the bead speed $v$, and verify that $\sin\alpha / v = 1/\sqrt{4gR}$. *(Taylor, pp. 224-225)*
>
> **Basis.** Use $T = \pi\sqrt{R/g}$, $y = R(1 - \cos\theta)$, and $\tan\alpha = dx/dy = \tan(\theta/2) \implies \alpha = \theta/2$.
>
> **(a) Tautochrone arrival time:**
> $$T = \pi\sqrt{\frac{R}{g}} = \pi\sqrt{\frac{2.0\text{ m}}{9.81\text{ m/s}^2}} = 1.4185\text{ s}$$
>
> **(b) Snell's law check at $y = 1.0\text{ m}$:**
> Find $\theta$ from $y = R(1 - \cos\theta)$:
> $$1.0\text{ m} = (2.0\text{ m})(1 - \cos\theta) \implies \cos\theta = 0.5 \implies \theta = \frac{\pi}{3}\text{ rad } (60^\circ)$$
> Angle with the vertical:
> $$\alpha = \frac{\theta}{2} = \frac{\pi}{6}\text{ rad } (30^\circ)$$
> Bead speed from energy conservation:
> $$v = \sqrt{2gy} = \sqrt{2(9.81\text{ m/s}^2)(1.0\text{ m})} = 4.4294\text{ m/s}$$
> Evaluate Snell's ratio and compare to the theoretical constant $1/\sqrt{4gR}$:
> $$\frac{\sin\alpha}{v} = \frac{\sin 30^\circ}{4.4294\text{ m/s}} = \frac{0.5}{4.4294\text{ m/s}} = 0.11288\text{ s/m}$$
> $$\frac{1}{\sqrt{4gR}} = \frac{1}{\sqrt{4(9.81\text{ m/s}^2)(2.0\text{ m})}} = \frac{1}{\sqrt{78.48\text{ m}^2/\text{s}^2}} = 0.11288\text{ s/m}$$
> The two match identically.
>
> > [!success] Answer
> > (a) $\boxed{T = 1.419\text{ s}}$ (independent of release height)
> > (b) $\boxed{\alpha = 30^\circ}$, $\boxed{v = 4.429\text{ m/s}}$, and $\boxed{\sin\alpha / v = 0.1129\text{ s/m} = 1/\sqrt{4gR}}$.

---

## 4. Constrained variations and mechanics applications

### 4.1 Isoperimetric problems and Lagrange multipliers

Many engineering optimization problems require minimizing one functional while holding a **second integral** fixed: minimizing the potential energy of a hanging cable of **fixed length $L$**, or maximizing the enclosed area of a closed loop of **fixed perimeter $L$** (Queen Dido's problem). These are called **isoperimetric problems** *(Gelfand & Fomin, pp. 42-46; Weinstock, pp. 48-55)*.

> [!info] Isoperimetric problem (Euler's Lagrange-multiplier rule)
> To extremize $J[y] = \int_{x_1}^{x_2} F(x, y, y')\,dx$ subject to an integral constraint
> $$K[y] = \int_{x_1}^{x_2} G(x, y, y')\,dx = L$$
> (assuming $y$ is not an extremal of $K$ alone), form the **augmented integrand** with a constant **Lagrange multiplier** $\lambda$:
> $$H(x, y, y') = F(x, y, y') + \lambda\,G(x, y, y')$$
> and apply the standard Euler-Lagrange equation (or Beltrami identity if $H$ has no explicit $x$) to $H$:
> $$\frac{\partial H}{\partial y} - \frac{d}{dx}\!\left(\frac{\partial H}{\partial y'}\right) = 0$$
> The three constants ($C_1$, $C_2$, and $\lambda$) are fixed by the two boundary conditions $y(x_1) = y_1$, $y(x_2) = y_2$, and the constraint $K[y] = L$.
>
> *(Gelfand & Fomin, p. 43)*

### 4.2 The hanging cable (catenary) vs. the parabola

Consider a uniform flexible cable (or transmission line) of constant linear mass density $\rho$ (in $\text{kg/m}$) and fixed total length $L$ suspended between two towers at $(-d, 0)$ and $(d, 0)$ *(Weinstock, pp. 50-53)*. In static equilibrium, the cable adopts the profile $y(x)$ that minimizes its gravitational potential energy:

$$V[y] = \int_{-d}^{d} \rho g y\sqrt{1 + (y')^2}\,dx \qquad \text{subject to} \qquad \int_{-d}^{d} \sqrt{1 + (y')^2}\,dx = L$$

Form the augmented integrand $H(y, y') = (\rho g y + \lambda)\sqrt{1 + (y')^2}$. Because $H$ does not depend explicitly on $x$, apply the Beltrami identity $H - y'H_{y'} = C$:

$$\frac{\rho g y + \lambda}{\sqrt{1 + (y')^2}} = C$$

Define $a = C / (\rho g)$ (which has units of length and equals $H_0 / (\rho g)$, the ratio of horizontal cable tension to weight per unit length) and shift the vertical constant $y_0 = -\lambda/(\rho g)$. Separating variables yields the **catenary** (from Latin *catena*, chain):

$$y(x) = a\cosh\!\left(\frac{x - x_0}{a}\right) + y_0$$

For symmetric supports at $x = \pm d$ ($x_0 = 0$), the arc length is $L = \int_{-d}^{d} \cosh(x/a)\,dx = 2a\sinh(d/a)$, and the midspan sag is $h = a\left[\cosh(d/a) - 1\right]$.

> [!tip] Quick fact
> - **Catenary vs. parabola:** A uniform cable hanging under its **own self-weight** (load uniform per unit **arc length $ds$**) forms a **catenary** ($y = a\cosh(x/a) + y_0$). A suspension-bridge cable carrying a horizontal roadway deck (load uniform per unit **horizontal span $dx$**) forms a **parabola** ($y = kx^2$). For shallow sags ($h/d \ll 1$), $\cosh(x/a) \approx 1 + x^2/(2a^2)$, so the two curves nearly coincide.

### 4.3 Natural boundary conditions (free endpoints) and transversality

What happens when the right endpoint $y(x_2)$ is **not pinned**, but is allowed to slide freely along the vertical line $x = x_2$? Return to the integration-by-parts step in Section 2.1 *(Gelfand & Fomin, pp. 24-28; Weinstock, pp. 32-36)*:

$$\Phi'(0) = \left[\frac{\partial F}{\partial y'}\eta(x)\right]_{x_1}^{x_2} + \int_{x_1}^{x_2} \left[\frac{\partial F}{\partial y} - \frac{d}{dx}\!\left(\frac{\partial F}{\partial y'}\right)\right]\eta(x)\,dx = 0$$

Because $\eta(x_1) = 0$ (left end pinned) while $\eta(x_2)$ is **arbitrary** (right end free), two conditions must hold simultaneously:
1. The Euler-Lagrange equation must hold on $(x_1, x_2)$.
2. The boundary term at $x = x_2$ must vanish on its own, giving the **natural boundary condition**:
   $$\left.\frac{\partial F}{\partial y'}\right|_{x = x_2} = 0$$

For the Brachistochrone from $A(0, 0)$ to a vertical wall at $x = x_2$ (with $y(x_2)$ free), $\dfrac{\partial F}{\partial y'} = \dfrac{y'}{\sqrt{y(1 + (y')^2)}} = 0$ forces $y'(x_2) = 0$. Physically, the fastest chute to a vertical wall must strike the wall **horizontally** (perpendicular to the wall, which occurs right at $\theta_2 = \pi$, $x_2 = \pi R$, and $y_2 = 2R$). More generally, when an endpoint slides along a curved target $y = \psi(x)$, the boundary term yields the **transversality condition** $F + (\psi' - y')F_{y'} = 0$; for arc-length and Brachistochrone functionals, this always forces the extremal to intersect the target curve **orthogonally**.

![[cv-04-catenary-and-free-end.webp|560]]
*Constrained and free-endpoint extremals: (a) hanging cable of length $L = 24\text{ m}$ over a $20\text{ m}$ span forming a catenary ($h = 5.85\text{ m}$) compared to a parabola of equal sag; (b) free-endpoint Brachistochrone to a vertical wall $x_2 = 3.0\text{ m}$ under the natural boundary condition $y'(x_2) = 0$ ($\theta_2 = \pi$).*

### 4.4 Hamilton's Principle and minimum potential energy in mechanical engineering

The calculus of variations underpins analytical mechanics and finite-element structural analysis *(Lanczos, pp. 111-125; Taylor, pp. 237-248; Weinstock, pp. 152-160)*:

1. **Dynamics via Hamilton's Principle:** For a conservative mechanical system with generalized coordinate(s) $q(t)$, kinetic energy $T(q, \dot{q})$, and potential energy $V(q)$, define the **Lagrangian** $L(t, q, \dot{q}) = T - V$ and the **action functional**:
   $$S[q] = \int_{t_1}^{t_2} L(t, q, \dot{q})\,dt$$
   **Hamilton's Principle** states that the true physical trajectory $q(t)$ between $q(t_1)$ and $q(t_2)$ makes the action $S[q]$ stationary ($\delta S = 0$). Applying the Euler-Lagrange equation (with $t$ as the independent variable and $q$ as the dependent variable) yields **Lagrange's equation of motion**:
   $$\frac{d}{dt}\!\left(\frac{\partial L}{\partial \dot{q}}\right) - \frac{\partial L}{\partial q} = 0$$
   For a 1D particle of mass $m$ in a potential $V(x)$, $L = \frac{1}{2}m\dot{x}^2 - V(x)$, so $\frac{\partial L}{\partial \dot{x}} = m\dot{x}$ and $\frac{\partial L}{\partial x} = -V'(x) = F(x)$; this recovers Newton's second law $m\ddot{x} = F(x)$ directly. In mechanical engineering, this method simplifies multi-link mechanisms and vibrating systems: you write scalar energies $T$ and $V$ without ever solving for unknown internal pin or constraint forces.

2. **Elastic beams via Minimum Total Potential Energy (Euler-Poisson equation):** When a functional depends on the **second derivative** $w''(x)$, as in bending of an Euler-Bernoulli beam with flexural rigidity $EI$ and distributed load $q(x)$:
   $$\Pi[w] = \int_0^L \left[\frac{1}{2}EI\left(w''(x)\right)^2 - q(x)\,w(x)\right]dx$$
   Integrating by parts **twice** produces the fourth-order **Euler-Poisson equation** *(Weinstock, pp. 36-38, 152-156)*:
   $$\frac{\partial F}{\partial w} - \frac{d}{dx}\!\left(\frac{\partial F}{\partial w'}\right) + \frac{d^2}{dx^2}\!\left(\frac{\partial F}{\partial w''}\right) = 0$$
   For $F = \frac{1}{2}EI(w'')^2 - q(x)w$, this yields $-q(x) + \dfrac{d^2}{dx^2}(EI\,w'') = 0$, which is the governing **Euler-Bernoulli beam equation**:
   $$EI\,w^{(4)}(x) = q(x)$$
   Even better, the two boundary brackets from integrating by parts twice give the exact **natural boundary conditions** at a free beam end ($x = L$): zero bending moment $EI\,w''(L) = 0$ and zero shear force $\frac{d}{dx}(EI\,w'')\big|_{x=L} = 0$.

> [!tip] Quick fact
> - **Lagrangian sign:** The Lagrangian is **kinetic minus potential** ($L = T - V$), whereas total mechanical energy is $E = T + V$.
> - **Higher-order Euler-Lagrange signs:** The terms in the Euler-Poisson equation alternate in sign: $+F_y - \frac{d}{dx}F_{y'} + \frac{d^2}{dx^2}F_{y''} = 0$.

> [!example] Worked Example 5. Hanging cable (catenary) sag and tension
> A uniform steel cable of linear mass density $\rho = 2.5\text{ kg/m}$ and total length $L = 24.0\text{ m}$ is suspended between two level towers spaced $2d = 20.0\text{ m}$ apart ($g = 9.81\text{ m/s}^2$). Find **(a)** the catenary parameter $a$, **(b)** the midspan sag $h$, and **(c)** the horizontal tension $H_0$ and maximum cable tension $T_{\max}$ at the supports. *(Weinstock, pp. 50-53)*
>
> **Basis.** Use symmetric catenary relations $L/2 = a\sinh(d/a)$, $h = a[\cosh(d/a) - 1]$, $H_0 = \rho g a$, and $T_{\max} = \rho g(a + h)$.
>
> **(a) Catenary parameter $a$:**
> Here $d = 10.0\text{ m}$ and half-length $s = L/2 = 12.0\text{ m}$. Let $u = d/a$, so $s/d = \sinh(u)/u$:
> $$\frac{\sinh u}{u} = \frac{12.0\text{ m}}{10.0\text{ m}} = 1.2000$$
> Solving numerically gives $u = 1.0649$, so:
> $$a = \frac{d}{u} = \frac{10.0\text{ m}}{1.0649} = 9.3908\text{ m}$$
>
> **(b) Midspan sag $h$:**
> $$h = a\left(\cosh u - 1\right) = (9.3908\text{ m})\left(\cosh(1.0649) - 1\right) = (9.3908\text{ m})(1.6226 - 1) = 5.8469\text{ m}$$
>
> **(c) Horizontal and maximum tension:**
> Weight per unit length is $w = \rho g = (2.5\text{ kg/m})(9.81\text{ m/s}^2) = 24.525\text{ N/m}$.
> $$H_0 = w a = (24.525\text{ N/m})(9.3908\text{ m}) = 230.31\text{ N}$$
> $$T_{\max} = w(a + h) = (24.525\text{ N/m})(9.3908\text{ m} + 5.8469\text{ m}) = 373.71\text{ N}$$
>
> > [!success] Answer
> > (a) $\boxed{a = 9.391\text{ m}}$
> > (b) $\boxed{h = 5.847\text{ m}}$
> > (c) $\boxed{H_0 = 230.3\text{ N}}$, $\boxed{T_{\max} = 373.7\text{ N}}$

> [!example] Worked Example 6. Free-endpoint Brachistochrone and Lagrangian dynamics
> **(a)** A bead slides frictionlessly from $A(0, 0)$ to a vertical wall at $x_2 = 3.0\text{ m}$ ($g = 9.81\text{ m/s}^2$), where the arrival depth $y_2$ is free. Find the optimal arrival depth $y_2$ and minimum travel time $T_{\text{wall}}$ *(Gelfand & Fomin, pp. 24-27)*.
> **(b)** Derive the equation of motion of a simple pendulum of mass $m$ and rod length $\ell$ using Lagrange's equation *(Taylor, p. 244)*.
>
> **Basis.** Apply the natural boundary condition $F_{y'}|_{x_2} = 0$ in (a) and Hamilton's Principle with $L = T - V$ in (b).
>
> **(a) Free-endpoint Brachistochrone to vertical wall $x_2 = 3.0\text{ m}$:**
> From Section 4.3, the natural boundary condition $\left.\dfrac{\partial F}{\partial y'}\right|_{x_2} = 0$ requires $y'(x_2) = 0$.
> Along the cycloid $x(\theta) = R(\theta - \sin\theta)$ and $y(\theta) = R(1 - \cos\theta)$, $y' = \cot(\theta/2) = 0$ occurs at $\theta_2 = \pi$.
> Substitute $\theta_2 = \pi$ into $x(\theta_2) = x_2$:
> $$x_2 = \pi R \implies R = \frac{x_2}{\pi} = \frac{3.0\text{ m}}{\pi} = 0.9549\text{ m}$$
> Arrival depth at the wall:
> $$y_2 = 2R = 2(0.9549\text{ m}) = 1.9099\text{ m}$$
> Minimum descent time:
> $$T_{\text{wall}} = \pi\sqrt{\frac{R}{g}} = \pi\sqrt{\frac{0.9549\text{ m}}{9.81\text{ m/s}^2}} = 0.9802\text{ s}$$
>
> **(b) Simple pendulum via Lagrange's equation:**
> Choose the angle $\phi(t)$ from the downward vertical as the single generalized coordinate. The speed of the bob is $v = \ell\dot{\phi}$ and its height above the pivot is $-\ell\cos\phi$:
> $$T = \frac{1}{2}m\ell^2\dot{\phi}^2, \qquad V = -mg\ell\cos\phi$$
> Form the Lagrangian $L = T - V$:
> $$L(\phi, \dot{\phi}) = \frac{1}{2}m\ell^2\dot{\phi}^2 + mg\ell\cos\phi$$
> Compute the two partial derivatives:
> $$\frac{\partial L}{\partial \phi} = -mg\ell\sin\phi, \qquad \frac{\partial L}{\partial \dot{\phi}} = m\ell^2\dot{\phi}$$
> Apply $\dfrac{d}{dt}\!\left(\dfrac{\partial L}{\partial \dot{\phi}}\right) - \dfrac{\partial L}{\partial \phi} = 0$:
> $$m\ell^2\ddot{\phi} + mg\ell\sin\phi = 0 \implies \ddot{\phi} + \frac{g}{\ell}\sin\phi = 0$$
> The rod tension never even entered the derivation.
>
> > [!success] Answer
> > (a) $\boxed{y_2 = 1.910\text{ m}}$, $\boxed{T_{\text{wall}} = 0.980\text{ s}}$
> > (b) $\boxed{\ddot{\phi} + \dfrac{g}{\ell}\sin\phi = 0}$

> [!example] Worked Example 7. Cantilever beam deflection from minimum total potential energy
> A uniform cantilever beam of length $L = 3.0\text{ m}$ and flexural rigidity $EI = 2.4 \times 10^6\text{ N}\cdot\text{m}^2$ is clamped at $x = 0$ ($w(0) = 0$, $w'(0) = 0$), free at $x = L$, and carries a uniform downward distributed load $q_0 = 12.0\text{ kN/m}$. Using the Euler-Poisson equation and natural boundary conditions from $\Pi[w] = \int_0^L [\frac{1}{2}EI(w'')^2 - q_0 w]\,dx$, derive the deflection curve $w(x)$ and compute the tip deflection $w(L)$, root bending moment $M(0)$, and root shear force $V(0)$. *(Weinstock, pp. 154-158)*
>
> **Basis.** Apply $F_w - (F_{w'})' + (F_{w''})'' = 0$ with $EI$ constant, essential BCs at $x = 0$, and natural BCs $EIw''(L) = 0$, $EIw'''(L) = 0$ at the free tip $x = L$.
>
> **Step 1: Governing ODE and natural boundary conditions:**
> With $F(w, w'') = \frac{1}{2}EI(w'')^2 - q_0 w$, we have $F_w = -q_0$, $F_{w'} = 0$, and $F_{w''} = EI\,w''$.
> The Euler-Poisson equation gives:
> $$-q_0 + EI\,w^{(4)}(x) = 0 \implies EI\,w^{(4)}(x) = q_0$$
> Integrating twice and applying the free-end natural boundary conditions $EI\,w'''(L) = 0$ (zero shear) and $EI\,w''(L) = 0$ (zero moment):
> $$EI\,w'''(x) = q_0(x - L)$$
> $$EI\,w''(x) = \frac{q_0}{2}(x - L)^2$$
>
> **Step 2: Integrate twice more with clamped essential BCs $w'(0) = 0$ and $w(0) = 0$:**
> $$EI\,w'(x) = \frac{q_0}{6}(x - L)^3 + \frac{q_0 L^3}{6}$$
> $$EI\,w(x) = \frac{q_0}{24}(x - L)^4 + \frac{q_0 L^3}{6}x - \frac{q_0 L^4}{24} = \frac{q_0 x^2}{24}\left(x^2 - 4Lx + 6L^2\right)$$
>
> **Step 3: Evaluate tip deflection and root reactions:**
> At $x = L$:
> $$w(L) = \frac{q_0 L^4}{8EI} = \frac{(12{,}000\text{ N/m})(3.0\text{ m})^4}{8(2.4 \times 10^6\text{ N}\cdot\text{m}^2)} = \frac{972{,}000}{19{,}200{,}000}\text{ m} = 0.050625\text{ m} = 50.625\text{ mm}$$
> At $x = 0$, root bending moment magnitude and shear force magnitude:
> $$M(0) = EI\,w''(0) = \frac{q_0 L^2}{2} = \frac{(12.0\text{ kN/m})(3.0\text{ m})^2}{2} = 54.00\text{ kN}\cdot\text{m}$$
> $$|V(0)| = |EI\,w'''(0)| = q_0 L = (12.0\text{ kN/m})(3.0\text{ m}) = 36.00\text{ kN}$$
>
> > [!success] Answer
> > $\boxed{w(x) = \dfrac{q_0 x^2}{24EI}(x^2 - 4Lx + 6L^2)}$; tip deflection $\boxed{w(L) = 50.63\text{ mm}}$; root moment $\boxed{M(0) = 54.00\text{ kN}\cdot\text{m}}$; root shear $\boxed{|V(0)| = 36.00\text{ kN}}$.

---

## 5. Self-checks

> [!question]- 1. Why does the variation $\eta(x)$ have to satisfy $\eta(x_1) = \eta(x_2) = 0$ in the fixed-endpoint derivation?
> > [!success]- Answer
> > Two reasons work together: first, every perturbed curve $y^*(x) + \alpha\eta(x)$ must remain in the admissible class by passing through the fixed endpoints $(x_1, y_1)$ and $(x_2, y_2)$; second, $\eta(x_1) = \eta(x_2) = 0$ kills the boundary bracket $\left[F_{y'}\eta\right]_{x_1}^{x_2}$ created during integration by parts.

> [!question]- 2. Which shortcut applies to $J[y] = \int_0^1 \left[(y')^2 + 12xy\right]dx$: Case 1, the Beltrami identity, or the full Euler-Lagrange equation?
> > [!success]- Answer
> > Both $x$ and $y$ appear explicitly in $F = (y')^2 + 12xy$, so **neither** Case 1 nor the Beltrami identity applies. Use the full Euler-Lagrange equation: $F_y - \frac{d}{dx}F_{y'} = 12x - 2y'' = 0 \implies y'' = 6x \implies y(x) = x^3 + C_1 x + C_2$.

> [!question]- 3. Two points on a frictionless gravity track are $A(0, 0)$ and $B(2.0\text{ m}, 1.5\text{ m})$ (with $+y$ downward). Does the Brachistochrone dip below $y = 1.5\text{ m}$?
> > [!success]- Answer
> > Check the ratio $x_2/y_2 = 2.0/1.5 = 1.333$. Because $1.333 < \pi/2 \approx 1.5708$, the terminal parameter satisfies $\theta_2 < \pi$, so the Brachistochrone **does not dip** below $B$; it descends monotonically all the way to $B$.

> [!question]- 4. A soap film connects two equal coaxial rings of radius $R = 1.0\text{ m}$ pulled apart to a total separation of $2a = 1.4\text{ m}$ ($a/R = 0.70$). What happens to the catenoid extremal?
> > [!success]- Answer
> > The existence limit for a catenoid is $a/R \approx 0.6627$ (total separation $1.325R$). At $a/R = 0.70$, **no catenoid solution exists** at all; the soap film snaps into the discontinuous Goldschmidt solution of two flat circular disks across the rings.

> [!question]- 5. Why is the hanging cable of a power transmission line a catenary rather than a parabola, and when is the parabolic approximation acceptable?
> > [!success]- Answer
> > A transmission line hangs under its own self-weight, which is uniform per unit **arc length $ds$**, giving $H = (\rho g y + \lambda)\sqrt{1 + (y')^2}$ and a hyperbolic cosine profile $y = a\cosh(x/a) + y_0$. A parabola arises only when the vertical load is uniform per unit **horizontal distance $dx$** (such as a suspension bridge deck). When the sag-to-span ratio is small ($h/2d \ll 1$), $\cosh(x/a) \approx 1 + x^2/(2a^2)$, so the parabola is a tight engineering approximation.

> [!question]- 6. For $J[y] = \int_0^1 \left[-(y')^2 + y^2\right]dx$, what does the Legendre necessary condition tell you about any extremal?
> > [!success]- Answer
> > Here $F_{y'y'} = -2 < 0$ everywhere on $[0, 1]$, which violates $F_{y'y'} \ge 0$. Therefore, no extremal of $J[y]$ can be a local minimum (an extremal can only be a local maximum or saddle point).

---

## Board-Exam Solving Guide (Under 3 Minutes)

Although the calculus of variations sits beyond core Calculus 1 board problems, these four rapid patterns cover every standard undergraduate mechanics and variational enrichment problems in under 3 minutes.

### Pattern 1: Euler-Lagrange equation and first-integral shortcuts
- **Spot it:** Given a functional $J[y] = \int_{x_1}^{x_2} F(x, y, y')\,dx$ and asked for the extremal curve $y(x)$.
- **3-Minute Steps:**
  1. Scan $F$ for missing variables **before** differentiating.
  2. If neither $x$ nor $y$ appears ($F = F(y')$): immediately write $y(x) = C_1 x + C_2$.
  3. If $y$ is missing ($F = F(x, y')$): write $\partial F/\partial y' = C$, solve for $y'$, and integrate once.
  4. If $x$ is missing ($F = F(y, y')$): write the Beltrami identity $F - y'(\partial F/\partial y') = C$, combine over a common denominator, separate variables, and integrate.
  5. Only if both $x$ and $y$ appear explicitly: compute $F_y - \frac{d}{dx}F_{y'} = 0$.
- **Traps & conventions:** Never forget the total derivative $\frac{d}{dx}$ applies the chain rule to $y(x)$ and $y'(x)$ inside $F_{y'}$.
- **Sanity check:** Count the integration constants; a fixed-endpoint second-order problem must have exactly two constants fixed by $y(x_1) = y_1$ and $y(x_2) = y_2$.

### Pattern 2: Brachistochrone and Tautochrone calculations
- **Spot it:** Frictionless bead sliding under gravity from $A(0, 0)$ to $B(x_2, y_2)$, or drop time to the bottom of a cycloid.
- **3-Minute Steps:**
  1. Orient $+y$ downward from $A(0, 0)$. Check $x_2/y_2$ against $\pi/2 \approx 1.5708$ to know immediately whether $\theta_2 > \pi$ (dip below $B$).
  2. Solve $(\theta_2 - \sin\theta_2)/(1 - \cos\theta_2) = x_2/y_2$ for $\theta_2$ (in radians).
  3. Compute $R = y_2/(1 - \cos\theta_2)$ and travel time $T = \theta_2\sqrt{R/g}$.
  4. For a free vertical wall at $x_2$ (or a tautochrone drop to the bottom), set $\theta_2 = \pi$, $R = x_2/\pi$, $y_2 = 2R$, and $T = \pi\sqrt{R/g}$.
- **Traps & conventions:** Always keep $\theta_2$ in **radians** inside $\theta_2 - \sin\theta_2$ and $T = \theta_2\sqrt{R/g}$.
- **Sanity check:** Verify $T_{\text{cyc}} < T_{\text{line}} = \sqrt{2(x_2^2 + y_2^2)/(g y_2)}$. If your cycloid time exceeds the straight-line time, you have a unit or radian error.

### Pattern 3: Isoperimetric and catenary problems
- **Spot it:** "Minimize $J[y]$ subject to fixed length / fixed area / fixed integral $K[y] = L$."
- **3-Minute Steps:**
  1. Write the augmented integrand $H = F + \lambda G$.
  2. Apply Euler-Lagrange (or Beltrami if $x$ is absent) to $H$.
  3. For a symmetric level catenary of span $2d$ and length $L$, solve $\sinh(u)/u = L/(2d)$ for $u = d/a$, then compute $a = d/u$, sag $h = a(\cosh u - 1)$, $H_0 = wa$, and $T_{\max} = w(a + h)$.
- **Traps & conventions:** Do not confuse full span $2d$ with half-span $d$, or full length $L$ with half-length $s = L/2$.
- **Sanity check:** $L/(2d)$ must exceed $1$ for a real catenary; $T_{\max} > H_0$ always holds because $h > 0$.

### Pattern 4: Equations of motion via Lagrange's equation ($L = T - V$)
- **Spot it:** Mechanical system (pendulum, spring-mass, sliding block on a wedge) asking for the differential equation of motion.
- **3-Minute Steps:**
  1. Pick independent generalized coordinates $q_1, q_2, \dots$ equal to the degrees of freedom.
  2. Express kinetic energy $T$ and potential energy $V$ in terms of $q_i$ and $\dot{q}_i$.
  3. Form $L = T - V$ (minus sign!).
  4. Compute $\dfrac{d}{dt}\!\left(\dfrac{\partial L}{\partial \dot{q}_i}\right) - \dfrac{\partial L}{\partial q_i} = 0$ for each coordinate.
- **Traps & conventions:** Writing $L = T + V$ reverses the sign of the restoring force and turns stable oscillation into exponential runaway.
- **Sanity check:** Check the small-angle or 1D limit against $F = ma$ or $\omega_n = \sqrt{k/m}$ / $\sqrt{g/\ell}$.

---

## Appendix A. Formula sheet

| Concept / Result | Formula | Symbols and SI units |
|---|---|---|
| Basic functional | $J[y] = \int_{x_1}^{x_2} F(x, y, y')\,dx$ | $F$: integrand; $y(x)$: trial curve; $y' = dy/dx$ |
| Euler-Lagrange equation | $\dfrac{\partial F}{\partial y} - \dfrac{d}{dx}\!\left(\dfrac{\partial F}{\partial y'}\right) = 0$ | Necessary condition for $\delta J = 0$ |
| Cyclic coordinate ($y$ absent) | $\dfrac{\partial F}{\partial y'} = C$ | $C$: constant of integration |
| Beltrami identity ($x$ absent) | $F - y'\dfrac{\partial F}{\partial y'} = C$ | Valid whenever $\partial F/\partial x = 0$ |
| Legendre necessary condition | $\dfrac{\partial^2 F}{\partial (y')^2} \ge 0$ (local minimum) | Reverse to $\le 0$ for local maximum |
| Brachistochrone functional | $T[y] = \dfrac{1}{\sqrt{2g}}\int_0^{x_2} \sqrt{\dfrac{1 + (y')^2}{y}}\,dx$ | $+y$ downward ($\text{m}$); $g = 9.81\text{ m/s}^2$; $T$ ($\text{s}$) |
| Inverted cycloid (Brachistochrone) | $x(\theta) = R(\theta - \sin\theta),\; y(\theta) = R(1 - \cos\theta)$ | $R$: rolling-circle radius ($\text{m}$); $\theta$: rad |
| Brachistochrone descent time | $T_{\text{cyc}} = \theta_2\sqrt{\dfrac{R}{g}}$ | $\theta_2$: terminal angle ($\text{rad}$) |
| Tautochrone drop time to bottom | $T_{\text{taut}} = \pi\sqrt{\dfrac{R}{g}}$ | Independent of starting height $\theta_0$ |
| Dip-below-target threshold | $\dfrac{x_2}{y_2} > \dfrac{\pi}{2} \approx 1.5708 \iff \theta_2 > \pi$ | Maximum dip $y_{\max} = 2R$ at $x = \pi R$ |
| Minimal surface of revolution (catenoid) | $y(x) = c\cosh\!\left(\dfrac{x - x_0}{c}\right)$ | $c$: neck radius ($\text{m}$); exists only for $a/R \le 0.6627$ |
| Isoperimetric augmented integrand | $H = F + \lambda G$ | $\lambda$: constant Lagrange multiplier |
| Symmetric level catenary | $y(x) = a\cosh(x/a) + y_0,\; \dfrac{\sinh(d/a)}{d/a} = \dfrac{L}{2d}$ | $2d$: span ($\text{m}$); $L$: length ($\text{m}$); $h = a(\cosh(d/a) - 1)$ |
| Catenary cable tensions | $H_0 = w a,\quad T_{\max} = w(a + h)$ | $w = \rho g$: weight per unit length ($\text{N/m}$) |
| Natural BC (free end at $x_2$) | $\left.\dfrac{\partial F}{\partial y'}\right|_{x = x_2} = 0$ | Forces $y'(x_2) = 0$ for Brachistochrone to vertical wall |
| Hamilton's Principle / Lagrange's eq. | $L = T - V,\quad \dfrac{d}{dt}\!\left(\dfrac{\partial L}{\partial \dot{q}}\right) - \dfrac{\partial L}{\partial q} = 0$ | $T, V$: kinetic and potential energy ($\text{J}$) |
| Euler-Poisson equation (2nd-order) | $F_w - \dfrac{d}{dx}F_{w'} + \dfrac{d^2}{dx^2}F_{w''} = 0$ | Gives $EI\,w^{(4)} = q(x)$ for Euler-Bernoulli beams |

---

## Appendix B. Board traps

1. **Applying the Beltrami identity when $x$ appears explicitly:** $F - y'F_{y'} = C$ holds **only** when $\partial F/\partial x = 0$. If $x$ appears anywhere in $F$, the Beltrami identity is invalid.
2. **Confusing partial $\partial/\partial x$ with total $d/dx$:** In $\frac{d}{dx}(\partial F/\partial y')$, you must differentiate $y(x)$ and $y'(x)$ with respect to $x$ using the chain rule to obtain the $y'$ and $y''$ terms.
3. **Treating an Euler-Lagrange solution as an automatic minimum:** Just like $f'(c) = 0$ in Calculus 1, Euler-Lagrange only guarantees stationarity. Always check the Legendre condition ($F_{y'y'} \ge 0$), convexity, or competing boundary/discontinuous solutions (such as two flat disks beating a catenoid for $a/R > 0.5277$).
4. **Pointing $+y$ upward in the Brachistochrone:** Taking $+y$ upward forces $v = \sqrt{2g(y_1 - y)}$ and introduces avoidable sign errors. Place the origin at $A$ with $+y$ downward.
5. **Using degrees instead of radians in the cycloid:** Both $x(\theta) = R(\theta - \sin\theta)$ and $T = \theta_2\sqrt{R/g}$ require $\theta$ in **radians**.
6. **Assuming the Brachistochrone never drops below the finish point:** Whenever $x_2/y_2 > \pi/2 \approx 1.5708$, the fastest curve drops below $y_2$ to $y_{\max} = 2R$ and climbs back up.
7. **Testing a horizontal-start parabola $y = kx^2$ in the Brachistochrone:** Because $y'(0) = 0$, a frictionless bead starting from rest at $(0, 0)$ has zero initial tangential acceleration and never leaves the origin ($T = \infty$).
8. **Mixing up full span ($2d$) and half-span ($d$) in catenary formulas:** The transcendental ratio is $\sinh(u)/u = (L/2)/d = L/(2d)$, with $u = d/a$.
9. **Assuming a hanging cable is a parabola:** Self-weight cables are catenaries ($\cosh$); parabolas only apply to loads distributed uniformly per unit horizontal projection.
10. **Writing $L = T + V$ instead of $L = T - V$ in Hamilton's Principle:** The Lagrangian is kinetic **minus** potential energy; $T + V$ is the Hamiltonian (total energy).
11. **Forgetting natural boundary conditions at a free endpoint:** When $y(x_2)$ is unpinned, you lose the essential BC $y(x_2) = y_2$ and automatically gain $\partial F/\partial y'\big|_{x_2} = 0$ (or $EIw'' = EIw''' = 0$ at a free beam tip).
12. **Dropping the alternating sign in the Euler-Poisson equation:** For integrands containing $y''$, the third term carries a plus sign: $+\dfrac{d^2}{dx^2}\!\left(\dfrac{\partial F}{\partial y''}\right)$.

---

## Appendix C. Source and figure index

### Authoritative references

| Reference | Chapters / Sections used | Topics grounded in this pack |
|---|---|---|
| Gelfand, I. M., & Fomin, S. V., *Calculus of Variations* (Prentice-Hall, 1963; Dover, 2000) | Ch. 1 (Sec. 1-6), Ch. 2 (Sec. 12), Ch. 5 (Sec. 25) | Functionals, first variation, Fundamental Lemma, Euler-Lagrange equation, Beltrami identity, natural BCs, isoperimetric problems, Legendre condition |
| Taylor, J. R., *Classical Mechanics* (University Science Books, 2005) | Ch. 6 (Sec. 6.1-6.4), Ch. 7 (Sec. 7.1) | Planar geodesic, catenoid soap film, Brachistochrone cycloid, Snell's law analogy, tautochrone property, Hamilton's Principle, simple pendulum |
| Weinstock, R., *Calculus of Variations with Applications to Physics and Engineering* (Dover, 1974) | Ch. 1, Ch. 3 (Sec. 3.2-3.5), Ch. 4 (Sec. 4.2), Ch. 8 (Sec. 8.3) | Beltrami proof, catenary hanging cable, transversality, Euler-Bernoulli beam from minimum total potential energy |
| Lanczos, C., *The Variational Principles of Mechanics* (4th ed., Dover, 1970) | Ch. 1-2, Ch. 5 | Optical-mechanical analogy (Fermat's principle), virtual work, Hamilton's stationary-action formulation |
| Troutman, J. L., *Variational Calculus and Optimal Control* (2nd ed., Springer, 1996) | Ch. 1-2 (Theorem 2.13) | Joint convexity of $F(x, y, y')$ as a global sufficient condition for variational minima |

### Figure index (`.webp` files in `Images/`)

| Figure file | Section | Description and plot basis |
|---|---|---|
| `cv-01-variation-family.webp` | Section 1.3 | Two-panel schematic: (a) admissible curve family $y(x;\alpha) = y^*(x) + \alpha\eta(x)$ pinned at $(x_1, y_1)$ and $(x_2, y_2)$; (b) induced 1D slice $\Phi(\alpha) = J[y^* + \alpha\eta]$ with stationary minimum at $\alpha = 0$. |
| `cv-02-geodesic-and-catenoid.webp` | Section 2.3 | Two-panel plot: (a) planar geodesic $y = x$ ($L = 1.414$) vs. parabola, cubic, and sine arch on $[0, 1]$; (b) stable ($c_1 = 0.848\text{ m}$) and unstable ($c_2 = 0.235\text{ m}$) catenoid profiles between coaxial rings of radius $R = 1\text{ m}$ separated by $2a = 1\text{ m}$. |
| `cv-03-brachistochrone-comparison.webp` | Section 3.4 | Two-panel plot: (a) descent race from $A(0, 0)$ to $B(4\text{ m}, 1\text{ m})$ comparing the dipping cycloid ($T = 1.211\text{ s}$), circular arc ($1.263\text{ s}$), parabola ($1.503\text{ s}$), and straight line ($1.862\text{ s}$); (b) tautochrone arrival of three beads on a $R = 2.0\text{ m}$ cycloid at $T = 1.419\text{ s}$. |
| `cv-04-catenary-and-free-end.webp` | Section 4.3 | Two-panel plot: (a) hanging cable catenary ($20\text{ m}$ span, $L = 24\text{ m}$, $h = 5.85\text{ m}$) vs. equal-sag parabola; (b) free-endpoint Brachistochrone hitting vertical wall $x_2 = 3.0\text{ m}$ horizontally ($y'(x_2) = 0$, $T = 0.980\text{ s}$). |
