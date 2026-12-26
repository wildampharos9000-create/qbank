---
type: drill-set
generated: drill_to_md
drill: de-higher-order-linear-odes
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Differential Equations
semester: 2nd Year - 1st Semester
topic: "Higher-Order Linear ODEs"
companion: "[[Higher-Order Linear ODEs - Reviewer]]"
tags:
  - drill
---
# Higher-Order Linear ODEs - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Higher-Order Linear ODEs - Reviewer]].

## Formulas from memory

> [!question]- HLOF1. Monic standard form of an $n$-th order linear ODE
> $$y^{(n)} + p_{n-1}(x)y^{(n-1)} + \dots + p_1(x)y' + p_0(x)y = g(x)$$ obtained by dividing $a_n(x)y^{(n)} + \dots + a_0(x)y = G(x)$ by $a_n(x) \neq 0$, so $p_k = a_k/a_n$ and $g = G/a_n$.

> [!question]- HLOF2. Second-order Wronskian $W(y_1, y_2)$ and Abel's identity for $W(x)$
> $$W(y_1, y_2) = y_1 y_2' - y_2 y_1', \qquad W(x) = W(x_0)\exp\!\left(-\int_{x_0}^{x} p_{n-1}(s)\,ds\right)$$ where $p_{n-1}(x)$ is taken from the monic form ($a_n = 1$).

> [!question]- HLOF3. Reduction-of-order formula for a second independent solution $y_2(x)$ of $y'' + p(x)y' + q(x)y = 0$
> $$y_2(x) = y_1(x)\int \frac{e^{-\int p(x)\,dx}}{[y_1(x)]^2}\,dx$$ given one known nontrivial solution $y_1(x)$, with $p(x)$ from the monic form.

> [!question]- HLOF4. Characteristic equation and the three root cases for $a y'' + b y' + c y = 0$
> Solve $a r^2 + b r + c = 0$ ($\Delta = b^2 - 4ac$): distinct real $r_1 \neq r_2 \implies C_1 e^{r_1 x} + C_2 e^{r_2 x}$; repeated real $r \implies (C_1 + C_2 x)e^{rx}$; complex $\alpha \pm \beta i \implies e^{\alpha x}(C_1\cos\beta x + C_2\sin\beta x)$.

> [!question]- HLOF5. Amplitude-phase conversion for $y(t) = e^{\alpha t}(A\cos\beta t + B\sin\beta t)$
> $$y(t) = R e^{\alpha t}\cos(\beta t - \delta), \qquad R = \sqrt{A^2 + B^2}, \qquad \cos\delta = \frac{A}{R}, \quad \sin\delta = \frac{B}{R}$$ Always check the signs of both $A$ and $B$ to place $\delta$ in the correct quadrant.

> [!question]- HLOF6. Higher-order homogeneous solution blocks for a real root $r$ (mult. $k$) and a complex pair $\alpha \pm \beta i$ (mult. $k$)
> Real root $r$ (mult. $k$): $$(C_1 + C_2 x + \dots + C_k x^{k-1})e^{rx}$$ Complex pair $\alpha \pm \beta i$ (mult. $k$): $$e^{\alpha x}\big[(C_1 + \dots + C_k x^{k-1})\cos\beta x + (D_1 + \dots + D_k x^{k-1})\sin\beta x\big]$$

> [!question]- HLOF7. Lowest-order constant-coefficient annihilator operators $A(D)$ for $x^m$, $x^m e^{\alpha x}$, and $x^m e^{\alpha x}\cos\beta x$ (or $\sin\beta x$)
> $$x^m \to D^{m+1}, \qquad x^m e^{\alpha x} \to (D - \alpha)^{m+1}, \qquad x^m e^{\alpha x}\{\cos\beta x, \sin\beta x\} \to \big[(D - \alpha)^2 + \beta^2\big]^{m+1}$$

> [!question]- HLOF8. Exponential shift theorem for constant-coefficient differential operators $f(D)$ and $1/f(D)$
> $$f(D)\big[e^{ax} V(x)\big] = e^{ax}\,f(D + a)\big[V(x)\big], \qquad \frac{1}{f(D)}\big[e^{ax} V(x)\big] = e^{ax}\,\frac{1}{f(D + a)}\,V(x)$$

> [!question]- HLOF9. Inverse operator $1/f(D)$ rules for $e^{ax}$ and $\sin(ax)$ (or $\cos(ax)$), including zero-denominator fallbacks
> $$\frac{1}{f(D)}e^{ax} = \frac{1}{f(a)}e^{ax} \;\; (f(a)\neq 0); \quad \text{if } f(D)=(D-a)^s h(D):\; \frac{x^s}{s!\,h(a)}e^{ax}$$ $$\frac{1}{f(D^2)}\sin(ax) = \frac{1}{f(-a^2)}\sin(ax) \;\; (f(-a^2)\neq 0); \quad \text{fallback: } x\frac{1}{f'(D)}\sin(ax)$$

> [!question]- HLOF10. Variation of Parameters formulas for second-order and $n$-th order monic linear ODEs
> For $n = 2$: $$u_1' = -\frac{y_2 g}{W}, \quad u_2' = \frac{y_1 g}{W}, \quad y_p = u_1 y_1 + u_2 y_2$$ For general $n$: $u_k' = W_k / W$ and $y_p = \sum_{k=1}^n u_k y_k$, where $W_k$ replaces column $k$ of $W$ with $[0, \dots, 0, g]^T$.

> [!question]- HLOF11. Second-order Cauchy-Euler indicial equation, $x = e^t$ derivative substitutions, and homogeneous root forms on $x > 0$
> For $a x^2 y'' + b x y' + c y = 0$: $$a r(r - 1) + b r + c = a r^2 + (b - a)r + c = 0$$ With $x = e^t$: $x y' = Y'$, $x^2 y'' = Y'' - Y'$. Roots give $C_1 x^{r_1} + C_2 x^{r_2}$ (distinct), $(C_1 + C_2\ln x)x^r$ (repeated), or $x^\alpha[C_1\cos(\beta\ln x) + C_2\sin(\beta\ln x)]$ (complex).

> [!question]- HLOF12. Reduction substitutions for nonlinear second-order ODEs missing $y$ vs. missing $x$
> Missing $y$ ($F(x, y', y'') = 0$): set $p = y'$ and $y'' = \dfrac{dp}{dx}$. Missing $x$ ($F(y, y', y'') = 0$): set $p = y'$ and $y'' = p\dfrac{dp}{dy}$.


## Problems with fresh numbers

### HLOP1

Two solutions $y_1(t)$ and $y_2(t)$ of $1t y'' + (-3)y' + 6t y = 0$ on $t > 0$ satisfy $W(2) = 6$.

> [!question]- Part 1. Find the normalized coefficient $k$ in the monic form $p(t) = k/t$.
> **Hint**
>
> Divide the ODE by the leading coefficient $a_2(t) = a t$.
>
> **Work**
>
> $p(t) = \frac{-3}{1t} = \frac{-3.000}{t} \implies k = -3.000$
>
> **Answer:** $k = -3.000$

> [!question]- Part 2. Use Abel's identity to find $W(5)$ without solving for $y_1$ or $y_2$.
> **Hint**
>
> $W(t) = W(t_0)\exp\left(-\int_{t_0}^{t} \frac{k}{s}\,ds\right) = W(t_0)(t/t_0)^{-k}$
>
> **Work**
>
> $W(5) = 6\left(\frac{5}{2}\right)^{-(-3.000)} = 93.750$
>
> **Answer:** $W(t1) = 93.750$

### HLOP2

Solve the homogeneous IVP $y'' + 7y' + 10y = 0$ with $y(0) = 6$ and $y'(0) = -22$, writing the solution as $y(t) = C_1 e^{r_1 t} + C_2 e^{r_2 t}$ where $r_1 > r_2$.

> [!question]- Part 1. Find the constants $C_1$ (for the larger root $r_1$) and $C_2$ (for the smaller root $r_2$).
> **Hint**
>
> Solve $r^2 + b r + c = 0$ for $r_1 > r_2$, then solve $C_1 + C_2 = y(0)$ and $r_1 C_1 + r_2 C_2 = y'(0)$.
>
> **Work**
>
> Roots $r_1 = -2, r_2 = -5$. $C_2 = \frac{-22 - (-2)(6)}{-5 - (-2)} = 3.333$, $C_1 = 6 - (3.333) = 2.667$.
>
> **Answer:** $C_1 = 2.667$; $C_2 = 3.333$

> [!question]- Part 2. Evaluate $y(1.0)$.
> **Hint**
>
> Substitute $t = 1.0$ into $y(t) = C_1 e^{r_1 t} + C_2 e^{r_2 t}$.
>
> **Work**
>
> $y(1.0) = (2.667)e^{(-2)(1.0)} + (3.333)e^{(-5)(1.0)} = 0.383$
>
> **Answer:** $y(t1) = 0.3834$

### HLOP3

Solve the IVP $y'' + 4y' + 13y = 0$ with $y(0) = 2$ and $y'(0) = 2$, and express the solution in both standard form $y(t) = e^{\alpha t}(A\cos\beta t + B\sin\beta t)$ and amplitude-phase form $y(t) = R e^{\alpha t}\cos(\beta t - \delta)$ ($\beta > 0$).

> [!question]- Part 1. Find the coefficients $A$ and $B$.
> **Hint**
>
> Characteristic roots are $r = -a \pm \beta i$; at $t = 0$, $y(0) = A$ and $y'(0) = -a A + \beta B$.
>
> **Work**
>
> $r = -2 \pm 3i$. $A = 2$, $B = \frac{2 + (2)(2)}{3} = 2.000$.
>
> **Answer:** $A = 2.000$; $B = 2.000$

> [!question]- Part 2. Find the amplitude $R$ and the Quadrant-I phase angle $\delta$ in radians.
> **Hint**
>
> $R = \sqrt{A^2 + B^2}$ and $\delta = \arctan(B/A)$ since $A > 0$ and $B > 0$.
>
> **Work**
>
> $R = \sqrt{(2.000)^2 + (2.000)^2} = 2.828$, $\delta = \arctan\left(\frac{2.000}{2.000}\right) = 0.7854\text{ rad}$.
>
> **Answer:** $R = 2.828$; $delta = 0.7854$ rad

### HLOP4

Use undetermined coefficients to find the particular solution $y_p(t) = A\cos(2t) + B\sin(2t)$ of $y'' + (2)y' + (3)y = 20\sin(2t)$.

> [!question]- Part 1. Find the cosine coefficient $A$.
> **Hint**
>
> Substitute $y_p$ into the ODE to get $(q - w^2)A + (p w)B = 0$ and $(-p w)A + (q - w^2)B = F$.
>
> **Work**
>
> $q - w^2 = -1$, $p w = 4$, $\Delta = (-1)^2 + (4)^2 = 17$. $A = \frac{-(4)(20)}{17} = -4.7059$.
>
> **Answer:** $A = -4.7059$

> [!question]- Part 2. Find the sine coefficient $B$.
> **Hint**
>
> $B = \dfrac{(q - w^2)F}{(q - w^2)^2 + (p w)^2}$
>
> **Work**
>
> $B = \frac{(-1)(20)}{17} = -1.1765$
>
> **Answer:** $B = -1.1765$

### HLOP5

Solve the nonhomogeneous IVP $2.0x'' + 20.0x' + 50.0x = 8$ with $x(0) = 3$ and $x'(0) = 2$, writing the complete solution as $x(t) = (C_1 + C_2 t)e^{-at} + x_p$.

> [!question]- Part 1. Find the constant particular solution $x_p$.
> **Hint**
>
> For constant forcing $K$, set $x_p = K/c$.
>
> **Work**
>
> $x_p = \frac{8}{50.0} = 0.1600$
>
> **Answer:** $x_p = 0.1600$

> [!question]- Part 2. Apply the initial conditions to the complete solution $x = x_c + x_p$ to find $C_1$ and $C_2$.
> **Hint**
>
> Repeated root is $r = -a$; use $x(0) = C_1 + x_p$ and $x'(0) = -a C_1 + C_2$.
>
> **Work**
>
> $r = -5$ (double). $C_1 = 3 - 0.1600 = 2.8400$, $C_2 = 2 + (5)(2.8400) = 16.2000$.
>
> **Answer:** $C_1 = 2.8400$; $C_2 = 16.2000$

> [!question]- Part 3. Evaluate $x(0.5)$.
> **Hint**
>
> Substitute $t = 0.5$ into $x(t) = (C_1 + C_2 t)e^{-at} + x_p$.
>
> **Work**
>
> $x(0.5) = [2.8400 + (16.2000)(0.5)]e^{-(5)(0.5)} + 0.1600 = 1.0580$
>
> **Answer:** $x(t1) = 1.0580$

### HLOP6

Use the inverse operator $1/f(D)$ resonant fallback to find the particular solution $y_p(x) = A x e^{5x}$ of $(D - 1)(D - 5)y = 9e^{5x}$.

> [!question]- Part 1. Find the coefficient $A$.
> **Hint**
>
> For multiplicity $s = 1$ at $a = r_2$, $y_p = K \dfrac{x^1}{1!\,h(r_2)}e^{r_2 x}$ where $h(D) = D - r_1$.
>
> **Work**
>
> $h(5) = 5 - 1 = 4$, so $A = \frac{9}{4} = 2.2500$.
>
> **Answer:** $A = 2.2500$

> [!question]- Part 2. Evaluate $y_p(0.4)$.
> **Hint**
>
> Substitute $x = 0.4$ into $y_p(x) = A x e^{r_2 x}$.
>
> **Work**
>
> $y_p(0.4) = (2.2500)(0.4)e^{(5)(0.4)} = 6.650$
>
> **Answer:** $y_p(x1) = 6.650$

### HLOP7

Use Variation of Parameters with $y_1 = \cos(2x)$ and $y_2 = \sin(2x)$ to find the particular solution $y_p(x)$ of $4y'' + 16y = 8\sec(2x)$ on $|2x| < \pi/2$ (drop integration constants).

> [!question]- Part 1. Find the Wronskian $W(y_1, y_2)$ and the constant derivative $u_2'(x)$ after normalizing to monic form.
> **Hint**
>
> Divide by $a$ so $g(x) = (K/a)\sec(wx)$, compute $W = y_1 y_2' - y_2 y_1' = w$, and use $u_2' = y_1 g / W$.
>
> **Work**
>
> $W = 2(\cos^2 2x + \sin^2 2x) = 2$. Monic $g(x) = \frac{8}{4}\sec(2x)$, so $u_2' = \frac{\cos(2x) \cdot (8/4)\sec(2x)}{2} = 1.0000$.
>
> **Answer:** $W = 2.000$; $u_2' = 1.0000$

> [!question]- Part 2. Evaluate $y_p(0.25)$ (with $x$ in radians).
> **Hint**
>
> $u_1 = \dfrac{K}{a w^2}\ln|\cos(wx)|$ and $u_2 = \dfrac{K}{a w}x$; assemble $y_p = u_1 y_1 + u_2 y_2$.
>
> **Work**
>
> $y_p(0.25) = \frac{8}{16}\cos(2\cdot 0.25)\ln|\cos(2\cdot 0.25)| + 1.0000(0.25)\sin(2\cdot 0.25) = 0.0626$
>
> **Answer:** $y_p(x1) = 0.06256$

### HLOP8

Consider the nonhomogeneous Cauchy-Euler equation $1t^2 y'' + 4t y' + 4y = 6t + 2\ln t$ on $t > 0$. Substitute $t = e^z$ to find a particular solution of the form $y_p(t) = A t + B\ln t + C$.

> [!question]- Part 1. Find the coefficient $(b - a)$ of $r$ in the indicial equation $a r^2 + (b - a)r + c = 0$.
> **Hint**
>
> Using $t^2 y'' = Y'' - Y'$ and $t y' = Y'$, the constant-coefficient ODE is $a Y'' + (b - a)Y' + c Y = K e^z + L z$.
>
> **Work**
>
> $b - a = 4 - 1 = 3$
>
> **Answer:** $b - a = 3.000$

> [!question]- Part 2. Find the coefficients $A$, $B$, and $C$ in $y_p(t) = A t + B\ln t + C$.
> **Hint**
>
> Substitute $Y_p(z) = A e^z + B z + C$ into $a Y'' + (b - a)Y' + c Y = K e^z + L z$ and match coefficients of $e^z$, $z$, and $1$.
>
> **Work**
>
> $(b+c)A = K \implies A = \frac{6}{4+4} = 0.7500$; $c B = L \implies B = \frac{2}{4} = 0.5000$; $(b-a)B + c C = 0 \implies C = \frac{-(3)(0.5000)}{4} = -0.3750$.
>
> **Answer:** $A = 0.7500$; $B = 0.5000$; $C = -0.3750$


## Terms

> [!question]- HLOT1. Monic standard form (and homogeneous vs. nonhomogeneous linear ODE)
> An $n$-th order linear ODE divided by its leading coefficient $a_n(x) \neq 0$: $y^{(n)} + p_{n-1}(x)y^{(n-1)} + \dots + p_0(x)y = g(x)$. It is homogeneous when $g(x) \equiv 0$ and nonhomogeneous otherwise.

> [!question]- HLOT2. Existence-uniqueness interval for a linear IVP
> The largest open interval containing $x_0$ on which every normalized coefficient $p_0(x), \dots, p_{n-1}(x)$ and $g(x)$ is continuous, guaranteeing a unique solution on that entire interval.

> [!question]- HLOT3. Principle of superposition (homogeneous and nonhomogeneous forms)
> Any linear combination $C_1 y_1 + \dots + C_k y_k$ of solutions to $L[y] = 0$ also solves $L[y] = 0$. For $L[y] = g_1 + g_2$, adding individual particular solutions gives $y_p = y_{p1} + y_{p2}$.

> [!question]- HLOT4. Linear independence and fundamental set of solutions
> Functions $y_1, \dots, y_n$ are linearly independent on $I$ if $c_1 y_1 + \dots + c_n y_n \equiv 0$ forces all $c_i = 0$. A set of $n$ linearly independent solutions of $L[y] = 0$ on $I$ forms a fundamental set that spans every homogeneous solution.

> [!question]- HLOT5. Wronskian determinant and Abel's identity
> The $n \times n$ determinant $W(y_1, \dots, y_n)$ built from the functions and their first $n-1$ derivatives. By Abel's identity, $W(x) = W(x_0)\exp(-\int_{x_0}^x p_{n-1}(s)\,ds)$, so $W(x)$ is either identically zero or never zero on $I$.

> [!question]- HLOT6. Reduction of order
> A method that replaces a constant multiplier with a function $y_2(x) = v(x)y_1(x)$ to find a second linearly independent solution of $y'' + p(x)y' + q(x)y = 0$ from one known solution $y_1(x)$.

> [!question]- HLOT7. Characteristic (auxiliary) equation
> The $n$-th degree polynomial $P(r) = a_n r^n + \dots + a_1 r + a_0 = 0$ obtained by substituting $y = e^{rx}$ into a constant-coefficient homogeneous ODE. Its $n$ roots (with multiplicity) completely determine $y_c(x)$.

> [!question]- HLOT8. Duplication (modification) rule in undetermined coefficients
> If a forcing term's root matches a characteristic root of $P(r) = 0$ with multiplicity $s$, multiply that entire trial block $y_{pi}(x)$ by $x^s$ so no trial term is annihilated by $L$.

> [!question]- HLOT9. Annihilator operator $A(D)$
> A constant-coefficient differential operator satisfying $A(D)[g(x)] = 0$. Applying $A(D)$ to $P(D)[y] = g(x)$ converts it into the homogeneous ODE $A(D)P(D)[y] = 0$, automatically generating the duplication-corrected form of $y_p$.

> [!question]- HLOT10. Cauchy-Euler (equidimensional) equation
> A variable-coefficient linear ODE $a_n x^n y^{(n)} + \dots + a_1 x y' + a_0 y = G(x)$ where each derivative $y^{(k)}$ is multiplied by $x^k$. Setting $y = x^r$ gives an algebraic indicial equation, and setting $x = e^t$ converts it to constant coefficients.


## Theory check

> [!question]- HLOC1. Why is checking $W(x_0) \neq 0$ at a single point $x_0 \in I$ enough to prove linear independence of solutions to $L[y] = 0$ on the entire interval $I$?
> By Abel's identity, $W(x) = W(x_0)\exp(-\int_{x_0}^x p_{n-1}(s)\,ds)$. Because the exponential factor is strictly positive everywhere on $I$, $W(x)$ is either never zero or identically zero on $I$.

> [!question]- HLOC2. Why does a repeated real root $r$ of $a r^2 + b r + c = 0$ give $(C_1 + C_2 x)e^{rx}$ instead of $C_1 e^{rx} + C_2 e^{rx}$?
> $C_1 e^{rx} + C_2 e^{rx} = (C_1 + C_2)e^{rx}$ collapses to one arbitrary constant because $W(e^{rx}, e^{rx}) \equiv 0$. Reduction of order with $p = -2r$ produces the second independent solution $y_2 = x e^{rx}$.

> [!question]- HLOC3. In $D^2(D^2 + 2D + 1)^3(D^2 + 3D + 2)y = 0$, what is the total multiplicity of $r = -1$, and how many arbitrary constants must $y_c$ contain?
> Factoring completely gives $r^2(r + 1)^7(r + 2) = 0$. You must pool identical roots across factors: $r = -1$ has multiplicity $6 + 1 = 7$ (terms $e^{-x}$ through $x^6 e^{-x}$), and $y_c$ has $2 + 7 + 1 = 10$ arbitrary constants.

> [!question]- HLOC4. Why is $(C_1 + C_2 x)e^{\alpha x}(C_3\cos\beta x + C_4\sin\beta x)$ wrong for a repeated complex pair $\alpha \pm \beta i$?
> Multiplying two pairs of constants creates nonlinear products of constants rather than a linear combination of four independent basis functions. The correct form is $e^{\alpha x}[(C_1 + C_2 x)\cos\beta x + (C_3 + C_4 x)\sin\beta x]$.

> [!question]- HLOC5. In a nonhomogeneous IVP, why does applying $y(x_0), y'(x_0)$ to $y_c$ before adding $y_p$ produce the wrong answer?
> The initial conditions belong to the full solution $y = y_c + y_p$, so $y(x_0) = y_c(x_0) + y_p(x_0)$. Solving for $C_k$ from $y_c$ alone ignores $y_p(x_0)$ and $y_p'(x_0)$ and fails unless both are zero.

> [!question]- HLOC6. Why does Undetermined Coefficients fail for forcing terms like $\sec x$, $\tan x$, $\ln x$, or $1/x$, and what method replaces it?
> Repeated differentiation of $\sec x, \tan x, \ln x$, or $1/x$ generates infinitely many linearly independent functions, so no finite-order constant-coefficient annihilator exists. Switch to Variation of Parameters.

> [!question]- HLOC7. In Variation of Parameters for $a_2(x)y'' + a_1(x)y' + a_0(x)y = G(x)$, what error occurs if you plug $G(x)$ directly into $u_1' = -y_2 g/W$ and $u_2' = y_1 g/W$?
> The Cramer system $u_1' y_1' + u_2' y_2' = g(x)$ requires monic form ($a_2 = 1$). Using $G(x)$ instead of $g(x) = G(x)/a_2(x)$ scales $y_p$ by the wrong factor $a_2(x)$.

> [!question]- HLOC8. Why does a missing-$x$ nonlinear ODE $F(y, y', y'') = 0$ use $y'' = p\,dp/dy$ instead of $dp/dx$, and what solution must you check before dividing by $p$?
> By the chain rule, $y'' = (dp/dy)(dy/dx) = p\,dp/dy$, which eliminates $x$ completely and yields a first-order ODE in $(y, p)$. Before dividing by $p$, check the singular factor $p = 0$, which gives constant solutions $y = C$.
