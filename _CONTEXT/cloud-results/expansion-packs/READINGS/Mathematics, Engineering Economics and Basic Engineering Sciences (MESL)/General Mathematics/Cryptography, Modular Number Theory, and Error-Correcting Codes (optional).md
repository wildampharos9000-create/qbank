---
type: reading-pack
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: General Mathematics
topic: "Algebra & equations"
subtopic:
  - "Numbers & number theory"
board-subject: MESL
status: unread
optional: true
sources:
  - "Paar, Pelzl & Güneysu, Understanding Cryptography, 2nd ed. (Springer, 2024)"
  - "Stallings, Cryptography and Network Security, 8th ed. (Pearson, 2021)"
  - "IETF RFC 8017: PKCS #1: RSA Cryptography Specifications v2.2 (2016)"
  - "Hamming, Error Detecting and Error Correcting Codes, Bell Syst. Tech. J. 29(2), pp. 147-160 (1950)"
  - "Lin & Costello, Error Control Coding, 2nd ed. (Pearson, 2004)"
tags:
  - reading-pack
  - mesl
  - general-mathematics
  - optional
  - cryptography
  - modular-arithmetic
  - number-theory
  - error-correcting-codes
needs:
  - "[[Logarithms, Exponents, Binomial Theorem, and Number Theory]]"
---

# Cryptography, Modular Number Theory, and Error-Correcting Codes (optional)

> [!abstract] Overview
> This optional pack extends the discrete number theory from [[Logarithms, Exponents, Binomial Theorem, and Number Theory]] into two applied engineering domains: public-key cryptography and error-correcting codes. Section 1 develops the Extended Euclidean Algorithm, modular inverses, and the Chinese Remainder Theorem. Section 2 generalizes Fermat's Little Theorem via Euler's totient function and introduces binary modular exponentiation as a practical one-way computation. Section 3 constructs Diffie-Hellman key exchange and the RSA cryptosystem from those modular engines. Section 4 moves to binary vector spaces over $\mathrm{GF}(2)$, Hamming distance bounds, Hamming $(7, 4)$ syndrome decoding, and Cyclic Redundancy Checks (CRC).

**Sources.** Paar, Pelzl & Güneysu, *Understanding Cryptography*, 2nd ed. (Springer, 2024); Stallings, *Cryptography and Network Security*, 8th ed. (Pearson, 2021); IETF RFC 8017 (*PKCS #1 v2.2*, 2016); Hamming, "Error Detecting and Error Correcting Codes," *Bell System Technical Journal* 29(2), pp. 147-160 (1950); and Lin & Costello, *Error Control Coding*, 2nd ed. (Pearson, 2004).

**How to read this pack.** Sections 1 through 3 form one continuous number-theory chain: division with remainder leads to modular inverses, inverses and Euler's theorem power RSA encryption and decryption, and fast squaring makes large-exponent arithmetic tractable. Section 4 shifts from integer remainders modulo $n$ to bit-wise arithmetic modulo $2$, where XOR replaces ordinary addition and geometric distance replaces prime factorization. Work the six folded self-checks in Section 5 before reading their solutions, then review the recognition patterns in the Board-Exam Solving Guide.

**Assumed background.** You should already be comfortable with prime factorization, $\mathrm{GCF}$ ($\gcd$), $\mathrm{LCM}$, modular congruence $a \equiv b \pmod{m}$, binary/hexadecimal number bases, and Fermat's Little Theorem ($a^{p-1} \equiv 1 \pmod{p}$) from [[Logarithms, Exponents, Binomial Theorem, and Number Theory]].

---

## 1. Euclidean algorithm, modular inverses, and the Chinese Remainder Theorem

In ordinary rational arithmetic, every nonzero number $a$ has a reciprocal $1/a$, so solving $ax = b$ takes one division. Inside the finite integer ring $\mathbb{Z}_m = \{0, 1, \dots, m - 1\}$, division is not automatically available. If $a$ and the modulus $m$ share a factor $g > 1$, multiplying $a$ by any element of $\mathbb{Z}_m$ can only produce multiples of $g$, so $ax \equiv 1 \pmod{m}$ has no solution at all. An element $a \in \mathbb{Z}_m$ has a multiplicative inverse modulo $m$ if and only if $a$ and $m$ are coprime: $\gcd(a, m) = 1$.

> [!info] Multiplicative Inverse Modulo $m$
> An integer $x$ is the **multiplicative inverse** of $a$ modulo $m$, written $a^{-1} \bmod m$, if:
> $$a x \equiv 1 \pmod{m}$$
> A unique inverse exists in $\{0, 1, \dots, m - 1\}$ if and only if $\gcd(a, m) = 1$. When $m = p$ is prime, every nonzero residue $1, 2, \dots, p - 1$ has an inverse. *(Paar, Pelzl & Güneysu, Ch. 1 & Ch. 6)*

> [!tip] Quick fact
> **Zero-divisors block inverses in composite moduli.** In $\mathbb{Z}_6$, $2 \times 3 = 6 \equiv 0 \pmod{6}$, so neither $2$ nor $3$ can have a multiplicative inverse. Only the $\phi(6) = 2$ residues coprime to $6$, namely $1$ and $5$, are invertible ($1^2 \equiv 1$ and $5^2 = 25 \equiv 1 \pmod{6}$).

The **Euclidean Algorithm** computes $\gcd(a, b)$ without factoring either integer, which matters when $a$ and $b$ have hundreds of digits. It relies on one invariance property: for any division $a = q b + r$, any common divisor of $a$ and $b$ also divides $r = a - q b$, so $\gcd(a, b) = \gcd(b, r)$. Repeating the division until the remainder reaches $0$ leaves the last nonzero remainder as $\gcd(a, b)$.

Reversing those division steps (**Extended Euclidean Algorithm**, or EEA) expresses the greatest common divisor as an integer linear combination (**Bézout's identity**):
$$\gcd(a, b) = s \cdot a + t \cdot b$$
When $\gcd(a, m) = 1$, Bézout's identity becomes $s \cdot a + t \cdot m = 1$. Reducing both sides modulo $m$ eliminates the $t \cdot m$ term and leaves $s \cdot a \equiv 1 \pmod{m}$, so $s \bmod m$ is the exact inverse $a^{-1} \bmod m$.

![[cmnt-01-eea-modular-inverse.webp|480]]
*Figure 1. Left: Extended Euclidean Algorithm forward division and back-substitution solving $17^{-1} \equiv 38 \pmod{43}$. Right: Every nonzero element in $\mathbb{Z}_7$ has an inverse, whereas $\mathbb{Z}_6$ splits into invertible units $\{1, 5\}$ and zero-divisors $\{2, 3, 4\}$.*

> [!example] Example 1.1: Modular Inverse and Linear Congruence via EEA
> Find $17^{-1} \bmod 43$, then solve the linear congruence $17x \equiv 5 \pmod{43}$.
>
> **Step 1: Run the forward Euclidean division for $(43, 17)$.**
> $$43 = 2(17) + 9$$
> $$17 = 1(9) + 8$$
> $$9 = 1(8) + 1$$
> $$8 = 8(1) + 0 \implies \gcd(43, 17) = 1$$
>
> **Step 2: Back-substitute from the remainder $1$ up to $43$ and $17$.**
> $$1 = 9 - 1(8)$$
> Substitute $8 = 17 - 1(9)$:
> $$1 = 9 - 1(17 - 9) = 2(9) - 17$$
> Substitute $9 = 43 - 2(17)$:
> $$1 = 2(43 - 2 \cdot 17) - 17 = 2(43) - 5(17)$$
>
> **Step 3: Reduce modulo $43$ to extract $17^{-1}$.**
> $$-5(17) \equiv 1 \pmod{43} \implies 17^{-1} \equiv -5 + 43 = 38 \pmod{43}$$
> Check: $17 \times 38 = 646 = 15(43) + 1 \equiv 1 \pmod{43}$.
>
> **Step 4: Solve $17x \equiv 5 \pmod{43}$ by multiplying both sides by $38$.**
> $$x \equiv 5 \times 38 = 190 \pmod{43}$$
> Divide $190$ by $43$: $190 = 4(43) + 18$, so $x \equiv 18 \pmod{43}$.
> Check: $17 \times 18 = 306 = 7(43) + 5 \equiv 5 \pmod{43}$.
>
> > [!success] Answer
> > $17^{-1} \equiv 38 \pmod{43}$ and $x \equiv 18 \pmod{43}$.

### 1.1 The Chinese Remainder Theorem (CRT)

When a single unknown integer $x$ must satisfy several congruences simultaneously across pairwise coprime moduli, the **Chinese Remainder Theorem** guarantees a unique solution modulo the product of those moduli.

> [!info] Chinese Remainder Theorem (CRT)
> Let $m_1, m_2, \dots, m_k$ be pairwise coprime positive integers ($\gcd(m_i, m_j) = 1$ for $i \neq j$), and let $M = \prod_{i=1}^{k} m_i$. The system
> $$x \equiv a_1 \pmod{m_1}, \quad x \equiv a_2 \pmod{m_2}, \quad \dots, \quad x \equiv a_k \pmod{m_k}$$
> has a unique solution modulo $M$ constructed by:
> $$x \equiv \sum_{i=1}^{k} a_i M_i y_i \pmod{M}, \qquad \text{where } M_i = \frac{M}{m_i} \text{ and } y_i \equiv M_i^{-1} \pmod{m_i}$$
> *(Stallings, Ch. 2; IETF RFC 8017, Sec. 3.2)*

Each term $a_i M_i y_i$ acts like an orthogonal basis component: $M_i$ is divisible by every modulus *except* $m_i$ (so the $i$-th term vanishes modulo all $m_j$ for $j \neq i$), while $M_i y_i \equiv 1 \pmod{m_i}$ forces the $i$-th term to reduce to $a_i$ modulo $m_i$. In cryptographic hardware and RFC 8017, CRT splits a single large RSA decryption modulo $n = pq$ into two half-bit-length exponentiations modulo $p$ and $q$. That split cuts computation time roughly by a factor of $4$.

> [!example] Example 1.2: Solving a Three-Modulus CRT System
> Find the smallest nonnegative integer $x$ satisfying:
> $$x \equiv 2 \pmod{3}, \qquad x \equiv 3 \pmod{5}, \qquad x \equiv 2 \pmod{7}$$
>
> **Step 1: Compute the total modulus $M$ and partial products $M_i = M / m_i$.**
> $$M = 3 \times 5 \times 7 = 105$$
> $$M_1 = \frac{105}{3} = 35, \qquad M_2 = \frac{105}{5} = 21, \qquad M_3 = \frac{105}{7} = 15$$
>
> **Step 2: Find each inverse $y_i \equiv M_i^{-1} \pmod{m_i}$.**
> - $35 \equiv 2 \pmod{3} \implies 2 y_1 \equiv 1 \pmod{3} \implies y_1 = 2$ (since $2 \times 2 = 4 \equiv 1 \pmod{3}$).
> - $21 \equiv 1 \pmod{5} \implies 1 y_2 \equiv 1 \pmod{5} \implies y_2 = 1$.
> - $15 \equiv 1 \pmod{7} \implies 1 y_3 \equiv 1 \pmod{7} \implies y_3 = 1$.
>
> **Step 3: Sum the weighted terms and reduce modulo $105$.**
> $$x \equiv (2)(35)(2) + (3)(21)(1) + (2)(15)(1) = 140 + 63 + 30 = 233 \pmod{105}$$
> Divide $233$ by $105$: $233 = 2(105) + 23$, so $x \equiv 23 \pmod{105}$.
> Check: $23 \bmod 3 = 2$, $23 \bmod 5 = 3$, and $23 \bmod 7 = 2$.
>
> > [!success] Answer
> > $x = 23$ (unique solution modulo $105$).

---

## 2. Euler's totient, modular exponentiation, and one-way functions

Fermat's Little Theorem from [[Logarithms, Exponents, Binomial Theorem, and Number Theory]] states that $a^{p-1} \equiv 1 \pmod{p}$ when $p$ is prime and $p \nmid a$. Public-key systems such as RSA operate modulo a *composite* integer $n = pq$, where Fermat's Little Theorem does not apply directly because $n$ has zero-divisors. To generalize the cycle length from primes to arbitrary integers $n$, we count how many integers in $\{1, 2, \dots, n\}$ are coprime to $n$.

> [!info] Euler's Totient Function $\phi(n)$ and Euler's Theorem
> For a positive integer $n$ with prime factorization $n = \prod_{i=1}^{k} p_i^{e_i}$, **Euler's totient function** $\phi(n)$ counts the integers in $\{1, 2, \dots, n\}$ coprime to $n$:
> $$\phi(n) = n \prod_{i=1}^{k} \left(1 - \frac{1}{p_i}\right) = \prod_{i=1}^{k} p_i^{e_i - 1}(p_i - 1)$$
> For two distinct primes $p$ and $q$ ($n = pq$):
> $$\phi(pq) = (p - 1)(q - 1)$$
> **Euler's Theorem:** If $\gcd(a, n) = 1$, then:
> $$a^{\phi(n)} \equiv 1 \pmod{n}$$
> *(Paar, Pelzl & Güneysu, Ch. 6; Stallings, Ch. 2)*

> [!tip] Quick fact
> **Totient values and prime factorization.** Computing $\phi(n)$ is immediate once you know the prime factors of $n$, and it reduces to $p - 1$ when $n = p$ is prime. For large $n = pq$ (such as a 2048-bit RSA modulus), finding $\phi(n)$ without knowing $p$ and $q$ is computationally equivalent to factoring $n$.

Because $\phi(n)$ gives the period (or a multiple of the period) of powers of $a$ modulo $n$ whenever $\gcd(a, n) = 1$, any huge exponent $k$ can be reduced modulo $\phi(n)$ before computing the power:
$$a^k \equiv a^{k \bmod \phi(n)} \pmod{n} \qquad (\text{when } \gcd(a, n) = 1)$$

> [!example] Example 2.1: Computing $\phi(n)$ and Reducing a Large Modular Power
> (a) Compute $\phi(360)$.
> (b) Find the last two digits of $3^{2025}$, which is $3^{2025} \bmod 100$.
>
> **(a) Totient of $360$:**
> Factor $360 = 2^3 \cdot 3^2 \cdot 5^1$:
> $$\phi(360) = 360 \left(1 - \frac{1}{2}\right)\left(1 - \frac{1}{3}\right)\left(1 - \frac{1}{5}\right) = 360 \cdot \frac{1}{2} \cdot \frac{2}{3} \cdot \frac{4}{5} = 96$$
>
> **(b) Last two digits of $3^{2025}$:**
> Factor $100 = 2^2 \cdot 5^2$, so $\phi(100) = 100(1 - 1/2)(1 - 1/5) = 40$.
> Since $\gcd(3, 100) = 1$, Euler's Theorem gives $3^{40} \equiv 1 \pmod{100}$.
> Reduce the exponent modulo $40$:
> $$2025 = 40(50) + 25 \implies 3^{2025} \equiv 3^{25} \pmod{100}$$
> Compute $3^{25} \bmod 100$ by repeated squaring:
> $$3^2 = 9, \quad 3^4 = 81, \quad 3^8 = 81^2 = 6561 \equiv 61, \quad 3^{16} \equiv 61^2 = 3721 \equiv 21 \pmod{100}$$
> Multiply the powers for $25 = 16 + 8 + 1$:
> $$3^{25} = 3^{16} \cdot 3^8 \cdot 3^1 \equiv 21 \cdot 61 \cdot 3 = 1281 \cdot 3 \equiv 81 \cdot 3 = 243 \equiv 43 \pmod{100}$$
>
> > [!success] Answer
> > (a) $\phi(360) = 96$. (b) $3^{2025} \equiv 43 \pmod{100}$ (last two digits are $43$).

### 2.1 Binary modular exponentiation (square-and-multiply)

Multiplying $a$ by itself $e - 1$ times to evaluate $a^e \bmod n$ fails completely for cryptographic exponents with hundreds of digits: even a $2^{128}$ loop would outlast the age of the universe. **Square-and-multiply** (binary exponentiation) writes the exponent $e$ in base $2$ and reaches $a^e \bmod n$ in at most $2 \lfloor \log_2 e \rfloor$ modular multiplications. For a 2048-bit exponent, that takes roughly $3{,}000$ operations instead of $2^{2048}$.

![[cmnt-02-square-and-multiply.webp|480]]
*Figure 2. Square-and-multiply evaluation of $5^{117} \bmod 19$ using $117 = (1110101)_2$. Only the residues at $1$-bits ($k = 0, 2, 4, 5, 6$) enter the running product.*

> [!example] Example 2.2: Fast Modular Exponentiation via Square-and-Multiply
> Evaluate $5^{117} \bmod 19$ using binary exponentiation.
>
> **Step 1: Write $117$ in binary.**
> $$117 = 64 + 32 + 16 + 4 + 1 = 2^6 + 2^5 + 2^4 + 2^2 + 2^0 = (1110101)_2$$
>
> **Step 2: Generate the squaring table modulo $19$.**
> $$5^1 \equiv 5 \pmod{19}$$
> $$5^2 \equiv 5^2 = 25 \equiv 6 \pmod{19}$$
> $$5^4 \equiv 6^2 = 36 \equiv 17 \pmod{19}$$
> $$5^8 \equiv 17^2 = 289 \equiv 4 \pmod{19} \qquad (289 = 15 \cdot 19 + 4)$$
> $$5^{16} \equiv 4^2 = 16 \pmod{19}$$
> $$5^{32} \equiv 16^2 = 256 \equiv 9 \pmod{19} \qquad (256 = 13 \cdot 19 + 9)$$
> $$5^{64} \equiv 9^2 = 81 \equiv 5 \pmod{19} \qquad (81 = 4 \cdot 19 + 5)$$
>
> **Step 3: Multiply the residues matching the $1$-bits ($5^1, 5^4, 5^{16}, 5^{32}, 5^{64}$).**
> $$5^1 \cdot 5^4 \equiv 5 \cdot 17 = 85 \equiv 9 \pmod{19}$$
> $$9 \cdot 5^{16} \equiv 9 \cdot 16 = 144 \equiv 11 \pmod{19}$$
> $$11 \cdot 5^{32} \equiv 11 \cdot 9 = 99 \equiv 4 \pmod{19}$$
> $$4 \cdot 5^{64} \equiv 4 \cdot 5 = 20 \equiv 1 \pmod{19}$$
>
> > [!success] Answer
> > $5^{117} \equiv 1 \pmod{19}$.

Fast modular exponentiation creates the computational asymmetry behind public-key cryptography:
- **Forward direction (easy):** Given $g$, $x$, and $p$, computing $y = g^x \bmod p$ runs in $O(\log x)$ steps via square-and-multiply.
- **Reverse direction (hard):** Given $g$, $y$, and a large prime $p$, recovering $x$ such that $g^x \equiv y \pmod{p}$ is the **Discrete Logarithm Problem (DLP)**. Unlike continuous real logarithms in $\mathbb{R}$, modular wrapping destroys monotonicity, so no known classical algorithm solves DLP in polynomial time.

---

## 3. Public-key cryptography: Diffie-Hellman and RSA

Symmetric ciphers (such as AES) encrypt and decrypt with the same shared key, which creates a bootstrap problem: two parties who have never met must somehow agree on that secret key over an untrusted network. Public-key cryptography resolves this by separating the mathematical operations into public parameters and private trapdoors.

### 3.1 Diffie-Hellman key exchange

Proposed by Whitfield Diffie and Martin Hellman in 1976, **Diffie-Hellman key exchange** lets Alice and Bob establish a shared secret over a completely public channel without ever transmitting the secret itself:

1. **Public setup:** Agree on a large prime $p$ and a generator (primitive root) $g \in \{2, \dots, p - 2\}$.
2. **Private choices:** Alice picks a secret integer $a$; Bob picks a secret integer $b$.
3. **Public exchange:** Alice sends $A = g^a \bmod p$ to Bob; Bob sends $B = g^b \bmod p$ to Alice.
4. **Shared secret:** Alice computes $s = B^a \bmod p = (g^b)^a \bmod p$, and Bob computes $s = A^b \bmod p = (g^a)^b \bmod p$.

Both parties arrive at $s = g^{ab} \bmod p$. An eavesdropper observes $(p, g, A, B)$ on the wire, but without solving the Discrete Logarithm Problem to extract $a$ or $b$, computing $g^{ab} \bmod p$ is intractable for standard 2048-bit (or elliptic-curve) parameters.

> [!example] Example 3.1: Diffie-Hellman Key Agreement
> Alice and Bob use public parameters $p = 23$ and $g = 5$. Alice chooses private key $a = 6$, and Bob chooses private key $b = 15$. Find the public values $A$ and $B$ and verify their shared secret $s$.
>
> **Step 1: Compute Alice's public value $A = 5^6 \bmod 23$.**
> $$5^2 = 25 \equiv 2 \pmod{23}$$
> $$5^4 \equiv 2^2 = 4 \pmod{23}$$
> $$A = 5^6 = 5^4 \cdot 5^2 \equiv 4 \cdot 2 = 8 \pmod{23}$$
>
> **Step 2: Compute Bob's public value $B = 5^{15} \bmod 23$.**
> $$5^8 \equiv 4^2 = 16 \pmod{23}$$
> $$B = 5^{15} = 5^8 \cdot 5^4 \cdot 5^2 \cdot 5^1 \equiv 16 \cdot 4 \cdot 2 \cdot 5 = 640 \pmod{23}$$
> Divide $640$ by $23$: $640 = 27(23) + 19$, so $B = 19$.
>
> **Step 3: Compute the shared secret $s$ on both sides.**
> - Alice computes $s = B^a \bmod 23 = 19^6 \bmod 23$:
> $$19 \equiv -4 \pmod{23} \implies 19^2 \equiv (-4)^2 = 16 \pmod{23}$$
> $$19^6 = (19^2)^3 \equiv 16^3 = 4096 \pmod{23}$$
> Since $4096 = 178(23) + 2$, Alice gets $s = 2$.
> - Bob computes $s = A^b \bmod 23 = 8^{15} \bmod 23$:
> $$8^2 = 64 \equiv 18 \equiv -5, \quad 8^4 \equiv (-5)^2 = 25 \equiv 2, \quad 8^8 \equiv 2^2 = 4 \pmod{23}$$
> $$8^{15} = 8^8 \cdot 8^4 \cdot 8^2 \cdot 8^1 \equiv 4 \cdot 2 \cdot 18 \cdot 8 = 1152 \pmod{23}$$
> Since $1152 = 50(23) + 2$, Bob also gets $s = 2$.
>
> > [!success] Answer
> > Public keys: $A = 8$ and $B = 19$; shared secret: $s = 2$.

### 3.2 The RSA cryptosystem

Whereas Diffie-Hellman establishes a shared key, **RSA** (Rivest, Shamir, and Adleman, 1977; standardized in IETF RFC 8017) provides both public-key encryption and digital signatures using a trapdoor permutation modulo $n = pq$.

> [!info] RSA Key Generation, Encryption, and Decryption
> 1. **Key generation:** Choose two distinct large primes $p$ and $q$, compute $n = pq$, and compute $\phi(n) = (p - 1)(q - 1)$. Pick a public exponent $e$ with $1 < e < \phi(n)$ and $\gcd(e, \phi(n)) = 1$. Compute the private exponent $d \equiv e^{-1} \pmod{\phi(n)}$ via the Extended Euclidean Algorithm.
>    - **Public key:** $(n, e)$
>    - **Private key:** $(p, q, d)$
> 2. **Encryption (of plaintext integer $0 \le m < n$):**
>    $$c \equiv m^e \pmod{n}$$
> 3. **Decryption:**
>    $$m \equiv c^d \pmod{n}$$
> *(IETF RFC 8017, Sec. 3 & Sec. 5; Paar, Pelzl & Güneysu, Ch. 7)*

Why does decryption recover $m$? Because $ed \equiv 1 \pmod{\phi(n)}$, there exists an integer $k$ such that $ed = 1 + k \phi(n)$. Whenever $\gcd(m, n) = 1$, Euler's Theorem guarantees:
$$c^d \equiv (m^e)^d = m^{1 + k\phi(n)} = m \cdot \left(m^{\phi(n)}\right)^k \equiv m \cdot 1^k = m \pmod{n}$$
Even in the rare case where $m$ is a multiple of $p$ or $q$, applying Fermat's Little Theorem modulo $p$ and $q$ separately and combining via CRT proves $m^{ed} \equiv m \pmod{n}$ for **every** $m \in \mathbb{Z}_n$.

> [!tip] Quick fact
> **Why $e = 65{,}537$ and why padding is mandatory.** Real-world RSA implementations almost always set $e = 65{,}537 = 2^{16} + 1$, which is the Fermat prime $F_4$ from [[Logarithms, Exponents, Binomial Theorem, and Number Theory]]. In binary, $65{,}537 = (10000000000000001)_2$ has only two $1$-bits, so encryption needs just $16$ squarings and $1$ multiplication. Furthermore, textbook RSA ($c = m^e \bmod n$) is deterministic and leaks structure, so RFC 8017 requires randomized padding (RSA-OAEP for encryption, RSA-PSS for signatures) and a minimum modulus of $2048$ bits for modern security.

![[cmnt-03-rsa-dh-flow.webp|480]]
*Figure 3. Protocol flows for Diffie-Hellman key exchange ($p = 23, g = 5$) and RSA encryption/decryption ($n = 187, e = 7, d = 23$) across an untrusted channel.*

> [!example] Example 3.2: Complete RSA Key Generation, Encryption, and CRT Decryption
> Construct an RSA key pair from $p = 11$, $q = 17$, and public exponent $e = 7$. Encrypt plaintext $m = 88$, then verify decryption both directly and via the RFC 8017 CRT method.
>
> **Step 1: Compute modulus $n$, totient $\phi(n)$, and private exponent $d$.**
> $$n = p \cdot q = 11 \times 17 = 187$$
> $$\phi(187) = (11 - 1)(17 - 1) = 10 \times 16 = 160$$
> Check $\gcd(7, 160) = 1$. Find $d \equiv 7^{-1} \pmod{160}$ using EEA:
> $$160 = 22(7) + 6, \qquad 7 = 1(6) + 1$$
> $$1 = 7 - 1(160 - 22 \cdot 7) = 23(7) - 160 \implies d = 23$$
> Check: $7 \times 23 = 161 = 160 + 1 \equiv 1 \pmod{160}$.
>
> **Step 2: Encrypt $m = 88$ using $c = 88^7 \bmod 187$.**
> $$88^2 = 7744 = 41(187) + 77 \equiv 77 \pmod{187}$$
> $$88^4 \equiv 77^2 = 5929 = 31(187) + 132 \equiv 132 \pmod{187}$$
> $$c = 88^7 = 88^4 \cdot 88^2 \cdot 88^1 \equiv 132 \cdot 77 \cdot 88 \pmod{187}$$
> Reduce $132 \times 77 = 10{,}164 = 54(187) + 66 \equiv 66 \pmod{187}$, then:
> $$66 \times 88 = 5808 = 31(187) + 11 \equiv 11 \pmod{187}$$
>
> **Step 3: Decrypt $c = 11$ via RFC 8017 CRT parameters.**
> Compute $d_p = d \bmod (p - 1) = 23 \bmod 10 = 3$, $d_q = d \bmod (q - 1) = 23 \bmod 16 = 7$, and $q_{\text{inv}} = q^{-1} \bmod p = 17^{-1} \bmod 11 = 6^{-1} \bmod 11 = 2$ (since $6 \times 2 = 12 \equiv 1 \pmod{11}$).
> $$m_1 = c^{d_p} \bmod p = 11^3 \bmod 11 = 0$$
> $$m_2 = c^{d_q} \bmod q = 11^7 \bmod 17$$
> Since $11^2 = 121 \equiv 2 \pmod{17}$, $11^4 \equiv 4 \pmod{17}$, so $11^7 = 11^4 \cdot 11^2 \cdot 11 \equiv 4 \cdot 2 \cdot 11 = 88 \equiv 3 \pmod{17}$.
> Recombine:
> $$h = q_{\text{inv}}(m_1 - m_2) \bmod p = 2(0 - 3) \bmod 11 = -6 \bmod 11 = 5$$
> $$m = m_2 + h \cdot q = 3 + 5(17) = 88$$
>
> > [!success] Answer
> > Private key $d = 23$, ciphertext $c = 11$, and decrypted plaintext $m = 88$.

---

## 4. Error-detecting and error-correcting codes

Every physical communication link and memory chip is noisy: thermal noise on a copper line, multipath fading on a wireless link, or an alpha-particle strike in RAM can flip a stored `0` into a `1` or vice versa. If you transmit raw $k$-bit messages directly, every $2^k$ bit pattern is valid, so a single flipped bit turns one valid message into another without any warning. **Channel coding** adds $r = n - k$ structured parity bits to form $n$-bit **codewords** so that single or burst bit flips land *outside* the valid codeword set, letting the receiver detect or repair the corruption without asking for a retransmission.

### 4.1 Hamming distance and error bounds

Treat each $n$-bit word as a vertex on the $n$-dimensional unit hypercube $\mathbb{F}_2^n$, where component-wise addition is XOR ($\oplus$, addition modulo $2$ with no carries).

> [!info] Hamming Weight, Hamming Distance, and Code Rate
> - The **Hamming weight** $w(x)$ of a binary vector $x \in \mathbb{F}_2^n$ is the number of nonzero (`1`) coordinates in $x$.
> - The **Hamming distance** $d(x, y) = w(x \oplus y)$ is the number of bit positions in which $x$ and $y$ differ.
> - The **minimum distance** $d_{\min}$ of a code $C$ is the smallest Hamming distance between any two distinct codewords: $d_{\min} = \min_{x \neq y \in C} d(x, y)$.
> - The **code rate** is $R = k / n$ (dimensionless ratio of information bits $k$ to transmitted block length $n$).
> *(Hamming 1950, pp. 155-156; Lin & Costello, Ch. 3)*

Think geometrically on the $n$-cube: each single-bit error moves a transmitted codeword along one edge to an adjacent vertex. To **detect** up to $e_d$ bit errors, no pattern of $1, 2, \dots, e_d$ flips may reach another valid codeword, which requires $d_{\min} \ge e_d + 1$, so:
$$e_d = d_{\min} - 1$$
To **correct** up to $t$ bit errors by nearest-neighbor decoding, the Hamming spheres of radius $t$ centered on distinct codewords must not overlap, which requires $d_{\min} \ge 2t + 1$, so:
$$t = \left\lfloor \frac{d_{\min} - 1}{2} \right\rfloor$$

> [!tip] Quick fact
> **Benchmark codes by $d_{\min}$.** Adding a single even-parity bit gives $d_{\min} = 2$: it detects $1$ error ($2 - 1 = 1$) and corrects $0$ ($\lfloor 1/2 \rfloor = 0$). Repeating each bit three times (`000` and `111`) gives $d_{\min} = 3$: it detects $2$ errors or corrects $1$ error at rate $R = 1/3$. For any $t$-error-correcting binary code of length $n$ and $2^k$ codewords, the **Hamming (sphere-packing) bound** requires:
> $$2^k \sum_{i=0}^{t} \binom{n}{i} \le 2^n$$

### 4.2 Hamming $(7, 4)$ single-error-correcting code

In 1950, Richard Hamming designed a family of **perfect** single-error-correcting codes ($t = 1$, $d_{\min} = 3$) that pack the $n$-cube with zero wasted vertices: $2^k (1 + n) = 2^n$, which forces $n = 2^r - 1$ and $k = 2^r - r - 1$ for $r \ge 2$ parity bits. For $r = 3$, this produces the **Hamming $(7, 4)$ code** ($n = 7$ transmitted bits carrying $k = 4$ data bits, rate $R = 4/7 \approx 57.1\%$).

Hamming placed the three parity bits at power-of-two positions ($1, 2, 4$) and the four data bits at the remaining positions ($3, 5, 6, 7$):
$$\text{Bit positions } 1\text{ through } 7: \quad (p_1,\ p_2,\ d_1,\ p_4,\ d_2,\ d_3,\ d_4)$$
Each parity bit enforces even parity (XOR sum $= 0$) over every position whose binary index has a `1` in that parity bit's place:
- $p_1$ (binary `001`) checks positions $\{1, 3, 5, 7\}$: $p_1 = d_1 \oplus d_2 \oplus d_4$
- $p_2$ (binary `010`) checks positions $\{2, 3, 6, 7\}$: $p_2 = d_1 \oplus d_3 \oplus d_4$
- $p_4$ (binary `100`) checks positions $\{4, 5, 6, 7\}$: $p_4 = d_2 \oplus d_3 \oplus d_4$

In matrix form, the parity-check matrix $H$ lists the binary representations of $1, 2, \dots, 7$ as its columns:
$$H = \begin{bmatrix} 0 & 0 & 0 & 1 & 1 & 1 & 1 \\ 0 & 1 & 1 & 0 & 0 & 1 & 1 \\ 1 & 0 & 1 & 0 & 1 & 0 & 1 \end{bmatrix} \begin{array}{l} \leftarrow s_4 \\ \leftarrow s_2 \\ \leftarrow s_1 \end{array}$$
When a 7-bit word $r$ arrives, the receiver computes the 3-bit **syndrome** $s = H r^T \pmod{2}$. If no error occurred, $s = (0, 0, 0)^T$. If a single bit at position $j \in \{1, \dots, 7\}$ flipped ($r = c \oplus e_j$), then $H r^T = H c^T \oplus H e_j^T = 0 \oplus \text{column } j \text{ of } H$, so the binary number $(s_4 s_2 s_1)_2$ equals the exact 1-based index $j$ of the corrupted bit!

![[cmnt-04-hamming-cube-syndrome.webp|480]]
*Figure 4. Left: 3-bit hypercube for the $(3, 1)$ repetition code showing $d_{\min} = 3$ and disjoint radius-1 spheres. Right: Hamming $(7, 4)$ Venn parity circles for data $1011_2$; flipping position 5 ($d_2$) breaks circles $p_1$ and $p_4$, so the syndrome is $s = 101_2 = 5$.*

> [!example] Example 4.1: Hamming $(7, 4)$ Encoding and Syndrome Decoding
> Encode the 4-bit data word $(d_1, d_2, d_3, d_4) = (1, 0, 1, 1)$ using Hamming $(7, 4)$. Suppose channel noise flips bit position $5$. Compute the syndrome of the received word and recover the original data.
>
> **Step 1: Compute the three even-parity bits.**
> $$p_1 = d_1 \oplus d_2 \oplus d_4 = 1 \oplus 0 \oplus 1 = 0$$
> $$p_2 = d_1 \oplus d_3 \oplus d_4 = 1 \oplus 1 \oplus 1 = 1$$
> $$p_4 = d_2 \oplus d_3 \oplus d_4 = 0 \oplus 1 \oplus 1 = 0$$
> The transmitted 7-bit codeword $(p_1, p_2, d_1, p_4, d_2, d_3, d_4)$ is:
> $$c = 0110011$$
>
> **Step 2: Inject the single-bit error at position $5$ ($d_2$).**
> Flipping the 5th bit from `0` to `1` yields the received word:
> $$r = 0110111$$
>
> **Step 3: Compute the syndrome bits $(s_4, s_2, s_1)$ at the receiver.**
> $$s_1 = r_1 \oplus r_3 \oplus r_5 \oplus r_7 = 0 \oplus 1 \oplus 1 \oplus 1 = 1$$
> $$s_2 = r_2 \oplus r_3 \oplus r_6 \oplus r_7 = 1 \oplus 1 \oplus 1 \oplus 1 = 0$$
> $$s_4 = r_4 \oplus r_5 \oplus r_6 \oplus r_7 = 0 \oplus 1 \oplus 1 \oplus 1 = 1$$
>
> **Step 4: Locate and flip the corrupted bit.**
> Read $(s_4 s_2 s_1)_2 = 101_2 = 5$. Flipping position $5$ of $r = 0110111$ restores $0110011$, and extracting positions $(3, 5, 6, 7)$ recovers $(1, 0, 1, 1)$.
>
> > [!success] Answer
> > Transmitted codeword: `0110011`; received syndrome: $(s_4, s_2, s_1) = (1, 0, 1)_2 = 5$; corrected data: `1011`.

### 4.3 Cyclic Redundancy Checks (CRC) over $\mathrm{GF}(2)[x]$

Single-bit random-error codes like Hamming $(7, 4)$ are standard in ECC RAM, whereas serial communication links (Ethernet, CAN bus, Modbus RTU) suffer **burst errors** where electromagnetic interference corrupts several consecutive bits at once. **Cyclic Redundancy Check (CRC)** codes detect burst errors efficiently by treating an $m$-bit frame as a polynomial over $\mathrm{GF}(2)$ (coefficients in $\{0, 1\}$ with XOR addition and subtraction, no borrows or carries).

Given a data polynomial $D(x)$ and an agreed **generator polynomial** $G(x)$ of degree $r$:
1. Multiply $D(x)$ by $x^r$ (append $r$ zero bits to the right of the data).
2. Divide $x^r D(x)$ by $G(x)$ in $\mathrm{GF}(2)[x]$ using XOR at every subtraction step to obtain the $r$-bit remainder $R(x)$.
3. Transmit the frame $T(x) = x^r D(x) + R(x)$ (which replaces the $r$ trailing zeros with the $r$ bits of $R(x)$).

Because addition and subtraction are identical in $\mathrm{GF}(2)$, $T(x) = x^r D(x) - R(x)$ is an exact multiple of $G(x)$. The receiver divides the incoming frame by $G(x)$: a zero remainder indicates no detectable error, whereas any nonzero remainder signals corruption. Standard industrial generators include CRC-16-Modbus ($x^{16} + x^{15} + x^2 + 1$) and IEEE 802.3 Ethernet CRC-32.

> [!example] Example 4.2: CRC-3 Polynomial Encoding and Error Detection
> Using the generator polynomial $G(x) = x^3 + x + 1$ (`1011`, degree $r = 3$), compute the CRC-3 frame for data bits `110101`. Then verify that flipping the 3rd bit from the left produces a nonzero remainder.
>
> **Step 1: Append $r = 3$ zeros to `110101` to form `110101000`.**
>
> **Step 2: Perform polynomial long division in $\mathrm{GF}(2)$ by `1011` (XOR whenever the leading bit is `1`).**
> - Align `1011` under the first 4 bits `1101`: `1101 XOR 1011 = 0110`. Bring down `0`: `1100`.
> - Align `1011` under `1100`: `1100 XOR 1011 = 0111`. Bring down `1`: `1111`.
> - Align `1011` under `1111`: `1111 XOR 1011 = 0100`. Bring down `0`: `1000`.
> - Align `1011` under `1000`: `1000 XOR 1011 = 0011`. Bring down `0`: `0110`.
> - Leading bit is `0` (shift past `0` to bring down final `0` -> `1100`).
> - Align `1011` under `1100`: `1100 XOR 1011 = 0111`.
>
> The 3-bit remainder is `111`, so the transmitted frame is `110101111`.
>
> **Step 3: Check a corrupted frame with the 3rd bit flipped (`111101111`).**
> Dividing `111101111` by `1011` step-by-step:
> - `1111 XOR 1011 = 0100` -> bring down `0`: `1000`
> - `1000 XOR 1011 = 0011` -> bring down `11`: `111` (padded with `1` -> `1111`)
> - `1111 XOR 1011 = 0100` -> bring down `1`: `1001`
> - `1001 XOR 1011 = 0010` -> bring down `1`: `0101` -> remainder `101` $\neq 000$.
>
> > [!success] Answer
> > CRC remainder: `111`; transmitted frame: `110101111`; corrupted frame remainder: `101` $\neq 0$, so the error is detected.

---

## 5. Self-checks

Work each problem on paper first, then open the folded solution to check your steps.

> [!question]- Self-Check 1: Modular Inverse via EEA
> Find $11^{-1} \bmod 26$.
>
> > [!success]- Answer
> > Forward division: $26 = 2(11) + 4$, $11 = 2(4) + 3$, $4 = 1(3) + 1$.
> > Back-substitution: $1 = 4 - 3 = 4 - (11 - 2 \cdot 4) = 3(4) - 11 = 3(26 - 2 \cdot 11) - 11 = 3(26) - 7(11)$.
> > Thus $11^{-1} \equiv -7 \equiv 19 \pmod{26}$. Check: $11 \times 19 = 209 = 8(26) + 1$.

> [!question]- Self-Check 2: Chinese Remainder Theorem
> Solve the system $x \equiv 1 \pmod{4}$, $x \equiv 2 \pmod{5}$, $x \equiv 3 \pmod{7}$.
>
> > [!success]- Answer
> > $M = 4 \times 5 \times 7 = 140$, with $M_1 = 35$, $M_2 = 28$, $M_3 = 20$.
> > Inverses: $35 \equiv 3 \pmod{4} \implies y_1 = 3$; $28 \equiv 3 \pmod{5} \implies y_2 = 2$; $20 \equiv 6 \pmod{7} \implies y_3 = 6$.
> > $x \equiv 1(35)(3) + 2(28)(2) + 3(20)(6) = 105 + 112 + 360 = 577 \pmod{140}$.
> > Since $577 = 4(140) + 17$, $x \equiv 17 \pmod{140}$.

> [!question]- Self-Check 3: Euler's Totient and Modular Power
> Compute $\phi(72)$ and find $5^{75} \bmod 72$.
>
> > [!success]- Answer
> > $72 = 2^3 \cdot 3^2$, so $\phi(72) = 72(1 - 1/2)(1 - 1/3) = 24$.
> > Since $\gcd(5, 72) = 1$, $5^{24} \equiv 1 \pmod{72}$, and $75 = 3(24) + 3$, so:
> > $5^{75} \equiv 5^3 = 125 = 72 + 53 \equiv 53 \pmod{72}$.

> [!question]- Self-Check 4: RSA Private Exponent
> An RSA key uses $p = 7$, $q = 13$, and $e = 5$. Find $n$, $\phi(n)$, and the private exponent $d$.
>
> > [!success]- Answer
> > $n = 7 \times 13 = 91$, and $\phi(91) = (7 - 1)(13 - 1) = 72$.
> > Solve $5d \equiv 1 \pmod{72}$: $72 = 14(5) + 2$, $5 = 2(2) + 1 \implies 1 = 5 - 2(72 - 14 \cdot 5) = 29(5) - 2(72)$, so $d = 29$.
> > Check: $5 \times 29 = 145 = 2(72) + 1$.

> [!question]- Self-Check 5: Minimum Hamming Distance Bounds
> A linear block code has minimum Hamming distance $d_{\min} = 5$. How many bit errors can it guarantee to detect, and how many can it guarantee to correct?
>
> > [!success]- Answer
> > Error detection: $e_d = d_{\min} - 1 = 5 - 1 = 4$ errors.
> > Error correction: $t = \lfloor (d_{\min} - 1)/2 \rfloor = \lfloor 4/2 \rfloor = 2$ errors.

> [!question]- Self-Check 6: Hamming $(7, 4)$ Syndrome Decoding
> A receiver gets the Hamming $(7, 4)$ word $r = (1, 0, 1, 1, 0, 0, 0)$ (positions $1$ to $7$). Assuming at most one bit error, locate the flipped bit and recover the 4-bit data $(d_1, d_2, d_3, d_4)$.
>
> > [!success]- Answer
> > $s_1 = r_1 \oplus r_3 \oplus r_5 \oplus r_7 = 1 \oplus 1 \oplus 0 \oplus 0 = 0$.
> > $s_2 = r_2 \oplus r_3 \oplus r_6 \oplus r_7 = 0 \oplus 1 \oplus 0 \oplus 0 = 1$.
> > $s_4 = r_4 \oplus r_5 \oplus r_6 \oplus r_7 = 1 \oplus 0 \oplus 0 \oplus 0 = 1$.
> > Syndrome $(s_4 s_2 s_1)_2 = 110_2 = 6$, so bit position $6$ ($d_3$) flipped.
> > Corrected codeword: `1011010`; extracted data at positions $(3, 5, 6, 7)$: `1010`.

---

## Board-Exam Solving Guide (Under 3 Minutes)

Use these four recognition patterns to route modular number theory, RSA, and coding questions straight to their shortest calculation.

### Pattern 1: Modular inverse and linear congruence $ax \equiv b \pmod{m}$
- **Spot it:** Prompts asking for $a^{-1} \bmod m$, solving $ax \equiv b \pmod{m}$, or checking whether an inverse exists.
- **3-Minute Steps:**
  1. Check $\gcd(a, m)$ first. If $\gcd(a, m) \neq 1$, no inverse exists (for $ax \equiv b \pmod{m}$, a solution exists iff $\gcd(a, m) \mid b$).
  2. Run the Euclidean Algorithm on $(m, a)$ down to remainder $1$, then back-substitute to write $1 = s \cdot a + t \cdot m$.
  3. Reduce $s \bmod m$ into $\{0, 1, \dots, m - 1\}$ to get $a^{-1}$, and multiply by $b \bmod m$ if solving $ax \equiv b \pmod{m}$.
- **Traps & conventions:** Never report a negative inverse without adding $m$ to place it in $\{0, \dots, m - 1\}$; never divide both sides of $ax \equiv ay \pmod{m}$ by $a$ unless $\gcd(a, m) = 1$.
- **Sanity check:** Multiply $a \cdot a^{-1}$ and verify that the remainder modulo $m$ equals $1$.

### Pattern 2: Large-power modular reduction $a^k \bmod n$
- **Spot it:** Prompts asking for $a^k \bmod n$ or the last $d$ digits of $a^k$ (where $n = 10^d$).
- **3-Minute Steps:**
  1. Check whether $\gcd(a, n) = 1$. If yes, compute $\phi(n) = n \prod (1 - 1/p_i)$ and reduce the exponent: $r = k \bmod \phi(n)$.
  2. Compute $a^r \bmod n$ by repeated squaring (binary decomposition of $r$), reducing modulo $n$ after every multiplication.
- **Traps & conventions:** Reducing the *exponent* $k$ modulo $n$ instead of modulo $\phi(n)$; applying Euler's Theorem when $\gcd(a, n) > 1$ (if $\gcd(a, n) > 1$, split $n$ into prime-power factors via CRT instead).
- **Sanity check:** For base $a$ coprime to $n$, $a^{\phi(n)} \bmod n$ must equal $1$.

### Pattern 3: RSA key parameters and encryption/decryption
- **Spot it:** Given primes $p, q$ and public exponent $e$ (or $d$), find $n$, $\phi(n)$, $d$, ciphertext $c$, or plaintext $m$.
- **3-Minute Steps:**
  1. Compute $n = pq$ and $\phi(n) = (p - 1)(q - 1)$.
  2. Find $d \equiv e^{-1} \pmod{\phi(n)}$ using EEA (note: modulo $\phi(n)$, not modulo $n$).
  3. Encrypt with $c = m^e \bmod n$ and decrypt with $m = c^d \bmod n$ via square-and-multiply.
- **Traps & conventions:** Computing $d \equiv e^{-1} \pmod{n}$ instead of $\pmod{\phi(n)}$; using $p \cdot q$ for $\phi(n)$ instead of $(p - 1)(q - 1)$.
- **Sanity check:** Verify $e \cdot d \bmod \phi(n) = 1$ before encrypting or decrypting.

### Pattern 4: Error bounds ($d_{\min}$) and Hamming $(7, 4)$ syndrome decoding
- **Spot it:** Questions giving $d_{\min}$ and asking for error detection/correction capacity, or giving a 7-bit received Hamming word.
- **3-Minute Steps:**
  1. Detection limit $= d_{\min} - 1$; correction limit $= \lfloor (d_{\min} - 1)/2 \rfloor$.
  2. For Hamming $(7, 4)$, compute $s_1$ (positions 1,3,5,7), $s_2$ (positions 2,3,6,7), and $s_4$ (positions 4,5,6,7) by XOR.
  3. Read $(s_4 s_2 s_1)_2$ as the 1-based position to flip, then read data bits at positions $(3, 5, 6, 7)$.
- **Traps & conventions:** Putting $s_1$ as the most significant bit instead of $(s_4 s_2 s_1)_2$; confusing even parity (XOR $= 0$) with odd parity.
- **Sanity check:** After flipping the bit at the syndrome position, recomputing $(s_4, s_2, s_1)$ on the corrected word must give $(0, 0, 0)$.

---

## Appendix A. Formula sheet

| Category | Formula / Relation | Scope / Notes |
| :--- | :--- | :--- |
| Bézout's identity | $\gcd(a, b) = sa + tb$ | $a^{-1} \bmod m$ exists iff $\gcd(a, m) = 1$ |
| Chinese Remainder Theorem | $x \equiv \sum_{i=1}^k a_i M_i y_i \pmod{M}$ | $M = \prod m_i$, $M_i = M/m_i$, $y_i = M_i^{-1} \bmod m_i$ |
| Euler's totient | $\phi(n) = n \prod_{p \mid n} \left(1 - \frac{1}{p}\right)$ | $\phi(pq) = (p - 1)(q - 1)$ for distinct primes $p, q$ |
| Euler's theorem | $a^{\phi(n)} \equiv 1 \pmod{n}$ | Requires $\gcd(a, n) = 1$ |
| Diffie-Hellman | $A = g^a \bmod p$, $B = g^b \bmod p$, $s = g^{ab} \bmod p$ | Security based on Discrete Logarithm Problem |
| RSA key pair | $n = pq$, $\phi(n) = (p - 1)(q - 1)$, $ed \equiv 1 \pmod{\phi(n)}$ | $1 < e < \phi(n)$, $\gcd(e, \phi(n)) = 1$ |
| RSA encryption / decryption | $c \equiv m^e \pmod{n}$, $m \equiv c^d \pmod{n}$ | $0 \le m < n$ |
| Hamming distance | $d(x, y) = w(x \oplus y)$ | $d_{\min} = \min_{x \neq y} d(x, y)$ |
| Error capability | Detect: $d_{\min} - 1$; Correct: $\lfloor (d_{\min} - 1)/2 \rfloor$ | Linear and nonlinear block codes |
| Hamming bound | $2^k \sum_{i=0}^{t} \binom{n}{i} \le 2^n$ | Equality holds for perfect codes (e.g., Hamming $(7, 4)$) |
| Hamming $(7, 4)$ parity | $p_1 = d_1 \oplus d_2 \oplus d_4$, $p_2 = d_1 \oplus d_3 \oplus d_4$, $p_4 = d_2 \oplus d_3 \oplus d_4$ | Codeword $(p_1, p_2, d_1, p_4, d_2, d_3, d_4)$ |
| Hamming $(7, 4)$ syndrome | $s = H r^T \pmod{2} = (s_4 s_2 s_1)_2$ | Gives 1-based error position $1\dots 7$ ($0 =$ no error) |
| CRC frame | $T(x) = x^r D(x) + R(x)$, $R(x) = x^r D(x) \bmod G(x)$ | Arithmetic in $\mathrm{GF}(2)[x]$ (XOR, no carries) |

---

## Appendix B. Board traps

1. **Inverting a residue that shares a factor with the modulus:** $4^{-1} \bmod 6$ does not exist because $\gcd(4, 6) = 2 \neq 1$. Always verify $\gcd(a, m) = 1$ before running EEA.
2. **Leaving a modular inverse negative:** EEA often returns a negative coefficient such as $-5 \pmod{43}$. Always add $m$ to express the canonical inverse in $\{0, 1, \dots, m - 1\}$.
3. **Dividing a congruence by a non-coprime factor:** From $6x \equiv 12 \pmod{18}$, you cannot cancel $6$ to write $x \equiv 2 \pmod{18}$; canceling $\gcd(6, 18) = 6$ divides the modulus too, which yields $x \equiv 2 \pmod{3}$.
4. **Reducing exponents modulo $n$ instead of modulo $\phi(n)$:** In $a^k \bmod n$, arithmetic in the *base* reduces modulo $n$, whereas arithmetic in the *exponent* reduces modulo $\phi(n)$ (when $\gcd(a, n) = 1$).
5. **Applying Euler's Theorem when $\gcd(a, n) \neq 1$:** For $6^{100} \bmod 12$, $\gcd(6, 12) = 6 \neq 1$, so $6^{\phi(12)} = 6^4 = 1296 \equiv 0 \not\equiv 1 \pmod{12}$.
6. **Using $n$ instead of $\phi(n)$ when computing RSA private key $d$:** The private key satisfies $ed \equiv 1 \pmod{\phi(n)}$, never $\pmod{n}$.
7. **Assuming $\phi(n) = n - 1$ for composite $n$:** $\phi(n) = n - 1$ holds only when $n$ is prime. For $n = pq$ with distinct primes, $\phi(n) = (p - 1)(q - 1) = n - p - q + 1$.
8. **Confusing detection limit with correction limit:** A code with $d_{\min} = 3$ detects $2$ errors *or* corrects $1$ error, not both simultaneously.
9. **Reversing bit order in the Hamming $(7, 4)$ syndrome:** $s_4$ is the most significant bit and $s_1$ is the least significant bit, so $(s_4, s_2, s_1) = (1, 1, 0)$ points to position $6$ rather than position $3$.
10. **Using integer subtraction with borrows during CRC division:** All polynomial division steps in CRC take place over $\mathrm{GF}(2)[x]$, where both addition and subtraction are bit-wise XOR with zero carries or borrows.

---

## Appendix C. Source index

### Authoritative references cited
- **Paar, C., Pelzl, J., & Güneysu, T.**, *Understanding Cryptography: From Established Symmetric and Asymmetric Ciphers to Post-Quantum Algorithms*, 2nd ed. (Springer, 2024): Ch. 1 (modular arithmetic), Ch. 6 (Euclidean algorithm, Euler's totient, Diffie-Hellman), Ch. 7 (RSA).
- **Stallings, W.**, *Cryptography and Network Security: Principles and Practice*, 8th ed. (Pearson, 2021): Ch. 2 (number theory, CRT, Euler's theorem), Ch. 9 (RSA).
- **IETF RFC 8017** (Moriarty et al., Nov. 2016), *PKCS #1: RSA Cryptography Specifications Version 2.2*: RSA key representation (standard and CRT quintuple), encryption/decryption primitives, and OAEP/PSS padding guidance.
- **Hamming, R. W.**, "Error Detecting and Error Correcting Codes," *Bell System Technical Journal*, Vol. 29, No. 2 (April 1950), pp. 147-160: hypercube geometric model, distance bounds, and single-error-correcting $(7, 4)$ construction.
- **Lin, S., & Costello, D. J.**, *Error Control Coding*, 2nd ed. (Pearson, 2004): Ch. 3 (linear block codes, syndrome decoding, Hamming bound) and Ch. 5 (cyclic codes and CRC over $\mathrm{GF}(2)[x]$).

### Figures generated for this pack

| File | Section | Concept Illustrated |
| :--- | :--- | :--- |
| `cmnt-01-eea-modular-inverse.webp` | Section 1 | Extended Euclidean Algorithm for $17^{-1} \bmod 43$ and invertibility in $\mathbb{Z}_7$ vs. $\mathbb{Z}_6$ |
| `cmnt-02-square-and-multiply.webp` | Section 2.1 | Binary square-and-multiply evaluation of $5^{117} \bmod 19$ |
| `cmnt-03-rsa-dh-flow.webp` | Section 3.2 | Diffie-Hellman key agreement and RSA encryption/decryption protocol flows |
| `cmnt-04-hamming-cube-syndrome.webp` | Section 4.2 | 3-bit hypercube ($d_{\min} = 3$) and Hamming $(7, 4)$ Venn-circle syndrome decoding |
