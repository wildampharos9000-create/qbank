---
type: drill-set
generated: drill_to_md
drill: stat-shear-and-bending-moment-diagrams
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Statics of Rigid Bodies
semester: 2nd Year - 2nd Semester
topic: "Shear and Bending Moment Diagrams for Determinate Beams"
companion: "[[Shear and Bending Moment Diagrams for Determinate Beams - Reviewer]]"
tags:
  - drill
---
# Shear and Bending Moment Diagrams for Determinate Beams - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Shear and Bending Moment Diagrams for Determinate Beams - Reviewer]].

## Formulas from memory

> [!question]- SBF1. Static determinacy condition for a planar beam with $r$ unknown reactions and $c$ internal equations of condition
> $$r = 3 + c$$ where $c = 1$ per internal hinge ($M = 0$) or internal roller ($V = 0$), provided supports are geometrically stable.

> [!question]- SBF2. Differential relations linking downward distributed load $w_0(x)$, shear $V(x)$, and bending moment $M(x)$
> $$\frac{dV}{dx} = -w_0(x), \qquad \frac{dM}{dx} = V(x), \qquad \frac{d^2M}{dx^2} = -w_0(x)$$

> [!question]- SBF3. Integral (area) relations for $\Delta V$ and $\Delta M$ between $x_1$ and $x_2$ with no concentrated loads or couples inside the interval
> $$\Delta V = V_2 - V_1 = -\int_{x_1}^{x_2} w_0(x)\,dx, \qquad \Delta M = M_2 - M_1 = \int_{x_1}^{x_2} V(x)\,dx$$

> [!question]- SBF4. Jump rules moving left to right across a concentrated force or external couple $M_0$
> Upward force $F$: $\Delta V = +F$. Downward force $P$: $\Delta V = -P$. CW external couple $M_0$: $\Delta M = +M_0$ (upward jump). CCW external couple $M_0$: $\Delta M = -M_0$ (downward jump). SFD is unchanged across a couple.

> [!question]- SBF5. Integration rules for Macaulay singularity brackets $\langle x - a \rangle^n$ for $n \ge 0$ and $n < 0$
> $$\int \langle x - a \rangle^n\,dx = \frac{\langle x - a \rangle^{n+1}}{n+1} \quad (n \ge 0), \qquad \int \langle x - a \rangle^n\,dx = \langle x - a \rangle^{n+1} \quad (n < 0)$$

> [!question]- SBF6. Spandrel area and complement area for $y = kx^n$ over width $b$ and height $h$ with the vertex ($dy/dx = 0$) at one end
> $$A_{\text{spandrel}} = \frac{bh}{n + 1}, \qquad A_{\text{complement}} = \frac{n}{n + 1}bh$$ For a parabola ($n = 2$), the areas are $\frac{1}{3}bh$ and $\frac{2}{3}bh$.

> [!question]- SBF7. Simple span of length $L$ with full downward UDL $w$: maximum shear $V_{\max}$ and maximum moment $M_{\max}$
> $$V_{\max} = \frac{wL}{2}, \qquad M_{\max} = \frac{wL^2}{8} \text{ at } x = \frac{L}{2}$$

> [!question]- SBF8. Simple span of length $L$ with eccentric point load $P$ at distances $a$ and $b$ ($a + b = L$): $V_{\max}$ and $M_{\max}$
> $$V_{\max} = \frac{\max(Pa, Pb)}{L}, \qquad M_{\max} = \frac{Pab}{L} \text{ at } x = a$$ For a center load ($a = b = L/2$), $V_{\max} = P/2$ and $M_{\max} = PL/4$.

> [!question]- SBF9. Simple span of length $L$ with triangular load rising from $0$ at $A$ to $w_0$ at $B$: reactions, zero-shear location $x_0$, and $M_{\max}$
> $$R_A = \frac{w_0 L}{6}, \quad R_B = \frac{w_0 L}{3}, \quad x_0 = \frac{L}{\sqrt{3}} \approx 0.5774L, \quad M_{\max} = \frac{w_0 L^2}{9\sqrt{3}} \approx 0.06415\,w_0 L^2$$

> [!question]- SBF10. Cantilever beam of length $L$ fixed at $x = 0$: fixed-end moment $M_{\max}$ for tip load $P$, full UDL $w$, and triangular load ($w_0$ at wall to $0$ at tip)
> Tip load $P$: $M_{\max} = -PL$. Full UDL $w$: $M_{\max} = -\dfrac{wL^2}{2}$. Triangular load ($w_0$ at wall): $M_{\max} = -\dfrac{w_0 L^2}{6}$.

> [!question]- SBF11. Optimal symmetric double-overhang ratio $a/L$ and balanced peak moment $|M_{\text{opt}}|$ for a beam of length $L$ under full UDL $w$
> $$\frac{a}{L} = \frac{\sqrt{2} - 1}{2} \approx 0.2071, \qquad |M_{\text{opt}}| = \frac{wa^2}{2} \approx 0.02145\,wL^2$$ This cuts peak moment by $82.84\%$ compared with $wL^2/8$.

> [!question]- SBF12. Barre's theorem wheel position $x_{P_i}$ and two-equal-wheel formula for $M_{\text{abs,max}}$ on a simple span $L$
> General wheel $P_i$ at distance $e$ from resultant $R$: $$x_{P_i} = \frac{L + e}{2}$$ Two equal loads $P$ spaced $d < 0.5858L$: $$M_{\text{abs,max}} = \frac{P}{2L}\left(L - \frac{d}{2}\right)^2$$


## Problems with fresh numbers

### SBP1

A simply supported beam of span $L = 10$ m carries a uniform downward load $w = 350$ N/m over its entire length and a downward concentrated load $P = 400$ N at $a = 1.5$ m from the left support $A$.

> [!question]- Part 1. Find the left reaction $R_A$ and right reaction $R_B$ in N.
> **Hint**
>
> Take $\sum M_A = 0$ with $W = wL$ at $L/2$, then $\sum F_y = 0$.
>
> **Work**
>
> $R_B = \dfrac{(350)(10)(10/2) + (400)(1.5)}{ 10 } = 1,810.00\text{ N}$, $R_A = (350)(10) + 400 - 1,810.00 = 2,090.00\text{ N}$
>
> **Answer:** $R_A = 2,090.00$ N; $R_B = 1,810.00$ N

> [!question]- Part 2. Find the location of zero shear $x_0$ from $A$ (in m) and the maximum bending moment $M_{\max}$ (in $\text{N}\cdot\text{m}$).
> **Hint**
>
> Find $V(a^+) = R_A - wa - P$, then $x_0 = a + V(a^+)/w$ and integrate SFD areas up to $x_0$.
>
> **Work**
>
> $V(a^-) = 1,565.00\text{ N}$, $V(a^+) = 1,165.00\text{ N}$, $x_0 = 1.5 + 1,165.00/350 = 4.829\text{ m}$, $M_{\max} = \dfrac{ 2,090.00+1,565.00 }{2}(1.5) + \dfrac{1}{2}(1,165.00)(3.3286) = 4,680.14\text{ N}\cdot\text{m}$
>
> **Answer:** $x_0 = 4.829$ m; $M_max = 4,680.14$ N·m

### SBP2

A simply supported beam of span $L = 10$ m (pin at $A$, roller at $B$) carries a downward point load $P = 40$ kN at $x = 2$ m, a clockwise external couple $M_0 = 25$ $\text{kN}\cdot\text{m}$ at $x = 6$ m, and a downward UDL $w = 14$ kN/m from $x = 6$ m to $x = 10$ m.

> [!question]- Part 1. Find the support reactions $R_A$ and $R_B$ in kN.
> **Hint**
>
> In CCW-positive $\sum M_A = 0$, the CW couple enters as $-M_0$.
>
> **Work**
>
> $W = (14)(10-6) = 56.0\text{ kN}$ at $x = 8.00\text{ m}$; $R_B = \dfrac{(40)(2) + 25 + (56.0)(8.00)}{ 10 } = 55.30\text{ kN}$, $R_A = 40 + 56.0 - 55.30 = 40.70\text{ kN}$
>
> **Answer:** $R_A = 40.70$ kN; $R_B = 55.30$ kN

> [!question]- Part 2. Find the bending moment just left $M(b^-)$ and just right $M(b^+)$ of the CW couple in $\text{kN}\cdot\text{m}$.
> **Hint**
>
> A CW couple jumps the BMD upward by $+M_0$ moving left to right.
>
> **Work**
>
> $M(6^-) = (40.70)(6) - (40)(6-2) = 84.20\text{ kN}\cdot\text{m}$, $M(6^+) = 84.20 + 25 = 109.20\text{ kN}\cdot\text{m}$
>
> **Answer:** $M(b-) = 84.20$ kN·m; $M(b+) = 109.20$ kN·m

> [!question]- Part 3. Find the zero-shear location $x_0$ (in m) and the absolute maximum bending moment $M_{\max}$ (in $\text{kN}\cdot\text{m}$).
> **Hint**
>
> Set $V(x) = (R_A - P) - w(x - b) = 0$ and add the positive shear triangle area to $M(b^+)$.
>
> **Work**
>
> $V(6) = 0.70\text{ kN}$, $x_0 = 6 + 0.70/14 = 6.050\text{ m}$, $M_{\max} = 109.20 + \dfrac{1}{2}(0.70)(6.050-6) = 109.22\text{ kN}\cdot\text{m}$
>
> **Answer:** $x_0 = 6.050$ m; $M_max = 109.22$ kN·m

### SBP3

A simply supported beam of span $L = 6$ m carries a downward trapezoidal load increasing linearly from $w_1 = 12$ kN/m at $A$ ($x = 0$) to $w_2 = 24$ kN/m at $B$ ($x = 6$ m).

> [!question]- Part 1. Find the support reactions $R_A$ and $R_B$ in kN.
> **Hint**
>
> Split into a rectangle ($W_1 = w_1 L$ at $L/2$) and a triangle ($W_2 = \frac{1}{2}(w_2 - w_1)L$ at $2L/3$).
>
> **Work**
>
> $W_1 = 72.0\text{ kN}$ at $x = 6/2$, $W_2 = 36.0\text{ kN}$ at $2L/3$; $R_B = 60.00\text{ kN}$, $R_A = 48.00\text{ kN}$
>
> **Answer:** $R_A = 48.00$ kN; $R_B = 60.00$ kN

> [!question]- Part 2. Find the zero-shear location $x_0$ (in m) and the maximum bending moment $M_{\max}$ (in $\text{kN}\cdot\text{m}$).
> **Hint**
>
> Solve $V(x) = R_A - w_1 x - \frac{k}{2}x^2 = 0$ where $k = (w_2 - w_1)/L$, then evaluate $M(x_0) = R_A x_0 - \frac{w_1}{2}x_0^2 - \frac{k}{6}x_0^3$.
>
> **Work**
>
> $k = 2.000\text{ kN/m}^2$, $x_0 = \dfrac{-12 + \sqrt{ 12^2 + 2(2.000)(48.00)}}{ 2.000 } = 3.165\text{ m}$, $M_{\max} = 81.25\text{ kN}\cdot\text{m}$
>
> **Answer:** $x_0 = 3.165$ m; $M_max = 81.25$ kN·m

### SBP4

An overhanging beam $ABC$ has a pin at $A$ ($x = 0$), a roller at $B$ ($x = 8$ m), and a free overhang $BC$ of length 2 m extending to $C$ ($x = 10.0$ m). It carries a downward UDL $w = 10$ kN/m over the entire beam and a downward tip load $P = 18$ kN at $C$.

> [!question]- Part 1. Find the support reactions $R_A$ and $R_B$ in kN.
> **Hint**
>
> Sum moments about $A$ for $R_B$, then use $\sum F_y = 0$ for $R_A$.
>
> **Work**
>
> $W = (10)(10.0) = 100.0\text{ kN}$ at $x = 10.0/2$; $R_B = 85.00\text{ kN}$, $R_A = 33.00\text{ kN}$
>
> **Answer:** $R_A = 33.00$ kN; $R_B = 85.00$ kN

> [!question]- Part 2. Find the maximum positive moment $M_{\max}^+$ and the negative moment over support $B$ ($M_B$) in $\text{kN}\cdot\text{m}$.
> **Hint**
>
> $x_0 = R_A / w$, $M_{\max}^+ = \frac{1}{2}R_A x_0$, and $M_B = -PL_2 - \frac{1}{2}wL_2^2$.
>
> **Work**
>
> $x_0 = 33.00/10 = 3.300\text{ m}$, $M_{\max}^+ = \dfrac{1}{2}(33.00)(3.300) = 54.45\text{ kN}\cdot\text{m}$, $M_B = -(18)(2) - \dfrac{1}{2}(10)(2)^2 = -56.00\text{ kN}\cdot\text{m}$
>
> **Answer:** $M_max+ = 54.45$ kN·m; $M_B = -56.00$ kN·m

> [!question]- Part 3. Find the point of inflection $x_{\text{inf}}$ on span $AB$ measured from $A$ in m.
> **Hint**
>
> By symmetry of the UDL moment parabola starting at $M(0) = 0$, $x_{\text{inf}} = 2x_0$.
>
> **Work**
>
> $x_{\text{inf}} = 2x_0 = 2(3.300) = 6.600\text{ m}$
>
> **Answer:** $x_inf = 6.600$ m

### SBP5

A beam of total length $L = 12$ m carries a uniform downward load $w = 20$ kN/m over its entire length and rests on two symmetrically placed supports with equal overhangs of length $a$ at both ends.

> [!question]- Part 1. Find the optimal overhang length $a$ and the resulting interior span $L_{\text{int}}$ (both in m) that minimize $|M_{\max}|$.
> **Hint**
>
> Set $|M_{\text{sup}}| = M_{\text{mid}}$ to get $a/L = (\sqrt{2} - 1)/2 \approx 0.2071$.
>
> **Work**
>
> $a = \dfrac{\sqrt{2}-1}{2}(12) = 2.485\text{ m}$, $L_{\text{int}} = 12 - 2(2.485) = 7.029\text{ m}$
>
> **Answer:** $a = 2.485$ m; $L_int = 7.029$ m

> [!question]- Part 2. Find the bending moment over each support $M_{\text{sup}}$ (signed) and the simple-span benchmark $M_{\text{simple}} = wL^2/8$ in $\text{kN}\cdot\text{m}$.
> **Hint**
>
> $M_{\text{sup}} = -wa^2/2$ and $M_{\text{simple}} = wL^2/8$.
>
> **Work**
>
> $M_{\text{sup}} = -\dfrac{(20)(2.485)^2}{2} = -61.77\text{ kN}\cdot\text{m}$, $M_{\text{simple}} = \dfrac{(20)(12)^2}{8} = 360.00\text{ kN}\cdot\text{m}$
>
> **Answer:** $M_sup = -61.77$ kN·m; $M_simple = 360.00$ kN·m

### SBP6

A compound (Gerber) beam $ABC$ is fixed at $A$ ($x = 0$), has an internal hinge at $B$ ($x = 4$ m), and rests on a roller at $C$ ($x = 8$ m). A downward UDL $w = 14$ kN/m acts over the entire 8 m length, and a downward point load $P = 12$ kN acts at the midpoint of $BC$.

> [!question]- Part 1. Find the roller reaction $C_y$ and the fixed-end vertical reaction $A_y$ in kN.
> **Hint**
>
> Solve the carried span $BC$ first ($B_y = C_y = (wL_2 + P)/2$), then transfer $B_y$ downward onto cantilever $AB$.
>
> **Work**
>
> $C_y = B_y = \dfrac{(14)(4) + 12 }{2} = 34.00\text{ kN}$, $A_y = (14)(4) + 34.00 = 90.00\text{ kN}$
>
> **Answer:** $C_y = 34.00$ kN; $A_y = 90.00$ kN

> [!question]- Part 2. Find the internal bending moment at the fixed wall $M(0^+)$ (signed) and the maximum positive moment $M_{\max}^+$ at the midpoint of $BC$ in $\text{kN}\cdot\text{m}$.
> **Hint**
>
> A CCW wall moment gives negative internal moment $M(0^+) = -(wL_1^2/2 + B_y L_1)$. On $BC$, $M_{\max}^+ = wL_2^2/8 + PL_2/4$.
>
> **Work**
>
> $M(0^+) = -\left[(56.0)(4/2) + (34.00)(4)\right] = -248.00\text{ kN}\cdot\text{m}$, $M_{\max}^+ = (34.00)(4/2) - \dfrac{1}{2}(14)(4/2)^2 = 40.00\text{ kN}\cdot\text{m}$
>
> **Answer:** $M(0+) = -248.00$ kN·m; $M_max+ = 40.00$ kN·m

### SBP7

A simply supported crane girder of span $L = 18$ m carries a moving trolley with two wheel loads $P_1 = 35$ kN (left) and $P_2 = 80$ kN (right) spaced $d = 2$ m apart.

> [!question]- Part 1. Find the distance $e$ from the resultant $R$ to the heavier wheel $P_2$ and the position $x_{P2}$ of $P_2$ from the left support $A$ for $M_{\text{abs,max}}$ (both in m).
> **Hint**
>
> $e = P_1 d / (P_1 + P_2)$, and by Barre's theorem $x_{P2} = L/2 + e/2$.
>
> **Work**
>
> $R = 115.0\text{ kN}$, $e = \dfrac{(35)(2)}{ 115.0 } = 0.609\text{ m}$, $x_{P2} = \dfrac{ 18 }{2} + \dfrac{ 0.609 }{2} = 9.304\text{ m}$
>
> **Answer:** $e = 0.6087$ m; $x_P2 = 9.304$ m

> [!question]- Part 2. Find the absolute maximum bending moment $M_{\text{abs,max}}$ (in $\text{kN}\cdot\text{m}$) and absolute maximum shear $V_{\text{abs,max}}$ (in kN).
> **Hint**
>
> $M_{\text{abs,max}} = R_B (L - x_{P2})$ with $R_B = R x_R / L$; for $V_{\text{abs,max}}$, place $P_2$ just inside support $B$.
>
> **Work**
>
> $R_B = \dfrac{(115.0)(8.696)}{ 18 } = 55.56\text{ kN}$, $M_{\text{abs,max}} = (55.56)(18 - 9.304) = 483.09\text{ kN}\cdot\text{m}$, $V_{\text{abs,max}} = \dfrac{(115.0)(18 - 0.609)}{ 18 } = 111.11\text{ kN}$
>
> **Answer:** $M_abs,max = 483.09$ kN·m; $V_abs,max = 111.11$ kN

### SBP8

A simply supported beam $AB$ of span $L = 10$ m (pin at $A$, roller at $B$) has a rigid vertical bracket extending $h = 0.6$ m downward from the beam centerline at $C$ ($x = 3$ m). A horizontal force $F = 36$ kN pulls to the right at the tip of the bracket.

> [!question]- Part 1. Find the equivalent CCW couple $M_0$ at $C$ (in $\text{kN}\cdot\text{m}$) and the vertical reactions $R_A$ and $R_B$ (signed, upward positive, in kN).
> **Hint**
>
> Shifting $F$ upward by $h$ produces a CCW couple $M_0 = Fh$. Then $\sum M_A = R_B L + M_0 = 0$.
>
> **Work**
>
> $M_0 = (36)(0.6) = 21.60\text{ kN}\cdot\text{m}$ (CCW); $R_B = -21.60/10 = -2.16\text{ kN}$, $R_A = 2.16\text{ kN}$
>
> **Answer:** $M_0 = 21.60$ kN·m; $R_A = 2.160$ kN; $R_B = -2.160$ kN

> [!question]- Part 2. Find the bending moment just left $M(a^-)$ and just right $M(a^+)$ of the bracket attachment at $C$ in $\text{kN}\cdot\text{m}$.
> **Hint**
>
> Shear is constant at $V = R_A$, and the CCW couple drops the BMD by $-M_0$ at $x = a$.
>
> **Work**
>
> $M(3^-) = (2.16)(3) = 6.48\text{ kN}\cdot\text{m}$, $M(3^+) = 6.48 - 21.60 = -15.12\text{ kN}\cdot\text{m}$
>
> **Answer:** $M(a-) = 6.480$ kN·m; $M(a+) = -15.12$ kN·m


## Terms

> [!question]- SBT1. Statically determinate beam
> A beam whose external support reactions can all be solved from static equilibrium plus internal hinge/roller conditions ($r = 3 + c$) without deformation compatibility equations.

> [!question]- SBT2. Positive internal shear ($V > 0$)
> Internal transverse shear that pushes the left beam segment upward and the right segment downward, tending to rotate a differential beam slice clockwise.

> [!question]- SBT3. Positive internal bending moment (sagging, $M > 0$)
> Internal bending moment that compresses the top fibers and stretches the bottom fibers, bending the beam into a concave-up (smile-shaped) curve.

> [!question]- SBT4. Negative internal bending moment (hogging, $M < 0$)
> Internal bending moment that stretches the top fibers and compresses the bottom fibers, typical over overhanging supports and cantilever walls.

> [!question]- SBT5. Point of inflection (point of contraflexure)
> A section along a beam where the bending moment $M(x)$ crosses zero and the beam curvature reverses between sagging and hogging.

> [!question]- SBT6. Macaulay singularity function $\langle x - a \rangle^n$
> A pointed-bracket function equal to $0$ for $x < a$ and $(x - a)^n$ for $x \ge a$ (for $n \ge 0$) that packs multi-segment beam loads, shear, and moment into one continuous equation.

> [!question]- SBT7. Compound (Gerber) beam
> Two or more beam segments connected by internal hinges (each enforcing $M = 0$) so the combined multi-support system remains statically determinate ($r = 3 + c$).

> [!question]- SBT8. Carried span vs. carrying span
> In a Gerber beam, the carried span is the statically determinate sub-beam supported by an internal hinge and roller (solved first); the carrying span is the cantilever segment that receives the reversed hinge shear.

> [!question]- SBT9. Offset-bracket equivalent force-couple system
> Replacing an eccentric force $F$ acting at distance $h$ from the beam centerline with a parallel force $F$ at the attachment point plus a concentrated couple $M_0 = Fh$.

> [!question]- SBT10. Barre's theorem
> The maximum bending moment under a specific wheel $P_i$ of a moving axle train occurs when the beam centerline bisects the distance between $P_i$ and the resultant $R$ of all wheels on the span.


## Theory check

> [!question]- SBC1. Does choosing upward-positive ($dV/dx = +w$) vs. downward-positive ($dV/dx = -w$) change the shear or moment diagram?
> No. Both conventions yield the exact same shear slope ($-w_0$ for a downward gravity load), the exact same SFD, and the exact same BMD.

> [!question]- SBC2. Moving left to right, why does a clockwise (CW) external couple cause an upward jump ($+M_0$) in the BMD?
> On a free-body cut just right of the CW couple, the internal moment $M(a^+)$ must turn CCW to balance it, and CCW on a right-hand cut face is positive bending moment.

> [!question]- SBC3. Is a smooth zero-shear point ($V = 0$) the only place where the absolute maximum bending moment can occur?
> No. Peak bending moments also occur where $V$ jumps through zero (under a point load or support) and immediately beside a concentrated couple jump ($M(a^-)$ or $M(a^+)$).

> [!question]- SBC4. What is the concavity of the BMD under any downward distributed load, even in regions where $M < 0$?
> Concave downward everywhere under the load, because $d^2M/dx^2 = -w_0(x) < 0$ regardless of whether $M$ is positive, negative, rising, or falling.

> [!question]- SBC5. Why can you not directly apply $\frac{2}{3}R_A x_0$ to find $M_{\max}$ under a trapezoidal load ($w_1 > 0$ to $w_2 > w_1$)?
> The $\frac{1}{3}bh$ and $\frac{2}{3}bh$ rules require the parabola's vertex ($dV/dx = 0$, meaning $w_0 = 0$) to lie at an endpoint. Under a trapezoid, $w_0(0) = w_1 \neq 0$, so you must split $V(x)$ or integrate directly.

> [!question]- SBC6. At an internal hinge in a compound beam (with no point load directly on the pin), which internal force is guaranteed to be zero?
> Only the bending moment is zero ($M = 0$). The internal shear $V$ is generally non-zero and passes continuously through the hinge from the carried span to the carrying span.

> [!question]- SBC7. When reconstructing a beam from a given SFD alone, what type of external loading leaves no footprint on the SFD?
> External concentrated couples leave no jump or slope change on the SFD, so an SFD alone uniquely determines vertical forces and distributed loads only if no external couples act.

> [!question]- SBC8. What must you check after placing a moving wheel train by Barre's theorem, and what if the check fails?
> Verify that every assumed wheel stays inside $[0, L]$. If a trailing wheel rolls off the span, drop it from the resultant $R$ and recompute (or test a single heaviest wheel at midspan, $M = P_{\max}L/4$).
