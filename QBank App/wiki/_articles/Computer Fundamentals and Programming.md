# Computer Fundamentals and Programming

The computer is the engineer's universal machine: hardware that executes arbitrary instruction lists, and programming as the craft of writing those lists so a problem solves itself repeatably. The course covers the machine's anatomy and number systems, the software layers from operating system to application, the logic of algorithms and flowcharts, and the elements of a programming language — variables, control structures, and functions — with engineering computation as the standing application.

The lineage runs from Babbage's unbuilt Analytical Engine (1837) and Ada Lovelace's recognition that it could compute anything expressible, through Turing's 1936 formalization, to the von Neumann stored-program architecture (1945) every modern machine still follows: instructions and data in one memory, fetched and executed in a cycle. Engineering rode each generation — from FORTRAN (1957, built for formula translation) to the spreadsheets and solvers that now sit under every design calculation.

Board coverage is light recognition: hardware component functions, number-system conversions, flowchart symbols, and programming vocabulary — the digital-literacy layer under the CAD, PLC, and analysis software that every later course quietly assumes an engineer can operate.

## Computer fundamentals

> [!summary]
> Hardware fetches and executes; number systems encode; software stacks from OS to application; algorithms state the method; programs state it executably. Five clusters, all recognition-grade.

### Hardware and architecture

The **von Neumann cycle** — fetch, decode, execute — runs on the standard organs: the **CPU** (control unit sequencing, ALU computing, registers holding the immediate operands), **primary memory** (RAM, volatile working storage; ROM holding firmware), **secondary storage** (disks and solid-state, persistent), and **I/O devices** bridging to the world. The **memory hierarchy** — registers, cache, RAM, storage — trades speed for size at every step, and the bus carries the traffic. Peripheral classification (input, output, both — the touchscreen's trick answer), storage-capacity prefixes (the kilo-mega-giga ladder in bytes), and clock speed as instruction tempo complete the identification set. The **microcontroller** — CPU, memory, and I/O on one chip — is the version the mechanical engineer meets embedded in every instrument and drive, with the PLC as its industrial-strength, screw-terminaled cousin.

### Number systems

Machines count in **binary** because a switch has two states. The exam's conversions:

$$1011_2 = 8 + 0 + 2 + 1 = 11_{10} \qquad 25_{10} = 11001_2 \ \text{(divide by 2, read remainders up)}$$

**Hexadecimal** compresses binary four bits per digit (A through F for 10-15) — $\text{2F}_{16} = 47_{10}$ — and octal three bits, both mere shorthand for bit patterns. The **bit** is the atom, the **byte** its eight-bit word, and ASCII/Unicode map characters onto numbers so text is arithmetic too, one code point per character. Binary addition with its carries, and the parity bit as the simplest error check, round out the manipulations asked.

> [!info] Why hexadecimal exists at all
> Nobody computes in hex for pleasure: it exists because a byte is exactly two hex digits, so memory addresses, color codes, and register dumps print compactly and convert to bits by inspection — each digit expanding to its own four bits with no arithmetic. Octal served the same role on older 12- and 36-bit machines, which is why it lingers in Unix file permissions and in exam questions.

> [!example] Hex to decimal
> Convert $\text{1A3}_{16}$:
> $$1 \times 256 + 10 \times 16 + 3 = 256 + 160 + 3 = 419_{10}$$
> Powers of 16 exactly as decimal uses powers of 10 — one substitution table (A=10 through F=15) and the method transfers whole.

### Software and systems

Software stacks in layers: **firmware** closest to the metal, the **operating system** (managing processor, memory, files, and devices — Windows, Linux, the RTOS inside instruments), **utilities**, and **application software** (CAD, spreadsheets, analysis codes — the layer engineers live in). **System versus application** software is the standing classification question. Language levels ladder likewise: machine code, **assembly** (mnemonics one-to-one with instructions), and **high-level languages** (C, Python, FORTRAN's descendants) translated by **compilers** (whole program to executable) or **interpreters** (line by line at run time) — the compiler-interpreter contrast being the second standing question, asked by speed, by portability, and by when errors surface. Files, folders, and databases organize persistence; networks add the vocabulary of LAN and WAN, IP addressing at recognition depth, and the client-server pattern sitting under every web tool and remote-monitoring dashboard.

### Algorithms and flowcharts

An **algorithm** is a finite, unambiguous, effective procedure — the method stated before the language. **Flowcharts** draw it with standardized symbols the exam tests directly:

- **oval** — start and end (terminator)
- **parallelogram** — input and output
- **rectangle** — process (computation, assignment)
- **diamond** — decision, branching yes/no
- arrows for flow, the small circle as connector, the double-striped rectangle for predefined subprocess

**Pseudocode** states the same logic in structured English. The three control structures — **sequence**, **selection** (if-then-else), **iteration** (loops) — are provably sufficient for any algorithm (the structured-programming theorem), which is why every language builds on exactly these three.

> [!example] Trace the loop
> A flowchart initializes SUM = 0, N = 1, then loops: SUM = SUM + N, N = N + 1, repeating while N ≤ 5. On exit:
> $$SUM = 1 + 2 + 3 + 4 + 5 = 15, \qquad N = 6$$
> Tracing with a table of variable values per pass — and noticing that N leaves the loop one past the limit — answers every flowchart-output question and most off-by-one traps.

### Programming elements

The language kit, named generically because the exam does: **variables** with **data types** (integer, real/floating-point, character, string, Boolean — type choice as precision and storage), **constants**, **operators** (arithmetic with precedence, relational, logical AND/OR/NOT), and **expressions** evaluated by the same precedence rules algebra taught. Control structures implement the flowchart's three; **arrays** hold indexed collections (the off-by-one hazard of zero-based indexing); **functions/subroutines** package reusable logic with parameters and returns — modularity as the antidote to repetition and the precondition of testing anything in isolation. The craft vocabulary finishes the survey: **syntax errors** (caught by the translator), **logic errors** (caught, if at all, by testing), debugging as hypothesis testing, documentation and comments as messages to the next reader, and the development cycle — analyze, design (algorithm), code, test, maintain — which is the engineering design method wearing software clothes, iteration included. Spreadsheets deserve their closing mention: cells as variables, formulas as expressions, and iteration by fill — the programming environment most engineers actually use daily, whether or not they ever call it programming.

### Computing in the plant

The course's engineering payoff is the software already running the mill. **CAD** systems hold geometry as constrained parametric models — change a dimension and the drawing regenerates, the associativity that retired the eraser; **CAM** turns the model into toolpaths and G-code, closing the loop to the CNC chapter of shop practice. **Spreadsheet engineering** deserves respect as real computation: goal-seek inverts formulas, data tables sweep parameters, and most plant heat balances and pump selections live in workbooks whose cells are, structurally, a dataflow program. **PLCs** program in ladder logic — rungs of contacts and coils mimicking relay schematics so electricians could read them — scanning inputs, solving logic, and writing outputs in a fixed cycle measured in milliseconds; the scan-cycle concept and ladder's contact/coil vocabulary appear as recognition items. Above the PLC sit **SCADA and DCS** layers gathering the plant's loops onto operator screens, historians logging every tag, and — the current decade's addition — the maintenance systems (CMMS) whose work orders and equipment histories are the database chapter wearing coveralls. **Numerical software** finishes the tour: solvers iterating what algebra cannot close (the Newton-Raphson of the mathematics course, industrialized), finite-element packages meshing the strength-of-materials chapter into millions of small elements, and the honest caveat every package manual repeats — results are only as good as the model and the input, the oldest rule of computing (garbage in, garbage out) stated politely.

> [!tip] Answer from the machine's viewpoint
> When a question puzzles, drop to what the hardware actually does: a variable is a named memory location, a loop is a conditional jump backward, a function call is a detour with a return address. The mystique dissolves at machine level, and the recognition answers usually sit right there.

## Further study

Books, in the order a reviewer would reach for them:

- **Norton, *Introduction to Computers*** — the standard survey at exactly this depth.
- **Schaum's *Essential Computer Mathematics*** — number systems and logic drilled.
- **Chapra and Canale, *Numerical Methods for Engineers*** — where programming meets engineering computation.
- **Any structured C or Python primer** — one language learned shallowly beats all languages named.

Video, for topics that resist reading:

- **Crash Course Computer Science** — the full stack from relay to web, animated properly.
- **Ben Eater** — the fetch-execute cycle built breadboard by breadboard.
- **CS50 (Harvard) opening lectures** — algorithms and languages taught with energy.
- **The Organic Chemistry Tutor (number systems)** — conversion drills at exam tempo.

*Curriculum source: CHED Memorandum Order No. 97, s. 2017 — BSME program.*
