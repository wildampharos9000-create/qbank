---
type: drill-set
generated: drill_to_md
drill: stat-internal-forces-beams-and-cables
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Statics of Rigid Bodies
semester: 2nd Year - 2nd Semester
topic: "Internal Forces, Beams, and Cables"
companion: "[[Internal Forces, Beams, and Cables - Reviewer]]"
tags:
  - drill
---
# Internal Forces, Beams, and Cables - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Internal Forces, Beams, and Cables - Reviewer]].

## Formulas from memory

> [!question]- IFBF1. Differential relations linking upward distributed load intensity $w(x)$, shear force $V(x)$, and bending moment $M(x)$
> $$\frac{dV}{dx} = w(x), \qquad \frac{dM}{dx} = V(x)$$ with $w(x)$ positive upward (so downward gravity loads give negative $dV/dx$).

> [!question]- IFBF2. Integral area rules and concentrated jump rules for SFD and BMD from left to right
> $$\Delta V = \int_{x_1}^{x_2} w(x)\,dx, \quad \Delta M = \int_{x_1}^{x_2} V(x)\,dx, \quad \Delta V_{\text{point}} = +F_{\uparrow}, \quad \Delta M_{\text{couple}} = +M_{0,\text{CW}}$$ A downward force drops $V$, and a CCW couple drops $M$.

> [!question]- IFBF3. Simply supported beam of span $L$ with full downward UDL $w$: reactions, $|V_{\max}|$, and $M_{\max}$
> $$R_A = R_B = \frac{wL}{2}, \qquad |V_{\max}| = \frac{wL}{2} \text{ (at supports)}, \qquad M_{\max} = +\frac{wL^2}{8} \text{ (at midspan)}$$

> [!question]- IFBF4. Simply supported beam of span $L$ with a single point load $P$: $M_{\max}$ at midspan and at offset distances $(a, b)$
> Center load: $$M_{\max} = +\frac{PL}{4}, \quad |V_{\max}| = \frac{P}{2}$$ Offset load ($a + b = L$): $$M_{\max} = +\frac{Pab}{L} \text{ under } P, \quad R_A = \frac{Pb}{L}, \quad R_B = \frac{Pa}{L}$$

> [!question]- IFBF5. Cantilever beam of length $L$: maximum bending moment at the fixed wall for tip load $P$, full UDL $w$, and triangular load ($0$ at tip to $w_0$ at wall)
> Tip load $P$: $M_{\max} = -PL$. Full UDL $w$: $M_{\max} = -\dfrac{wL^2}{2}$. Triangular load: $M_{\max} = -\dfrac{w_0 L^2}{6}$ (with $R_{\text{wall}} = \dfrac{w_0 L}{2}$).

> [!question]- IFBF6. Constant horizontal tension component $F_H$ and segment tension $T$ for a flexible cable carrying only vertical loads
> $$T\cos\theta = F_H = \text{constant}, \qquad T = \frac{F_H}{\cos\theta} = \sqrt{F_H^2 + V_{\text{seg}}^2}$$

> [!question]- IFBF7. Parabolic cable deflection curve $y(x)$ with origin at the lowest point
> $$y = \frac{w_0}{2H}x^2 = \frac{4d}{L^2}x^2$$ where $w_0$ is the uniform horizontal load, $H$ is lowest-point tension, $L$ is symmetrical span, and $d$ is sag.

> [!question]- IFBF8. Symmetrical parabolic cable (span $L$, sag $d$, horizontal load $w_0$): lowest-point tension $H$ and maximum support tension $T_{\max}$
> $$H = \frac{w_0 L^2}{8d}, \qquad T_{\max} = \sqrt{H^2 + \left(\frac{w_0 L}{2}\right)^2} = \frac{w_0 L}{2}\sqrt{1 + \left(\frac{L}{4d}\right)^2}$$

> [!question]- IFBF9. Total cable length $S$ of a symmetrical parabolic cable (board series approximation and exact formula)
> Series ($d/L \le 0.1$): $$S \approx L + \frac{8d^2}{3L} - \frac{32d^4}{5L^3}$$ Exact ($m = 4d/L$): $$S = \frac{L}{2}\left[\sqrt{1 + m^2} + \frac{1}{m}\ln\left(m + \sqrt{1 + m^2}\right)\right]$$

> [!question]- IFBF10. Unsymmetrical parabolic cable (horizontal distances $x_1, x_2$ from lowest point, sags $d_1, d_2$): horizontal tension $H$ and support tensions
> $$H = \frac{w_0 x_1^2}{2d_1} = \frac{w_0 x_2^2}{2d_2} \implies \frac{x_1}{\sqrt{d_1}} = \frac{x_2}{\sqrt{d_2}}, \qquad T_{A,B} = \sqrt{(w_0 x_{1,2})^2 + H^2}$$

> [!question]- IFBF11. Catenary cable equations in directrix origin ($c = H/w$, $y = c + d$): tensions, hyperbolic curves, Pythagorean relation, and horizontal distance $x$
> $$H = wc, \quad T = wy = w(c+d), \quad y = c\cosh\left(\frac{x}{c}\right), \quad s = c\sinh\left(\frac{x}{c}\right), \quad s^2 = y^2 - c^2, \quad x = c\ln\left(\frac{s+y}{c}\right)$$

> [!question]- IFBF12. Closed-form catenary parameter $c$ when half-length $s$ and sag $d$ are known (zero iteration)
> $$c = \frac{s^2 - d^2}{2d}$$ derived by substituting $y = c + d$ into $s^2 = y^2 - c^2$, followed by $y = c + d$ and $T_{\max} = wy$.


## Problems with fresh numbers

### IFBP1

A 6-m simply supported beam $AD$ (pin at $A$, roller at $D$) carries a downward point load of 6 kN at $x = 4$ m from $A$ and a 6-kN$\cdot$m counterclockwise couple moment at roller $D$.

> [!question]- Part 1. Find the internal shear force just to the left ($V_B$) and just to the right ($V_C$) of the point load in kN.
> **Hint**
>
> Sum moments about $D$ to get $A_y = (M_0 + P(L-a))/L$, then cut just left ($V_B = A_y$) and just right ($V_C = A_y - P$).
>
> **Work**
>
> $A_y = \frac{ 6 + (6)(2)}{ 6 } = 3.00\text{ kN}$. Just left: $V_B = A_y = 3.00\text{ kN}$. Just right: $V_C = 3.00 - 6 = -3.00\text{ kN}$.
>
> **Answer:** $V_B = 3.000$ kN; $V_C = -3.000$ kN

> [!question]- Part 2. Find the internal bending moment $M_B$ at the point load in kN$\cdot$m.
> **Hint**
>
> Take $\sum M_B = 0$ on the left segment of length $a$: $M_B = A_y a$.
>
> **Work**
>
> $M_B = A_y a = (3.00)(4) = 12.00\text{ kN}\cdot\text{m}$.
>
> **Answer:** $M_B = 12.00$ kN*m

### IFBP2

A 6.0-m cantilever beam $AB$ is fixed at $A$ and free at $B$, carrying a downward triangular distributed load that varies linearly from 2000 N/m at $A$ to $0$ at $B$. Consider cross section $C$ located 3.00 m from free end $B$.

> [!question]- Part 1. Find the internal shear force $V_C$ at section $C$ in N.
> **Hint**
>
> Isolate the free right segment $BC$. Find $w_C = w_0(x_f/L)$ by similar triangles, then $V_C = \frac{1}{2}w_C x_f$.
>
> **Work**
>
> $w_C = (2000)\frac{ 3.00 }{ 6.0 } = 1,000.0\text{ N/m}$, so $V_C = \frac{1}{2}(1,000.0)(3.00) = 1,500.0\text{ N}$.
>
> **Answer:** $V_C = 1,500.0$ N

> [!question]- Part 2. Find the internal bending moment $M_C$ at section $C$ in N$\cdot$m (include sign).
> **Hint**
>
> The triangular resultant on $BC$ acts at $x_f/3$ to the right of $C$, bending the cantilever concave downward ($M_C < 0$).
>
> **Work**
>
> $M_C = -V_C\left(\frac{x_f}{3}\right) = -(1,500.0)\left(\frac{ 3.00 }{3}\right) = -1,500.0\text{ N}\cdot\text{m}$.
>
> **Answer:** $M_C = -1,500.0$ N*m

### IFBP3

A 10.0-m simply supported beam $AB$ carries a downward triangular distributed load varying linearly from $0$ at $A$ ($x = 0$) to 10.5 kN/m at $B$ ($x = 10.0$ m).

> [!question]- Part 1. Find the distance $x_0$ from support $A$ where the shear force is zero (in m).
> **Hint**
>
> Find $A_y = w_0 L / 6$, write $V(x) = A_y - \frac{w_0}{2L}x^2 = 0$, and solve for $x_0 = L/\sqrt{3}$.
>
> **Work**
>
> $A_y = \frac{(10.5)(10.0)}{6} = 17.50\text{ kN}$. Setting $V(x_0) = 0$ gives $x_0 = \frac{ 10.0 }{\sqrt{3}} = 5.77\text{ m}$.
>
> **Answer:** $x_0 = 5.774$ m

> [!question]- Part 2. Find the maximum bending moment $M_{\max}$ in kN$\cdot$m.
> **Hint**
>
> Evaluate $M(x_0) = A_y x_0 - \frac{w_0}{6L}x_0^3 = \frac{w_0 L^2}{9\sqrt{3}}$.
>
> **Work**
>
> $M_{\max} = \frac{(10.5)(10.0)^2}{9\sqrt{3}} = 67.36\text{ kN}\cdot\text{m}$.
>
> **Answer:** $M_max = 67.36$ kN*m

### IFBP4

An overhanging beam $ABC$ has a pin at $A$ ($x = 0$), a roller at $B$ ($x = 5$ m), and a free overhang $BC$ of length 2.5 m carrying a downward UDL of 2 kN/m on $BC$ only.

> [!question]- Part 1. Find the upward roller reaction $B_y$ and the shear force $V_{B^-}$ just left of roller $B$ in kN.
> **Hint**
>
> Sum moments about $A$ for $B_y = W(L_1 + L_2/2)/L_1$, then $A_y = W - B_y$ (negative downward), which equals $V_{B^-}$.
>
> **Work**
>
> $W = (2)(2.5) = 5.00\text{ kN}$. $B_y = \frac{(5.00)(5 + 2.5/2)}{ 5 } = 6.25\text{ kN}$, and $V_{B^-} = A_y = 5.00 - 6.25 = -1.25\text{ kN}$.
>
> **Answer:** $B_y = 6.250$ kN; $V_B- = -1.250$ kN

> [!question]- Part 2. Find the bending moment $M_B$ at roller $B$ in kN$\cdot$m (include sign).
> **Hint**
>
> Integrate the constant shear area on $AB$: $M_B = A_y L_1 = -\frac{1}{2}w L_2^2$.
>
> **Work**
>
> $M_B = (-1.25)(5) = -6.25\text{ kN}\cdot\text{m}$.
>
> **Answer:** $M_B = -6.250$ kN*m

### IFBP5

A weightless flexible cable anchored at level supports $A$ and $E$ (15 m apart) carries vertical downward loads of 8 kN at $B$ (3 m from $A$), 20 kN at $C$ (4 m right of $B$, with sag $y_C = 10$ m), and 6 kN at $D$ (6 m right of $C$, 2 m left of $E$).

> [!question]- Part 1. Find the constant horizontal tension component $F_H$ in kN.
> **Hint**
>
> Find $A_y$ from $\sum M_E = 0$ on the whole cable, then cut at $C$ and take $\sum M_C = 0$ on left segment $ABC$.
>
> **Work**
>
> $A_y = 17.87\text{ kN}$. Cutting at $C$: $F_H = \frac{A_y(a_1+a_2) - P_B a_2}{y_C} = 9.31\text{ kN}$.
>
> **Answer:** $F_H = 9.307$ kN

> [!question]- Part 2. Find the tension $T_{AB}$ in segment $AB$ (in kN) and the sag $y_B$ at joint $B$ (in m).
> **Hint**
>
> Use $T_{AB} = \sqrt{F_H^2 + A_y^2}$ and $\tan\theta_{AB} = A_y/F_H = y_B/a_1$.
>
> **Work**
>
> $T_{AB} = \sqrt{(9.31)^2 + (17.87)^2} = 20.15\text{ kN}$; $y_B = a_1\frac{A_y}{F_H} = 5.76\text{ m}$.
>
> **Answer:** $T_AB = 20.15$ kN; $y_B = 5.759$ m

### IFBP6

A pipeline crossing a river is suspended from a steel cable stretched between level posts 120 m apart. The combined weight is 22 $\text{kg}_f$/m uniformly distributed horizontally, and the allowable sag is 2.5 m.

> [!question]- Part 1. Find the maximum cable tension $T_{\max}$ at the posts in $\text{kg}_f$.
> **Hint**
>
> Compute $H = w_0 L^2/(8d)$ and $V_{\max} = w_0 L/2$, then $T_{\max} = \sqrt{H^2 + V_{\max}^2}$.
>
> **Work**
>
> $H = \frac{(22)(120)^2}{8(2.5)} = 15,840.0\text{ kg}_f$, $V_{\max} = 1,320.0\text{ kg}_f$, so $T_{\max} = \sqrt{H^2 + V_{\max}^2} = 15,894.9\text{ kg}_f$.
>
> **Answer:** $T_max = 15,894.9$ kg_f

> [!question]- Part 2. Find the required cable length $S$ between posts in m (using the parabolic series formula).
> **Hint**
>
> Use $S \approx L + \frac{8d^2}{3L} - \frac{32d^4}{5L^3}$.
>
> **Work**
>
> $S = 120 + \frac{8(2.5)^2}{3(120)} - \frac{32(2.5)^4}{5(120)^3} = 120.14\text{ m}$.
>
> **Answer:** $S = 120.14$ m

### IFBP7

An aluminum cable weighing 0.050 $\text{kg}_f$/m (distributed horizontally) is strung between level poles with an allowable sag of 0.5 m. The limiting tension at the lowest point before applying a safety factor is 1550 $\text{kg}_f$, and the required factor of safety is $\text{FS} = 2.0$.

> [!question]- Part 1. Find the allowable horizontal tension $H_{\text{allow}}$ at the lowest point in $\text{kg}_f$.
> **Hint**
>
> Divide the limiting lowest-point tension by the factor of safety.
>
> **Work**
>
> $H_{\text{allow}} = \frac{ 1550 }{ 2.0 } = 775.0\text{ kg}_f$.
>
> **Answer:** $H_allow = 775.0$ kg_f

> [!question]- Part 2. Find the allowable pole spacing $L$ in m.
> **Hint**
>
> Solve $H_{\text{allow}} = w_0 L^2/(8d)$ for $L = \sqrt{8d H_{\text{allow}}/w_0}$.
>
> **Work**
>
> $L = \sqrt{\frac{8(0.5)(775.0)}{ 0.050 }} = 249.00\text{ m}$.
>
> **Answer:** $L = 249.00$ m

### IFBP8

A uniform cable 150 m long, weighing 75 N per linear meter along its arc, is suspended between supports at the same elevation. The maximum tension at the supports is 7,875 N.

> [!question]- Part 1. Find the cable sag $d$ (in m) and the tension at the lowest point $H$ (in N).
> **Hint**
>
> Use $s = L_{\text{cab}}/2$, $y = T_{\max}/w$, $c = \sqrt{y^2 - s^2}$, $d = y - c$, and $H = wc$.
>
> **Work**
>
> $s = 75.0\text{ m}$, $y = \frac{ 7,875 }{ 75 } = 105.00\text{ m}$, $c = \sqrt{y^2 - s^2} = 73.48\text{ m}$, $d = y - c = 31.52\text{ m}$, $H = wc = 5,511.4\text{ N}$.
>
> **Answer:** $d = 31.52$ m; $H = 5,511.4$ N

> [!question]- Part 2. Find the horizontal distance (span) $L$ between supports in m.
> **Hint**
>
> Use $x = c\ln((s+y)/c)$ and $L = 2x$.
>
> **Work**
>
> $L = 2c\ln\left(\frac{s+y}{c}\right) = 2(73.48)\ln\left(\frac{ 75.0 + 105.00 }{ 73.48 }\right) = 131.67\text{ m}$.
>
> **Answer:** $L = 131.67$ m


## Terms

> [!question]- IFBT1. Internal normal force ($N$)
> The internal force component perpendicular to a cut cross section, preventing relative axial translation (positive in tension).

> [!question]- IFBT2. Internal shear force ($V$)
> The internal force component tangent to a cut cross section, preventing relative transverse sliding between the two beam segments.

> [!question]- IFBT3. Internal bending moment ($M$) vs. torsional moment ($M_y$ or $T$)
> Bending moment acts about an axis in the cross-section plane to resist bending rotation, whereas torsional moment acts about the longitudinal axis perpendicular to the cut to resist twisting.

> [!question]- IFBT4. Standard 2D positive beam sign convention
> Positive $N$ pulls away from the cut (tension), positive $V$ tends to rotate the segment clockwise (down on a right cut face), and positive $M$ bends the beam concave upward (sagging, CCW on a right cut face).

> [!question]- IFBT5. Shear force diagram (SFD) and bending moment diagram (BMD)
> Plots of internal shear $V(x)$ and internal bending moment $M(x)$ along a beam's length $x$, with positive values above the axis, used to read peak values and locations.

> [!question]- IFBT6. Flexible, inextensible cable
> An idealized cable with zero bending resistance ($M = 0$) and constant length under load, so its internal force is purely axial tension $T$ tangent to the cable curve.

> [!question]- IFBT7. Parabolic cable
> A flexible cable carrying a load distributed uniformly along the horizontal projection $x$ (such as a bridge roadway or suspended horizontal pipe), forming $y = 4dx^2/L^2$.

> [!question]- IFBT8. Catenary cable
> A uniform heavy cable carrying only its own weight $w$ distributed uniformly along its arc length $s$, forming a hyperbolic cosine curve $y = c\cosh(x/c)$.

> [!question]- IFBT9. Catenary parameter $c$ (minimum clearance / directrix distance)
> The ratio $c = H/w$ (with units of length), representing the vertical distance from the horizontal directrix ($y = 0$) up to the cable's lowest point.

> [!question]- IFBT10. Span-to-sag board criterion ($L/d \le 10$)
> The Philippine board rule for self-weighted cables: use the exact catenary equations whenever $L/d \le 10$, and the shallow-sag parabolic approximation only when $L/d > 10$.


## Theory check

> [!question]- IFBC1. Why must you section a beam BEFORE replacing a distributed load with its single resultant force?
> Cutting through a distributed load leaves only part of it on the isolated segment; reducing the full-beam load beforehand puts the wrong force magnitude and moment arm on the cut segment.

> [!question]- IFBC2. How do $V(x)$ and $M(x)$ behave when crossing (a) a downward point load $P$ and (b) a counterclockwise couple $M_0$ from left to right?
> Across a downward point load $P$, $V$ jumps down by $-P$ while $M$ stays continuous (only its slope changes). Across a CCW couple $M_0$, $V$ stays continuous while $M$ jumps down by $-M_0$.

> [!question]- IFBC3. What is the polynomial degree ladder relating $w(x)$, $V(x)$, and $M(x)$?
> If $w(x)$ has degree $n$, then $V(x)$ has degree $n+1$ and $M(x)$ has degree $n+2$: $w = 0 \to V$ constant $\to M$ linear; $w$ constant $\to V$ linear $\to M$ parabolic; $w$ linear $\to V$ parabolic $\to M$ cubic.

> [!question]- IFBC4. Does the maximum magnitude of bending moment always occur at an interior point where $V = 0$?
> No. Zero shear locates smooth interior extrema, but on cantilevers and overhanging beams the largest $|M|$ frequently occurs at a fixed wall or overhang roller where $V \ne 0$.

> [!question]- IFBC5. On a cantilever carrying a triangular load from $0$ at the free end to $w_0$ at the fixed wall, how does the vertical wall reaction compare to the total load, and where is $M_{\max}$?
> By vertical equilibrium, the wall reaction equals the entire total load $W = \frac{1}{2}w_0 L$ (never half of it), and $|M_{\max}| = w_0 L^2/6$ occurs at the fixed wall.

> [!question]- IFBC6. In a multi-segment cable carrying vertical loads, why is $F_H$ constant while $T$ varies, and which segment has the largest tension?
> With no horizontal intermediate loads, horizontal equilibrium forces $T\cos\theta = F_H$ to stay constant everywhere; thus $T = F_H/\cos\theta$ is largest in the steepest segment (largest $\theta$ and vertical shear).

> [!question]- IFBC7. What error happens if you apply parabolic cable formulas to a deep-sag self-weighted cable ($L/d \le 10$)?
> Parabolic formulas underestimate maximum support tension $T_{\max}$ (by roughly $17\%$ at $L/d = 3$) because they ignore the extra weight per unit horizontal run on the steep outer sections.

> [!question]- IFBC8. How do Hibbeler and Capote & Mandawe differ in catenary $y$-origin and in the meaning of symbol $S$?
> Hibbeler puts $y = 0$ at the lowest point ($y_{\text{Hib}} = c[\cosh(x/c)-1]$), while Capote puts $y = 0$ at the directrix $c$ below it ($y = c+d$). Capote also uses $S$ for total parabolic length but for half catenary length ($S^2 = y^2 - c^2$).
