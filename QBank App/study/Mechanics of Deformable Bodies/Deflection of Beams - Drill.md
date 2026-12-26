---
type: drill-set
generated: drill_to_md
drill: def-deflection-of-beams
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Mechanics of Deformable Bodies
semester: 3rd Year - 1st Semester
topic: "Deflection of Beams"
companion: "[[Deflection of Beams - Reviewer]]"
tags:
  - drill
---
# Deflection of Beams - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Deflection of Beams - Reviewer]].

## Formulas from memory

> [!question]- DBF1. Moment-curvature differential equation of the elastic curve and its derivatives in terms of shear $V$ and distributed load $w$ (with $v$ upward and sagging $M$ positive)
> $$\frac{1}{\rho} \approx v'', \qquad EI\,v'' = M, \qquad EI\,v''' = V, \qquad EI\,v'''' = -w$$ where $EI$ is flexural rigidity in $\text{kN}\cdot\text{m}^2$ or $\text{N}\cdot\text{mm}^2$.

> [!question]- DBF2. Definition and integration rule for the Macaulay (discontinuity) bracket $\langle x - a \rangle^n$
> $$\langle x - a \rangle^n = \begin{cases} (x - a)^n & x \ge a \\ 0 & x < a \end{cases}, \qquad \int \langle x - a \rangle^n\,dx = \frac{\langle x - a \rangle^{n+1}}{n + 1} \quad (n \ge 0)$$ Keep the bracket intact during integration and drop any bracket where $x < a$ when evaluating.

> [!question]- DBF3. First and second moment-area theorems for slope change $\theta_{B/A}$ and tangential deviation $t_{B/A}$
> $$\theta_{B/A} = \theta_B - \theta_A = \int_A^B \frac{M}{EI}\,dx, \qquad t_{B/A} = \int_A^B \frac{M}{EI}\,\bar{x}_B\,dx = A_M\,\bar{x}_B$$ where $\bar{x}_B$ is the centroid distance of the $M/EI$ area measured from point $B$.

> [!question]- DBF4. Cantilever beam free-end slope and deflection for (a) end load $P$, (b) uniform load $w$, and (c) end couple $M_0$
> End load $P$: $$\theta = \frac{PL^2}{2EI}, \quad \delta = \frac{PL^3}{3EI}$$ Uniform load $w$: $$\theta = \frac{wL^3}{6EI}, \quad \delta = \frac{wL^4}{8EI}$$ End couple $M_0$: $$\theta = \frac{M_0 L}{EI}, \quad \delta = \frac{M_0 L^2}{2EI}$$

> [!question]- DBF5. Cantilever beam free-end slope and deflection for (a) point load $P$ at distance $a$ from the wall and (b) triangular load with peak $w_0$ at the wall
> Load $P$ at $a$ from wall: $$\theta_{\text{tip}} = \frac{Pa^2}{2EI}, \quad \delta_{\text{tip}} = \frac{Pa^2(3L - a)}{6EI}$$ (under the load, $\delta_a = Pa^3/3EI$). Triangular load ($w_0$ at wall): $$\theta = \frac{w_0 L^3}{24EI}, \quad \delta = \frac{w_0 L^4}{30EI}$$

> [!question]- DBF6. Simply supported beam maximum end slope and midspan deflection for (a) central load $P$ and (b) full uniform load $w$
> Central load $P$: $$\theta_{\max} = \frac{PL^2}{16EI}, \quad \delta_{\max} = \frac{PL^3}{48EI}$$ Full uniform load $w$: $$\theta_{\max} = \frac{wL^3}{24EI}, \quad \delta_{\max} = \frac{5wL^4}{384EI}$$

> [!question]- DBF7. Simply supported beam with an off-centre point load $P$ at distances $a$ from $A$ and $b$ from $B$ ($c = \min(a, b)$): end slopes, deflection under the load, and maximum deflection
> $$\theta_A = \frac{Pb(L^2 - b^2)}{6LEI}, \qquad \theta_B = \frac{Pa(L^2 - a^2)}{6LEI}, \qquad \delta_{\text{load}} = \frac{Pa^2 b^2}{3LEI}$$ $$\delta_{\max} = \frac{Pc(L^2 - c^2)^{3/2}}{9\sqrt{3}\,LEI} \quad \text{at } x_m = \sqrt{\frac{L^2 - c^2}{3}} \text{ from the far support.}$$

> [!question]- DBF8. Overhanging beam (main span $L$, overhang $a$) with a downward tip load $P$: slope at overhang support $B$, tip deflection $\delta_{\text{tip}}$, and upward midspan deflection $\delta_{\text{mid}}$
> $$\theta_B = \frac{PaL}{3EI}, \qquad \delta_{\text{tip}} = \frac{Pa^2(L + a)}{3EI}, \qquad \delta_{\text{mid (up)}} = \frac{PaL^2}{16EI}$$

> [!question]- DBF9. Fixed-fixed beam end moments and maximum deflections for (a) central load $P$, (b) uniform load $w$, and (c) off-centre load $P$ at $a$ from $A$ ($b = L - a$)
> Central load $P$: $$M_{\text{end}} = \frac{PL}{8}, \quad \delta_{\max} = \frac{PL^3}{192EI}$$ Uniform load $w$: $$M_{\text{end}} = \frac{wL^2}{12}, \quad \delta_{\max} = \frac{wL^4}{384EI}$$ Off-centre load $P$: $$M_A = \frac{Pab^2}{L^2}, \quad M_B = \frac{Pa^2 b}{L^2}$$

> [!question]- DBF10. Propped cantilever under uniform load $w$: prop reaction $R_B$, wall shear $R_A$, wall moment $M_A$, and maximum deflection $\delta_{\max}$
> $$R_B = \frac{3wL}{8}, \qquad R_A = \frac{5wL}{8}, \qquad M_A = \frac{wL^2}{8}, \qquad \delta_{\max} \approx \frac{wL^4}{185EI} \approx 0.00542\frac{wL^4}{EI}$$ at $0.4215L$ from the prop.

> [!question]- DBF11. Three-moment equation for a continuous beam of constant $EI$ on rigid supports $A, B, C$ (with uniform-load and central-load loading terms)
> $$M_A L_1 + 2M_B(L_1 + L_2) + M_C L_2 = -\frac{6A_1\bar{a}_1}{L_1} - \frac{6A_2\bar{b}_2}{L_2}$$ with $\dfrac{6A\bar{a}}{L} = \dfrac{wL^3}{4}$ (uniform load) and $\dfrac{3PL^2}{8}$ (central point load), hogging moment negative.

> [!question]- DBF12. Castigliano's second theorem for bending deflection, close-coiled helical spring deflection $\delta_{\text{spring}}$, and impact factor $n$ for a weight dropped from height $h$
> $$\Delta_i = \frac{\partial U}{\partial P_i} = \int_0^L \frac{M}{EI}\frac{\partial M}{\partial P_i}\,dx, \qquad \delta_{\text{spring}} = \frac{8PD^3 N}{Gd^4}$$ $$n = 1 + \sqrt{1 + \frac{2h}{\Delta_{\text{st}}}}, \qquad \Delta_{\max} = n\Delta_{\text{st}}, \qquad \sigma_{\max} = n\sigma_{\text{st}}$$


## Problems with fresh numbers

### DBP1

A simply supported beam of span $L = 9$ m carries a downward point load $P = 48$ kN at $a = 2.0$ m from the left support $A$ ($b = 7.0$ m from $B$). The flexural rigidity is $EI = 15000$ $\text{kN}\cdot\text{m}^2$. Take upward deflection $v$ and counterclockwise slope $\theta$ as positive.

> [!question]- Part 1. Find the signed slope at the left support $\theta_A$ and right support $\theta_B$ in radians.
> **Hint**
>
> $\theta_A = -\dfrac{Pb(L^2 - b^2)}{6LEI}$ and $\theta_B = +\dfrac{Pa(L^2 - a^2)}{6LEI}$.
>
> **Work**
>
> $\theta_A = -\dfrac{(48)(7.0)(9^2 - 7.0^2)}{6(9)(15000)} = -0.013274\text{ rad}$; $\theta_B = \dfrac{(48)(2.0)(9^2 - 2.0^2)}{6(9)(15000)} = 0.009126\text{ rad}$.
>
> **Answer:** $theta_A = -0.013274$ rad; $theta_B = 0.009126$ rad

> [!question]- Part 2. Find the signed deflection under the load $v_{\text{load}}$ and the maximum signed deflection $v_{\max}$ in mm.
> **Hint**
>
> $v_{\text{load}} = -\dfrac{Pa^2 b^2}{3LEI}$ and $v_{\max} = -\dfrac{Pa(L^2 - a^2)^{3/2}}{9\sqrt{3}\,LEI}$ (since $a < b$), occurring at $x_m = L - \sqrt{(L^2 - a^2)/3}$.
>
> **Work**
>
> $v_{\text{load}} = -1000\,\dfrac{(48)(2.0)^2(7.0)^2}{3(9)(15000)} = -23.230\text{ mm}$; $x_m = 3.934\text{ m}$, $v_{\max} = -30.823\text{ mm}$.
>
> **Answer:** $v_load = -23.230$ mm; $v_max = -30.823$ mm

### DBP2

A cantilever beam of total length $L = 6.0$ m carries a downward point load $P = 10$ kN at its free end. The inner half next to the fixed wall ($L/2 = 3.00$ m) has flexural rigidity $3EI$, and the outer half has flexural rigidity $EI = 12000$ $\text{kN}\cdot\text{m}^2$.

> [!question]- Part 1. Use the moment-area theorems to find the magnitude of the slope at the free end $\theta_{\text{tip}}$ in radians.
> **Hint**
>
> Sum the three $M/EI$ areas: outer triangle $\dfrac{PL^2}{8EI}$, inner rectangle $\dfrac{PL^2}{4kEI}$, and inner top triangle $\dfrac{PL^2}{8kEI}$.
>
> **Work**
>
> $\theta_{\text{tip}} = \dfrac{PL^2}{8EI}\left(1 + \dfrac{3}{k}\right) = \dfrac{(10)(6.0)^2}{8(12000)}\left(1 + \dfrac{3}{3}\right) = 0.00750\text{ rad}$.
>
> **Answer:** $theta_tip = 0.007500$ rad

> [!question]- Part 2. Find the downward deflection at the free end $\delta_{\text{tip}}$ in mm.
> **Hint**
>
> Take moments of the three $M/EI$ areas about the free tip: $\delta_{\text{tip}} = \dfrac{PL^3}{24EI}\left(1 + \dfrac{7}{k}\right)$.
>
> **Work**
>
> $\delta_{\text{tip}} = 1000\,\dfrac{(10)(6.0)^3}{24(12000)}\left(1 + \dfrac{7}{3}\right) = 25.00\text{ mm}$.
>
> **Answer:** $delta_tip = 25.00$ mm

### DBP3

A beam rests on simple supports $A$ and $B$ spaced $L = 6.0$ m apart and overhangs support $B$ by $a = 1.5$ m to a free tip $C$, where a downward load $P = 16$ kN acts. The flexural rigidity is constant at $EI = 6000$ $\text{kN}\cdot\text{m}^2$.

> [!question]- Part 1. Find the magnitude of the slope over support $B$ ($\theta_B$) in radians.
> **Hint**
>
> The overhang transfers couple $M_B = Pa$ to simple span $AB$, giving $\theta_B = M_B L / (3EI) = PaL/(3EI)$.
>
> **Work**
>
> $M_B = (16)(1.5) = 24.0\text{ kN}\cdot\text{m}$; $\theta_B = \dfrac{(24.0)(6.0)}{3(6000)} = 0.008000\text{ rad}$.
>
> **Answer:** $theta_B = 0.008000$ rad

> [!question]- Part 2. Find the downward deflection at tip $C$ ($\delta_C$) and the upward deflection at midspan of $AB$ ($\delta_{\text{mid}}$) in mm.
> **Hint**
>
> $\delta_C = \theta_B a + \dfrac{Pa^3}{3EI} = \dfrac{Pa^2(L + a)}{3EI}$ and $\delta_{\text{mid}} = \dfrac{M_B L^2}{16EI} = \dfrac{PaL^2}{16EI}$.
>
> **Work**
>
> $\delta_C = 1000\,\dfrac{(16)(1.5)^2(6.0 + 1.5)}{3(6000)} = 15.000\text{ mm}$; $\delta_{\text{mid}} = 1000\,\dfrac{(16)(1.5)(6.0)^2}{16(6000)} = 9.000\text{ mm}$.
>
> **Answer:** $delta_C = 15.000$ mm; $delta_mid = 9.000$ mm

### DBP4

A simply supported steel beam ($E = 200$ GPa) of span $L = 8.0$ m carries a uniform load $w = 14$ kN/m (including self-weight) plus a central point load $P = 30$ kN. The maximum deflection must not exceed $L/360$.

> [!question]- Part 1. Find the allowable deflection $\delta_{\text{all}}$ in mm.
> **Hint**
>
> Convert span $L$ to mm and divide by 360.
>
> **Work**
>
> $\delta_{\text{all}} = \dfrac{1000(8.0)}{360} = 22.22\text{ mm}$.
>
> **Answer:** $delta_all = 22.22$ mm

> [!question]- Part 2. Find the minimum required second moment of area $I$ in $\text{cm}^4$.
> **Hint**
>
> Superpose midspan deflections: $EI = \dfrac{5wL^4/384 + PL^3/48}{\delta_{\text{all}}}$, then $I = EI/E$ with $E = 200\times 10^6\text{ kN/m}^2$ and $1\text{ m}^4 = 10^8\text{ cm}^4$.
>
> **Work**
>
> $EI = \dfrac{1,066.67}{22.22/1000} = 48,000.0\text{ kN}\cdot\text{m}^2$; $I = \dfrac{48,000.0}{200\times 10^6}\times 10^8 = 24,000.0\text{ cm}^4$.
>
> **Answer:** $I = 24,000.0$ cm^4

### DBP5

A cantilever beam of span $L = 6.5$ m is propped at its free end $B$ by a rigid roller support. It carries a uniform load $w = 14$ kN/m over the full span, with constant $EI = 30000$ $\text{kN}\cdot\text{m}^2$.

> [!question]- Part 1. Find the prop reaction $R_B$ (kN) and the magnitude of the fixed-wall bending moment $M_A$ ($\text{kN}\cdot\text{m}$).
> **Hint**
>
> Compatibility at the prop gives $R_B L^3/(3EI) = wL^4/(8EI)$, so $R_B = 3wL/8$ and $M_A = wL^2/2 - R_B L = wL^2/8$.
>
> **Work**
>
> $R_B = \dfrac{3(14)(6.5)}{8} = 34.12\text{ kN}$; $M_A = \dfrac{(14)(6.5)^2}{8} = 73.94\text{ kN}\cdot\text{m}$.
>
> **Answer:** $R_B = 34.12$ kN; $M_A = 73.94$ kN*m

> [!question]- Part 2. Find the maximum downward deflection $\delta_{\max}$ in mm.
> **Hint**
>
> $\delta_{\max} = 0.005416\,\dfrac{wL^4}{EI}$ (occurring at $0.4215L$ from the prop).
>
> **Work**
>
> $\delta_{\max} = 1000(0.005416)\,\dfrac{(14)(6.5)^4}{30000} = 4.51\text{ mm}$.
>
> **Answer:** $delta_max = 4.512$ mm

### DBP6

A fixed-fixed beam of span $L = 6$ m has constant flexural rigidity $EI = 25000$ $\text{kN}\cdot\text{m}^2$. Consider two separate load cases: Case 1 is a central load $P_1 = 56$ kN; Case 2 is an off-centre load $P_2 = 42$ kN placed $a = 1.5$ m from end $A$ ($b = 4.5$ m from end $B$).

> [!question]- Part 1. For Case 1 (central load), find the fixed-end moment magnitude $M_{\text{end}}$ ($\text{kN}\cdot\text{m}$) and the maximum downward deflection $\delta_{\max}$ (mm).
> **Hint**
>
> For a fixed-fixed beam with central load $P_1$, $M_{\text{end}} = P_1 L/8$ and $\delta_{\max} = P_1 L^3/(192EI)$.
>
> **Work**
>
> $M_{\text{end}} = \dfrac{(56)(6)}{8} = 42.00\text{ kN}\cdot\text{m}$; $\delta_{\max} = 1000\,\dfrac{(56)(6)^3}{192(25000)} = 2.52\text{ mm}$.
>
> **Answer:** $M_end = 42.00$ kN*m; $delta_max = 2.520$ mm

> [!question]- Part 2. For Case 2 (off-centre load), find the fixed-end moment magnitudes $M_A$ and $M_B$ in $\text{kN}\cdot\text{m}$.
> **Hint**
>
> $M_A = \dfrac{P_2 a b^2}{L^2}$ and $M_B = \dfrac{P_2 a^2 b}{L^2}$ (the support nearer the load takes the larger moment).
>
> **Work**
>
> $M_A = \dfrac{(42)(1.5)(4.5)^2}{6^2} = 35.44\text{ kN}\cdot\text{m}$; $M_B = \dfrac{(42)(1.5)^2(4.5)}{6^2} = 11.81\text{ kN}\cdot\text{m}$.
>
> **Answer:** $M_A = 35.44$ kN*m; $M_B = 11.81$ kN*m

### DBP7

A continuous beam of constant $EI$ rests on three rigid simple supports $A$, $B$, and $C$ with spans $L_1 = 4$ m and $L_2 = 6$ m. A uniform load $w = 10$ kN/m acts across both spans.

> [!question]- Part 1. Use the three-moment equation to find the signed bending moment $M_B$ over the interior support $B$ in $\text{kN}\cdot\text{m}$ (hogging negative).
> **Hint**
>
> With $M_A = M_C = 0$, $2M_B(L_1 + L_2) = -\dfrac{wL_1^3}{4} - \dfrac{wL_2^3}{4}$.
>
> **Work**
>
> $2M_B(4 + 6) = -\dfrac{(10)(4)^3}{4} - \dfrac{(10)(6)^3}{4} \Rightarrow M_B = -35.00\text{ kN}\cdot\text{m}$.
>
> **Answer:** $M_B = -35.00$ kN*m

> [!question]- Part 2. Find the left end reaction $R_A$ and the interior support reaction $R_B$ in kN.
> **Hint**
>
> $R_A = \dfrac{wL_1}{2} + \dfrac{M_B}{L_1}$, $R_C = \dfrac{wL_2}{2} + \dfrac{M_B}{L_2}$, and $R_B = w(L_1 + L_2) - R_A - R_C$.
>
> **Work**
>
> $R_A = \dfrac{(10)(4)}{2} + \dfrac{-35.00}{4} = 11.25\text{ kN}$; $R_C = 24.17\text{ kN}$; $R_B = 10(4 + 6) - 11.25 - 24.17 = 64.58\text{ kN}$.
>
> **Answer:** $R_A = 11.25$ kN; $R_B = 64.58$ kN

### DBP8

A weight $W = 250$ N falls through a free-fall height $h = 90$ mm onto the midpoint of a simply supported steel beam ($E = 200$ GPa) of span $L = 1.5$ m. The rectangular cross-section is $b = 50$ mm wide by $h_b = 80$ mm deep. Neglect the mass of the beam.

> [!question]- Part 1. Find the static deflection $\Delta_{\text{st}}$ (mm) and the impact factor $n$.
> **Hint**
>
> $I = bh_b^3/12$, $\Delta_{\text{st}} = WL^3/(48EI)$ in mm, and $n = 1 + \sqrt{1 + 2h/\Delta_{\text{st}}}$.
>
> **Work**
>
> $I = 2,133,333\text{ mm}^4$; $\Delta_{\text{st}} = \dfrac{(250)(1,500)^3}{48(200{,}000)(2,133,333)} = 0.0412\text{ mm}$; $n = 1 + \sqrt{1 + \dfrac{2(90)}{0.0412}} = 67.11$.
>
> **Answer:** $Delta_st = 0.04120$ mm; $n = 67.11$

> [!question]- Part 2. Find the maximum dynamic deflection $\Delta_{\max}$ (mm) and maximum bending stress $\sigma_{\max}$ (MPa).
> **Hint**
>
> $\sigma_{\text{st}} = (WL/4)/S$ with $S = bh_b^2/6$; then $\Delta_{\max} = n\Delta_{\text{st}}$ and $\sigma_{\max} = n\sigma_{\text{st}}$.
>
> **Work**
>
> $\sigma_{\text{st}} = 1.758\text{ MPa}$; $\Delta_{\max} = (67.11)(0.0412) = 2.76\text{ mm}$; $\sigma_{\max} = (67.11)(1.758) = 118.0\text{ MPa}$.
>
> **Answer:** $Delta_max = 2.765$ mm; $sigma_max = 118.0$ MPa


## Terms

> [!question]- DBT1. Elastic curve, deflection $v(x)$, and slope $\theta(x)$
> The elastic curve is the deflected neutral axis of a beam under transverse load. Deflection $v(x)$ is the transverse displacement of the axis (upward positive here), and slope $\theta(x) = dv/dx$ is the tangent angle in radians.

> [!question]- DBT2. Flexural rigidity ($EI$)
> The product of elastic modulus $E$ and neutral-axis second moment of area $I$, in $\text{kN}\cdot\text{m}^2$ or $\text{N}\cdot\text{mm}^2$. Deflection varies inversely with $EI$, so doubling $E$ or $I$ halves every deflection.

> [!question]- DBT3. Inflection point (point of contraflexure)
> A point along the elastic curve where bending moment $M = 0$ and changes sign, reversing curvature between sagging ($M > 0$, concave up) and hogging ($M < 0$, concave down).

> [!question]- DBT4. Boundary conditions vs. continuity conditions
> Boundary conditions specify known values at supports ($v = 0$ at pins and rollers; $v = 0$ and $\theta = 0$ at fixed ends). Continuity conditions equate $v$ and $\theta$ across junctions between load intervals to solve for integration constants.

> [!question]- DBT5. Macaulay (singularity) bracket $\langle x - a \rangle^n$
> A piecewise function equal to $(x - a)^n$ for $x \ge a$ and $0$ for $x < a$. It lets a single moment equation cover the whole span so only two constants $C_1, C_2$ are needed.

> [!question]- DBT6. Tangential deviation ($t_{B/A}$)
> The vertical distance of point $B$ on the elastic curve from the tangent line drawn at point $A$. It is measured from a tangent rather than the original axis, and in general $t_{B/A} \ne t_{A/B}$.

> [!question]- DBT7. Principle of superposition
> The rule that the slope or deflection caused by several loads acting together equals the sum of the slopes or deflections caused by each load acting alone on the same supports, valid only for linear elastic material and small slopes.

> [!question]- DBT8. Conjugate beam
> A fictitious beam of the same length as the real beam, loaded with the real $M/EI$ diagram, whose shear equals the real slope and whose bending moment equals the real deflection (with fixed ends swapped to free ends and interior supports swapped to hinges).

> [!question]- DBT9. Statically indeterminate beam and compatibility condition
> A beam with more unknown reactions than static equilibrium equations (such as a propped cantilever, fixed-fixed beam, or continuous beam). A compatibility condition enforces the known slope or deflection at a redundant support to supply the extra equation.

> [!question]- DBT10. Impact factor ($n$) and dummy load ($Q$)
> The impact factor $n = \Delta_{\max}/\Delta_{\text{st}} = \sigma_{\max}/\sigma_{\text{st}}$ scales static beam response for a falling weight. A dummy load $Q$ is a fictitious force (or couple) placed where no real load acts in Castigliano's theorem and set to zero after differentiating.


## Theory check

> [!question]- DBC1. On a simply supported beam carrying an off-centre point load, is the maximum deflection directly under the load? Where does it actually occur?
> No. Maximum deflection occurs where the slope is zero ($dv/dx = 0$), which lies in the longer segment between the load and midspan at $x_m = \sqrt{(L^2 - c^2)/3}$ from the far support (never farther than $0.077L$ from midspan).

> [!question]- DBC2. A rectangular beam is replaced by one of half the width and double the depth. How do its deflection and bending stress change?
> $I = bh^3/12$ becomes $(b/2)(2h)^3/12 = 4I$, so deflection drops to one-quarter. Section modulus $S = bh^2/6$ becomes $(b/2)(2h)^2/6 = 2S$, so bending stress drops to one-half.

> [!question]- DBC3. When can you add the maximum deflections of two separate loads directly, and when does adding maxima overestimate the true maximum?
> You can add maxima directly only when both loads reach their peak deflection at the same $x$ (such as a uniform load and a central point load on a simple span). If their peaks occur at different points, adding the individual maxima overestimates the true maximum.

> [!question]- DBC4. In Macaulay's method, why must a uniform load that stops before the right end of the beam be continued to the end and then cancelled?
> A Macaulay bracket $\langle x - a \rangle^n$ turns on at $a$ and stays active to the right end of the beam. To switch a uniform load off at $x = c$, you continue $-\frac{w}{2}\langle x - a \rangle^2$ to the end and add $+\frac{w}{2}\langle x - c \rangle^2$ from $c$ onward.

> [!question]- DBC5. For the same span $L$ and total load $W$, how does fixing both ends change the maximum deflection compared to simple supports?
> Fixing both ends reduces the central-load deflection to $1/4$ of the simple-beam value ($WL^3/192EI$ vs. $WL^3/48EI$) and reduces the uniform-load deflection to $1/5$ ($WL^3/384EI$ vs. $5WL^3/384EI$).

> [!question]- DBC6. In a two-span continuous beam with equal spans $L$ under uniform load $w$, why does the interior support carry more than the tributary share $wL$?
> Continuity over the middle support creates a hogging moment $M_B = -wL^2/8$ that pulls upward on the outer ends, reducing each end reaction to $3wL/8$ and increasing the interior support reaction to $R_B = 5wL/4$ (25% more than $wL$).

> [!question]- DBC7. Why does Castigliano's theorem require a dummy load $Q$ at a point with no real load, and what goes wrong if you set $Q = 0$ before differentiating?
> Castigliano's theorem differentiates strain energy with respect to a force at the desired point; without a force symbol there is nothing to differentiate with respect to. Setting $Q = 0$ before differentiating destroys the $\partial M/\partial Q$ moment-arm term and gives zero.

> [!question]- DBC8. What is the impact factor $n$ for a suddenly applied load ($h = 0$), and why does $EI\,v'' = M$ neglect shear deflection for slender beams?
> At $h = 0$, $n = 1 + \sqrt{1 + 0} = 2$, doubling static deflection and stress. For a rectangular steel cantilever, $\delta_s/\delta_b = 0.78(h/L)^2$, which is under $1\%$ when $L/h \ge 10$, so bending dominates in slender beams.
