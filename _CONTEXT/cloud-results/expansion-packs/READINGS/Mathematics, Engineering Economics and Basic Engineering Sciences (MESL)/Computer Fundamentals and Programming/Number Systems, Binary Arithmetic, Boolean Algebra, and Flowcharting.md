---
type: reading-pack
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Computer Fundamentals and Programming
topic: "Number Systems, Binary Arithmetic, Boolean Algebra, and Flowcharting"
subtopic:
  - "Number Systems & Data Representation"
  - "Boolean Logic & Problem Solving"
concepts:
  - Arbitrary-radix positional number systems (binary, octal, decimal, duodecimal, hexadecimal) and Horner's method
  - Non-terminating binary fractions, direct power-of-two bridging, and radix-complement systems
  - Binary codes: 8421 BCD, Excess-3, Gray code (binary-to-Gray and Gray-to-binary), and parity bits
  - Unsigned binary addition, subtraction, shift-and-add multiplication, and restoring binary division
  - Signed two's complement arithmetic, sign extension, carry vs overflow flags, and BCD +6 correction
  - Fixed-point Q-format scaling, IEEE 754 single-precision decoding, special values, and machine epsilon
  - Boolean algebra axioms (Huntington's postulates), principle of duality, and consensus theorem
  - Canonical SOP and POS forms, 4-variable Karnaugh maps with don't-care conditions, and universal NAND/NOR synthesis
  - ISO/IEC 5807:1985 flowchart symbols, structured control patterns, sentinel/counter loops, and dry-run trace tables
sources:
  - "Mano & Ciletti, Digital Design (6th ed.), Ch. 1, 2, 3, and 4 (cited by chapter)"
  - "Floyd, Digital Fundamentals (11th ed.), Ch. 2, 3, and 4 (cited by chapter)"
  - "Stallings, Computer Organization and Architecture (11th ed.), Ch. 10 (cited by chapter)"
  - "Brookshear & Brylow, Computer Science: An Overview (13th ed.), Ch. 1 and 5 (cited by chapter)"
  - "IEEE Std 754-2019 (IEEE Standard for Floating-Point Arithmetic)"
  - "ISO/IEC 5807:1985 (Information Processing: Documentation Symbols and Conventions for Data, Program and System Flowcharts)"
  - "CHED Memorandum Order No. 97, Series of 2017 (Policies, Standards and Guidelines for the BSME Program)"
status: unread
board-subject: MESL
tags:
  - number-systems
  - binary-arithmetic
  - boolean-algebra
  - karnaugh-maps
  - flowcharting
  - computer-fundamentals
  - reading-pack
semester: 2nd Year - 2nd Semester
needs:
  - "[[Computer fundamentals]]"
  - "[[Algebra and Equations]]"
---

# Number Systems, Binary Arithmetic, Boolean Algebra, and Flowcharting

> [!abstract] Overview
> - **Section 1** extends positional notation from [[Computer fundamentals]] to arbitrary radices, Horner's nested evaluation, non-terminating binary fractions, octal-to-hexadecimal bridging, and engineering binary codes (8421 BCD, Excess-3, Gray code for rotary encoders, and parity bits; Worked Example 1).
> - **Section 2** develops unsigned binary arithmetic inside an ALU: full-adder carry chains, hexadecimal addition, shift-and-add multiplication, restoring binary division, and general $(r-1)$'s and $r$'s radix-complement subtraction (Worked Example 2).
> - **Section 3** covers signed two's complement operations in depth: sign extension, arithmetic versus logical right shifts, distinguishing the unsigned carry flag $C$ from the signed overflow flag $V$, packed BCD addition with $+6$ correction, fixed-point Q-format scaling, and reverse IEEE 754 single-precision decoding (Worked Example 3).
> - **Section 4** contrasts Boolean algebra (Huntington's postulates) against the real-number field axioms of [[Algebra and Equations]], develops the principle of duality and the consensus theorem, and derives canonical Sum of Products (SOP) and Product of Sums (POS) forms (Worked Example 4).
> - **Section 5** advances from 3-variable maps to 4-variable Karnaugh maps with torus wrap-around and don't-care conditions ($X$), compares SOP and POS minimization, and implements circuits using universal NAND-only and NOR-only gates by bubble pushing (Worked Example 5).
> - **Section 6** formalizes ISO/IEC 5807:1985 flowcharting, pseudocode translation, nested selection, counter-controlled and sentinel-controlled loops, loop invariants, and dry-run trace tables for engineering algorithms (Worked Example 6).
> - **Section 7** provides seven folded self-checks, followed by the **Board-Exam Solving Guide (Under 3 Minutes)** and Appendices A through C.

**Sources.** Standard undergraduate engineering references cited by chapter, section, and page: M. Morris Mano and Michael D. Ciletti, *Digital Design* (6th ed.), cited as *(Mano Ch. n)*; Thomas L. Floyd, *Digital Fundamentals* (11th ed.), cited as *(Floyd Ch. n)*; William Stallings, *Computer Organization and Architecture* (11th ed.), cited as *(Stallings Ch. 10, pp. 1-2 format for printed editions)*; J. Glenn Brookshear and Dennis Brylow, *Computer Science: An Overview* (13th ed.), cited as *(Brookshear Ch. n)*; *IEEE Std 754-2019*; *ISO/IEC 5807:1985*; and *CHED Memorandum Order No. 97, Series of 2017* (BSME curriculum). Appendix C maps each reference and lists the figure manifest.

**How to read this pack.** Sections 1, 2, and 3 are computational and procedural: practice every conversion, carry chain, and bit-field decode by hand before checking the worked box. Sections 4 and 5 develop algebraic and graphical logic reduction for industrial interlock design. Section 6 trains algorithmic tracing and structured flowcharting for C and MATLAB coding.

**Assumed background.** Basic hardware architecture, introductory base conversions, 8-bit two's complement basics, 3-variable K-maps, and basic flowchart symbols from [[Computer fundamentals]]; real-number field axioms, polynomial evaluation, exponents, and set notation from [[Algebra and Equations]]. This pack prepares the digital and algorithmic foundation for [[Programming, data structures & engineering computing]] and [[Digital logic, microcontrollers & PLCs]].

## 1. Positional number systems, arbitrary-base conversions, and binary codes

Inside a microcontroller or a PLC rack, raw measurements arrive as voltage levels on parallel pins: an 8-bit port holds eight copper traces, each either near $0\ \text{V}$ (logic `0`) or near $+3.3\ \text{V}$ (logic `1`). Every base conversion and binary code is a convention for interpreting those same voltage patterns as integers, fractions, angles, or decimal digits without changing the physical wires *(Mano Ch. 1; Floyd Ch. 2)*.

### 1.1 Polynomial expansion, Horner's method, and repeating binary fractions

As established in [[Computer fundamentals]], any positional numeral in radix $r$ with $m$ integer digits and $k$ fractional digits evaluates in decimal by the polynomial sum *(Mano Ch. 1)*:

$$N_r = (d_{m-1} d_{m-2} \cdots d_1 d_0 . d_{-1} d_{-2} \cdots d_{-k})_r = \sum_{i=-k}^{m-1} d_i\, r^i, \qquad 0 \le d_i \le r - 1$$

Computing large powers $r^{m-1}$ by hand invites arithmetic slips. **Horner's method** rewrites the integer polynomial in nested form using only repeated multiplication by $r$ and addition of the next digit from left to right *(Mano Ch. 1)*:

$$N_{\text{int}} = (\cdots((d_{m-1} \cdot r + d_{m-2}) \cdot r + d_{m-3})\cdots) \cdot r + d_0$$

For example, converting $(243)_5$ to decimal by Horner's method gives $((2 \times 5) + 4) \times 5 + 3 = 14 \times 5 + 3 = 73_{10}$ without computing $5^2$ separately.

Converting a decimal fraction $F_{10} \in (0, 1)$ to base $r$ multiplies $F$ repeatedly by $r$ and extracts each integer part from top to bottom. A critical numerical consequence arises when the denominator of the reduced decimal fraction contains any prime factor that does not divide $r$: the expansion **never terminates** and enters a repeating cycle *(Stallings Ch. 10; Brookshear Ch. 1)*. Because $10 = 2 \times 5$ contains the factor $5$, a terminating decimal fraction such as $0.1_{10} = 1/10$ or $0.2_{10} = 1/5$ has an **infinite repeating binary representation**:

$$0.1_{10} = (0.0\overline{0011})_2, \qquad 0.2_{10} = (0.\overline{0011})_2$$

This explains why finite-precision binary hardware stores `0.1` and `0.2` with a small truncation error. As a result, floating-point tests like `0.1 + 0.2 == 0.3` evaluate as false in C, MATLAB, or Python unless compared within a tolerance.

> [!tip] Quick fact
> A reduced fraction $p/q$ terminates in binary if and only if $q$ is a pure power of $2$ ($q = 2^n$, such as halves, quarters, eighths, or sixteenths). Any decimal fraction with $5$ in its reduced denominator (such as $0.1$, $0.2$, $0.3$, or $0.6$) repeats infinitely in base 2 *(Brookshear Ch. 1)*.

### 1.2 Direct power-of-two bridging with fractional padding

Grouping between binary ($2^1$), octal ($2^3$), and hexadecimal ($2^4$) always begins **at the radix point and moves outward** *(Mano Ch. 1)*:

- **Integer part (left of radix point):** pad missing bits on the **left** with leading zeros so the leftmost group has 3 bits (octal) or 4 bits (hexadecimal).
- **Fractional part (right of radix point):** pad missing bits on the **right** with trailing zeros so the rightmost group has 3 bits (octal) or 4 bits (hexadecimal). Padding on the left of the fractional part shifts every bit weight and destroys the value.
- **Octal to hexadecimal (and reverse):** expand each octal digit into 3 bits, keep the radix point fixed, then regroup outward into 4-bit nibbles (adding trailing zeros on the right if the fractional bit count is not a multiple of 4).

### 1.3 Engineering binary codes: BCD, Excess-3, Gray code, and parity

Pure binary is optimal for ALU arithmetic, yet mechanical and industrial instrumentation often requires specialized bit encodings *(Mano Ch. 1; Floyd Ch. 2)*:

| Decimal | Pure Binary | 8421 BCD | Excess-3 (XS-3) | 4-Bit Gray Code |
|---|---|---|---|---|
| `0` | `0000` | `0000` | `0011` | `0000` |
| `1` | `0001` | `0001` | `0100` | `0001` |
| `2` | `0010` | `0010` | `0101` | `0011` |
| `3` | `0011` | `0011` | `0110` | `0010` |
| `4` | `0100` | `0100` | `0111` | `0110` |
| `5` | `0101` | `0101` | `1000` | `0111` |
| `6` | `0110` | `0110` | `1001` | `0101` |
| `7` | `0111` | `0111` | `1010` | `0100` |
| `8` | `1000` | `1000` | `1011` | `1100` |
| `9` | `1001` | `1001` | `1100` | `1101` |

*(Mano Ch. 1; Floyd Ch. 2)*

> [!info] 8421 BCD and Excess-3 codes
> **Binary-Coded Decimal (8421 BCD)** encodes each individual decimal digit (`0` through `9`) as its own 4-bit binary nibble (`0000` through `1001`). The six 4-bit patterns `1010` through `1111` (10 through 15) are **invalid** in BCD. BCD simplifies digital panel meters and seven-segment displays at the cost of lower storage efficiency than pure binary (for example, $95_{10} = 1011111_2$ uses 7 bits in binary, whereas $95_{10} = 1001\ 0101_{\text{BCD}}$ uses 8 bits).
>
> **Excess-3 (XS-3)** is an unweighted code formed by adding $3$ (`0011`) to each BCD digit. Its key property is **self-complementation**: flipping every bit of the Excess-3 code for digit $d$ yields the Excess-3 code for its 9's complement $(9 - d)$ (for instance, `2` is `0101`, whose bitwise inverse `1010` is `7`).
>
> *(Mano Ch. 1; Floyd Ch. 2)*

> [!info] Gray code (reflected binary code)
> **Gray code** is an unweighted unit-distance binary code in which any two consecutive integers differ in **exactly one bit position**.
>
> On an optical rotary shaft encoder attached to a CNC spindle or robotic joint, standard binary switches multiple tracks simultaneously at boundaries such as `0111` (7) to `1000` (8); a microscopic sensor misalignment can momentarily read `1111` (15). That false reading triggers a violent control spike. Gray code eliminates multi-bit transition glitches because only one optical track changes state at every sector boundary.
>
> Conversion equations (for an $n$-bit word with MSB index $n-1$):
>
> $$G_{n-1} = B_{n-1}, \qquad G_i = B_{i+1} \oplus B_i \quad (i = n-2, \dots, 0)$$
>
> $$B_{n-1} = G_{n-1}, \qquad B_i = B_{i+1} \oplus G_i \quad (i = n-2, \dots, 0)$$
>
> *(Mano Ch. 1; Floyd Ch. 2)*

To detect single-bit noise corruption across a serial data link (such as an industrial RS-485 sensor cable), a transmitter appends one extra **parity bit** *(Mano Ch. 1)*:

- **Even parity:** choose the parity bit (`0` or `1`) so the **total** number of `1`s in the message plus parity bit is even.
- **Odd parity:** choose the parity bit so the **total** number of `1`s in the message plus parity bit is odd.

A single parity bit detects any **odd** number of bit flips (1, 3, 5, ...), cannot detect an even number of simultaneous flips, and cannot locate which bit flipped for correction.

![[nsbaf-01-radix-and-gray-encoder.webp|480]]
*(a) Radix conversion roadmap linking decimal, binary, octal, and hexadecimal via Horner's method, repeated division/multiplication, and direct bit grouping; (b) 3-bit Gray-code rotary encoder disk where adjacent sectors differ in exactly one track. Drawn from Mano Ch. 1 and Floyd Ch. 2.*

> [!example] Worked Example 1. Repeating binary fractions, octal-to-hex bridging, duodecimal, and Gray code (Board-style)
> Perform the following conversions: (a) convert $0.2_{10}$ to binary truncated to 8 fractional bits, and compute the absolute truncation error; (b) convert $(375.46)_8$ directly to hexadecimal via binary; (c) convert duodecimal $(1\text{A}8)_{12}$ to decimal using Horner's method; (d) convert 4-bit binary `1011` to Gray code, and convert 4-bit Gray code `1101` back to binary and decimal.
>
> **Basis:** Repeated multiplication by 2, direct 3-bit/4-bit grouping, Horner's nested polynomial evaluation, and XOR Gray equations *(Mano Ch. 1; Floyd Ch. 2)*.
>
> **Step 1. Part (a): Repeated multiplication of $0.2_{10}$ by 2**
> - $0.2 \times 2 = 0.4 \implies b_{-1} = 0$
> - $0.4 \times 2 = 0.8 \implies b_{-2} = 0$
> - $0.8 \times 2 = 1.6 \implies b_{-3} = 1$ (keep $0.6$)
> - $0.6 \times 2 = 1.2 \implies b_{-4} = 1$ (keep $0.2$, cycle repeats)
> - Repeating the 4-bit block `0011` to 8 bits gives $(0.00110011)_2$.
> - Decimal value of the 8-bit truncation:
>
> $$N_{\text{approx}} = 2^{-3} + 2^{-4} + 2^{-7} + 2^{-8} = 0.125 + 0.0625 + 0.0078125 + 0.00390625 = 0.19921875_{10}$$
>
> - Absolute truncation error:
>
> $$E_{\text{abs}} = |0.2 - 0.19921875| = 0.00078125_{10}$$
>
> **Step 2. Part (b): Bridge $(375.46)_8$ through binary to hexadecimal**
> - Expand each octal digit to 3 bits: $3 = 011$, $7 = 111$, $5 = 101$, $4 = 100$, $6 = 110$:
>
> $$(375.46)_8 = (011\ 111\ 101 . 100\ 110)_2$$
>
> - Regroup outward from the binary point into 4-bit nibbles (drop leading zero on left; pad two trailing zeros on right):
>
> $$(1111\ 1101 . 1001\ 1000)_2 = (\text{FD}.98)_{16}$$
>
> - Check in decimal: $3(64)+7(8)+5+4/8+6/64 = 253.59375_{10}$, and $15(16)+13+9/16+8/256 = 253.59375_{10}$.
>
> **Step 3. Part (c): Duodecimal $(1\text{A}8)_{12}$ to decimal by Horner's method ($\text{A} = 10$)**
>
> $$N_{10} = ((1 \times 12) + 10) \times 12 + 8 = 22 \times 12 + 8 = 264 + 8 = 272_{10}$$
>
> **Step 4. Part (d): Binary `1011` to Gray, and Gray `1101` to binary**
> - Binary $B_3 B_2 B_1 B_0 = 1011$:
>   - $G_3 = B_3 = 1$
>   - $G_2 = B_3 \oplus B_2 = 1 \oplus 0 = 1$
>   - $G_1 = B_2 \oplus B_1 = 0 \oplus 1 = 1$
>   - $G_0 = B_1 \oplus B_0 = 1 \oplus 1 = 0$
>   - Gray code $= 1110_{\text{Gray}}$.
> - Gray $G_3 G_2 G_1 G_0 = 1101$:
>   - $B_3 = G_3 = 1$
>   - $B_2 = B_3 \oplus G_2 = 1 \oplus 1 = 0$
>   - $B_1 = B_2 \oplus G_1 = 0 \oplus 0 = 0$
>   - $B_0 = B_1 \oplus G_0 = 0 \oplus 1 = 1$
>   - Binary $= 1001_2 = 9_{10}$.
>
> > [!success] Answer
> > (a) $(0.00110011)_2$, absolute error $= 0.00078125$; (b) $(\text{FD}.98)_{16}$; (c) $272_{10}$; (d) `1011` $\to 1110_{\text{Gray}}$, and $1101_{\text{Gray}} \to 1001_2 = 9_{10}$.

## 2. Unsigned binary arithmetic and radix-complement systems

Inside a processor's arithmetic logic unit (ALU), addition is performed by chaining 1-bit **full-adder** cells from the least significant bit (LSB) to the most significant bit (MSB). Every higher arithmetic operation, including subtraction, multiplication, and division, is built by combining this same adder with bit shifts and complements *(Mano Ch. 1, 4; Stallings Ch. 10)*.

### 2.1 Binary addition, subtraction, and hexadecimal addition

At bit position $i$, a **full adder** sums operand bits $A_i$, $B_i$, and incoming carry $C_i$ to generate sum bit $S_i$ and outgoing carry $C_{i+1}$ *(Mano Ch. 4)*:

$$S_i = A_i \oplus B_i \oplus C_i, \qquad C_{i+1} = A_i B_i + C_i(A_i \oplus B_i)$$

In single-bit binary arithmetic:
- $0 + 0 = 0$, $0 + 1 = 1$, $1 + 0 = 1$, $1 + 1 = 10_2$ (`0`, carry `1`), and $1 + 1 + 1 = 11_2$ (`1`, carry `1`).
- In direct subtraction, $0 - 1$ borrows `1` from the next higher column, which contributes a weight of $2$ to the current column so the difference is $2 - 1 = 1$.

Adding directly in **hexadecimal (base 16)** or **octal (base 8)** follows the exact same positional carry rule: whenever a column sum $s \ge r$, write down the remainder $(s - r)$ in that column and carry `1` to the next column on the left *(Floyd Ch. 2)*.

> [!tip] Quick fact
> In hexadecimal addition, if a column sum is $16$ or greater, subtract $16$ to get the column digit and carry $1$. For example, $\text{A} + \text{C} = 10 + 12 = 22 = 16 + 6$, so write `6` and carry `1` *(Floyd Ch. 2)*.

### 2.2 Shift-and-add binary multiplication and restoring division

Binary multiplication is simpler than decimal multiplication because each multiplier bit is only `0` or `1`: each partial product is either `0` or a left-shifted copy of the multiplicand *(Stallings Ch. 10; Mano Ch. 1)*. Multiplying an $m$-bit unsigned integer by an $n$-bit unsigned integer requires up to $(m + n)$ bits for the exact product (for example, two 4-bit integers produce up to an 8-bit product).

- **Left shift by $k$ bits** (`<< k`): multiplies an unsigned binary integer by $2^k$ (provided no `1` bits shift off the left end).
- **Logical right shift by $k$ bits** (`>> k`): divides an unsigned binary integer by $2^k$ (truncating the fractional remainder).

Unsigned **binary long division** mirrors decimal long division: align the divisor under the leftmost bits of the dividend, compare magnitudes, write quotient bit `1` and subtract when the partial remainder is greater than or equal to the divisor, or write quotient bit `0` and bring down the next dividend bit otherwise. Always verify using the Euclidean division identity from [[Algebra and Equations]]:

$$\text{Dividend} = (\text{Divisor} \times \text{Quotient}) + \text{Remainder}, \qquad 0 \le \text{Remainder} < \text{Divisor}$$

![[nsbaf-02-binary-alu-arithmetic.webp|480]]
*(a) 4-bit ripple-carry full-adder chain propagating carries from LSB ($C_0$) to MSB ($C_4$); (b) shift-and-add partial-product alignment for $1101_2 \times 1011_2 = 10001111_2$. Drawn from Mano Ch. 1 and Ch. 4.*

### 2.3 General $(r-1)$'s and $r$'s radix complements

Hardware designers avoid building a separate subtractor with borrow chains by using **radix complements**. For any $n$-digit non-zero integer $N$ in base $r$ *(Mano Ch. 1)*:

- **Diminished radix complement, $(r-1)$'s complement:** subtract every digit from $(r - 1)$:

$$N_{r-1} = (r^n - 1) - N$$

- **Radix complement, $r$'s complement:** add $1$ to the diminished radix complement:

$$N_r = r^n - N = N_{r-1} + 1$$

| Base ($r$) | Diminished Radix Complement | Radix Complement | Formation Shortcut |
|---|---|---|---|
| **Base 2** | 1's complement | **2's complement** | Flip all bits, then add `1` |
| **Base 8** | 7's complement | 8's complement | Subtract each digit from `7`, then add `1` |
| **Base 10** | 9's complement | **10's complement** | Subtract each digit from `9`, then add `1` |
| **Base 16** | 15's complement | 16's complement | Subtract each digit from `F` (15), then add `1` |

*(Mano Ch. 1)*

To compute unsigned subtraction $M - N$ (both padded to $n$ digits) using the **$r$'s complement**: compute $S = M + (r^n - N)$.
1. If an **end carry** ($r^n$) is produced, $M \ge N$: **discard the end carry** and the remaining $n$ digits give the positive difference $(M - N)$.
2. If **no end carry** is produced, $M < N$: the answer is negative, equal to $-\big(r\text{'s complement of } S\big)$ *(Mano Ch. 1)*.

> [!example] Worked Example 2. Binary multiplication, binary division, hexadecimal addition, and 10's complement subtraction (Board-style)
> Compute: (a) $1101_2 \times 1011_2$; (b) $1011101_2 \div 1010_2$ (quotient and remainder); (c) $\text{3F9A}_{16} + \text{2B7C}_{16}$; (d) $72532_{10} - 3250_{10}$ using 5-digit 10's complement arithmetic.
>
> **Basis:** Shift-and-add multiplication, binary long division, base-16 carry propagation, and $r$'s complement subtraction *(Mano Ch. 1; Floyd Ch. 2)*.
>
> **Step 1. Part (a): Shift-and-add multiplication $1101_2 \times 1011_2$ (Figure 2b)**
> - Bit 0 (`1`): $1101_2 \times 2^0 = 00001101_2$
> - Bit 1 (`1`): $1101_2 \times 2^1 = 00011010_2$
> - Bit 2 (`0`): $00000000_2$
> - Bit 3 (`1`): $1101_2 \times 2^3 = 01101000_2$
> - Sum of partial products:
>
> $$00001101_2 + 00011010_2 = 00100111_2$$
>
> $$00100111_2 + 01101000_2 = 10001111_2$$
>
> - Check in decimal: $13 \times 11 = 143_{10} = 128 + 8 + 4 + 2 + 1 = 10001111_2$.
>
> **Step 2. Part (b): Binary long division $1011101_2 \div 1010_2$**
> - Compare leftmost 4 bits `1011` $\ge$ `1010`: quotient bit `1`; subtract $1011_2 - 1010_2 = 1_2$.
> - Bring down `1` $\to$ `11` $<$ `1010`: quotient bit `0`.
> - Bring down `0` $\to$ `110` $<$ `1010`: quotient bit `0`.
> - Bring down `1` $\to$ `1101` $\ge$ `1010`: quotient bit `1`; subtract $1101_2 - 1010_2 = 11_2$.
> - Quotient $= 1001_2$ ($9_{10}$), Remainder $= 11_2$ ($3_{10}$).
> - Check: $10 \times 9 + 3 = 93_{10} = 1011101_2$.
>
> **Step 3. Part (c): Hexadecimal addition $\text{3F9A}_{16} + \text{2B7C}_{16}$**
> - Column 0 (LSB): $\text{A}(10) + \text{C}(12) = 22 = 16 + 6 \implies$ write `6`, carry `1`.
> - Column 1: $9 + 7 + 1 = 17 = 16 + 1 \implies$ write `1`, carry `1`.
> - Column 2: $\text{F}(15) + \text{B}(11) + 1 = 27 = 16 + 11(\text{B}) \implies$ write `B`, carry `1`.
> - Column 3 (MSB): $3 + 2 + 1 = 6 \implies$ write `6`, carry `0`.
> - Sum $= \text{6B16}_{16}$. Check: $16{,}282 + 11{,}132 = 27{,}414_{10} = 6(4096) + 11(256) + 1(16) + 6$.
>
> **Step 4. Part (d): 5-digit 10's complement subtraction $72532 - 03250$**
> - Pad subtrahend to 5 digits: $N = 03250$.
> - 9's complement of $03250$: $99999 - 03250 = 96749$.
> - 10's complement of $03250$: $96749 + 1 = 96750$.
> - Add to minuend: $72532 + 96750 = 169282$.
> - An end carry (`1`) occurs; discard it to obtain $69282_{10}$.
>
> > [!success] Answer
> > (a) $10001111_2$ ($143_{10}$); (b) Quotient $= 1001_2$ ($9_{10}$), Remainder $= 11_2$ ($3_{10}$); (c) $\text{6B16}_{16}$; (d) $69282_{10}$.

## 3. Signed two's complement arithmetic, BCD correction, and IEEE 754 floating point

Building on the signed integer formats and IEEE 754 layout introduced in [[Computer fundamentals]], real microcontroller firmware must widen registers cleanly, separate unsigned carry flags from signed overflow flags, handle decimal-digit displays in BCD, and decode raw hexadecimal floating-point memory dumps back into physical units *(Stallings Ch. 10; IEEE Std 754-2019)*.

### 3.1 Sign extension, arithmetic shifts, and Carry ($C$) vs. Overflow ($V$)

An $n$-bit two's complement integer has MSB weight $-2^{n-1}$ and positive weights $+2^{n-2}, \dots, +2^0$ *(Stallings Ch. 10)*:

$$V_{\text{signed}} = -b_{n-1} 2^{n-1} + \sum_{i=0}^{n-2} b_i 2^i$$

Zero-padding turns a negative signed integer positive when the CPU moves it from an 8-bit register into a 16-bit or 32-bit register. Instead, the CPU performs **sign extension**: it copies the original MSB (`0` for non-negative, `1` for negative) into every new upper bit position. This preserves the numerical value because $-2^{k} + 2^{k-1} = -2^{k-1}$ *(Stallings Ch. 10)*.

Similarly, dividing a signed two's complement integer by $2$ requires an **arithmetic right shift**, which shifts bits right while **duplicating the MSB** into the vacated leftmost slot so negative numbers remain negative (unlike a logical right shift, which always injects `0`).

> [!info] Carry flag ($C$) versus Signed Overflow flag ($V$)
> The same binary adder executes both unsigned and signed addition; the ALU sets two independent status flags so software can inspect whichever interpretation applies:
> - **Carry flag ($C = C_n$):** equals the carry out of the MSB. $C = 1$ signals **unsigned overflow** (the unsigned sum reached or exceeded $2^n$). For signed two's complement addition, $C_n$ is discarded and does **not** by itself indicate an error.
> - **Overflow flag ($V = C_{n-1} \oplus C_n$):** equals `1` if and only if the carry **into** the MSB ($C_{n-1}$) differs from the carry **out of** the MSB ($C_n$). Equivalently, $V = 1$ when two positive operands yield a negative MSB (`1`), or two negative operands yield a positive MSB (`0`).
>
> *(Stallings Ch. 10; Mano Ch. 4)*

> [!tip] Quick fact
> Adding a positive two's complement number and a negative two's complement number can **never** set the signed overflow flag ($V = 0$ always), even if a carry out ($C = 1$) occurs *(Stallings Ch. 10)*.

### 3.2 Packed BCD addition with $+6$ (`0110`) correction

When an ALU adds two 4-bit BCD digits using an ordinary binary adder, the binary adder counts modulo $16$ rather than modulo $10$. Whenever the 4-bit binary sum falls in the six invalid states `1010` to `1111` ($10$ to $15$) **or** generates a binary carry out of bit 3 (true sum $16$ to $19$), the result lags the true BCD encoding by exactly $6$. Adding the correction factor `0110` ($+6$) skips the six invalid states, restores the correct decimal digit (`0` to `9`), and propagates the decimal carry `1` to the next BCD nibble *(Mano Ch. 1; Floyd Ch. 2)*:

- If 4-bit binary sum $\le 9$ and carry out $= 0$: valid BCD digit; the adder leaves the digit unchanged.
- If 4-bit binary sum $> 9$ **or** carry out $= 1$: add `0110` ($+6$) to that nibble and carry `1` into the next higher BCD digit.

### 3.3 Fixed-point Q-format and reverse IEEE 754 decoding

Low-cost embedded controllers without a floating-point unit often represent real sensor quantities in **fixed-point $Qm.n$ format**, where $m$ integer bits and $n$ fractional bits are stored inside a standard $(m+n)$-bit integer register. Every stored integer count $K$ represents the real value $K \times 2^{-n}$ with a uniform resolution $\Delta = 2^{-n}$ across the entire range.

By contrast, **IEEE Std 754-2019** single precision (32 bits: 1 sign bit $S$, 8 biased exponent bits $E$ with bias $127$, 23 fraction bits $F$) trades uniform spacing for wide dynamic range *(IEEE Std 754-2019; Stallings Ch. 10)*:

| Exponent ($E$) | Fraction ($F$) | Value / Classification |
|---|---|---|
| $E = 0$ (`00000000`) | $F = 0$ | Exact signed zero: $(-1)^S \cdot 0$ |
| $E = 0$ (`00000000`) | $F \ne 0$ | **Subnormal** (gradual underflow): $(-1)^S \times (0.F)_2 \times 2^{-126}$ |
| $1 \le E \le 254$ | Any $F$ | **Normalized**: $(-1)^S \times (1.F)_2 \times 2^{E - 127}$ |
| $E = 255$ (`11111111`) | $F = 0$ | Signed infinity: $\pm\infty$ |
| $E = 255$ (`11111111`) | $F \ne 0$ | **NaN** (Not a Number: $0/0$, $\infty - \infty$, $\sqrt{-1}$) |

*(IEEE Std 754-2019)*

Because a normalized single-precision significand has 23 stored fraction bits after the implicit `1.`, the gap between $1.0$ and the next representable floating-point number is **machine epsilon** *(IEEE Std 754-2019)*:

$$\epsilon_{\text{mach, float}} = 2^{-23} \approx 1.192 \times 10^{-7}, \qquad \epsilon_{\text{mach, double}} = 2^{-52} \approx 2.220 \times 10^{-16}$$

![[nsbaf-03-signed-bcd-ieee754.webp|480]]
*(a) 8-bit two's complement addition of $(-75) + (-68)$ showing carry out $C_8 = 1$, carry into MSB $C_7 = 0$, and signed overflow $V = C_7 \oplus C_8 = 1$; (b) reverse IEEE 754 single-precision decoding of `0x42C88000` to $+100.25_{10}$. Drawn from Stallings Ch. 10 and IEEE Std 754-2019.*

> [!example] Worked Example 3. Two's complement flags, sign extension, BCD addition, and IEEE 754 decoding (Board-style)
> (a) Perform $(-75) - (+68)$ in 8-bit two's complement, report both the carry flag $C_8$ and signed overflow flag $V$, and sign-extend $-42_{10}$ from 8 bits to 16 bits in hexadecimal.
> (b) Compute $58_{10} + 79_{10}$ in packed 8421 BCD using the $+6$ correction rule.
> (c) Decode the IEEE 754 single-precision words `0x42C88000` and `0xBE200000` to exact decimal values.
>
> **Basis:** 8-bit two's complement range $[-128, +127]$, BCD $+6$ adjustment, and IEEE 754 single precision with bias $= 127$ *(Stallings Ch. 10; Mano Ch. 1; IEEE Std 754-2019)*.
>
> **Step 1. Part (a): 8-bit two's complement $(-75) + (-68)$ (Figure 3a)**
> - $+75_{10} = 01001011_2 \implies -75_{10} = 10110101_2$.
> - $+68_{10} = 01000100_2 \implies -68_{10} = 10111100_2$.
> - Add bit by bit:
>
> $$10110101_2 + 10111100_2 = (1)\ 01110001_2$$
>
> - Carry into bit 7 (MSB): $C_7 = 0$; carry out of bit 7: $C_8 = 1$.
> - Overflow flag: $V = C_7 \oplus C_8 = 0 \oplus 1 = 1$. Two negative numbers produced MSB `0` ($+113_{10}$) because the true sum $-143 < -128$; **signed overflow occurred**.
> - Sign extension of $-42_{10}$: $+42_{10} = 00101010_2 \implies -42_{10} = 11010110_2 = \text{0xD6}$ (8-bit). Copying the MSB (`1`) into the upper 8 bits gives `11111111 11010110` $= \text{0xFFD6}$ (16-bit).
>
> **Step 2. Part (b): Packed BCD addition $58 + 79$**
> - Ones nibble: $8 + 9 = 1000_2 + 1001_2 = 1\ 0001_2$ ($17 > 9$, binary carry $= 1$). Add `0110` ($+6$): $0001_2 + 0110_2 = 0111_2$ (`7`), with decimal carry `1` to the tens nibble.
> - Tens nibble: $5 + 7 + 1 = 0101_2 + 0111_2 + 0001_2 = 1101_2$ ($13 > 9$). Add `0110` ($+6$): $1101_2 + 0110_2 = 1\ 0011_2$, giving digit `0011` (`3`) and decimal carry `1` (`0001`) to the hundreds nibble.
> - Final BCD result: `0001 0011 0111` $= 137_{\text{BCD}}$.
>
> **Step 3. Part (c): Decode `0x42C88000` (Figure 3b)**
> - Expand hex to 32 bits: `0100 0010 1100 1000 1000 0000 0000 0000`.
> - Partition $(1, 8, 23)$: $S = 0$, $E = 10000101_2 = 133_{10}$, $F = 10010001000\dots_2$.
> - True exponent: $e = 133 - 127 = +6$.
> - Evaluate value:
>
> $$V = (+1) \times (1.10010001)_2 \times 2^6 = (1100100.01)_2 = 64 + 32 + 4 + 0.25 = +100.25_{10}$$
>
> **Step 4. Part (c): Decode `0xBE200000`**
> - Expand hex to 32 bits: `1011 1110 0010 0000 0000 0000 0000 0000`.
> - Partition $(1, 8, 23)$: $S = 1$, $E = 01111100_2 = 124_{10}$, $F = 0100000\dots_2$.
> - True exponent: $e = 124 - 127 = -3$.
> - Evaluate value:
>
> $$V = (-1) \times (1.01)_2 \times 2^{-3} = -(1 + 0.25) \times \frac{1}{8} = -\frac{1.25}{8} = -0.15625_{10}$$
>
> > [!success] Answer
> > (a) 8-bit sum `01110001` with $C_8 = 1$ and $V = 1$ (signed overflow); $-42_{10}$ sign-extended to 16 bits is `0xFFD6`. (b) `0001 0011 0111` ($137_{\text{BCD}}$). (c) `0x42C88000` $= +100.25_{10}$; `0xBE200000` $= -0.15625_{10}$.

## 4. Boolean algebra, Huntington's postulates, duality, and canonical forms

Real-number algebra from [[Algebra and Equations]] governs continuous physical magnitudes, where $a + a = 2a$ and every non-zero number has a multiplicative inverse. Digital switching circuits operate on a two-element set $B = \{0, 1\}$ with two binary operations (OR `+` and AND `·`) and one unary complement ($\overline{A}$). Because $1 + 1 = 1$ rather than $2$, Boolean algebra obeys a sharper set of identities that lets engineers reduce complex relay or PLC interlocks into minimal gate networks *(Mano Ch. 2)*.

### 4.1 Huntington's postulates, duality, and the consensus theorem

Edward Huntington formalized Boolean algebra with four core postulate pairs over a set $B$ containing at least two distinct elements `0` and `1` *(Mano Ch. 2)*:

1. **Identity:** $A + 0 = A$ and $A \cdot 1 = A$.
2. **Commutative:** $A + B = B + A$ and $A \cdot B = B \cdot A$.
3. **Distributive:** $A \cdot (B + C) = A \cdot B + A \cdot C$ and **$A + (B \cdot C) = (A + B) \cdot (A + C)$**.
4. **Complement:** for every $A \in B$, there exists $\overline{A} \in B$ such that $A + \overline{A} = 1$ and $A \cdot \overline{A} = 0$.

Notice that every postulate appears in a symmetric pair. This symmetry establishes the **Principle of Duality**: any valid Boolean identity remains valid if you interchange every `+` with `·` and every `0` with `1` while variables and complements stay untouched *(Mano Ch. 2)*.

> [!info] Consensus theorem
> The **Consensus Theorem** eliminates a redundant product term (or sum term in its dual) whose literals are already covered by a pair of terms containing one variable in both true and complemented form:
>
> $$AB + \overline{A}C + BC = AB + \overline{A}C$$
>
> Dual form:
>
> $$(A + B)(\overline{A} + C)(B + C) = (A + B)(\overline{A} + C)$$
>
> Proof: multiply the consensus term $BC$ by $(A + \overline{A}) = 1$, giving $ABC + \overline{A}BC$, then absorb into $AB$ and $\overline{A}C$: $AB(1 + C) + \overline{A}C(1 + B) = AB + \overline{A}C$.
>
> *(Mano Ch. 2)*

> [!tip] Quick fact
> **Operator precedence** in Boolean expressions (highest to lowest): (1) Parentheses, (2) NOT ($\overline{A}$), (3) AND ($\cdot$), (4) OR ($+$). Also note that taking the **dual** of a function is NOT the same as taking its **complement**: taking the complement via generalized De Morgan's theorem swaps `+` $\leftrightarrow$ `·` and `0` $\leftrightarrow$ `1` **and** complements every individual literal *(Mano Ch. 2)*.

### 4.2 Canonical SOP and POS forms and index-set conversion

As introduced in [[Computer fundamentals]], every $n$-variable Boolean function has a unique **canonical Sum of Products (SOP)** built from the minterms $m_i$ where $F = 1$, and a unique **canonical Product of Sums (POS)** built from the maxterms $M_i$ where $F = 0$. Each minterm $m_i$ and maxterm $M_i$ with the same decimal index $i$ are exact complements ($M_i = \overline{m_i}$): in a minterm, `1` is uncomplemented and `0` is complemented; in a maxterm, **`0` is uncomplemented and `1` is complemented** *(Mano Ch. 2)*.

To expand any non-canonical SOP term missing variable $X$, multiply it by $(X + \overline{X}) = 1$ and distribute. To expand any non-canonical POS sum term missing variable $X$, add $(X \cdot \overline{X}) = 0$ and apply the OR-over-AND distributive law. Because the `1`-rows and `0`-rows partition the $2^n$ rows of the truth table $\mathcal{U} = \{0, 1, \dots, 2^n - 1\}$:

$$F = \sum m(\mathcal{S}) = \prod M(\mathcal{U} \setminus \mathcal{S}), \qquad \overline{F} = \sum m(\mathcal{U} \setminus \mathcal{S}) = \prod M(\mathcal{S})$$

![[nsbaf-04-boolean-duality-canonical.webp|480]]
*(a) Core algebraic laws where Boolean algebra departs from real-number field axioms; (b) truth table and canonical SOP/POS index-set partition for $H(A,B,C) = A + \overline{B}C$. Drawn from Mano Ch. 2.*

> [!example] Worked Example 4. Consensus simplification, generalized De Morgan complement, and canonical forms (Board-style)
> (a) Simplify $F = XY + \overline{X}Z + YZ + XYZ$ using Boolean theorems.
> (b) Find the simplified complement $\overline{G}$ of $G = (A + \overline{B}C)(\overline{A} + D)$ using De Morgan's theorems.
> (c) Expand $H(A,B,C) = A + \overline{B}C$ into canonical SOP ($\sum m$) and canonical POS ($\prod M$).
>
> **Basis:** Absorption, consensus theorem, generalized De Morgan's theorems, and canonical minterm/maxterm expansion *(Mano Ch. 2)*.
>
> **Step 1. Part (a): Simplify $F = XY + \overline{X}Z + YZ + XYZ$**
> - Apply absorption on $XY + XYZ = XY(1 + Z) = XY$:
>
> $$F = XY + \overline{X}Z + YZ$$
>
> - Recognize $YZ$ as the consensus term of $XY$ and $\overline{X}Z$ (variable $X$ appears complemented and uncomplemented). Drop $YZ$ by the Consensus Theorem:
>
> $$F = XY + \overline{X}Z$$
>
> **Step 2. Part (b): Complement $G = (A + \overline{B}C)(\overline{A} + D)$**
> - Apply De Morgan across the outer AND:
>
> $$\overline{G} = \overline{A + \overline{B}C} + \overline{\overline{A} + D}$$
>
> - Apply De Morgan across each inner OR and involution ($\overline{\overline{A}} = A$):
>
> $$\overline{G} = \overline{A} \cdot \overline{\overline{B}C} + A \cdot \overline{D} = \overline{A}(B + \overline{C}) + A\overline{D}$$
>
> **Step 3. Part (c): Expand $H(A,B,C) = A + \overline{B}C$ into canonical SOP (Figure 4b)**
> - Term $A$ misses $B$ and $C$: multiply by $(B + \overline{B})(C + \overline{C})$:
>
> $$A = A\overline{B}\overline{C} + A\overline{B}C + AB\overline{C} + ABC = m_4 + m_5 + m_6 + m_7$$
>
> - Term $\overline{B}C$ misses $A$: multiply by $(A + \overline{A})$:
>
> $$\overline{B}C = \overline{A}\overline{B}C + A\overline{B}C = m_1 + m_5$$
>
> - Combine (dropping duplicate $m_5$ by idempotence $m_5 + m_5 = m_5$):
>
> $$H(A,B,C) = \sum m(1, 4, 5, 6, 7)$$
>
> **Step 4. Part (c): Convert directly to canonical POS by index complement**
> - Missing indices from $\{0, 1, 2, 3, 4, 5, 6, 7\}$ are $\{0, 2, 3\}$:
>
> $$H(A,B,C) = \prod M(0, 2, 3) = (A + B + C)(A + \overline{B} + C)(A + \overline{B} + \overline{C})$$
>
> > [!success] Answer
> > (a) $F = XY + \overline{X}Z$; (b) $\overline{G} = \overline{A}(B + \overline{C}) + A\overline{D}$; (c) $H = \sum m(1, 4, 5, 6, 7) = \prod M(0, 2, 3)$.

## 5. Karnaugh maps (4-variable and don't-cares) and universal gate synthesis

Algebraic simplification depends on spotting the right theorem at the right step. A **4-variable Karnaugh map (K-map)** turns minimization into a visual geometry problem on a $4 \times 4$ Gray-code grid of 16 cells, handling up to 4 sensor inputs (such as pressure, temperature, flow, and interlock switches in a boiler or hydraulic press) without guesswork *(Mano Ch. 3; Floyd Ch. 4)*.

### 5.1 4-variable K-map geometry, prime implicants, and POS minimization

On a 4-variable K-map with rows indexed by $AB \in \{00, 01, 11, 10\}$ and columns by $CD \in \{00, 01, 11, 10\}$, opposite edges wrap around like a torus *(Mano Ch. 3)*:
- Top row (`00`) is adjacent to bottom row (`10`).
- Leftmost column (`00`) is adjacent to rightmost column (`10`).
- **The four corner cells** $\{m_0, m_2, m_8, m_{10}\}$ are mutually adjacent and form a single **4-cell quad** whose simplified term is $\overline{B}\overline{D}$.

Each valid rectangular power-of-two loop eliminates $k$ variables: a loop of $2$ cells eliminates $1$ variable (leaving 3 literals), $4$ cells eliminates $2$ variables (leaving 2 literals), and $8$ cells eliminates $3$ variables (leaving 1 literal).

> [!info] Prime implicant and essential prime implicant
> A **prime implicant (PI)** is a valid power-of-two K-map loop that cannot be expanded into any larger valid loop. An **essential prime implicant (EPI)** is a prime implicant that covers at least one `1`-minterm covered by **no other** prime implicant.
>
> Minimization procedure: always select every essential prime implicant first, then choose the fewest remaining prime implicants needed to cover any uncovered `1`s.
>
> *(Mano Ch. 3)*

To obtain a **minimal POS** expression directly from the same K-map: group the **`0`-cells** into maximal power-of-two loops to write minimal SOP for $\overline{F}$, then complement both sides using De Morgan's theorem (each `0`-loop becomes a sum factor where `0` is uncomplemented and `1` is complemented) *(Mano Ch. 3)*.

### 5.2 Don't-care conditions ($X$)

In physical systems, certain input combinations never occur (for example, the six unused 4-bit BCD codes `1010` through `1111`, or mutually exclusive limit switches on opposite ends of a pneumatic cylinder). Those rows are marked as **don't-care conditions** ($d$ or $X$) on the K-map *(Mano Ch. 3; Floyd Ch. 4)*:

- Treat an $X$ as `1` **only when** including it allows a strictly larger power-of-two loop (converting a single into a pair, a pair into a quad, or a quad into an octet).
- Treat an $X$ as `0` otherwise. **Never** create a loop that covers only $X$ cells, because that adds unnecessary gate hardware.

### 5.3 Universal NAND-only and NOR-only synthesis (bubble pushing)

Digital IC families (TTL and CMOS) implement **NAND** and **NOR** gates with fewer transistors and faster switching times than pure AND or OR gates *(Mano Ch. 3)*. Because every minimal SOP expression is a 2-level **AND-OR** network, inserting two inverting bubbles along every wire connecting Level 1 to Level 2 leaves the logic function unchanged ($\overline{\overline{X}} = X$):
- An AND gate with an output bubble becomes a **NAND** gate.
- An OR gate with inverted inputs ($\overline{X} + \overline{Y} = \overline{X \cdot Y}$) becomes a **NAND** gate by De Morgan's theorem.

Thus, any 2-level **AND-OR (SOP)** circuit converts directly 1-for-1 into a 2-level **NAND-NAND** circuit (with any single-literal term entering the final NAND gate inverted). Dually, any 2-level **OR-AND (POS)** circuit converts 1-for-1 into a 2-level **NOR-NOR** circuit *(Mano Ch. 3; Floyd Ch. 3)*.

> [!tip] Quick fact
> 2-level universal conversion rules: **SOP (AND-OR) $\longrightarrow$ NAND-NAND**; **POS (OR-AND) $\longrightarrow$ NOR-NOR**. To build a NOT gate from a 2-input NAND or NOR gate, tie both inputs together: $\overline{A \cdot A} = \overline{A}$ and $\overline{A + A} = \overline{A}$ *(Mano Ch. 3)*.

![[nsbaf-05-kmap4-nand-synthesis.webp|480]]
*(a) 4-variable Karnaugh map for $F(A,B,C,D) = \sum m(0, 2, 5, 7, 8, 10, 11) + d(13, 15)$ showing the four-corner quad ($\overline{B}\overline{D}$), central quad ($BD$) using both don't-cares, and horizontal pair ($A\overline{B}C$); (b) equivalent 2-level NAND-NAND network obtained by bubble pushing. Drawn from Mano Ch. 3.*

> [!example] Worked Example 5. 4-variable K-map with don't-cares, minimal POS, and NAND-only synthesis (Board-style)
> Given $F(A,B,C,D) = \sum m(0, 2, 5, 7, 8, 10, 11) + d(13, 15)$:
> (a) Find the minimal SOP expression using a 4-variable K-map and identify all essential prime implicants.
> (b) Find the minimal POS expression from the same K-map.
> (c) Implement the minimal SOP expression using NAND gates (assuming complemented inputs $\overline{B}$ and $\overline{D}$ are available, then state the count if only uncomplemented inputs are available).
>
> **Basis:** 4-variable Gray-code K-map with torus wrap-around, don't-care expansion, and bubble pushing *(Mano Ch. 3)*.
>
> **Step 1. Part (a): Plot `1`s and `X`s and form maximal loops (Figure 5a)**
> - **Four-corner wrap-around quad** $\{m_0, m_2, m_8, m_{10}\}$: across these four cells, $A$ toggles (`0`/`1`), $C$ toggles (`0`/`1`), while $B = 0$ and $D = 0$ stay fixed $\implies \overline{B}\overline{D}$. Essential because $m_0, m_2, m_8$ belong to no other prime implicant.
> - **Central quad** $\{m_5, m_7, m_{13}(X), m_{15}(X)\}$: including both don't-cares expands the pair $\{m_5, m_7\}$ into a quad where $B = 1$ and $D = 1$ stay fixed $\implies BD$. Essential because $m_5$ and $m_7$ belong to no other prime implicant.
> - **Bottom-right pair** $\{m_{11}, m_{10}\}$: row $AB = 10$, columns $CD = 11, 10$, where $A = 1, B = 0, C = 1$ stay fixed $\implies A\overline{B}C$. Essential because $m_{11}$ is not covered by any other loop (cannot pair with $m_{15}$ alone to beat a 2-cell loop, and $\{m_{11}, m_{15}\}$ would give $ACD$, an alternative pair with the same literal count).
> - Minimal SOP:
>
> $$F(A,B,C,D) = \overline{B}\overline{D} + BD + A\overline{B}C$$
>
> **Step 2. Part (b): Group the `0`-cells $\{m_1, m_3, m_4, m_6, m_9, m_{12}, m_{14}\}$ for minimal POS**
> - Wrap-around quad $\{m_4, m_6, m_{12}, m_{14}\}$ (rows $AB = 01, 11$; columns $CD = 00, 10$): $B = 1, D = 0 \implies$ product term $B\overline{D}$ in $\overline{F}$, which yields POS factor $(\overline{B} + D)$.
> - Pair $\{m_1, m_3\}$ (row $AB = 00$, cols $CD = 01, 11$): $A = 0, B = 0, D = 1 \implies \overline{A}\overline{B}D$ in $\overline{F}$, which yields POS factor $(A + B + \overline{D})$.
> - Vertical wrap-around pair $\{m_1, m_9\}$ (rows $AB = 00, 10$, col $CD = 01$): $B = 0, C = 0, D = 1 \implies \overline{B}\overline{C}D$ in $\overline{F}$, which yields POS factor $(B + C + \overline{D})$.
> - Minimal POS:
>
> $$F(A,B,C,D) = (\overline{B} + D)(A + B + \overline{D})(B + C + \overline{D})$$
>
> **Step 3. Part (c): Convert minimal SOP to 2-level NAND-NAND (Figure 5b)**
> - Double-negate $F$ and apply De Morgan to the outer OR:
>
> $$F = \overline{\overline{\overline{B}\overline{D} + BD + A\overline{B}C}} = \overline{\overline{(\overline{B}\overline{D})} \cdot \overline{(BD)} \cdot \overline{(A\overline{B}C)}}$$
>
> - Level 1 requires 3 NAND gates: NAND 1 ($\overline{B}, \overline{D}$), NAND 2 ($B, D$), and NAND 3 (3-input: $A, \overline{B}, C$).
> - Level 2 requires 1 3-input NAND gate (NAND 4) combining the three Level-1 outputs.
> - Total with complemented inputs available: **4 NAND gates**. If only uncomplemented inputs $A, B, C, D$ are available, add 2 tied-input NAND inverters for $\overline{B}$ and $\overline{D}$ for a total of **6 NAND gates**.
>
> > [!success] Answer
> > (a) Minimal SOP: $F = \overline{B}\overline{D} + BD + A\overline{B}C$ (all three loops essential for this selection); (b) Minimal POS: $F = (\overline{B} + D)(A + B + \overline{D})(B + C + \overline{D})$; (c) 4 NAND gates (6 NAND gates if $\overline{B}$ and $\overline{D}$ must be generated by tied-input NAND inverters).

## 6. Structured flowcharting, pseudocode translation, and algorithm tracing

Before writing C or MATLAB code to size a pipe network or iterate a root-finding solver, an engineer maps the control flow visually with a **flowchart** or textually with **pseudocode**. A clean flowchart exposes missing boundary checks (such as division by zero or infinite loops) before any compiler sees the code *(Brookshear Ch. 5; ISO/IEC 5807:1985)*.

### 6.1 Extended ISO/IEC 5807:1985 symbols and drawing rules

[[Computer fundamentals]] introduced the five core symbols (Terminator, Process, Input/Output, Decision, On-page Connector). Full engineering flowcharts under **ISO/IEC 5807:1985** add three structural symbols *(ISO/IEC 5807:1985)*:

- **Predefined Process** (rectangle with double vertical side bars): invokes an external subroutine or library function defined in its own flowchart (for example, `Call FrictionFactor(Re, e/D)`).
- **Preparation** (elongated hexagon): initializes loop counters, accumulators, or configuration switches before entering a loop.
- **Off-Page Connector** (home-plate pentagon pointing downward): transfers flow to a matching labeled pentagon on another drawing sheet.

Four drawing rules keep every flowchart unambiguous:
1. Main flow runs **top-to-bottom** and **left-to-right**, with arrowheads mandatory on any line that turns upward or leftward (such as a loop-back line).
2. Every **Process** and **I/O** box has exactly one entry flowline and one exit flowline.
3. Every **Decision** diamond has one entry and at least two clearly labeled exit branches (`Yes`/`No` or `True`/`False`).
4. A single `START` terminator enters the chart, and all termination paths converge cleanly to `STOP` (or `RETURN`).

### 6.2 Structured control patterns: nested selection and loop idioms

Any engineering computation combines the three Bohm-Jacopini structures (sequence, selection, iteration) into recurring idioms *(Brookshear Ch. 5)*:

- **Multi-way nested selection (ladder `if / else if / else`):** partitions a continuous engineering variable into mutually exclusive bands. For pipe flow, testing $Re < 2300$ (laminar), else if $Re \le 4000$ (transitional), else (turbulent) requires only **two** decision diamonds to classify three regimes without gap or overlap.
- **Counter-controlled loop:** repeats a known number of times $N$ using an initialization (`i = 1`), a pre-test condition (`i <= N`), and an update (`i = i + 1`). If the body executes $N$ times, the pre-test diamond is evaluated **$N + 1$ times**.
- **Sentinel-controlled loop:** reads an unknown number of measurements until a special out-of-range **sentinel value** (such as `-1` or `-999`) arrives. A **priming read** before the loop tests the very first value so that an empty data stream (`-1` entered immediately) skips the loop body and avoids dividing by `count = 0`.
- **Accumulator and extrema idiom:** initializes `sum = 0`, `count = 0`, and sets `max` (or `min`) to the **first valid data item** rather than `0` (initializing `max = 0` fails whenever all measured temperatures or pressures are negative).

> [!tip] Quick fact
> Never initialize a running maximum `max = 0` when sensor inputs can be negative: if every reading is below zero (for example, $-15^\circ\text{C}$, $-8^\circ\text{C}$, $-22^\circ\text{C}$), `max` falsely reports `0`. Initialize `max` to the **first valid reading** instead *(Brookshear Ch. 5)*.

### 6.3 Dry-run trace tables and loop invariants

A **dry-run trace table** simulates the CPU by hand: list every program variable and decision test as a column, and record a new row each time a condition is tested or a variable changes. To prove an iterative algorithm terminates with the right answer, engineers check two formal properties *(Brookshear Ch. 5)*:

- **Loop invariant:** a mathematical relation that stays true before the first iteration and after every subsequent iteration (for the Euclidean GCD algorithm, $\gcd(a, b)$ remains constant across every replacement $(a, b) \leftarrow (b, a \bmod b)$).
- **Termination variant:** a non-negative integer quantity that strictly decreases on every pass through the loop body (in Euclid's algorithm, $b$ strictly decreases because $0 \le a \bmod b < b$, so $b$ reaches $0$ in finite steps).

![[nsbaf-06-iso5807-engineering-flowchart.webp|480]]
*(a) Extended ISO/IEC 5807:1985 flowchart symbol taxonomy including Predefined Process, Preparation, and Off-Page Connector; (b) structured pre-test flowchart for the Euclidean GCD algorithm. Drawn from ISO/IEC 5807:1985 and Brookshear Ch. 5.*

> [!example] Worked Example 6. Dry-run trace tables for Euclidean GCD and sentinel-controlled sensor averaging (Board-style)
> (a) Construct a complete dry-run trace table for the Euclidean GCD flowchart in Figure 6(b) with inputs $a = 252$ and $b = 105$. Report the final output, the number of loop body executions, and the number of condition checks (`b != 0`).
> (b) Trace a sentinel-controlled temperature logger with priming read (sentinel `-1`) on the input stream `72, 85, 68, 91, -1` to find `count`, `sum`, `max`, and `avg`. Explain what happens if the input stream begins immediately with `-1`.
>
> **Basis:** Pre-test `while` loop semantics, modulo arithmetic, and priming-read sentinel guard *(Brookshear Ch. 5; ISO/IEC 5807:1985)*.
>
> **Step 1. Part (a): Dry-run trace table for Euclidean GCD with $(a, b) = (252, 105)$**
>
> | Step | Test `b != 0` | Result | `r = a mod b` | `a` after body | `b` after body |
> |---|---|---|---|---|---|
> | Init | N/A | N/A | N/A | `252` | `105` |
> | Check 1 | `105 != 0` | True (Body 1) | $252 \bmod 105 = 42$ | `105` | `42` |
> | Check 2 | `42 != 0` | True (Body 2) | $105 \bmod 42 = 21$ | `42` | `21` |
> | Check 3 | `21 != 0` | True (Body 3) | $42 \bmod 21 = 0$ | `21` | `0` |
> | Check 4 | `0 != 0` | False (Exit) | N/A | `21` | `0` |
>
> - Check loop invariant: $\gcd(252, 105) = \gcd(105, 42) = \gcd(42, 21) = \gcd(21, 0) = 21$.
> - Output $= 21$; loop body runs $3$ times; pre-test condition is checked $3 + 1 = 4$ times.
>
> **Step 2. Part (b): Sentinel-controlled accumulator trace (`72, 85, 68, 91, -1`)**
> - Initialize `count = 0` and `sum = 0`, then read the first sample `x = 72`.
>
> | Step | `x` read | Test `x != -1` | `count` | `sum` | `max` |
> |---|---|---|---|---|---|
> | Priming | `72` | True (Body 1) | `1` | `72` | `72` |
> | Iter 2 | `85` | True (Body 2) | `2` | `157` | `85` |
> | Iter 3 | `68` | True (Body 3) | `3` | `225` | `85` |
> | Iter 4 | `91` | True (Body 4) | `4` | `316` | `91` |
> | Exit | `-1` | False (Exit) | `4` | `316` | `91` |
>
> - Post-loop guard checks `count > 0` (True), then computes:
>
> $$\text{avg} = \frac{\text{sum}}{\text{count}} = \frac{316}{4} = 79.00$$
>
> - If `-1` is entered first, the pre-test `x != -1` is immediately false (0 body executions), `count` remains `0`, and the post-loop `if count > 0` branch skips division to prevent a runtime division-by-zero crash.
>
> > [!success] Answer
> > (a) $\text{GCD} = 21$; body runs $3$ times; condition checked $4$ times. (b) `count = 4`, `sum = 316`, `max = 91`, `avg = 79.00`; an immediate `-1` exits with 0 iterations and is caught by the `count > 0` guard.

## 7. Self-checks

> [!question]- 1. Why does $0.3_{10}$ repeat infinitely in binary, whereas $0.375_{10}$ terminates after 3 binary places?
> > [!success]- Answer
> > In reduced form, $0.3_{10} = 3/10 = 3/(2 \times 5)$ contains a factor of $5$ in its denominator, which does not divide any power of $2$, so repeated multiplication by $2$ cycles forever ($0.0100110011\dots_2$). By contrast, $0.375_{10} = 3/8 = 3/2^3$ has a pure power of $2$ in its denominator and terminates cleanly at $(0.011)_2$.

> [!question]- 2. Compare the bit transitions from decimal 7 (`0111`) to decimal 8 (`1000`) in pure binary versus 4-bit Gray code. Why does this matter on a rotary shaft encoder?
> > [!success]- Answer
> > Pure binary flips all **four** bits simultaneously (`0111` $\to$ `1000`). In 4-bit Gray code, 7 is `0100` and 8 is `1100`, so only **one** bit (the MSB) changes. On an optical shaft encoder, a single-bit change prevents transient false position readings caused by tiny mechanical misalignments across tracks.

> [!question]- 3. When adding two 8-bit numbers in a CPU, the adder produces $C_8 = 1$ (carry out) and $C_7 = 1$ (carry into the MSB). Did unsigned overflow occur? Did signed two's complement overflow occur?
> > [!success]- Answer
> > **Unsigned overflow occurred** because $C_8 = 1$ means the unsigned sum reached or exceeded $256$. **Signed two's complement overflow did NOT occur** because $V = C_7 \oplus C_8 = 1 \oplus 1 = 0$ (for example, adding $-1$ (`11111111`) and $-1$ (`11111111`) gives `11111110` $= -2$ with $C_7 = 1, C_8 = 1$).

> [!question]- 4. What happens if you forget to add `0110` ($+6$) during packed BCD addition of `0111` (7) and `0101` (5)?
> > [!success]- Answer
> > Raw binary addition gives `1100` ($12_{10}$), which is an **invalid BCD nibble** (not a legal digit `0`–`9`) and produces no carry to the tens place. Adding `0110` ($+6$) converts `1100` to `1 0010` (`0001 0010` $= 12_{\text{BCD}}$).

> [!question]- 5. Decode the IEEE 754 single-precision hex word `0x41200000` into decimal without a calculator.
> > [!success]- Answer
> > Binary: `0 10000010 0100000...`. Here $S = 0$ (positive), $E = 130 \implies e = 130 - 127 = 3$, and $1.F = (1.01)_2 = 1.25$. Thus $V = (+1) \times 1.25 \times 2^3 = +10.0_{10}$.

> [!question]- 6. Apply the Principle of Duality to the absorption law $A + AB = A$ and to the consensus theorem $AB + \overline{A}C + BC = AB + \overline{A}C$.
> > [!success]- Answer
> > Swapping `+` $\leftrightarrow$ `·` yields $A(A + B) = A$ and $(A + B)(\overline{A} + C)(B + C) = (A + B)(\overline{A} + C)$.

> [!question]- 7. A `for` loop initializes `k = 0`, tests `k < 10`, and increments `k = k + 2` after each body execution. How many times does the body execute, how many times is `k < 10` evaluated, and what is the final value of `k` after exit?
> > [!success]- Answer
> > The body runs for $k = 0, 2, 4, 6, 8$ (**5 times**). Because it is a pre-test loop, `k < 10` is evaluated $5 + 1 = \mathbf{6\text{ times}}$ (failing on $k = 10$). The final value of `k` after loop exit is **`10`**.

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Arbitrary-base conversions, repeating fractions, and binary codes
- **Spot it:** Keywords "duodecimal", "base $r$", "octal to hexadecimal", "Gray code", "BCD", or "Excess-3".
- **3-Minute Steps:**
  1. Base $r \to$ decimal: use Horner's nested multiply-add from left to right for integers; sum $d_{-i} r^{-i}$ for fractions.
  2. Octal $\leftrightarrow$ hex: expand each digit to 3 (or 4) bits, keep the radix point fixed, pad left on integer / right on fraction, then regroup.
  3. Binary $\to$ Gray: keep MSB, XOR adjacent binary pairs ($G_i = B_{i+1} \oplus B_i$). Gray $\to$ binary: keep MSB, XOR running binary bit with next Gray bit ($B_i = B_{i+1} \oplus G_i$).
- **Traps & conventions:** Never pad fractional bits on the left of the radix point; duodecimal uses $\text{A}=10, \text{B}=11$.
- **Sanity check:** A larger base $r$ always produces an equal or shorter digit string for the same integer.

### Pattern 2: Binary multiplication, division, hex addition, and radix complements
- **Spot it:** Product/quotient of two binary strings, sum of 4-digit hex numbers, or "$r$'s / $(r-1)$'s complement subtraction".
- **3-Minute Steps:**
  1. For binary multiply/divide, convert short operands to decimal first to know the exact target answer, then write the binary shifts or subtraction steps.
  2. For hex addition, convert A–F to 10–15 per column; whenever column sum $\ge 16$, subtract 16 and carry 1.
  3. For $r$'s complement subtraction $M - N$, pad $N$ to $n$ digits, form $(r^n - N)$, add to $M$; discard end carry if present, otherwise negate and take $r$'s complement again.
- **Traps & conventions:** Forgetting leading zeros on the subtrahend $N$ before taking the complement breaks the $n$-digit alignment.
- **Sanity check:** Verify division with $\text{Divisor} \times \text{Quotient} + \text{Remainder} = \text{Dividend}$.

### Pattern 3: Two's complement overflow, sign extension, BCD, and IEEE 754 decoding
- **Spot it:** 8-bit signed subtraction, "carry vs. overflow", "sign extend", "BCD sum", or an 8-character hex IEEE 754 word (`0x...`).
- **3-Minute Steps:**
  1. Two's complement range check: if true decimal sum leaves $[-2^{n-1}, +(2^{n-1}-1)]$, then $V = 1$ (overflow). Hardware rule: $V = C_{n-1} \oplus C_n$.
  2. BCD sum: add 4-bit nibbles; if nibble $> 9$ or carry out $= 1$, add `0110` ($+6$) and carry `1` left.
  3. IEEE 754 decode: expand 8 hex digits to 32 bits, split `1 | 8 | 23`, compute $e = E - 127$, then evaluate $(-1)^S \times (1.F)_2 \times 2^e$.
- **Traps & conventions:** Leading bit of $E$ is the 2nd bit of the 1st hex digit, and the last bit of $E$ is the 1st bit of the 3rd hex digit (do not align $E$ on nibble boundaries!).
- **Sanity check:** For IEEE 754 single precision, hex starting with `4` is positive with $E \ge 128$ ($|V| \ge 2.0$); hex starting with `3` or `B` with $E < 127$ has $|V| < 1.0$.

### Pattern 4: Boolean simplification, 4-variable K-maps with don't-cares, and NAND synthesis
- **Spot it:** Expressions with bars over sums/products, $\sum m(\dots) + d(\dots)$, "minimal SOP/POS", or "minimum NAND gates".
- **3-Minute Steps:**
  1. Algebraic: check absorption ($A + AB = A$) and consensus ($AB + \overline{A}C + BC = AB + \overline{A}C$) before expanding.
  2. 4-variable K-map: label rows/cols `00, 01, 11, 10` (Gray order!), check 4-corner wrap-around and edge wrap-around, grab essential prime implicants first, and use `X` cells only to double a loop's size.
  3. NAND-only: write minimal SOP, replace every AND and the final OR with NAND gates (bubble pushing).
- **Traps & conventions:** Writing K-map headers in binary (`00, 01, 10, 11`) instead of Gray (`00, 01, 11, 10`) invalidates adjacency; in POS maxterms, `0` is uncomplemented and `1` is complemented.
- **Sanity check:** Plug one `1`-minterm and one `0`-maxterm into your simplified expression to verify it matches the truth table.

### Pattern 5: Flowchart symbols, loop condition counts, and dry-run tracing
- **Spot it:** ISO 5807 symbol identification, "how many times is the condition tested", or a flowchart/pseudocode trace table.
- **3-Minute Steps:**
  1. Identify loop type: pre-test (`while`/`for`, diamond before body $\implies N+1$ checks for $N$ runs) vs. post-test (`do-while`, diamond after body $\implies N$ checks for $N$ runs).
  2. Build a table with one column per variable and update values sequentially in the exact arrow order.
  3. Watch sentinel values and post-loop exit values of the loop counter (the counter usually exits **one step past** the bound).
- **Traps & conventions:** Reporting the last *inside-loop* value of the counter instead of the *post-exit* value; confusing parallelogram (I/O) with rectangle (Process) or hexagon (Preparation).
- **Sanity check:** Check the loop invariant (e.g., $\gcd(a,b)$ constant, or `sum` equals the sum of all items read so far) at each row.

## Appendix A. Formula sheet

### Positional systems and binary codes

| Quantity / Rule | Formula | Notes |
|---|---|---|
| Positional expansion | $N_r = \sum_{i=-k}^{m-1} d_i\, r^i$ | $0 \le d_i \le r-1$ |
| Horner's integer evaluation | $N = (\cdots((d_{m-1} r + d_{m-2}) r + d_{m-3})\cdots) r + d_0$ | Left-to-right nested form |
| Binary to Gray code | $G_{n-1} = B_{n-1},\quad G_i = B_{i+1} \oplus B_i$ | $i = n-2, \dots, 0$ |
| Gray code to binary | $B_{n-1} = G_{n-1},\quad B_i = B_{i+1} \oplus G_i$ | $i = n-2, \dots, 0$ |
| Diminished radix complement | $N_{r-1} = (r^n - 1) - N$ | 1's (bin), 9's (dec), 15's (hex) |
| Radix complement | $N_r = r^n - N = N_{r-1} + 1$ | 2's (bin), 10's (dec), 16's (hex) |

### Binary arithmetic, signed flags, and floating point

| Quantity / Rule | Formula | Notes |
|---|---|---|
| Full-adder sum and carry | $S_i = A_i \oplus B_i \oplus C_i,\quad C_{i+1} = A_i B_i + C_i(A_i \oplus B_i)$ | 1-bit ALU stage |
| Two's complement value | $V = -b_{n-1} 2^{n-1} + \sum_{i=0}^{n-2} b_i 2^i$ | Range $[-2^{n-1},\ +(2^{n-1}-1)]$ |
| Unsigned carry / Signed overflow | $C = C_n,\quad V = C_{n-1} \oplus C_n$ | $C_n$ discarded in signed math |
| BCD $+6$ adjustment | Add `0110` if 4-bit sum $> 9$ or $C_{\text{out}} = 1$ | Skips invalid states `1010`–`1111` |
| IEEE 754 normalized value | $V = (-1)^S \times (1.F)_2 \times 2^{E - \text{bias}}$ | Single bias $= 127$; double $= 1023$ |
| Machine epsilon | $\epsilon_{\text{float}} = 2^{-23} \approx 1.19 \times 10^{-7}$ | $\epsilon_{\text{double}} = 2^{-52} \approx 2.22 \times 10^{-16}$ |

### Boolean algebra, K-maps, and loop counts

| Quantity / Rule | Formula | Notes |
|---|---|---|
| OR-over-AND distributivity | $A + BC = (A + B)(A + C)$ | Unique to Boolean algebra |
| Absorption laws | $A + AB = A,\quad A(A + B) = A,\quad A + \overline{A}B = A + B$ | Reduces gate count |
| Consensus theorem | $AB + \overline{A}C + BC = AB + \overline{A}C$ | Dual: $(A+B)(\overline{A}+C)(B+C)$ |
| De Morgan's theorems | $\overline{A \cdot B} = \overline{A} + \overline{B},\quad \overline{A + B} = \overline{A} \cdot \overline{B}$ | Break the bar, change the sign |
| Canonical SOP / POS duality | $\sum m(\mathcal{S}) = \prod M(\mathcal{U} \setminus \mathcal{S})$ | $\mathcal{U} = \{0, 1, \dots, 2^n - 1\}$ |
| Pre-test vs. post-test checks | Pre-test: $N + 1$ checks; Post-test: $N$ checks | For $N$ loop body executions |

## Appendix B. Board traps

1. **Padding fractional bits on the left during binary-to-hex grouping:** Fractional groups must always be padded with trailing zeros on the **right** of the last bit (`0.101` $\to$ `0.1010` $= 0.\text{A}_{16}$, not `0.0101` $= 0.5_{16}$).
2. **Assuming terminating decimals terminate in binary:** $0.1_{10}$ and $0.2_{10}$ are infinite repeating binary fractions because $5$ does not divide any power of $2$.
3. **Confusing pure binary with 8421 BCD:** $15_{10}$ is `1111` in 4-bit pure binary, whereas in BCD it requires two nibbles (`0001 0101`); `1111` is illegal in BCD.
4. **Treating carry out ($C_n = 1$) as signed overflow:** In two's complement, $C_n = 1$ occurs in valid operations like $(-1) + (-1) = -2$. Signed overflow requires $V = C_{n-1} \oplus C_n = 1$.
5. **Zero-extending a negative two's complement integer:** Widening an 8-bit negative integer to 16 bits requires **sign extension** (copying the MSB `1` into the upper byte: `0xD6` $\to$ `0xFFD6`, not `0x00D6`).
6. **Using a logical right shift on a negative signed integer:** A logical right shift inserts `0` at the MSB and flips the sign; signed division by $2$ requires an **arithmetic right shift**.
7. **Forgetting the $+6$ BCD correction when binary carry out $= 1$:** A nibble sum like $8 + 9 = 17$ leaves lower nibble `0001` ($\le 9$), yet because binary carry out is `1`, you must still add `0110` to obtain `0111` (`7`).
8. **Misaligning the IEEE 754 8-bit exponent on hex boundaries:** In a 32-bit word, the exponent spans bit 30 down to bit 23 (straddling three hex nibbles), never two clean hex digits.
9. **Confusing the Boolean dual with the Boolean complement:** The dual swaps `+` $\leftrightarrow$ `·` and `0` $\leftrightarrow$ `1` only; the complement additionally inverts every variable literal.
10. **Writing K-map row/column labels in binary order (`00, 01, 10, 11`):** K-maps require **Gray code** (`00, 01, 11, 10`) so adjacent cells differ by one variable.
11. **Covering don't-care ($X$) cells with their own loop:** Don't-cares are optional wildcards used solely to enlarge loops covering mandatory `1`s; never waste a gate term covering only `X` cells.
12. **Initializing a running maximum to `0` in a flowchart:** If all measured values are negative, `max = 0` produces a wrong result; initialize `max` to the first valid reading and guard against `count == 0` before dividing.

## Appendix C. Source index

### Reference mapping

| Reference | Chapters / Clauses Used | Mapped Pack Sections |
|---|---|---|
| Mano & Ciletti, *Digital Design* (6th ed.) | Ch. 1 (Digital Systems & Binary Numbers) | Sections 1, 2, 3 |
| Mano & Ciletti, *Digital Design* (6th ed.) | Ch. 2 (Boolean Algebra & Logic Gates) | Section 4 |
| Mano & Ciletti, *Digital Design* (6th ed.) | Ch. 3 (Gate-Level Minimization) | Section 5 |
| Mano & Ciletti, *Digital Design* (6th ed.) | Ch. 4 (Combinational Logic: Full Adders) | Sections 2, 3 |
| Floyd, *Digital Fundamentals* (11th ed.) | Ch. 2, 3, 4 (Number Systems, Logic Gates, K-Maps) | Sections 1, 2, 3, 5 |
| Stallings, *Computer Organization and Architecture* (11th ed.) | Ch. 10 (Computer Arithmetic) | Sections 2, 3 |
| Brookshear & Brylow, *Computer Science: An Overview* (13th ed.) | Ch. 1 (Data Storage), Ch. 5 (Algorithms) | Sections 1, 6 |
| *IEEE Std 754-2019* | Binary32 / Binary64 encoding, special values, machine epsilon | Section 3 |
| *ISO/IEC 5807:1985* | Program & system flowchart symbols and conventions | Section 6 |
| *CHED Memorandum Order No. 97, s. 2017* | BSME Computer Fundamentals and Programming scope | Overview |

### Figure manifest (`Images/`)

| Figure | File (`Images/`) | Section | Description & Data Basis |
|---|---|---|---|
| Fig. 1 | `nsbaf-01-radix-and-gray-encoder.webp` | Section 1 | Radix conversion roadmap and 3-bit Gray-code rotary shaft encoder disk (Mano Ch. 1; Floyd Ch. 2) |
| Fig. 2 | `nsbaf-02-binary-alu-arithmetic.webp` | Section 2 | 4-bit ripple-carry full-adder chain and shift-and-add binary multiplication $1101_2 \times 1011_2$ (Mano Ch. 1, 4) |
| Fig. 3 | `nsbaf-03-signed-bcd-ieee754.webp` | Section 3 | 8-bit two's complement $C$ vs. $V$ overflow check and IEEE 754 single-precision decoding of `0x42C88000` (Stallings Ch. 10; IEEE Std 754-2019) |
| Fig. 4 | `nsbaf-04-boolean-duality-canonical.webp` | Section 4 | Boolean vs. real-number axioms comparison and canonical SOP/POS truth-table partition for $H = A + \overline{B}C$ (Mano Ch. 2) |
| Fig. 5 | `nsbaf-05-kmap4-nand-synthesis.webp` | Section 5 | 4-variable K-map with don't-cares ($X$) and equivalent 2-level NAND-NAND schematic (Mano Ch. 3) |
| Fig. 6 | `nsbaf-06-iso5807-engineering-flowchart.webp` | Section 6 | Extended ISO/IEC 5807:1985 symbol reference and structured Euclidean GCD flowchart (ISO/IEC 5807:1985; Brookshear Ch. 5) |
