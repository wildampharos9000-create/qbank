---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Computer Fundamentals and Programming
topic: "Programming, data structures & engineering computing"
drill: cfp-programming-data-structures-and
board-subject: MESL
tags:
  - computer-fundamentals-and-programming
  - programming
  - data-structures
  - numerical-methods
  - reviewer
---

# Programming, data structures & engineering computing - Reviewer

> [!abstract] What this lesson asks for
> - Trace C expressions (precedence, integer division, short-circuit logic), `switch` blocks, loops, parameter passing, and recursion depth.
> - Compute 1D/2D array byte addresses (row-major vs. column-major), C string sizes, `struct` padding, pointer offsets, and heap or file sizes.
> - Identify OOP pillars, trace stacks and queues, and bound binary search or sorting comparisons.
> - Compute relative errors, bisection bounds, Newton-Raphson updates, and Trapezoidal or Simpson's 1/3 integrals.

Full treatment, derivations, and every worked step: [[Programming, data structures & engineering computing]].

## 1. Terms

- **C build pipeline:** Preprocessor expands `#include`/`#define`, compiler emits assembly, assembler writes `.o`, and linker resolves libraries into the executable.
- **Typing and C widths (64-bit):** Static typing (C, Java) binds types at compile time; dynamic typing (MATLAB, Python) binds types at runtime. Sizes: `char` ($1\ \text{B}$), `int` ($4\ \text{B}$), `long long` ($8\ \text{B}$), `float` ($4\ \text{B}$, $\approx 7$ digits), `double` ($8\ \text{B}$, $\approx 15$ to $17$ digits; MATLAB default).
- **Precedence and short-circuiting:** `() [] . ->`, unary, `* / %`, `+ -`, `< <= > >=`, `== !=`, `&&`, `||`, `=`. In `A && B` (if `A` is false) and `A || B` (if `A` is true), `B` is skipped.
- **Loops and jumps:** `for`/`while` are pre-test ($0$ to $N$ runs; $N + 1$ checks); `do-while` is post-test ($\ge 1$ run; $N$ checks). `break` exits the innermost loop/`switch`; `continue` jumps to the next iteration.

![[pdec-01-compilation-control-flow.webp|420]]
*(a) C/C++ build pipeline; (b) pre-test vs. post-test loops. K&R Ch. 1, 3; Deitel Ch. 1, 4.*

- **Scope, parameters, and recursion:** Locals live on the stack; globals and `static` locals persist in Data/BSS. Call-by-value passes a copy; pointers (`&x`, `*p`) modify the caller's variable (arrays decay to `&arr[0]`). Recursion needs a base case and shrinking step; depth $n$ uses $O(n)$ stack space vs. $O(1)$ for loops.
- **Composite types, memory, and files:** Arrays are contiguous; C strings end with `'\0'`. A `struct` pads mixed fields for alignment; a `union` overlays members at one address. Segments: **Text** (code), **Data/BSS** (globals/`static`), **Heap** (`malloc`/`calloc`/`free`), **Stack** (LIFO frames). Binary files store exact IEEE 754 bits compactly; ASCII `.csv` files are larger and may round decimals.

![[pdec-04-memory-map-pointers.webp|420]]
*(a) Process virtual memory map; (b) scaled pointer arithmetic on 8-byte doubles. K&R Ch. 5; Deitel Ch. 7.*

- **OOP pillars:** A **class** defines fields and methods; an **object** is an instance initialized by a constructor and freed by a destructor. **Encapsulation** hides `private` fields behind `public` methods; **abstraction** exposes only the interface; **inheritance** is "is-a"; **polymorphism** uses runtime dynamic dispatch; **composition** ("has-a") assembles parts.
- **Data structures and sorting:** **Stack** is LIFO ($O(1)$ `push`/`pop`); **Queue** is FIFO ($O(1)$ `enqueue`/`dequeue`); **Singly linked list** has $O(1)$ head insert and $O(n)$ indexing; **Balanced BST** gives $O(\log n)$ search/insert; **Hash table** gives $O(1)$ average / $O(n)$ worst lookup. **Binary search** requires sorted data ($O(\log n)$). Bubble, Selection, and Insertion Sort are $O(n^2)$ worst ($O(1)$ space); **Merge Sort** guarantees $O(n \log n)$ ($O(n)$ space); **Quicksort** averages $O(n \log n)$ in place ($O(n^2)$ worst).

![[pdec-06-data-structures-complexity.webp|420]]
*(a) Stack (LIFO), Queue (FIFO), and Singly Linked List; (b) Big-O growth curves. CLRS Ch. 3, 10.*

- **Numerical errors and linear systems:** **Round-off error** comes from finite IEEE 754 bits; **truncation error** comes from step size $h$. **Catastrophic cancellation** loses digits when subtracting nearly equal floats. **Gaussian elimination** ($O(n^3/3)$ flops) uses **partial pivoting** (largest column magnitude swapped to diagonal); in MATLAB, use `A \ b` over `inv(A) * b`.

## 2. Formulas

### Arrays, pointers, and strings

Base address $B$, element size $s$ (bytes), $M \times N$ matrix, 0-based $(i, j)$ (for 1-based $(r, c)$, set $i = r - 1$, $j = c - 1$):

$$\text{Addr}(A[k]) = B + k,s, \qquad \text{Addr}(p + k) = \text{Addr}(p) + k \cdot \texttt{sizeof}(T)$$

$$\text{Addr}_{\text{row-major}}(i, j) = B + (i,N + j),s, \qquad \text{Addr}_{\text{col-major}}(i, j) = B + (j,M + i),s$$

C string of $L$ characters: $\text{Bytes} = L + 1$.

![[pdec-03-array-memory-layout.webp|420]]
*RAM layout of a $2 \times 3$ `double` matrix: row-major (C) vs. column-major (MATLAB/Fortran). K&R Ch. 5; Gilat Ch. 2.*

### Complexity and numerical errors

Binary search: $C_{\max} = \lfloor \log_2 n \rfloor + 1$. Insertion/Selection Sort worst case: $C_{\max} = n(n - 1)/2$.

True error $\varepsilon_t$, approximate error $\varepsilon_a$, and Scarborough criterion $\varepsilon_s$ ($m$ sig. figs):

$$\varepsilon_t = \left|\frac{x_{\text{true}} - x_{\text{approx}}}{x_{\text{true}}}\right| \times 100\%, \qquad \varepsilon_a = \left|\frac{x^{(k)} - x^{(k-1)}}{x^{(k)}}\right| \times 100\%, \qquad \varepsilon_s = (0.5 \times 10^{2 - m})\%$$

Machine epsilon: $\epsilon_{\text{single}} = 2^{-23} \approx 1.19 \times 10^{-7}$; $\epsilon_{\text{double}} = 2^{-52} \approx 2.22 \times 10^{-16}$.

### Root-finding and quadrature

**Bisection** ($f(a)f(b) < 0$, linear) and **Newton-Raphson** ($f'(x_k) \ne 0$, quadratic):

$$n \ge \left\lceil \log_2!\left(\frac{b - a}{E_{\text{tol}}}\right) \right\rceil, \qquad x_{k+1} = x_k - \frac{f(x_k)}{f'(x_k)}$$

**Composite Trapezoidal** ($O(h^2)$, any $n \ge 1$) and **Composite Simpson's 1/3** ($O(h^4)$, **even $n$**), $h = (b - a)/n$:

$$I_{\text{trap}} = \frac{h}{2}\left[f(x_0) + 2\sum_{k=1}^{n-1} f(x_k) + f(x_n)\right], \qquad I_{\text{Simp}} = \frac{h}{3}\left[f(x_0) + 4\sum_{k\text{ odd}} f(x_k) + 2\sum_{k\text{ even}} f(x_k) + f(x_n)\right]$$

> [!tip] Quick fact Simpson's 1/3 rule is exact for polynomials up to degree 3 (cubic), provided $n$ is even (odd number of points).

![[pdec-07-numerical-methods-plots.webp|420]]
*(a) Bisection vs. Newton-Raphson on $x^3 - 2x - 5 = 0$; (b) Trapezoidal ($n = 4$) vs. Simpson's 1/3 on $\int_0^1 e^{-x^2},dx$. Chapra Ch. 5, 6, 21.*

## 3. Worked answers

**1. C expressions and loop trace.** `int a = 7, b = 2; double c = 3.0;`; sum `i*j` where `(i+j)%2 == 0` for `i = 1..4`, `j = i..4`.

- `E1 = (a/b)*c`: `7/2 = 3`, $E_1 = 3 \times 3.0 = \boxed{9.0}$.
- `E2 = ((double)a/b)*c`: $3.5 \times 3.0 = \boxed{10.5}$.
- `E3 = a + b*4 - a%b`: $7 + 8 - 1 = \boxed{14}$.
- Inner loop: $4 + 3 + 2 + 1 = \boxed{10\ \text{iterations}}$; even pairs $(1,1),(1,3),(2,2),(2,4),(3,3),(4,4)$ sum to $1 + 3 + 4 + 8 + 9 + 16 = \boxed{41}$.

**2. 2D addressing and struct padding.** $4 \times 6$ `double` ($s = 8\ \text{B}$) at $B = \texttt{0x1000} = 4{,}096_{10}$; `S1 {char; double; int;}` vs. `S2 {double; int; char;}`.

- Size: $4 \times 6 \times 8\ \text{B} = \boxed{192\ \text{B}}$.
- Row-major `A[2][5]` ($N = 6$): $4{,}096 + (2 \times 6 + 5)(8) = \boxed{4{,}232_{10}\ (\texttt{0x1088})}$.
- Column-major `A(3,6)` ($i = 2, j = 5, M = 4$): $4{,}096 + (5 \times 4 + 2)(8) = \boxed{4{,}272_{10}\ (\texttt{0x10B0})}$.
- Alignment (8 B): `sizeof(S1)` $= 1 + 7 + 8 + 4 + 4 = \boxed{24\ \text{B}}$; `sizeof(S2)` $= 8 + 4 + 1 + 3 = \boxed{16\ \text{B}}$.

**3. Pointers, heap, and files.** `double *p` at `0x2000` ($8{,}192_{10}$); $500 \times 500$ `double`; $100{,}000$ samples of 3 `double`s (binary vs. $32\ \text{B/row}$ CSV).

- $\text{Addr}(p + 3) = 8{,}192 + 3(8) = 8{,}216_{10} = \boxed{\texttt{0x2018}}$.
- Heap: $500^2 \times 8\ \text{B} = 2{,}000{,}000\ \text{B} = 2{,}000{,}000 / 1{,}048{,}576 = \boxed{1.907\ \text{MiB}}$.
- Binary: $100{,}000 \times 24\ \text{B} = \boxed{2.40\ \text{MB}}$; CSV: $100{,}000 \times 32\ \text{B} = \boxed{3.20\ \text{MB}}$ ($1.33\times$).

**4. Stack, sorting, and binary search.** Ops: `push(12, 7, 19)`, `pop`, `push(25)`, `pop`, `pop`. Compare sorts at $n = 1{,}000$; binary search at $n = 4{,}096$.

- Popped (LIFO): `19`, `25`, `7`; remaining $= \boxed{[12]}$.
- $C_{\text{ins}} = 1{,}000(999)/2 = \boxed{499{,}500}$; $n \log_2 n = 1{,}000(9.9658) = \boxed{9{,}966}$ ($\approx 50.1\times$).
- Binary search: $\lfloor \log_2(4{,}096) \rfloor + 1 = 12 + 1 = \boxed{13\ \text{comparisons}}$.

**5. Root-finding and quadrature.** $f(x) = x^3 - 2x - 5 = 0$ on $[2, 3]$ ($E_{\text{tol}} = 10^{-3}$), $x_0 = 2.0$; $\int_0^1 e^{-x^2},dx$ with $n = 4$ ($h = 0.25$).

- Bisection ($f(2) = -1, f(3) = 16$): $n \ge \lceil \log_2(1/10^{-3}) \rceil = \boxed{10\ \text{iterations}}$.
- Newton-Raphson ($f'(x) = 3x^2 - 2$): $x_1 = 2.0 - (-1)/10 = \boxed{2.100000}$; $x_2 = 2.1 - 0.061/11.23 = \boxed{2.094568}$; $\varepsilon_a = |2.094568 - 2.1|/2.094568 \times 100\% = \boxed{0.259\%}$.
- Nodes $e^{-x_k^2}$: $1.000000,\ 0.939413,\ 0.778801,\ 0.569783,\ 0.367879$.
- Trapezoidal: $(0.25/2)[1 + 2(0.939413 + 0.778801 + 0.569783) + 0.367879] = \boxed{0.742984}$ ($\varepsilon_t = 0.514\%$).
- Simpson's 1/3: $(0.25/3)[1 + 4(0.939413 + 0.569783) + 2(0.778801) + 0.367879] = \boxed{0.746855}$ ($\varepsilon_t = 0.0042\%$).

## 4. Traps

- **Integer division:** `5 / 2` truncates to `2` before widening to `double`; cast one operand (`5.0 / 2`).
- **`=` vs. `==`:** `if (x = 5)` assigns `5` (true) instead of comparing.
- **Missing `break` in `switch`:** Execution falls through into following `case` blocks.
- **0-based vs. 1-based indexing:** Convert MATLAB/Fortran $(r, c)$ to $(r - 1, c - 1)$ before byte offsets.
- **Swapping $M$ and $N$:** Row-major multiplies $i$ by columns $N$; column-major multiplies $j$ by rows $M$.
- **Null terminator:** A C string of $L$ chars needs $L + 1$ bytes for `'\0'`.
- **Unscaled pointer math:** `p + k` adds $k \cdot \texttt{sizeof}(T)$ bytes, not $k$ bytes.
- **Stack overflow vs. heap leak:** Unbounded recursion overflows the stack; missing `free()` leaks heap RAM. Set `ptr = NULL` after `free(ptr)`.
- **MATLAB `*` vs. `.*`:** `A * B` is matrix product; `A .* B` is element-wise.
- **Bisection log base:** Use $\log_2((b - a)/E_{\text{tol}}) = \ln(\cdot)/\ln 2$, never $\ln$.
- **Odd $n$ in Simpson's 1/3:** Requires **even** subintervals $n$ (odd points); do not confuse $n + 1$ points with $n$ intervals.
- **Cancellation and `inv(A)`:** Rationalize nearly equal differences, and use `A \ b` over `inv(A) * b`.
