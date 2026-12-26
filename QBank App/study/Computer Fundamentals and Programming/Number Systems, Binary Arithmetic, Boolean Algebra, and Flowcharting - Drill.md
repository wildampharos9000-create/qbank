---
type: drill-set
generated: drill_to_md
drill: cfp-number-systems-binary-arithmetic
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Computer Fundamentals and Programming
semester: 2nd Year - 2nd Semester
topic: "Number Systems, Binary Arithmetic, Boolean Algebra, and Flowcharting"
companion: "[[Number Systems, Binary Arithmetic, Boolean Algebra, and Flowcharting - Reviewer]]"
tags:
  - drill
---
# Number Systems, Binary Arithmetic, Boolean Algebra, and Flowcharting - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Number Systems, Binary Arithmetic, Boolean Algebra, and Flowcharting - Reviewer]].

## Formulas from memory

> [!question]- NSB1F1. Positional expansion of a base-$r$ numeral with $m$ integer digits and $k$ fractional digits
> $$N_r = \sum_{i=-k}^{m-1} d_i\, r^i, \qquad 0 \le d_i \le r - 1$$

> [!question]- NSB1F2. Horner's nested evaluation for an $m$-digit base-$r$ integer
> $$N_{\text{int}} = (\cdots((d_{m-1} \cdot r + d_{m-2}) \cdot r + d_{m-3})\cdots) \cdot r + d_0$$ evaluated from left to right without computing powers of $r$ separately.

> [!question]- NSB1F3. Binary-to-Gray and Gray-to-binary bit conversion equations for an $n$-bit word
> Binary to Gray: $$G_{n-1} = B_{n-1}, \quad G_i = B_{i+1} \oplus B_i$$ Gray to Binary: $$B_{n-1} = G_{n-1}, \quad B_i = B_{i+1} \oplus G_i$$ for $i = n-2, \dots, 0$.

> [!question]- NSB1F4. Diminished radix complement $(r-1)$'s and radix complement $r$'s for an $n$-digit base-$r$ integer $N$
> $$N_{r-1} = (r^n - 1) - N, \qquad N_r = r^n - N = N_{r-1} + 1$$

> [!question]- NSB1F5. 1-bit full-adder sum bit $S_i$ and outgoing carry bit $C_{i+1}$
> $$S_i = A_i \oplus B_i \oplus C_i, \qquad C_{i+1} = A_i B_i + C_i(A_i \oplus B_i)$$

> [!question]- NSB1F6. Signed value and representable integer range of an $n$-bit two's complement word
> $$V_{\text{signed}} = -b_{n-1} 2^{n-1} + \sum_{i=0}^{n-2} b_i 2^i$$ with range $[-2^{n-1},\ +(2^{n-1} - 1)]$ (for $n = 8$: $[-128, +127]$).

> [!question]- NSB1F7. Unsigned carry flag $C$ and signed two's complement overflow flag $V$ from an $n$-bit adder
> $$C = C_n, \qquad V = C_{n-1} \oplus C_n$$ where $C_{n-1}$ is the carry into the MSB and $C_n$ is the carry out of the MSB.

> [!question]- NSB1F8. Fixed-point $Qm.n$ real value for stored integer count $K$ and uniform resolution $\Delta$
> $$V = K \times 2^{-n}, \qquad \Delta = 2^{-n}$$

> [!question]- NSB1F9. IEEE 754 single-precision normalized value (bias 127) and machine epsilon for float and double
> $$V = (-1)^S \times (1.F)_2 \times 2^{E - 127}$$ $$\epsilon_{\text{mach, float}} = 2^{-23} \approx 1.192 \times 10^{-7}, \qquad \epsilon_{\text{mach, double}} = 2^{-52} \approx 2.220 \times 10^{-16}$$

> [!question]- NSB1F10. Boolean OR-over-AND distributive law and the three standard absorption laws
> $$A + BC = (A + B)(A + C)$$ $$A + AB = A, \qquad A(A + B) = A, \qquad A + \overline{A}B = A + B$$

> [!question]- NSB1F11. Consensus theorem in SOP form and its dual POS form
> $$AB + \overline{A}C + BC = AB + \overline{A}C$$ Dual: $$(A + B)(\overline{A} + C)(B + C) = (A + B)(\overline{A} + C)$$

> [!question]- NSB1F12. Canonical SOP/POS index-set relation and condition check counts for pre-test vs. post-test loops running $N$ times
> $$F = \sum m(\mathcal{S}) = \prod M(\mathcal{U} \setminus \mathcal{S}), \qquad \mathcal{U} = \{0, 1, \dots, 2^n - 1\}$$ For $N$ loop body executions: pre-test (`while`/`for`) checks $N + 1$ times; post-test (`do-while`) checks $N$ times.


## Problems with fresh numbers

### NSB1P1

A 3-digit unsigned integer in base 5 has digit values $d_2 = 4$, $d_1 = 3$, and $d_0 = 4$ from MSB to LSB (for bases above 10, $10 = \text{A}$ and $11 = \text{B}$). Use Horner's nested method to convert it to decimal.

> [!question]- Part 1. Find the first nested Horner value $s_1 = d_2 r + d_1$.
> **Hint**
>
> Multiply the leftmost digit $d_2$ by the radix $r$ and add $d_1$.
>
> **Work**
>
> $s_1 = (4)(5) + 3 = 23$
>
> **Answer:** $s_1 = 23.00$

> [!question]- Part 2. Find the exact decimal value $N_{10}$.
> **Hint**
>
> $N_{10} = s_1 r + d_0$
>
> **Work**
>
> $N_{10} = (23)(5) + 4 = 119$
>
> **Answer:** $N_10 = 119.0$

### NSB1P2

Convert the mixed octal number $(637.41)_8$ to its exact decimal value.

> [!question]- Part 1. Find the integer part $N_{\text{int}}$ in base 10.
> **Hint**
>
> $N_{\text{int}} = (d_2 \cdot 8 + d_1) \cdot 8 + d_0$
>
> **Work**
>
> $N_{\text{int}} = (6 \times 8 + 3) \times 8 + 7 = 415$
>
> **Answer:** $N_int = 415.0$

> [!question]- Part 2. Find the complete decimal value $N_{10}$ to 5 decimal places.
> **Hint**
>
> $N_{10} = N_{\text{int}} + f_1/8 + f_2/64$
>
> **Work**
>
> $N_{10} = 415 + 4/8 + 1/64 = 415 + 0.51562 = 415.51562$
>
> **Answer:** $N_10 = 415.51562$

### NSB1P3

Evaluate the unsigned subtraction $39875 - 12500$ using 5-digit 10's complement arithmetic (pad the subtrahend $N$ to 5 digits before complementing).

> [!question]- Part 1. Find the 5-digit 10's complement of $N$.
> **Hint**
>
> $N_{10\text{'s}} = (99999 - N) + 1 = 100000 - N$
>
> **Work**
>
> $N_{9\text{'s}} = 99999 - 12500 = 87499$; $N_{10\text{'s}} = 87499 + 1 = 87500$
>
> **Answer:** $N_10s = 87,500$

> [!question]- Part 2. Find the final difference $M - N$ after adding $M + N_{10\text{'s}}$ and discarding the end carry.
> **Hint**
>
> Add $M + N_{10\text{'s}}$ and subtract $10^5$ to discard the end carry.
>
> **Work**
>
> $S = 39875 + 87500 = 127375$; discarding the end carry gives $27375$
>
> **Answer:** $M - N = 27,375$

### NSB1P4

An 8-bit ALU adds two negative signed two's complement integers: $A = -115$ and $B = -113$ (valid 8-bit signed range is $[-128, +127]$).

> [!question]- Part 1. Find the true mathematical sum $A + B$.
> **Hint**
>
> Add the two negative integers directly in decimal.
>
> **Work**
>
> $A + B = (-115) + (-113) = -228$ (outside $[-128, +127]$, so signed overflow $V = 1$)
>
> **Answer:** $A + B = -228.0$

> [!question]- Part 2. Find the wrapped signed decimal value stored in the 8-bit result register after discarding carry $C_8$.
> **Hint**
>
> Modulo-$2^8$ wrap-around adds $256$ to the negative overflow sum.
>
> **Work**
>
> $V_{\text{reg}} = -228 + 256 = 28$
>
> **Answer:** $V_reg = 28.00$

### NSB1P5

An embedded controller stores a signed temperature offset in fixed-point $Qm.10$ format ($n = 10$ fractional bits). The raw signed integer register reads $K = 105$.

> [!question]- Part 1. Find the uniform quantization resolution $\Delta = 2^{-n}$.
> **Hint**
>
> $\Delta = 2^{-n}$
>
> **Work**
>
> $\Delta = 2^{-10} = 0.000977$
>
> **Answer:** $Delta = 0.0009766$

> [!question]- Part 2. Find the decoded physical value $V = K \times 2^{-n}$.
> **Hint**
>
> Multiply the signed integer count $K$ by $\Delta = 2^{-n}$.
>
> **Work**
>
> $V = (105)(2^{-10}) = 0.1025$
>
> **Answer:** $V = 0.1025$

### NSB1P6

A normalized 32-bit IEEE 754 single-precision floating-point word (bias $= 127$) has sign bit $S = 0$, biased exponent $E = 124$, and fractional part $(0.F)_2 = 0.6250$.

> [!question]- Part 1. Find the unbiased true exponent $e = E - 127$.
> **Hint**
>
> Subtract the single-precision bias 127 from $E$.
>
> **Work**
>
> $e = 124 - 127 = -3$
>
> **Answer:** $e = -3.000$

> [!question]- Part 2. Find the exact decoded decimal value $V$.
> **Hint**
>
> $V = (-1)^S \times (1 + F) \times 2^e$
>
> **Work**
>
> $V = (1) \times (1 + 0.6250) \times 2^{ -3 } = 0.20312$
>
> **Answer:** $V = 0.20312$

### NSB1P7

A pre-test `for` loop initializes counter `k = 3`, tests the condition `k < 21`, and updates `k = k + 2` after each loop body execution.

> [!question]- Part 1. How many times does the loop body execute?
> **Hint**
>
> Count integers $k = k_0, k_0 + s, \dots$ strictly less than the limit: $N = (\text{limit} - k_0)/s$.
>
> **Work**
>
> $N = (21 - 3)/2 = 9$ executions
>
> **Answer:** $Body runs = 9.000$

> [!question]- Part 2. How many times is the pre-test condition `k < 21` evaluated, and what is the post-exit value of `k`?
> **Hint**
>
> A pre-test loop evaluates its condition $N + 1$ times and exits on the first value that fails the bound.
>
> **Work**
>
> Checks $= 9 + 1 = 10$; `k` exits at $21$
>
> **Answer:** $Checks = 10.00$; $Final k = 21.00$


## Terms

> [!question]- NSB1T1. Horner's method
> Left-to-right nested multiply-and-add evaluation of a base-$r$ integer polynomial without computing powers of $r$ separately.

> [!question]- NSB1T2. Terminating binary fraction
> A reduced fraction $p/q$ terminates in base 2 if and only if $q$ is a pure power of 2 ($q = 2^n$); any factor of 5 in $q$ (such as $0.1_{10}$ or $0.2_{10}$) repeats infinitely.

> [!question]- NSB1T3. 8421 BCD (Binary-Coded Decimal)
> A weighted code that encodes each individual decimal digit (`0` to `9`) as its own 4-bit nibble (`0000` to `1001`); the six patterns `1010` to `1111` are invalid.

> [!question]- NSB1T4. Excess-3 (XS-3) code
> An unweighted code formed by adding `0011` ($+3$) to each 8421 BCD digit; it is self-complementing, meaning bitwise inversion yields the Excess-3 code of the 9's complement $(9 - d)$.

> [!question]- NSB1T5. Gray code (reflected binary code)
> An unweighted unit-distance binary code where consecutive integers differ in exactly one bit, preventing multi-track transition glitches on optical rotary shaft encoders.

> [!question]- NSB1T6. Parity bit (even vs. odd parity)
> An appended check bit chosen so the total count of `1`s is even (even parity) or odd (odd parity); it detects any odd number of bit flips, misses even counts, and cannot locate errors.

> [!question]- NSB1T7. Sign extension and arithmetic right shift
> Sign extension copies the MSB into new upper bits when widening a two's complement word; an arithmetic right shift duplicates the MSB to preserve sign during signed division by 2 (unlike a logical right shift, which inserts `0`).

> [!question]- NSB1T8. IEEE 754 single-precision special values ($E = 0$ and $E = 255$)
> $E = 0, F = 0 \to \pm 0$; $E = 0, F \ne 0 \to$ subnormal (gradual underflow); $E = 255, F = 0 \to \pm\infty$; $E = 255, F \ne 0 \to$ NaN (Not a Number).

> [!question]- NSB1T9. Prime implicant (PI), essential prime implicant (EPI), and don't-care ($X$)
> A PI is a maximal power-of-two K-map loop; an EPI covers at least one `1`-cell covered by no other PI. A don't-care $X$ is treated as `1` only to enlarge a loop covering mandatory `1`s.

> [!question]- NSB1T10. Extended ISO/IEC 5807:1985 flowchart symbols, loop invariant, and termination variant
> Predefined Process (double-barred rectangle) calls a subroutine, Preparation (hexagon) initializes counters, and Off-Page Connector (downward pentagon) links across sheets. A loop invariant stays true before and after every iteration; a termination variant is a non-negative integer that strictly decreases each pass.


## Theory check

> [!question]- NSB1C1. Why does $0.3_{10}$ repeat infinitely in binary, whereas $0.375_{10}$ terminates after 3 binary places?
> $0.3_{10} = 3/(2 \times 5)$ has a factor of 5 in its reduced denominator that does not divide any power of 2, so it repeats infinitely ($0.0\overline{1001}_2$). By contrast, $0.375_{10} = 3/8 = 3/2^3$ has a pure power of 2 in its denominator and terminates cleanly at $(0.011)_2$.

> [!question]- NSB1C2. When bridging binary, octal, and hexadecimal across a radix point, where must missing bits be padded with zeros?
> Always group outward from the radix point: pad leading zeros on the **left** of the integer part, and pad trailing zeros on the **right** of the fractional part (padding on the left of a fraction shifts bit weights and destroys the value).

> [!question]- NSB1C3. An 8-bit binary adder produces $C_8 = 1$ (carry out) and $C_7 = 1$ (carry into MSB). Did unsigned overflow or signed two's complement overflow occur?
> Unsigned overflow occurred ($C_8 = 1$, sum $\ge 256$), but signed two's complement overflow did **not** occur because $V = C_7 \oplus C_8 = 1 \oplus 1 = 0$ (for example, $(-1) + (-1) = -2$).

> [!question]- NSB1C4. Can adding a positive two's complement integer and a negative two's complement integer ever cause signed overflow ($V = 1$)?
> No. Adding operands of opposite sign always stays within $[-2^{n-1}, +(2^{n-1} - 1)]$, so $V = 0$ always, even when a carry out $C_n = 1$ occurs.

> [!question]- NSB1C5. Why must packed BCD addition add `0110` ($+6$) whenever a 4-bit nibble sum exceeds 9 or generates a binary carry out of bit 3?
> A 4-bit binary adder counts modulo 16 instead of modulo 10. Adding `0110` ($+6$) skips the six invalid BCD states (`1010` to `1111`), restores the valid decimal digit (`0` to `9`), and propagates the decimal carry `1` to the next nibble.

> [!question]- NSB1C6. How does taking the Boolean dual of an expression differ from taking its Boolean complement?
> The **dual** interchanges $+$ with $\cdot$ and $0$ with $1$ while leaving all variable literals unchanged. The **complement** (generalized De Morgan) performs those same swaps **and** inverts every individual literal.

> [!question]- NSB1C7. How do 2-level SOP (AND-OR) and POS (OR-AND) logic networks map to universal NAND-only and NOR-only gates?
> By bubble pushing (double negation on internal wires), any 2-level SOP (AND-OR) circuit maps 1-for-1 into a 2-level **NAND-NAND** circuit, and any 2-level POS (OR-AND) circuit maps 1-for-1 into a 2-level **NOR-NOR** circuit.

> [!question]- NSB1C8. Why should a sentinel-controlled sensor flowchart use a priming read, initialize `max` to the first valid reading rather than `0`, and check `count > 0` after the loop?
> A priming read lets an immediate sentinel exit with 0 iterations, `count > 0` prevents division by zero when computing the average on an empty stream, and initializing `max` to the first valid reading avoids falsely reporting `0` when all measurements are negative.
