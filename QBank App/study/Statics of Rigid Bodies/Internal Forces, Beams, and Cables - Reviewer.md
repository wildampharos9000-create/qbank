---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)"
subject: Statics of Rigid Bodies
topic: "Statics: force systems & equilibrium"
drill: stat-internal-forces-beams-and-cables
board-subject: MESL
tags:
  - statics-of-rigid-bodies
  - internal-forces
  - beams
  - cables
  - reviewer
---

# Internal Forces, Beams, and Cables - Reviewer

> [!abstract] What this lesson asks for
> - Find internal normal force $N$, shear force $V$, and bending moment $M$ at a cross section using the method of sections and the 2D beam sign convention.
> - Build shear force and bending moment diagrams (SFD/BMD), locate zero shear for interior $M_{\max}$, and apply standard beam formulas for fast board checks.
> - Use differential relations ($dV/dx = w$, $dM/dx = V$) and jump rules for point loads and concentrated couples.
> - Solve flexible cables carrying concentrated point loads with constant horizontal component $F_H$.
> - Solve parabolic cables (uniform horizontal load, or self-weight with $L/d > 10$) and catenary cables (self-weight along arc length with $L/d \le 10$).

Full treatment, derivations, and every worked step: [[Internal Forces, Beams, and Cables]].

## 1. Terms

- **Method of sections:** Passing an imaginary plane perpendicular to a member axis to expose internal forces and moments at the cross-section centroid $C$ as external loads on an isolated segment.
- **Normal force ($N$):** The internal force component perpendicular to the cut face that prevents axial translation. Positive $N$ pulls away from the cut (tension).
- **Shear force ($V$):** The internal force component tangent to the cut face that prevents transverse sliding. Positive $V$ acts downward on a right-hand cut face or upward on a left-hand cut face (clockwise segment rotation).
- **Bending moment ($M$):** The internal couple moment about an axis in the cut plane that resists bending. Positive $M$ bends the beam concave upward (sagging: compression on top, tension on bottom).
- **Torsional moment ($M_y$ or $T$):** In 3D members, the internal couple moment about the axis perpendicular to the cut face that resists twisting.
- **Shear force diagram (SFD) and bending moment diagram (BMD):** Plots of $V(x)$ and $M(x)$ along the beam length $L$, with positive values above the axis and negative values below.
- **Flexible, inextensible cable:** A cable with zero bending resistance ($M = 0$) and constant length, so every internal force is pure axial tension $T$ tangent to the curve.
- **Horizontal tension component ($F_H$ or $H$):** The horizontal component of cable tension ($T\cos\theta$). Under vertical loads only, it stays constant across the entire span.
- **Parabolic cable:** The shape formed by a cable carrying a load distributed uniformly along the horizontal projection $x$ (such as a suspension bridge deck or suspended pipe).
- **Catenary cable:** The curve formed by a uniform cable carrying its own weight per unit arc length $s$. Board convention uses the catenary equations whenever $L/d \le 10$.
- **Directrix coordinate ($y$):** In Capote & Mandawe's catenary convention, vertical height measured upward from a horizontal line at distance $c = H/w$ (minimum clearance) below the lowest point, so $y = c + d$.

![[stat-5-01.png|420]]
*Standard 2D beam sign convention for positive $N$, $V$, $M$ (left) and 3D cross-section resultants at centroid $C$ (right). Adapted from Hibbeler Figs. 7-2 and 7-3.*

## 2. Formulas

### 2D internal loadings and differential beam relations

For an isolated segment cut at centroid $C$:

$$\sum F_x = 0 \to N, \qquad \sum F_y = 0 \to V, \qquad \sum M_C = 0 \to M$$

With $w(x)$ positive upward (so gravity loads give $w(x) = -w_0$):

$$\frac{dV}{dx} = w(x), \qquad \Delta V = \int_{x_1}^{x_2} w(x),dx, \qquad \Delta V_{\text{point}} = +F_{\uparrow}$$

$$\frac{dM}{dx} = V(x), \qquad \Delta M = \int_{x_1}^{x_2} V(x),dx, \qquad \Delta M_{\text{couple}} = +M_{0,\text{CW}}$$

Here $x$ is measured from the left end, $w$ is in $\text{N/m}$ or $\text{kN/m}$, $V$ and $F$ are in $\text{N}$ or $\text{kN}$, and $M$ and $M_0$ are in $\text{N}\cdot\text{m}$ or $\text{kN}\cdot\text{m}$. If $w$ has degree $n$, then $V$ has degree $n+1$ and $M$ has degree $n+2$.

![[stat-5-02.png|420]]
*Shear and bending moment diagrams for a central point load (left) and a triangular distributed load peaking at $V = 0$ (right). Adapted from Hibbeler Figs. 7-11 and 7-12.*

![[stat-5-03.png|420]]
*Differential beam element establishing $dV/dx = w(x)$, $dM/dx = V$, and jump rules (left), with graphical area construction (right). Adapted from Hibbeler Figs. 7-13, 7-14, and 7-16.*

### Standard beam cases (span $L$)

| Beam & Loading | Reactions | $\lvert V_{\max} \rvert$ & Location | $\lvert M_{\max} \rvert$ & Location |
| :---- | :---- | :---- | :---- |
| Simply supported, UDL $w$ | $R_A = R_B = wL/2$ | $wL/2$ at supports | $+wL^2/8$ at $x = L/2$ |
| Simply supported, center $P$ | $R_A = R_B = P/2$ | $P/2$ everywhere | $+PL/4$ at $x = L/2$ |
| Simply supported, offset $P$ at $(a, b)$ | $R_A = Pb/L$, $R_B = Pa/L$ | $\max(R_A, R_B)$ | $+Pab/L$ under $P$ |
| Cantilever, tip load $P$ | $R = P$, $M = PL$ | $P$ everywhere | $-PL$ at fixed wall |
| Cantilever, full UDL $w$ | $R = wL$, $M = wL^2/2$ | $wL$ at fixed wall | $-wL^2/2$ at fixed wall |
| Cantilever, triangular ($0 \to w_0$ wall) | $R = w_0 L/2$, $M = w_0 L^2/6$ | $w_0 L/2$ at fixed wall | $-w_0 L^2/6$ at fixed wall |

### Cables under concentrated loads

$$T\cos\theta = F_H = H = \text{constant}, \qquad T_i = \frac{F_H}{\cos\theta_i} = \sqrt{F_H^2 + V_i^2}$$

Maximum tension occurs in the steepest segment (largest $\theta$ and largest vertical shear $V_i$).

![[stat-5-04.png|420]]
*Multi-segment cable under discrete vertical loads (left) and parabolic suspension cable with span $L$, sag $d$, and lowest-point tension $H$ (right). Adapted from Hibbeler Fig. 7-19.*

### Parabolic cables (uniform horizontal load $w_0$, or self-weight with $L/d > 10$)

Origin at the lowest point: $y = \dfrac{w_0}{2H}x^2 = \dfrac{4d}{L^2}x^2$. For symmetrical supports (span $L$, sag $d$):

$$H = \frac{w_0 L^2}{8d}, \qquad T_{\max} = \sqrt{H^2 + \left(\frac{w_0 L}{2}\right)^2}$$

$$S_{\text{approx}} \approx L + \frac{8d^2}{3L} - \frac{32d^4}{5L^3} \qquad (d/L \le 0.1)$$

$$S_{\text{exact}} = \frac{L}{2}\left[\sqrt{1 + m^2} + \frac{1}{m}\ln!\left(m + \sqrt{1 + m^2}\right)\right], \qquad m = \frac{4d}{L}$$

For unsymmetrical supports ($x_1 + x_2 = L$, sags $d_1, d_2$): $H = \dfrac{w_0 x_1^2}{2d_1} = \dfrac{w_0 x_2^2}{2d_2}$, so $\dfrac{x_1}{\sqrt{d_1}} = \dfrac{x_2}{\sqrt{d_2}}$, $T_{A,B} = \sqrt{(w_0 x_{1,2})^2 + H^2}$, and $S = S_1 + S_2$.

### Catenary cables (self-weight $w$ per arc length, $L/d \le 10$)

Using the directrix origin ($y = c + d$, where $c = H/w$, and $s$ is half-length for symmetrical supports):

$$y = c\cosh!\left(\frac{x}{c}\right), \qquad s = c\sinh!\left(\frac{x}{c}\right), \qquad s^2 = y^2 - c^2$$

$$H = wc, \qquad T = wy = w(c + d), \qquad x = c\ln!\left(\frac{s + y}{c}\right)$$

Hibbeler's vertex origin uses $y_{\text{Hib}} = y - c = c[\cosh(x/c) - 1]$. Closed-form shortcuts (no iteration):

- Given $2s$ and $T_{\max}$: $y = T_{\max}/w$, then $c = \sqrt{y^2 - s^2}$.
- Given $2s$ and $d$: $c = \dfrac{s^2 - d^2}{2d}$, then $y = c + d$ and $T_{\max} = wy$.

![[stat-5-05.png|420]]
*Catenary geometry comparing Capote's directrix coordinate $y = c + d$ to Hibbeler's vertex origin (left), and parabolic-vs-catenary deviation versus $L/d$ (right).*

## 3. Worked answers

**1. Internal loadings across a point load** *(Hibbeler Ex. 7.1)* Given: $9\text{ m}$ simply supported beam, $6\text{ kN}$ downward at $3\text{ m}$ from pin $A$, $9\text{ kN}\cdot\text{m}$ CCW couple at roller $D$. Find $N, V, M$ just left ($B$) and just right ($C$) of the $6\text{ kN}$ load.

- $A_y = (9\ \text{kN}\cdot\text{m} + 6\ \text{kN}\times 6\ \text{m}) / 9\ \text{m} = 5.00\ \text{kN}$
- At $B$ (left segment): $N_B = 0$, $V_B = 5.00\ \text{kN}$, $M_B = (5.00\ \text{kN})(3\ \text{m}) = 15.0\ \text{kN}\cdot\text{m}$
- At $C$ (left segment): $N_C = 0$, $V_C = 5.00\ \text{kN} - 6\ \text{kN} = -1.00\ \text{kN}$, $M_C = (5.00\ \text{kN})(3\ \text{m}) = 15.0\ \text{kN}\cdot\text{m}$
- $\boxed{B:\ N_B = 0,\ V_B = 5.00\ \text{kN},\ M_B = 15.0\ \text{kN}\cdot\text{m};\quad C:\ N_C = 0,\ V_C = -1.00\ \text{kN},\ M_C = 15.0\ \text{kN}\cdot\text{m}}$

**2. Cantilever with triangular load** *(Hibbeler Ex. 7.2)* Given: $3\text{ m}$ cantilever fixed at $A$, free at $B$, downward load $1200\ \text{N/m}$ at $A$ to $0$ at $B$. Find $N_C, V_C, M_C$ at midpoint $C$ ($1.5\text{ m}$ from $B$).

- $w_C = (1200\ \text{N/m})(1.5\ \text{m} / 3\ \text{m}) = 600\ \text{N/m}$
- $R_{BC} = \frac{1}{2}(600\ \text{N/m})(1.5\ \text{m}) = 450\ \text{N}$ at $0.5\ \text{m}$ right of $C$
- $N_C = 0$, $V_C = 450\ \text{N}$, $M_C = -(450\ \text{N})(0.5\ \text{m}) = -225\ \text{N}\cdot\text{m}$
- $\boxed{N_C = 0,\ V_C = 450\ \text{N},\ M_C = -225\ \text{N}\cdot\text{m}}$

**3. Maximum moment under a triangular load** *(Hibbeler Ex. 7.7)* Given: $9\text{ m}$ simply supported beam, downward load $0$ at $A$ ($x = 0$) to $6\ \text{kN/m}$ at $B$ ($x = 9\text{ m}$). Find $M_{\max}$.

- $W = \frac{1}{2}(9\ \text{m})(6\ \text{kN/m}) = 27.0\ \text{kN}$ at $x = 6\ \text{m}$
- $B_y = (27.0\ \text{kN})(6\ \text{m}) / 9\ \text{m} = 18.0\ \text{kN}$, $A_y = 27.0 - 18.0 = 9.00\ \text{kN}$
- $V(x) = 9 - x^2/3 = 0 \implies x_0 = \sqrt{27} = 5.196\ \text{m}$
- $M_{\max} = 9(5.196) - (5.196)^3/9 = 31.18\ \text{kN}\cdot\text{m}$
- $\boxed{M_{\max} = 31.2\ \text{kN}\cdot\text{m}\text{ at }x = 5.20\ \text{m}}$

**4. Overhanging beam SFD/BMD by areas** *(Hibbeler Ex. 7.9)* Given: $6\text{ m}$ beam, pin $A$ ($x = 0$), roller $B$ ($x = 4\text{ m}$), free tip $C$ ($x = 6\text{ m}$), downward $4\ \text{kN/m}$ UDL on $BC$. Find $V$ and $M$ peaks.

- $W_{BC} = (4\ \text{kN/m})(2\ \text{m}) = 8.00\ \text{kN}$ at $x = 5\ \text{m}$
- $B_y = (8.00\ \text{kN})(5\ \text{m}) / 4\ \text{m} = 10.0\ \text{kN}\ (\uparrow)$, $A_y = 8.00 - 10.0 = -2.00\ \text{kN}\ (\downarrow)$
- $M_B = 0 + (-2.00\ \text{kN})(4\ \text{m}) = -8.00\ \text{kN}\cdot\text{m}$
- $M_C = -8.00\ \text{kN}\cdot\text{m} + \frac{1}{2}(+8.00\ \text{kN})(2\ \text{m}) = 0\ \text{kN}\cdot\text{m}$
- $\boxed{V_{\max} = +8.00\ \text{kN}\text{ at }B^+,\quad M_{\min} = -8.00\ \text{kN}\cdot\text{m}\text{ at }B}$

**5. Cable with discrete point loads** *(Hibbeler Ex. 7.11)* Given: level supports $A, E$ ($18\text{ m}$ apart); downward loads $4\text{ kN}$ at $B$ ($x = 3\text{ m}$), $15\text{ kN}$ at $C$ ($x = 8\text{ m}$, sag $y_C = 12\text{ m}$), $3\text{ kN}$ at $D$ ($x = 16\text{ m}$). Find $F_H$, $T_{\max}$, $y_B$, and $y_D$.

- $A_y = (4\times 15 + 15\times 10 + 3\times 2)/18 = 12.00\ \text{kN}$, $E_y = 22 - 12.00 = 10.00\ \text{kN}$
- $\sum M_C = 0$ (left): $F_H = (12.00\times 8 - 4\times 5)/12 = 6.333\ \text{kN}$
- $T_{\max} = T_{AB} = \sqrt{(6.333\ \text{kN})^2 + (12.00\ \text{kN})^2} = 13.57\ \text{kN}$
- $y_B = (3\ \text{m})(12.00 / 6.333) = 5.68\ \text{m}$, $y_D = (2\ \text{m})(10.00 / 6.333) = 3.16\ \text{m}$
- $\boxed{F_H = 6.33\ \text{kN},\quad T_{\max} = T_{AB} = 13.6\ \text{kN},\quad y_B = 5.68\ \text{m},\quad y_D = 3.16\ \text{m}}$

**6. Parabolic pipeline cable** *(DAY 19 Lec #21 / TH #61)* Given: $L = 100\text{ m}$, $d = 2\text{ m}$, $w_0 = 15\ \text{kg}_f/\text{m}$ horizontal. Find $T_{\max}$ and cable length $S$.

- $H = (15\ \text{kg}_f/\text{m})(100\ \text{m})^2 / [8(2\ \text{m})] = 9{,}375\ \text{kg}_f$
- $V_{\max} = (15\ \text{kg}_f/\text{m})(100\ \text{m}) / 2 = 750\ \text{kg}_f$
- $T_{\max} = \sqrt{9{,}375^2 + 750^2} = 9{,}404.95\ \text{kg}_f$ ($92.23\ \text{kN}$ with $g = 9.80665\ \text{m/s}^2$)
- $S \approx 100 + 8(2)^2/[3(100)] - 32(2)^4/[5(100)^3] = 100.1066\ \text{m}$
- $\boxed{T_{\max} = 9{,}405\ \text{kg}_f\ (92.23\ \text{kN}),\quad S = 100.11\ \text{m}}$

**7. Allowable pole spacing** *(DAY 19 Lec #22 / TH #87)* Given: $w_0 = 0.03\ \text{kg}_f/\text{m}$ horizontal, $d = 0.5\text{ m}$, limiting lowest-point tension $1250\ \text{kg}_f$, $\text{FS} = 2$. Find $L$.

- $H_{\text{allow}} = 1250\ \text{kg}_f / 2 = 625\ \text{kg}_f$
- $L = \sqrt{8(0.5\ \text{m})(625\ \text{kg}_f) / (0.03\ \text{kg}_f/\text{m})} = 288.675\ \text{m}$
- $\boxed{L = 288.68\ \text{m}}$

**8. Closed-form catenary from length and $T_{\max}$** *(DAY 19 Lec #24 / TH #4)* Given: $2s = 180\text{ m}$ ($s = 90\text{ m}$), $w = 60\ \text{N/m}$, $T_{\max} = 9000\ \text{N}$. Find $d$, $H$, and span $L$.

- $y = 9000\ \text{N} / (60\ \text{N/m}) = 150.0\ \text{m}$
- $c = \sqrt{(150.0\ \text{m})^2 - (90.0\ \text{m})^2} = 120.0\ \text{m}$
- $d = 150.0 - 120.0 = 30.0\ \text{m}$, $H = (60\ \text{N/m})(120.0\ \text{m}) = 7200\ \text{N}$
- $L = 2(120.0\ \text{m})\ln[(90.0 + 150.0)/120.0] = 240\ln(2) = 166.355\ \text{m}$
- $\boxed{d = 30.0\ \text{m},\quad H = 7200\ \text{N},\quad L = 166.36\ \text{m}}$

## 4. Traps

- **Reducing a distributed load before cutting:** Replace a UDL or triangular load with its resultant only *after* isolating the cut segment. Reducing it across the full beam first gives the wrong force and lever arm.
- **Moving a free-vector couple during sectioning:** A couple $M_0$ may slide anywhere on the whole-beam FBD to find support reactions, but it must stay at its real coordinate when cutting a section.
- **Sign of $w(x)$ in $dV/dx = w(x)$:** Upward load is positive, so downward gravity loads slope the SFD downward ($w = -w_0$).
- **Couple jump direction on the BMD:** A clockwise external couple jumps $M$ upward by $+M_0$; a counterclockwise couple jumps $M$ downward by $-M_0$.
- **Assuming $M_{\max}$ always sits at $V = 0$:** Zero shear marks smooth interior extrema only. Fixed walls and overhang supports often carry the largest $\lvert M \rvert$ where $V \ne 0$.
- **Printed unit typo in Hibbeler Ex. 7.2 (p. 347):** The book prints $M_C = -225\ \text{N}$; the true unit is $-225\ \text{N}\cdot\text{m}$.
- **Confusing $F_H$ with total cable tension $T$:** Only $F_H = T\cos\theta$ stays constant across segments. Total tension $T$ varies by segment and peaks where $\theta$ is steepest.
- **Using parabolic formulas for deep self-weighted cables ($L/d \le 10$):** Parabolic equations underpredict $T_{\max}$ (by roughly 17% at $L/d = 3$). Check $L/d$ before choosing the model.
- **Mixing vertex and directrix $y$ in catenaries:** Capote measures $y = c + d$ from the directrix; Hibbeler measures $y_{\text{Hib}} = c[\cosh(x/c) - 1]$ from the lowest point.
- **Symbol overloading of $S$ in Capote & Mandawe (pp. 346-349):** On p. 346 (parabolic), $S$ is the total cable length; on p. 348 (symmetrical catenary), $S$ is the half-length ($S^2 = y^2 - c^2$), so total length is $2S$.
- **Printed $W$ in Capote & Mandawe (pp. 346-347):** Capote uses $W$ both for load intensity $w_0$ and for half-span load $w_0 L/2$ in $\tan\theta = W/H$. Keep $w_0$ for load per unit length and $w_0 L/2$ for the vertical end shear.
- **Board `kg` force units and decimal typo in DAY 19:** Board cable problems write $\text{kg/m}$ and $\text{kg}$ to mean $\text{kg}_f$; do not multiply by $9.81$ unless choices are in Newtons. Also note DAY 19 TH #50 prints $0.3\ \text{kg/m}$ while keeping the $0.03\ \text{kg/m}$ answer ($288.67\ \text{m}$).
