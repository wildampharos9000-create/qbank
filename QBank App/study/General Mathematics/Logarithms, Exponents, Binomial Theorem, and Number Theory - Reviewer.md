---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: General Mathematics
topic: "Algebra & equations"
drill: gmath-logarithms-exponents-binomial
board-subject: MESL
tags:
  - general-mathematics
  - logarithms-exponents-binomial-number-theory
  - reviewer
---

# Logarithms, Exponents, Binomial Theorem, and Number Theory - Reviewer

> [!abstract] What this lesson asks for
> - Exponent laws, stacked-power precedence, surds, fractional-power quadratics, infinite nested radicals, and cyclic powers of $i$.
> - Logarithm laws, base change, characteristic and mantissa ($0<N<1$), antilogs, and domain-checked exponential/logarithmic equations.
> - Binomial general, constant, and middle terms, unknown $n$, next-term rule, coefficient/exponent sums, and multinomial expansions.
> - Repeating decimals, primality, named integer classes, GCF/LCM, divisor counts, modular cycles, Fermat's Little Theorem, number bases, Roman numerals, and significant figures.

Full treatment, derivations, and every worked step: [[Logarithms, Exponents, Binomial Theorem, and Number Theory]].

## 1. Terms

- **Surd and conjugate:** A surd is an irrational root of a rational number ($\sqrt{3}$, $\sqrt[3]{5}$). Pure surds have outer coefficient $1$ ($\sqrt{12}$); mixed surds factor out perfect powers ($2\sqrt{3}$). Similar surds share index and radicand. The conjugate of $a\sqrt{b}+c\sqrt{d}$ is $a\sqrt{b}-c\sqrt{d}$.
- **Briggsian and Napierian logs:** Common logs ($\log_{10}x$, written $\log x$) are Briggsian; natural logs ($\ln x$, base $e\approx 2.718282$) are called Napierian in Philippine review decks.
- **Characteristic ($C$), mantissa ($M$), and antilog:** $\log_b N=C+M$ where $C=\lfloor\log_b N\rfloor\in\mathbb{Z}$ and $M=\log_b N-C\in[0,1)$. The inverse is $\mathrm{antilog}_b(y)=b^y$.
- **Fundamental Theorem of Arithmetic:** Every integer $n>1$ factors uniquely into prime powers up to order; $1$ is neither prime nor composite.
- **Congruence modulo $m$:** $a\equiv b\pmod{m}$ means $m\mid(a-b)$ (equal remainders on division by $m$).
- **Number bases and significant figures:** Binary/dyadic ($2$), octal ($8$), decimal ($10$), duodecimal ($12$; $A=10,B=11$), and hexadecimal ($16$; $A=10$ to $F=15$). Nonzero digits, captive zeros, and decimal trailing zeros are significant; leading zeros are not; whole-number trailing zeros without a decimal point are ambiguous.

| Integer Class | Definition | Examples |
| :---- | :---- | :---- |
| **Coprime** | $\gcd(a,b)=1$ | $(8,15)$, $(20,21)$ |
| **Square-free** | Not divisible by $p^2$ for any prime $p$ | $30$ (yes); $12$ (no) |
| **Perfect / Deficient / Abundant** | Proper-divisor sum $s(n)=n$, $<n$, or $>n$ | $6,28$; $25$; $12$ |
| **Amicable pair** | $s(a)=b$ and $s(b)=a$ ($a\neq b$) | $(220,284)$ |
| **Twin / Mersenne primes** | $(p,p+2)$; prime $2^p-1$ ($p$ prime) | $(3,5),(11,13)$; $3,7,31,127$ |
| **Fermat / Happy number** | $F_n=2^{2^n}+1$ ($n\ge 0$)[^1]; squared-digit sum reaches $1$ | $3,5,17,257,65537$; $91\to 1$ |

> [!tip] Quick fact **Classical theorems:** Even perfect numbers equal $2^{p-1}(2^p-1)$ for Mersenne prime $2^p-1$; odd perfect numbers remain open.[^2] Goldbach's conjecture: every even integer $>2$ is a sum of two primes. Fermat's Last Theorem (Wiles, 1994): $x^n+y^n=z^n$ has no positive integer solutions for $n>2$. Dirichlet's theorem: $an+b$ has infinitely many primes when $\gcd(a,b)=1$. Vinogradov's theorem: every sufficiently large odd integer is a sum of three primes.

## 2. Formulas

### Exponents, radicals, and imaginary powers

For $a,b>0$, real $m,n$, and positive integer $q$: $$a^m a^n=a^{m+n},\qquad \frac{a^m}{a^n}=a^{m-n},\qquad (a^m)^n=a^{mn},\qquad a^{-n}=\frac{1}{a^n},\qquad a^{p/q}=\sqrt[q]{a^p}$$

- **Stacked powers and $0^0$:** $a^{b^c}=a^{(b^c)}\neq (a^b)^c$. In limits $0^0$ is indeterminate; in combinatorics $0^0=1$.
- **Infinite power tower (board rule):** $x^{x^{x^{\cdots}}}=k\implies x=k^{1/k}$ (real convergence holds only for $e^{-1}\le k\le e$).[^3]
- **Powers of $i=\sqrt{-1}$:** $i^1=i,i^2=-1,i^3=-i,i^4=1$; $\sum_{k=1}^{4m}i^k=0$; $(1+i)^2=2i$; $\sqrt{-a}\sqrt{-b}=-\sqrt{ab}$ ($a,b>0$).

### Logarithms

For $b,c,M,N>0$ with $b,c\neq 1$: $$y=\log_b N\iff b^y=N,\qquad \log_b N=\frac{\log_c N}{\log_c b}=\frac{\ln N}{\ln b}$$

- **Identities:** $\log_b(MN)=\log_b M+\log_b N$; $\log_b(M/N)=\log_b M-\log_b N$; $\log_b(M^k)=k\log_b M$; $\log_b 1=0$; $\log_b b=1$; $b^{\log_b N}=N$.
- **Conversion and split:** $\ln x\approx 2.302585\log_{10}x$; $\log_{10}x\approx 0.434294\ln x$; $C=\lfloor\log_b N\rfloor$, $M=\log_b N-C\in[0,1)$.

![[lebt-01-exponent-log-inverse.webp|420]]
*Reflection of $y=e^x$ and $y=\ln x$ across $y=x$, showing anchor points and real log domain $x>0$.*

![[lebt-02-char-mantissa-numberline.webp|420]]
*Number-line split of $\log_{10}(0.0071)\approx -2.14874$: floor characteristic $-3$ and nonnegative mantissa $+0.85126$.*

### Binomial and multinomial expansions

For nonnegative integer $n$ ($n+1$ terms), the $k$-th term uses $r=k-1$: $$(x+y)^n=\sum_{r=0}^{n}\binom{n}{r}x^{n-r}y^r,\qquad T_{r+1}=\binom{n}{r}x^{n-r}y^r$$

- **Middle term(s):** Even $n$: $r=n/2$; odd $n$: $r=(n\pm 1)/2$.
- **Next-term rule for $(x+y)^n$:** From $C x^a y^b$, next term is $\frac{C\cdot a}{b+1}x^{a-1}y^{b+1}$.
- **Sum of coefficients for $P(x)=(ax+c)^n$:** Total $=P(1)=(a+c)^n$; variable-only (review-center convention) $=P(1)-P(0)=(a+c)^n-c^n$.[^4]
- **Sum of exponents for $(c_1 x^a+c_2 y^b)^n$:** $S_{\text{exp}}=(a+b)\frac{n(n+1)}{2}$.
- **Multinomial $(t_1+\cdots+t_m)^n$:** Term $\frac{n!}{k_1!\cdots k_m!}t_1^{k_1}\cdots t_m^{k_m}$ ($\sum k_i=n$); distinct terms $=\binom{n+m-1}{m-1}$.

![[lebt-03-pascal-binomial-terms.webp|420]]
*Pascal's Triangle rows $n=0$ to $6$, showing row sums $2^n$, additive recurrence, and middle-term symmetry.*

### Number theory, modular arithmetic, and bases

For $A=\prod p_i^{a_i}$, $B=\prod p_i^{b_i}$, and $n=\prod p_i^{e_i}$: $$\mathrm{GCF}(A,B)=\prod p_i^{\min(a_i,b_i)},\qquad \mathrm{LCM}(A,B)=\prod p_i^{\max(a_i,b_i)},\qquad \tau(n)=\prod(e_i+1)$$

- **Two-number product:** $\mathrm{GCF}(A,B)\cdot\mathrm{LCM}(A,B)=AB$ (two integers only).
- **Primality and Fermat's Little Theorem:** Test primes $p\le\lfloor\sqrt{n}\rfloor$. For prime $p$ with $p\nmid a$, $a^{p-1}\equiv 1\pmod{p}$.
- **Bases and Roman numerals:** $(d_m\cdots d_0.d_{-1}\cdots)_b=\sum d_k b^k$. Roman $I=1,V=5,X=10,L=50,C=100,D=500,M=1000$ (subtractive when smaller precedes larger; bar $\times 1000$).

![[lebt-04-number-classification-divisors.webp|420]]
*Prime-factor Venn diagram for $150$ and $225$: intersection gives $\mathrm{GCF}=75$, union gives $\mathrm{LCM}=450$.*

![[lebt-05-modular-clock-cycles.webp|420]]
*Residue clock cycles for $7^k\bmod 10$ (period $4$) and $3^k\bmod 7$ (period $6$ by Fermat's Little Theorem).*

## 3. Worked answers

**1. Exponential systems**

- (a) $9^x=27^y$, $8^y=16^z$: $2x=3y$ and $3y=4z$; set $=12k\implies x=6k,y=4k,z=3k\implies\boxed{x:y:z=6:4:3,\ x/z=2}$
- (b) $8^x=2^{y+2}$, $16^{3x-y}=4^y$: $3x=y+2$ and $4(3x-y)=2y\implies y=2x\implies\boxed{x=2,\ y=4}$

**2. Fractional powers, nested radical, and complex powers**

- (a) $x^{2/3}+x^{-2/3}=\frac{17}{4}$: let $u=x^{2/3}>0\implies 4u^2-17u+4=0\implies u=4,\frac{1}{4}\implies\boxed{x\in\left{-8,-\frac{1}{8},\frac{1}{8},8\right}}$
- (b) $2x=\sqrt{2-\sqrt{2-\cdots}}$: $y=2x\ge 0\implies y^2+y-2=0\implies y=1$ (reject $-2$)$\implies\boxed{x=\frac{1}{2}}$
- (c) $(1+i)^9=\left((1+i)^2\right)^4(1+i)=(2i)^4(1+i)=16(1+i)=\boxed{16+16i}$

**3. Characteristic and mantissa**

- (a) $\log_{10}(0.0071)=-2.148742\implies C=\lfloor -2.148742\rfloor=-3$, $M=-2.148742-(-3)=\boxed{C=-3,\ M=0.851258}$
- (b) $\ln(0.00055)=-7.505592\implies C=\lfloor -7.505592\rfloor=-8$, $M=-7.505592-(-8)=\boxed{C=-8,\ M=0.494408}$

**4. Exponential and logarithmic equations**

- (a) $38.5^x=6.5^{x-2}$: $x\ln(38.5)=(x-2)\ln(6.5)\implies x=\frac{-2\ln(6.5)}{\ln(38.5)-\ln(6.5)}=\boxed{-2.1045}$
- (b) $x^{3\log_{10}x}=100x$ ($x>0$): $u=\log_{10}x\implies 3u^2-u-2=0\implies u=1,-\frac{2}{3}\implies\boxed{x=10,\ x=10^{-2/3}\approx 0.2154}$
- (c) $\log(x^2+3x)+\log(5x)=1+\log(2x)$ ($x>0$): $x^2+3x-4=0\implies x=1,-4$; reject $-4\implies\boxed{x=1}$
- (d) $\log_3(x^2-8x)=2$: $x^2-8x-9=0\implies (x-9)(x+1)=0$; both give $x^2-8x=9>0\implies\boxed{x=9,\ x=-1}$

**5. Binomial terms and unknown $n$**

- (a) Constant term of $\left(x^2-\frac{1}{2x}\right)^9$: $18-3r=0\implies r=6$ (7th term); $T_7=\binom{9}{6}\left(-\frac{1}{2}\right)^6=\boxed{\frac{21}{16}=1.3125}$
- (b) Middle term of $(e^x+e^{-x})^8$: $r=4$ (5th term); $T_5=\binom{8}{4}e^{4x}e^{-4x}=\boxed{70}$
- (c) Equal $x^7$ and $x^8$ coefficients in $\left(2+\frac{x}{3}\right)^n$: $\binom{n}{7}2^{n-7}3^{-7}=\binom{n}{8}2^{n-8}3^{-8}\implies 6=\frac{n-7}{8}\implies\boxed{n=55}$

**6. Coefficient sums, exponent sum, and multinomial**

- (a) $(x+2)^6$: $P(1)=3^6=729$, $P(0)=2^6=64\implies\boxed{\text{Total}=729,\ \text{Variable-only}=665}$
- (b) $(2x-1)^{20}$: $P(1)=1$, $P(0)=1\implies\boxed{\text{Total}=1,\ \text{Variable-only}=0}$
- (c) Sum of exponents in $(3x^3+2y^4)^{12}$: $S_{\text{exp}}=(3+4)\frac{12(13)}{2}=\boxed{546}$
- (d) $(2x+3y-z)^5$: $x^2y^2z$ coeff $=\frac{5!}{2!2!1!}(2)^2(3)^2(-1)=\boxed{-1080}$; terms $=\binom{7}{2}=\boxed{21}$

**7. GCF/LCM, modular cycles, and bases**

- (a) Tankers $825\ \text{L}=3\cdot 5^2\cdot 11$ and $675\ \text{L}=3^3\cdot 5^2$: $\mathrm{GCF}=3\cdot 5^2=\boxed{75\ \text{L}}$
- (b) Steps $75\ \text{cm},80\ \text{cm},90\ \text{cm}$: $\mathrm{LCM}=2^4\cdot 3^2\cdot 5^2=\boxed{3600\ \text{cm}=36\ \text{m}}$; $\mathrm{LCM}(1..15)=\boxed{360{,}360}$
- (c) Last digit of $7^{2026}$: period $4$, $2026=4(506)+2\implies 7^2\equiv\boxed{9}\pmod{10}$
- (d) Remainder of $3^{100}\div 7$: $3^6\equiv 1\pmod{7}$, $100=6(16)+4\implies 3^4=81\equiv\boxed{4}\pmod{7}$
- (e) $0.099099\dots=\frac{99}{999}=\boxed{\frac{11}{111}}$; $2026_{10}=\boxed{120A_{12}}$; $101101.101_2=\boxed{45.625_{10}}$

## 4. Traps

1. **Multiplying negative radicands directly:** $\sqrt{-7}\sqrt{-10}=i^2\sqrt{70}=-\sqrt{70}$, not $+\sqrt{70}$.
2. **Negative mantissa:** For $\log_{10}(0.0071)=-2.14874$, floor to $C=-3$ and $M=+0.85126$; never report $M=-0.14874$.
3. **Scientific-notation rule on $\ln N$:** The power of $10$ gives the characteristic only for $\log_{10}N$, never for $\ln N$.
4. **Power-tower grouping in logs:** $\log((x^x)^x)=x^2\log x$, whereas $\log(x^{(x^x)})=x^x\log x$.
5. **Log domain checks:** Combining logs can add extraneous roots, yet negative $x$ stays valid if every original argument stays positive (e.g., $\log_3(x^2-8x)=2$ at $x=-1$).
6. **Binomial index and sign:** The $k$-th term uses $r=k-1$, and any minus sign stays inside $(-B)^r$.
7. **Sum of coefficients with a constant:** Compute both $P(1)$ and $P(1)-P(0)$ and match the exam choices.[^5]
8. **Three-number GCF/LCM product:** $\mathrm{GCF}\cdot\mathrm{LCM}=AB$ holds for two integers only; use prime exponents for three or more.
9. **GCF vs. LCM wording:** Largest equal container/piece uses GCF; synchronizing cycles uses LCM (bulbs flashing every $10\ \text{s},15\ \text{s},20\ \text{s}$ match every $60\ \text{s}$).[^6]
10. **Leading vs. trailing zeros:** $0.00300$ has $3$ significant figures (leading zeros excluded, decimal trailing zeros included).
11. **$1$ and $0^0$:** $1$ is neither prime nor composite; $0^0$ is indeterminate in limits and $1$ in combinatorics.

[^1]: *LESSON-01 ALGEBRA*, Slide 241 prints $F_p=2^p+1$, a misprint for $F_n=2^{2^n}+1$.

[^2]: *LESSON-01 ALGEBRA*, Slide 91 states all perfect numbers are even; strictly, all known perfect numbers are even and odd perfect numbers remain an open problem.

[^3]: *DAY 1 - ALGEBRA 1*, #13 poses $x^{x^{x^{\cdots}}}=5$ and keys $x=5^{1/5}\approx 1.379730$. Board questions accept formal self-substitution $x=k^{1/k}$, though Euler's theorem restricts real convergence to $e^{-1}\le k\le e$.

[^4]: Capote & Mandawe includes the constant term ($P(1)$), whereas Philippine review decks (*DAY 2 - ALGEBRA 2*, #3A and #3B) subtract $P(0)$ for variable-term coefficients only.

[^5]: Capote & Mandawe includes the constant term ($P(1)$), whereas Philippine review decks (*DAY 2 - ALGEBRA 2*, #3A and #3B) subtract $P(0)$ for variable-term coefficients only.

[^6]: *DAY 1 - ALGEBRA 1*, #11 prints choices $1000,2000,3000,4000$ for bulbs flashing every $10\ \text{s},15\ \text{s},20\ \text{s}$; the correct answer is $\mathrm{LCM}(10,15,20)=60\ \text{s}$.
