---
type: drill-set
generated: drill_to_md
drill: gmath-algebra-and-equations
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: General Mathematics
semester: 1st Year - 1st Semester
topic: "Algebra and Equations"
companion: "[[Algebra and Equations - Reviewer]]"
tags:
  - drill
---
# Algebra and Equations - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Algebra and Equations - Reviewer]].

## Formulas from memory

> [!question]- AE1F1. Relationship between $\text{GCF}(a, b)$ and $\text{LCM}(a, b)$ for two positive integers $a$ and $b$
> $$\text{GCF}(a, b) \cdot \text{LCM}(a, b) = ab$$

> [!question]- AE1F2. Absolute error $\varepsilon_a$, relative error $\varepsilon_r$, and percentage error for true value $x_{\text{true}}$ and approximate value $x_{\text{approx}}$
> $$\varepsilon_a = |x_{\text{true}} - x_{\text{approx}}|, \qquad \varepsilon_r = \frac{|x_{\text{true}} - x_{\text{approx}}|}{|x_{\text{true}}|}, \qquad \%\text{Error} = \varepsilon_r \times 100\%$$

> [!question]- AE1F3. Product, quotient, power, and change-of-base laws for logarithms ($b > 0, b \ne 1, x, y > 0$)
> $$\log_b(xy) = \log_b x + \log_b y, \qquad \log_b\left(\frac{x}{y}\right) = \log_b x - \log_b y, \qquad \log_b(x^k) = k\log_b x, \qquad \log_b x = \frac{\ln x}{\ln b}$$

> [!question]- AE1F4. Board-exam formula for the infinite power tower $x^{x^{x^{\dots}}} = k$
> $$x^k = k \implies x = k^{1/k}$$ Note: mathematically, real convergence requires $e^{-e} \le x \le e^{1/e}$ and $e^{-1} \le k \le e$, though board problems apply $x = k^{1/k}$ formally.

> [!question]- AE1F5. Sum and difference of cubes ($x^3 \pm y^3$) and Sophie Germain identity ($x^4 + 4y^4$)
> $$x^3 \pm y^3 = (x \pm y)(x^2 \mp xy + y^2)$$ $$x^4 + 4y^4 = (x^2 + 2xy + 2y^2)(x^2 - 2xy + 2y^2)$$

> [!question]- AE1F6. General $r$-th term $T_r$ and middle-term index (for even $n$) in the binomial expansion of $(A + B)^n$
> $$T_r = \binom{n}{r - 1} A^{n - r + 1} B^{r - 1} \quad (1 \le r \le n + 1)$$ For even $n$, the middle term is at $r = \frac{n}{2} + 1$.

> [!question]- AE1F7. Sum of coefficients and general sum of exponents in $(c_1 x^a + c_2 y^b)^n$
> $$\text{Sum of coefficients} = P(1), \qquad \text{Sum of exponents} = \frac{n(n + 1)}{2}(a + b)$$ Substitute $1$ for every variable to get $P(1)$; subtract $P(0)$ only if the constant term is excluded.

> [!question]- AE1F8. Quadratic formula, discriminant $\Delta$, and Vieta's sum and product of roots for $Ax^2 + Bx + C = 0$ ($A \ne 0$)
> $$x = \frac{-B \pm \sqrt{B^2 - 4AC}}{2A}, \qquad \Delta = B^2 - 4AC, \qquad x_1 + x_2 = -\frac{B}{A}, \qquad x_1 x_2 = \frac{C}{A}$$

> [!question]- AE1F9. Cardan's parameters $Q$, $R$, and discriminant $D$ for the monic cubic $x^3 + ax^2 + bx + c = 0$
> $$Q = \frac{3b - a^2}{9}, \qquad R = \frac{9ab - 27c - 2a^3}{54}, \qquad D = Q^3 + R^2$$

> [!question]- AE1F10. Three-set Inclusion-Exclusion formula for $n(A \cup B \cup C)$
> $$n(A \cup B \cup C) = n(A) + n(B) + n(C) - n(A \cap B) - n(B \cap C) - n(A \cap C) + n(A \cap B \cap C)$$

> [!question]- AE1F11. Unit-rate combined work equation and pairwise three-worker rate sum
> $$\sum \frac{1}{t_i} = \frac{1}{T}$$ For pairwise times $t_{AB}, t_{BC}, t_{CA}$: $$\frac{1}{T_{ABC}} = \frac{1}{2}\left(\frac{1}{t_{AB}} + \frac{1}{t_{BC}} + \frac{1}{t_{CA}}\right)$$

> [!question]- AE1F12. Total-quantity and solute conservation equations for a multi-stream mixture
> $$Q_{\text{mix}} = \sum Q_i, \qquad c_{\text{mix}} Q_{\text{mix}} = \sum c_i Q_i$$ with $c_i$ in consistent decimal form and $Q_i$ in volume or mass.

> [!question]- AE1F13. Clock-hand alignment equation for $x$ minutes after $H$:00 at separation $\Delta\theta^\circ$
> $$\left|x - \left(5H + \frac{x}{12}\right)\right| = \frac{\Delta\theta^\circ}{6^\circ}$$ Relative catch-up rate is $\frac{11}{12}$ minute space/min ($5.5^\circ$/min).

> [!question]- AE1F14. Average speed $v_{\text{avg}}$ over two equal-distance segments traveled at speeds $v_1$ and $v_2$, and standard pricing equation with profit and discount
> $$v_{\text{avg}} = \frac{2v_1 v_2}{v_1 + v_2} \quad \text{(harmonic mean)}$$ $$\text{Capital} + \text{Profit} = \text{Selling Price} - \text{Discount}$$


## Problems with fresh numbers

### AE1P1

A shaft diameter is measured as 20.27 cm against a reference gauge length of 20.25 cm.

> [!question]- Part 1. Find the absolute error $\varepsilon_a$ in cm.
> **Hint**
>
> $\varepsilon_a = |x_{\text{true}} - x_{\text{approx}}|$
>
> **Work**
>
> $\varepsilon_a = |20.25 - 20.27| = 0.02\text{ cm}$
>
> **Answer:** $ε_a = 0.02000$ cm

> [!question]- Part 2. Find the percentage error in %.
> **Hint**
>
> $\%\text{Error} = \frac{\varepsilon_a}{|x_{\text{true}}|} \times 100\%$
>
> **Work**
>
> $\%\text{Error} = \frac{ 0.02 }{ 20.25 } \times 100\% = 0.10\%$
>
> **Answer:** $%Error = 0.09877$ %

### AE1P2

Solve the logarithmic equation $\log_2 x + \log_2(x - 8) = 4$ over the real numbers, rejecting any extraneous root.

> [!question]- Part 1. Find the valid real solution $x$.
> **Hint**
>
> Combine to $\log_2[x(x - d)] = c$, solve $x^2 - dx - 2^c = 0$, and keep the root satisfying $x > d$.
>
> **Work**
>
> $x(x - 8) = 2^{ 4 } = 16$, so $x^2 - 8x - 16 = 0$. The positive root is $x = \frac{ 8 + \sqrt{ 128 } }{2} = 9.657$ (rejecting $x = -1.657 < 0$).
>
> **Answer:** $x = 9.657$

### AE1P3

When the polynomial $g(x) = x^4 + ax^3 + 8x^2 + bx + 9$ is divided by $(x - 2)$, the remainder is 18. When divided by $(x + 1)$, the remainder is 14.

> [!question]- Part 1. Find the coefficient $a$.
> **Hint**
>
> Apply the Remainder Theorem at $x = 2$ and $x = -1$ to get $4a + b$ and $a + b$, then subtract.
>
> **Work**
>
> $g(2) = 18 \implies 4a + b = -19.50$ and $g(-1) = 14 \implies a + b = 4.00$. Subtracting gives $3a = -19.50 - (4.00)$, so $a = -7.83$.
>
> **Answer:** $a = -7.833$

> [!question]- Part 2. Find the coefficient $b$.
> **Hint**
>
> Substitute $a$ back into $a + b = 1 + p + q - R_2$.
>
> **Work**
>
> $b = 4.00 - (-7.83) = 11.83$
>
> **Answer:** $b = 11.83$

### AE1P4

Consider the binomial expansion $\left(6x^{ 4 } - 4x^{-1.0}\right)^{ 12 }$.

> [!question]- Part 1. Find the sum of all numerical coefficients.
> **Hint**
>
> Substitute $x = 1$ into the binomial expression.
>
> **Work**
>
> $P(1) = (6 - 4)^{ 12 } = (2)^{ 12 } = 4,096$
>
> **Answer:** $Sum coeff = 4,096$

> [!question]- Part 2. Find the sum of the exponents of $x$ across all terms.
> **Hint**
>
> $S = \frac{n(n+1)}{2}(a + b_{\text{term}})$, keeping the negative sign on the second exponent.
>
> **Work**
>
> $S = \frac{ 12(12 + 1) }{2}(4 - 1.0) = 234.0$
>
> **Answer:** $Sum exp = 234.0$

### AE1P5

A quantity $z$ varies directly as $x$ and inversely as the square of $y$ ($z = kx/y^2$). Suppose $x$ increases by 20% and $y$ decreases by 5%.

> [!question]- Part 1. Find the percentage increase in $z$.
> **Hint**
>
> $\frac{z_2}{z_1} = \left(\frac{x_2}{x_1}\right)\left(\frac{y_1}{y_2}\right)^2$, then $\%\text{Change} = (z_2/z_1 - 1)\times 100\%$.
>
> **Work**
>
> $\frac{z_2}{z_1} = \frac{ 1.20 }{ (0.95)^2 } = 1.3296$, so $\%\text{Increase} = (1.3296 - 1)\times 100\% = 32.96\%$
>
> **Answer:** $%Change = 32.96$ %

### AE1P6

Workers $A$ and $B$ can finish a piece of work in 22 days, $B$ and $C$ in 40 days, and $C$ and $A$ in 24 days.

> [!question]- Part 1. In how many days can all three finish the work together?
> **Hint**
>
> Add the three pairwise rates and divide by $2$ to get $1/T_{ABC}$, then invert.
>
> **Work**
>
> $\frac{1}{T_{ABC}} = \frac{1}{2}\left(\frac{1}{ 22 } + \frac{1}{ 40 } + \frac{1}{ 24 }\right) = 0.05606\text{ job/day}$, so $T_{ABC} = 17.84\text{ days}$.
>
> **Answer:** $T_ABC = 17.84$ days

### AE1P7

A drum blends 10 L of 25% salt solution, 25 L of 40% salt solution, and 25 L of 5% salt solution.

> [!question]- Part 1. Find the percent salt concentration of the resulting mixture.
> **Hint**
>
> Conserve total volume $V_{\text{mix}} = \sum V_i$ and solute $\sum c_i V_i = c_{\text{mix}} V_{\text{mix}}$.
>
> **Work**
>
> $V_{\text{mix}} = 60\text{ L}$; solute $= 13.75\text{ L}$; $\%\text{Salt} = \frac{ 13.75 }{ 60 } \times 100\% = 22.92\%$
>
> **Answer:** $%Salt = 22.92$ %

### AE1P8

Consider a standard 12-hour analog clock starting at 6:00.

> [!question]- Part 1. How many minutes after 6:00 will the minute hand be ahead of the hour hand by 90$^\circ$?
> **Hint**
>
> Convert degrees to minute spaces ($\Delta = \text{deg}/6$) and solve $x - (5H + x/12) = \Delta$.
>
> **Work**
>
> $\Delta = 90/6 = 15.00\text{ spaces}$; $\frac{11}{12}x = 5(6) + 15.00 \implies x = 49.09\text{ min}$.
>
> **Answer:** $x = 49.09$ min


## Terms

> [!question]- AE1T1. Axiom (postulate), theorem, lemma, and corollary
> An axiom is an unproved starting statement accepted as true; a theorem is proved from axioms and prior theorems; a lemma is an auxiliary theorem supporting a larger proof; a corollary follows directly from a proved theorem.

> [!question]- AE1T2. Identity vs. conditional equation
> An identity holds for every variable value where both sides are defined (such as $(x + y)^2 = x^2 + 2xy + y^2$), whereas a conditional equation holds only for specific root values.

> [!question]- AE1T3. Prime number, composite number, and square-free integer
> A prime is an integer $> 1$ divisible only by $1$ and itself; a composite is an integer $> 1$ with another positive divisor ($1$ is neither); a square-free integer has no perfect-square divisor $> 1$.

> [!question]- AE1T4. Greatest Common Factor (GCF) vs. Least Common Multiple (LCM)
> GCF is the product of shared prime factors raised to their smallest exponents; LCM is the product of all prime factors present raised to their largest exponents.

> [!question]- AE1T5. Characteristic and mantissa of a common logarithm $\log_{10} x$
> Writing $x = M \times 10^c$ ($1 \le M < 10$, $c \in \mathbb{Z}$) gives $\log_{10} x = c + \log_{10} M$, where integer $c$ is the characteristic and $\log_{10} M \in [0, 1)$ is the mantissa.

> [!question]- AE1T6. Remainder Theorem and Factor Theorem
> Dividing polynomial $f(x)$ by $(ax - b)$ leaves remainder $R = f(b/a)$; $(x - r)$ is an exact factor of $f(x)$ if and only if $f(r) = 0$.

> [!question]- AE1T7. Homogeneous nonlinear system of equations
> A system where every variable term in both equations has the same total degree; substituting $y = vx$ eliminates $x^2$ (or $x^n$) and reduces the system to one equation in $v$.

> [!question]- AE1T8. Union ($A \cup B$), intersection ($A \cap B$), difference ($A - B$), and complement ($A^c$)
> Union contains elements in $A$ or $B$ (or both); intersection contains elements in both; difference $A - B$ contains elements in $A$ not in $B$; complement $A^c = U - A$ contains elements in $U$ not in $A$.

> [!question]- AE1T9. Extremes, means, and alternation in a proportion $a : b = c : d$
> In $\frac{a}{b} = \frac{c}{d}$, $a$ and $d$ are the extremes, $b$ and $c$ are the means ($ad = bc$), and alternation swaps the means to give $\frac{a}{c} = \frac{b}{d}$.

> [!question]- AE1T10. Diophantine equation
> An underdetermined system (fewer equations than unknowns) whose solutions are restricted to nonnegative or positive integers, solved by elimination, modular divisibility, and positivity bounds.


## Theory check

> [!question]- AE1C1. Why does $\sqrt{20 - x} = x$ reject $x = -5$ even though $20 - x = x^2$ admits both $4$ and $-5$?
> Squaring is not reversible because both $+5$ and $-5$ square to $25$. The radical $\sqrt{\cdot}$ denotes the principal (nonnegative) root, requiring $x \ge 0$; at $x = -5$, $\sqrt{25} = +5 \ne -5$.

> [!question]- AE1C2. What is the value of $\log_b(-N)$ ($N > 0$) in the real domain versus the complex domain?
> In the real domain $\mathbb{R}$, logarithms of nonpositive numbers are undefined; in the complex domain $\mathbb{C}$, $\ln(-N) = \ln N + i\pi$, which is a complex number.

> [!question]- AE1C3. When does the shortcut $S = n(n + 1)$ for the sum of exponents in a binomial expansion fail?
> It fails whenever the variables inside the binomial carry exponents other than $1$ (or when a term is a constant). Use the general formula $S = \frac{n(n+1)}{2}(a + b)$ instead.

> [!question]- AE1C4. What is the difference between evaluating $P(1)$ and $P(1) - P(0)$ for a binomial expansion like $(3x - 2)^5$?
> $P(1)$ gives the sum of all numerical coefficients including the constant term $P(0) = (-2)^5 = -32$; subtracting $P(0)$ gives only the sum of coefficients on terms containing $x$.

> [!question]- AE1C5. A parabola $y = Ax^2 + Bx + C$ with $A > 0$ has its vertex $(h, k)$ at $k > 0$. What are the sign of $\Delta$ and the nature of its roots?
> Because $A > 0$ and the minimum value $k > 0$, the parabola opens upward above the $x$-axis and never crosses it, so $\Delta = B^2 - 4AC < 0$ and the two roots are complex conjugates.

> [!question]- AE1C6. What does the Abel-Ruffini Theorem say about polynomial equations of degree $n \ge 5$?
> No general algebraic formula using only finite arithmetic operations and radicals exists to express the roots of a general polynomial equation of degree $5$ or higher in terms of its coefficients.

> [!question]- AE1C7. Why must a three-set Venn diagram be filled from the center intersection $A \cap B \cap C$ outward?
> Each pairwise count $n(A \cap B)$ already includes $n(A \cap B \cap C)$. Placing $n(A \cap B)$ directly into the outer two-set crescent double-counts the triple intersection.

> [!question]- AE1C8. Why does multiplying an inequality $a > b$ by a variable factor $(x - 2)$ require splitting into two cases?
> The sign of $(x - 2)$ depends on $x$: for $x > 2$ multiplication preserves the inequality direction, whereas for $x < 2$ it reverses the direction. Skipping the case split produces invalid solution intervals.
