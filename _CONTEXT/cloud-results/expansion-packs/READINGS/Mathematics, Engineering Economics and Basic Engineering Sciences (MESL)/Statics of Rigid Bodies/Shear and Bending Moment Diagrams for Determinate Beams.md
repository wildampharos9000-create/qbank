---
type: reading-pack
area: "Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)"
subject: Statics of Rigid Bodies
semester: 2nd Year - 2nd Semester
topic: "Statics: force systems & equilibrium"
subtopic: ["Equilibrium & supports", "Resultants & components", "Moments & couples"]
board-subject: MESL
status: unread
needs: ["[[Internal Forces, Beams, and Cables]]"]
---

# Shear and Bending Moment Diagrams for Determinate Beams

> [!abstract] Scope and placement in the sequence
> This reading pack builds directly on [[Internal Forces, Beams, and Cables]], which established single-cut sectioning, internal force sign conventions, and basic shear and moment diagrams. Here we extend those foundations to full determinate beam analysis: static determinacy, Macaulay singularity functions, concavity and spandrel-area integration for non-uniform loads, overhanging beams and optimal support placement, compound (Gerber) beams, offset brackets, inverse diagram reconstruction, and moving wheel loads (Barré's theorem). Every diagram you draw here feeds directly into bending stress in [[Bending]], transverse shear stress in [[Transverse Shear]], and elastic-curve integration in [[Deflection of Beams]].

## 1. Determinate beams and sign conventions

A beam carries transverse loads primarily by bending and shear rather than axial tension or compression. Before drawing a shear force diagram (SFD) or bending moment diagram (BMD), check whether the external support reactions can be found from the three planar equilibrium equations alone ($\sum F_x = 0$, $\sum F_y = 0$, $\sum M = 0$).

For a single rigid beam with $r$ unknown reaction components and $c$ internal equations of condition (typically $c = 1$ for each internal hinge where $M = 0$, or $c = 1$ for an internal roller where $V = 0$), the beam is **statically determinate** when:

$$r = 3 + c$$

When $r < 3 + c$, the beam is statically unstable (a mechanism) and cannot resist arbitrary loads. An excess of reactions ($r > 3 + c$) makes the beam **statically indeterminate** to degree $r - (3 + c)$, so finding reactions requires the deformation compatibility equations in [[Deflection of Beams]]. Even when $r = 3 + c$, the supports must be properly arranged: three parallel roller reactions or three concurrent reaction lines produce geometric instability despite satisfying the count *(Hibbeler Statics §5.7, pp. 244-247)*.

Four statically determinate beam configurations appear across statics courses and the ME board exam:

1. **Simply supported beam** ($r = 3, c = 0$): pinned at one end and supported by a roller at the other. The moment is zero at both ends unless an external couple acts directly at a support.
2. **Cantilever beam** ($r = 3, c = 0$): fixed (built-in) at one end and free at the other. All three reaction components ($A_x, A_y, M_A$) act at the wall, while $V = 0$ and $M = 0$ at the free tip (unless a tip load or tip couple is applied).
3. **Overhanging beam** ($r = 3, c = 0$): a pin-and-roller beam where one or both ends extend past the supports. Overhangs introduce negative (hogging) moment over the supports, which can cut the peak bending moment in the interior span by more than 80%.
4. **Compound (Gerber) beam** ($r = 3 + c$, with $c \ge 1$): two or more beam segments linked by internal hinges. Each hinge enforces $M = 0$ at that cross-section and provides the extra equation needed to solve the reactions by statics alone.

![[sfd-01-beam-types-determinacy-signs.webp|540]]
*Figure 1. Left: the four statically determinate beam classes ($r = 3 + c$). Right: differential beam element showing positive internal shear $V$, positive internal moment $M$, and the reconciliation between upward-positive and downward-positive load conventions.*

> [!info] Sign-convention bridge across textbooks
> Positive internal shear $V$ pushes the left segment upward and the right segment downward (clockwise rotation of the element). Positive internal bending moment $M$ compresses the top fibers and stretches the bottom fibers (sagging, smile-shaped curvature). This convention is universal across every ME board reference.
>
> Textbooks differ only in the sign assigned to the distributed load function $w(x)$:
> - **Upward-positive $w(x)$** *(Hibbeler Statics §7.3, pp. 370-372; [[Internal Forces, Beams, and Cables]])*: $dV/dx = +w(x)$. A downward gravity load of intensity $w_0$ is written $w(x) = -w_0$, so $dV/dx = -w_0$.
> - **Downward-positive $w(x)$** *(Hibbeler Mechanics of Materials Ch. 6; Pytel Statics Ch. 4; [[Bending]])*: $dV/dx = -w(x)$. The same downward gravity load of intensity $w_0$ is written $w(x) = +w_0$, so $dV/dx = -w_0$.
>
> Both conventions produce the exact same shear slope ($-w_0$), the exact same SFD, and the exact same BMD. In this pack we treat $w_0 > 0$ as a downward gravity intensity and write $dV/dx = -w_0$ and $dM/dx = V(x)$.

> [!tip] Quick fact
> Always verify beam closure at the right end of your diagrams. If the right end is a pin, roller, or free end with no applied couple, $M(L)$ must land on $0$. A non-zero residual at $x = L$ immediately flags an arithmetic error in either your support reactions or one of your shear areas.

> [!example] Worked Example 1: Simply supported beam with uniform load and point load *(DAY 19 Lec #14 / TH #5, #72)*
> A simply supported beam of span $L = 5\text{ m}$ carries a uniform downward load $w = 300\text{ N/m}$ over its entire length and a downward concentrated load $P = 100\text{ N}$ located $2\text{ m}$ from the left support $A$. Determine the support reactions, the shear just left and just right of the point load, the location of zero shear, and the maximum bending moment.
>
> **Step 1: Support reactions.**
> Total distributed load is $W = (300\text{ N/m})(5\text{ m}) = 1500\text{ N}$ acting at $x = 2.5\text{ m}$. Sum moments about $A$ (CCW positive):
> $$\sum M_A = 0: \quad R_B(5\text{ m}) - (1500\text{ N})(2.5\text{ m}) - (100\text{ N})(2\text{ m}) = 0$$
> $$5 R_B = 3750 + 200 = 3950\text{ N}\cdot\text{m} \implies R_B = 790\text{ N}$$
> Sum vertical forces:
> $$R_A = 1500\text{ N} + 100\text{ N} - 790\text{ N} = 810\text{ N}$$
>
> **Step 2: Shear force values and zero-shear location.**
> Starting from $V(0^-) = 0$, the reaction $R_A$ jumps shear upward to $V(0^+) = +810\text{ N}$. Across $[0, 2\text{ m}]$, the uniform load drops shear at a constant slope of $-300\text{ N/m}$:
> $$V(2^-) = 810\text{ N} - (300\text{ N/m})(2\text{ m}) = +210\text{ N}$$
> Passing the $100\text{ N}$ downward load drops shear by $100\text{ N}$:
> $$V(2^+) = 210\text{ N} - 100\text{ N} = +110\text{ N}$$
> Because $V(2^+) > 0$ and $V(5^-) = 110\text{ N} - (300\text{ N/m})(3\text{ m}) = -790\text{ N} = -R_B$, the shear crosses zero to the right of $x = 2\text{ m}$. Let $d$ be the distance past $x = 2\text{ m}$ where $V = 0$:
> $$110\text{ N} - (300\text{ N/m}) d = 0 \implies d = \frac{110}{300} = 0.3667\text{ m}$$
> $$x_0 = 2\text{ m} + 0.3667\text{ m} = 2.3667\text{ m}$$
>
> **Step 3: Bending moment via shear areas and closure check.**
> At $x = 2\text{ m}$, the trapezoidal area of the SFD on $[0, 2\text{ m}]$ gives:
> $$M(2) = \frac{810\text{ N} + 210\text{ N}}{2}(2\text{ m}) = 1020.0\text{ N}\cdot\text{m}$$
> Adding the positive triangle from $x = 2\text{ m}$ to $x_0 = 2.3667\text{ m}$ gives the maximum moment:
> $$M_{\max} = M(2.3667) = 1020.0\text{ N}\cdot\text{m} + \frac{1}{2}(110\text{ N})(0.3667\text{ m}) = 1040.17\text{ N}\cdot\text{m}$$
> Checking closure with the negative triangle on $[2.3667\text{ m}, 5\text{ m}]$ (base $5 - 2.3667 = 2.6333\text{ m}$):
> $$M(5) = 1040.17\text{ N}\cdot\text{m} - \frac{1}{2}(790\text{ N})(2.6333\text{ m}) = 1040.17 - 1040.17 = 0\text{ N}\cdot\text{m}$$
>
> > [!success] Answer
> > $R_A = 810\text{ N}$, $R_B = 790\text{ N}$; $V(2^-) = +210\text{ N}$, $V(2^+) = +110\text{ N}$; zero shear at $x_0 = 2.37\text{ m}$; $M_{\max} = 1040.17\text{ N}\cdot\text{m}$.

## 2. Differential relations and Macaulay singularity functions

Vertical and rotational equilibrium of an infinitesimal beam slice of width $dx$ under a downward distributed load $w_0(x)$ yield the two governing differential relations *(Hibbeler Statics §7.3, pp. 370-372; Hibbeler Mech. of Materials §6.2)*:

$$\frac{dV}{dx} = -w_0(x), \qquad \frac{dM}{dx} = V(x)$$

Integrating both equations between any two points $x_1$ and $x_2$ that contain no concentrated forces or couples gives the **area relations**:

$$\Delta V = V_2 - V_1 = -\int_{x_1}^{x_2} w_0(x)\,dx, \qquad \Delta M = M_2 - M_1 = \int_{x_1}^{x_2} V(x)\,dx$$

At any point $x = a$ where a concentrated force $F$ or concentrated external couple $M_0$ acts, the diagrams experience a vertical jump (discontinuity). Taking equilibrium of an infinitesimal slice straddling $x = a$ yields the **jump rules**:

- **Upward point force** $F_{\uparrow}$ (such as a support reaction $R$): $\Delta V = +F$ (SFD jumps upward; BMD has a kink whose slope increases by $+F$).
- **Downward point force** $P_{\downarrow}$: $\Delta V = -P$ (SFD jumps downward; BMD has a kink whose slope decreases by $P$).
- **Clockwise (CW) external couple** $M_0$: $\Delta V = 0$, $\Delta M = +M_0$ (SFD is unaffected; BMD jumps **upward**).
- **Counterclockwise (CCW) external couple** $M_0$: $\Delta V = 0$, $\Delta M = -M_0$ (SFD is unaffected; BMD jumps **downward**).

Notice the physical reason for the couple-jump sign: on a free-body cut immediately to the right of a CW external couple $M_0$, the internal moment $M(a^+)$ must turn CCW to balance $M_0$, and CCW on a right-hand cut face is positive bending moment.

Each integration raises the polynomial degree by one across any unloaded or continuously loaded segment:

| Loading on segment | Load degree | Shear diagram $V(x)$ | Moment diagram $M(x)$ |
| :--- | :--- | :--- | :--- |
| Unloaded ($w_0 = 0$) | None | Constant (degree 0, horizontal line) | Linear (degree 1, inclined line) |
| Uniformly distributed ($w_0 = \text{const}$) | 0 | Linear (degree 1, slope $-w_0$) | Parabolic (degree 2, concave down) |
| Linearly varying / triangular ($w_0 = kx$) | 1 | Parabolic (degree 2) | Cubic (degree 3) |
| Parabolic load ($w_0 = kx^2$) | 2 | Cubic (degree 3) | Quartic (degree 4) |

When a beam carries several loads at different stations, writing separate equilibrium equations for every segment becomes tedious and error-prone, especially when you later integrate $M(x)$ twice to compute slope and deflection in [[Deflection of Beams]]. **Macaulay singularity functions** solve this by packing the entire beam into one continuous algebraic expression using pointed brackets $\langle x - a \rangle^n$ *(Hibbeler Mech. of Materials §12.3)*:

$$\langle x - a \rangle^n = \begin{cases} 0 & \text{if } x < a \\ (x - a)^n & \text{if } x \ge a \end{cases} \qquad (n \ge 0)$$

For negative exponents ($n = -1$ for a point load, $n = -2$ for a concentrated couple), the bracket behaves as a Dirac delta impulse or doublet and integrates directly by two simple rules:

$$\int \langle x - a \rangle^n\,dx = \frac{\langle x - a \rangle^{n+1}}{n+1} \quad (n \ge 0), \qquad \int \langle x - a \rangle^n\,dx = \langle x - a \rangle^{n+1} \quad (n < 0)$$

Under the downward-positive load convention, write the loading function $w(x)$ from left to right (including left-end reactions at $x = 0$, and terminating any partial distributed load that ends at $x = b$ by adding an equal and opposite distributed load starting at $x = b$):

- Upward point force $R$ at $x = a$: $-R\langle x - a \rangle^{-1}$ in $w(x) \implies +R\langle x - a \rangle^0$ in $V(x) \implies +R\langle x - a \rangle^1$ in $M(x)$.
- Downward point force $P$ at $x = a$: $+P\langle x - a \rangle^{-1}$ in $w(x) \implies -P\langle x - a \rangle^0$ in $V(x) \implies -P\langle x - a \rangle^1$ in $M(x)$.
- CW external couple $M_0$ at $x = a$: $+M_0\langle x - a \rangle^0$ directly in $M(x)$ (zero contribution to $V(x)$).
- Downward UDL $w_0$ starting at $x = a$: $+w_0\langle x - a \rangle^0$ in $w(x) \implies -w_0\langle x - a \rangle^1$ in $V(x) \implies -\frac{1}{2}w_0\langle x - a \rangle^2$ in $M(x)$.

![[sfd-02-macaulay-beam-sfd-bmd.webp|540]]
*Figure 2. Shear and bending moment diagrams for Worked Example 2, showing a downward shear jump at the point load ($x = 2\text{ m}$), an upward $+30\text{ kN}\cdot\text{m}$ moment jump at the CW couple ($x = 4\text{ m}$), and the parabolic maximum at $x = 4.125\text{ m}$.*

> [!tip] Quick fact
> When an external couple acts on a beam, check both $M(a^-)$ and $M(a^+)$ as candidates for $M_{\max}$. A moment jump can produce the absolute maximum bending moment at a section where $V \neq 0$, or push the adjacent zero-shear peak slightly higher, as happens in Worked Example 2.

> [!example] Worked Example 2: Combined point load, CW couple, and partial UDL via Macaulay functions
> A simply supported beam of span $L = 8\text{ m}$ (pin at $A$, $x = 0$; roller at $B$, $x = 8\text{ m}$) carries a downward point load $P = 20\text{ kN}$ at $x = 2\text{ m}$, a clockwise external couple $M_0 = 30\text{ kN}\cdot\text{m}$ at $x = 4\text{ m}$, and a downward uniform load $w = 10\text{ kN/m}$ from $x = 4\text{ m}$ to $x = 8\text{ m}$. Write the single Macaulay equations for $V(x)$ and $M(x)$, locate $M_{\max}$, and verify closure at $B$.
>
> **Step 1: Support reactions.**
> The partial UDL has resultant $W = (10\text{ kN/m})(4\text{ m}) = 40\text{ kN}$ at $x = 6\text{ m}$. Sum moments about $A$ (CCW positive; note the CW couple $M_0$ enters as $-30\text{ kN}\cdot\text{m}$):
> $$\sum M_A = 0: \quad R_B(8\text{ m}) - (20\text{ kN})(2\text{ m}) - 30\text{ kN}\cdot\text{m} - (40\text{ kN})(6\text{ m}) = 0$$
> $$8 R_B = 40 + 30 + 240 = 310\text{ kN}\cdot\text{m} \implies R_B = 38.75\text{ kN}$$
> $$R_A = 20\text{ kN} + 40\text{ kN} - 38.75\text{ kN} = 21.25\text{ kN}$$
>
> **Step 2: Single-expression Macaulay shear and moment functions.**
> Reading left to right for $0 < x < 8\text{ m}$ (the UDL runs to the right end, so no cancelling UDL term is needed):
> $$V(x) = 21.25\langle x \rangle^0 - 20\langle x - 2 \rangle^0 - 10\langle x - 4 \rangle^1 \quad (\text{kN})$$
> Integrating term by term and adding the $+30\langle x - 4 \rangle^0$ jump for the CW couple at $x = 4\text{ m}$:
> $$M(x) = 21.25\langle x \rangle^1 - 20\langle x - 2 \rangle^1 + 30\langle x - 4 \rangle^0 - 5\langle x - 4 \rangle^2 \quad (\text{kN}\cdot\text{m})$$
>
> **Step 3: Critical stations, zero shear, and maximum moment.**
> Evaluate $V(x)$ at each transition:
> - $V(0^+) = +21.25\text{ kN}$ (constant on $0 < x < 2\text{ m}$)
> - $V(2^+) = 21.25 - 20 = +1.25\text{ kN}$ (constant on $2 < x < 4\text{ m}$)
> - For $x > 4\text{ m}$, $V(x) = 1.25 - 10(x - 4)$. Setting $V(x_0) = 0$:
> $$1.25 - 10(x_0 - 4) = 0 \implies x_0 = 4 + 0.125 = 4.125\text{ m}$$
> - At the right support: $V(8^-) = 1.25 - 10(4) = -38.75\text{ kN} = -R_B$ (exact shear closure).
>
> Evaluate $M(x)$ at every kink, jump, and zero-shear station:
> - $M(2) = 21.25(2) = 42.50\text{ kN}\cdot\text{m}$
> - $M(4^-) = 21.25(4) - 20(2) = 45.00\text{ kN}\cdot\text{m}$
> - $M(4^+) = 45.00 + 30 = 75.00\text{ kN}\cdot\text{m}$
> - $M(4.125) = 21.25(4.125) - 20(2.125) + 30 - 5(0.125)^2 = 87.656 - 42.500 + 30 - 0.078 = 75.08\text{ kN}\cdot\text{m}$
> - Closure check at $x = 8\text{ m}$:
> $$M(8) = 21.25(8) - 20(6) + 30 - 5(4)^2 = 170 - 120 + 30 - 80 = 0\text{ kN}\cdot\text{m}$$
>
> > [!success] Answer
> > $R_A = 21.25\text{ kN}$, $R_B = 38.75\text{ kN}$; $V = 0$ at $x_0 = 4.125\text{ m}$; $M(4^-) = 45.00\text{ kN}\cdot\text{m}$, $M(4^+) = 75.00\text{ kN}\cdot\text{m}$, and $M_{\max} = 75.08\text{ kN}\cdot\text{m}$ at $x = 4.125\text{ m}$.

## 3. Concavity and non-uniform distributed loads

Students frequently get the peak values of $M$ right yet draw the curved segments with the wrong curvature. Because $dM/dx = V(x)$ and $d^2M/dx^2 = dV/dx = -w_0(x)$, the sign of the distributed load controls concavity directly:

- **Downward distributed load ($w_0 > 0$):** $d^2M/dx^2 = -w_0 < 0$, so the BMD is **concave downward** (holds water upside down, like an arch) everywhere under the load, whether $M$ is rising ($V > 0$) or falling ($V < 0$).
- **Upward distributed load ($w_0 < 0$, e.g., soil bearing pressure under a footing):** $d^2M/dx^2 > 0$, so the BMD is **concave upward** (holds water like a bowl) everywhere under the load.

The same logic works by reading $|V|$ directly from the SFD: if $|V|$ decreases moving left to right, the BMD flattens out; if $|V|$ increases, the BMD steepens. Panel A of Figure 3 collects all four combinations.

When a beam carries a triangular or trapezoidal distributed load, the SFD is a parabola rather than a straight line. You can still integrate the SFD graphically without setting up calculus every time by using the **spandrel area formula** for a curve $y = kx^n$ whose vertex (zero slope, $dy/dx = 0$) lies at one end of the interval of width $b$ and height $h$:

$$A_{\text{spandrel}} = \frac{bh}{n + 1}, \qquad A_{\text{complement}} = \frac{n}{n + 1}bh$$

For a quadratic shear curve ($n = 2$), the spandrel under the curve has area $\frac{1}{3}bh$ and the complement (parabolic segment with vertex at the top) has area $\frac{2}{3}bh$. **Be careful:** these shortcut fractions apply *only* when the zero-slope vertex ($dV/dx = 0$, which means $w_0 = 0$) sits at one boundary of the panel. Under a trapezoidal load where $w_0(0) \neq 0$, the parabola's vertex does not sit at $x = 0$; split the shear curve into a linear part plus a pure quadratic spandrel (whose vertex *is* at $x = 0$), or integrate $V(x)$ directly.

![[sfd-03-concavity-and-spandrel-areas.webp|540]]
*Figure 3. Panel A: the four slope-and-concavity cases linking $V(x)$ to $M(x)$. Panel B: parabolic spandrel ($bh/3$) and parabolic segment ($2bh/3$) area rules when the vertex lies on a boundary. Panel C: load, parabolic SFD, and cubic BMD for Worked Example 3.*

> [!tip] Quick fact
> For a simple span of length $L$ under a triangular load rising from $0$ at $A$ to $w_0$ at $B$, the resultant is $W = w_0 L / 2$ at $x = 2L/3$; this gives $R_A = w_0 L / 6$ and $R_B = w_0 L / 3$. Zero shear occurs at $x_0 = L / \sqrt{3} \approx 0.5774 L$, and because $w(0) = 0$, the vertex sits at $x = 0$, so $M_{\max} = \frac{2}{3} R_A x_0 = \frac{w_0 L^2}{9\sqrt{3}} \approx 0.06415\,w_0 L^2$ *(Hibbeler Statics §7.3, Ex. 7.12; DAY 19 TH #43)*.

> [!example] Worked Example 3: Simply supported beam with trapezoidal load
> A simply supported beam of span $L = 6\text{ m}$ carries a downward trapezoidal load increasing linearly from $w_1 = 6\text{ kN/m}$ at $A$ ($x = 0$) to $w_2 = 18\text{ kN/m}$ at $B$ ($x = 6\text{ m}$). Find the support reactions, the shear and moment equations, the location of zero shear, and $M_{\max}$, then confirm $M_{\max}$ using the spandrel-area decomposition.
>
> **Step 1: Support reactions (split into rectangle + triangle).**
> - Rectangular part ($6\text{ kN/m}$ over $6\text{ m}$): $W_1 = (6\text{ kN/m})(6\text{ m}) = 36\text{ kN}$ at $x = 3\text{ m}$.
> - Triangular part (peak $18 - 6 = 12\text{ kN/m}$ over $6\text{ m}$): $W_2 = \frac{1}{2}(12\text{ kN/m})(6\text{ m}) = 36\text{ kN}$ at $x = \frac{2}{3}(6\text{ m}) = 4\text{ m}$.
> Sum moments about $A$:
> $$\sum M_A = 0: \quad R_B(6\text{ m}) - (36\text{ kN})(3\text{ m}) - (36\text{ kN})(4\text{ m}) = 0$$
> $$6 R_B = 108 + 144 = 252\text{ kN}\cdot\text{m} \implies R_B = 42\text{ kN}$$
> $$R_A = 36\text{ kN} + 36\text{ kN} - 42\text{ kN} = 30\text{ kN}$$
>
> **Step 2: Load, shear, and moment functions.**
> The downward intensity is $w_0(x) = 6 + \frac{18 - 6}{6}x = 6 + 2x\text{ kN/m}$. Integrate with $V(0^+) = +30\text{ kN}$ and $M(0) = 0$:
> $$V(x) = 30 - \int_0^x (6 + 2u)\,du = 30 - 6x - x^2 \quad (\text{kN})$$
> $$M(x) = \int_0^x (30 - 6u - u^2)\,du = 30x - 3x^2 - \frac{x^3}{3} \quad (\text{kN}\cdot\text{m})$$
> Closure check at $x = 6\text{ m}$: $V(6^-) = 30 - 36 - 36 = -42\text{ kN} = -R_B$, and $M(6) = 180 - 108 - 72 = 0\text{ kN}\cdot\text{m}$.
>
> **Step 3: Zero shear and maximum moment.**
> Set $V(x_0) = 0$:
> $$x_0^2 + 6x_0 - 30 = 0 \implies x_0 = \frac{-6 + \sqrt{36 + 120}}{2} = \frac{-6 + \sqrt{156}}{2} = 3.2450\text{ m}$$
> Substitute $x_0 = 3.2450\text{ m}$ into $M(x)$:
> $$M_{\max} = 30(3.2450) - 3(3.2450)^2 - \frac{(3.2450)^3}{3} = 97.350 - 31.590 - 11.391 = 54.37\text{ kN}\cdot\text{m}$$
>
> **Step 4: Spandrel-area verification.**
> Split $V(x) = (30 - 6x) - x^2$ on $[0, 3.2450\text{ m}]$. The linear part drops from $30\text{ kN}$ to $30 - 6(3.2450) = 10.530\text{ kN}$ with trapezoid area $A_{\text{lin}} = \frac{30 + 10.530}{2}(3.2450) = 65.759\text{ kN}\cdot\text{m}$. The subtracted curve $y = x^2$ has its vertex at $x = 0$ and height $h = (3.2450)^2 = 10.530\text{ kN}$, so its spandrel area is $A_{\text{spandrel}} = \frac{1}{3}(3.2450)(10.530) = 11.391\text{ kN}\cdot\text{m}$. Subtracting gives $M_{\max} = 65.759 - 11.391 = 54.37\text{ kN}\cdot\text{m}$, which matches the direct integration.
>
> > [!success] Answer
> > $R_A = 30\text{ kN}$, $R_B = 42\text{ kN}$; $V(x) = 30 - 6x - x^2\text{ kN}$; $x_0 = 3.245\text{ m}$; $M_{\max} = 54.37\text{ kN}\cdot\text{m}$.

## 4. Overhanging beams and optimal support placement

Extending a beam past one or both supports creates a cantilever tail whose downward load generates a **negative (hogging)** bending moment over the support. That negative moment pulls the interior-span moment diagram downward, reducing the positive sagging peak between supports and introducing a **point of inflection** (also called a **point of contraflexure**), where $M(x) = 0$ and the beam curvature reverses from sagging to hogging.

Locating both $M_{\max}^+$ and $M_{\max}^-$ and the inflection point $x_{\text{inf}}$ matters directly in [[Bending]]:
- In a symmetric steel I-beam, the governing design moment is simply $\max(|M_{\max}^+|, |M_{\max}^-|)$.
- In an asymmetric cross-section (such as a T-beam or cast-iron channel) or a reinforced concrete beam, tension switches from the bottom fibers (sagging) to the top fibers (hogging) at the inflection point, so both peaks must be checked separately.

For a uniform load $w$ over a beam of total length $L$ supported symmetrically with two equal overhangs of length $a$ (interior span $L - 2a$), each support carries $R = wL/2$. The negative moment over each support and the positive moment at midspan are:

$$M_{\text{sup}} = -\frac{w a^2}{2}, \qquad M_{\text{mid}} = \frac{wL}{2}\left(\frac{L}{2} - a\right) - \frac{w}{2}\left(\frac{L}{2}\right)^2 = \frac{wL^2}{8} - \frac{wLa}{2}$$

To minimize the absolute maximum bending moment in a symmetric cross-section, move the supports inward until the hogging peak over the supports equals the sagging peak at midspan, $|M_{\text{sup}}| = M_{\text{mid}}$:

$$\frac{w a^2}{2} = \frac{w L^2}{8} - \frac{w L a}{2} \implies 4\left(\frac{a}{L}\right)^2 + 4\left(\frac{a}{L}\right) - 1 = 0$$

Taking the positive root gives the classic optimal overhang ratio *(Pytel Statics; Hibbeler Statics Ch. 7 problems)*:

$$\frac{a}{L} = \frac{\sqrt{2} - 1}{2} \approx 0.2071, \qquad |M_{\text{opt}}| = \frac{w a^2}{2} \approx 0.02145\,wL^2$$

Compared with a simple span supported at its ends ($M_{\max} = wL^2/8 = 0.125\,wL^2$), moving the supports inward to $0.2071L$ from each end cuts the peak bending moment by **82.84%** (a factor of nearly 6). That is why bridge girders, pipe racks, and timber joists are frequently cantilevered past their piers.

![[sfd-04-overhang-and-optimal-supports.webp|540]]
*Figure 4. Left (Panel A): SFD and BMD for Worked Example 4, with the positive peak, the inflection point at $x = 5.75\text{ m}$, and the governing negative moment at support $B$. Right (Panel B): SFD and BMD for Worked Example 5, where supports at $a = 0.2071L$ cut the peak moment by 82.8%.*

> [!tip] Quick fact
> For a uniformly loaded overhang between a pin at $x = 0$ and a roller at $x = L_1$, the interior-span moment parabola starts at $M(0) = 0$ and peaks at $x_0 = R_A / w$. By parabola symmetry about its vertex $x_0$, the inflection point where $M$ returns to zero is always $x_{\text{inf}} = 2x_0 = 2R_A / w$ (provided $2x_0 < L_1$).

> [!example] Worked Example 4: Single-overhang beam with uniform load and tip load
> A beam $ABC$ has a pin at $A$ ($x = 0$), a roller at $B$ ($x = 8\text{ m}$), and a free overhang $BC$ extending to $C$ ($x = 11\text{ m}$). It carries a downward uniform load $w = 12\text{ kN/m}$ over the entire $11\text{ m}$ length and a downward point load $P = 18\text{ kN}$ at the free tip $C$. Find the reactions, the maximum positive and negative moments, and the inflection point.
>
> **Step 1: Support reactions.**
> Total UDL is $W = (12\text{ kN/m})(11\text{ m}) = 132\text{ kN}$ at $x = 5.5\text{ m}$. Sum moments about $A$:
> $$\sum M_A = 0: \quad R_B(8\text{ m}) - (132\text{ kN})(5.5\text{ m}) - (18\text{ kN})(11\text{ m}) = 0$$
> $$8 R_B = 726 + 198 = 924\text{ kN}\cdot\text{m} \implies R_B = 115.5\text{ kN}$$
> $$R_A = 132\text{ kN} + 18\text{ kN} - 115.5\text{ kN} = 34.5\text{ kN}$$
>
> **Step 2: SFD key values and zero-shear station.**
> - $V(0^+) = +34.5\text{ kN}$
> - Zero shear on $AB$: $x_0 = \frac{34.5\text{ kN}}{12\text{ kN/m}} = 2.875\text{ m}$
> - $V(8^-) = 34.5 - 12(8) = -61.5\text{ kN}$
> - $V(8^+) = -61.5 + 115.5 = +54.0\text{ kN}$
> - $V(11^-) = 54.0 - 12(3) = +18.0\text{ kN}$, which drops to $0$ at the $18\text{ kN}$ tip load.
>
> **Step 3: BMD peaks, inflection point, and closure.**
> - Maximum positive moment at $x_0 = 2.875\text{ m}$:
> $$M_{\max}^+ = \frac{1}{2}(34.5\text{ kN})(2.875\text{ m}) = +49.59\text{ kN}\cdot\text{m}$$
> - Moment over support $B$ (subtracting the negative triangle on $[2.875, 8]$ of base $5.125\text{ m}$):
> $$M_B = 49.59375 - \frac{1}{2}(61.5\text{ kN})(5.125\text{ m}) = 49.59375 - 157.59375 = -108.0\text{ kN}\cdot\text{m}$$
> - Quick check of $M_B$ from the overhang $BC$ alone:
> $$M_B = -(18\text{ kN})(3\text{ m}) - \frac{(12\text{ kN/m})(3\text{ m})^2}{2} = -54 - 54 = -108.0\text{ kN}\cdot\text{m}$$
> - Closure at $C$: adding the overhang shear trapezoid $\frac{54.0 + 18.0}{2}(3\text{ m}) = +108.0\text{ kN}\cdot\text{m}$ brings $M(11) = -108.0 + 108.0 = 0$.
> - Inflection point on $AB$: set $M(x) = 34.5x - 6x^2 = 0$ for $x > 0$:
> $$x_{\text{inf}} = \frac{34.5}{6} = 5.75\text{ m} \quad (= 2x_0)$$
>
> > [!success] Answer
> > $R_A = 34.5\text{ kN}$, $R_B = 115.5\text{ kN}$; $M_{\max}^+ = +49.59\text{ kN}\cdot\text{m}$ at $x = 2.875\text{ m}$; governing $M_{\max}^- = -108.0\text{ kN}\cdot\text{m}$ at $B$; inflection point at $x = 5.75\text{ m}$.

> [!example] Worked Example 5: Optimal symmetric support placement for a $10\text{ m}$ beam
> A $10\text{ m}$ beam carries a uniform downward load $w = 12\text{ kN/m}$ over its entire length. Determine the overhang length $a$ at each end that minimizes the absolute maximum bending moment, compute the resulting peak moment and inflection points, and compare with a simple span of the same length.
>
> **Step 1: Optimal overhang and support spacing.**
> Using the balanced-moment ratio $a/L = (\sqrt{2} - 1)/2$:
> $$a = \frac{\sqrt{2} - 1}{2}(10\text{ m}) = 0.207107(10\text{ m}) = 2.071\text{ m}$$
> The interior span between supports is $L - 2a = 10 - 2(2.071) = 5.858\text{ m}$. Each support carries $R = wL/2 = (12)(10)/2 = 60.0\text{ kN}$.
>
> **Step 2: Balanced peak moments and comparison.**
> Over each support:
> $$M_{\text{sup}} = -\frac{(12\text{ kN/m})(2.07107\text{ m})^2}{2} = -25.74\text{ kN}\cdot\text{m}$$
> At midspan ($x = 5\text{ m}$):
> $$M_{\text{mid}} = \frac{(12)(10)^2}{8} - \frac{(12)(10)(2.07107)}{2} = 150.0 - 124.264 = +25.74\text{ kN}\cdot\text{m}$$
> A simple span with supports at $x = 0$ and $x = 10\text{ m}$ would experience $M_{\text{simple}} = wL^2/8 = 150.0\text{ kN}\cdot\text{m}$. Moving the supports inward cuts the peak moment by:
> $$\frac{150.0 - 25.736}{150.0} \times 100\% = 82.84\%$$
>
> **Step 3: Inflection points.**
> On the interior span ($a \le x \le L - a$), $M(x) = -\frac{w}{2}x^2 + R(x - a) = -6x^2 + 60x - 124.264 = 0$. Solving $x^2 - 10x + 20.7107 = 0$:
> $$x_{\text{inf}} = \frac{10 \pm \sqrt{100 - 82.8427}}{2} = 5 \pm 2.071\text{ m} \implies x_{\text{inf}} = 2.929\text{ m}\text{ and }7.071\text{ m}$$
>
> > [!success] Answer
> > Optimal overhang $a = 2.071\text{ m}$ (interior span $5.858\text{ m}$); $|M_{\max}| = 25.74\text{ kN}\cdot\text{m}$ (an $82.84\%$ reduction from $150.0\text{ kN}\cdot\text{m}$); inflection points at $x = 2.929\text{ m}$ and $7.071\text{ m}$.

## 5. Compound (Gerber) beams and offset-bracket loads

Two geometric variations frequently appear in exam problems because they test whether you understand internal equilibrium rather than memorized simple-span formulas: **compound beams with internal hinges** and **beams loaded through rigid offset brackets**.

### Compound (Gerber) beams
A compound beam joins two or more segments with internal pins (hinges). Because an internal pin transmits shear $B_y$ and axial force $B_x$ but zero bending moment ($M_B = 0$), you can separate the beam at every hinge into determinate sub-beams *(Hibbeler Statics §6.6, §7.2)*.

Always follow the **load-path order** when disassembling:
1. Identify the **carried (supported) span** that has enough support conditions on its own once separated at the hinge (for example, a hinge-roller span $BC$, which behaves like a simply supported beam).
2. Solve the carried span first to find its external reaction and the hinge shear $B_y$.
3. Apply $B_y$ in the **opposite direction** onto the tip of the **carrying (cantilever) span** $AB$ and solve for the remaining reactions.
4. Draw one continuous SFD and BMD across the entire beam. Verify that the BMD crosses zero cleanly at the internal hinge ($M_B = 0$), while $V$ stays continuous through the hinge (unless an external load sits directly on the pin).

### Offset-bracket loads
When a force $F$ acts on a rigid bracket welded or bolted to a beam at an eccentricity $h$ from the beam's centroidal axis, replace it by an **equivalent force-couple system** acting at the attachment point $C$ on the beam centerline *(Hibbeler Statics §4.7)*:
- A parallel force $F$ acting along or transverse to the beam centerline (creating an axial force diagram $N(x)$ if horizontal, or a shear jump if vertical).
- A concentrated couple $M_0 = F \cdot h$ whose direction (CW or CCW) matches the moment of $F$ about point $C$.

That concentrated couple causes a vertical jump $\Delta M = \pm M_0$ in the BMD right at the bracket attachment point, even when no transverse load is applied at $C$.

![[sfd-05-compound-gerber-and-bracket.webp|540]]
*Figure 5. Left (Panel A): compound Gerber beam of Worked Example 6 with continuous shear across hinge $B$ and $M_B = 0$. Right (Panel B): offset-bracket beam of Worked Example 7 with its axial force diagram $N(x)$, constant shear $V(x)$, and $-12\text{ kN}\cdot\text{m}$ CCW moment jump at $x = 2\text{ m}$.*

> [!tip] Quick fact
> At an internal hinge with no external point load sitting directly on the pin, the bending moment is zero ($M = 0$), **not** the shear. In Worked Example 6, the shear right through hinge $B$ is $+36\text{ kN}$ while $M_B = 0$.

> [!example] Worked Example 6: Compound (Gerber) beam with fixed support, internal hinge, and roller
> A compound beam $ABC$ is fixed at $A$ ($x = 0$), has an internal hinge at $B$ ($x = 4\text{ m}$), and rests on a roller at $C$ ($x = 10\text{ m}$). A downward uniform load $w = 8\text{ kN/m}$ acts along the entire $10\text{ m}$ beam, and a downward point load $P = 24\text{ kN}$ acts at $x = 7\text{ m}$ (midpoint of $BC$). Determine all support reactions, the hinge shear, and the key values of the SFD and BMD.
>
> **Step 1: Determinacy check and separation at hinge $B$.**
> Fixed wall at $A$ gives 3 reactions ($A_x, A_y, M_A$) and roller at $C$ gives 1 reaction ($C_y$), so $r = 4$. One internal hinge gives $c = 1$, so $r = 3 + c = 4$. Segment $BC$ ($6\text{ m}$ long) is the carried span.
>
> **Step 2: Solve carried span $BC$ ($x = 4$ to $10\text{ m}$).**
> Loads on $BC$ are symmetric about $x = 7\text{ m}$: UDL resultant $W_{BC} = (8\text{ kN/m})(6\text{ m}) = 48\text{ kN}$ and $P = 24\text{ kN}$, total $72\text{ kN}$. By symmetry (or $\sum M_B = 0$):
> $$B_y = C_y = \frac{48\text{ kN} + 24\text{ kN}}{2} = 36\text{ kN} \quad (\text{upward on } BC)$$
>
> **Step 3: Transfer hinge shear to carrying cantilever $AB$ ($x = 0$ to $4\text{ m}$).**
> Segment $BC$ pushes **downward** on the tip of $AB$ with $B_y = 36\text{ kN}$. The UDL on $AB$ has resultant $W_{AB} = (8\text{ kN/m})(4\text{ m}) = 32\text{ kN}$ at $x = 2\text{ m}$. Equilibrium of $AB$:
> $$A_y = 32\text{ kN} + 36\text{ kN} = 68\text{ kN} \quad (\text{upward})$$
> $$\sum M_A = 0: \quad M_A^{\text{wall}} - (32\text{ kN})(2\text{ m}) - (36\text{ kN})(4\text{ m}) = 0 \implies M_A^{\text{wall}} = 64 + 144 = 208\text{ kN}\cdot\text{m}\text{ (CCW)}$$
> A CCW wall reaction at the left end produces **negative** internal bending moment: $M(0^+) = -208\text{ kN}\cdot\text{m}$.
>
> **Step 4: SFD and BMD key stations.**
> - $V(0^+) = +68\text{ kN}$, sloping at $-8\text{ kN/m}$: $V(4) = 68 - 8(4) = +36\text{ kN}$ (continuous across hinge $B$), $V(7^-) = 68 - 8(7) = +12\text{ kN}$.
> - Passing $P = 24\text{ kN}$ at $x = 7\text{ m}$: $V(7^+) = 12 - 24 = -12\text{ kN}$; $V(10^-) = -12 - 8(3) = -36\text{ kN} = -C_y$.
> - Moment at hinge $B$ (trapezoid on $[0, 4\text{ m}]$):
> $$M(4) = -208 + \frac{68 + 36}{2}(4) = -208 + 208 = 0\text{ kN}\cdot\text{m} \quad (\text{exact hinge check})$$
> - Maximum positive moment at $x = 7\text{ m}$ (where $V$ jumps through zero):
> $$M(7) = 0 + \frac{36 + 12}{2}(3) = +72.0\text{ kN}\cdot\text{m}$$
> - Closure at $C$: $M(10) = 72.0 - \frac{12 + 36}{2}(3) = 72.0 - 72.0 = 0\text{ kN}\cdot\text{m}$.
>
> > [!success] Answer
> > $A_y = 68\text{ kN}$, $M_A = 208\text{ kN}\cdot\text{m}$ CCW ($M(0^+) = -208\text{ kN}\cdot\text{m}$), $C_y = 36\text{ kN}$, hinge shear $V_B = +36\text{ kN}$; $M_{\max}^- = -208\text{ kN}\cdot\text{m}$ at $A$, $M_B = 0$, $M_{\max}^+ = +72.0\text{ kN}\cdot\text{m}$ at $x = 7\text{ m}$.

> [!example] Worked Example 7: Simply supported beam with an eccentric offset bracket
> A simply supported beam $AB$ of span $L = 6\text{ m}$ (pin at $A$, roller at $B$) has a rigid vertical bracket extending $h = 0.5\text{ m}$ downward from the beam centerline at $C$ ($x = 2\text{ m}$). A horizontal force $F = 24\text{ kN}$ pulls to the right at the tip of the bracket. Construct the axial force, shear, and bending moment values across the beam.
>
> **Step 1: Equivalent centerline load at $C$ ($x = 2\text{ m}$).**
> Moving $F = 24\text{ kN}$ upward by $h = 0.5\text{ m}$ to the beam axis produces:
> - A horizontal force $F_x = 24\text{ kN}$ to the right at $C$.
> - A **counterclockwise (CCW)** couple about $C$ of magnitude $M_0 = Fh = (24\text{ kN})(0.5\text{ m}) = 12.0\text{ kN}\cdot\text{m}$.
>
> **Step 2: Support reactions.**
> Horizontal equilibrium gives $A_x = 24\text{ kN}$ to the left. Sum moments about $A$ (CCW positive):
> $$\sum M_A = 0: \quad R_B(6\text{ m}) + 12.0\text{ kN}\cdot\text{m} = 0 \implies R_B = -2.0\text{ kN}\text{ (downward)}$$
> Vertical equilibrium gives $R_A = +2.0\text{ kN}$ (upward).
>
> **Step 3: AFD, SFD, and BMD.**
> - **Axial force $N(x)$:** Segment $AC$ ($0 < x < 2\text{ m}$) is pulled left at $A$ and right at $C$, so $N_{AC} = +24.0\text{ kN}$ (tension). Segment $CB$ ($2 < x < 6\text{ m}$) carries zero axial force ($N_{CB} = 0$).
> - **Shear $V(x)$:** No vertical load acts between $A$ and $B$, so $V(x) = +2.0\text{ kN}$ is constant over the entire $6\text{ m}$ span.
> - **Moment $M(x)$:** Starting from $M(0) = 0$ with constant slope $+2.0\text{ kN}$:
> $$M(2^-) = (+2.0\text{ kN})(2\text{ m}) = +4.0\text{ kN}\cdot\text{m}$$
> At $x = 2\text{ m}$, the CCW external couple drops the BMD by $12.0\text{ kN}\cdot\text{m}$:
> $$M(2^+) = +4.0 - 12.0 = -8.0\text{ kN}\cdot\text{m}$$
> Continuing at constant slope $+2.0\text{ kN}$ over the remaining $4\text{ m}$ closes cleanly at $B$:
> $$M(6) = -8.0 + (+2.0\text{ kN})(4\text{ m}) = 0\text{ kN}\cdot\text{m}$$
>
> > [!success] Answer
> > $A_x = 24\text{ kN}$ left, $R_A = +2.0\text{ kN}$, $R_B = -2.0\text{ kN}$; $N_{AC} = +24\text{ kN}$ (tension), $N_{CB} = 0$; $V = +2.0\text{ kN}$ constant; $M(2^-) = +4.0\text{ kN}\cdot\text{m}$, $M(2^+) = -8.0\text{ kN}\cdot\text{m}$ (governing $|M_{\max}| = 8.0\text{ kN}\cdot\text{m}$).

## 6. Inverse diagram reconstruction and moving loads

Two exam-favorite topics test mastery of beam diagrams from opposite directions: reading a given SFD backward to reconstruct the beam loading, and finding the absolute maximum moment when a train of wheel loads rolls across a girder.

### How to read an SFD backward
Because $dV/dx = -w_0(x)$ and $\Delta V = F$, every geometric feature of a shear diagram decodes uniquely into an external load *(Hibbeler Statics §7.3)*:
- **Vertical jump up ($+\Delta V$):** upward concentrated force or support reaction of magnitude $\Delta V$.
- **Vertical jump down ($-\Delta V$):** downward concentrated load of magnitude $|\Delta V|$.
- **Horizontal segment (slope $0$):** unloaded region ($w_0 = 0$).
- **Straight inclined segment of slope $-w_0$:** downward uniform load of intensity $w_0 = -(\text{slope})$.
- **Parabolic segment:** linearly varying distributed load whose intensity at any $x$ equals the negative local slope of the SFD.

Note one subtlety: an external concentrated couple leaves **no footprint** on the SFD. Unless the problem states that no external couples act (or gives a companion BMD), an SFD alone determines all vertical forces and distributed loads uniquely.

### Moving wheel loads and Barré's theorem
When a rigid axle group (such as an overhead bridge crane or truck) with wheel loads $P_1, P_2, \dots, P_k$ rolls across a simply supported girder of span $L$, the maximum bending moment under any particular wheel $P_i$ is not necessarily when $P_i$ sits at midspan.

Let $R = \sum P_j$ be the resultant of all wheels currently on the span at distance $e$ from the chosen wheel $P_i$. If wheel $P_i$ is placed at distance $x$ from the left support $A$, the resultant $R$ sits at $x - e$ (assuming $R$ is to the left of $P_i$), so $R_B = R(x - e)/L$. Taking moments to the right of $P_i$ shows that the moment under $P_i$ is a quadratic function of $x$ whose derivative vanishes when:

$$x = \frac{L}{2} + \frac{e}{2}, \qquad x - e = \frac{L}{2} - \frac{e}{2}$$

This is **Barré's theorem** *(Capote & Mandawe Ch. 13; DAY 19 TH #23, #24)*: **the maximum bending moment under a given wheel $P_i$ occurs when the centerline of the beam bisects the distance between that wheel $P_i$ and the resultant $R$ of all loads on the span.**

To find the **absolute maximum bending moment** $M_{\text{abs,max}}$ for a moving load series:
1. Find the resultant $R$ and its distance from each wheel.
2. Test the heaviest wheel nearest to $R$ first using Barré's placement, and confirm that every assumed wheel remains on the span ($0 \le x_j \le L$).
3. If two wheels are close in magnitude and near $R$, check both and take the larger moment. For a two-wheel system ($P_1, P_2$ spaced by $d$, with $P_2 \ge P_1$), the absolute maximum moment always occurs under the heavier wheel $P_2$ unless $P_1$ is so small or $d$ so large that $P_1$ leaves the span (in which case a single wheel $P_2$ at midspan gives $P_2 L / 4$).

For **absolute maximum shear** $V_{\text{abs,max}}$, place the heaviest wheel immediately inside a support (at $x = 0^+$ or $x = L^-$) while keeping as many other wheels on the span as possible, and check both directions of travel.

![[sfd-06-inverse-sfd-and-moving-loads.webp|540]]
*Figure 6. Left (Panel A): inverse SFD reconstruction and derived BMD for Worked Example 8. Right (Panel B): Barré's theorem placement for Worked Example 9, where the beam centerline bisects the $1.2\text{ m}$ gap between $R = 100\text{ kN}$ and $P_2 = 60\text{ kN}$ to produce $M_{\text{abs,max}} = 243.0\text{ kN}\cdot\text{m}$.*

> [!tip] Quick fact
> For two equal moving loads $P$ spaced by $d$ on a simple span $L$, Barré's theorem places one wheel at $d/4$ from midspan and yields $M_{\text{abs,max}} = \frac{P}{2L}\left(L - \frac{d}{2}\right)^2$, provided $d < (2 - \sqrt{2})L \approx 0.5858L$. If $d > 0.5858L$, a single wheel at midspan ($M = PL/4$) governs instead.

> [!example] Worked Example 8: Reconstructing beam loading and BMD from a given SFD
> An $8\text{ m}$ beam with no external couples has the shear diagram shown in Figure 6A: $V$ jumps from $0$ to $+14\text{ kN}$ at $x = 0$, remains constant at $+14\text{ kN}$ to $x = 2\text{ m}$, drops vertically to $+2\text{ kN}$ at $x = 2\text{ m}$, slopes linearly to $-22\text{ kN}$ at $x = 6\text{ m}$, jumps vertically to $+12\text{ kN}$ at $x = 6\text{ m}$, and slopes linearly to $0$ at $x = 8\text{ m}$. Reconstruct the loading and support reactions, then compute all critical bending moments.
>
> **Step 1: Decode jumps and slopes into loads.**
> - At $x = 0$: jump $+14\text{ kN} \implies$ upward support reaction $R_A = 14\text{ kN}$.
> - On $[0, 2\text{ m}]$: horizontal line $\implies$ unloaded ($w_0 = 0$).
> - At $x = 2\text{ m}$: jump from $+14$ to $+2\text{ kN}$ ($\Delta V = -12\text{ kN}$) $\implies$ downward point load $P = 12\text{ kN}$.
> - On $[2, 6\text{ m}]$: slope $= \frac{-22 - 2}{6 - 2} = -6\text{ kN/m} \implies$ downward UDL $w = 6\text{ kN/m}$.
> - At $x = 6\text{ m}$: jump from $-22$ to $+12\text{ kN}$ ($\Delta V = +34\text{ kN}$) $\implies$ upward roller reaction $R_C = 34\text{ kN}$.
> - On $[6, 8\text{ m}]$: slope $= \frac{0 - 12}{8 - 6} = -6\text{ kN/m} \implies$ the same downward UDL $w = 6\text{ kN/m}$ continues to the free overhang tip at $x = 8\text{ m}$.
>
> **Step 2: Verify global equilibrium of the reconstructed beam.**
> Total downward load $= 12 + 6(6) = 48\text{ kN}$; total upward reaction $= 14 + 34 = 48\text{ kN}$. Moment about $A$: $R_C(6) = 34(6) = 204\text{ kN}\cdot\text{m}$ vs. downward load moment $12(2) + 36(5) = 24 + 180 = 204\text{ kN}\cdot\text{m}$ (exact match).
>
> **Step 3: Integrate the SFD areas to obtain the BMD.**
> - Zero shear on $[2, 6\text{ m}]$: $x_0 = 2 + \frac{2\text{ kN}}{6\text{ kN/m}} = 2.333\text{ m}$.
> - $M(2) = (14\text{ kN})(2\text{ m}) = +28.0\text{ kN}\cdot\text{m}$.
> - $M_{\max}^+ = M(2.333) = 28.0 + \frac{1}{2}(2\text{ kN})(0.3333\text{ m}) = +28.33\text{ kN}\cdot\text{m}$.
> - $M(6) = 28.3333 - \frac{1}{2}(22\text{ kN})(6 - 2.3333\text{ m}) = 28.3333 - 40.3333 = -12.0\text{ kN}\cdot\text{m}$.
> - Closure at free tip $x = 8\text{ m}$: $M(8) = -12.0 + \frac{1}{2}(12\text{ kN})(2\text{ m}) = 0\text{ kN}\cdot\text{m}$.
>
> > [!success] Answer
> > Overhanging beam with pin $R_A = 14\text{ kN}$ at $x = 0$, roller $R_C = 34\text{ kN}$ at $x = 6\text{ m}$, $P = 12\text{ kN}$ down at $x = 2\text{ m}$, and UDL $w = 6\text{ kN/m}$ on $[2, 8\text{ m}]$. Peak moments: $M_{\max}^+ = +28.33\text{ kN}\cdot\text{m}$ at $x = 2.33\text{ m}$ and $M_{\max}^- = -12.0\text{ kN}\cdot\text{m}$ at $x = 6\text{ m}$.

> [!example] Worked Example 9: Moving two-wheel crane load via Barré's theorem *(DAY 19 TH #23, #24 style)*
> A simply supported crane girder of span $L = 12\text{ m}$ carries a moving trolley with two wheel loads $P_1 = 40\text{ kN}$ (left) and $P_2 = 60\text{ kN}$ (right) spaced $d = 3\text{ m}$ apart. Find the absolute maximum bending moment and absolute maximum shear in the girder.
>
> **Step 1: Resultant magnitude and position.**
> $$R = P_1 + P_2 = 40\text{ kN} + 60\text{ kN} = 100\text{ kN}$$
> Let $\bar{x}_2$ be the distance of $R$ to the left of the heavier wheel $P_2$:
> $$\bar{x}_2 = \frac{P_1 d}{R} = \frac{(40\text{ kN})(3\text{ m})}{100\text{ kN}} = 1.20\text{ m}$$
> Thus $R$ sits $1.20\text{ m}$ to the left of $P_2$ and $1.80\text{ m}$ to the right of $P_1$.
>
> **Step 2: Barré placement under the heavier wheel $P_2$.**
> Place the beam centerline ($x = 6.0\text{ m}$) midway between $R$ and $P_2$ (offset $1.20/2 = 0.60\text{ m}$ on each side):
> - $x_{P2} = 6.0 + 0.60 = 6.60\text{ m}$
> - $x_R = 6.0 - 0.60 = 5.40\text{ m}$
> - $x_{P1} = 6.60 - 3.0 = 3.60\text{ m}$ (both wheels are well inside $[0, 12\text{ m}]$).
> Compute $R_B$ from $R$ acting at $5.40\text{ m}$ from $A$:
> $$R_B = \frac{(100\text{ kN})(5.40\text{ m})}{12\text{ m}} = 45.0\text{ kN}, \qquad R_A = 100 - 45.0 = 55.0\text{ kN}$$
> Taking the right-hand free body from $P_2$ to $B$ (distance $12 - 6.60 = 5.40\text{ m}$, containing no other loads):
> $$M_{P2} = R_B(5.40\text{ m}) = (45.0\text{ kN})(5.40\text{ m}) = 243.0\text{ kN}\cdot\text{m}$$
>
> **Step 3: Check under $P_1$ and single-wheel case.**
> Under $P_1$ (offset $1.80/2 = 0.90\text{ m}$ from midspan): $x_{P1} = 5.10\text{ m}$, $x_R = 6.90\text{ m}$, $R_A = 100(5.10)/12 = 42.5\text{ kN}$, so $M_{P1} = (42.5)(5.10) = 216.75\text{ kN}\cdot\text{m} < 243.0\text{ kN}\cdot\text{m}$. Single wheel $P_2$ at midspan gives $P_2 L / 4 = (60)(12)/4 = 180.0\text{ kN}\cdot\text{m}$. Therefore $M_{\text{abs,max}} = 243.0\text{ kN}\cdot\text{m}$.
>
> **Step 4: Absolute maximum shear.**
> Place the heavier wheel $P_2$ just inside support $B$ ($x_{P2} = 12^-\text{ m}$, $x_{P1} = 9\text{ m}$) so $R$ sits $1.20\text{ m}$ from $B$ ($10.80\text{ m}$ from $A$):
> $$V_{\text{abs,max}} = R_B = \frac{(100\text{ kN})(10.80\text{ m})}{12\text{ m}} = 90.0\text{ kN}$$
>
> > [!success] Answer
> > $M_{\text{abs,max}} = 243.0\text{ kN}\cdot\text{m}$ (under $P_2$ at $x = 6.60\text{ m}$); $V_{\text{abs,max}} = 90.0\text{ kN}$ (with $P_2$ just inside a support).

## 7. Self-checks

> [!question]- 1. Does the textbook sign choice for $w(x)$ change the shear or moment diagram?
> Suppose one book writes $dV/dx = +w(x)$ and another writes $dV/dx = -w(x)$. If a beam carries a downward uniform load of $15\text{ kN/m}$, what is $dV/dx$ in both books?
>
> > [!success]- Answer
> > $-15\text{ kN/m}$ in both books. In the upward-positive convention (*Hibbeler Statics*), a downward load is entered as $w(x) = -15\text{ kN/m}$, so $dV/dx = +(-15) = -15\text{ kN/m}$. In the downward-positive convention (*Hibbeler Mechanics of Materials*, *Pytel*), the same load is entered as $w(x) = +15\text{ kN/m}$, so $dV/dx = -(+15) = -15\text{ kN/m}$.

> [!question]- 2. Which way does a BMD jump at a counterclockwise external couple?
> A simply supported beam carries a $25\text{ kN}\cdot\text{m}$ counterclockwise (CCW) couple at midspan. If $M(L/2^-) = +15\text{ kN}\cdot\text{m}$, what is $M(L/2^+)$?
>
> > [!success]- Answer
> > $M(L/2^+) = +15 - 25 = -10\text{ kN}\cdot\text{m}$. A CCW external couple causes a downward jump ($\Delta M = -M_0$) when moving left to right; a CW external couple causes an upward jump ($\Delta M = +M_0$).

> [!question]- 3. When can you use the $\frac{1}{3}bh$ or $\frac{2}{3}bh$ parabolic area shortcuts on an SFD?
> Under a trapezoidal downward load ($w_1 = 4\text{ kN/m}$ to $w_2 = 12\text{ kN/m}$), why can you not directly take $\frac{2}{3} R_A x_0$ to find $M_{\max}$?
>
> > [!success]- Answer
> > Because the $\frac{1}{3}bh$ and $\frac{2}{3}bh$ formulas require the parabola's vertex ($dV/dx = 0$, i.e., $w_0 = 0$) to lie at one end of the integration interval. Under a trapezoidal load, $w_0(0) = 4\text{ kN/m} \neq 0$, so the shear curve has a non-zero slope at $x = 0$. You must first split $V(x)$ into a linear trapezoid plus a pure $x^2$ spandrel (whose vertex is at $x = 0$), or integrate $V(x)$ directly.

> [!question]- 4. Why does an overhanging beam often have a much smaller $|M_{\max}|$ than a simple span of the same total length?
> A $12\text{ m}$ timber beam under a uniform load $w$ is moved from end supports to symmetric overhangs of $a = 2.485\text{ m}$. What happens to the peak bending moment?
>
> > [!success]- Answer
> > Because $a/L = 2.485/12 = 0.2071$, the negative hogging moment over the supports ($-wa^2/2$) pulls the interior bending moment curve down until $|M_{\text{sup}}| = M_{\text{mid}}$. That cuts the absolute peak bending moment by $82.84\%$ (from $0.125\,wL^2$ to $0.02145\,wL^2$).

> [!question]- 5. At an internal hinge in a Gerber beam, which internal force is guaranteed to be zero?
> In a compound beam fixed at $A$, hinged at $B$, and supported by a roller at $C$, must the shear $V_B$ be zero at hinge $B$?
>
> > [!success]- Answer
> > No. Only the bending moment is forced to zero at an internal hinge ($M_B = 0$). The hinge transfers the full vertical shear reaction of the carried span $BC$ onto the carrying cantilever $AB$.

> [!question]- 6. Where must you place two unequal moving wheel loads to get $M_{\text{abs,max}}$?
> Two moving loads ($30\text{ kN}$ and $50\text{ kN}$, $4\text{ m}$ apart) cross a $16\text{ m}$ simple girder. Does $M_{\text{abs,max}}$ occur when the $50\text{ kN}$ wheel sits at midspan ($x = 8\text{ m}$)?
>
> > [!success]- Answer
> > No. By Barré's theorem, the resultant $R = 80\text{ kN}$ lies $\bar{x} = 30(4)/80 = 1.5\text{ m}$ from the $50\text{ kN}$ wheel. Maximum moment under the $50\text{ kN}$ wheel occurs when the beam centerline bisects that $1.5\text{ m}$ gap. The $50\text{ kN}$ wheel sits $0.75\text{ m}$ past midspan ($x = 8.75\text{ m}$) and $R$ sits at $x = 7.25\text{ m}$.

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Simply supported beam with mixed loads
- **Spot it:** Pin + roller, 2 to 4 loads, asks for $V$ at a station, zero-shear location, or $M_{\max}$.
- **3-Minute Steps:**
  1. Take $\sum M_A = 0$ for $R_B$ and $\sum F_y = 0$ for $R_A$ (remember CW couples subtract in CCW-positive $\sum M_A = 0$).
  2. Walk left to right sketching the SFD values at every load point; find $x_0$ by dividing the shear at the start of the UDL segment by $w$.
  3. Sum SFD areas (rectangles and triangles) up to $x_0$; add $+M_0$ at CW couples and $-M_0$ at CCW couples.
- **Traps & conventions:** Forgetting to check $M(a^+)$ at a couple jump; applying $wL^2/8$ when a point load or partial UDL is present.
- **Sanity check:** Does $M(L) = 0$ when you include the remaining negative shear area?

### Pattern 2: Triangular or trapezoidal distributed load
- **Spot it:** Linearly varying load $w(x)$ on a simple span or cantilever.
- **3-Minute Steps:**
  1. Split a trapezoid into rectangle ($W_1$ at $L/2$) + triangle ($W_2$ at $2L/3$ from the low end) to get reactions quickly.
  2. For a pure triangle starting at $0$ at $A$, use the closed-form shortcuts: $R_A = w_0 L/6$, $x_0 = L/\sqrt{3}$, $M_{\max} = w_0 L^2 / (9\sqrt{3})$.
  3. For a trapezoid, write $V(x) = R_A - w_1 x - \frac{w_2 - w_1}{2L}x^2$, solve the quadratic for $x_0$, and integrate $V(x)$ directly.
- **Traps & conventions:** Using $\frac{2}{3}R_A x_0$ on a trapezoid where $w_1 \neq 0$.
- **Sanity check:** Verify $V(L^-) = -R_B$ and $M(L) = 0$.

### Pattern 3: Overhanging beam (peak moments and inflection point)
- **Spot it:** Beam extends past pin or roller; asks for $M_{\max}^+$, $M_{\max}^-$, or point of contraflexure.
- **3-Minute Steps:**
  1. Compute $M_{\text{sup}}$ directly from the overhang free body alone (no reactions needed for that value).
  2. Find $R_A$ from global $\sum M_B = 0$, then locate $x_0 = R_A / w$ and compute $M_{\max}^+ = R_A x_0 / 2$ (for UDL).
  3. For a UDL interior span with $M(0) = 0$, read off the inflection point immediately as $x_{\text{inf}} = 2x_0$.
- **Traps & conventions:** Reporting $M_{\max}^+$ when $|M_{\text{sup}}|$ is larger (or ignoring the sign when an asymmetric section is specified).
- **Sanity check:** Check that $x_{\text{inf}} < L_{AB}$; if $2x_0 > L_{AB}$, the overhang moment is small and no inflection point occurs inside $AB$.

### Pattern 4: Compound (Gerber) beam
- **Spot it:** Four or more reaction components paired with one or more internal hinges.
- **3-Minute Steps:**
  1. Separate at the internal hinge; solve the carried (hinge-roller) span first for its reaction and hinge shear $B_y$.
  2. Reverse $B_y$ onto the carrying cantilever tip and solve for the fixed-end $A_y$ and $M_A$.
  3. Integrate SFD left to right and confirm $M = 0$ at the hinge.
- **Traps & conventions:** Forgetting to reverse the hinge shear direction when transferring from the carried span to the carrying span; setting $V_B = 0$ instead of $M_B = 0$.
- **Sanity check:** Total external upward reactions must equal total downward loads on the entire beam.

### Pattern 5: Moving wheel loads (Barré's theorem)
- **Spot it:** Two or three wheel loads at fixed spacing crossing a simple span; asks for $M_{\text{abs,max}}$ or $V_{\text{abs,max}}$.
- **3-Minute Steps:**
  1. Compute $R = \sum P_i$ and the distance $e$ from $R$ to the heaviest wheel $P_{\max}$.
  2. Place $P_{\max}$ at $e/2$ past midspan and $R$ at $e/2$ before midspan; verify all wheels stay on $[0, L]$.
  3. Find the far support reaction from $R$ alone and multiply by the distance to $P_{\max}$ (subtracting any loads between $P_{\max}$ and that support).
- **Traps & conventions:** Placing $P_{\max}$ at midspan instead of $e/2$ off midspan; forgetting to check whether a smaller wheel has rolled off the span.
- **Sanity check:** $M_{\text{abs,max}}$ must be at least as large as $P_{\max} L / 4$ (single heaviest wheel at midspan).

## Appendix A. Formula sheet

### Core differential and jump relations

| Quantity / Rule | Formula | Notes |
| :--- | :--- | :--- |
| Static determinacy | $r = 3 + c$ | $r$: reaction components; $c$: internal hinge/roller conditions |
| Shear-load relation | $\dfrac{dV}{dx} = -w_0(x)$ | Downward $w_0 > 0$ (gives slope $-w_0$ in all texts) |
| Moment-shear relation | $\dfrac{dM}{dx} = V(x)$ | Zero shear ($V = 0$) locates smooth local extrema of $M$ |
| Concavity of BMD | $\dfrac{d^2M}{dx^2} = -w_0(x)$ | Downward load $\implies$ concave down everywhere |
| Point force jump | $\Delta V = +F_{\uparrow}$ or $-P_{\downarrow}$ | Slope of BMD changes by $\Delta V$ |
| External couple jump | $\Delta M = +M_0\text{ (CW)}$ or $-M_0\text{ (CCW)}$ | SFD is unchanged across a couple |
| Spandrel area ($y = kx^n$) | $A = \dfrac{bh}{n+1}$, complement $= \dfrac{n\,bh}{n+1}$ | Vertex ($dy/dx = 0$) must lie at one end of width $b$ |

### Standard determinate beam maximum shear and moment

| Beam & Loading (span $L$) | $V_{\max}$ | $M_{\max}$ | Location of $M_{\max}$ |
| :--- | :--- | :--- | :--- |
| Simple span, center load $P$ | $P/2$ | $PL/4$ | $x = L/2$ |
| Simple span, eccentric load $P$ ($a + b = L$) | $\max(Pa, Pb)/L$ | $Pab/L$ | $x = a$ |
| Simple span, full UDL $w$ | $wL/2$ | $wL^2/8$ | $x = L/2$ |
| Simple span, triangular load ($0 \to w_0$) | $w_0 L / 3$ | $\dfrac{w_0 L^2}{9\sqrt{3}} \approx 0.06415\,w_0 L^2$ | $x = L/\sqrt{3} \approx 0.5774L$ |
| Cantilever, tip load $P$ | $P$ | $-PL$ | Fixed support ($x = 0$) |
| Cantilever, full UDL $w$ | $wL$ | $-wL^2/2$ | Fixed support ($x = 0$) |
| Cantilever, triangular ($w_0$ at wall $\to 0$ at tip) | $w_0 L / 2$ | $-w_0 L^2 / 6$ | Fixed support ($x = 0$) |
| Optimal double overhang, full UDL $w$ ($a = 0.2071L$) | $0.2929\,wL$ | $\pm 0.02145\,wL^2$ | Supports and midspan |

### Moving loads on a simple span $L$

| Case | Placement rule | Formula |
| :--- | :--- | :--- |
| General axle train (Barré's theorem) | Beam CL bisects distance $e$ between $R$ and wheel $P_i$ | $x_{P_i} = \dfrac{L + e}{2}$ |
| Two equal loads $P$ spaced $d < 0.5858L$ | One wheel at $d/4$ from midspan | $M_{\text{abs,max}} = \dfrac{P}{2L}\left(L - \dfrac{d}{2}\right)^2$ |
| Absolute maximum shear | Heaviest wheel just inside support ($x = 0^+$ or $L^-$) | $V_{\text{abs,max}} = \max(R_A, R_B)$ |

## Appendix B. Board traps

1. **Flipping the couple-jump sign.** Moving left to right, a **CW** external couple jumps the BMD **upward** ($+M_0$), and a **CCW** couple jumps it **downward** ($-M_0$). Check by cutting just right of the couple.
2. **Omitting an external couple from support-reaction moments.** A couple has no net vertical force, so it does not enter $\sum F_y = 0$, but it *does* enter $\sum M = 0$ and changes both support reactions.
3. **Treating $V = 0$ as the only candidate for $M_{\max}$.** Moment peaks also occur where $V$ jumps through zero (under a point load or support) and immediately beside a concentrated couple jump.
4. **Drawing concave-up parabolas under downward loads.** Any downward distributed load gives $d^2M/dx^2 = -w_0 < 0$, so the BMD is concave downward on both sides of the peak, even where $M < 0$.
5. **Using $\frac{2}{3}bh$ on a trapezoidal-load shear diagram.** The $\frac{2}{3}bh$ rule holds only when the parabola's vertex sits at the end of the segment ($w_0 = 0$). Trapezoids have $w_0 \neq 0$ at both ends.
6. **Assuming $V = 0$ at an internal hinge.** An internal hinge enforces $M = 0$, not $V = 0$. The shear passes straight through the hinge into the carrying span.
7. **Forgetting to reverse the hinge reaction on the carrying span.** If the hinge pushes upward on the carried span $BC$, Newton's third law requires $BC$ to push downward on the carrying span $AB$.
8. **Ignoring the equivalent couple from an offset bracket.** A horizontal force $F$ at vertical offset $h$ creates both an axial force $N$ and a concentrated bending couple $Fh$ at the attachment point.
9. **Forgetting to close a partial UDL in Macaulay functions.** A UDL active only on $[a, b]$ with $b < L$ must be written as $w_0\langle x - a \rangle^0 - w_0\langle x - b \rangle^0$; omitting the second term leaves the load running to $x = L$.
10. **Placing the heaviest moving wheel at midspan.** Under multiple moving wheels, $M_{\text{abs,max}}$ occurs when midspan bisects the gap between the resultant $R$ and the critical wheel (Barré's theorem).
11. **Forgetting to check whether all moving wheels stay on the span.** If the Barré placement pushes a trailing wheel off the girder, recompute $R$ using only the wheels actually on the span.
12. **Skipping the $M(L) = 0$ closure check.** On any pin, roller, or free end without an applied couple, failing to close to zero reveals a reaction or area error before you lock in a wrong board-exam choice.

## Appendix C. Source index

### Primary references and problem sources

| Source | Relevant chapters / items | Used for |
| :--- | :--- | :--- |
| Hibbeler, *Engineering Mechanics: Statics*, 14th ed. (2016) [^hibbeler-s] | Ch. 4 (§4.7), Ch. 5 (§5.7), Ch. 6 (§6.6), Ch. 7 (pp. 343-398) | Determinacy, sign convention bridge, graphical SFD/BMD, inverse SFD, compound beams |
| Hibbeler, *Mechanics of Materials in SI Units* (2017) [^hibbeler-m] | Ch. 6 (§6.1-6.2), Ch. 12 (§12.3) | Downward-positive $w(x)$ convention, Macaulay singularity functions, bridge to [[Bending]] and [[Deflection of Beams]] |
| Pytel & Kiusalaas, *Engineering Mechanics: Statics*, 4th ed. [^pytel] | Ch. 4, Ch. 6 | Downward-positive $w(x)$ convention, overhanging beams, optimal support placement |
| Capote & Mandawe, *Engineering Sciences Formulas* [^capote] | Ch. 13 (Mechanics of Materials / Beams) | Standard beam maximum shear/moment formulas, Barré's theorem for moving loads |
| DAY 19 Mechanics 1 (Statics) Lecture & Take-Home Sets [^day19] | Lec #14; TH #5, #23, #24, #43, #72 | Worked Example 1, triangular-load quick fact, moving-load board style (Worked Example 9) |

### Figure index

| Figure | File | Section | Content |
| :--- | :--- | :--- | :--- |
| Figure 1 | `sfd-01-beam-types-determinacy-signs.webp` | §1 | Four determinate beam classes ($r = 3 + c$) and $w(x)$ sign-convention bridge |
| Figure 2 | `sfd-02-macaulay-beam-sfd-bmd.webp` | §2 | Worked Example 2 beam, SFD, and BMD with point load, CW couple jump, and partial UDL |
| Figure 3 | `sfd-03-concavity-and-spandrel-areas.webp` | §3 | Four BMD concavity cases, parabolic/spandrel area rules, and Worked Example 3 trapezoidal load |
| Figure 4 | `sfd-04-overhang-and-optimal-supports.webp` | §4 | Worked Example 4 single overhang with inflection point and Worked Example 5 optimal double overhang |
| Figure 5 | `sfd-05-compound-gerber-and-bracket.webp` | §5 | Worked Example 6 compound Gerber beam and Worked Example 7 offset-bracket AFD/SFD/BMD |
| Figure 6 | `sfd-06-inverse-sfd-and-moving-loads.webp` | §6 | Worked Example 8 inverse SFD reconstruction and Worked Example 9 Barré's theorem placement |

[^hibbeler-s]: R. C. Hibbeler, *Engineering Mechanics: Statics*, 14th ed. (Pearson, 2016), Ch. 5 and Ch. 7 (pp. 343-398).
[^hibbeler-m]: R. C. Hibbeler, *Mechanics of Materials in SI Units*, 10th ed. (Pearson, 2017), Ch. 6 and §12.3.
[^pytel]: A. Pytel and J. Kiusalaas, *Engineering Mechanics: Statics*, 4th ed. (Cengage Learning), Ch. 4 and Ch. 6.
[^capote]: R. S. Capote and J. A. Mandawe, *Engineering Sciences Formulas* (Philippine ME Board Review reference), Ch. 13.
[^day19]: Review problem sets *DAY 19 - MECHANICS 1 (STATICS) Lecture Problems* (#14) and *Take Home Problems* (#5, #23, #24, #43, #72).
