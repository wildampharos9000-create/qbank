---
type: drill-set
generated: drill_to_md
drill: gmath-logarithms-exponents-binomial
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: General Mathematics
semester: 1st Year - 1st Semester
topic: "Logarithms, Exponents, Binomial Theorem, and Number Theory"
companion: "[[Logarithms, Exponents, Binomial Theorem, and Number Theory - Reviewer]]"
tags:
  - drill
---
# Logarithms, Exponents, Binomial Theorem, and Number Theory - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Logarithms, Exponents, Binomial Theorem, and Number Theory - Reviewer]].

## Formulas from memory

> [!question]- LEBTF1. Core exponent and radical laws for $a, b > 0$, real $m, n$, and positive integer $q$
> $$a^m a^n = a^{m+n}, \qquad \frac{a^m}{a^n} = a^{m-n}, \qquad (a^m)^n = a^{mn}, \qquad (ab)^m = a^m b^m$$ $$a^0 = 1 \ (a \neq 0), \qquad a^{-n} = \frac{1}{a^n}, \qquad a^{p/q} = (\sqrt[q]{a})^p = \sqrt[q]{a^p}$$

> [!question]- LEBTF2. Infinite power tower board rule for $x^{x^{x^{\cdots}}} = k$ and Euler's real convergence interval
> $$x^{x^{x^{\cdots}}} = k \implies x^k = k \implies x = k^{1/k}$$ Real convergence holds only for $e^{-e} \le x \le e^{1/e} \approx 1.444668$, restricting the limit to $e^{-1} \le k \le e \approx 2.718282$.

> [!question]- LEBTF3. Cyclic powers of $i = \sqrt{-1}$, four-term sum $\sum_{k=1}^{4m} i^k$, $(1+i)^2$, and product $\sqrt{-a}\sqrt{-b}$ ($a, b > 0$)
> $$i^1 = i, \quad i^2 = -1, \quad i^3 = -i, \quad i^4 = 1, \qquad \sum_{k=1}^{4m} i^k = 0$$ $$(1 + i)^2 = 2i, \qquad \sqrt{-a}\sqrt{-b} = -\sqrt{ab} \quad (a, b > 0)$$

> [!question]- LEBTF4. Logarithm definition, domain restrictions, inverse identity, and change-of-base formula
> $$y = \log_b N \iff b^y = N \qquad (b > 0, \ b \neq 1, \ N > 0)$$ $$b^{\log_b N} = N, \qquad \log_b N = \frac{\log_c N}{\log_c b} = \frac{\ln N}{\ln b}$$

> [!question]- LEBTF5. Product, quotient, and power laws for logarithms, plus conversion factors between $\ln x$ and $\log_{10} x$
> $$\log_b(MN) = \log_b M + \log_b N, \qquad \log_b\left(\frac{M}{N}\right) = \log_b M - \log_b N, \qquad \log_b(M^k) = k\log_b M$$ $$\ln x = \ln(10)\log_{10} x \approx 2.302585\log_{10} x, \qquad \log_{10} x = \log_{10}(e)\ln x \approx 0.434294\ln x$$

> [!question]- LEBTF6. Characteristic $C$, nonnegative mantissa $M$, and antilog definitions for $\log_b N$
> $$\log_b N = C + M, \qquad C = \lfloor \log_b N \rfloor \in \mathbb{Z}, \qquad M = \log_b N - C \in [0, 1)$$ $$\mathrm{antilog}_b(y) = b^y$$

> [!question]- LEBTF7. Binomial Theorem expansion of $(x + y)^n$, number of terms, and general $k$-th term formula
> $$(x + y)^n = \sum_{r=0}^{n} \binom{n}{r} x^{n-r} y^r$$ The expansion has $n + 1$ terms. The $k$-th term uses $r = k - 1$: $$T_{r+1} = \binom{n}{r} x^{n-r} y^r$$

> [!question]- LEBTF8. Middle term index $r$ of $(x + y)^n$ for even vs. odd $n$, and the next-term coefficient rule for $C x^a y^b$
> Even $n$: single middle term at $r = n/2$ (position $k = n/2 + 1$). Odd $n$: two middle terms at $r = (n - 1)/2$ and $r = (n + 1)/2$. For pure $(x + y)^n$: $$C_{\text{next}} = \frac{C \cdot a}{b + 1}$$

> [!question]- LEBTF9. Sum of coefficients of $P(x) = (ax + c)^n$ (both conventions) and sum of exponents of $(c_1 x^a + c_2 y^b)^n$
> Total coefficient sum: $P(1) = (a + c)^n$. Variable-only sum (Philippine review convention): $P(1) - P(0) = (a + c)^n - c^n$. Sum of all exponents: $$S_{\text{exp}} = (a + b)\frac{n(n + 1)}{2}$$

> [!question]- LEBTF10. Multinomial general term coefficient and total number of distinct terms in $(t_1 + t_2 + \cdots + t_m)^n$
> Coefficient of $t_1^{k_1} t_2^{k_2} \cdots t_m^{k_m}$ (with $\sum k_i = n$): $$\frac{n!}{k_1!\,k_2!\cdots k_m!}$$ Total distinct terms (independent variables): $$\binom{n + m - 1}{m - 1}$$

> [!question]- LEBTF11. GCF, LCM, two-number product identity, and positive divisor count $\tau(n)$ from prime factorization
> For $A = \prod p_i^{a_i}$ and $B = \prod p_i^{b_i}$: $$\mathrm{GCF}(A, B) = \prod p_i^{\min(a_i, b_i)}, \qquad \mathrm{LCM}(A, B) = \prod p_i^{\max(a_i, b_i)}, \qquad \mathrm{GCF} \cdot \mathrm{LCM} = AB$$ For $n = \prod p_i^{e_i}$: $$\tau(n) = (e_1 + 1)(e_2 + 1)\cdots(e_k + 1)$$

> [!question]- LEBTF12. Fermat's Little Theorem and positional value expansion in number base $b$
> Fermat's Little Theorem (prime $p$, $p \nmid a$): $$a^{p-1} \equiv 1 \pmod{p}$$ Base-$b$ value: $$(d_m \cdots d_1 d_0 . d_{-1} d_{-2} \cdots)_b = \sum_k d_k b^k$$


## Problems with fresh numbers

### LEBTP1

Solve the exponential system $8^x = 2^{y + 5}$ and $16^{ 4x - y } = 4^y$ for real $x$ and $y$.

> [!question]- Part 1. Find the value of $x$.
> **Hint**
>
> Rewrite every base as a power of $2$ to get $3x = y + c$ and $4(ax - y) = 2y$, then solve for $x$.
>
> **Work**
>
> Base $2$ gives $3x = y + 5$ and $4(4x - y) = 2y \implies y = \frac{2(4)}{3}x$. Substituting into $3x - y = 5$ yields $(9 - 2(4))x = 3(5) \implies x = 15.000$.
>
> **Answer:** $x = 15.000$

> [!question]- Part 2. Find the value of $y$.
> **Hint**
>
> Substitute $x$ into $y = 3x - c$ (or $y = \frac{2a}{3}x$).
>
> **Work**
>
> $y = 3(15.000) - 5 = 40.000$
>
> **Answer:** $y = 40.000$

### LEBTP2

Solve for $x$ in the infinite nested radical equation $4x = \sqrt{ 10 - \sqrt{ 10 - \sqrt{ 10 - \cdots} } }$.

> [!question]- Part 1. Find the nonnegative value $y = 4x$ of the nested radical.
> **Hint**
>
> Set $y = \sqrt{a - y}$ with $y \ge 0$, square both sides, and take the positive root of $y^2 + y - a = 0$.
>
> **Work**
>
> $y^2 + y - 10 = 0 \implies y = \frac{-1 + \sqrt{1 + 4(10)}}{2} = 2.702$ (rejecting the negative root since $y \ge 0$).
>
> **Answer:** $y = 2.702$

> [!question]- Part 2. Find the value of $x$.
> **Hint**
>
> Divide $y$ by $4$.
>
> **Work**
>
> $x = \frac{ 2.702 }{ 4 } = 0.675$
>
> **Answer:** $x = 0.6754$

### LEBTP3

Consider the common logarithm $\log_{10}(0.0510)$.

> [!question]- Part 1. Compute the raw value of $\log_{10}(0.0510)$.
> **Hint**
>
> Evaluate $\log_{10}(0.0510) = \ln(0.0510)/\ln(10)$.
>
> **Work**
>
> $\log_{10}(0.0510) = -1.2924$
>
> **Answer:** $log10(N) = -1.2924$

> [!question]- Part 2. Find the nonnegative mantissa $M$ of $\log_{10}(0.0510)$.
> **Hint**
>
> Take the floor characteristic $C = \lfloor \log_{10} N \rfloor$, then compute $M = \log_{10} N - C \in [0, 1)$.
>
> **Work**
>
> $C = \lfloor -1.2924 \rfloor = -2$, so $M = -1.2924 - (-2) = 0.7076$
>
> **Answer:** $M = 0.7076$

### LEBTP4

Solve the unequal-base exponential equation $41.5^x = 12.5^{x - 5}$ for $x$.

> [!question]- Part 1. Find the value of $x$.
> **Hint**
>
> Take $\ln$ of both sides to get $x\ln A = (x - c)\ln B$, then isolate $x$.
>
> **Work**
>
> $x(\ln 41.5 - \ln 12.5) = -5\ln 12.5 \implies x = \frac{-5\ln(12.5)}{\ln(41.5) - \ln(12.5)} = -10.5242$
>
> **Answer:** $x = -10.5242$

### LEBTP5

Solve the equation $x^{ 4.0\log_{10} x } = 10 x$ for all positive real $x$.

> [!question]- Part 1. Find the larger root $x_1$.
> **Hint**
>
> Take $\log_{10}$ of both sides and set $u = \log_{10} x$ to get $au^2 - u - b = 0$, then $x = 10^u$.
>
> **Work**
>
> $4.0u^2 - u - 1 = 0 \implies u_1 = \frac{1 + \sqrt{1 + 4(4.0)(1)}}{2(4.0)} = 0.6404 \implies x_1 = 10^{ 0.6404 } = 4.369$
>
> **Answer:** $x_1 = 4.369$

> [!question]- Part 2. Find the smaller root $x_2$.
> **Hint**
>
> Use the negative-radical root $u_2$ of $au^2 - u - b = 0$ and compute $x_2 = 10^{u_2}$.
>
> **Work**
>
> $u_2 = \frac{1 - \sqrt{1 + 4(4.0)(1)}}{2(4.0)} = -0.3904 \implies x_2 = 10^{ -0.3904 } = 0.4070$
>
> **Answer:** $x_2 = 0.4070$

### LEBTP6

Find the constant term (term free of $x$) in the binomial expansion of $\left(3x^2 - \frac{1}{ 3x }\right)^9$.

> [!question]- Part 1. Compute the constant term.
> **Hint**
>
> Set the $x$-exponent $2(9 - r) - r = 0$ to get $r = 6$ (the 7th term), then evaluate $\binom{9}{6} a^{9-6}(-1/b)^6$.
>
> **Work**
>
> $18 - 3r = 0 \implies r = 6$. $T_7 = \binom{9}{6}(3)^3\left(-\frac{1}{ 3 }\right)^6 = 84 \cdot \frac{ 3^3 }{ 3^6 } = 3.1111$
>
> **Answer:** $T_7 = 3.1111$

### LEBTP7

Consider the expanded polynomial $P(x) = (1x + 1)^{ 6 }$.

> [!question]- Part 1. Find the total sum of all coefficients (standard convention, constant term included).
> **Hint**
>
> Evaluate $P(1) = (a + c)^n$.
>
> **Work**
>
> $P(1) = (1 + 1)^{ 6 } = 64$
>
> **Answer:** $P(1) = 64.00$

> [!question]- Part 2. Find the sum of coefficients of the variable terms only (Philippine review-center convention).
> **Hint**
>
> Subtract the constant term $P(0) = c^n$ from $P(1)$.
>
> **Work**
>
> $P(1) - P(0) = 64 - 1^{ 6 } = 64 - 1 = 63$
>
> **Answer:** $Sum_var = 63.00$

### LEBTP8

Consider the two positive integers $A = 50$ and $B = 150$.

> [!question]- Part 1. Find $\mathrm{GCF}(A, B)$.
> **Hint**
>
> Prime-factor $A$ and $B$ into powers of $2, 3, 5$ and take the minimum exponent of each shared prime.
>
> **Work**
>
> $A = 2^{ 1 } \cdot 3^{ 0 } \cdot 5^{ 2 }$, $B = 2^{ 1 } \cdot 3^{ 1 } \cdot 5^{ 2 } \implies \mathrm{GCF} = 50$
>
> **Answer:** $GCF = 50.00$

> [!question]- Part 2. Find $\mathrm{LCM}(A, B)$.
> **Hint**
>
> Take the maximum exponent of each prime (or compute $A \cdot B / \mathrm{GCF}$).
>
> **Work**
>
> $\mathrm{LCM} = \frac{ 50 \times 150 }{ 50 } = 150$
>
> **Answer:** $LCM = 150.0$

> [!question]- Part 3. Find the total number of positive divisors $\tau(A)$ of $A = 50$.
> **Hint**
>
> Use $\tau(A) = (e_1 + 1)(e_2 + 1)\cdots(e_k + 1)$ from the prime exponents of $A$.
>
> **Work**
>
> $\tau(50) = (1 + 1)(0 + 1)(2 + 1) = 6$
>
> **Answer:** $tau(A) = 6.000$


## Terms

> [!question]- LEBTT1. Surd, pure surd, mixed surd, similar surds, and conjugate
> A surd is an irrational root of a rational number ($\sqrt{3}$). A pure surd has outer coefficient $1$ ($\sqrt{12}$); a mixed surd factors out perfect powers ($2\sqrt{3}$). Similar surds share index and radicand. The conjugate of $a\sqrt{b} + c\sqrt{d}$ is $a\sqrt{b} - c\sqrt{d}$.

> [!question]- LEBTT2. Briggsian logarithm vs. Napierian logarithm (and modulus of common logarithms)
> Common logarithms ($\log_{10} x$, base $10$) are Briggsian logarithms. Natural logarithms ($\ln x$, base $e \approx 2.718282$) are traditionally called Napierian logarithms in Philippine review decks. The modulus of common logarithms is $\log_{10}(e) \approx 0.434294$.

> [!question]- LEBTT3. Characteristic, mantissa, and antilog of a logarithm
> For $\log_b N = C + M$, the characteristic $C = \lfloor \log_b N \rfloor$ is the integer floor and the mantissa $M = \log_b N - C \in [0, 1)$ is the nonnegative fractional part. The antilog is the inverse operation $\mathrm{antilog}_b(y) = b^y$.

> [!question]- LEBTT4. Fundamental Theorem of Arithmetic (and why $1$ is excluded from primes)
> Every integer $n > 1$ factors uniquely into a product of prime powers up to factor order. The integer $1$ is neither prime nor composite; treating $1$ as prime would break unique factorization ($6 = 2 \cdot 3 = 1 \cdot 2 \cdot 3$).

> [!question]- LEBTT5. Coprime (relatively prime) integers and square-free integers
> Two integers are coprime if $\gcd(a, b) = 1$ (no shared prime factor, e.g., $8$ and $15$). An integer is square-free if it is not divisible by $p^2$ for any prime $p$ (e.g., $30 = 2 \cdot 3 \cdot 5$ is square-free; $12 = 2^2 \cdot 3$ is not).

> [!question]- LEBTT6. Perfect, deficient, and abundant numbers, plus an amicable (friendly) pair
> Comparing proper-divisor sum $s(n)$ to $n$: perfect has $s(n) = n$ ($6, 28$); deficient has $s(n) < n$ ($25$); abundant has $s(n) > n$ ($12$). An amicable pair $(a, b)$ with $a \neq b$ satisfies $s(a) = b$ and $s(b) = a$, such as $(220, 284)$.

> [!question]- LEBTT7. Twin primes, Mersenne prime, Fermat number, and happy number
> Twin primes are $(p, p+2)$ like $(11, 13)$; a Mersenne prime is prime $2^p - 1$ ($3, 7, 31, 127$); a Fermat number is $F_n = 2^{2^n} + 1$ ($n \ge 0$: $3, 5, 17, 257, 65537$); a happy number reaches $1$ by repeatedly summing squared digits ($91 \to 82 \to 68 \to 100 \to 1$).

> [!question]- LEBTT8. Congruence modulo $m$ ($a \equiv b \pmod{m}$)
> Integers $a$ and $b$ are congruent modulo $m$ ($m \ge 1$) if $m$ divides $a - b$, meaning $a$ and $b$ leave the exact same remainder when divided by $m$.

> [!question]- LEBTT9. Named positional number bases ($2, 8, 10, 12, 16$) and the Roman numeral vinculum
> Binary/dyadic (base $2$), octal (base $8$), decimal (base $10$), duodecimal (base $12$, $A=10, B=11$), and hexadecimal (base $16$, $A=10$ to $F=15$). A vinculum (bar over a Roman numeral) multiplies its value by $1000$.

> [!question]- LEBTT10. Significant-figure rules for nonzero digits, captive zeros, leading zeros, and trailing zeros
> Nonzero digits and captive zeros between them are always significant. Leading zeros are never significant (placeholders only). Trailing zeros are significant only when a decimal point is explicitly shown ($0.00300$ has $3$ sig figs; $1200$ without a decimal point is ambiguous).


## Theory check

> [!question]- LEBTC1. How does $a^{b^c}$ differ from $(a^b)^c$, and why does $0^0$ have two different conventions?
> Exponentiation is right-associative, so $a^{b^c} = a^{(b^c)}$ while $(a^b)^c = a^{bc}$ (for example, $2^{2^3} = 256$ vs. $(2^2)^3 = 64$). In calculus limits $0^0$ is an indeterminate form, whereas in combinatorics and power series $0^0 = 1$ so $\sum c_k x^k$ evaluates cleanly at $x = 0$.

> [!question]- LEBTC2. Why does $\sqrt{-7}\sqrt{-10}$ equal $-\sqrt{70}$ rather than $+\sqrt{70}$?
> The real product rule $\sqrt{a}\sqrt{b} = \sqrt{ab}$ holds only for nonnegative radicands. Pulling out $i = \sqrt{-1}$ first gives $(i\sqrt{7})(i\sqrt{10}) = i^2\sqrt{70} = -\sqrt{70}$.

> [!question]- LEBTC3. Why is it wrong to read $\log_{10}(0.0071) \approx -2.14874$ as characteristic $-2$ and mantissa $-0.14874$, and why does the scientific-notation shortcut fail for $\ln N$?
> A mantissa must lie in $[0, 1)$, so you must step down to the floor $C = -3$ and measure forward to get $M = +0.85126$. The power-of-$10$ exponent in scientific notation gives $C$ only for base-$10$ logarithms, never for base-$e$ natural logs.

> [!question]- LEBTC4. Why can combining $\log A + \log B = \log(AB)$ create extraneous roots, yet a negative $x$ must not be rejected automatically?
> When $A < 0$ and $B < 0$, the product $AB > 0$ makes $\log(AB)$ defined even though $\log A$ and $\log B$ are undefined. Conversely, a negative $x$ is completely valid if every original log argument evaluates positive (as $x = -1$ does in $\log_3(x^2 - 8x) = 2$).

> [!question]- LEBTC5. Why does the $k$-th term of $(Ax^p + Bx^q)^n$ use $r = k - 1$, and how do you tell when no constant term exists?
> The binomial sum starts at $r = 0$ (the 1st term), so the $k$-th term always corresponds to $r = k - 1$. Setting $p(n - r) + qr = 0$ yields no constant term whenever the solved $r$ is not an integer in $\{0, 1, \dots, n\}$.

> [!question]- LEBTC6. How do standard textbooks and Philippine review decks differ on 'sum of coefficients' for $(ax + c)^n$ with $c \neq 0$?
> Standard algebra defines the sum of all coefficients (constant term included) as $P(1) = (a + c)^n$. Philippine review decks frequently ask for variable-term coefficients only, subtracting $P(0) = c^n$ to get $(a + c)^n - c^n$.

> [!question]- LEBTC7. Why does $\mathrm{GCF} \cdot \mathrm{LCM} = A \cdot B$ fail in general for three integers, and how do you pick GCF vs. LCM in word problems?
> For two numbers $\min(a_i, b_i) + \max(a_i, b_i) = a_i + b_i$ per prime, which does not hold for three exponents. Use GCF when cutting or measuring into the largest equal pieces, and LCM when synchronizing repeating cycles.

> [!question]- LEBTC8. Why does primality testing stop at $\sqrt{n}$, and what is the current proof status of Goldbach's conjecture, Fermat's Last Theorem, and odd perfect numbers?
> Any composite $n = ab$ must have at least one factor $\le \sqrt{n}$, so checking primes up to $\lfloor\sqrt{n}\rfloor$ is sufficient. Fermat's Last Theorem was proved by Andrew Wiles in 1994, whereas Goldbach's conjecture and the existence of odd perfect numbers remain open problems.
