---
type: drill-set
generated: drill_to_md
drill: cfp-programming-data-structures-and
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Computer Fundamentals and Programming
semester: 2nd Year - 2nd Semester
topic: "Programming, data structures & engineering computing"
companion: "[[Programming, data structures & engineering computing - Reviewer]]"
tags:
  - drill
---
# Programming, data structures & engineering computing - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Programming, data structures & engineering computing - Reviewer]].

## Formulas from memory

> [!question]- PDEC1F1. Byte address of element $A[k]$ in a 0-based 1D array with base address $B$ and element size $s$
> $$\text{Addr}(A[k]) = B + k\,s$$ where $k = 0, 1, \dots, n - 1$ and $s = \texttt{sizeof(element)}$ in bytes.

> [!question]- PDEC1F2. 2D array byte address in row-major order (C, C++, NumPy) for an $M \times N$ matrix at 0-based $(i, j)$
> $$\text{Addr}_{\text{row-major}}(i, j) = B + (i\,N + j)\,s$$ where $N$ is the number of columns and $s$ is the element size in bytes.

> [!question]- PDEC1F3. 2D array byte address in column-major order (MATLAB, Fortran) for an $M \times N$ matrix at 0-based $(i, j)$
> $$\text{Addr}_{\text{col-major}}(i, j) = B + (j\,M + i)\,s$$ where $M$ is the number of rows; for 1-based $(r, c)$, set $i = r - 1$ and $j = c - 1$.

> [!question]- PDEC1F4. Scaled C pointer arithmetic for `p + k` on `T *p`, and byte size of a C string of $L$ characters
> $$\text{Addr}(p + k) = \text{Addr}(p) + k \cdot \texttt{sizeof}(T), \qquad \text{Bytes}_{\text{string}} = L + 1$$ (the extra 1 byte holds the null terminator `'\0'`).

> [!question]- PDEC1F5. Maximum number of comparisons for binary search on a sorted array of $n$ elements
> $$C_{\max} = \lfloor \log_2 n \rfloor + 1$$ which scales as $O(\log n)$.

> [!question]- PDEC1F6. Worst-case comparison count for Insertion Sort or Selection Sort on $n$ elements
> $$C_{\max} = \frac{n(n - 1)}{2}$$ which scales as $O(n^2)$.

> [!question]- PDEC1F7. True relative percent error $\varepsilon_t$ and approximate relative percent error $\varepsilon_a$
> $$\varepsilon_t = \left|\frac{x_{\text{true}} - x_{\text{approx}}}{x_{\text{true}}}\right| \times 100\%, \qquad \varepsilon_a = \left|\frac{x^{(k)} - x^{(k-1)}}{x^{(k)}}\right| \times 100\%$$

> [!question]- PDEC1F8. Scarborough's stopping criterion $\varepsilon_s$ to guarantee at least $m$ significant figures
> $$\varepsilon_s = (0.5 \times 10^{2 - m})\%$$ Stop iterating once $\varepsilon_a < \varepsilon_s$.

> [!question]- PDEC1F9. IEEE 754 machine epsilon $\epsilon_{\text{mach}}$ for 32-bit `float` and 64-bit `double`
> $$\epsilon_{\text{single}} = 2^{-23} \approx 1.19 \times 10^{-7}, \qquad \epsilon_{\text{double}} = 2^{-52} \approx 2.22 \times 10^{-16}$$

> [!question]- PDEC1F10. Minimum number of bisection iterations $n$ on bracket $[a, b]$ to guarantee error $\le E_{\text{tol}}$
> $$n \ge \left\lceil \log_2\!\left(\frac{b - a}{E_{\text{tol}}}\right) \right\rceil$$ assuming continuous $f(x)$ with $f(a)f(b) < 0$.

> [!question]- PDEC1F11. Newton-Raphson iterative root-finding update formula
> $$x_{k+1} = x_k - \frac{f(x_k)}{f'(x_k)}$$ requiring $f'(x_k) \ne 0$ (quadratic convergence near a simple root).

> [!question]- PDEC1F12. Composite Trapezoidal Rule and Composite Simpson's 1/3 Rule with step width $h = (b - a)/n$
> $$I_{\text{trap}} = \frac{h}{2}\left[f(x_0) + 2\sum_{k=1}^{n-1} f(x_k) + f(x_n)\right]$$ $$I_{\text{Simp}} = \frac{h}{3}\left[f(x_0) + 4\sum_{k\text{ odd}} f(x_k) + 2\sum_{k\text{ even}} f(x_k) + f(x_n)\right]$$ Trapezoidal works for any $n \ge 1$ ($O(h^2)$); Simpson's 1/3 requires even $n$ ($O(h^4)$).


## Problems with fresh numbers

### PDEC1P1

In C, given `int a = 11, b = 3;` and `double c = 4.0;`, evaluate the three expressions: $E_1 = \texttt{(a / b) * c}$, $E_2 = \texttt{((double)a / b) * c}$, and $E_3 = \texttt{a + b * 3 - a \% b}$.

> [!question]- Part 1. Find $E_1$ (with integer division `a / b` first) and $E_2$ (with floating-point cast).
> **Hint**
>
> Integer division `a / b` truncates the fractional part before multiplying by `c`; `(double)a / b` keeps the exact quotient.
>
> **Work**
>
> `11 / 3` truncates to `3`, so $E_1 = (3)(4.0) = 12.00$. With cast, $E_2 = (11 / 3)(4.0) = 14.667$.
>
> **Answer:** $E1 = 12.00$; $E2 = 14.667$

> [!question]- Part 2. Find $E_3 = \texttt{a + b * 3 - a \% b}$.
> **Hint**
>
> Multiplicative operators (`*` and `%`) bind before `+` and `-`.
>
> **Work**
>
> $E_3 = 11 + (3)(3) - (11 \bmod 3) = 11 + 3 \times 3 - 2 = 18$.
>
> **Answer:** $E3 = 18.00$

### PDEC1P2

In C, `int x = 6, y = 4;` is followed by `swap_val(x, y)` (call-by-value) and `scale_ref(&x, y)`, where `scale_ref(int *p, int k)` executes `*p = (*p) * k + 4;`. Separately, a recursive function `power(base, exp)` returns `1` when `exp == 0` and `base * power(base, exp - 1)` otherwise, called as `power(3, 3)`.

> [!question]- Part 1. Find the final value of `x` in `main()` after both `swap_val` and `scale_ref` return.
> **Hint**
>
> Call-by-value leaves `x` and `y` unchanged; `scale_ref` modifies `x` through pointer `*p`.
>
> **Work**
>
> $x_{\text{new}} = (6)(4) + 4 = 28$ (while `y` stays `4`).
>
> **Answer:** $x_new = 28.00$

> [!question]- Part 2. Find the returned value of `power(3, 3)` and the total number of calls (max stack depth) to `power`.
> **Hint**
>
> Recursive calls run for `exp` $= 3, \dots, 1, 0$, including the base case.
>
> **Work**
>
> $\text{power}(3, 3) = 3^{3} = 27$; total calls $= 3 + 1 = 4$.
>
> **Answer:** $power = 27.00$; $Calls = 4.000$ calls

### PDEC1P3

A $9 \times 12$ matrix $A$ of $4$-byte numeric elements starts at decimal base address $B = 4096$. Consider the element at 0-based index `A[6][9]` (equivalent to 1-based MATLAB index `A(7,10)`).

> [!question]- Part 1. Find the total memory size of matrix $A$ in bytes.
> **Hint**
>
> $\text{Size} = M \times N \times s$.
>
> **Work**
>
> $\text{Size} = (9)(12)(4) = 432\text{ bytes}$.
>
> **Answer:** $Size = 432.0$ bytes

> [!question]- Part 2. Find the decimal byte address of this element in row-major order (C) and in column-major order (MATLAB).
> **Hint**
>
> Row-major: $B + (iN + j)s$; Column-major: $B + (jM + i)s$ using 0-based $(i, j) = (6, 9)$.
>
> **Work**
>
> Row-major: $4096 + (6 \times 12 + 9)(4) = 4,420$; Column-major: $4096 + (9 \times 9 + 6)(4) = 4,444$.
>
> **Answer:** $Row-major = 4,420$ bytes; $Col-major = 4,444$ bytes

### PDEC1P4

In a 64-bit C program (`sizeof(double) = 8` bytes): (a) pointer `double *p` holds decimal address 8192; (b) a dense $800 \times 800$ `double` stiffness matrix is allocated on the heap; (c) a dynamometer logs 125,000 samples, each with 5 `double` channels, compared against an ASCII CSV averaging 44 bytes/row.

> [!question]- Part 1. Find the decimal byte address of `p + 7`.
> **Hint**
>
> Pointer arithmetic scales by `sizeof(double) = 8` bytes: $\text{Addr}(p + k) = B + 8k$.
>
> **Work**
>
> $\text{Addr}(p + 7) = 8192 + (7)(8) = 8,248$.
>
> **Answer:** $Addr(p+k) = 8,248$ bytes

> [!question]- Part 2. Find the heap memory required for the $800 \times 800$ matrix in MiB ($1\text{ MiB} = 2^{20}\text{ bytes} = 1{,}048{,}576\text{ bytes}$).
> **Hint**
>
> $\text{MiB} = (N^2 \times 8) / 1{,}048{,}576$.
>
> **Work**
>
> $\text{Size} = (800^2 \times 8) / 1{,}048{,}576 = 4.883\text{ MiB}$.
>
> **Answer:** $Heap = 4.883$ MiB

> [!question]- Part 3. Find the binary file size and the ASCII CSV file size in SI megabytes ($1\text{ MB} = 10^6\text{ bytes}$).
> **Hint**
>
> Binary uses $8 \times \text{channels}$ bytes per sample; CSV uses `csv_b` bytes per row.
>
> **Work**
>
> Binary: $(125 \times 10^3)(5 \times 8) / 10^6 = 5.00\text{ MB}$; CSV: $(125 \times 10^3)(44) / 10^6 = 5.50\text{ MB}$.
>
> **Answer:** $Binary = 5.000$ MB; $CSV = 5.500$ MB

### PDEC1P5

A polymorphic `FluidMachine` list holds `pump1` (`CentrifugalPump`: water $\rho = 1{,}000\text{ kg/m}^3$, $Q = 0.060\text{ m}^3/\text{s}$, $H = 30\text{ m}$, $\eta = 0.68$, $g = 9.81\text{ m/s}^2$) and `fan1` (`AxialFan`: air $Q = 3.5\text{ m}^3/\text{s}$, $\Delta P = 700\text{ Pa}$, $\eta = 0.76$). A loop accumulates `machines[k]->calcPower()`.

> [!question]- Part 1. Find the dispatched shaft power of `pump1` and `fan1` in kW.
> **Hint**
>
> $P_{\text{pump}} = \rho g Q H / (1000\,\eta)$ and $P_{\text{fan}} = Q \Delta P / (1000\,\eta)$.
>
> **Work**
>
> $P_{\text{pump}} = (1000)(9.81)(0.060)(30)/(1000 \times 0.68) = 25.97\text{ kW}$; $P_{\text{fan}} = (3.5)(700)/(1000 \times 0.76) = 3.224\text{ kW}$.
>
> **Answer:** $P_pump = 25.97$ kW; $P_fan = 3.224$ kW

> [!question]- Part 2. Find the total accumulated shaft power in kW.
> **Hint**
>
> Sum the two polymorphic power outputs.
>
> **Work**
>
> $P_{\text{total}} = 25.97 + 3.224 = 29.19\text{ kW}$.
>
> **Answer:** $P_total = 29.19$ kW

### PDEC1P6

An engineering utility sorts $2200$ sensor records and later runs binary search on a sorted material-property table of $512$ entries ($2^{9}$).

> [!question]- Part 1. Find the worst-case comparison count of Insertion Sort, $C_{\text{ins}} = n(n - 1)/2$, and its ratio to Merge Sort scaling $n \log_2 n$.
> **Hint**
>
> Compute $\log_2 n = \ln(n)/\ln(2)$, then divide $C_{\text{ins}}$ by $n \log_2 n$.
>
> **Work**
>
> $C_{\text{ins}} = (2200)(2200 - 1)/2 = 2,418,900$; $n \log_2 n = 24,427.2$; ratio $= 2,418,900 / 24,427.2 = 99.0$.
>
> **Answer:** $C_ins = 2,418,900$ comparisons; $Ratio = 99.02$ x

> [!question]- Part 2. Find the maximum number of comparisons required by binary search on the sorted table of $512$ entries.
> **Hint**
>
> $C_{\max} = \lfloor \log_2 n \rfloor + 1$.
>
> **Work**
>
> Since $512 = 2^{9}$, $C_{\max} = 9 + 1 = 10$ comparisons.
>
> **Answer:** $C_max = 10.00$ comparisons

### PDEC1P7

Consider root-finding on $f(x) = x^3 - 1x - 5 = 0$. (a) A valid bisection bracket has width $b - a = 4$ and target absolute error tolerance $E_{\text{tol}} = 10^{-3}$. (b) Newton-Raphson starts from $x_0 = 2.2$.

> [!question]- Part 1. Find the minimum number of bisection iterations $n$ required to guarantee error $\le 10^{-3}$.
> **Hint**
>
> $n \ge \lceil \log_2((b - a)/E_{\text{tol}}) \rceil$ with $\log_2 u = \ln u / \ln 2$.
>
> **Work**
>
> $\log_2(4 / 10^{-3}) = 11.9658$, so rounding up gives $n = 12$ iterations.
>
> **Answer:** $n = 12.00$ iterations

> [!question]- Part 2. Perform two iterations of Newton-Raphson from $x_0 = 2.2$ to find $x_1$, $x_2$, and the approximate relative error $\varepsilon_a$ (%) after Iteration 2.
> **Hint**
>
> $f'(x) = 3x^2 - 1$, $x_{k+1} = x_k - f(x_k)/f'(x_k)$, and $\varepsilon_a = |(x_2 - x_1)/x_2| \times 100\%$.
>
> **Work**
>
> Iter 1: $x_1 = 2.2 - (3.4480)/(13.5200) = 1.944970$. Iter 2: $x_2 = 1.944970 - (0.412677)/(10.348730) = 1.905093$; $\varepsilon_a = 2.093\%$.
>
> **Answer:** $x1 = 1.9450$; $x2 = 1.9051$; $ea = 2.093$ %

### PDEC1P8

Approximate the definite integral $I = \int_0^{1.2} e^{-1.00 x^2}\,dx$ using $n = 4$ equal subintervals ($h = 0.300$).

> [!question]- Part 1. Find the Composite Trapezoidal Rule estimate $I_{\text{trap}}$.
> **Hint**
>
> $I_{\text{trap}} = (h/2)[f(x_0) + 2(f(x_1) + f(x_2) + f(x_3)) + f(x_4)]$.
>
> **Work**
>
> $f = [1.0000, 0.9139, 0.6977, 0.4449, 0.2369]$; $I_{\text{trap}} = (0.300/2)[1 + 2(0.9139 + 0.6977 + 0.4449) + 0.2369] = 0.8025$.
>
> **Answer:** $I_trap = 0.8025$

> [!question]- Part 2. Find the Composite Simpson's 1/3 Rule estimate $I_{\text{Simp}}$.
> **Hint**
>
> $I_{\text{Simp}} = (h/3)[f(x_0) + 4(f(x_1) + f(x_3)) + 2f(x_2) + f(x_4)]$ (valid because $n = 4$ is even).
>
> **Work**
>
> $I_{\text{Simp}} = (0.300/3)[1 + 4(0.9139 + 0.4449) + 2(0.6977) + 0.2369] = 0.8067$.
>
> **Answer:** $I_Simp = 0.8067$


## Terms

> [!question]- PDEC1T1. Four sequential stages of the C build pipeline
> 1. Preprocessor (`#include`/`#define` expansion), 2. Compiler (C to assembly), 3. Assembler (assembly to `.o` object file), 4. Linker (combines object files and libraries like `libm` into the executable).

> [!question]- PDEC1T2. Static vs. dynamic typing, and typical 64-bit C widths for `char`, `int`, `float`, and `double`
> Static typing (C, Java) binds variable types at compile time; dynamic typing (MATLAB, Python) attaches types to values at runtime. Sizes: `char` = 1 B, `int` = 4 B, `float` = 4 B ($\approx 7$ digits), `double` = 8 B ($\approx 15$ to 17 digits; MATLAB default).

> [!question]- PDEC1T3. Short-circuit evaluation (`&&` and `||`) and assignment (`=`) vs. equality (`==`)
> In `A && B` (when `A` is false) and `A || B` (when `A` is true), `B` is skipped, which guards against divide-by-zero crashes. In C, `=` assigns a value while `==` tests equality.

> [!question]- PDEC1T4. Pre-test vs. post-test loops, plus `break` vs. `continue`
> `for` and `while` are pre-test loops (0 to $N$ runs, $N + 1$ checks); `do-while` is post-test ($\ge 1$ run, $N$ checks). `break` exits the innermost loop or `switch`; `continue` jumps to the next iteration check.

> [!question]- PDEC1T5. Call-by-value vs. call-by-reference in C, and how array arguments behave
> Call-by-value passes a copy so the caller's variable is untouched; pointer-based call-by-reference (`&x`, `*p`) modifies the caller's variable directly. Passing an array name decays to `&arr[0]`, allowing direct element edits.

> [!question]- PDEC1T6. Difference between a C `struct` (with alignment padding) and a `union`
> A `struct` stores mixed-type fields sequentially and may add alignment padding bytes (order largest to smallest to minimize size). A `union` overlays all members at the same starting address, sized to its largest aligned member.

> [!question]- PDEC1T7. Four regions of a running process's virtual memory map
> Text (read-only compiled instructions), Data/BSS (global and `static` variables), Heap (dynamic memory via `malloc`/`calloc`/`free`), and Stack (LIFO function activation frames and local variables).

> [!question]- PDEC1T8. Memory leak vs. dangling pointer in dynamic heap management
> A memory leak happens when heap memory from `malloc`/`calloc` is never released with `free` and its pointer is lost. A dangling pointer still holds the address of freed memory or a destroyed local variable (set `ptr = NULL` after `free`).

> [!question]- PDEC1T9. Four pillars of Object-Oriented Programming (OOP) and composition
> Encapsulation (private fields with validated public methods), Abstraction (expose interface only), Inheritance ('is-a' reuse from a base class), and Polymorphism (runtime dynamic dispatch). Composition ('has-a') assembles complex machines from parts.

> [!question]- PDEC1T10. Core Abstract Data Types: Stack, Queue, Singly Linked List, Balanced BST, and Hash Table
> Stack is LIFO ($O(1)$ push/pop); Queue is FIFO ($O(1)$ enqueue/dequeue); Singly linked list gives $O(1)$ head insert and $O(n)$ indexing; Balanced BST gives $O(\log n)$ search/insert; Hash table gives $O(1)$ average and $O(n)$ worst-case lookup.


## Theory check

> [!question]- PDEC1C1. In C, what value does `double x = 9 / 4 + 0.5;` store, and how do you fix it to get `2.75`?
> It stores `2.5` because `9 / 4` performs integer division and truncates to `2` before adding `0.5`. Fix it by casting an operand or using a floating-point literal: `9.0 / 4 + 0.5` or `(double)9 / 4 + 0.5`.

> [!question]- PDEC1C2. Why does recursion without a reachable base case crash with a stack overflow while an infinite `while (1)` loop hangs silently?
> An infinite loop reuses a single stack frame ($O(1)$ memory), whereas each recursive call pushes a new activation frame onto the finite call stack ($O(n)$ memory) until the OS stack limit is exhausted.

> [!question]- PDEC1C3. Why should inner loops traverse columns in C (`A[i][j]`) but rows in MATLAB (`A(i, j)`) for large matrices?
> C uses row-major order and MATLAB uses column-major order. Stepping along the contiguous memory dimension maximizes CPU cache spatial locality and minimizes cache misses.

> [!question]- PDEC1C4. When should you store large floating-point sensor logs as binary (`.bin`) instead of ASCII CSV (`.csv`)?
> Use binary files when storage size and exact precision matter: binary stores compact raw IEEE 754 bit patterns (8 bytes per `double`) with zero round-trip rounding loss, whereas CSV files are larger and can lose least-significant bits during text formatting.

> [!question]- PDEC1C5. In MATLAB, how does `A * B` differ from `A .* B`, and why is `A \ b` preferred over `inv(A) * b`?
> `A * B` is linear-algebraic matrix multiplication while `A .* B` multiplies element by element. `A \ b` uses Gaussian elimination / LU factorization with partial pivoting, which is faster and far more numerically accurate than forming an explicit inverse.

> [!question]- PDEC1C6. You frequently insert new sensor timestamps at the front of a list and never access elements by random index. Array or singly linked list?
> Singly linked list: inserting at the head takes $O(1)$ time by updating one pointer, whereas inserting at index `0` of a contiguous array requires shifting all $n$ elements in $O(n)$ time.

> [!question]- PDEC1C7. What is catastrophic cancellation, and how do you avoid it when evaluating $\sqrt{x^2 + 1} - x$ for very large $x$?
> Catastrophic cancellation destroys significant digits when subtracting two nearly equal floating-point numbers. Rationalize the expression to $1 / (\sqrt{x^2 + 1} + x)$ so it uses addition instead of subtraction.

> [!question]- PDEC1C8. Why can Composite Simpson's 1/3 Rule not be applied directly to $n = 5$ subintervals, and what polynomial degree does it integrate exactly?
> Simpson's 1/3 fits quadratic parabolas across pairs of subintervals, so it strictly requires an even number of intervals $n$ (an odd number of points). By symmetry of the cubic error term, it integrates polynomials up to degree 3 (cubics) with zero truncation error.
