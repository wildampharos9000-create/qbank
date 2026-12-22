---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Computer Fundamentals and Programming
topic: "Computer fundamentals"
drill: cfp-computer-fundamentals
board-subject: MESL
tags:
  - computer-fundamentals-and-programming
  - computer-fundamentals
  - reviewer
---

# Computer fundamentals - Reviewer

> [!abstract] What this lesson asks for
> - Identify Von Neumann architecture, CPU subsystems (ALU, CU, registers), system buses, and the fetch-decode-execute cycle.
> - Compute clock period, CPU execution time, MIPS, byte-addressable memory, cache EMAT, SI-to-IEC drive capacity, and FCFS vs. SJF scheduling metrics.
> - Distinguish volatile vs. non-volatile memory, OS functions, language generations (1GL to 5GL), and translators (assembler, compiler, interpreter).
> - Convert across bases 2, 8, 10, 12, and 16, perform 8-bit two's complement arithmetic with overflow checks, and encode IEEE 754 single-precision floats.
> - Simplify Boolean expressions via De Morgan's theorems and 3-variable K-maps, recognize ISO/IEC 5807 flowchart symbols, trace loops, and compare Big-O bounds.

Full treatment, derivations, and every worked step: [[Computer fundamentals]].

## 1. Terms

- **Von Neumann architecture:** Stored-program design where instructions and data share one main memory and one system bus, creating the **Von Neumann bottleneck**. A **Harvard architecture** separates instruction and data buses.
- **CPU subsystems:** **ALU** (arithmetic, logic, shifts, comparisons); **Control Unit (CU)** (fetches/decodes opcodes and issues timing signals); **registers** (on-die flip-flops: **PC** next instruction address, **IR** current instruction, **MAR** address buffer, **MDR/MBR** data buffer, **AC** working results).
- **System buses:** **Address bus** (unidirectional, CPU to memory/I/O, $2^n$ locations), **data bus** (bidirectional, carries words), **control bus** (read/write strobes, clock, interrupts, reset).
- **Fetch-decode-execute cycle:** Fetch instruction at PC into IR and increment PC, decode opcode in CU, execute in ALU or memory path.

![[cf-01-von-neumann-architecture.webp|420]]
*Von Neumann architecture showing CPU, shared memory, I/O, and the three buses. Stallings Ch. 3; Brookshear Ch. 2.*

- **Volatile vs. non-volatile memory:** **Volatile** loses data without power (registers, **SRAM** 6-transistor cache needing no refresh, **DRAM** capacitor main RAM needing periodic refresh). **Non-volatile** retains data without power (**ROM/PROM/EPROM/EEPROM**, **NAND Flash/SSD**, magnetic **HDD**, optical discs).
- **Locality:** **Temporal locality** reuses recent addresses; **spatial locality** accesses nearby addresses, making small fast caches effective.

![[cf-02-memory-hierarchy.webp|420]]
*Five-tier memory hierarchy and the volatile/non-volatile boundary. Stallings Ch. 4; Brookshear Ch. 1.*

- **Data units:** $1\ \text{bit (b)} \in {0,1}$; $1\ \text{nibble} = 4\ \text{b}$ (one hex digit); $1\ \text{byte (B)} = 8\ \text{b}$; **word** = native CPU register width (32 or 64 bits).
- **Operating system (OS):** Core software loaded after **BIOS/UEFI** POST and bootloader; manages CPU scheduling (**FCFS** risks convoy effect, non-preemptive **SJF** minimizes average waiting time, **RR** rotates time quanta), virtual memory paging, file systems, device drivers/interrupts, and security/UI.
- **Languages and translators:** **1GL** machine binary; **2GL** assembly (**assembler** translates 2GL to 1GL); **3GL** high-level (**FORTRAN** scientific, **ALGOL** block structure/recursion, **COBOL** business, C, MATLAB, Python); **4GL** declarative (SQL); **5GL** logic (Prolog). A **compiler** translates a full 3GL program to a native executable before runtime; an **interpreter** translates and runs line by line at runtime (Python/Java compile to bytecode for a VM).
- **Character codes:** **ASCII** is 7-bit ($128$ codes: `'0'` = $48$, `'A'` = $65$, `'a'` = $97$, case differs by $32$). **UTF-8** encodes Unicode in 1 to 4 bytes and matches 7-bit ASCII on 1-byte codes.
- **Universal and exclusive gates:** **NAND** ($\overline{A\cdot B}$) and **NOR** ($\overline{A+B}$) are universal (each builds any Boolean function). **XOR** ($A\oplus B$) is `1` when inputs differ; **XNOR** is `1` when inputs match.
- **Algorithm and flowcharts:** Ordered finite procedure with Knuth's five properties (**finiteness, definiteness, input, output, effectiveness**), built from **sequence, selection, and iteration**. **ISO/IEC 5807:** pill/oval = Terminator, rectangle = Process, parallelogram = Input/Output, diamond = Decision, small circle = Connector. Errors: **syntax** (grammar, pre-run), **runtime** (crash during run), **logic** (wrong output, found via trace table).

![[cf-07-flowchart-symbols-example.webp|420]]
*ISO/IEC 5807 flowchart legend and pre-test factorial loop. ISO/IEC 5807:1985; Brookshear Ch. 5.*

## 2. Formulas

### CPU, memory, storage, and scheduling

$$T_{\text{cycle}} = \frac{1}{f} \qquad T_{\text{exec}} = \frac{\text{IC} \times \text{CPI}}{f} \qquad \text{MIPS} = \frac{\text{IC}}{T_{\text{exec}} \times 10^6} = \frac{f}{\text{CPI} \times 10^6}$$

- $f$: clock frequency ($\text{Hz}$); $\text{IC}$: instruction count; $\text{CPI}$: cycles/instruction.
- **Byte-addressable memory ($n$-bit address bus):** $M_{\max} = 2^n\ \text{bytes}$ ($2^{10}=1\ \text{KiB}$, $2^{16}=64\ \text{KiB}$, $2^{20}=1\ \text{MiB}$, $2^{30}=1\ \text{GiB}$, $2^{32}=4\ \text{GiB}$).

$$T_{\text{eff}} = t_c + (1-h)t_m \quad (\text{sequential default}) \qquad T_{\text{eff, par}} = ht_c + (1-h)t_m \quad (\text{parallel only})$$

- $h$: hit ratio ($0 \le h \le 1$); $t_c$: cache time; $t_m$: DRAM time.
- **SI to IEC:** $C_{\text{GiB}} = C_{\text{GB}} \times 10^9 / 2^{30}$ ($1\ \text{GB}=10^9\ \text{B}$, $1\ \text{GiB}=2^{30}\ \text{B}=1{,}073{,}741{,}824\ \text{B}$).
- **Scheduling:** $\text{TAT} = t_{\text{completion}} - t_{\text{arrival}}$, $\text{WT} = \text{TAT} - t_{\text{burst}}$.

### Number systems, signed integers, and IEEE 754

$$N_r = \sum_{i=-k}^{m-1} d_i r^i \qquad (0 \le d_i \le r-1)$$

- Base $10 \to r$: repeated division on integers (read remainders **bottom to top**); repeated multiplication on fractions (read carries **top to bottom**). Direct grouping: 3 bits/octal, 4 bits/hex ($\text{A}=10$ to $\text{F}=15$).

![[cf-04-base-conversion-map.webp|420]]
*Direct grouping of a 12-bit binary word into 3-bit octal and 4-bit hex digits. Mano Ch. 1.*

- **$n$-bit two's complement:** range $-2^{n-1}$ to $+(2^{n-1}-1)$ (8-bit: $-128$ to $+127$). Negate by flipping all bits and adding $1$ (or copy from right through first `1`, flip the rest). Overflow iff same-sign operands yield opposite-sign MSB ($C_{\text{in}} \oplus C_{\text{out}} = 1$).

$$V = (-1)^S \times (1.F)_2 \times 2^{E - \text{bias}}$$

- **IEEE 754:** Single (32-bit): $S=1$, $E=8$ ($\text{bias}=127$), $F=23$. Double (64-bit): $S=1$, $E=11$ ($\text{bias}=1023$), $F=52$. Leading `1.` is implicit.

![[cf-05-twos-complement-ieee754.webp|420]]
*4-bit two's complement wheel and IEEE 754 single-precision layout. Stallings Ch. 10; IEEE Std 754-2019.*

### Boolean logic, K-maps, loops, and Big-O

$$\overline{A\cdot B} = \overline{A}+\overline{B} \qquad \overline{A+B} = \overline{A}\cdot\overline{B}$$

- Laws: $A+0=A$, $A\cdot 1=A$, $A+1=1$, $A\cdot 0=0$, $A+\overline{A}=1$, $A\cdot\overline{A}=0$, $A+AB=A$, $A+\overline{A}B=A+B$, $A+BC=(A+B)(A+C)$.
- **K-map:** Gray-code headers (`00, 01, 11, 10`), wrap-around allowed, $2^k$-cell blocks eliminate $k$ variables.

![[cf-06-logic-gates-kmap.webp|420]]
*IEEE/ANSI logic gate symbols and 3-variable Karnaugh map. Mano Ch. 2, 3.*

- **Loops ($N$ body runs):** pre-test (`while`, `for`) checks $N+1$ times; post-test (`do-while`) checks $N$ times.
- **Big-O search ($n$ items):** linear $O(n)$, $C_{\max}=n$; binary (sorted) $O(\log n)$, $C_{\max}=\lfloor \log_2 n \rfloor + 1$.

## 3. Worked answers

**1. CPU timing, MIPS, and addressable memory** Given: $f=2.4\ \text{GHz}$, $n=28\ \text{bits}$, $\text{IC}=6.0\times 10^6\ \text{instr}$, $\text{CPI}=2.5\ \text{cycles/instr}$. $$T_{\text{cycle}} = \frac{1}{2.4\times 10^9\ \text{s}^{-1}} = \boxed{0.417\ \text{ns}}$$ $$T_{\text{exec}} = \frac{(6.0\times 10^6\ \text{instr})(2.5\ \text{cycles/instr})}{2.4\times 10^9\ \text{cycles/s}} = \boxed{6.25\ \text{ms}}$$ $$\text{MIPS} = \frac{2.4\times 10^9\ \text{cycles/s}}{(2.5\ \text{cycles/instr})(10^6)} = \boxed{960\ \text{MIPS}}$$ $$M_{\max} = \frac{2^{28}\ \text{bytes}}{2^{20}\ \text{bytes/MiB}} = \boxed{256\ \text{MiB}}$$

**2. Cache EMAT and drive capacity** Given: $t_c=3.0\ \text{ns}$, $t_m=65.0\ \text{ns}$, $h=0.92$; drive $=500\ \text{GB}$ (SI). $$T_{\text{eff}} = 3.0\ \text{ns} + (1-0.92)(65.0\ \text{ns}) = \boxed{8.20\ \text{ns}} \quad (\text{parallel: } \boxed{7.96\ \text{ns}})$$ $$C_{\text{GiB}} = \frac{500\times 10^9\ \text{bytes}}{2^{30}\ \text{bytes/GiB}} = \boxed{465.66\ \text{GiB}}$$

**3. FCFS vs. SJF scheduling** Given: $t_{\text{arrival}}=0\ \text{ms}$; bursts $P_1=10\ \text{ms}$, $P_2=4\ \text{ms}$, $P_3=6\ \text{ms}$.

- FCFS ($P_1,P_2,P_3$): $\overline{\text{WT}}=(0+10+14)/3\ \text{ms}=\boxed{8.00\ \text{ms}}$; $\overline{\text{TAT}}=(10+14+20)/3\ \text{ms}=\boxed{14.67\ \text{ms}}$.
- SJF ($P_2,P_3,P_1$): $\overline{\text{WT}}=(0+4+10)/3\ \text{ms}=\boxed{4.67\ \text{ms}}$; $\overline{\text{TAT}}=(4+10+20)/3\ \text{ms}=\boxed{11.33\ \text{ms}}$.

**4. Base conversions**

- $(110101.101)*2 = 32+16+4+1+0.5+0.125 = \boxed{53.625*{10}}$.
- $157.375_{10}$: $157_{10}=10011101_2$ (div by 2), $0.375_{10}=0.011_2$ (mul by 2) $\implies \boxed{(10011101.011)*2} = \boxed{(9\text{D}.6)*{16}}$.
- $(2\text{B}7)*{12} = 2(12^2)+11(12^1)+7(12^0) = \boxed{427*{10}}$.

**5. 8-bit two's complement and IEEE 754**

- $37-54 = 00100101_2 + 11001010_2 = \boxed{11101111_2 = -17_{10}}$ (no overflow).
- $+85+(+60) = 01010101_2 + 00111100_2 = 10010001_2$ (MSB flips to `1`; $+145>+127 \implies \boxed{\text{signed overflow}}$).
- $-13.625_{10} = -1.101101_2\times 2^3 \implies S=1$, $E=3+127=130_{10}=10000010_2$, $F=1011010\ldots 0_2 \implies \boxed{\text{0xC15A0000}}$.

**6. Boolean and 3-variable K-map**

- $Y = \overline{\overline{A}B+AB} = \overline{(\overline{A}+A)B} = \boxed{\overline{B}}$.
- $F(A,B,C)=\sum m(0,2,4,5,6)$: quad ${0,2,4,6}\to\overline{C}$, pair ${4,5}\to A\overline{B} \implies \boxed{F=\overline{C}+A\overline{B}}$.

**7. Loop trace and Big-O search**

- Factorial pre-test loop ($n=5$): output $=\boxed{120}$, body runs $\boxed{5\ \text{times}}$, condition checked $\boxed{6\ \text{times}}$.
- Sorted table ($n=1{,}024$): linear worst case $=\boxed{1{,}024\ \text{comparisons}}$; binary worst case $=\lfloor\log_2 1{,}024\rfloor+1=\boxed{11\ \text{comparisons}}$.

## 4. Traps

1. **Volatile vs. non-volatile:** RAM (SRAM/DRAM) is always volatile; ROM, Flash/SSD, and HDD are non-volatile.
2. **Bits (`b`) vs. Bytes (`B`):** Divide network speed (`Mbps`) by $8$ to get `MB/s`.
3. **SI vs. IEC prefixes:** Use $2^{30}=1{,}073{,}741{,}824\ \text{B}$ (not $10^9\ \text{B}$) for address-bus and OS GiB capacity.
4. **EMAT lookup default:** Use sequential $t_c+(1-h)t_m$ unless simultaneous lookup is explicitly stated.
5. **Remainder direction:** Read integer division remainders **bottom to top** and fractional multiplication carries **top to bottom**.
6. **Fractional padding:** Pad binary fractions on the **right** with trailing zeros ($0.011_2 = 0.0110_2 = 0.6_{16}$, not $0.3_{16}$).
7. **Two's complement range and carry:** 8-bit signed range is $-128$ to $+127$; carry-out of the MSB does not mean overflow (only same-sign operands yielding an opposite-sign MSB overflow).
8. **IEEE 754 hidden `1.` and bias:** Drop the leading `1.` from $F$; use bias $127$ (single) or $1023$ (double), not $128$.
9. **K-map headers and group sizes:** Columns must follow Gray code (`00, 01, 11, 10`); loops must have $2^k$ cells (never $3$ or $6$).
10. **Pre-test loop check count:** $N$ body runs require $N+1$ condition evaluations because of the final false exit check.
