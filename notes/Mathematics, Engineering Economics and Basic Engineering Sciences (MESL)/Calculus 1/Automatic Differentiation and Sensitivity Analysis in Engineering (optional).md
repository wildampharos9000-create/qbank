---
type: reading-pack
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Calculus 1
semester: 1st Year - 1st Semester
topic: "Differential calculus"
subtopic: ["Derivatives & rules", "Maxima, minima & applications"]
board-subject: MESL
status: unread
sources:
  - "Griewank, A., & Walther, A., Evaluating Derivatives: Principles and Techniques of Algorithmic Differentiation, 2nd ed., SIAM (2008)"
  - "Baydin, A. G., Pearlmutter, B. A., Radul, A. A., & Siskind, J. M., Automatic Differentiation in Machine Learning: a Survey, JMLR 18(153), pp. 1-43 (2018)"
  - "Martins, J. R. R. A., & Ning, A., Engineering Design Optimization, Cambridge University Press (2021), Ch. 6 Computing Derivatives"
  - "Martins, J. R. R. A., Sturdza, P., & Alonso, J. J., The Complex-Step Derivative Approximation, ACM TOMS 29(3), pp. 245-262 (2003)"
  - "Saltelli, A., et al., Global Sensitivity Analysis: The Primer, Wiley (2008)"
tags:
  - Differential-calculus
  - Automatic-differentiation
  - Dual-numbers
  - Adjoint-method
  - Sensitivity-analysis
  - Uncertainty-propagation
  - Sobol-indices
  - Optional-enrichment
needs:
  - "[[Partial Differentiation]]"
  - "[[Differentials, Newton-Raphson and Indeterminate Forms]]"
---

# Automatic differentiation and sensitivity analysis in engineering (optional)

> [!abstract] Overview
> - **Section 1 (Four ways to differentiate an engineering model):** comparing manual/symbolic differentiation, numerical finite differences, complex-step approximation, and automatic differentiation (AD); the step-size dilemma between truncation and subtractive cancellation; and the complex-step formula $f'(x) \approx \operatorname{Im}[f(x+ih)]/h$.
> - **Section 2 (Forward-mode automatic differentiation and dual numbers):** computational graphs (DAGs) and evaluation traces extending the dependency trees of [[Partial Differentiation]]; dual-number algebra $a + b\varepsilon$ with $\varepsilon^2 = 0$; tangent propagation $\dot{v}_i$; and Jacobian-vector products (JVPs).
> - **Section 3 (Reverse-mode automatic differentiation and the cheap gradient principle):** why forward mode stalls when inputs outnumber outputs ($n \gg m$); two-phase primal tape and backward adjoint sweep $\bar{v}_i = \partial y / \partial v_i$; vector-Jacobian products (VJPs); and mode selection rules.
> - **Section 4 (Local sensitivity analysis, elasticities, and implicit adjoints):** absolute sensitivities $\partial y/\partial x_i$, dimensionless elasticities $E_i$, worst-case linear bounds versus root-sum-square (RSS) standard uncertainty budgets, and implicit direct/adjoint sensitivities for nonlinear residual equations $R(\mathbf{x}, \mathbf{u}) = \mathbf{0}$.
> - **Section 5 (Global sensitivity analysis: Morris screening and Sobol variance decomposition):** why local derivatives miss nonlinearities and parameter interactions; Morris elementary effects ($\mu^*$, $\sigma$) for cheap factor screening; and Sobol first-order ($S_i$) and total-effect ($S_{Ti}$) variance indices.
> - **Worked examples and review tools:** 10 worked engineering examples (beam deflection, Brayton cycle work, Darcy-Weisbach pipe head loss, nonlinear thermal-radiation equilibrium, Morris screening, and Sobol variance decomposition), 6 folded self-checks, a 3-Minute Solving Guide, Appendix A (formula sheet), Appendix B (common traps), and Appendix C (source and figure index).

**Sources.** This optional enrichment pack synthesizes five authoritative references: Griewank and Walther, *Evaluating Derivatives: Principles and Techniques of Algorithmic Differentiation* (2nd ed., SIAM, 2008); Baydin, Pearlmutter, Radul, and Siskind, *Automatic Differentiation in Machine Learning: a Survey* (JMLR 18, 2018); Martins and Ning, *Engineering Design Optimization* (Cambridge University Press, 2021, Ch. 6); Martins, Sturdza, and Alonso, *The Complex-Step Derivative Approximation* (ACM TOMS 29, 2003); and Saltelli et al., *Global Sensitivity Analysis: The Primer* (Wiley, 2008). Each section cites the governing reference directly.

**How to read this pack.** Section 1 diagnoses why textbook finite differences lose digits in computer simulations and introduces the complex-step escape hatch. Sections 2 and 3 turn the multivariable chain rule from [[Partial Differentiation]] into two exact computer algorithms: forward-mode AD (dual numbers) and reverse-mode AD (adjoint sweeps). Section 4 connects exact derivatives to engineering tolerance budgets and implicit Newton-Raphson solvers from [[Differentials, Newton-Raphson and Indeterminate Forms]]. Section 5 steps beyond a single operating point to rank inputs across their full operating ranges. Read the 3-Minute Solving Guide before Appendix A when drilling calculations.

**Assumed background.** Explicit and implicit single-variable differentiation ([[Differentiation Fundamentals and Techniques]]); differentials, linearization, error bounds, and Newton-Raphson iteration ([[Differentials, Newton-Raphson and Indeterminate Forms]]); partial derivatives, total differentials, multivariable chain rule trees, implicit partials $-F_x/F_z$, and gradients $\nabla f$ ([[Partial Differentiation]]).

---

## 1. Four ways to differentiate an engineering model

When you solve a closed-form calculus exercise by hand, you apply the product, quotient, and chain rules to obtain a neat formula for $f'(x)$. Real mechanical engineering models rarely stay that tidy. A turbine blade stress model, a finite-element heat conduction solver, or a thermodynamic cycle code may run through hundreds of branches, iterative loops, and property correlations before outputting a single scalar such as peak stress or net cycle work. Yet design optimization, Newton-Raphson root-finding ([[Differentials, Newton-Raphson and Indeterminate Forms]]), and tolerance analysis all demand accurate partial derivatives $\partial y / \partial x_i$.

Four distinct families of methods compute derivatives of mathematical models: manual or symbolic differentiation, numerical finite differences, complex-step approximation, and automatic differentiation (AD). Choosing the wrong family wastes computing time or degrades accuracy *(Baydin et al. 2018, Section 2; Martins & Ning 2021, Section 6.2)*.

| Method | Mechanism | Accuracy | Cost for $\nabla f$ ($f:\mathbb{R}^n \to \mathbb{R}$) | Handles loops & branches? |
|---|---|---|---|---|
| **Symbolic differentiation** | Algebraic manipulation of closed-form expression trees | Exact (analytical formula) | Can grow exponentially (expression swell) | No (closed-form expressions only) |
| **Finite differences (FD / CD)** | Perturb inputs by real step $h$ and subtract outputs | Truncation + round-off error ($10^{-8}$ to $10^{-11}$ max) | $n + 1$ (FD) or $2n$ (CD) evaluations | Yes (black-box) |
| **Complex-step approximation** | Perturb input by imaginary step $ih$ and take $\operatorname{Im}[f]/h$ | Machine precision ($\approx 10^{-16}$) for small $h$ | $n$ complex evaluations | Yes (analytic operations only) |
| **Automatic differentiation (AD)** | Exact chain rule applied to elementary operations in code | Machine precision ($\approx 10^{-16}$, zero truncation error) | Forward: $O(n)$; Reverse: $O(1)$ ($\le 4\text{--}5\times$ primal) | Yes (native control flow) |

> [!tip] Quick fact
> - **AD is neither numerical differentiation nor symbolic differentiation.** Numerical finite differences approximate the limit with a finite step $h$ and suffer truncation and cancellation errors; symbolic differentiation manipulates whole algebraic expressions and suffers expression swell. AD applies exact elementary derivative rules to numerical values as the program runs *(Baydin et al. 2018, Section 2)*.
> - **Expression swell** happens when differentiating deeply nested products or compositions symbolically: the derivative of a 20-line loop can expand into millions of redundant algebraic terms unless intermediate subexpressions are reused.

### 1.1 The step-size dilemma in finite differences

Finite differences replace the limit definition of a derivative with a small real step $h > 0$. From Taylor's expansion around $x$ (using the linearization idea from [[Differentials, Newton-Raphson and Indeterminate Forms]]), the two standard formulas are the **forward difference** and the **central difference**:

$$f'_{\text{FD}}(x) = \frac{f(x + h) - f(x)}{h} = f'(x) + \frac{h}{2}f''(x) + O(h^2)$$

$$f'_{\text{CD}}(x) = \frac{f(x + h) - f(x - h)}{2h} = f'(x) + \frac{h^2}{6}f'''(x) + O(h^4)$$

The neglected Taylor terms create **truncation error**, which shrinks as $h \to 0$ (like $O(h)$ for forward difference and $O(h^2)$ for central difference). On paper, shrinking $h$ toward zero would recover the exact derivative. On a computer using IEEE 754 double-precision arithmetic (64-bit floating point, with machine epsilon $\epsilon_{\text{mach}} = 2^{-52} \approx 2.22 \times 10^{-16}$), shrinking $h$ triggers **subtractive cancellation**. When $x + h$ and $x$ differ only in their lowest bits, $f(x + h)$ and $f(x)$ share nearly all leading digits; subtracting them cancels those leading digits and leaves floating-point round-off noise of size $\sim \epsilon_{\text{mach}} |f(x)|$. Dividing that noise by a tiny $h$ magnifies the error by $1/h$ *(Martins, Sturdza, & Alonso 2003, p. 247; Martins & Ning 2021, Section 6.4)*.

> [!info] Step-size dilemma
> The **step-size dilemma** is the unavoidable conflict in finite-difference differentiation between truncation error (which grows with $h$) and subtractive-cancellation round-off error (which grows as $1/h$).
>
> Minimizing the sum of both error terms yields the theoretical optimal step sizes in double precision ($\epsilon_{\text{mach}} \approx 2.22 \times 10^{-16}$):
> - Forward difference: $h^*_{\text{FD}} \sim \sqrt{\epsilon_{\text{mach}}} \approx 1.5 \times 10^{-8}$ and limits relative accuracy near $10^{-8}$ (half the available digits).
> - Central difference: $h^*_{\text{CD}} \sim \epsilon_{\text{mach}}^{1/3} \approx 6.1 \times 10^{-6}$ and limits relative accuracy near $10^{-11}$ (two-thirds of the available digits).
>
> *(Martins & Ning 2021, Section 6.4)*

### 1.2 Complex-step derivative approximation

If a real function $f(x)$ is analytic in the complex plane near $x$, perturbing the input along the **imaginary axis** eliminates the subtraction entirely. Expanding $f(x + ih)$ as a Taylor series around $x$ gives *(Martins, Sturdza, & Alonso 2003, p. 247)*:

$$f(x + ih) = f(x) + i h f'(x) - \frac{h^2}{2} f''(x) - i \frac{h^3}{6} f'''(x) + \frac{h^4}{24} f^{(4)}(x) + \cdots$$

Taking only the imaginary part and dividing by $h$ isolates the first derivative without subtracting two nearly equal numbers:

> [!info] Complex-step derivative approximation
> For a real-valued function $f(x)$ that is analytic near $x$ and a small real step $h > 0$:
> $$f'(x) = \frac{\operatorname{Im}[f(x + ih)]}{h} + O(h^2)$$
> The real part simultaneously gives $\operatorname{Re}[f(x + ih)] = f(x) + O(h^2)$. Because no subtraction of nearly equal numbers occurs, $h$ can be chosen as small as $10^{-20}$ or $10^{-30}$ (well below $\epsilon_{\text{mach}}$ without underflow), driving the $O(h^2)$ truncation error far below machine precision and returning $f'(x)$ to all 15 to 16 significant digits.
>
> *(Martins, Sturdza, & Alonso 2003, pp. 247-249)*

![[c1-ad-01-fd-vs-complex-step.webp|560]]
*Relative derivative error versus step size $h$ for $f(x) = e^x / \sqrt{\sin^3 x + \cos^3 x}$ at $x = 1.5$: forward and central differences hit a V-shaped cancellation floor, while complex-step and AD reach full machine precision. Data computed from Martins, Sturdza, & Alonso (2003) benchmark.*

> [!warning] Complex-step pitfalls in code
> Complex-step fails silently if a program uses non-analytic complex functions such as standard complex absolute value `abs(z)` (which takes $\sqrt{a^2 + b^2}$ instead of keeping the imaginary sign), complex conjugation, or unadapted relational operators (`>` / `<` must compare only real parts). For arbitrary programs with branching, automatic differentiation avoids these pitfalls natively *(Martins, Sturdza, & Alonso 2003, p. 249)*.

> [!example] Worked Example 1. Finite differences versus complex-step on the Martins-Sturdza-Alonso benchmark
> Evaluate $f'(1.5)$ for $f(x) = \dfrac{e^x}{\sqrt{\sin^3 x + \cos^3 x}}$ using forward difference, central difference, and complex-step at step sizes $h = 10^{-1}, 10^{-4}, 10^{-8}, 10^{-12}, 10^{-16}$, and compare against the exact analytical derivative. *(Martins, Sturdza, & Alonso 2003, p. 249)*
>
> **Basis:** IEEE 754 double-precision arithmetic ($\epsilon_{\text{mach}} \approx 2.22 \times 10^{-16}$); angles in radians.
>
> **Step 1. Compute the exact analytical derivative at $x = 1.5\text{ rad}$.**
> Let $D(x) = \sin^3 x + \cos^3 x$. Then $D'(x) = 3\sin^2 x \cos x - 3\cos^2 x \sin x$, and:
> $$f'(x) = e^x D(x)^{-1/2} - \frac{1}{2} e^x D(x)^{-3/2} D'(x) = \frac{e^x \left[D(x) - \tfrac{3}{2}(\sin^2 x \cos x - \cos^2 x \sin x)\right]}{D(x)^{3/2}}$$
> At $x = 1.5\text{ rad}$, $\sin(1.5) = 0.99749499$, $\cos(1.5) = 0.07073720$, $e^{1.5} = 4.48168907$:
> $$f(1.5) = 4.497780053946, \qquad f'_{\text{exact}}(1.5) = 4.053427893899$$
>
> **Step 2. Compare relative errors $|f'_{\text{approx}} - f'_{\text{exact}}| / |f'_{\text{exact}}|$ across step sizes.**
>
> | Step size $h$ | Forward diff. $f'_{\text{FD}}$ | Rel. error (FD) | Central diff. $f'_{\text{CD}}$ | Rel. error (CD) | Complex-step $f'_{\text{CS}}$ | Rel. error (CS) |
> |---|---|---|---|---|---|---|
> | $10^{-1}$ | $4.5848377134$ | $1.31 \times 10^{-1}$ | $4.1075691465$ | $1.34 \times 10^{-2}$ | $4.0003330385$ | $1.31 \times 10^{-2}$ |
> | $10^{-4}$ | $4.0539011012$ | $1.17 \times 10^{-4}$ | $4.0534279475$ | $1.32 \times 10^{-8}$ | $4.0534278403$ | $1.32 \times 10^{-8}$ |
> | $10^{-8}$ | $4.0534279933$ | $2.45 \times 10^{-8}$ | $4.0534278600$ | $8.36 \times 10^{-9}$ | $4.0534278939$ | $0$ (exact to double) |
> | $10^{-12}$ | $4.0545344859$ | $2.73 \times 10^{-4}$ | $4.0536463075$ | $5.39 \times 10^{-5}$ | $4.0534278939$ | $0$ (exact to double) |
> | $10^{-16}$ | $0.0000000000$ | $1.00 \times 10^{0}$ | $0.0000000000$ | $1.00 \times 10^{0}$ | $4.0534278939$ | $0$ (exact to double) |
>
> **Step 3. Interpret the behavior.**
> Forward difference bottoms out near $h = 10^{-8}$ with error $2.45 \times 10^{-8}$. Below $h = 10^{-12}$, both FD and CD lose digits rapidly and collapse to $0$ at $h = 10^{-16}$ because $1.5 + 10^{-16}$ rounds back to $1.5$ in double precision. Complex-step hits machine precision by $h = 10^{-8}$ and stays exact down to $h = 10^{-16}$ and beyond.
>
> > [!success] Answer
> > $f'_{\text{exact}}(1.5) = 4.0534278939$. Forward difference peaks near $h \approx 10^{-8}$ (relative error $2.45 \times 10^{-8}$), central difference near $h \approx 10^{-6}$ (relative error $\sim 10^{-11}$), and complex-step achieves full machine precision for all $h \le 10^{-8}$.

> [!example] Worked Example 2. Estimating optimal finite-difference step sizes in double precision
> An engineer must differentiate a black-box CFD drag routine $C_D(\alpha)$ with respect to angle of attack $\alpha$ (in radians) using double-precision arithmetic ($\epsilon_{\text{mach}} = 2.2204 \times 10^{-16}$), where the source code is unavailable for AD or complex-step. Estimate the theoretical optimal step sizes $h^*_{\text{FD}}$ and $h^*_{\text{CD}}$ assuming $|C_D| \sim 1$ and its higher derivatives are $O(1)$, and state how many function calls are needed for $n = 25$ wing shape variables. *(Martins & Ning 2021, Section 6.4)*
>
> **Basis:** Standard balancing of truncation error against floating-point round-off error for $O(1)$ scaled variables.
>
> **Step 1. Compute optimal forward-difference step size.**
> $$h^*_{\text{FD}} \approx \sqrt{\epsilon_{\text{mach}}} = \sqrt{2.2204 \times 10^{-16}} = 1.490 \times 10^{-8}\text{ rad}$$
>
> **Step 2. Compute optimal central-difference step size.**
> $$h^*_{\text{CD}} \approx \epsilon_{\text{mach}}^{1/3} = (2.2204 \times 10^{-16})^{1/3} = 6.055 \times 10^{-6}\text{ rad}$$
>
> **Step 3. Count function evaluations for $n = 25$ design variables.**
> Forward differences need one baseline evaluation plus one perturbed run per variable: $n + 1 = 25 + 1 = 26$ CFD runs. Central differences need two perturbed runs per variable: $2n = 2(25) = 50$ CFD runs.
>
> > [!success] Answer
> > $h^*_{\text{FD}} \approx 1.49 \times 10^{-8}\text{ rad}$ (26 runs for $n = 25$); $h^*_{\text{CD}} \approx 6.06 \times 10^{-6}\text{ rad}$ (50 runs for $n = 25$).

---

## 2. Forward-mode automatic differentiation and dual numbers

Complex-step eliminated subtractive cancellation by attaching a tiny imaginary component $ih$ to the real number $x$, then throwing away $O(h^2)$ terms. What if we invent an algebraic number whose square is **identically zero**, so that higher-order terms vanish algebraically instead of approximately? That exact idea produces **dual numbers** and **forward-mode automatic differentiation** *(Griewank & Walther 2008, Ch. 2; Baydin et al. 2018, Section 3.1)*.

### 2.1 Evaluation traces and computational graphs (DAGs)

Every numerical calculation a computer performs, no matter how complicated the overall engineering code, reduces at runtime to a finite sequence of **elementary operations** (addition, subtraction, multiplication, division, powers, $\sin$, $\cos$, $\exp$, $\ln$). Recording each intermediate result in order creates an **evaluation trace** (also called a **Wengert list**).

Following the standard indexing of Griewank and Walther (2008) and Baydin et al. (2018) for a function $f: \mathbb{R}^n \to \mathbb{R}^m$:
- Input variables are indexed $v_{1-n}, \dots, v_0$ (for $n = 2$ inputs, $v_{-1} = x_1$ and $v_0 = x_2$).
- Intermediate variables are indexed $v_1, v_2, \dots, v_\ell$.
- Output variables are $y_{m-i} = v_{\ell - i}$ (for $m = 1$ scalar output, $y = v_\ell$).

Drawing each variable $v_i$ as a node and drawing a directed arrow from each argument to the operation that uses it produces a **directed acyclic graph (DAG)**. This DAG is the exact computational generalization of the dependency tree diagrams introduced in Section 3.1 of [[Partial Differentiation]].

### 2.2 Dual-number algebra ($a + b\varepsilon$ with $\varepsilon^2 = 0$)

> [!info] Dual number
> A **dual number** is a pair written $a + b\varepsilon$, where $a, b \in \mathbb{R}$ and $\varepsilon$ is a nilpotent algebraic symbol satisfying:
> $$\varepsilon \neq 0, \qquad \varepsilon^2 = 0$$
> Here $a$ is the **primal value** (the function value) and $b$ is the **tangent value** (the directional derivative).
>
> *(Baydin et al. 2018, Section 3.1.1)*

Because $\varepsilon^2 = 0$, every arithmetic operation on dual numbers automatically enforces the exact differentiation rules from [[Differentiation Fundamentals and Techniques]]:

- **Addition / subtraction:** $(a + b\varepsilon) \pm (c + d\varepsilon) = (a \pm c) + (b \pm d)\varepsilon$
- **Multiplication (Product Rule):** $(a + b\varepsilon)(c + d\varepsilon) = ac + (ad + bc)\varepsilon + bd\underbrace{\varepsilon^2}_{0} = ac + (ad + bc)\varepsilon$
- **Division (Quotient Rule, $c \neq 0$):** $\dfrac{a + b\varepsilon}{c + d\varepsilon} = \dfrac{(a + b\varepsilon)(c - d\varepsilon)}{c^2 - d^2\varepsilon^2} = \dfrac{a}{c} + \dfrac{bc - ad}{c^2}\varepsilon$
- **Smooth elementary function $g$ (Chain Rule):** expanding $g(a + b\varepsilon)$ in a Taylor series kills every term of order $\varepsilon^2$ and higher:
  $$g(a + b\varepsilon) = g(a) + g'(a)b\varepsilon$$

Thus evaluating $f(x + 1\varepsilon)$ immediately returns $f(x) + f'(x)\varepsilon$ in a single pass, with zero truncation error and zero subtractive cancellation.

> [!tip] Quick fact
> - **Dual numbers are exact Taylor series truncated at first order.** Unlike complex-step (which uses $i^2 = -1$ and still carries an $O(h^2)$ truncation remainder), dual numbers satisfy $\varepsilon^2 = 0$ identically, so there is no step size $h$ to tune.
> - **Operator overloading** lets languages such as Python, C++, and Julia implement forward-mode AD by defining a `Dual(val, der)` class with overloaded `+`, `-`, `*`, `/`, `sin`, `exp`, and `log`, then passing `Dual(x, 1.0)` directly into existing engineering functions *(Martins & Ning 2021, Section 6.6)*.

### 2.3 Forward accumulation and Jacobian-vector products (JVPs)

For a multivariable function $\mathbf{y} = \mathbf{f}(\mathbf{x})$ with $\mathbf{x} \in \mathbb{R}^n$ and $\mathbf{y} \in \mathbb{R}^m$, forward-mode AD associates with each node $v_i$ a tangent derivative $\dot{v}_i$ representing the directional derivative along a chosen **seed vector** $\dot{\mathbf{x}} \in \mathbb{R}^n$:

$$\dot{v}_i = \sum_{k=1}^{n} \frac{\partial v_i}{\partial x_k} \dot{x}_k = \nabla_{\mathbf{x}} v_i \cdot \dot{\mathbf{x}}$$

At each step of the evaluation trace, the computer evaluates $v_i$ and $\dot{v}_i$ in lockstep using the local partial derivatives of that single elementary operation. At the end of the trace, the output tangents equal the **Jacobian-vector product (JVP)**:

$$\dot{\mathbf{y}} = \mathbf{J}_{\mathbf{f}}(\mathbf{x})\,\dot{\mathbf{x}}, \qquad \text{where } (\mathbf{J}_{\mathbf{f}})_{jk} = \frac{\partial y_j}{\partial x_k}$$

Setting the seed vector to the $k$-th standard basis vector $\dot{\mathbf{x}} = \mathbf{e}_k$ (one component equal to $1$, all others $0$) extracts the **$k$-th column of the Jacobian** in one forward pass. Computing all $n$ columns of $\mathbf{J}_{\mathbf{f}}$ therefore requires **$n$ forward passes**, regardless of how many outputs $m$ exist *(Griewank & Walther 2008, Ch. 3; Baydin et al. 2018, Section 3.1)*.

![[c1-ad-02-forward-dag-trace.webp|600]]
*Forward-mode AD computational graph for $f(x_1, x_2) = \ln(x_1) + x_1 x_2 - \sin(x_2)$ evaluated at $(2, 5)$ with seed $(\dot{x}_1, \dot{x}_2) = (1, 0)$ with primal values $v_i$ and tangents $\dot{v}_i$ propagated left to right. Adapted from Baydin et al. (2018, Fig. 4).*

> [!example] Worked Example 3. Forward-mode evaluation trace for $f(x_1, x_2) = \ln(x_1) + x_1 x_2 - \sin(x_2)$
> Use forward-mode AD to evaluate $f(2, 5)$ and $\dfrac{\partial f}{\partial x_1}(2, 5)$ for $f(x_1, x_2) = \ln(x_1) + x_1 x_2 - \sin(x_2)$. *(Baydin et al. 2018, Table 2)*
>
> **Basis:** Angles in radians; seed $(\dot{x}_1, \dot{x}_2) = (1, 0)$ to isolate $\partial f / \partial x_1$.
>
> **Step 1. Build the primal and tangent traces in lockstep.**
>
> | Node | Forward primal operation | Primal value | Forward tangent operation | Tangent value ($\dot{v}_i = \partial v_i / \partial x_1$) |
> |---|---|---|---|---|
> | $v_{-1}$ | $x_1$ | $2.000000$ | $\dot{v}_{-1} = \dot{x}_1$ | $1.000000$ |
> | $v_0$ | $x_2$ | $5.000000$ | $\dot{v}_0 = \dot{x}_2$ | $0.000000$ |
> | $v_1$ | $\ln(v_{-1})$ | $0.693147$ | $\dot{v}_1 = \dot{v}_{-1} / v_{-1}$ | $1 / 2 = 0.500000$ |
> | $v_2$ | $v_{-1} \cdot v_0$ | $10.000000$ | $\dot{v}_2 = \dot{v}_{-1} v_0 + v_{-1} \dot{v}_0$ | $(1)(5) + (2)(0) = 5.000000$ |
> | $v_3$ | $\sin(v_0)$ | $-0.958924$ | $\dot{v}_3 = \cos(v_0)\dot{v}_0$ | $\cos(5)(0) = 0.000000$ |
> | $v_4$ | $v_1 + v_2$ | $10.693147$ | $\dot{v}_4 = \dot{v}_1 + \dot{v}_2$ | $0.500000 + 5.000000 = 5.500000$ |
> | $v_5$ | $v_4 - v_3$ | $11.652071$ | $\dot{v}_5 = \dot{v}_4 - \dot{v}_3$ | $5.500000 - 0 = 5.500000$ |
>
> **Step 2. Verify against direct partial differentiation.**
> From [[Partial Differentiation]], $\partial f / \partial x_1 = 1/x_1 + x_2 = 1/2 + 5 = 5.500000$ and agrees with $\dot{v}_5$. Note that obtaining $\partial f / \partial x_2 = x_1 - \cos(x_2) = 2 - \cos(5) = 1.716338$ requires a **second** forward pass with seed $(\dot{x}_1, \dot{x}_2) = (0, 1)$.
>
> > [!success] Answer
> > $f(2, 5) = 11.652071$ and $\dfrac{\partial f}{\partial x_1}(2, 5) = 5.500000$ (in one forward pass).

> [!example] Worked Example 4. Dual-number forward AD on cantilever beam tip deflection
> A rectangular steel cantilever beam carries a tip load $F = 1200\text{ N}$ over length $L = 1.5\text{ m}$, with elastic modulus $E = 200\text{ GPa}$, width $b = 40\text{ mm}$, and height $h = 60\text{ mm}$. Its tip deflection is $\delta = \dfrac{F L^3}{3 E I}$ where $I = \dfrac{b h^3}{12}$. Use dual-number arithmetic with $h_{\text{dual}} = h + 1\varepsilon$ to compute both $\delta$ and the exact sensitivity $\dfrac{\partial \delta}{\partial h}$ in one pass, and estimate the change in tip deflection if the beam height increases by $1\text{ mm}$. *(Engineering application of Baydin et al. 2018, Section 3.1.1)*
>
> **Basis:** SI units throughout ($b = 0.04\text{ m}$, $h = 0.06\text{ m}$, $E = 200 \times 10^9\text{ Pa}$); linear Euler-Bernoulli beam theory.
>
> **Step 1. Seed the height as a dual number and propagate through $I = b h^3 / 12$.**
> $$h_{\text{dual}} = 0.06 + 1\varepsilon\text{ m}$$
> Using $(a + b\varepsilon)^3 = a^3 + 3 a^2 b \varepsilon$:
> $$h_{\text{dual}}^3 = (0.06)^3 + 3(0.06)^2(1)\varepsilon = 2.16 \times 10^{-4} + 1.08 \times 10^{-2}\varepsilon\text{ m}^3$$
> $$I_{\text{dual}} = \frac{0.04}{12}\left(2.16 \times 10^{-4} + 1.08 \times 10^{-2}\varepsilon\right) = 7.20 \times 10^{-7} + 3.60 \times 10^{-5}\varepsilon\text{ m}^4$$
>
> **Step 2. Compute the numerator constant and divide using the dual quotient rule.**
> The numerator $N = F L^3 / (3 E)$ does not depend on $h$, so its dual tangent is $0$:
> $$N = \frac{(1200\text{ N})(1.5\text{ m})^3}{3(200 \times 10^9\text{ N/m}^2)} = \frac{4050}{6.0 \times 10^{11}} = 6.75 \times 10^{-9}\text{ m}^5$$
> Applying $\dfrac{a + 0\varepsilon}{c + d\varepsilon} = \dfrac{a}{c} - \dfrac{ad}{c^2}\varepsilon$:
> $$\delta_{\text{dual}} = \frac{6.75 \times 10^{-9}}{7.20 \times 10^{-7}} - \frac{(6.75 \times 10^{-9})(3.60 \times 10^{-5})}{(7.20 \times 10^{-7})^2}\varepsilon$$
> $$\delta_{\text{dual}} = 9.375 \times 10^{-3} - 0.46875\varepsilon\text{ m}$$
>
> **Step 3. Interpret the sensitivity for a $+1\text{ mm}$ height change.**
> The primal part gives $\delta = 9.375\text{ mm}$, and the tangent part gives $\partial \delta / \partial h = -0.46875\text{ m/m} = -0.46875\text{ mm/mm}$. By linear approximation ($d\delta = (\partial \delta / \partial h)\,dh$ from [[Differentials, Newton-Raphson and Indeterminate Forms]]), adding $dh = +1\text{ mm}$ to the beam height reduces tip deflection by approximately $0.469\text{ mm}$ (about $5\%$ stiffer from a $1.67\%$ height increase because $I \propto h^3$).
>
> > [!success] Answer
> > $\delta = 9.375\text{ mm}$ and $\dfrac{\partial \delta}{\partial h} = -0.4688\text{ mm/mm}$; increasing beam height by $1\text{ mm}$ reduces tip deflection by approximately $0.469\text{ mm}$.

---

## 3. Reverse-mode automatic differentiation and the cheap gradient principle

Forward-mode AD works cleanly when you have one or two inputs and many outputs ($n \ll m$). In engineering design optimization and machine learning, the dimensions are almost always flipped: a single scalar objective $y = f(x_1, \dots, x_n)$ (such as structural mass, aerodynamic drag, total fuel burn, or neural-network loss) depends on $n = 100$ to $n = 10^6$ input parameters. Running forward mode $n$ times would cost $O(n)$ full simulations per optimization step. **Reverse-mode AD** solves this bottleneck by running the chain rule backward from the output to all inputs simultaneously *(Griewank & Walther 2008, Ch. 3; Baydin et al. 2018, Section 3.2)*.

### 3.1 Adjoints (cotangents) and the two-phase sweep

> [!info] Adjoint (cotangent) variable
> For a scalar output $y = v_\ell$ of an evaluation trace, the **adjoint** (or **cotangent**) of intermediate node $v_i$ is the sensitivity of the final output with respect to that node:
> $$\bar{v}_i = \frac{\partial y}{\partial v_i}$$
> By the multivariable chain rule ([[Partial Differentiation]], Section 3), if node $v_i$ feeds directly into child nodes $j \in \text{children}(i)$, its total adjoint sums the contributions flowing back along every outgoing edge:
> $$\bar{v}_i = \sum_{j \in \text{children}(i)} \bar{v}_j \frac{\partial v_j}{\partial v_i}$$
>
> *(Baydin et al. 2018, Section 3.2)*

Reverse-mode AD executes in two distinct phases:
1. **Forward pass (primal evaluation + tape recording):** Run the original computation from inputs $v_{1-n}, \dots, v_0$ to output $v_\ell$, storing the intermediate numerical values $v_i$ (and the graph structure) in memory on a **tape**. No derivatives are computed during this pass.
2. **Reverse pass (adjoint sweep):** Initialize $\bar{v}_\ell = \partial y / \partial y = 1$ (and all other $\bar{v}_i = 0$). Traverse the tape strictly **in reverse order** from $j = \ell$ down to $1$. At each node $v_j$, multiply its accumulated adjoint $\bar{v}_j$ by the local partial derivative $\partial v_j / \partial v_i$ for each parent $v_i$ and **add** the result to $\bar{v}_i$:
   $$\bar{v}_i \leftarrow \bar{v}_i + \bar{v}_j \frac{\partial v_j}{\partial v_i}$$

When the reverse pass reaches the inputs, $\bar{v}_{1-n}, \dots, \bar{v}_0$ hold the complete gradient $\nabla f = \left(\dfrac{\partial y}{\partial x_1}, \dots, \dfrac{\partial y}{\partial x_n}\right)$ all at once.

For vector-valued functions $\mathbf{f}: \mathbb{R}^n \to \mathbb{R}^m$, initializing the output adjoint vector to $\bar{\mathbf{y}} \in \mathbb{R}^m$ computes a **vector-Jacobian product (VJP)** $\bar{\mathbf{x}}^T = \bar{\mathbf{y}}^T \mathbf{J}_{\mathbf{f}}(\mathbf{x})$ in a single reverse sweep. Setting $\bar{\mathbf{y}} = \mathbf{e}_j$ extracts the **$j$-th row of the Jacobian**, so the full Jacobian costs $m$ reverse sweeps.

### 3.2 The cheap gradient principle and memory trade-offs

> [!tip] Quick fact
> - **Cheap gradient principle (Baur-Strassen / Griewank & Walther):** The arithmetic cost of computing the complete gradient $\nabla f(\mathbf{x}) \in \mathbb{R}^n$ of a scalar function via reverse-mode AD is bounded by a small constant multiple (typically $\le 4$ to $5\times$) of the cost of evaluating $f(\mathbf{x})$ once, **independent of the number of inputs $n$** *(Griewank & Walther 2008, Ch. 3)*.
> - **Backpropagation is a special case of reverse-mode AD** applied to the scalar loss function of a neural network *(Baydin et al. 2018, Section 3.2)*.
> - **The catch is memory:** Reverse mode must keep primal intermediate values $v_i$ from the forward pass alive until the backward sweep consumes them. For very long time-stepping simulations, engineers use **checkpointing** (saving only selected snapshots and recomputing short segments on demand) to trade modest extra CPU time for logarithmic memory growth *(Griewank & Walther 2008, Ch. 12)*.

![[c1-ad-03-reverse-adjoint-sweep.webp|620]]
*(a) Single reverse-mode adjoint sweep on $f(x_1, x_2) = \ln(x_1) + x_1 x_2 - \sin(x_2)$ at $(2, 5)$ recovering both partial derivatives simultaneously; (b) gradient-to-primal cost ratio showing the cheap gradient principle for $m = 1$ output as input dimension $n$ grows. Adapted from Baydin et al. (2018) and Griewank & Walther (2008).*

### 3.3 Mode selection across forward, reverse, and higher-order AD

The operational rule for computing a full $m \times n$ Jacobian $\mathbf{J}_{\mathbf{f}}$ is purely dimensional *(Martins & Ning 2021, Section 6.6)*:
- **$n \ll m$ (few inputs, many outputs):** Use **forward mode** ($n$ sweeps, zero tape memory overhead).
- **$n \gg m$ (many inputs, few outputs, especially $m = 1$):** Use **reverse mode** ($m$ sweeps, constant cost for scalar objectives).
- **Hessian-vector products $\mathbf{H}\mathbf{v}$ (for Newton optimization):** Apply **forward-over-reverse AD** (propagate a forward tangent $\mathbf{v}$ through the reverse-mode gradient routine) to compute $\mathbf{H}\mathbf{v}$ at roughly twice the cost of a single gradient, without ever forming the $n \times n$ Hessian matrix *(Baydin et al. 2018, Section 3.3)*.

> [!example] Worked Example 5. Reverse-mode adjoint table for $f(x_1, x_2) = \ln(x_1) + x_1 x_2 - \sin(x_2)$
> Using the primal trace from Worked Example 3 at $(x_1, x_2) = (2, 5)$, execute one reverse-mode sweep to obtain both $\partial f/\partial x_1$ and $\partial f/\partial x_2$ simultaneously. *(Baydin et al. 2018, Table 3)*
>
> **Basis:** Primal tape stored from Example 3: $v_{-1}=2$, $v_0=5$, $v_1=0.693147$, $v_2=10$, $v_3=-0.958924$, $v_4=10.693147$, $v_5=11.652071$; $\cos(5) = 0.283662$.
>
> **Step 1. Initialize output adjoint and sweep backward from $v_5$ to $v_{-1}$.**
>
> | Reverse step | Primal rule used | Adjoint update | Accumulated value |
> |---|---|---|---|
> | Seed | $y = v_5$ | $\bar{v}_5 = 1$ | $\bar{v}_5 = 1.000000$ |
> | From $v_5 = v_4 - v_3$ | $\partial v_5 / \partial v_4 = 1$, $\partial v_5 / \partial v_3 = -1$ | $\bar{v}_4 = \bar{v}_5(1)$, $\bar{v}_3 = \bar{v}_5(-1)$ | $\bar{v}_4 = 1.000000$, $\bar{v}_3 = -1.000000$ |
> | From $v_4 = v_1 + v_2$ | $\partial v_4 / \partial v_1 = 1$, $\partial v_4 / \partial v_2 = 1$ | $\bar{v}_1 = \bar{v}_4(1)$, $\bar{v}_2 = \bar{v}_4(1)$ | $\bar{v}_1 = 1.000000$, $\bar{v}_2 = 1.000000$ |
> | From $v_3 = \sin(v_0)$ | $\partial v_3 / \partial v_0 = \cos(v_0)$ | $\bar{v}_0 \leftarrow \bar{v}_3 \cos(5)$ | $\bar{v}_0 = (-1)(0.283662) = -0.283662$ |
> | From $v_2 = v_{-1} v_0$ | $\partial v_2 / \partial v_{-1} = v_0$, $\partial v_2 / \partial v_0 = v_{-1}$ | $\bar{v}_{-1} \leftarrow \bar{v}_2 v_0$; $\bar{v}_0 \leftarrow \bar{v}_0 + \bar{v}_2 v_{-1}$ | $\bar{v}_{-1} = 5.000000$; $\bar{v}_0 = -0.283662 + 2.000000 = 1.716338$ |
> | From $v_1 = \ln(v_{-1})$ | $\partial v_1 / \partial v_{-1} = 1/v_{-1}$ | $\bar{v}_{-1} \leftarrow \bar{v}_{-1} + \bar{v}_1 / v_{-1}$ | $\bar{v}_{-1} = 5.000000 + 0.500000 = 5.500000$ |
>
> **Step 2. Read off the full gradient.**
> Both fan-out nodes ($v_{-1}$ feeding $v_1, v_2$, and $v_0$ feeding $v_2, v_3$) summed their incoming adjoints cleanly in one backward pass.
>
> > [!success] Answer
> > $\nabla f(2, 5) = \left(\dfrac{\partial f}{\partial x_1}, \dfrac{\partial f}{\partial x_2}\right) = (5.500000,\; 1.716338)$ recovered in a single reverse sweep.

> [!example] Worked Example 6. Reverse-mode AD gradient of an ideal Brayton cycle net work output
> An air-standard ideal Brayton gas-turbine cycle operates with pressure ratio $r_p = 10$, specific heat ratio $k = 1.4$, $c_p = 1.005\text{ kJ/(kg}\cdot\text{K)}$, compressor inlet temperature $T_1 = 300\text{ K}$, and turbine inlet temperature $T_3 = 1400\text{ K}$. Its specific net work is:
> $$w_{\text{net}}(r_p, k, T_1, T_3) = c_p T_3 \left(1 - r_p^{-(k-1)/k}\right) - c_p T_1 \left(r_p^{(k-1)/k} - 1\right)$$
> Compute $w_{\text{net}}$ and all four partial sensitivities $(\partial w_{\text{net}}/\partial r_p,\; \partial w_{\text{net}}/\partial k,\; \partial w_{\text{net}}/\partial T_1,\; \partial w_{\text{net}}/\partial T_3)$ in a single reverse-mode pass. *(Thermodynamic application of Griewank & Walther 2008, Ch. 3)*
>
> **Basis:** Constant specific heat $c_p = 1.005\text{ kJ/(kg}\cdot\text{K)}$; reversible adiabatic compression and expansion.
>
> **Step 1. Forward primal pass (record intermediate tape).**
> - $\alpha = \dfrac{k - 1}{k} = \dfrac{1.4 - 1}{1.4} = 0.285714$
> - $\phi = r_p^{\alpha} = 10^{0.285714} = 1.930698$ (isentropic temperature ratio $T_2/T_1 = T_3/T_4$)
> - $w_t = c_p T_3 (1 - 1/\phi) = (1.005)(1400)(1 - 1/1.930698) = 678.2479\text{ kJ/kg}$
> - $w_c = c_p T_1 (\phi - 1) = (1.005)(300)(1.930698 - 1) = 280.6054\text{ kJ/kg}$
> - $w_{\text{net}} = w_t - w_c = 678.2479 - 280.6054 = 397.6425\text{ kJ/kg}$
>
> **Step 2. Reverse adjoint pass (seed $\bar{w}_{\text{net}} = 1$).**
> - From $w_{\text{net}} = w_t - w_c$: $\bar{w}_t = +1$, $\bar{w}_c = -1$.
> - Temperature sensitivities:
>   $$\bar{T}_3 = \bar{w}_t \, c_p (1 - 1/\phi) = (1)(1.005)(0.482053) = +0.4845\text{ kJ/(kg}\cdot\text{K)}$$
>   $$\bar{T}_1 = \bar{w}_c \, c_p (\phi - 1) = (-1)(1.005)(0.930698) = -0.9354\text{ kJ/(kg}\cdot\text{K)}$$
> - Shared ratio $\phi$ receives contributions from both $w_t$ and $w_c$:
>   $$\bar{\phi} = \bar{w}_t \frac{c_p T_3}{\phi^2} + \bar{w}_c (c_p T_1) = (1)\frac{(1.005)(1400)}{(1.930698)^2} + (-1)(1.005)(300) = 377.4553 - 301.5000 = +75.9553\text{ kJ/kg}$$
> - Propagate $\bar{\phi}$ backward to $r_p$ and $\alpha$ (using $\partial(r_p^\alpha)/\partial r_p = \alpha r_p^{\alpha - 1}$ and $\partial(r_p^\alpha)/\partial \alpha = \phi \ln r_p$):
>   $$\bar{r}_p = \bar{\phi}\,\alpha\,r_p^{\alpha - 1} = (75.9553)(0.285714)(10^{-0.714286}) = +4.1899\text{ kJ/kg}$$
>   $$\bar{\alpha} = \bar{\phi}\,\phi\,\ln(r_p) = (75.9553)(1.930698)(2.302585) = 337.6666\text{ kJ/kg}$$
> - Propagate $\bar{\alpha}$ backward to $k$ (using $d\alpha/dk = 1/k^2$):
>   $$\bar{k} = \bar{\alpha}\,\frac{1}{k^2} = \frac{337.6666}{(1.4)^2} = +172.2789\text{ kJ/kg}$$
>
> **Step 3. Engineering interpretation.**
> Notice that $|\partial w_{\text{net}}/\partial T_1| = 0.935\text{ kJ/(kg}\cdot\text{K)}$ is nearly twice $|\partial w_{\text{net}}/\partial T_3| = 0.484\text{ kJ/(kg}\cdot\text{K)}$: cooling compressor inlet air by $10\text{ K}$ gains almost twice as much net specific work as raising turbine inlet temperature by $10\text{ K}$, and $\bar{r}_p > 0$ confirms $r_p = 10$ is still below the optimum pressure ratio for maximum net work.
>
> > [!success] Answer
> > $w_{\text{net}} = 397.64\text{ kJ/kg}$; $\dfrac{\partial w_{\text{net}}}{\partial r_p} = +4.190\text{ kJ/kg}$, $\dfrac{\partial w_{\text{net}}}{\partial k} = +172.28\text{ kJ/kg}$, $\dfrac{\partial w_{\text{net}}}{\partial T_1} = -0.9354\text{ kJ/(kg}\cdot\text{K)}$, and $\dfrac{\partial w_{\text{net}}}{\partial T_3} = +0.4845\text{ kJ/(kg}\cdot\text{K)}$.

---

## 4. Local sensitivity analysis and implicit adjoints

Once AD gives exact partial derivatives $\partial y / \partial x_i$, engineers must turn raw numbers with mismatched units into design decisions. Comparing $\partial h_f / \partial D$ (in $\text{m/m}$) directly against $\partial h_f / \partial Q$ (in $\text{m}/(\text{m}^3/\text{s})$) is meaningless because their units and scales differ by orders of magnitude. Local sensitivity analysis solves this through normalization, uncertainty propagation, and implicit differentiation *(Saltelli et al. 2008, Ch. 1; Martins & Ning 2021, Section 6.7)*.

### 4.1 Local sensitivities and dimensionless elasticities

> [!info] Local sensitivity, elasticity, and sigma-normalized sensitivity
> For a differentiable engineering model $y = f(x_1, \dots, x_n)$ evaluated at a nominal operating point $\mathbf{x}_0$:
> 1. **Absolute local sensitivity:** $S_i = \left.\dfrac{\partial y}{\partial x_i}\right|_{\mathbf{x}_0}$ (carries units of $[y]/[x_i]$).
> 2. **Relative (logarithmic) sensitivity or elasticity** (for $x_{i,0} \neq 0, y_0 \neq 0$):
>    $$E_i = \frac{x_{i,0}}{y_0}\left.\frac{\partial y}{\partial x_i}\right|_{\mathbf{x}_0} = \left.\frac{\partial \ln |y|}{\partial \ln |x_i|}\right|_{\mathbf{x}_0}$$
>    $E_i$ is dimensionless and equals the approximate percentage change in $y$ per $1\%$ increase in $x_i$.
> 3. **Sigma-normalized sensitivity** (when input $x_i$ has known standard deviation $\sigma_{x_i}$ and output has $\sigma_y$):
>    $$S_i^\sigma = \frac{\sigma_{x_i}}{\sigma_y}\left.\frac{\partial y}{\partial x_i}\right|_{\mathbf{x}_0}$$
>
> *(Saltelli et al. 2008, Section 1.2)*

> [!tip] Quick fact
> - **Power-law shortcut:** For any monomial engineering formula $y = C\, x_1^{a_1} x_2^{a_2} \cdots x_n^{a_n}$, the dimensionless elasticity of every factor is simply its exponent: $E_i = a_i$. For example, in Darcy-Weisbach head loss at fixed volumetric flow rate $Q$, $h_f \propto f L Q^2 D^{-5}$, so $E_D = -5$, $E_Q = +2$, $E_f = +1$, and $E_L = +1$.
> - **Elasticity alone does not identify the dominant uncertainty driver:** A parameter with a moderate elasticity ($E_f = 1$) and a large measurement uncertainty ($5\%$) can contribute as much output variance as a parameter with a steep elasticity ($E_D = -5$) and a tight tolerance ($1\%$).

### 4.2 Worst-case bounds versus root-sum-square (RSS) uncertainty propagation

In Section 2.3 of [[Partial Differentiation]], we bounded the **worst-case** total differential by summing absolute values:

$$|dy|_{\max} = \sum_{i=1}^{n} \left|\frac{\partial y}{\partial x_i}\right| |\Delta x_i|, \qquad \left|\frac{dy}{y}\right|_{\max} = \sum_{i=1}^{n} |E_i|\left|\frac{\Delta x_i}{x_i}\right|$$

Worst-case bounds assume every single input hits its extreme tolerance in the unfavorable direction simultaneously, which becomes overly conservative as $n$ grows. When input uncertainties $u_{x_i}$ (1-sigma standard uncertainties) are **statistically independent**, first-order error propagation (the ISO GUM / Kline-McClintock law) adds variances in quadrature to give the **root-sum-square (RSS)** standard uncertainty:

$$u_y = \sqrt{\sum_{i=1}^{n} \left(\frac{\partial y}{\partial x_i}\, u_{x_i}\right)^2}, \qquad u_{\text{rel}, y} = \frac{u_y}{|y|} = \sqrt{\sum_{i=1}^{n} \left(E_i\, u_{\text{rel}, x_i}\right)^2}$$

Each input's fractional **variance share** in the output uncertainty budget is $\dfrac{(E_i u_{\text{rel}, x_i})^2}{u_{\text{rel}, y}^2}$, which sums to $100\%$ across all independent inputs.

![[c1-ad-04-sensitivity-tornado-rss.webp|600]]
*Darcy-Weisbach pipe head loss (Worked Example 7): (a) dimensionless elasticities $E_i$ showing the dominant $-5$ exponent on diameter $D$; (b) RSS variance budget showing that $D$ (at $1\%$ tolerance) and friction factor $f$ (at $5\%$ tolerance) tie at $37.7\%$ of total output variance.*

### 4.3 Implicit sensitivity analysis: direct versus discrete adjoint method

Many engineering states $\mathbf{u}$ (nodal temperatures in FEA, pipe friction factor $f$ in the Colebrook-White equation, equilibrium temperature $T$ in radiation-convection balance) are not explicit functions of the design parameters $\mathbf{x}$. Instead, they satisfy a nonlinear **residual equation** $\mathbf{R}(\mathbf{x}, \mathbf{u}(\mathbf{x})) = \mathbf{0}$, typically solved by Newton-Raphson ([[Differentials, Newton-Raphson and Indeterminate Forms]], Section 2).

We want the total derivative $\dfrac{df}{d\mathbf{x}}$ of an objective $f(\mathbf{x}, \mathbf{u}(\mathbf{x}))$ without differentiating through every internal iteration of the Newton-Raphson solver. Taking total differentials of both $f$ and $\mathbf{R} = \mathbf{0}$ (extending the scalar implicit rule $-F_x/F_z$ from [[Partial Differentiation]], Section 3.3) yields:

$$\frac{df}{d\mathbf{x}} = \frac{\partial f}{\partial \mathbf{x}} + \frac{\partial f}{\partial \mathbf{u}}\frac{d\mathbf{u}}{d\mathbf{x}}, \qquad \frac{\partial \mathbf{R}}{\partial \mathbf{x}} + \frac{\partial \mathbf{R}}{\partial \mathbf{u}}\frac{d\mathbf{u}}{d\mathbf{x}} = \mathbf{0}$$

Solving the second equation for $d\mathbf{u}/d\mathbf{x} = -(\partial \mathbf{R}/\partial \mathbf{u})^{-1} (\partial \mathbf{R}/\partial \mathbf{x})$ and substituting gives two algebraically equivalent methods with vastly different computational costs *(Martins & Ning 2021, Section 6.7)*:

1. **Direct method (good when $n_x \le n_f$):** Solve $\left(\dfrac{\partial \mathbf{R}}{\partial \mathbf{u}}\right)\dfrac{d\mathbf{u}}{d\mathbf{x}} = -\dfrac{\partial \mathbf{R}}{\partial \mathbf{x}}$ for $d\mathbf{u}/d\mathbf{x}$ ($n_x$ linear solves), then form $df/d\mathbf{x}$.
2. **Adjoint method (good when $n_x \gg n_f$, especially $n_f = 1$):** Group the transpose terms first and solve **one** linear adjoint system for the adjoint vector $\boldsymbol{\psi}$:
   $$\left(\frac{\partial \mathbf{R}}{\partial \mathbf{u}}\right)^T \boldsymbol{\psi} = -\left(\frac{\partial f}{\partial \mathbf{u}}\right)^T \quad \Longrightarrow \quad \frac{df}{d\mathbf{x}} = \frac{\partial f}{\partial \mathbf{x}} + \boldsymbol{\psi}^T \frac{\partial \mathbf{R}}{\partial \mathbf{x}}$$

Because $\boldsymbol{\psi}$ does not depend on $\mathbf{x}$, one adjoint solve gives sensitivities with respect to thousands of design variables at negligible extra cost.

> [!example] Worked Example 7. Elasticity and RSS uncertainty budget for Darcy-Weisbach head loss
> Water flows at $Q = 0.045\text{ m}^3/\text{s}$ through a pipe of length $L = 150\text{ m}$, diameter $D = 0.150\text{ m}$, and Darcy friction factor $f = 0.020$ ($g = 9.81\text{ m/s}^2$). The head loss in volumetric-flow form is $h_f = \dfrac{8 f L Q^2}{\pi^2 g D^5}$. Independent 1-sigma relative measurement uncertainties are $u_{\text{rel}, f} = 5\%$, $u_{\text{rel}, L} = 0.5\%$, $u_{\text{rel}, Q} = 2\%$, and $u_{\text{rel}, D} = 1\%$. Compute (a) nominal $h_f$, (b) worst-case relative bound, (c) RSS relative and absolute uncertainty, and (d) each parameter's share of total variance. *(Applied from Saltelli et al. 2008, Ch. 1)*
>
> **Basis:** Constant $g = 9.81\text{ m/s}^2$ (treated as exact); independent input uncertainties.
>
> **Step 1. Compute nominal head loss $h_f$.**
> $$h_f = \frac{8(0.020)(150\text{ m})(0.045\text{ m}^3/\text{s})^2}{\pi^2 (9.81\text{ m/s}^2)(0.150\text{ m})^5} = \frac{0.04860}{7.3523 \times 10^{-3}} = 6.6101\text{ m}$$
>
> **Step 2. Read off dimensionless elasticities from the monomial exponents.**
> $$E_f = +1, \qquad E_L = +1, \qquad E_Q = +2, \qquad E_D = -5$$
>
> **Step 3. Compute worst-case relative bound.**
> $$\left|\frac{dh_f}{h_f}\right|_{\max} = (1)(5\%) + (1)(0.5\%) + (2)(2\%) + |-5|(1\%) = 5.0\% + 0.5\% + 4.0\% + 5.0\% = 14.50\%$$
> In meters: $|dh_f|_{\max} = 0.1450 \times 6.6101\text{ m} = \pm 0.9585\text{ m}$.
>
> **Step 4. Compute RSS relative uncertainty and variance shares.**
> $$u_{\text{rel}, h_f} = \sqrt{(5.0\%)^2 + (0.5\%)^2 + (4.0\%)^2 + (-5.0\%)^2} = \sqrt{25 + 0.25 + 16 + 25}\% = \sqrt{66.25}\% = 8.139\%$$
> In meters: $u_{h_f} = 0.08139 \times 6.6101\text{ m} = \pm 0.5380\text{ m}$.
> Variance shares:
> - Friction factor $f$: $25 / 66.25 = 37.74\%$
> - Pipe diameter $D$: $25 / 66.25 = 37.74\%$
> - Flow rate $Q$: $16 / 66.25 = 24.15\%$
> - Pipe length $L$: $0.25 / 66.25 = 0.38\%$
>
> > [!success] Answer
> > (a) $h_f = 6.610\text{ m}$; (b) worst-case bound $\pm 14.50\%$ ($\pm 0.959\text{ m}$); (c) RSS uncertainty $\pm 8.14\%$ ($\pm 0.538\text{ m}$); (d) variance shares are $37.7\%$ ($D$), $37.7\%$ ($f$), $24.2\%$ ($Q$), and $0.4\%$ ($L$). Tightening pipe length measurement would be wasted effort; improving $D$ or $f$ gives the biggest payoff.

> [!example] Worked Example 8. Implicit adjoint sensitivity of a nonlinear thermal-radiation equilibrium
> A heated aluminum plate ($E = 70\text{ GPa}$, $\alpha_{\text{th}} = 23 \times 10^{-6}\text{ K}^{-1}$) dissipates a constant surface heat flux $q = 4500\text{ W/m}^2$ to ambient air at $T_\infty = 300\text{ K}$ by combined convection ($h_c = 15\text{ W/(m}^2\cdot\text{K)}$) and gray-body radiation ($\epsilon = 0.85$, $\sigma = 5.67 \times 10^{-8}\text{ W/(m}^2\cdot\text{K}^4)$). Its steady-state temperature $T$ satisfies the implicit residual:
> $$R(h_c, \epsilon, q; T) = h_c(T - T_\infty) + \epsilon \sigma (T^4 - T_\infty^4) - q = 0$$
> If the plate is axially constrained, its compressive thermal stress is $\sigma_{\text{th}}(T) = E \alpha_{\text{th}}(T - T_\infty)$. Using the Newton-Raphson equilibrium $T = 469.6747\text{ K}$, compute the implicit adjoint $\psi$ and the total sensitivities $\dfrac{d\sigma_{\text{th}}}{dh_c}$, $\dfrac{d\sigma_{\text{th}}}{d\epsilon}$, and $\dfrac{d\sigma_{\text{th}}}{dq}$. *(Applied from Martins & Ning 2021, Section 6.7)*
>
> **Basis:** Steady-state 1D energy balance; $\sigma_{\text{th}}$ reported in $\text{MPa}$ ($E\alpha_{\text{th}} = 1.6100\text{ MPa/K}$).
>
> **Step 1. Verify the nominal state and compute $\partial R / \partial T$.**
> At $T = 469.6747\text{ K}$:
> $$R = 15(169.6747) + (0.85)(5.67 \times 10^{-8})(469.6747^4 - 300^4) - 4500 = 2545.12 + 1954.88 - 4500 = 0\text{ W/m}^2$$
> $$\sigma_{\text{th}} = (1.6100\text{ MPa/K})(469.6747 - 300\text{ K}) = 273.18\text{ MPa}$$
> Differentiate $R$ with respect to state $T$:
> $$\frac{\partial R}{\partial T} = h_c + 4 \epsilon \sigma T^3 = 15 + 4(0.85)(5.67 \times 10^{-8})(469.6747)^3 = 15 + 19.9735 = 34.9735\text{ W/(m}^2\cdot\text{K)}$$
>
> **Step 2. Solve the single adjoint equation for $\psi$.**
> Here $\partial \sigma_{\text{th}} / \partial T = E \alpha_{\text{th}} = 1.6100\text{ MPa/K}$ and $\partial \sigma_{\text{th}} / \partial (h_c, \epsilon, q) = (0, 0, 0)$ explicitly:
> $$\left(\frac{\partial R}{\partial T}\right) \psi = -\frac{\partial \sigma_{\text{th}}}{\partial T} \implies \psi = -\frac{1.6100\text{ MPa/K}}{34.9735\text{ W/(m}^2\cdot\text{K)}} = -0.046035\text{ MPa/(W/m}^2\text{)}$$
>
> **Step 3. Compute all three total sensitivities from $\psi \cdot (\partial R / \partial x_i)$.**
> - $\partial R / \partial h_c = T - T_\infty = 169.6747\text{ K} \implies \dfrac{d\sigma_{\text{th}}}{dh_c} = (-0.046035)(169.6747) = -7.811\text{ MPa/(W/(m}^2\cdot\text{K))}$
> - $\partial R / \partial \epsilon = \sigma(T^4 - T_\infty^4) = 2299.86\text{ W/m}^2 \implies \dfrac{d\sigma_{\text{th}}}{d\epsilon} = (-0.046035)(2299.86) = -105.87\text{ MPa}$
> - $\partial R / \partial q = -1 \implies \dfrac{d\sigma_{\text{th}}}{dq} = (-0.046035)(-1) = +0.04604\text{ MPa/(W/m}^2\text{)}$
>
> > [!success] Answer
> > $\psi = -0.04604\text{ MPa/(W/m}^2\text{)}$; $\dfrac{d\sigma_{\text{th}}}{dh_c} = -7.811\text{ MPa/(W/(m}^2\cdot\text{K))}$, $\dfrac{d\sigma_{\text{th}}}{d\epsilon} = -105.87\text{ MPa}$, and $\dfrac{d\sigma_{\text{th}}}{dq} = +0.04604\text{ MPa/(W/m}^2\text{)}$. Raising emissivity by $0.10$ (coating the aluminum) cuts thermal stress by roughly $10.6\text{ MPa}$.

---

## 5. Global sensitivity analysis (Morris screening and Sobol variance decomposition)

Local derivatives and AD measure the tangent slope at **one** nominal point $\mathbf{x}_0$. That local picture can mislead an engineer whenever a model is strongly nonlinear, inputs vary across wide operating ranges, or two inputs interact multiplicatively. For instance, consider $Y = 2 X_1 + X_2 + 3 X_1 X_2$ with $X_1, X_2 \in [-1, 1]$: at the center $(0, 0)$, the local partial derivatives are $\partial Y / \partial X_1 = 2$ and $\partial Y / \partial X_2 = 1$, completely blind to the $3 X_1 X_2$ interaction term that contributes $37.5\%$ of the output variance across the domain. **Global sensitivity analysis (GSA)** quantifies input importance across the entire input space simultaneously *(Saltelli et al. 2008, Ch. 1, 3, 4)*.

### 5.1 Morris Elementary Effects screening

When a simulation has dozens of parameters ($k = 20$ to $100$) and runs slowly, full Monte Carlo variance decomposition is too expensive. The **Morris method** (Elementary Effects) screens out negligible inputs cheaply by sampling $r$ randomized one-at-a-time trajectories across the normalized input hypercube $[0, 1]^k$ *(Saltelli et al. 2008, Ch. 3)*.

> [!info] Elementary effect and Morris statistics
> Moving one normalized input $x_i$ by grid step $\Delta$ while holding all other inputs fixed defines an **elementary effect** at point $\mathbf{x}$:
> $$EE_i(\mathbf{x}) = \frac{f(x_1, \dots, x_i + \Delta, \dots, x_k) - f(\mathbf{x})}{\Delta}$$
> Across $r$ random trajectories (total cost: $r(k + 1)$ model evaluations), three summary statistics classify each parameter $x_i$:
> - **Signed mean:** $\mu_i = \dfrac{1}{r}\sum_{t=1}^{r} EE_i^{(t)}$ (can cancel if the slope changes sign across the domain).
> - **Absolute mean (Campolongo et al.):** $\mu_i^* = \dfrac{1}{r}\sum_{t=1}^{r} |EE_i^{(t)}|$ (sign-independent measure of overall importance).
> - **Standard deviation:** $\sigma_i = \sqrt{\dfrac{1}{r - 1}\sum_{t=1}^{r} (EE_i^{(t)} - \mu_i)^2}$ (measures nonlinearity and/or interaction with other inputs).
>
> *(Saltelli et al. 2008, Section 3.2)*

On the $(\mu^*, \sigma)$ diagnostic plane:
- **Low $\mu^*$, low $\sigma$:** Negligible factor (safe to fix at its nominal value to reduce problem dimension).
- **High $\mu^*$, low $\sigma$:** Strong, nearly linear, additive effect.
- **High $\mu^*$, high $\sigma$:** Strong factor with significant nonlinearity or interaction with other inputs.

### 5.2 Sobol variance-based sensitivity indices

For quantitative variance apportionment on independent random inputs $X_1, \dots, X_k$, **Sobol sensitivity analysis** decomposes the total output variance $\operatorname{Var}(Y)$ using the Law of Total Variance (ANOVA-HDMR decomposition) *(Saltelli et al. 2008, Ch. 4)*:

$$\operatorname{Var}(Y) = \sum_{i=1}^{k} V_i + \sum_{1 \le i < j \le k} V_{ij} + \cdots + V_{12\cdots k}$$

where $V_i = \operatorname{Var}_{X_i}\!\left(E_{\mathbf{X}_{\sim i}}[Y \mid X_i]\right)$ is the variance caused by $X_i$ acting alone, and $V_{ij}$ is the pure two-way interaction variance between $X_i$ and $X_j$. Dividing by $\operatorname{Var}(Y)$ defines the two primary Sobol indices:

> [!info] Sobol first-order ($S_i$) and total-effect ($S_{Ti}$) indices
> For independent inputs $X_1, \dots, X_k$ and scalar output $Y = f(\mathbf{X})$ with $\operatorname{Var}(Y) > 0$:
> 1. **First-order (main-effect) index:**
>    $$S_i = \frac{\operatorname{Var}_{X_i}\!\left(E_{\mathbf{X}_{\sim i}}[Y \mid X_i]\right)}{\operatorname{Var}(Y)}$$
>    $S_i$ is the expected fraction of $\operatorname{Var}(Y)$ removed if $X_i$ alone were fixed to its true value. For independent inputs, $\sum_{i=1}^{k} S_i \le 1$, with equality only for purely additive models (zero interactions).
> 2. **Total-effect index:**
>    $$S_{Ti} = \frac{E_{\mathbf{X}_{\sim i}}\!\left[\operatorname{Var}_{X_i}(Y \mid \mathbf{X}_{\sim i})\right]}{\operatorname{Var}(Y)} = 1 - \frac{\operatorname{Var}_{\mathbf{X}_{\sim i}}\!\left(E_{X_i}[Y \mid \mathbf{X}_{\sim i}]\right)}{\operatorname{Var}(Y)}$$
>    $S_{Ti}$ includes $S_i$ plus every higher-order interaction involving $X_i$. Always $S_{Ti} \ge S_i$, and $\sum_{i=1}^{k} S_{Ti} \ge 1$.
>
> *(Saltelli et al. 2008, Section 4.2)*

> [!tip] Quick fact
> - **Interaction diagnostic:** The difference $S_{Ti} - S_i$ directly measures how much $X_i$ participates in interactions with other inputs. If $S_{Ti} \approx 0$, input $X_i$ is non-influential (neither alone nor in combination) and can be fixed anywhere in its range *(Saltelli et al. 2008, Section 4.2)*.
> - **Factor prioritization vs. factor fixing:** Rank by largest **$S_i$** when deciding which single parameter to measure more precisely first; eliminate parameters with smallest **$S_{Ti}$** when simplifying a model.

![[c1-ad-05-global-morris-sobol.webp|600]]
*(a) Morris $(\mu^*, \sigma)$ screening plane for Worked Example 10 separating the weak linear parameter $x_2$ from the interacting pair $(x_1, x_3)$; (b) Sobol first-order $S_i$ versus total-effect $S_{Ti}$ indices for Worked Example 9 showing the $0.375$ interaction gap.*

> [!example] Worked Example 9. Analytical Sobol indices for a nonlinear interactive model
> Consider $Y = 2 X_1 + X_2 + 3 X_1 X_2$, where $X_1$ and $X_2$ are independent random variables each uniformly distributed on $[-1, 1]$. Compute the exact Sobol indices $S_1$, $S_2$, $S_{12}$, $S_{T1}$, and $S_{T2}$, and compare with local partial derivatives at $(0, 0)$. *(Adapted from Saltelli et al. 2008, Ch. 4)*
>
> **Basis:** For $X \sim \text{Uniform}(-1, 1)$, $E[X] = 0$ and $\operatorname{Var}(X) = \dfrac{(1 - (-1))^2}{12} = \dfrac{1}{3}$; independence gives $\operatorname{Var}(X_1 X_2) = \operatorname{Var}(X_1)\operatorname{Var}(X_2)$ when both means are zero.
>
> **Step 1. Compute conditional expectations and component variances.**
> Since $E[X_1] = E[X_2] = 0$, the unconditional mean is $E[Y] = 0$.
> - $E[Y \mid X_1] = 2 X_1 + E[X_2] + 3 X_1 E[X_2] = 2 X_1 \implies V_1 = \operatorname{Var}(2 X_1) = 4 \cdot \dfrac{1}{3} = \dfrac{4}{3}$
> - $E[Y \mid X_2] = 2 E[X_1] + X_2 + 3 E[X_1] X_2 = X_2 \implies V_2 = \operatorname{Var}(X_2) = \dfrac{1}{3}$
> - Interaction variance: $V_{12} = \operatorname{Var}(3 X_1 X_2) = 9 \operatorname{Var}(X_1)\operatorname{Var}(X_2) = 9\left(\dfrac{1}{3}\right)\left(\dfrac{1}{3}\right) = 1$
> - Total variance: $\operatorname{Var}(Y) = V_1 + V_2 + V_{12} = \dfrac{4}{3} + \dfrac{1}{3} + 1 = \dfrac{8}{3} = 2.6667$
>
> **Step 2. Compute first-order, interaction, and total-effect Sobol indices.**
> $$S_1 = \frac{4/3}{8/3} = 0.500, \qquad S_2 = \frac{1/3}{8/3} = 0.125, \qquad S_{12} = \frac{1}{8/3} = 0.375$$
> $$S_{T1} = S_1 + S_{12} = 0.500 + 0.375 = 0.875, \qquad S_{T2} = S_2 + S_{12} = 0.125 + 0.375 = 0.500$$
>
> **Step 3. Compare with local derivatives at $(0, 0)$.**
> Locally at $(0, 0)$, $\partial Y/\partial X_1 = 2$ and $\partial Y/\partial X_2 = 1$, which would predict a variance ratio of $4:1$ ($80\%$ vs. $20\%$) and zero interaction. Globally, the $X_1 X_2$ coupling accounts for $37.5\%$ of total variance and pushes $S_{T2}$ up to $0.500$.
>
> > [!success] Answer
> > $S_1 = 0.500$, $S_2 = 0.125$, $S_{12} = 0.375$; $S_{T1} = 0.875$, $S_{T2} = 0.500$.

> [!example] Worked Example 10. Two-trajectory Morris screening on a 3-parameter model
> Screen the normalized engineering surrogate $Y(x_1, x_2, x_3) = 4 x_1 + 0.5 x_2 + 6 x_1 x_3$ on $[0, 1]^3$ using step size $\Delta = 0.5$ and two Morris trajectories ($r = 2$, requiring $r(k+1) = 2(4) = 8$ runs):
> - Trajectory 1: $(0, 0, 0) \to (0.5, 0, 0) \to (0.5, 0.5, 0) \to (0.5, 0.5, 0.5)$
> - Trajectory 2: $(0.5, 0.5, 0.5) \to (1.0, 0.5, 0.5) \to (1.0, 0.5, 1.0) \to (1.0, 1.0, 1.0)$
> Compute $\mu_i$, $\mu_i^*$, and $\sigma_i$ for each input and classify each factor. *(Applied from Saltelli et al. 2008, Ch. 3)*
>
> **Basis:** Sample standard deviation with $r - 1 = 1$ denominator.
>
> **Step 1. Evaluate $Y$ along Trajectory 1 and compute elementary effects.**
> - $Y(0, 0, 0) = 0.00$, $Y(0.5, 0, 0) = 2.00$, $Y(0.5, 0.5, 0) = 2.25$, $Y(0.5, 0.5, 0.5) = 3.75$
> - $EE_1^{(1)} = (2.00 - 0.00)/0.5 = 4.0$, $EE_2^{(1)} = (2.25 - 2.00)/0.5 = 0.5$, $EE_3^{(1)} = (3.75 - 2.25)/0.5 = 3.0$
>
> **Step 2. Evaluate $Y$ along Trajectory 2 and compute elementary effects.**
> - $Y(0.5, 0.5, 0.5) = 3.75$, $Y(1.0, 0.5, 0.5) = 7.25$, $Y(1.0, 0.5, 1.0) = 10.25$, $Y(1.0, 1.0, 1.0) = 10.50$
> - $EE_1^{(2)} = (7.25 - 3.75)/0.5 = 7.0$, $EE_3^{(2)} = (10.25 - 7.25)/0.5 = 6.0$, $EE_2^{(2)} = (10.50 - 10.25)/0.5 = 0.5$
>
> **Step 3. Compute $\mu$, $\mu^*$, and $\sigma$ for each parameter.**
> - $x_1$: $EE_1 \in \{4.0, 7.0\} \implies \mu_1 = \mu_1^* = 5.50$, $\sigma_1 = \sqrt{[(4.0 - 5.5)^2 + (7.0 - 5.5)^2]/1} = \sqrt{4.5} = 2.121$
> - $x_2$: $EE_2 \in \{0.5, 0.5\} \implies \mu_2 = \mu_2^* = 0.50$, $\sigma_2 = 0.000$
> - $x_3$: $EE_3 \in \{3.0, 6.0\} \implies \mu_3 = \mu_3^* = 4.50$, $\sigma_3 = \sqrt{[(3.0 - 4.5)^2 + (6.0 - 4.5)^2]/1} = \sqrt{4.5} = 2.121$
>
> > [!success] Answer
> > $x_1$: $\mu^* = 5.50, \sigma = 2.12$ (dominant + interacting); $x_3$: $\mu^* = 4.50, \sigma = 2.12$ (strong pure interaction); $x_2$: $\mu^* = 0.50, \sigma = 0$ (weak linear factor, candidate for fixing).

---

## 6. Self-checks

> [!question]- 1. Why does shrinking the finite-difference step size $h$ from $10^{-8}$ to $10^{-15}$ make a forward-difference derivative worse rather than better?
> > [!success]- Answer
> > In IEEE 754 double precision ($\epsilon_{\text{mach}} \approx 2.22 \times 10^{-16}$), subtracting $f(x + h) - f(x)$ at $h = 10^{-15}$ cancels nearly all significant digits (subtractive cancellation), leaving round-off noise of size $O(\epsilon_{\text{mach}})$ that is then amplified by $1/h \sim 10^{15}$ and ruins the derivative estimate.

> [!question]- 2. An aerodynamic shape optimization problem has $n = 200$ wing-surface design parameters and $m = 3$ scalar performance outputs (lift, drag, pitching moment). Should you compute the $3 \times 200$ Jacobian using forward-mode AD or reverse-mode AD?
> > [!success]- Answer
> > **Reverse-mode AD.** Forward mode requires $n = 200$ passes (one per column), whereas reverse mode requires only $m = 3$ backward sweeps (one per row) so reverse mode is roughly two orders of magnitude cheaper.

> [!question]- 3. Compute $(3 + 2\varepsilon)(4 - 5\varepsilon)$ using dual-number algebra ($\varepsilon^2 = 0$).
> > [!success]- Answer
> > $(3)(4) + [3(-5) + (2)(4)]\varepsilon + (2)(-5)\varepsilon^2 = 12 + (-15 + 8)\varepsilon + 0 = 12 - 7\varepsilon$.

> [!question]- 4. For $f(x_1, x_2) = x_1^2 x_2$, what does forward-mode AD return in one pass when seeded with $\dot{\mathbf{x}} = (1, 1)$ at $(x_1, x_2) = (2, 3)$?
> > [!success]- Answer
> > It returns the directional derivative (JVP) $\nabla f \cdot \dot{\mathbf{x}} = (2 x_1 x_2)(1) + (x_1^2)(1) = (12)(1) + (4)(1) = 16$, not a single partial derivative. To isolate $\partial f/\partial x_1$, seed $\dot{\mathbf{x}} = (1, 0)$.

> [!question]- 5. In a pipe system where $h_f \propto f L Q^2 D^{-5}$, diameter $D$ has elasticity $-5$ and friction factor $f$ has elasticity $+1$. If $D$ is known to $\pm 0.5\%$ and $f$ is known to $\pm 6\%$, which parameter dominates the RSS uncertainty in $h_f$?
> > [!success]- Answer
> > **Friction factor $f$.** Its weighted contribution is $|E_f| u_{\text{rel}, f} = (1)(6\%) = 6.0\%$, whereas diameter contributes $|E_D| u_{\text{rel}, D} = (5)(0.5\%) = 2.5\%$. Squaring them gives a variance ratio of $36 : 6.25$ (almost $6:1$ in favor of $f$).

> [!question]- 6. A Sobol sensitivity analysis yields $S_3 = 0.02$ and $S_{T3} = 0.41$ for parameter $X_3$. Can you safely fix $X_3$ at its nominal value to simplify the engineering equation?
> > [!success]- Answer
> > **No.** Although $X_3$ has a tiny first-order main effect ($2\%$), its total-effect index $S_{T3} = 0.41$ shows that $39\%$ of the output variance involves interactions between $X_3$ and other inputs. Only parameters with $S_{Ti} \approx 0$ can be fixed safely.

---

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Finite-difference vs. complex-step accuracy and step size
- **Spot it:** Questions asking for optimal $h^*$ in double precision, why FD fails at tiny $h$, or evaluating $\operatorname{Im}[f(x+ih)]/h$.
- **3-Minute Steps:**
  1. Recall $\epsilon_{\text{mach}} \approx 2.22 \times 10^{-16}$.
  2. For forward difference, $h^*_{\text{FD}} \approx \sqrt{\epsilon_{\text{mach}}} \approx 1.5 \times 10^{-8}$; for central difference, $h^*_{\text{CD}} \approx \epsilon_{\text{mach}}^{1/3} \approx 6.1 \times 10^{-6}$.
  3. For complex-step, substitute $z = x + ih$, expand to first order in $ih$, take the imaginary part, and divide by $h$.
- **Traps & conventions:** Never subtract $f(x)$ in complex-step; do not use `abs(z)` without keeping the real-part sign.
- **Sanity check:** Complex-step error scales as $O(h^2)$ with no cancellation floor, whereas FD and CD turn upward as $O(\epsilon_{\text{mach}}/h)$ for $h < h^*$.

### Pattern 2: Forward-mode AD via dual numbers
- **Spot it:** "Evaluate $f$ and $\partial f/\partial x_k$ in one pass" or dual-number expressions with $\varepsilon^2 = 0$.
- **3-Minute Steps:**
  1. Seed the target input $x_k \to x_k + 1\varepsilon$ and all other inputs $x_j \to x_j + 0\varepsilon$.
  2. Apply elementary rules sequentially and drop every $\varepsilon^2$ term immediately.
  3. Read the primal value from the real part and $\partial f/\partial x_k$ from the $\varepsilon$ coefficient.
- **Traps & conventions:** Do not drop $\varepsilon$ inside trigonometric or exponential arguments; use $g(a + b\varepsilon) = g(a) + g'(a)b\varepsilon$ with angles in radians.
- **Sanity check:** Check the final $\varepsilon$ coefficient against a quick symbolic partial derivative on simple cases.

### Pattern 3: Reverse-mode AD adjoint sweep
- **Spot it:** Computational graph / evaluation trace asking for all partial derivatives $\nabla f$ in one backward sweep, or comparing AD mode costs for $f:\mathbb{R}^n \to \mathbb{R}^m$.
- **3-Minute Steps:**
  1. Run the forward pass once and record every intermediate value $v_i$.
  2. Seed $\bar{v}_\ell = 1$ at the scalar output and walk strictly backward from $\ell$ down to the inputs.
  3. Whenever a node feeds multiple children (fan-out), **add** (`+=`) all incoming branch contributions $\bar{v}_j (\partial v_j / \partial v_i)$.
- **Traps & conventions:** Overwriting `=` instead of accumulating `+=` at fan-out nodes drops half the chain rule.
- **Sanity check:** Compare cost: forward takes $n$ passes; reverse takes $m$ passes. Pick reverse whenever $n > m$.

### Pattern 4: Relative elasticity and RSS uncertainty budget
- **Spot it:** Monomial or smooth engineering formula with percentage tolerances asking for worst-case bound, RSS standard uncertainty, or dominant uncertainty source.
- **3-Minute Steps:**
  1. Compute elasticities $E_i = (x_i/y)(\partial y/\partial x_i)$ (for monomials $C \prod x_i^{a_i}$, read $E_i = a_i$ directly).
  2. Worst-case relative bound: $\sum |E_i| u_{\text{rel}, i}$.
  3. RSS relative standard uncertainty: $\sqrt{\sum (E_i u_{\text{rel}, i})^2}$; variance share of input $i$ is $(E_i u_{\text{rel}, i})^2 / u_{\text{rel}, y}^2$.
- **Traps & conventions:** Never let a negative elasticity subtract from total uncertainty; always square (RSS) or take absolute value (worst-case).
- **Sanity check:** RSS must satisfy $\max_i(|E_i| u_{\text{rel}, i}) \le u_{\text{rel}, y} \le \sum |E_i| u_{\text{rel}, i}$, and variance shares must sum to $100\%$.

### Pattern 5: Implicit adjoints and Sobol global indices
- **Spot it:** Implicit residual $R(x, u) = 0$ with objective $f(x, u)$, or random-input model asking for $S_i$ and $S_{Ti}$.
- **3-Minute Steps:**
  1. For implicit adjoints, compute $\partial R/\partial u$ and $\partial f/\partial u$, solve $(\partial R/\partial u)^T \psi = -(\partial f/\partial u)^T$, and evaluate $df/dx = \partial f/\partial x + \psi^T (\partial R/\partial x)$.
  2. For analytical Sobol indices on independent zero-mean inputs, compute $V_i = \operatorname{Var}(E[Y|X_i])$, interaction variances $V_{ij}$, and total $\operatorname{Var}(Y)$.
  3. Set $S_i = V_i/\operatorname{Var}(Y)$ and $S_{Ti} = (V_i + \sum_{j \neq i} V_{ij} + \cdots)/\operatorname{Var}(Y)$.
- **Traps & conventions:** Forgetting the minus sign in $(\partial R/\partial u)^T \psi = -(\partial f/\partial u)^T$ flips the sign of every implicit sensitivity.
- **Sanity check:** Always verify $0 \le S_i \le S_{Ti} \le 1$, $\sum S_i \le 1$, and $\sum S_{Ti} \ge 1$.

---

## Appendix A. Formula sheet

**Finite differences and complex-step ($\epsilon_{\text{mach}} \approx 2.22 \times 10^{-16}$ in IEEE 754 double)**
- Forward difference: $f'_{\text{FD}}(x) = \dfrac{f(x+h)-f(x)}{h} + O(h)$; optimal step $h^*_{\text{FD}} \approx \sqrt{\epsilon_{\text{mach}}} \approx 1.5 \times 10^{-8}$.
- Central difference: $f'_{\text{CD}}(x) = \dfrac{f(x+h)-f(x-h)}{2h} + O(h^2)$; optimal step $h^*_{\text{CD}} \approx \epsilon_{\text{mach}}^{1/3} \approx 6.1 \times 10^{-6}$.
- Complex-step approximation: $f'(x) = \dfrac{\operatorname{Im}[f(x+ih)]}{h} + O(h^2)$ (zero subtractive cancellation).

**Forward-mode AD and dual numbers ($\varepsilon^2 = 0$)**
- Arithmetic: $(a+b\varepsilon)(c+d\varepsilon) = ac + (ad+bc)\varepsilon$; $\dfrac{a+b\varepsilon}{c+d\varepsilon} = \dfrac{a}{c} + \dfrac{bc-ad}{c^2}\varepsilon$; $g(a+b\varepsilon) = g(a) + g'(a)b\varepsilon$.
- Jacobian-vector product (JVP): $\dot{\mathbf{y}} = \mathbf{J}_{\mathbf{f}}(\mathbf{x})\dot{\mathbf{x}}$ ($n$ passes for full $m \times n$ Jacobian).

**Reverse-mode AD (adjoints)**
- Adjoint definition and accumulation: $\bar{v}_i = \dfrac{\partial y}{\partial v_i} = \displaystyle\sum_{j \in \text{children}(i)} \bar{v}_j \dfrac{\partial v_j}{\partial v_i}$, seeded with $\bar{y} = 1$.
- Vector-Jacobian product (VJP): $\bar{\mathbf{x}}^T = \bar{\mathbf{y}}^T \mathbf{J}_{\mathbf{f}}(\mathbf{x})$ ($m$ passes for full $m \times n$ Jacobian; $O(1)$ passes for scalar $m = 1$).

**Local sensitivity, uncertainty propagation, and implicit adjoints**
- Dimensionless elasticity: $E_i = \dfrac{x_i}{y}\dfrac{\partial y}{\partial x_i} = \dfrac{\partial \ln |y|}{\partial \ln |x_i|}$ (for $y = C \prod x_i^{a_i}$, $E_i = a_i$).
- Worst-case bound: $|dy|_{\max} = \sum \left|\dfrac{\partial y}{\partial x_i}\right||\Delta x_i|$; relative $\left|\dfrac{dy}{y}\right|_{\max} = \sum |E_i| u_{\text{rel}, i}$.
- RSS standard uncertainty (independent inputs): $u_y = \sqrt{\sum \left(\dfrac{\partial y}{\partial x_i} u_{x_i}\right)^2}$; relative $u_{\text{rel}, y} = \sqrt{\sum (E_i u_{\text{rel}, i})^2}$.
- Implicit adjoint for $R(\mathbf{x}, \mathbf{u}) = \mathbf{0}$: $\left(\dfrac{\partial \mathbf{R}}{\partial \mathbf{u}}\right)^T \boldsymbol{\psi} = -\left(\dfrac{\partial f}{\partial \mathbf{u}}\right)^T$, $\dfrac{df}{d\mathbf{x}} = \dfrac{\partial f}{\partial \mathbf{x}} + \boldsymbol{\psi}^T \dfrac{\partial \mathbf{R}}{\partial \mathbf{x}}$.

**Global sensitivity analysis (Morris & Sobol)**
- Morris elementary effect: $EE_i(\mathbf{x}) = \dfrac{f(\mathbf{x} + \Delta \mathbf{e}_i) - f(\mathbf{x})}{\Delta}$; $\mu_i^* = \dfrac{1}{r}\sum |EE_i^{(t)}|$; cost $r(k+1)$ runs.
- Sobol indices (independent inputs): $S_i = \dfrac{\operatorname{Var}_{X_i}(E_{\mathbf{X}_{\sim i}}[Y|X_i])}{\operatorname{Var}(Y)}$; $S_{Ti} = 1 - \dfrac{\operatorname{Var}_{\mathbf{X}_{\sim i}}(E_{X_i}[Y|\mathbf{X}_{\sim i}])}{\operatorname{Var}(Y)}$; interaction share $= S_{Ti} - S_i$.

---

## Appendix B. Board traps

1. **Equating automatic differentiation with numerical finite differences.** AD computes exact derivatives to machine precision with zero step size $h$ and zero truncation error.
2. **Choosing $h = 10^{-14}$ for finite differences.** Below $h^*_{\text{FD}} \approx 1.5 \times 10^{-8}$, subtractive cancellation destroys forward-difference accuracy; shrinking $h$ further increases the error.
3. **Using complex-step with non-analytic code operations.** Standard complex `abs(z)` or unadapted `if`/`max` comparisons break the Cauchy-Riemann condition and return wrong derivatives silently.
4. **Seeding $\dot{\mathbf{x}} = (1, 1, \dots, 1)$ in forward-mode AD expecting the gradient.** Seeding all ones returns the sum of partial derivatives ($\nabla f \cdot \mathbf{1}$) rather than the individual partial derivatives.
5. **Overwriting (`=`) instead of accumulating (`+=`) adjoints at fan-out nodes in reverse mode.** Every node that feeds multiple downstream operations must sum all incoming adjoint branches.
6. **Running forward-mode AD on a high-dimensional scalar optimization ($n = 1000, m = 1$).** Forward mode scales as $O(n)$; reverse mode computes the full gradient in $O(1)$ passes.
7. **Forgetting that reverse-mode AD requires memory for the forward primal tape.** Long transient simulations can exhaust RAM unless checkpointing is used.
8. **Comparing raw partial derivatives $\partial y/\partial x_i$ across variables with different units.** Always convert to dimensionless elasticities $E_i$ or sigma-normalized sensitivities $S_i^\sigma$ before ranking inputs.
9. **Letting negative elasticities reduce total uncertainty.** In both worst-case bounds and RSS uncertainty, negative sensitivities still widen output uncertainty (take $|E_i|$ or $E_i^2$).
10. **Confusing worst-case bounds with RSS standard uncertainty.** Worst-case sums linearly and is always $\ge$ RSS; RSS assumes statistically independent inputs and adds in quadrature.
11. **Dropping the minus sign in the implicit adjoint equation.** Because $\partial R/\partial x + (\partial R/\partial u)(du/dx) = 0$, the adjoint system is $(\partial R/\partial u)^T \psi = -(\partial f/\partial u)^T$.
12. **Treating a small Sobol main-effect index $S_i$ as proof that $X_i$ is unimportant.** Always check $S_{Ti}$; a parameter with $S_i \approx 0$ and large $S_{Ti}$ drives output variance through strong interactions.

---

## Appendix C. Source index

### References

| Source | Scope | Used in |
|---|---|---|
| Griewank, A., & Walther, A., *Evaluating Derivatives*, 2nd ed., SIAM (2008) | Evaluation traces, forward/reverse modes, cheap gradient principle, checkpointing | Sections 2.1, 2.3, 3.1-3.3; Example 6; Appendix A, B |
| Baydin, A. G., et al., *Automatic Differentiation in Machine Learning: a Survey*, JMLR 18(153) (2018) | Taxonomy of differentiation methods, dual numbers, forward/reverse trace tables | Sections 1, 2.1-2.3, 3.1-3.3; Examples 3, 4, 5; Appendix A |
| Martins, J. R. R. A., & Ning, A., *Engineering Design Optimization*, Cambridge (2021), Ch. 6 | Step-size dilemma, AD mode selection, direct vs. discrete adjoint implicit sensitivities | Sections 1.1, 3.3, 4.3; Examples 2, 8; Appendix A, B |
| Martins, J. R. R. A., Sturdza, P., & Alonso, J. J., *The Complex-Step Derivative Approximation*, ACM TOMS 29(3) (2003) | Complex-step derivation, benchmark function, non-analytic code caveats | Sections 1.1-1.2; Example 1; Figure 1; Appendix A, B |
| Saltelli, A., et al., *Global Sensitivity Analysis: The Primer*, Wiley (2008) | Local elasticities, sigma-normalized sensitivity, Morris elementary effects, Sobol $S_i$ and $S_{Ti}$ | Sections 4.1-4.2, 5.1-5.2; Examples 7, 9, 10; Figures 4, 5; Appendix A, B |

### Figures

| Filename (`.webp`) | Section | Description and data basis |
|---|---|---|
| `c1-ad-01-fd-vs-complex-step.webp` | Section 1.2 | Log-log relative error vs. step size $h$ for FD, CD, and complex-step on $f(x)=e^x/\sqrt{\sin^3 x + \cos^3 x}$ at $x=1.5$ (Example 1) |
| `c1-ad-02-forward-dag-trace.webp` | Section 2.3 | Forward-mode AD computational graph with primal values $v_i$, tangents $\dot{v}_i$, and edge partial derivatives for Example 3 |
| `c1-ad-03-reverse-adjoint-sweep.webp` | Section 3.2 | Two-panel figure: (a) single reverse-mode adjoint sweep for Example 5; (b) gradient-to-primal cost ratio vs. input count $n$ |
| `c1-ad-04-sensitivity-tornado-rss.webp` | Section 4.2 | Two-panel Darcy-Weisbach sensitivity chart: (a) dimensionless elasticities $E_i$; (b) RSS variance shares (Example 7) |
| `c1-ad-05-global-morris-sobol.webp` | Section 5.2 | Two-panel GSA chart: (a) Morris $(\mu^*, \sigma)$ screening plane (Example 10); (b) Sobol $S_i$ vs. $S_{Ti}$ bar chart (Example 9) |
