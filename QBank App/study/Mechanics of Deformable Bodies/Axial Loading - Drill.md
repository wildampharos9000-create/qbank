---
type: drill-set
generated: drill_to_md
drill: def-axial-loading
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Mechanics of Deformable Bodies
semester: 3rd Year - 1st Semester
topic: "Axial Loading"
companion: "[[Axial Loading - Reviewer]]"
tags:
  - drill
---
# Axial Loading - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Axial Loading - Reviewer]].

## Formulas from memory

> [!question]- ALF1. Average normal stress, elastic axial deformation of a prismatic bar, axial rigidity, and axial stiffness
> $$\sigma = \frac{N}{A}, \qquad \delta = \frac{PL}{AE}$$ Axial rigidity is $AE$, axial stiffness is $k = AE/L = P/\delta$, and flexibility is $1/k = L/(AE)$. Valid below the proportional limit and away from local load zones.

> [!question]- ALF2. Axial deformation of a stepped bar (discrete segments) and of a member with continuously varying force or section
> $$\delta = \sum_i \frac{N_i L_i}{A_i E_i}, \qquad \delta = \int_0^L \frac{N(x)}{A(x)E(x)}\,dx$$ Each $N_i$ is the signed internal axial force in segment $i$ (tension positive).

> [!question]- ALF3. Total elongation and maximum stress of a vertical prismatic bar hanging under an end load $P$ and its own weight $W = \gamma AL$
> $$\delta = \frac{PL}{AE} + \frac{WL}{2AE} = \frac{PL}{AE} + \frac{\gamma L^2}{2E}, \qquad \sigma_{\max} = \frac{P + W}{A}$$ Own weight elongates the bar as if half its weight acted at the free end; maximum stress is at the top support.

> [!question]- ALF4. Elongation of a linearly tapered round rod (end diameters $d_1$ and $d_2$) under end load $P$, and of a hanging cone under its own weight
> $$\delta_{\text{taper}} = \frac{4PL}{\pi E d_1 d_2}, \qquad \delta_{\text{cone}} = \frac{\gamma L^2}{6E}$$ A hanging cone elongates one third as much as a prismatic bar of the same length, material, and base.

> [!question]- ALF5. Minimum cross-sectional area when both allowable normal stress $\sigma_{\text{allow}}$ and allowable elongation $\delta_{\text{allow}}$ are specified
> $$A_{\min} = \max\left\{\frac{P}{\sigma_{\text{allow}} },\ \frac{PL}{E\delta_{\text{allow}} }\right\}$$ Compute both areas and use the larger value to size the rod.

> [!question]- ALF6. Load sharing, stress ratio, and elongation of a parallel compound bar of two equal-length materials
> $$P_1 = P\frac{A_1 E_1}{A_1 E_1 + A_2 E_2}, \qquad \frac{\sigma_1}{E_1} = \frac{\sigma_2}{E_2}, \qquad \delta = \frac{PL}{A_1 E_1 + A_2 E_2}$$ Load divides in proportion to axial rigidity $AE$, and the modular ratio is $E_1/E_2$.

> [!question]- ALF7. End reactions for a uniform bar fixed at both ends with load $P$ at distances $a$ from A and $b$ from B ($a+b=L$), and the displacement-method stiffness relation
> $$R_A = \frac{Pb}{L}, \qquad R_B = \frac{Pa}{L}, \qquad u = \frac{P}{k_1 + k_2}, \quad F_i = k_i u$$ with $k_i = A_i E_i / L_i$. For equal $AE$, the shorter segment carries the larger reaction.

> [!question]- ALF8. Free thermal strain, free thermal elongation, combined load-plus-temperature elongation, and $\alpha$ unit conversion
> $$\varepsilon_T = \alpha \Delta T, \qquad \delta_T = \alpha \Delta T L, \qquad \delta = \frac{PL}{AE} + \alpha \Delta T L$$ Coefficient conversion: $\alpha_{/^\circ\text{F}} = \alpha_{/^\circ\text{C}} / 1.8$.

> [!question]- ALF9. Thermal stress and force in a fully restrained bar, and thermal stress when a small expansion gap $\Delta$ closes
> $$\sigma_{\text{full}} = E\alpha \Delta T, \quad F = AE\alpha \Delta T, \qquad \sigma_{\text{gap}} = E\frac{\alpha \Delta T L - \Delta}{L}$$ For the gap case, $\sigma = 0$ if $\alpha \Delta T L \le \Delta$. Heating produces compression; cooling produces tension.

> [!question]- ALF10. Internal thermal force in parallel composite bars (same length, $\alpha_1 > \alpha_2$) and in series bars between rigid walls
> $$P_{\text{parallel}} = \frac{(\alpha_1 - \alpha_2)\Delta T}{\dfrac{1}{A_1 E_1} + \dfrac{1}{A_2 E_2}}, \qquad P_{\text{series}}\sum \frac{L_i}{A_i E_i} = \sum \alpha_i L_i \Delta T - \Delta$$ In parallel heating, member 1 (larger $\alpha$) is in compression and member 2 is in tension.

> [!question]- ALF11. Hoop stress and minimum heating temperature rise for shrinking a thin tyre (inner diameter $d$) onto a rigid wheel (diameter $D$)
> $$\sigma = \frac{E(D - d)}{d}, \qquad \Delta T = \frac{D - d}{\alpha d}$$ Circumferential strain equals diametral strain, $\varepsilon = (D - d)/d$.

> [!question]- ALF12. Theoretical stress concentration factor $K_t$, permanent plastic strain on unloading, and residual stress relation
> $$K_t = \frac{\sigma_{\max}}{\sigma_{\text{nom}} }, \qquad \varepsilon_{\text{permanent}} = \varepsilon_{\max} - \frac{\sigma_{\max}}{E}, \qquad \sigma_{\text{res}} = \sigma_{\text{loaded}} + \Delta\sigma_{\text{elastic unloading}}$$ For a plate with a central circular hole, $\sigma_{\text{nom}} = P/[(w - d)t]$.


## Problems with fresh numbers

### ALP1

A steel bar ABCD ($E = 200$ GPa) is fixed at A. Segment AB has $L_1 = 400$ mm and $A_1 = 600$ $\text{mm}^2$; BC has $L_2 = 500$ mm and $A_2 = 450$ $\text{mm}^2$; CD has $L_3 = 400$ mm and $A_3 = 300$ $\text{mm}^2$. Axial loads act as follows: 60 kN to the right at B, 60 kN to the left at C, and 40 kN to the right at D (tension and rightward displacement positive).

> [!question]- Part 1. Find the axial normal stress in segment BC in MPa (positive for tension, negative for compression).
> **Hint**
>
> Cut segment BC from the free end D: $N_{BC} = P_D - P_C$, then $\sigma_{BC} = N_{BC}/A_2$.
>
> **Work**
>
> $N_{BC} = 40 - 60 = -20.0\text{ kN}$; $\sigma_{BC} = \dfrac{(-20.0)(1000)}{ 450 } = -44.44\text{ MPa}$
>
> **Answer:** $sigma_BC = -44.44$ MPa

> [!question]- Part 2. Find the axial displacement of the free end D in mm (positive to the right, negative to the left).
> **Hint**
>
> Sum $\delta_i = N_i L_i / (A_i E)$ over segments AB, BC, and CD with $N$ in kN, $L$ in mm, $A$ in $\text{mm}^2$, and $E$ in GPa.
>
> **Work**
>
> $N_{AB} = 40.0\text{ kN}$, $N_{BC} = -20.0\text{ kN}$, $N_{CD} = 40.0\text{ kN}$; $u_D = 0.1333 + (-0.1111) + 0.2667 = 0.289\text{ mm}$
>
> **Answer:** $u_D = 0.2889$ mm

### ALP2

A vertical steel rod 60 m long and 16 mm in diameter hangs from a support and carries a 20 kN tensile load at its lower end. Take $E = 210$ GPa and weight density $\gamma = 76.5$ $\text{kN/m}^3$. Include the weight of the rod.

> [!question]- Part 1. Find the total elongation of the rod in mm.
> **Hint**
>
> Compute $A = \pi d^2/4$ and $W = \gamma A L$, then $\delta = PL/(AE) + WL/(2AE)$.
>
> **Work**
>
> $A = 201.06\text{ mm}^2$, $W = 922.9\text{ N}$; $\delta = 28.421 + 0.656 = 29.076\text{ mm}$
>
> **Answer:** $delta = 29.076$ mm

> [!question]- Part 2. Find the maximum tensile stress at the top support in MPa.
> **Hint**
>
> $\sigma_{\max} = (P + W)/A$ at the upper support.
>
> **Work**
>
> $\sigma_{\max} = \dfrac{ 20(1000) + 922.9 }{ 201.06 } = 104.06\text{ MPa}$
>
> **Answer:** $sigma_max = 104.06$ MPa

### ALP3

A solid round steel hanger 1.00 m long ($E = 200$ GPa) carries a 54 kN axial tensile load. The tensile stress must not exceed 100 MPa and the elongation must not exceed 1.1 mm. Neglect the weight of the hanger.

> [!question]- Part 1. Find the minimum required cross-sectional area in $\text{mm}^2$.
> **Hint**
>
> Check both strength $A_\sigma = P/\sigma_{\text{allow}}$ and stiffness $A_\delta = PL/(E\delta_{\text{allow}})$, and take the larger.
>
> **Work**
>
> $A_\sigma = \dfrac{ 54(1000)}{ 100 } = 540.0\text{ mm}^2$; $A_\delta = \dfrac{ 54(1.00)(1000)}{(200)(1.1)} = 245.5\text{ mm}^2$; $A_{\min} = \max(540.0, 245.5) = 540.0\text{ mm}^2$
>
> **Answer:** $A_min = 540.0$ mm^2

> [!question]- Part 2. Find the corresponding minimum rod diameter in mm.
> **Hint**
>
> $d = \sqrt{4 A_{\min} / \pi}$.
>
> **Work**
>
> $d = \sqrt{\dfrac{4(540.0)}{\pi}} = 26.22\text{ mm}$
>
> **Answer:** $d = 26.22$ mm

### ALP4

A compound bar 4.0 m long consists of a copper bar ($A_c = 250.0$ $\text{mm}^2$, $E_c = 105$ GPa) and a steel bar ($A_s = 500.0$ $\text{mm}^2$, $E_s = 210$ GPa) placed side by side between rigid end plates. The assembly is stretched by an axial load of 50 kN.

> [!question]- Part 1. Find the elongation of the compound bar in mm.
> **Hint**
>
> For parallel members of equal length, $\delta = PL / (A_c E_c + A_s E_s)$.
>
> **Work**
>
> $A_c E_c + A_s E_s = 131,250.0\text{ kN}$; $\delta = \dfrac{(50)(4.0)(1000)}{ 131,250.0 } = 1.524\text{ mm}$
>
> **Answer:** $delta = 1.524$ mm

> [!question]- Part 2. Find the tensile stress in the steel bar in MPa.
> **Hint**
>
> Find $P_s = P\, A_s E_s / (A_c E_c + A_s E_s)$, then $\sigma_s = P_s / A_s$.
>
> **Work**
>
> $P_s = 40.00\text{ kN}$; $\sigma_s = \dfrac{(40.00)(1000)}{ 500.0 } = 80.0\text{ MPa}$
>
> **Answer:** $sigma_s = 80.00$ MPa

### ALP5

A steel bar ($E = 200$ GPa) is rigidly fixed at both ends A and B. Segment AC has $A_1 = 500$ $\text{mm}^2$ and length $L_1 = 400$ mm; segment CB has $A_2 = 400$ $\text{mm}^2$ and length $L_2 = 700$ mm. An axial load of 110 kN acts at junction C towards B.

> [!question]- Part 1. Find the reaction magnitude at support A ($R_A$) in kN.
> **Hint**
>
> Use stiffnesses $k_1 = A_1 E / L_1$ and $k_2 = A_2 E / L_2$; $R_A = P k_1 / (k_1 + k_2)$.
>
> **Work**
>
> $k_1 = 250.0\text{ kN/mm}$, $k_2 = 114.3\text{ kN/mm}$; $u_C = \dfrac{ 110 }{ 250.0 + 114.3 } = 0.3020\text{ mm}$; $R_A = k_1 u_C = 75.49\text{ kN}$
>
> **Answer:** $R_A = 75.49$ kN

> [!question]- Part 2. Find the axial displacement of junction C towards B in mm.
> **Hint**
>
> $u_C = P / (k_1 + k_2)$.
>
> **Work**
>
> $u_C = \dfrac{ 110 }{ 250.0 + 114.3 } = 0.3020\text{ mm}$
>
> **Answer:** $u_C = 0.3020$ mm

### ALP6

Steel rails 15 m long are laid at 5 $^\circ$C with an expansion gap of 3.0 mm that each rail must close before contact. Take $\alpha = 11.7 \times 10^{-6}$ /$^\circ$C and $E = 200$ GPa. The temperature rises to 45 $^\circ$C.

> [!question]- Part 1. Find the temperature in $^\circ$C at which the rails just touch.
> **Hint**
>
> Set $\alpha (T_{\text{touch}} - T_1) L = \Delta$.
>
> **Work**
>
> $\Delta T_{\text{touch}} = \dfrac{ 3.0 }{(11.7 \times 10^{-6})(15 \times 1000)} = 22.09 - 5$; $T_{\text{touch}} = 22.09\ ^\circ\text{C}$
>
> **Answer:** $T_touch = 22.09$ deg C

> [!question]- Part 2. Find the compressive thermal stress in MPa at 45 $^\circ$C.
> **Hint**
>
> Compute $\delta_T = \alpha \Delta T L$, subtract the gap $\Delta$, and use $\sigma = E(\delta_T - \Delta)/L$.
>
> **Work**
>
> $\delta_T = 7.020\text{ mm} > 3.0\text{ mm}$; prevented expansion $= 4.020\text{ mm}$; $\sigma = 200\,000\,\dfrac{ 4.020 }{ 15 \times 1000} = 53.60\text{ MPa}$
>
> **Answer:** $sigma = 53.60$ MPa

### ALP7

A flat plate of width $w = 150$ mm and thickness $t = 8$ mm has a central circular hole of diameter $d = 37.5$ mm and carries a tensile load $P = 60$ kN. Use the Peterson net-section curve fit $K_t = 3.00 - 3.14(d/w) + 3.667(d/w)^2 - 1.527(d/w)^3$.

> [!question]- Part 1. Find the maximum tensile stress $\sigma_{\max}$ at the hole edge in MPa.
> **Hint**
>
> Compute $\sigma_{\text{nom}} = P / [(w - d)t]$ on the net section, then multiply by $K_t$.
>
> **Work**
>
> $d/w = 0.25$, $K_t = 2.420$; $\sigma_{\text{nom}} = \dfrac{ 60(1000)}{(150 - 37.5)(8)} = 66.67\text{ MPa}$; $\sigma_{\max} = (2.420)(66.67) = 161.4\text{ MPa}$
>
> **Answer:** $sigma_max = 161.4$ MPa

> [!question]- Part 2. If the plate is made of a brittle material with allowable stress 150 MPa, find the maximum safe tensile load in kN.
> **Hint**
>
> Set $K_t P_{\text{allow}} / [(w - d)t] = \sigma_{\text{allow}}$.
>
> **Work**
>
> $P_{\text{allow}} = \dfrac{(150)(150 - 37.5)(8)}{(2.420)(1000)} = 55.78\text{ kN}$
>
> **Answer:** $P_allow = 55.78$ kN

### ALP8

A uniform elastic-perfectly plastic steel bar of length $L = 1000$ mm, area $A = 400$ $\text{mm}^2$, and yield stress $\sigma_Y = 300$ MPa is rigidly fixed at ends A and B. An axial load $P$ acts at C, a distance $a = 350$ mm from A (so $b = 650$ mm from B), directed towards B.

> [!question]- Part 1. Find the load at first yield $P_Y$ in kN.
> **Hint**
>
> The shorter segment AC carries $R_A = P(b/L)$ and yields first when $R_A = \sigma_Y A$.
>
> **Work**
>
> $F_Y = \sigma_Y A = 120.0\text{ kN}$; $P_Y = F_Y \dfrac{L}{b} = 120.0 \times \dfrac{ 1000 }{ 650 } = 184.62\text{ kN}$
>
> **Answer:** $P_Y = 184.62$ kN

> [!question]- Part 2. Find the plastic limit load $P_p$ in kN.
> **Hint**
>
> Both segments reach $\sigma_Y A$ at the limit load: $P_p = 2\sigma_Y A$.
>
> **Work**
>
> $P_p = 2\sigma_Y A = 2(120.0) = 240.0\text{ kN}$
>
> **Answer:** $P_p = 240.0$ kN

> [!question]- Part 3. Find the residual stress in both segments in MPa after unloading completely from $P_p$ (positive for tension, negative for compression).
> **Hint**
>
> Superpose elastic unloading of $-P_p$ on the limit state: $N_{\text{res}} = \sigma_Y A - (b/L)P_p$.
>
> **Work**
>
> $\sigma_{\text{res}} = \sigma_Y - \dfrac{b}{L}(2\sigma_Y) = -\sigma_Y \dfrac{b - a}{L} = -90.00\text{ MPa}$
>
> **Answer:** $sigma_res = -90.00$ MPa


## Terms

> [!question]- ALT1. Axial member
> A structural or machine member carrying a load whose line of action coincides with the centroidal axis, so each cross-section carries a single internal normal force $N$.

> [!question]- ALT2. Saint-Venant's principle
> The observation that two statically equivalent load systems produce the same stress and strain at points sufficiently far (about one largest cross-section dimension) from the load application region.

> [!question]- ALT3. Axial rigidity ($AE$) and axial stiffness ($k$)
> Axial rigidity is the product $AE$ (force units) measuring resistance to axial strain; axial stiffness is $k = AE/L = P/\delta$ (force per unit elongation), and its reciprocal $L/(AE)$ is axial flexibility.

> [!question]- ALT4. Principle of superposition
> The total stress or deformation from combined loads equals the algebraic sum of the stresses or deformations produced by each load acting separately, valid only for linear-elastic behavior and small deformations.

> [!question]- ALT5. Compound (parallel) bar and modular ratio
> Two or more members of different materials or sections joined by rigid end connections so they deform with equal elongation; the ratio of their elastic moduli $E_1/E_2$ is the modular ratio.

> [!question]- ALT6. Statically indeterminate axial member and redundants
> A member with more unknown reactions or member forces than independent equilibrium equations; the excess unknowns are called redundants, and their count is the degree of indeterminacy.

> [!question]- ALT7. Compatibility of deformation
> The geometric condition linking member elongations enforced by supports or connections (such as zero total elongation between rigid walls, equal elongation in parallel bars, or proportional elongation along a rigid rotating bar).

> [!question]- ALT8. Expansion gap (clearance) and lack of fit
> An initial clearance $\Delta$ between a member and a support, or a member fabricated slightly too long or too short; no restraining force develops until deformation closes the gap.

> [!question]- ALT9. Theoretical stress concentration factor ($K_t$)
> The dimensionless ratio $K_t = \sigma_{\max}/\sigma_{\text{nom}}$ capturing the local elastic stress peak at a hole, notch, groove, or fillet; it depends only on geometry and loading type, not on material or overall scale.

> [!question]- ALT10. Permanent set and residual stress
> Permanent set is the plastic strain remaining after a yielded member is unloaded to zero external load; residual stress is the self-equilibrated internal stress locked in an indeterminate member after partial yielding and elastic unloading.


## Theory check

> [!question]- ALC1. Steel and aluminum bars of equal length and equal cross-sectional area are loaded in parallel between rigid plates. Which carries more load and higher stress?
> Steel carries more load and higher stress. Because both bars have equal strain ($\delta_1 = \delta_2$), stress scales with $E$ ($\sigma_1/E_1 = \sigma_2/E_2$), so steel ($E \approx 200$ GPa) takes nearly three times the stress and load of aluminum ($E \approx 70$ GPa).

> [!question]- ALC2. Does doubling the length of a steel rod rigidly fixed between two immovable walls reduce its thermal stress when heated?
> No. For a fully restrained uniform bar, $\sigma = E\alpha \Delta T$ is completely independent of length and cross-sectional area. Only reducing $E$, $\alpha$, or $\Delta T$, or introducing a gap or yielding support, lowers the thermal stress.

> [!question]- ALC3. An aluminum rod is pinned inside a steel tube of the same length ($\alpha_{\text{Al}} > \alpha_{\text{steel}}$). Which member is in tension and which is in compression when heated, and when cooled?
> On heating, aluminum tries to expand more and is held back, putting aluminum in compression and steel in tension. On cooling, aluminum tries to shrink more, putting aluminum in tension and steel in compression.

> [!question]- ALC4. Compare the own-weight elongation and maximum stress of a hanging cone against a hanging prismatic bar of the same length, material, and base area.
> Both the elongation and maximum stress of the cone are one third those of the prismatic bar: $\delta_{\text{cone}} = \gamma L^2/(6E)$ vs $\gamma L^2/(2E)$, and $\sigma_{\max} = \gamma L/3$ vs $\gamma L$ at the top support.

> [!question]- ALC5. When should the stress concentration factor $K_t$ be applied to a plate with a hole: ductile static load, brittle static load, or fatigue loading?
> Under static load, $K_t$ is usually neglected for ductile materials (local yielding redistributes the peak) but must be applied for brittle materials (such as cast iron). Under fatigue loading, stress concentration is always applied via $K_f = 1 + q(K_t - 1)$.

> [!question]- ALC6. In a thermal gap problem, why must you check $\alpha \Delta T L$ against the gap $\Delta$ before using a stress formula?
> No restraining force develops until the bar touches the support. If $\alpha \Delta T L \le \Delta$, the bar expands freely and the thermal stress is zero; only the excess $\alpha \Delta T L - \Delta$ creates stress.

> [!question]- ALC7. When an elastic-perfectly plastic bar is stretched past yield and then unloaded to zero force, what is the slope of the unloading path and does the bar return to its original length?
> No, it retains a permanent set ($\varepsilon_{\max} - \sigma_Y/E$). Unloading follows a straight line of slope $E$ parallel to the initial elastic loading line, recovering only the elastic strain $\sigma_Y/E$.

> [!question]- ALC8. How does the plastic limit load $P_p$ compare with the first-yield load $P_Y$ in a determinate member versus a statically indeterminate member?
> In a determinate axial member, $P_p = P_Y$ because the whole section yields at once. In a statically indeterminate member, $P_p > P_Y$ because after the highest-stressed part yields, additional load redistributes to the parts still elastic.
