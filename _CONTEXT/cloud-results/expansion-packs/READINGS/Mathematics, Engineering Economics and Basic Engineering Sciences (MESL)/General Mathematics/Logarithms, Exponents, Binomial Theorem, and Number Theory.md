---
type: reading-pack
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: General Mathematics
semester: 1st Year - 1st Semester
topic: "Algebra & equations"
subtopic:
  - "Logarithms & exponents"
  - "Binomial expansion"
  - "Numbers & number theory"
  - "Approximation, errors & significant figures"
board-subject: MESL
status: unread
sources:
  - "Capote & Mandawe, Prime's Mechanical Engineering Mathematics, Ch. 1 (pp. 1-44)"
  - "DAY 1 - ALGEBRA 1 Lecture Problems & ALGEBRA 1 Take Home Problems"
  - "DAY 2 - ALGEBRA 2 Lecture Problems & ALGEBRA 2 Take Home Problems"
  - "LESSON-01 ALGEBRA (ME Review Slide Deck)"
  - "IBONG TIRIRIT (MATH 1)"
tags:
  - reading-pack
  - mesl
  - general-mathematics
  - logarithms
  - exponents
  - binomial-theorem
  - number-theory
needs:
  - "[[Algebra and Equations]]"
---

# Logarithms, Exponents, Binomial Theorem, and Number Theory

> [!abstract] Overview
> This pack develops the four algebraic engines that carry across almost every Mechanical Engineering board subject: exponents and radicals, logarithms and their inverse equations, binomial and multinomial expansions, and discrete number theory (divisibility, prime factorization, modular arithmetic, number bases, and significant figures). Rather than repeating the introductory rules from [[Algebra and Equations]], it builds the structural reasoning behind each family of identities, resolves the notation and convention splits that appear in Philippine review materials, and works fresh board-level problems verified numerically.

**Sources.** Capote & Mandawe, *Prime's Mechanical Engineering Mathematics*, Ch. 1 (pp. 1-44); ME Review Lecture and Take Home Sets (*DAY 1 - ALGEBRA 1*, *ALGEBRA 1 TAKE HOME*, *DAY 2 - ALGEBRA 2*, *ALGEBRA 2 TAKE HOME*); *LESSON-01 ALGEBRA* slide deck; and *IBONG TIRIRIT (MATH 1)*.

**How to read this pack.** Read Section 1 and Section 2 together as one inverse pair: every logarithmic identity is an exponent law read in reverse. In Section 3, focus on the index shift between term position ($k$) and binomial counter ($r = k - 1$), because almost every binomial exam error is an off-by-one mistake. Section 4 builds from prime factorization through modular cycles, which directly prepares you for [[Cryptography, Modular Number Theory, and Error-Correcting Codes (optional)]]. Work the seven folded self-checks in Section 5 before checking the solutions, then drill the timed patterns in the Board-Exam Solving Guide.

**Assumed background.** You should already be comfortable with real-number classification, linear and quadratic equations, basic factoring, and the introductory exponent and binomial rules covered in [[Algebra and Equations]] (see also [[General Mathematics Overview]] for where this pack sits in the MESL sequence).

---

## 1. Exponents and radicals

Exponentiation starts as repeated multiplication for positive integers, and every extension to zero, negative, and rational exponents is forced by a single requirement: the product rule $a^m \cdot a^n = a^{m+n}$ must continue to hold without exception. Once you accept that $a^m \cdot a^n = a^{m+n}$ governs all real exponents (for $a > 0$), then $a^0 = 1$, $a^{-n} = 1/a^n$, and $a^{p/q} = \sqrt[q]{a^p}$ stop being separate rules to memorize and become algebraic consequences of one law.

> [!info] Core Exponent and Radical Laws
> For real bases $a, b > 0$ and real exponents $m, n$ (and positive integers $q$ for radicals):
> $$a^m a^n = a^{m+n}, \qquad \frac{a^m}{a^n} = a^{m-n}, \qquad (a^m)^n = a^{mn}, \qquad (ab)^m = a^m b^m$$
> $$a^0 = 1 \quad (a \neq 0), \qquad a^{-n} = \frac{1}{a^n}, \qquad a^{p/q} = (\sqrt[q]{a})^p = \sqrt[q]{a^p}$$

> [!tip] Quick fact
> **Precedence in stacked powers and $0^0$.** Exponentiation is right-associative: $a^{b^c}$ means $a^{(b^c)}$, whereas $(a^b)^c = a^{bc}$. For $x = 2$, $2^{(2^3)} = 2^8 = 256$, while $(2^2)^3 = 4^3 = 64$. In calculus limits, $0^0$ is an indeterminate form (*ALGEBRA 1 TAKE HOME*, #75), though in discrete combinatorics and polynomial power series $0^0 = 1$ by convention so that $\sum_{k=0}^n c_k x^k$ evaluates cleanly at $x = 0$.

### 1.1 Equating bases and exponential systems

When unknowns sit inside exponents, you have two clean paths: rewrite every base as a power of one shared prime base (when the bases are commensurable, such as $8, 16, 4$ all being powers of $2$), or take a logarithm of both sides (Section 2). Rewriting to a shared prime base turns an exponential system directly into a linear system in the exponents.

> [!example] Example 1.1: Ratio from a Coupled Exponential System (*ALGEBRA 1 TAKE HOME*, #40)
> Given $9^x = 27^y$ and $8^y = 16^z$ with nonzero real $x, y, z$, find the ratio $x : y : z$ and the quotient $x / z$.
>
> Rewrite the first equation in base $3$:
> $$(3^2)^x = (3^3)^y \implies 3^{2x} = 3^{3y} \implies 2x = 3y$$
> Rewrite the second equation in base $2$:
> $$(2^3)^y = (2^4)^z \implies 2^{3y} = 2^{4z} \implies 3y = 4z$$
> Chain the two equalities together and set the common value equal to $12k$ (since $\mathrm{lcm}(2, 3, 4) = 12$):
> $$2x = 3y = 4z = 12k$$
> Solve for each variable in terms of $k$:
> $$x = 6k, \qquad y = 4k, \qquad z = 3k$$
> Form the ratio and quotient:
> $$x : y : z = 6 : 4 : 3, \qquad \frac{x}{z} = \frac{6k}{3k} = 2$$
>
> > [!success] Answer
> > $x : y : z = 6 : 4 : 3$ and $x / z = 2$.

> [!example] Example 1.2: Solving a Two-Variable Exponential System (*ALGEBRA 1 TAKE HOME*, #83)
> Solve for $x$ and $y$ given $8^x = 2^{y+2}$ and $16^{3x-y} = 4^y$.
>
> Express every term in base $2$:
> $$(2^3)^x = 2^{y+2} \implies 3x = y + 2$$
> $$(2^4)^{3x-y} = (2^2)^y \implies 4(3x - y) = 2y$$
> Simplify the second linear equation:
> $$12x - 4y = 2y \implies 12x = 6y \implies y = 2x$$
> Substitute $y = 2x$ into $3x = y + 2$:
> $$3x = 2x + 2 \implies x = 2$$
> Back-substitute to find $y$:
> $$y = 2(2) = 4$$
> Verify in the original equations: $8^2 = 64 = 2^{4+2}$, and $16^{6-4} = 16^2 = 256 = 4^4$.
>
> > [!success] Answer
> > $x = 2$ and $y = 4$.

### 1.2 Surds and fractional-power equations

A **surd** is an irrational root of a rational number, such as $\sqrt{3}$ or $\sqrt[3]{5}$ (*LESSON-01 ALGEBRA*, Slides 123-136). A **pure surd** has coefficient $1$ outside the radical ($\sqrt{12}$), while a **mixed surd** factors out its largest perfect $q$-th power ($2\sqrt{3}$). Two surds are **similar** (and can be combined by addition or subtraction) only after they are reduced to the same radicand and the same index. For binomial surds $a\sqrt{b} + c\sqrt{d}$, multiplying by the **conjugate** $a\sqrt{b} - c\sqrt{d}$ uses the difference of squares to clear radicals from a denominator.

> [!example] Example 1.3: Combining Radicals by Factoring Perfect Squares (*DAY 1 - ALGEBRA 1*, #18)
> Simplify $3\sqrt{3x^3} + x\sqrt{27x} - 2x\sqrt{48x}$ for $x \ge 0$.
>
> Pull every perfect square out of each radicand (using $\sqrt{x^2} = x$ for $x \ge 0$):
> $$3\sqrt{3x^3} = 3\sqrt{x^2 \cdot 3x} = 3x\sqrt{3x}$$
> $$x\sqrt{27x} = x\sqrt{9 \cdot 3x} = 3x\sqrt{3x}$$
> $$2x\sqrt{48x} = 2x\sqrt{16 \cdot 3x} = 8x\sqrt{3x}$$
> Combine the like radical terms:
> $$(3 + 3 - 8)x\sqrt{3x} = -2x\sqrt{3x}$$
>
> > [!success] Answer
> > $-2x\sqrt{3x}$.

Many board equations hide a standard quadratic inside fractional or negative exponents. Whenever one exponent is twice another (or its exact negative), substitute $u$ for the smaller-magnitude power and solve the resulting quadratic in $u$.

> [!example] Example 1.4: Quadratic Substitution in Fractional Powers (*ALGEBRA 1 TAKE HOME*, #58)
> Solve for all real values of $x$ satisfying $x^{2/3} + x^{-2/3} = \dfrac{17}{4}$.
>
> Let $u = x^{2/3}$. Since $x^{2/3} = (\sqrt[3]{x})^2 > 0$ for any nonzero real $x$, we have $u > 0$ and $x^{-2/3} = 1/u$:
> $$u + \frac{1}{u} = \frac{17}{4}$$
> Multiply both sides by $4u$:
> $$4u^2 - 17u + 4 = 0$$
> Factor the quadratic:
> $$(4u - 1)(u - 4) = 0 \implies u = 4 \quad \text{or} \quad u = \frac{1}{4}$$
> Return to $x^{2/3} = u$, remembering that squaring accepts both signs of $\sqrt[3]{x}$:
> $$x^{2/3} = 4 \implies x^{1/3} = \pm 2 \implies x = \pm 8$$
> $$x^{2/3} = \frac{1}{4} \implies x^{1/3} = \pm \frac{1}{2} \implies x = \pm \frac{1}{8}$$
>
> > [!success] Answer
> > $x \in \left\{-8, -\dfrac{1}{8}, \dfrac{1}{8}, 8\right\}$.

### 1.3 Infinite nested radicals and power towers

Self-similar infinite expressions reduce to finite algebraic equations when the tail matches the whole expression. However, you must check two separate conditions: sign validity (a principal square root is always nonnegative) and mathematical convergence.

> [!example] Example 1.5: Infinite Nested Radical (*DAY 1 - ALGEBRA 1*, #12)
> Solve for $x$ if $2x = \sqrt{2 - \sqrt{2 - \sqrt{2 - \cdots}}}$.
>
> Let $y = 2x$. Because the right-hand side is a principal square root, $y \ge 0$, and the expression under the outer radical repeats $y$:
> $$y = \sqrt{2 - y}$$
> Square both sides and collect terms:
> $$y^2 = 2 - y \implies y^2 + y - 2 = 0$$
> Factor:
> $$(y + 2)(y - 1) = 0 \implies y = 1 \quad \text{or} \quad y = -2$$
> Reject $y = -2$ because a principal square root cannot be negative. Substitute $y = 1$ back into $2x = y$:
> $$2x = 1 \implies x = \frac{1}{2}$$
>
> > [!success] Answer
> > $x = \dfrac{1}{2}$.

For an infinite power tower $x^{x^{x^{\cdots}}} = k$, self-substitution gives $x^k = k$, hence $x = k^{1/k}$. On Philippine board exams (*DAY 1 - ALGEBRA 1*, #13, where $k = 5$), the expected answer is $x = 5^{1/5} \approx 1.379730$. Mathematically, Euler proved that the infinite tower converges only for $e^{-e} \le x \le e^{1/e} \approx 1.444668$, which restricts the limit $k$ to $e^{-1} \le k \le e \approx 2.718282$.[^1] When $k = 5 > e$, the base $x = 5^{1/5} \approx 1.379730$ actually sits inside the convergence interval, so its true infinite tower converges to the *smaller* root of $x^k = k$ (approximately $1.564$, not $5$). Keep both facts straight: use $x = k^{1/k}$ when a board multiple-choice item asks for $x$, and remember Euler's bound $k \le e$ for strict analysis.

### 1.4 Imaginary products and cyclic powers of $i$

The radical product rule $\sqrt{a}\sqrt{b} = \sqrt{ab}$ holds for nonnegative real numbers, **not** for two negative radicands. Writing each negative radical in terms of $i = \sqrt{-1}$ first prevents the classic sign flip:
$$\sqrt{-7} \cdot \sqrt{-10} = (i\sqrt{7})(i\sqrt{10}) = i^2 \sqrt{70} = -\sqrt{70} \neq +\sqrt{70}$$
(*DAY 1 - ALGEBRA 1*, #1).

Powers of $i$ cycle with period $4$: $i^1 = i$, $i^2 = -1$, $i^3 = -i$, and $i^4 = 1$. Any four consecutive integer powers sum to zero ($i + (-1) + (-i) + 1 = 0$), so $\sum_{k=1}^{1000} i^k = 0$ immediately because $1000$ is divisible by $4$ (*ALGEBRA 1 TAKE HOME*, #55). For powers of $(1 + i)$, notice that $(1 + i)^2 = 1 + 2i + i^2 = 2i$, which reduces higher powers quickly:
$$(1 + i)^3 = (1 + i)^2 (1 + i) = 2i(1 + i) = -2 + 2i$$
$$(1 + i)^9 = \left((1 + i)^2\right)^4 (1 + i) = (2i)^4 (1 + i) = 16(1 + i) = 16 + 16i$$
(*DAY 1 - ALGEBRA 1*, #2 and #3).

---

## 2. Logarithms and exponential-logarithmic equations

A logarithm asks a single question: *what exponent on base $b$ produces the number $N$?* Formally, for base $b > 0$ with $b \neq 1$ and argument $N > 0$:
$$y = \log_b N \iff b^y = N$$

Because $y = b^x$ is strictly monotonic and maps all real numbers $\mathbb{R}$ onto the positive half-line $(0, \infty)$, its inverse $y = \log_b x$ maps $(0, \infty)$ onto $\mathbb{R}$. Geometrically, the two graphs are mirror reflections across the line $y = x$, which is why the horizontal asymptote $y = 0$ of $e^x$ becomes the vertical asymptote $x = 0$ of $\ln x$, and why $\log_b x$ is undefined for $x \le 0$ in the real numbers.

![[lebt-01-exponent-log-inverse.webp|480]]
*Figure 1. Graphs of $y = e^x$ and $y = \ln x$ reflected across the mirror line $y = x$, showing swapped anchor points $(0, 1) \leftrightarrow (1, 0)$ and $(1, e) \leftrightarrow (e, 1)$ along with the restricted domain $x \le 0$ for real logarithms.*

> [!info] Logarithmic Identities (for $b, c, M, N > 0$ and $b, c \neq 1$)
> $$\log_b(MN) = \log_b M + \log_b N, \qquad \log_b\left(\frac{M}{N}\right) = \log_b M - \log_b N, \qquad \log_b(M^k) = k \log_b M$$
> $$\log_b 1 = 0, \qquad \log_b b = 1, \qquad b^{\log_b N} = N, \qquad \log_b N = \frac{\log_c N}{\log_c b} = \frac{\ln N}{\ln b}$$

> [!tip] Quick fact
> **Briggsian vs. Napierian logarithms and Euler's number.** Common logarithms ($\log_{10} x$, often written $\log x$ in engineering texts) are called **Briggsian logarithms** after Henry Briggs. Natural logarithms ($\log_e x = \ln x$, base $e = \lim_{n \to \infty}(1 + 1/n)^n \approx 2.718282$) are traditionally called **Napierian logarithms** in Philippine board review decks (*LESSON-01 ALGEBRA*, Slides 22-24), though John Napier's original 1614 table was actually a scaled decreasing logarithm closely related to base $1/e$. Conversion between the two uses $\ln x = \ln(10) \cdot \log_{10} x \approx 2.302585 \log_{10} x$, and $\log_{10} x = \log_{10}(e) \cdot \ln x \approx 0.434294 \ln x$ (the modulus of common logarithms).

### 2.1 Characteristic and mantissa

Every real logarithm splits uniquely into an integer part called the **characteristic** ($C$) and a nonnegative fractional part called the **mantissa** ($M \in [0, 1)$):
$$\log_b N = C + M, \qquad C = \lfloor \log_b N \rfloor \in \mathbb{Z}, \qquad M = \log_b N - C \in [0, 1)$$

For positive logarithms ($N \ge 1$), the split is visual: $\ln 35 \approx 3.555348$ has characteristic $3$ and mantissa $0.555348$ (*DAY 1 - ALGEBRA 1*, #19). For negative logarithms ($0 < N < 1$), students frequently read the calculator display naively and get the characteristic wrong by $1$. Because the mantissa **must be nonnegative**, you must step *down* to the next lower integer (the floor) and measure forward to the logarithm.

![[lebt-02-char-mantissa-numberline.webp|480]]
*Figure 2. Number-line decomposition of $\log_{10}(0.0071) \approx -2.14874$: stepping down to the floor $-3$ yields the nonnegative mantissa $+0.85126$, whereas $-2 - 0.14874$ violates $M \in [0, 1)$.*

> [!example] Example 2.1: Characteristic and Mantissa of Negative Common and Natural Logs (*DAY 1 - ALGEBRA 1*, #20 and #21)
> Find the characteristic and mantissa of (a) $\log_{10}(0.0071)$ and (b) $\ln(0.00055)$.
>
> **(a) Common logarithm:**
> Compute the raw value:
> $$\log_{10}(0.0071) \approx -2.148742$$
> Take the floor for the characteristic:
> $$C = \lfloor -2.148742 \rfloor = -3$$
> Subtract $C$ to obtain the nonnegative mantissa:
> $$M = -2.148742 - (-3) = 0.851258$$
> (Notice that $0.0071 = 7.1 \times 10^{-3}$, so $\log_{10}(0.0071) = -3 + \log_{10}(7.1) = -3 + 0.851258$; for base $10$, the characteristic is always the power of $10$ in scientific notation.)
>
> **(b) Natural logarithm:**
> Compute the raw value:
> $$\ln(0.00055) \approx -7.505592$$
> Take the floor for the characteristic:
> $$C = \lfloor -7.505592 \rfloor = -8$$
> Subtract $C$ to obtain the nonnegative mantissa:
> $$M = -7.505592 - (-8) = 0.494408$$
>
> > [!success] Answer
> > (a) Characteristic $= -3$, mantissa $= 0.851258$. (b) Characteristic $= -8$, mantissa $= 0.494408$.

The inverse operation is the **antilog**: $\mathrm{antilog}_b(y) = b^y$ (*ALGEBRA 1 TAKE HOME*, #92). For base $10$, $\mathrm{antilog}(2.5) = 10^{2.5} \approx 316.2278$; for base $e$, $\mathrm{antilog}_e(y) = e^y$.

### 2.2 Algebraic log rewriting and tower grouping

Expressing one logarithm in terms of given prime-base logarithms is an exercise in prime factorization followed by the product, quotient, and power rules.

> [!example] Example 2.2: Expressing a Logarithm in Terms of Given Logs (*DAY 1 - ALGEBRA 1*, #25)
> If $\log 2 = x$ and $\log 3 = y$ (base $10$), express $\log(1.2)$ in terms of $x$ and $y$.
>
> Write $1.2$ as a reduced ratio of factors of $2$, $3$, and $10$:
> $$1.2 = \frac{12}{10} = \frac{2^2 \cdot 3}{10}$$
> Apply the quotient, product, and power rules:
> $$\log(1.2) = \log(2^2) + \log(3) - \log(10)$$
> Substitute $\log 2 = x$, $\log 3 = y$, and $\log 10 = 1$:
> $$\log(1.2) = 2x + y - 1$$
>
> > [!success] Answer
> > $\log(1.2) = 2x + y - 1$.

Watch parentheses closely when taking the logarithm of a power tower (*ALGEBRA 1 TAKE HOME*, #68 vs. #89):
$$\log\left((x^x)^x\right) = \log\left(x^{x^2}\right) = x^2 \log x$$
$$\log\left(x^{(x^x)}\right) = x^x \log x$$
Similarly, when changing bases between powers of the same prime, convert through the shared prime base first: if $\log_4 x = n$, then $x = 4^n = 2^{2n}$, so $8^n = (2^3)^n = (2^{2n})^{3/2} = x^{3/2}$ (*ALGEBRA 1 TAKE HOME*, #60).

### 2.3 Solving exponential and logarithmic equations

When bases cannot be rewritten as powers of a single integer, take $\ln$ (or $\log_{10}$) of both sides to pull the unknown exponents down to linear level.

> [!example] Example 2.3: Exponential Equation with Unequal Bases (*ALGEBRA 1 TAKE HOME*, #57)
> Solve $38.5^x = 6.5^{x-2}$ for $x$.
>
> Take the natural logarithm of both sides:
> $$x \ln(38.5) = (x - 2)\ln(6.5)$$
> Expand the right-hand side and group the $x$-terms on the left:
> $$x\bigl(\ln(38.5) - \ln(6.5)\bigr) = -2\ln(6.5)$$
> Solve for $x$:
> $$x = \frac{-2\ln(6.5)}{\ln(38.5) - \ln(6.5)} = \frac{-2(1.871802)}{3.650658 - 1.871802} = \frac{-3.743604}{1.778856} \approx -2.104501$$
>
> > [!success] Answer
> > $x \approx -2.1045$.

When the unknown appears in **both** the base and the exponent, taking a logarithm matching the base inside the exponent turns the equation into a quadratic in $\log x$.

> [!example] Example 2.4: Variable in Both Base and Exponent (*DAY 1 - ALGEBRA 1*, #23)
> Solve $x^{3\log_{10} x} = 100x$ for $x > 0$.
>
> Take $\log_{10}$ of both sides:
> $$(3\log_{10} x)(\log_{10} x) = \log_{10}(100) + \log_{10} x$$
> Let $u = \log_{10} x$ and use $\log_{10}(100) = 2$:
> $$3u^2 = 2 + u \implies 3u^2 - u - 2 = 0$$
> Factor:
> $$(3u + 2)(u - 1) = 0 \implies u = 1 \quad \text{or} \quad u = -\frac{2}{3}$$
> Convert back using $x = 10^u$:
> $$x = 10^1 = 10 \qquad \text{or} \qquad x = 10^{-2/3} \approx 0.215443$$
> Both values are positive, so both satisfy the domain of $\log_{10} x$.
>
> > [!success] Answer
> > $x = 10$ or $x = 10^{-2/3} \approx 0.2154$.

In logarithmic equations, combining two logs via $\log A + \log B = \log(AB)$ **expands** the domain (since $A < 0$ and $B < 0$ gives $AB > 0$ even though $\log A$ and $\log B$ are undefined). Always test every candidate root in the **original** equation before accepting it. Do not reject a negative $x$ automatically, however: a negative $x$ is valid whenever every original log argument evaluates to a strictly positive number.

> [!example] Example 2.5: Domain Filtering vs. Valid Negative Roots (*DAY 1 - ALGEBRA 1*, #24; *ALGEBRA 1 TAKE HOME*, #82)
> Solve (a) $\log(x^2 + 3x) + \log(5x) = 1 + \log(2x)$ and (b) $\log_3(x^2 - 8x) = 2$.
>
> **(a)** The original terms $\log(5x)$ and $\log(2x)$ require $x > 0$. Rewrite $1 = \log 10$ and combine logs on each side:
> $$\log\bigl(5x(x^2 + 3x)\bigr) = \log(20x)$$
> Equate arguments and divide by $5x$ (valid since $x > 0$):
> $$x^2 + 3x = 4 \implies x^2 + 3x - 4 = 0$$
> $$(x + 4)(x - 1) = 0 \implies x = 1 \quad \text{or} \quad x = -4$$
> Reject $x = -4$ because $\log(5x) = \log(-20)$ is undefined. Thus $x = 1$ is the only solution.
>
> **(b)** Rewrite $\log_3(x^2 - 8x) = 2$ in exponential form:
> $$x^2 - 8x = 3^2 = 9 \implies x^2 - 8x - 9 = 0$$
> $$(x - 9)(x + 1) = 0 \implies x = 9 \quad \text{or} \quad x = -1$$
> Test both in the original argument $x^2 - 8x$: at $x = 9$, $81 - 72 = 9 > 0$; at $x = -1$, $(-1)^2 - 8(-1) = 1 + 8 = 9 > 0$. Both roots are valid!
>
> > [!success] Answer
> > (a) $x = 1$ ($x = -4$ is extraneous). (b) $x = 9$ and $x = -1$ (both valid).

---

## 3. Binomial and multinomial expansions

Expanding $(x + y)^n$ is a counting problem. Writing $(x + y)(x + y)\cdots(x + y)$ ($n$ factors), each term in the product comes from choosing $y$ from $r$ of the factors and $x$ from the remaining $n - r$ factors. The number of ways to pick those $r$ factors out of $n$ is the binomial coefficient $\binom{n}{r} = \dfrac{n!}{r!(n-r)!}$ (using the factorial symbol $!$ introduced by Christian Kramp in 1808; *LESSON-01 ALGEBRA*, Slide 218).

> [!info] The Binomial Theorem and General Term
> For any nonnegative integer $n$:
> $$(x + y)^n = \sum_{r=0}^{n} \binom{n}{r} x^{n-r} y^r$$
> The expansion has $n + 1$ terms. The **$k$-th term** ($k = 1, 2, \dots, n+1$) corresponds to $r = k - 1$:
> $$T_{r+1} = \binom{n}{r} x^{n-r} y^r$$

![[lebt-03-pascal-binomial-terms.webp|480]]
*Figure 3. Pascal's Triangle rows $n = 0$ to $n = 6$, illustrating Pascal's additive recurrence $\binom{n}{r} = \binom{n-1}{r-1} + \binom{n-1}{r}$, row sums $2^n$, and the central symmetry of the middle term for even $n$.*

### 3.1 Specific and middle terms

For any binomial $(Ax^p + Bx^q)^n$, the $(r+1)$-th term has $x$-exponent $p(n - r) + qr$. Setting that exponent equal to the target power (or $0$ for the **constant term** / term free of $x$) solves immediately for $r$. If $r$ is not an integer in $\{0, 1, \dots, n\}$, no such term exists.

> [!example] Example 3.1: Term Free of $x$ (*DAY 2 - ALGEBRA 2* pattern)
> Find the constant term (term free of $x$) in the expansion of $\left(x^2 - \dfrac{1}{2x}\right)^9$.
>
> Write the general $(r+1)$-th term:
> $$T_{r+1} = \binom{9}{r} (x^2)^{9-r} \left(-\frac{1}{2x}\right)^r = \binom{9}{r} \left(-\frac{1}{2}\right)^r x^{18 - 3r}$$
> Set the exponent of $x$ equal to $0$:
> $$18 - 3r = 0 \implies r = 6 \quad (\text{the 7th term})$$
> Evaluate the coefficient at $r = 6$:
> $$T_7 = \binom{9}{6} \left(-\frac{1}{2}\right)^6 = 84 \cdot \frac{1}{64} = \frac{21}{16} = 1.3125$$
>
> > [!success] Answer
> > $\dfrac{21}{16}$ (or $1.3125$) at the 7th term ($r = 6$).

When $n$ is **even**, there are $n + 1$ (odd) terms, so there is a single **middle term** at $r = n/2$ (position $k = n/2 + 1$). When $n$ is **odd**, there are two middle terms at $r = (n - 1)/2$ and $r = (n + 1)/2$.

> [!example] Example 3.2: Middle Term with Exponentials (*ALGEBRA 2 TAKE HOME*)
> Find the middle term in the expansion of $(e^x + e^{-x})^8$.
>
> Since $n = 8$ is even, there are $9$ terms and one middle term at $r = 8/2 = 4$ (the 5th term):
> $$T_5 = \binom{8}{4} (e^x)^{8-4} (e^{-x})^4 = 70 \cdot e^{4x} e^{-4x} = 70$$
>
> > [!success] Answer
> > $70$.

### 3.2 Solving for an unknown exponent $n$ and the next-term rule

Board problems often give you a specific term (or a ratio between two adjacent terms) and ask you to recover the exponent $n$.

> [!example] Example 3.3: Recovering $n$ from a Given Term (*ALGEBRA 2 TAKE HOME*)
> If the 5th term of $\left(x^2 + \dfrac{1}{x}\right)^n$ is $210x^8$, find $n$.
>
> For the 5th term, $r = 5 - 1 = 4$:
> $$T_5 = \binom{n}{4} (x^2)^{n-4} \left(x^{-1}\right)^4 = \binom{n}{4} x^{2n - 12}$$
> Match the exponent of $x$ to $8$:
> $$2n - 12 = 8 \implies 2n = 20 \implies n = 10$$
> Verify the coefficient: $\binom{10}{4} = \dfrac{10 \times 9 \times 8 \times 7}{24} = 210$. This matches the given term.
>
> > [!success] Answer
> > $n = 10$.

> [!example] Example 3.4: Equal Adjacent Coefficients (*ALGEBRA 2 TAKE HOME*)
> In the expansion of $\left(2 + \dfrac{x}{3}\right)^n$, the coefficient of $x^7$ equals the coefficient of $x^8$. Find $n$.
>
> Write the coefficients of $x^7$ ($r = 7$) and $x^8$ ($r = 8$) and equate them:
> $$\binom{n}{7} 2^{n-7} \left(\frac{1}{3}\right)^7 = \binom{n}{8} 2^{n-8} \left(\frac{1}{3}\right)^8$$
> Divide both sides by $\binom{n}{7} 2^{n-8} (1/3)^8$ and use the identity $\dfrac{\binom{n}{8}}{\binom{n}{7}} = \dfrac{n - 7}{8}$:
> $$2 \cdot 3 = \frac{n - 7}{8}$$
> Solve for $n$:
> $$n - 7 = 48 \implies n = 55$$
>
> > [!success] Answer
> > $n = 55$.

For pure $(x + y)^n$ expansions, adjacent coefficients satisfy a fast recurrence (**next-term rule**): if the current term is $C \cdot x^a y^b$, then the very next term ($x^{a-1} y^{b+1}$) has coefficient $C_{\text{next}} = \dfrac{C \cdot a}{b + 1}$. For instance, given $495x^8 y^4$ in $(x + y)^{12}$, the next term has coefficient $495 \times 8 / (4 + 1) = 792$ and yields $792x^7 y^5$ (*DAY 2 - ALGEBRA 2*).

### 3.3 Sum of coefficients and sum of exponents

> [!warning] Philippine Board Convention Split: Sum of Coefficients with a Constant Term
> Suppose you expand a polynomial $P(x) = (ax + c)^n$ that includes a **nonzero constant term** $c$.
> - **Standard algebraic convention** (used in Capote & Mandawe and [[Algebra and Equations]]): the sum of *all* coefficients (constant term included) is $P(1) = (a + c)^n$.
> - **Philippine review-center convention** (used in *DAY 2 - ALGEBRA 2*, #3A and #3B; *ALGEBRA 2 TAKE HOME*, #93): the question "sum of coefficients" often means the sum of the coefficients of the **variable terms only**, subtracting the constant term $P(0) = c^n$:
> $$\text{Sum}_{\text{var}} = P(1) - P(0) = (a + c)^n - c^n$$
> Always compute $P(1)$ first. If $P(1)$ is not among the choices (or if the problem explicitly says "numerical coefficients of terms containing $x$"), subtract $P(0)$.[^2]

> [!example] Example 3.5: Comparing Both Sum-of-Coefficients Conventions (*DAY 2 - ALGEBRA 2*, #3A and #3B)
> Compute both the total sum of coefficients $P(1)$ and the variable-only sum $P(1) - P(0)$ for (a) $(x + 2)^6$ and (b) $(2x - 1)^{20}$.
>
> **(a) For $P(x) = (x + 2)^6$:**
> $$P(1) = (1 + 2)^6 = 3^6 = 729$$
> $$P(0) = 2^6 = 64$$
> $$\text{Sum}_{\text{var}} = 729 - 64 = 665$$
>
> **(b) For $P(x) = (2x - 1)^{20}$:**
> $$P(1) = (2(1) - 1)^{20} = 1^{20} = 1$$
> $$P(0) = (-1)^{20} = 1$$
> $$\text{Sum}_{\text{var}} = 1 - 1 = 0$$
>
> > [!success] Answer
> > (a) Total $= 729$; variable-only $= 665$ (the keyed choice in *DAY 2 - ALGEBRA 2*, #3A). (b) Total $= 1$; variable-only $= 0$ (the keyed choice in *DAY 2 - ALGEBRA 2*, #3B).

For the **sum of all exponents** in $(c_1 x^a + c_2 y^b)^n$ (where $x$ and $y$ are distinct variables), the $(r+1)$-th term has exponent sum $a(n - r) + br$. Summing over $r = 0, 1, \dots, n$ yields the arithmetic series:
$$S_{\text{exp}} = (a + b) \frac{n(n + 1)}{2}$$
In $(3x^3 + 2y^4)^{12}$, $a = 3$, $b = 4$, $n = 12$, so $S_{\text{exp}} = (3 + 4) \cdot \dfrac{12(13)}{2} = 7 \times 78 = 546$ (*ALGEBRA 2 TAKE HOME*). Notice that the numerical coefficients $3$ and $2$ do not affect the sum of exponents at all.

### 3.4 Multinomial expansion

When a power has $m$ terms instead of two, $(t_1 + t_2 + \cdots + t_m)^n$, the coefficient of $t_1^{k_1} t_2^{k_2} \cdots t_m^{k_m}$ (with $k_1 + k_2 + \cdots + k_m = n$) is the multinomial coefficient $\dfrac{n!}{k_1! \, k_2! \cdots k_m!}$. The total number of distinct terms in the expansion (when the $t_i$ are independent variables) is given by stars-and-bars: $\binom{n + m - 1}{m - 1}$.

> [!example] Example 3.6: Trinomial Term and Term Count (*DAY 2 - ALGEBRA 2* / *ALGEBRA 2 TAKE HOME*)
> In the expansion of $(2x + 3y - z)^5$, find (a) the coefficient of $x^2 y^2 z$ and (b) the total number of distinct terms.
>
> **(a)** Here $n = 5$ with $k_1 = 2$, $k_2 = 2$, $k_3 = 1$ (check: $2 + 2 + 1 = 5$):
> $$\text{Term} = \frac{5!}{2!\,2!\,1!} (2x)^2 (3y)^2 (-z)^1 = 30 \cdot (4x^2)(9y^2)(-z) = -1080 x^2 y^2 z$$
>
> **(b)** With $m = 3$ terms and $n = 5$:
> $$\text{Number of distinct terms} = \binom{5 + 3 - 1}{3 - 1} = \binom{7}{2} = 21$$
>
> > [!success] Answer
> > (a) Coefficient $= -1080$. (b) $21$ distinct terms.

---

## 4. Number theory and modular arithmetic

Number theory studies the multiplicative structure of the integers $\mathbb{Z}$. Its foundation is the **Fundamental Theorem of Arithmetic** (*LESSON-01 ALGEBRA*, Slide 93): every integer $n > 1$ factors uniquely into a product of prime powers $n = p_1^{e_1} p_2^{e_2} \cdots p_k^{e_k}$ up to the order of factors. That single theorem explains why $1$ is excluded from the primes (if $1$ were prime, $6 = 2 \cdot 3 = 1 \cdot 2 \cdot 3$ would break unique factorization), and it turns GCF, LCM, divisor counting, and modular congruences into mechanical prime-exponent operations.

### 4.1 Repeating decimals and named integer classes

Any repeating decimal is a rational number whose exact fraction comes from shifting the decimal by one full repeating period $L$ (multiplying by $10^L$) and subtracting. For $N = 0.099099099\dots$ (*DAY 1 - ALGEBRA 1*, #4), the period has length $L = 3$:
$$1000N - N = 99 \implies 999N = 99 \implies N = \frac{99}{999} = \frac{11}{111}$$

To test whether a positive integer $n > 1$ is **prime**, you only need to test divisibility by primes $p \le \sqrt{n}$, because any composite number $n = ab$ must have at least one factor $\le \sqrt{n}$.

> [!example] Example 4.1: Primality Screening (*DAY 1 - ALGEBRA 1*, #6)
> Which of the following is a prime number: $313$, $377$, $357$, or $333$?
>
> Eliminate quick multiples first:
> - $333$: digit sum $3 + 3 + 3 = 9$ (divisible by $9$: $333 = 9 \times 37$).
> - $357$: digit sum $3 + 5 + 7 = 15$ (divisible by $3$: $357 = 3 \times 7 \times 17$).
> - $377$: test primes up to $\sqrt{377} \approx 19.4$: $377 = 13 \times 29$ (composite).
> - $313$: test primes up to $\sqrt{313} \approx 17.7$, namely $2, 3, 5, 7, 11, 13, 17$. None divides $313$.
>
> > [!success] Answer
> > $313$ is prime.

ME board theory questions frequently test named integer classifications from classical number theory (*LESSON-01 ALGEBRA*, Slides 71-98, 241; *DAY 1 - ALGEBRA 1*, #7-#8; *ALGEBRA 1 TAKE HOME*, #39):

| Term | Exact Definition | Benchmark Examples |
| :--- | :--- | :--- |
| **Coprime (relatively prime)** | $\gcd(a, b) = 1$ (no shared prime factor) | $(8, 15)$, $(20, 21)$ |
| **Square-free** | Not divisible by $p^2$ for any prime $p$ | $30 = 2 \cdot 3 \cdot 5$ (yes); $12 = 2^2 \cdot 3$ (no) |
| **Perfect number** | Sum of proper divisors $s(n) = n$ | $6 = 1+2+3$; $28 = 1+2+4+7+14$; $496$ |
| **Deficient number** | Sum of proper divisors $s(n) < n$ | $25$: $1 + 5 = 6 < 25$ (*DAY 1*, #8) |
| **Abundant number** | Sum of proper divisors $s(n) > n$ | $12$: $1 + 2 + 3 + 4 + 6 = 16 > 12$ |
| **Amicable (friendly) pair** | $s(a) = b$ and $s(b) = a$ ($a \neq b$) | $(220, 284)$ |
| **Twin primes** | Prime pair $(p, p+2)$ | $(3, 5)$, $(11, 13)$, $(17, 19)$ |
| **Mersenne prime** | Prime of the form $2^p - 1$ ($p$ prime) | $3, 7, 31, 127$ |
| **Fermat number** | $F_n = 2^{2^n} + 1$ ($n \ge 0$)[^3] | $F_0 = 3, F_1 = 5, F_2 = 17, F_3 = 257, F_4 = 65537$ |
| **Happy number** | Repeatedly summing squares of digits reaches $1$ | $91 \to 82 \to 68 \to 100 \to 1$ (*DAY 1*, #7) |

> [!tip] Quick fact
> **Classical conjectures and theorems in board trivia.** Every even perfect number has the Euclid-Euler form $2^{p-1}(2^p - 1)$ where $2^p - 1$ is a Mersenne prime; whether any *odd* perfect number exists remains an open problem.[^4] **Goldbach's conjecture** states that every even integer greater than $2$ is the sum of two primes; **Fermat's Last Theorem** (proved by Andrew Wiles in 1994) states that $x^n + y^n = z^n$ has no positive integer solutions for $n > 2$; **Dirichlet's theorem** guarantees infinitely many primes in $an + b$ when $\gcd(a, b) = 1$; and **Vinogradov's theorem** states that every sufficiently large odd integer is the sum of three primes (*LESSON-01 ALGEBRA*, Slides 80-98, 242).

### 4.2 GCF and LCM from prime exponents

Write two positive integers over the union of their prime bases (allowing exponent $0$ when a prime is absent): $A = \prod p_i^{a_i}$ and $B = \prod p_i^{b_i}$. Then:
$$\mathrm{GCF}(A, B) = \prod p_i^{\min(a_i, b_i)}, \qquad \mathrm{LCM}(A, B) = \prod p_i^{\max(a_i, b_i)}$$
Because $\min(a_i, b_i) + \max(a_i, b_i) = a_i + b_i$ for every prime, **for two positive integers** the product identity $\mathrm{GCF}(A, B) \cdot \mathrm{LCM}(A, B) = A \cdot B$ always holds (note that this two-number product identity does **not** extend directly to three numbers).

![[lebt-04-number-classification-divisors.webp|480]]
*Figure 4. Prime-factor Venn diagram for $150 = 2^1 \cdot 3^1 \cdot 5^2$ and $225 = 3^2 \cdot 5^2$: the intersection gives $\mathrm{GCF} = 3 \cdot 5^2 = 75$, while the union gives $\mathrm{LCM} = 2 \cdot 3^2 \cdot 5^2 = 450$.*

The total number of positive divisors of $n = p_1^{e_1} p_2^{e_2} \cdots p_k^{e_k}$ is $\tau(n) = (e_1 + 1)(e_2 + 1) \cdots (e_k + 1)$, because for each prime $p_i$ you have $e_i + 1$ exponent choices ($0, 1, \dots, e_i$). For example, $360 = 2^3 \cdot 3^2 \cdot 5^1$ has $\tau(360) = (3 + 1)(2 + 1)(1 + 1) = 24$ positive divisors.

> [!example] Example 4.2: Multi-Number LCM and Word-Problem Selection (*DAY 1 - ALGEBRA 1*, #10; *ALGEBRA 1 TAKE HOME*, #63 and #72)
> Compute:
> (a) $\mathrm{LCM}(20, 21, 22)$,
> (b) the minimum distance three walkers with step lengths $75\ \text{cm}$, $80\ \text{cm}$, and $90\ \text{cm}$ must cover so each completes an exact number of steps, and
> (c) the smallest positive integer divisible by every integer from $1$ through $15$.
>
> **(a)** Factor each number: $20 = 2^2 \cdot 5$, $21 = 3 \cdot 7$, $22 = 2 \cdot 11$. Take the highest power of every prime:
> $$\mathrm{LCM}(20, 21, 22) = 2^2 \cdot 3 \cdot 5 \cdot 7 \cdot 11 = 4620$$
>
> **(b)** Equal total distance means a common multiple of the step lengths: $75 = 3 \cdot 5^2$, $80 = 2^4 \cdot 5$, $90 = 2 \cdot 3^2 \cdot 5$:
> $$\mathrm{LCM}(75, 80, 90) = 2^4 \cdot 3^2 \cdot 5^2 = 16 \times 9 \times 25 = 3600\ \text{cm} = 36\ \text{m}$$
>
> **(c)** Take the highest prime power $\le 15$ for each prime $p \le 15$ ($2^3 = 8$, $3^2 = 9$, $5$, $7$, $11$, $13$):
> $$\mathrm{LCM}(1, 2, \dots, 15) = 8 \times 9 \times 5 \times 7 \times 11 \times 13 = 360{,}360$$
>
> > [!success] Answer
> > (a) $4620$. (b) $3600\ \text{cm}$ ($36\ \text{m}$). (c) $360{,}360$.

Word problems split cleanly between GCF and LCM: if you are **cutting, partitioning, or measuring** into the largest identical pieces or containers (such as finding the largest vessel that measures $825\ \text{L}$ and $675\ \text{L}$ an exact number of times, giving $\mathrm{GCF}(825, 675) = 75\ \text{L}$; *ALGEBRA 1 TAKE HOME*, #74), use **GCF**. If you are **synchronizing cycles** (walkers, gears, flashing bulbs at $10\ \text{s}, 15\ \text{s}, 20\ \text{s}$ where $\mathrm{LCM} = 60\ \text{s}$[^5]), use **LCM**.

### 4.3 Modular arithmetic and power cycles

Two integers $a$ and $b$ are **congruent modulo $m$** ($m \ge 1$), written $a \equiv b \pmod{m}$, if $m$ divides $a - b$ (equivalently, $a$ and $b$ leave the same remainder on division by $m$). Congruence respects addition, subtraction, and multiplication: if $a \equiv b \pmod{m}$, then $a^k \equiv b^k \pmod{m}$ for every integer $k \ge 1$.

Because there are only $m$ possible remainders $\{0, 1, \dots, m - 1\}$, the sequence of powers $a^1, a^2, a^3, \dots \pmod{m}$ must eventually repeat in a finite cycle. When the modulus is a prime $p$ and $p \nmid a$, **Fermat's Little Theorem** guarantees that the cycle closes at (or divides) $p - 1$:
$$a^{p-1} \equiv 1 \pmod{p}$$
This theorem is the core mechanism behind modular exponentiation in [[Cryptography, Modular Number Theory, and Error-Correcting Codes (optional)]].

![[lebt-05-modular-clock-cycles.webp|480]]
*Figure 5. Modular power cycles on residue clocks: $7^k \bmod 10$ repeats with period $4$ ($7 \to 9 \to 3 \to 1$), and $3^k \bmod 7$ repeats with period $6 = 7 - 1$ by Fermat's Little Theorem.*

> [!example] Example 4.3: Last Digit and Large-Power Remainder via Modular Cycles
> Find (a) the units (last) digit of $7^{2026}$ and (b) the remainder when $3^{100}$ is divided by $7$.
>
> **(a) Units digit = remainder modulo $10$:**
> Compute powers of $7 \pmod{10}$: $7^1 \equiv 7$, $7^2 \equiv 9$, $7^3 \equiv 3$, $7^4 \equiv 1$. The period is $4$.
> Divide the exponent by $4$:
> $$2026 = 4(506) + 2$$
> Reduce the exponent modulo $4$:
> $$7^{2026} = (7^4)^{506} \cdot 7^2 \equiv 1^{506} \cdot 9 = 9 \pmod{10}$$
>
> **(b) Remainder modulo $7$:**
> Since $7$ is prime and $7 \nmid 3$, Fermat's Little Theorem gives $3^6 \equiv 1 \pmod{7}$.
> Divide the exponent by $6$:
> $$100 = 6(16) + 4$$
> Reduce modulo $7$:
> $$3^{100} = (3^6)^{16} \cdot 3^4 \equiv 1^{16} \cdot 81 \equiv 4 \pmod{7}$$
> (Since $81 = 7 \times 11 + 4$.)
>
> > [!success] Answer
> > (a) Last digit is $9$. (b) Remainder is $4$.

### 4.4 Number bases and significant figures

In positional base $b$, each digit $d_k \in \{0, 1, \dots, b - 1\}$ carries place value $b^k$:
$$(d_m \cdots d_1 d_0 . d_{-1} d_{-2}\cdots)_b = \sum_{k} d_k b^k$$
Common named bases tested on board exams are **binary / dyadic** (base $2$; *LESSON-01 ALGEBRA*, Slide 4), **octal** (base $8$), **decimal** (base $10$), **duodecimal** (base $12$, digits $0$ to $9, A=10, B=11$; *IBONG TIRIRIT (MATH 1)*, p. 16 #109), and **hexadecimal** (base $16$, digits $0$ to $9, A=10$ through $F=15$).

- **Base $b \to$ Base $10$:** expand by powers of $b$. For example, $101101.101_2 = 2^5 + 2^3 + 2^2 + 2^0 + 2^{-1} + 2^{-3} = 32 + 8 + 4 + 1 + 0.5 + 0.125 = 45.625_{10}$.
- **Base $10$ integer $\to$ Base $b$:** divide repeatedly by $b$ and read the remainders from **bottom to top**. For $2026_{10}$ into base $12$: $2026 = 12(168) + 10\ (A)$, $168 = 12(14) + 0$, $14 = 12(1) + 2$, $1 = 12(0) + 1$, which reads $120A_{12}$ from bottom to top. Similarly, $2026_{10} = 11111101010_2 = 3752_8 = 7\text{EA}_{16}$ (note that binary groups of $3$ bits convert directly to octal and groups of $4$ bits convert directly to hexadecimal).

**Roman numerals** use additive values ($I = 1$, $V = 5$, $X = 10$, $L = 50$, $C = 100$, $D = 500$, $M = 1000$) with the **subtractive rule** whenever a smaller symbol precedes a larger one ($IV = 4$, $IX = 9$, $XL = 40$, $XC = 90$, $CD = 400$, $CM = 900$). Thus $\text{MCMXCIV} = 1000 + 900 + 90 + 4 = 1994$ (*LESSON-01 ALGEBRA*, Slide 68). A horizontal bar (vinculum) over a numeral multiplies its value by $1000$.

**Significant figures** measure precision in engineering data (*DAY 1 - ALGEBRA 1*, #9):
1. All nonzero digits are significant.
2. Captive zeros between nonzero digits are significant ($1005$ has $4$).
3. **Leading zeros** are never significant; they only locate the decimal point ($0.00300$ has $3$ significant figures: the $3$ and the two trailing zeros).
4. **Trailing zeros** are significant *only* if a decimal point is explicitly shown ($12.40$ has $4$; $1200$ without a decimal point is ambiguous and usually treated as $2$, so write $1.20 \times 10^3$ for $3$).

---

## 5. Self-checks

Work each item on paper first, then open the solution to check your steps and sign conventions.

> [!question]- Self-Check 1: Logarithmic Base Equation (*DAY 1 - ALGEBRA 1*, #22)
> Solve $\log_x 10 = \dfrac{1}{4}$ for $x$.
>
> **Solution:** Rewrite in exponential form:
> $$x^{1/4} = 10$$
> Raise both sides to the $4$th power:
> $$x = 10^4 = 10{,}000$$
> Check: $\log_{10000}(10) = \log_{10^4}(10) = 1/4$.

> [!question]- Self-Check 2: Negative Fractional Exponent Quadratic (*ALGEBRA 1 TAKE HOME*, #81)
> Solve $x^{-3} - 9x^{-3/2} + 8 = 0$ for real $x$.
>
> **Solution:** Let $u = x^{-3/2}$. Then $u^2 = x^{-3}$, so:
> $$u^2 - 9u + 8 = 0 \implies (u - 8)(u - 1) = 0$$
> Thus $u = 8$ or $u = 1$:
> - $x^{-3/2} = 8 \implies x = 8^{-2/3} = (8^{1/3})^{-2} = 2^{-2} = \dfrac{1}{4}$.
> - $x^{-3/2} = 1 \implies x = 1$.
> Answer: $x = 1$ or $x = \dfrac{1}{4}$.

> [!question]- Self-Check 3: Natural Exponential Equation (*ALGEBRA 1 TAKE HOME*, #87)
> Solve $17.3 = e^{1.1x}$ to four decimal places.
>
> **Solution:** Take the natural logarithm of both sides:
> $$\ln(17.3) = 1.1x \implies x = \frac{\ln(17.3)}{1.1} = \frac{2.850707}{1.1} \approx 2.5916$$

> [!question]- Self-Check 4: Specific Term in a Binomial Expansion
> Find the term involving $x^6$ in $\left(x^2 - \dfrac{2}{x}\right)^6$.
>
> **Solution:** General term:
> $$T_{r+1} = \binom{6}{r} (x^2)^{6-r} \left(-\frac{2}{x}\right)^r = \binom{6}{r} (-2)^r x^{12 - 3r}$$
> Set $12 - 3r = 6 \implies r = 2$ (the 3rd term):
> $$T_3 = \binom{6}{2}(-2)^2 x^6 = 15(4)x^6 = 60x^6$$

> [!question]- Self-Check 5: Sum of Coefficients (Both Conventions)
> For $P(x) = (3x - 2)^5$, find (a) the total sum of all coefficients and (b) the sum of the coefficients of the variable terms only.
>
> **Solution:**
> - Total sum: $P(1) = (3(1) - 2)^5 = 1^5 = 1$.
> - Constant term: $P(0) = (-2)^5 = -32$.
> - Variable-only sum: $P(1) - P(0) = 1 - (-32) = 33$.

> [!question]- Self-Check 6: GCF Container Problem (*ALGEBRA 1 TAKE HOME*, #74)
> Two tankers contain $825\ \text{L}$ and $675\ \text{L}$ of kerosene. Find the maximum capacity of a container that can measure the kerosene of either tanker an exact number of times.
>
> **Solution:** Factor both capacities:
> $$825 = 3 \cdot 5^2 \cdot 11, \qquad 675 = 3^3 \cdot 5^2$$
> Take the minimum exponent of each shared prime:
> $$\mathrm{GCF}(825, 675) = 3^1 \cdot 5^2 = 75\ \text{L}$$

> [!question]- Self-Check 7: Modular Remainder Using Fermat's Little Theorem
> Find the remainder when $2^{50}$ is divided by $11$.
>
> **Solution:** Since $11$ is prime and $11 \nmid 2$, Fermat's Little Theorem gives $2^{10} \equiv 1 \pmod{11}$.
> Therefore:
> $$2^{50} = (2^{10})^5 \equiv 1^5 = 1 \pmod{11}$$
> The remainder is $1$.

---

## Board-Exam Solving Guide (Under 3 Minutes)

Use these five recognition patterns to route a board question straight to its shortest valid calculation.

### Pattern 1: Exponential or logarithmic equations
- **Spot it:** Unknown $x$ appears in an exponent, inside $\log / \ln$, or in both base and exponent.
- **3-Minute Steps:**
  1. Check whether all bases share a prime base ($2, 3, 5$). If yes, rewrite and equate exponents directly.
  2. If bases are unrelated ($38.5^x = 6.5^{x-2}$), take $\ln$ of both sides and solve the linear equation in $x$.
  3. If $x$ is in both base and exponent, take the log matching the exponent's log base and solve the resulting quadratic in $u = \log x$.
  4. If multiple log terms appear, combine them into one log per side, drop logs, solve, and **plug every root into the original arguments** to confirm each argument $> 0$.
- **Traps & conventions:** Never cancel a negative root automatically (test the original argument: in $\log_3(x^2 - 8x) = 2$, $x = -1$ is valid). For calculator-only checks on multiple-choice items, direct substitution of the four choices often beats algebraic rearrangement.
- **Sanity check:** Every accepted root must make all original log arguments strictly positive and every log base positive and $\neq 1$.

### Pattern 2: Characteristic and mantissa
- **Spot it:** Prompts asking for the "characteristic" or "mantissa" of $\log_{10} N$ or $\ln N$, especially for $0 < N < 1$.
- **3-Minute Steps:**
  1. Evaluate $y = \log_b N$ on the calculator.
  2. Set $C = \lfloor y \rfloor$ (for negative non-integers, round *more negative*, e.g., $-2.1487 \to -3$).
  3. Set $M = y - C$ (guaranteed to satisfy $0 \le M < 1$).
- **Traps & conventions:** Never report $-0.1487$ as a mantissa, and never use the scientific-notation exponent rule for $\ln N$ (that shortcut works only for base $10$).
- **Sanity check:** Verify $C + M = y$ and $0 \le M < 1$.

### Pattern 3: Specific or unknown-$n$ binomial terms
- **Spot it:** "Find the $k$-th term," "term free of $x$," "middle term," or "coefficient of $x^m$" in $(Ax^p + Bx^q)^n$.
- **3-Minute Steps:**
  1. Write $T_{r+1} = \binom{n}{r} (Ax^p)^{n-r} (Bx^q)^r$ with $r = k - 1$.
  2. Collect the $x$-exponent: $p(n - r) + qr = m$ (set $m = 0$ for the constant term).
  3. Solve for $r$ (or $n$ if $r = k - 1$ is given), then evaluate $\binom{n}{r} A^{n-r} B^r$ keeping the minus sign inside $B$.
- **Traps & conventions:** Off-by-one confusion between $k$-th term and $r = k - 1$; dropping the negative sign in $(-B)^r$.
- **Sanity check:** The two exponents $(n - r)$ and $r$ must sum to $n$, and $0 \le r \le n$ must be an integer.

### Pattern 4: Sum of coefficients and sum of exponents
- **Spot it:** "Sum of coefficients" or "sum of exponents" of $(ax + c)^n$ or $(c_1 x^a + c_2 y^b)^n$.
- **3-Minute Steps:**
  1. For sum of coefficients, set every variable to $1$ to get $P(1)$.
  2. If there is a nonzero constant term $c$, also compute $P(0) = c^n$ and $P(1) - P(0)$. Match against the exam choices (remembering the Philippine review-center convention).
  3. For sum of exponents of $(c_1 x^a + c_2 y^b)^n$, apply $(a + b) n(n + 1)/2$ directly.
- **Traps & conventions:** Using $P(1)$ blindly when choices expect $P(1) - P(0)$ (Example 3.5); including numerical coefficients in the sum of exponents.
- **Sanity check:** Test the formula mentally on $n = 2$: $(x + 2)^2 = x^2 + 4x + 4$ gives total $9 = 3^2$ and variable-only $5 = 9 - 4$.

### Pattern 5: GCF, LCM, and modular remainders
- **Spot it:** "Largest container/tile" (GCF), "next time together / smallest divisible by all" (LCM), "which is prime," or "last digit / remainder of $a^k$."
- **3-Minute Steps:**
  1. Prime-factor all given numbers. Use minimum shared exponents for GCF and maximum exponents across all primes for LCM.
  2. For primality of $n$, test prime divisors only up to $\lfloor \sqrt{n} \rfloor$.
  3. For remainders of $a^k \bmod m$, find the cycle period (or $p - 1$ via Fermat's Little Theorem when $m = p$ is prime), reduce $k$ modulo the period, and compute the small power.
- **Traps & conventions:** Applying $\mathrm{GCF} \cdot \mathrm{LCM} = A \cdot B$ to three numbers (invalid in general); testing composite divisors unnecessarily during primality checks.
- **Sanity check:** $\mathrm{GCF}$ must divide every input ($\le \min$), and $\mathrm{LCM}$ must be divisible by every input ($\ge \max$).

---

## Appendix A. Formula sheet

| Category | Formula / Relation | Scope / Notes |
| :--- | :--- | :--- |
| Exponent laws | $a^m a^n = a^{m+n}$, $(a^m)^n = a^{mn}$, $a^{-n} = 1/a^n$, $a^{p/q} = \sqrt[q]{a^p}$ | $a > 0$; $a^{b^c} = a^{(b^c)}$ |
| Power tower | $x^{x^{x^{\cdots}}} = k \implies x = k^{1/k}$ | Board rule; converges iff $e^{-1} \le k \le e$ |
| Imaginary unit | $i^1 = i,\ i^2 = -1,\ i^3 = -i,\ i^4 = 1$ | $\sum_{k=1}^{4m} i^k = 0$; $(1+i)^2 = 2i$ |
| Logarithm definition | $y = \log_b N \iff b^y = N$ | $b > 0, b \neq 1, N > 0$ |
| Log laws | $\log_b(MN) = \log_b M + \log_b N$; $\log_b(M^k) = k\log_b M$ | Change of base: $\log_b N = \ln N / \ln b$ |
| Char & mantissa | $C = \lfloor \log_b N \rfloor$, $M = \log_b N - C$ | $C \in \mathbb{Z}$, $M \in [0, 1)$ always |
| Binomial general term | $T_{r+1} = \binom{n}{r} x^{n-r} y^r$ | $k$-th term uses $r = k - 1$; $n + 1$ terms |
| Middle term(s) | Even $n$: $r = n/2$; Odd $n$: $r = (n \pm 1)/2$ | Single middle term iff $n$ is even |
| Next-term rule | $C_{\text{next}} = \dfrac{C \cdot a}{b + 1}$ for $C x^a y^b$ in $(x+y)^n$ | Pure $(x+y)^n$ expansion |
| Sum of coefficients | Total: $P(1)$; Variable-only: $P(1) - P(0)$ | Flagged convention split for constant terms |
| Sum of exponents | $S_{\text{exp}} = (a + b)\dfrac{n(n+1)}{2}$ for $(c_1 x^a + c_2 y^b)^n$ | Independent of $c_1, c_2$ |
| Multinomial term | $\dfrac{n!}{k_1! k_2! \cdots k_m!} t_1^{k_1} \cdots t_m^{k_m}$, $\sum k_i = n$ | Distinct terms: $\binom{n + m - 1}{m - 1}$ |
| Prime factorization | $\mathrm{GCF} = \prod p_i^{\min}$, $\mathrm{LCM} = \prod p_i^{\max}$, $\tau(n) = \prod(e_i+1)$ | $\mathrm{GCF} \cdot \mathrm{LCM} = AB$ for 2 numbers only |
| Fermat's Little Theorem | $a^{p-1} \equiv 1 \pmod{p}$ | $p$ prime, $p \nmid a$ |

---

## Appendix B. Board traps

1. **Multiplying negative radicands directly:** Writing $\sqrt{-7}\sqrt{-10} = \sqrt{70}$ drops the factor $i^2 = -1$. Always pull out $i$ first to get $-\sqrt{70}$.
2. **Negative mantissa from a calculator display:** Reading $\log_{10}(0.0071) = -2.14874$ as characteristic $-2$ and mantissa $-0.14874$ violates $M \in [0, 1)$. Always floor to $-3$ and add $+0.85126$.
3. **Using the base-10 scientific-notation rule on $\ln N$:** The exponent of $10$ in scientific notation gives the characteristic only for $\log_{10} N$, never for $\ln N$.
4. **Tower precedence in logs:** $\log((x^x)^x) = x^2 \log x$, whereas $\log(x^{(x^x)}) = x^x \log x$. Read parentheses before applying the power rule.
5. **Skipping domain checks after combining logs:** Combining $\log A + \log B = \log(AB)$ can introduce extraneous negative roots (Example 2.5a). Conversely, do not discard a negative $x$ before testing whether the original argument is positive (Example 2.5b).
6. **Off-by-one indexing in binomial terms:** The 5th term uses $r = 4$, not $r = 5$. Always write $r = k - 1$ explicitly on the first line.
7. **Forgetting the sign inside $(-B)^r$:** In $(x^2 - \frac{1}{2x})^9$, the sign belongs to the second term and alternates with the parity of $r$.
8. **Sum of coefficients with a constant term:** Capote & Mandawe defines the sum as $P(1)$, while Philippine review decks often subtract $P(0)$ to keep only variable-term coefficients. Check which value matches the choices.
9. **Applying $\mathrm{GCF} \cdot \mathrm{LCM} = \text{product}$ to three numbers:** That identity holds strictly for two integers. For three or more integers, always use prime exponents.
10. **Confusing GCF vs. LCM in word problems:** Cutting/measuring into the largest equal pieces requires GCF; synchronizing repeating cycles requires LCM.
11. **Miscounting leading vs. trailing zeros in significant figures:** In $0.00300$, the three leading zeros are placeholders (not significant), while the two trailing zeros after the decimal point *are* significant ($3$ sig figs total).
12. **Treating $1$ as prime or assuming $0^0$ has one universal value:** $1$ is neither prime nor composite; $0^0$ is indeterminate in calculus limits and $1$ by combinatorial convention.

---

## Appendix C. Source index

### Primary references cited
- **Capote & Mandawe**, *Prime's Mechanical Engineering Mathematics*, Ch. 1 (pp. 1-44): baseline exponent, logarithm, binomial, and number-theory rules bridged from [[Algebra and Equations]].
- **DAY 1 - ALGEBRA 1 (Lecture Problems)**: #1-#3 (imaginary products, $(1+i)^3$, $(1+i)^9$), #4 (repeating decimal $0.099099\dots$), #6 (primality of $313$), #7 (happy number $91$), #8 (deficient number $25$), #9 (sig figs $0.00300$), #10 (LCM $20, 21, 22$), #11 (flashing bulbs LCM misprint), #12-#13 (infinite nested radical and power tower), #18 (radical reduction), #19-#25 (characteristic/mantissa, log equations, $\log 1.2$).
- **ALGEBRA 1 TAKE HOME**: #39 (happy $100$), #40 & #83 (exponential systems), #55 ($\sum i^k$), #57 (unequal-base exponential), #58 & #81 (fractional-power quadratics), #60 ($\log_4 x = n$), #63, #72, #74 (LCM/GCF applications), #68 & #89 (tower logs), #75 ($0^0$), #82 ($\log_3(x^2 - 8x) = 2$), #87 ($17.3 = e^{1.1x}$), #92 (antilog).
- **DAY 2 - ALGEBRA 2 & ALGEBRA 2 TAKE HOME**: constant term, middle term of $(e^x + e^{-x})^8$, unknown $n$ in $(x^2 + 1/x)^n$ and $(2 + x/3)^n$, next-term rule ($495x^8y^4 \to 792x^7y^5$), sum of coefficients (#3A, #3B, #93), sum of exponents of $(3x^3 + 2y^4)^{12}$, and trinomial $(2x + 3y - z)^5$.
- **LESSON-01 ALGEBRA (Slide Deck)**: Slides 4 (dyadic/binary), 22-24 (Napierian/Briggsian), 68 (Roman `MCMXCIV`), 71-98 (number classes, Goldbach, Fundamental Theorem, Vinogradov, Dirichlet), 123-136 (surds/conjugates), 218 (Kramp's factorial notation), 241-242 (Fermat numbers and Fermat's Last Theorem).
- **IBONG TIRIRIT (MATH 1)**: p. 16 #109 (duodecimal base $12$).

### Figures generated for this pack

| File | Section | Concept Illustrated |
| :--- | :--- | :--- |
| `lebt-01-exponent-log-inverse.webp` | Section 2 | Reflection of $y = e^x$ and $y = \ln x$ across $y = x$ and log domain restriction |
| `lebt-02-char-mantissa-numberline.webp` | Section 2.1 | Floor characteristic and positive mantissa for $\log_{10}(0.0071)$ |
| `lebt-03-pascal-binomial-terms.webp` | Section 3 | Pascal's Triangle recurrence, row sums $2^n$, and $(r+1)$-th term indexing |
| `lebt-04-number-classification-divisors.webp` | Section 4.2 | Prime-factor Venn diagram comparing GCF and LCM of $150$ and $225$ |
| `lebt-05-modular-clock-cycles.webp` | Section 4.3 | Residue clock cycles for $7^k \bmod 10$ and Fermat's theorem for $3^k \bmod 7$ |

---

[^1]: *DAY 1 - ALGEBRA 1*, #13 poses $x^{x^{x^{\cdots}}} = 5$ and keys $x = 5^{1/5} \approx 1.379730$. While standard on Philippine engineering board exams via formal self-substitution, Euler's convergence theorem proves that the real infinite power tower converges only for $e^{-e} \le x \le e^{1/e}$ and restricts the limit values to $[e^{-1}, e]$.
[^2]: Compare Capote & Mandawe / [[Algebra and Equations]] (where $(x + 2)^6$ has total coefficient sum $3^6 = 729$) against *DAY 2 - ALGEBRA 2*, #3A and #3B (which key $(1+2)^6 - 2^6 = 665$ for $(x+2)^6$ and $(2-1)^{20} - (-1)^{20} = 0$ for $(2x-1)^{20}$). Both conventions are mathematically well-defined; they answer slightly different questions (all terms vs. variable terms only).
[^3]: *LESSON-01 ALGEBRA*, Slide 241 prints the Fermat number formula as $F_p = 2^p + 1$, which is a typographic error. The true definition is $F_n = 2^{2^n} + 1$ ($n = 0, 1, 2, \dots$), giving $3, 5, 17, 257, 65537$ (the first five are prime; $F_5 = 4{,}294{,}967{,}297 = 641 \times 6{,}700{,}417$ is composite).
[^4]: *LESSON-01 ALGEBRA*, Slide 91 states "All perfect numbers are even." Strictly, all *known* perfect numbers are even; proving whether any odd perfect number exists remains one of the oldest unsolved problems in mathematics.
[^5]: *DAY 1 - ALGEBRA 1*, #11 asks when three bulbs flashing every $10\ \text{s}$, $15\ \text{s}$, and $20\ \text{s}$ will flash together again, and prints answer choices $1000, 2000, 3000, 4000$. The correct mathematical answer is $\mathrm{LCM}(10, 15, 20) = 60\ \text{s}$; the printed choices appear to be a typesetting carry-over from another problem.
