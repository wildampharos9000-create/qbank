---
type: drill-set
generated: drill_to_md
drill: cfp-computer-fundamentals
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Computer Fundamentals and Programming
semester: 2nd Year - 2nd Semester
topic: "Computer fundamentals"
companion: "[[Computer fundamentals]]"
tags:
  - drill
---
# Computer fundamentals - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Computer fundamentals]].

## Formulas from memory

> [!question]- CFF1. Clock cycle time from clock frequency $f$
> $T_{\text{cycle}} = 1 / f$

> [!question]- CFF2. CPU execution time from instruction count, CPI, and clock frequency
> $T_{\text{exec}} = \text{IC} \times \text{CPI} / f$

> [!question]- CFF3. Processor throughput in MIPS
> $\text{MIPS} = \text{IC} / (T_{\text{exec}} \times 10^6) = f / (\text{CPI} \times 10^6)$

> [!question]- CFF4. Maximum byte-addressable memory for an $n$-bit address bus
> $M_{\max} = 2^n\ \text{bytes}$

> [!question]- CFF5. Effective memory access time (sequential cache lookup)
> $T_{\text{eff}} = h\,t_c + (1 - h)(t_c + t_m) = t_c + (1 - h)\,t_m$

> [!question]- CFF6. Decimal value of a positional numeral in base $r$
> $N_r = \sum_{i=-k}^{m-1} d_i\,r^i$

> [!question]- CFF7. Signed integer range for $n$-bit two's complement
> $-2^{n-1} \text{ to } +(2^{n-1} - 1)$ (8-bit: $-128$ to $+127$)

> [!question]- CFF8. IEEE 754 normalized floating-point value
> $V = (-1)^S \times (1.F)_2 \times 2^{E - \text{bias}}$ (single bias $= 127$; double bias $= 1023$)

> [!question]- CFF9. De Morgan's two theorems
> $\overline{A \cdot B} = \overline{A} + \overline{B}$ and $\overline{A + B} = \overline{A} \cdot \overline{B}$

> [!question]- CFF10. Binary-to-decimal storage conversion factor (GB to GiB)
> $C_{\text{GiB}} = C_{\text{GB}} \times 10^9 / 2^{30}$


## Problems with fresh numbers

### CFP1

An industrial controller runs at $f = 2.4$ GHz. A routine executes $\text{IC} = 8 \times 10^6$ instructions with an average $\text{CPI} = 2.5$ cycles/instruction.

> [!question]- Part 1. Find the clock cycle time in nanoseconds.
> **Hint**
>
> $T_{\text{cycle}} = 1 / f$, with $1 / (1\ \text{GHz}) = 1\ \text{ns}$.
>
> **Work**
>
> $T_{\text{cycle}} = 1 / (2.4 \times 10^9\ \text{Hz}) = 0.417\ \text{ns}$
>
> **Answer:** $T_cycle = 0.4167$ ns

> [!question]- Part 2. Find the program execution time in milliseconds.
> **Hint**
>
> $T_{\text{exec}} = (\text{IC} \times \text{CPI}) / f$.
>
> **Work**
>
> $T_{\text{exec}} = (8 \times 10^6 \times 2.5) / (2.4 \times 10^9) = 8.33\ \text{ms}$
>
> **Answer:** $T_exec = 8.333$ ms

> [!question]- Part 3. Find the throughput in MIPS.
> **Hint**
>
> $\text{MIPS} = f / (\text{CPI} \times 10^6)$.
>
> **Work**
>
> $\text{MIPS} = (2.4 \times 10^3) / 2.5 = 960.0\ \text{MIPS}$
>
> **Answer:** $MIPS = 960.0$ MIPS

### CFP2

A byte-addressable microcontroller has an $n = 24$-bit address bus.

> [!question]- Part 1. Find its maximum addressable memory in MiB ($1\ \text{MiB} = 2^{20}\ \text{bytes}$).
> **Hint**
>
> $M_{\max} = 2^n / 2^{20} = 2^{n-20}\ \text{MiB}$.
>
> **Work**
>
> $M_{\max} = 2^{ 24 - 20 } = 16\ \text{MiB}$
>
> **Answer:** $M_max = 16.00$ MiB

### CFP3

A processor cache has an access time of $t_c = 4$ ns, a main DRAM access time of $t_m = 80$ ns, and a hit ratio of $90\%$. Assume sequential (hierarchical) lookup.

> [!question]- Part 1. Find the effective memory access time $T_{\text{eff}}$.
> **Hint**
>
> $T_{\text{eff}} = h\,t_c + (1 - h)(t_c + t_m) = t_c + (1 - h)\,t_m$.
>
> **Work**
>
> $T_{\text{eff}} = 4 + (1 - 0.90)(80) = 12.00\ \text{ns}$
>
> **Answer:** $T_eff = 12.00$ ns

### CFP4

A solid-state drive is marketed with an SI decimal capacity of $1000$ GB ($1\ \text{GB} = 10^9\ \text{bytes}$).

> [!question]- Part 1. Find the capacity reported in binary gibibytes (GiB), where $1\ \text{GiB} = 2^{30}\ \text{bytes}$.
> **Hint**
>
> $C_{\text{GiB}} = (C_{\text{GB}} \times 10^9) / 2^{30}$.
>
> **Work**
>
> $C_{\text{GiB}} = (1000 \times 10^9) / 1{,}073{,}741{,}824 = 931.32\ \text{GiB}$
>
> **Answer:** $C_GiB = 931.32$ GiB

### CFP5

A three-digit duodecimal (base-12) integer has digits $d_2 = 2$, $d_1 = 11$ (where $10 = \text{A}$, $11 = \text{B}$), and $d_0 = 7$.

> [!question]- Part 1. Convert this duodecimal number to base 10.
> **Hint**
>
> $N_{10} = d_2(12^2) + d_1(12^1) + d_0(12^0)$.
>
> **Work**
>
> $N_{10} = 2(144) + 11(12) + 7 = 427$
>
> **Answer:** $N_10 = 427.0$

### CFP6

(a) A normalized IEEE 754 single-precision floating-point number has true binary exponent $e = -1$. (b) A pre-test `while` loop executes its body $11$ times before terminating.

> [!question]- Part 1. Find the stored 8-bit biased exponent $E$ (decimal value) for IEEE 754 single precision.
> **Hint**
>
> $E = e + 127$ for 32-bit single precision.
>
> **Work**
>
> $E = -1 + 127 = 126$
>
> **Answer:** $E = 126.0$

> [!question]- Part 2. Find how many times the `while` loop decision condition is evaluated.
> **Hint**
>
> A pre-test loop evaluates once per iteration plus one final `False` check to exit.
>
> **Work**
>
> $\text{Evaluations} = 11 + 1 = 12$
>
> **Answer:** $Evaluations = 12.00$


## Terms

> [!question]- CFT1. Volatile memory
> Memory whose stored contents are lost when operating power is removed (e.g., SRAM, DRAM, CPU registers).

> [!question]- CFT2. Non-volatile memory
> Memory that retains its stored data even after operating power is removed (e.g., ROM, EEPROM, Flash, SSD, HDD).

> [!question]- CFT3. Von Neumann architecture
> Computer organization in which program instructions and data share a single main memory and common system bus.

> [!question]- CFT4. Duodecimal
> A positional place-value number system with base (radix) 12.

> [!question]- CFT5. Algorithm
> A finite, ordered, unambiguous sequence of step-by-step instructions for carrying out a desired procedure to solve a problem.

> [!question]- CFT6. ALGOL
> A high-level programming language designed to express mathematical and scientific problems in an English-like, machine-independent notation.

> [!question]- CFT7. Compiler
> A translator that converts an entire high-level source program into a standalone machine-code executable before execution.

> [!question]- CFT8. Interpreter
> A translator that reads and executes a high-level program one statement at a time without producing a standalone machine-code binary.

> [!question]- CFT9. Universal logic gates
> NAND and NOR, because any Boolean function (NOT, AND, OR, XOR) can be constructed using only NAND gates or only NOR gates.

> [!question]- CFT10. Two's complement
> Signed binary representation formed by inverting all bits and adding 1 ($2^n - |x|$); has one zero and lets one adder perform both addition and subtraction.


## Theory check

> [!question]- CFQ1. Why does doubling CPU ALU clock speed not always double program speed in a Von Neumann machine?
> Instructions and data share a single memory bus (the Von Neumann bottleneck), so bus bandwidth caps execution speed.

> [!question]- CFQ2. Why is SRAM faster than DRAM, and why is DRAM used for main memory instead of SRAM?
> SRAM uses 6-transistor latches that need no refresh, whereas DRAM uses 1 transistor and 1 leaking capacitor that must be refreshed—making DRAM slower but far denser and cheaper.

> [!question]- CFQ3. When does signed overflow happen in two's complement addition?
> Only when adding two same-sign numbers produces a result of the opposite sign (MSB flips); a discarded carry-out past the MSB is not overflow.

> [!question]- CFQ4. Why does a 500 GB SSD display as about 465.66 GB in Windows?
> Drive makers use SI decimal gigabytes ($10^9$ bytes), while Windows reports binary gibibytes ($2^{30}$ bytes) under the label GB.

> [!question]- CFQ5. What order must be used when reading remainders and carries during decimal-to-base-$r$ conversion?
> Integer division remainders are read bottom-to-top (MSB last); fractional multiplication carries are read top-to-bottom.

> [!question]- CFQ6. What column ordering is required on a Karnaugh map, and why?
> Gray code (00, 01, 11, 10) so that physically adjacent cells differ by exactly one variable.

> [!question]- CFQ7. What three control structures suffice to build any computable algorithm?
> Sequence, selection (branching), and iteration (looping), by the Bohm-Jacopini theorem.

> [!question]- CFQ8. Which ISO 5807 flowchart shapes represent Start/Stop, Process, Input/Output, and Decision?
> Oval (Terminator), Rectangle (Process), Parallelogram (Input/Output), and Diamond (Decision).
