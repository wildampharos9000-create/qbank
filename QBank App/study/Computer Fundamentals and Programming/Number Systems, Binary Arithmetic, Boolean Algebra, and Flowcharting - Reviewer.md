---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Computer Fundamentals and Programming
topic: "Computer fundamentals"
drill: cfp-number-systems-binary-arithmetic
board-subject: MESL
tags:
  - computer-fundamentals-and-programming
  - reviewer
---

# Number Systems, Binary Arithmetic, Boolean Algebra, and Flowcharting - Reviewer

> [!abstract] What this lesson asks for
> - Convert integers and fractions across bases using Horner's method, repeated multiplication, and power-of-two bit grouping; encode 8421 BCD, Excess-3, Gray code, and parity bits.
> - Execute binary multiplication and division, hexadecimal addition, and $(r-1)$'s or $r$'s radix-complement subtraction.
> - Separate unsigned carry ($C_n$) from signed two's complement overflow ($V$), sign-extend registers, apply BCD $+6$ correction, and decode 32-bit IEEE 754 hex words.
> - Simplify Boolean expressions via duality, consensus, De Morgan's theorems, 4-variable Karnaugh maps with don't-cares, and 2-level NAND or NOR synthesis.
> - Identify ISO/IEC 5807:1985 flowchart symbols, count pre-test vs. post-test loop checks, and complete dry-run trace tables.

Full treatment, derivations, and every worked step: [[Number Systems, Binary Arithmetic, Boolean Algebra, and Flowcharting]].

## 1. Terms

- **Horner's method:** Left-to-right nested multiply-and-add evaluation of a base-$r$ integer without computing powers of $r$ separately.
- **Terminating binary fraction:** Reduced $p/q$ terminates in base 2 iff $q=2^n$; any factor of $5$ (such as $0.1_{10}$ or $0.2_{10}$) repeats infinitely.
- **8421 BCD & Excess-3 (XS-3):** BCD encodes each decimal digit (`0`–`9`) as a 4-bit nibble (`0000`–`1001`; `1010`–`1111` are invalid). Excess-3 adds `0011` ($+3$) to each BCD digit and is self-complementing (bitwise inversion gives $9-d$).
- **Gray code:** Unweighted unit-distance code where consecutive integers differ in one bit, preventing multi-track glitches on optical rotary shaft encoders.
- **Parity bit:** Appended check bit making the total count of `1`s even (even parity) or odd (odd parity); detects any odd count of bit flips, misses even counts, and cannot locate errors.
- **Sign extension & arithmetic shift:** Sign extension copies the MSB into new upper bits when widening a two's complement word. An arithmetic right shift duplicates the MSB to preserve sign; a logical right shift inserts `0`.
- **Fixed-point $Qm.n$:** Stores $m$ integer bits and $n$ fractional bits with uniform resolution $\Delta=2^{-n}$.
- **IEEE 754 single precision (32-bit):** 1 sign bit $S$, 8 biased exponent bits $E$ (bias $127$), 23 fraction bits $F$. Special values: $E=0, F=0 \to \pm 0$; $E=0, F\ne 0 \to$ subnormal; $E=255, F=0 \to \pm\infty$; $E=255, F\ne 0 \to$ NaN.
- **Principle of duality:** Interchanging `+` with `·` and `0` with `1` in any valid Boolean identity yields another valid identity, leaving literals unchanged.
- **Canonical SOP & POS:** Unique sum of minterms $\sum m(\mathcal{S})$ ($F=1$; `1` uncomplemented) and product of maxterms $\prod M(\mathcal{U}\setminus\mathcal{S})$ ($F=0$; `0` uncomplemented).
- **Prime implicant (PI), EPI, & don't-care ($X$):** A PI is a maximal power-of-two K-map loop; an EPI covers at least one `1`-cell covered by no other PI. A don't-care $X$ is treated as `1` only to enlarge a loop covering mandatory `1`s.
- **Extended ISO/IEC 5807:1985 symbols:** Predefined Process (double-barred rectangle) calls a subroutine; Preparation (hexagon) initializes counters; Off-Page Connector (downward pentagon) links across sheets.
- **Loop invariant & termination variant:** An invariant holds before and after every iteration; a termination variant is a non-negative integer that strictly decreases each pass.

![[nsbaf-06-iso5807-engineering-flowchart.webp|420]]
*Extended ISO/IEC 5807:1985 flowchart symbols and Euclidean GCD pre-test flowchart. ISO/IEC 5807:1985; Brookshear Ch. 5.*

## 2. Formulas

### Positional systems, codes, and complements

$$N_r = \sum_{i=-k}^{m-1} d_i r^i, \qquad N_{\text{int}} = (\cdots((d_{m-1}r + d_{m-2})r + d_{m-3})\cdots)r + d_0 \quad (0\le d_i\le r-1)$$

$$G_{n-1}=B_{n-1},\quad G_i=B_{i+1}\oplus B_i \qquad\text{(Binary to Gray)} \qquad\qquad B_{n-1}=G_{n-1},\quad B_i=B_{i+1}\oplus G_i \qquad\text{(Gray to Binary)}$$

![[nsbaf-01-radix-and-gray-encoder.webp|420]]
*Radix conversion roadmap and 3-bit Gray-code rotary encoder disk. Mano Ch. 1; Floyd Ch. 2.*

For an $n$-digit integer $N$ in base $r$: diminished radix complement $N_{r-1}=(r^n-1)-N$; radix complement $N_r=r^n-N=N_{r-1}+1$. For unsigned $M-N$, form $S=M+(r^n-N)$: discard an end carry if present; otherwise the result is $-(r\text{'s complement of }S)$.

### Binary arithmetic, signed flags, BCD, and IEEE 754

$$S_i = A_i\oplus B_i\oplus C_i, \qquad C_{i+1} = A_i B_i + C_i(A_i\oplus B_i)$$

Division check: $\text{Dividend}=(\text{Divisor}\times\text{Quotient})+\text{Remainder}$, $0\le\text{Remainder}<\text{Divisor}$.

![[nsbaf-02-binary-alu-arithmetic.webp|420]]
*4-bit ripple-carry full-adder chain and shift-and-add multiplication $1101_2\times 1011_2$. Mano Ch. 1, 4.*

For an $n$-bit two's complement integer in $[-2^{n-1},\ +(2^{n-1}-1)]$:

$$V_{\text{signed}} = -b_{n-1}2^{n-1} + \sum_{i=0}^{n-2} b_i 2^i, \qquad C = C_n, \qquad V = C_{n-1}\oplus C_n$$

- **BCD $+6$ rule:** If a 4-bit nibble sum $>9$ or binary carry out $=1$, add `0110` ($+6$) and carry `1` left.
- **IEEE 754 normalized:** $V=(-1)^S\times(1.F)_2\times 2^{E-\text{bias}}$ (single bias $127$; double $1023$). Subnormal ($E=0, F\ne 0$): $V=(-1)^S\times(0.F)_2\times 2^{-126}$.
- **Machine epsilon:** $\epsilon_{\text{float}}=2^{-23}\approx 1.192\times 10^{-7}$; $\epsilon_{\text{double}}=2^{-52}\approx 2.220\times 10^{-16}$.

![[nsbaf-03-signed-bcd-ieee754.webp|420]]
*8-bit two's complement $C_8$ vs. $V$ check and IEEE 754 decoding of `0x42C88000`. Stallings Ch. 10; IEEE Std 754-2019.*

### Boolean algebra, K-maps, and loop counts

| Law / Rule | Identity |
| :---- | :---- |
| OR-over-AND distributivity | $A+BC=(A+B)(A+C)$ |
| Absorption | $A+AB=A,\quad A(A+B)=A,\quad A+\overline{A}B=A+B$ |
| Consensus | $AB+\overline{A}C+BC=AB+\overline{A}C$ |
| De Morgan's theorems | $\overline{A\cdot B}=\overline{A}+\overline{B},\quad \overline{A+B}=\overline{A}\cdot\overline{B}$ |
| Canonical duality | $\sum m(\mathcal{S})=\prod M(\mathcal{U}\setminus\mathcal{S}),\quad \mathcal{U}={0,\dots,2^n-1}$ |
| 2-level universal gates | SOP (AND-OR) $\to$ NAND-NAND; POS (OR-AND) $\to$ NOR-NOR |
| Loop condition checks | Pre-test (`while`/`for`): $N+1$; Post-test (`do-while`): $N$ (for $N$ runs) |

![[nsbaf-04-boolean-duality-canonical.webp|420]]
*Boolean vs. real-number axioms and canonical SOP/POS partition for $H=A+\overline{B}C$. Mano Ch. 2.*

![[nsbaf-05-kmap4-nand-synthesis.webp|420]]
*4-variable K-map with don't-cares and equivalent 2-level NAND-NAND schematic. Mano Ch. 3.*

> [!tip] Quick fact Boolean precedence (highest to lowest): Parentheses, NOT, AND, OR. Tying both inputs of a 2-input NAND or NOR forms a NOT gate ($\overline{A\cdot A}=\overline{A}$, $\overline{A+A}=\overline{A}$).

## 3. Worked answers

**1. Repeating binary fraction, octal-to-hex, duodecimal, and Gray code**

- (a) $0.2_{10}$ to 8 binary bits: $0.2\times 2=0.4\ (0)\to 0.8\ (0)\to 1.6\ (1)\to 1.2\ (1)$, repeating `0011` $\implies \boxed{(0.00110011)_2}$ $N_{\text{approx}}=2^{-3}+2^{-4}+2^{-7}+2^{-8}=0.19921875_{10}$; $E_{\text{abs}}=|0.2-0.19921875|=\boxed{0.00078125_{10}}$
- (b) $(375.46)_8=(011\ 111\ 101.100\ 110)_2=(1111\ 1101.1001\ 1000)_2=\boxed{(\text{FD}.98)_{16}}$
- (c) $(1\text{A}8)_{12}$ ($\text{A}=10$): $N_{10}=((1\times 12)+10)\times 12+8=22\times 12+8=\boxed{272_{10}}$
- (d) Binary `1011` $\to$ Gray: $G_3=1,\ G_2=1\oplus 0=1,\ G_1=0\oplus 1=1,\ G_0=1\oplus 1=0\implies\boxed{1110_{\text{Gray}}}$ Gray `1101` $\to$ binary: $B_3=1,\ B_2=1\oplus 1=0,\ B_1=0\oplus 0=0,\ B_0=0\oplus 1=1\implies\boxed{1001_2=9_{10}}$

**2. Binary multiply/divide, hex addition, and 10's complement subtraction**

- (a) $1101_2\times 1011_2=00001101_2+00011010_2+01101000_2=\boxed{10001111_2\ (143_{10})}$
- (b) $1011101_2\div 1010_2$ ($93\div 10$): $10\times 9+3=93\implies\boxed{Q=1001_2\ (9_{10}),\ R=11_2\ (3_{10})}$
- (c) $\text{3F9A}_{16}+\text{2B7C}_{16}$: col 0: $10+12=22$ (`6`, c1); col 1: $9+7+1=17$ (`1`, c1); col 2: $15+11+1=27$ (`B`, c1); col 3: $3+2+1=6\implies\boxed{\text{6B16}_{16}}$
- (d) $72532-03250$ (5-digit 10's comp): $N_{10}=(99999-03250)+1=96750$; $72532+96750=169282$, drop carry `1` $\implies\boxed{69282_{10}}$

**3. Signed 8-bit two's complement, sign extension, BCD, and IEEE 754**

- (a) $(-75)+(-68)$: $10110101_2+10111100_2=(1)\ 01110001_2$; $C_7=0, C_8=1\implies V=0\oplus 1=1\implies\boxed{01110001_2,\ C_8=1,\ V=1\text{ (overflow)}}$ Sign-extend $-42_{10}$: $+42=00101010_2\implies -42=11010110_2=\text{0xD6}\implies\boxed{\text{0xFFD6 (16-bit)}}$
- (b) Packed BCD $58+79$: ones $8+9=1\ 0001_2$ (c1), $+0110\to 0111_2$ (`7`, c1); tens $5+7+1=1101_2$ ($>9$), $+0110\to 1\ 0011_2$ (`3`, c1) $\implies\boxed{0001\ 0011\ 0111_{\text{BCD}}\ (137)}$
- (c) `0x42C88000`: $S=0,\ E=133\ (e=6),\ 1.F=(1.10010001)_2\implies (+1)(1.10010001)_2\times 2^6=\boxed{+100.25_{10}}$ `0xBE200000`: $S=1,\ E=124\ (e=-3),\ 1.F=(1.01)_2=1.25\implies (-1)(1.25)\times 2^{-3}=\boxed{-0.15625_{10}}$

**4. Boolean simplification, De Morgan complement, and canonical forms**

- (a) $F=XY+\overline{X}Z+YZ+XYZ=XY+\overline{X}Z+YZ$ (absorption) $=\boxed{XY+\overline{X}Z}$ (consensus)
- (b) $G=(A+\overline{B}C)(\overline{A}+D)\implies\overline{G}=\overline{A+\overline{B}C}+\overline{\overline{A}+D}=\boxed{\overline{A}(B+\overline{C})+A\overline{D}}$
- (c) $H(A,B,C)=A+\overline{B}C=(m_4+m_5+m_6+m_7)+(m_1+m_5)=\boxed{\sum m(1,4,5,6,7)=\prod M(0,2,3)}$

**5. 4-variable K-map with don't-cares and NAND-only count**

- Given $F(A,B,C,D)=\sum m(0,2,5,7,8,10,11)+d(13,15)$:
- (a) Corner quad ${0,2,8,10}\to\overline{B}\overline{D}$; central quad ${5,7,13,15}\to BD$; pair ${10,11}\to A\overline{B}C\implies\boxed{F_{\text{SOP}}=\overline{B}\overline{D}+BD+A\overline{B}C}$
- (b) Group `0`-cells: quad ${4,6,12,14}\to(\overline{B}+D)$; pairs ${1,3}\to(A+B+\overline{D})$ and ${1,9}\to(B+C+\overline{D})\implies\boxed{F_{\text{POS}}=(\overline{B}+D)(A+B+\overline{D})(B+C+\overline{D})}$
- (c) 2-level NAND-NAND: 3 Level-1 + 1 Level-2 $=\boxed{4\text{ NAND gates}}$ ($\boxed{6\text{ NAND gates}}$ if $\overline{B},\overline{D}$ need tied-input inverters)

**6. Dry-run trace: Euclidean GCD and sentinel-controlled average**

- (a) Euclidean GCD $(252,105)$: $(252,105)\to(105,42)\to(42,21)\to(21,0)$; Check 4 (`0 != 0`) exits $\implies\boxed{\text{GCD}=21,\ 3\text{ body runs},\ 4\text{ checks}}$
- (b) Sentinel `-1` on `72, 85, 68, 91, -1`: `count = 4`, `sum = 316`, `max = 91`, $\text{avg}=316/4=\boxed{79.00}$. An immediate `-1` exits with `count = 0`; the post-loop `count > 0` guard prevents division by zero.

## 4. Traps

- **Left-padding fractional bits:** Pad binary-to-hex fractional groups on the **right** (`0.101` $\to$ `0.1010` $=0.\text{A}_{16}$, never `0.0101` $=0.5_{16}$).
- **Assuming terminating decimals terminate in binary:** $0.1_{10}$ and $0.2_{10}$ repeat infinitely in binary because $5$ does not divide $2^n$.
- **Confusing pure binary with 8421 BCD:** $15_{10}$ is `1111` in pure binary, but `0001 0101` in BCD; `1111` is illegal in BCD.
- **Equating carry out $C_n=1$ with signed overflow:** In two's complement, $C_n=1$ occurs in valid sums like $(-1)+(-1)=-2$; signed overflow requires $V=C_{n-1}\oplus C_n=1$.
- **Zero-extending or logical-shifting negative signed integers:** Widening `-42` (`0xD6`) to 16 bits gives `0xFFD6`, not `0x00D6`. Signed division by 2 requires an arithmetic right shift.
- **Skipping BCD $+6$ when nibble $\le 9$ but binary carry $=1$:** For $8+9=17$, raw binary is `1 0001`; the carry out still forces `+6` to yield `0111` (`7`).
- **Aligning the IEEE 754 exponent on hex boundaries:** In 32-bit hex, $E$ spans bits 30 down to 23 (straddling three hex digits), never two clean hex digits.
- **Confusing Boolean dual with complement:** The dual swaps `+` $\leftrightarrow$ `·` and `0` $\leftrightarrow$ `1` only; the complement also inverts every literal.
- **Using binary order on K-map headers:** Label rows and columns in Gray order (`00, 01, 11, 10`), never binary (`00, 01, 10, 11`).
- **Looping don't-care ($X$) cells alone:** Use `X` cells only to enlarge loops covering mandatory `1`s; a loop of only `X` cells adds wasted gates.
- **Initializing `max = 0` or miscounting post-exit loop counters:** Initialize `max` to the first valid reading so negative inputs do not return `0`, and remember a pre-test counter exits one step past its bound.
