---
type: drill-set
generated: drill_to_md
drill: ipe-pipe-stress-and-flexibility
area: Power and Industrial Plant Engineering (PIPE)
subject: Industrial Plant Engineering
semester: 4th Year - 2nd Semester
topic: "Pipe Stress Analysis, Thermal Expansion Loops, and ASME B31.1-B31.3 Flexibility (optional)"
companion: "[[Pipe Stress Analysis, Thermal Expansion Loops, and ASME B31.1-B31.3 Flexibility (optional)]]"
tags:
  - drill
---
# Pipe Stress Analysis, Thermal Expansion Loops, and ASME B31.1-B31.3 Flexibility (optional) - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Pipe Stress Analysis, Thermal Expansion Loops, and ASME B31.1-B31.3 Flexibility (optional)]].

## Formulas from memory

> [!question]- PSAF1. Free thermal expansion and fully restrained axial thermal stress and anchor thrust.
> $$\Delta L = \alpha\,L\,\Delta T, \qquad \sigma_{\text{th}} = E\,\alpha\,\Delta T, \qquad F_{\text{th}} = E\,A\,\alpha\,\Delta T$$

> [!question]- PSAF2. ASME B31.1 and B31.3 basic and liberal allowable displacement stress range $S_A$ and cyclic factor $f$.
> $$S_A = f(1.25\,S_c + 0.25\,S_h), \qquad S_{A,\text{liberal}} = f[1.25(S_c + S_h) - S_L], \qquad f = 6.0\,N^{-0.2}$$
> Cap: $f \le 1.0$ in B31.1 ($N \le 7,000$), $f \le 1.2$ in B31.3 ($N \le 3,125$).

> [!question]- PSAF3. ASME B31.3 computed displacement stress range $S_E$ combining bending and torsion.
> $$S_E = \sqrt{S_b^2 + 4\,S_t^2}, \qquad S_b = \dfrac{\sqrt{(i_i M_i)^2 + (i_o M_o)^2}}{Z}, \qquad S_t = \dfrac{M_t}{2\,Z}$$

> [!question]- PSAF4. Elbow flexibility characteristic $h$, flexibility factor $k$, and SIFs $i_i, i_o$ (ASME B31.3 Appendix D).
> $$h = \dfrac{\bar{T}\,R_1}{r_2^2}, \qquad k = \dfrac{1.65}{h} \ge 1.0, \qquad i_i = \dfrac{0.9}{h^{2/3}} \ge 1.0, \qquad i_o = \dfrac{0.75}{h^{2/3}} \ge 1.0$$

> [!question]- PSAF5. ASME B31.1 and B31.3 formal flexibility screening criterion (Para. 119.7.1 / 319.4.1).
> $$\dfrac{D\,Y}{(L - U)^2} \le K_1$$
> $K_1 = 208.3\ \text{mm/m}^2$ (SI: $D, Y$ in mm; $L, U$ in m) or $0.03\ \text{in/ft}^2$ (USCS: $D, Y$ in in; $L, U$ in ft).

> [!question]- PSAF6. Guided cantilever bending stress, anchor reaction force, and symmetric U-loop leg height $H$.
> $$\sigma_b = \dfrac{3\,E\,D\,\Delta_{\text{leg}}}{L_{\text{leg}}^2}, \qquad F = \dfrac{12\,E\,I\,\Delta_{\text{leg}}}{L_{\text{leg}}^3}, \qquad H = \sqrt{\dfrac{3\,E_c\,D\,\Delta L}{2\,S_A}}$$

> [!question]- PSAF7. Continuous pipe support span limits for mid-span sag and weight bending stress.
> $$L_{\text{sag}} = \left(\dfrac{185\,E\,I\,\delta_{\max}}{w}\right)^{1/4}, \qquad L_{\text{stress}} = \sqrt{\dfrac{10\,S_{b,\text{wt}}\,Z}{w}}$$

> [!question]- PSAF8. Variable spring hanger variability factor $V$ and cold load $F_C$ for upward thermal travel.
> $$V = \dfrac{|F_C - F_H|}{F_H} \times 100\% = \dfrac{k_s\,|\Delta_v|}{F_H} \times 100\% \le 25\%, \qquad F_C = F_H + k_s\,\Delta_v \text{ (upward)}$$


## Problems with fresh numbers

### PSAP1

A straight 55 m carbon-steel steam main ($D = 168.3$ mm OD, $t = 7.11$ mm wall) is installed at $20\ ^\circ\text{C}$ and operates at $320\ ^\circ\text{C}$. Take $\alpha = 12.4 \times 10^{-6}\ /^\circ\text{C}$ and $E_h = 183.4$ GPa.

> [!question]- Part 1. Find the free thermal expansion $\Delta L$ (mm).
> **Hint**
>
> $\Delta L = \alpha L \Delta T$ with $L$ in mm.
>
> **Work**
>
> $\Delta L = (12.4\times 10^{-6})(55\times 10^3)(300) = 204.60$ mm
>
> **Answer:** $dL = 204.60$ mm

> [!question]- Part 2. Find the theoretical elastic axial stress if fully restrained (MPa).
> **Hint**
>
> $\sigma_{\text{th}} = E_h \alpha \Delta T$.
>
> **Work**
>
> $\sigma_{\text{th}} = (183.4\times 10^3)(12.4\times 10^{-6})(300) = 682.2$ MPa
>
> **Answer:** $sigma_th = 682.2$ MPa

> [!question]- Part 3. Find the fully restrained anchor thrust force $F_{\text{th}}$ (kN).
> **Hint**
>
> Compute steel area $A = \frac{\pi}{4}(D^2 - d_i^2)$ and multiply by $\sigma_{\text{th}}$.
>
> **Work**
>
> $A = 3,600.5\ \text{mm}^2$; $F_{\text{th}} = (682.2)(3,600.5)/1000 = 2,456.4$ kN
>
> **Answer:** $F_th = 2,456.4$ kN

### PSAP2

An ASME B31.3 carbon-steel piping system has cold allowable stress $S_c = 138$ MPa, hot allowable stress $S_h = 115$ MPa, sustained longitudinal stress $S_L = 60$ MPa, and $N = 8000$ equivalent full thermal displacement cycles.

> [!question]- Part 1. Find the cyclic stress range reduction factor $f$.
> **Hint**
>
> $f = 6.0 N^{-0.2} \le 1.0$.
>
> **Work**
>
> $f = 6.0(8000)^{-0.2} = 0.9943$
>
> **Answer:** $f = 0.9943$

> [!question]- Part 2. Find the basic allowable displacement stress range $S_{A,\text{basic}}$ (MPa).
> **Hint**
>
> $S_A = f(1.25 S_c + 0.25 S_h)$.
>
> **Work**
>
> $S_{A,\text{basic}} = 0.9943[1.25(138) + 0.25(115)] = 200.11$ MPa
>
> **Answer:** $SA_basic = 200.11$ MPa

> [!question]- Part 3. Find the liberal allowable displacement stress range $S_{A,\text{liberal}}$ (MPa).
> **Hint**
>
> $S_{A,\text{liberal}} = f[1.25(S_c + S_h) - S_L]$.
>
> **Work**
>
> $S_{A,\text{liberal}} = 0.9943[1.25(138 + 115) - 60] = 254.80$ MPa
>
> **Answer:** $SA_liberal = 254.80$ MPa

### PSAP3

A 90-degree long-radius welding elbow has outside diameter $D = 219.1$ mm, nominal wall thickness $\bar{T} = 10.97$ mm, and bend radius $R_1 = 152.4$ mm.

> [!question]- Part 1. Find the flexibility characteristic $h$.
> **Hint**
>
> $r_2 = (D - \bar{T})/2$ and $h = \bar{T} R_1 / r_2^2$.
>
> **Work**
>
> $r_2 = 104.06$ mm; $h = (10.97)(152.4)/(104.06)^2 = 0.1544$
>
> **Answer:** $h = 0.1544$

> [!question]- Part 2. Find the flexibility factor $k$.
> **Hint**
>
> $k = 1.65 / h \ge 1.0$.
>
> **Work**
>
> $k = 1.65 / 0.1544 = 10.69$
>
> **Answer:** $k = 10.69$

> [!question]- Part 3. Find the ASME B31.3 in-plane stress intensification factor $i_i$.
> **Hint**
>
> $i_i = 0.9 / h^{2/3} \ge 1.0$.
>
> **Work**
>
> $i_i = 0.9 / (0.1544)^{2/3} = 3.127$
>
> **Answer:** $ii = 3.127$

### PSAP4

A straight steam main ($D = 219.1$ mm OD, $E_c = 200$ GPa) has total free thermal expansion $\Delta L = 110$ mm between anchors and allowable displacement stress range $S_A = 200$ MPa.

> [!question]- Part 1. Using the guided cantilever method, find the minimum leg height $H$ (m) of a symmetric U-shaped expansion loop.
> **Hint**
>
> Each leg absorbs $\Delta L / 2$: $H = \sqrt{3 E_c D \Delta L / (2 S_A)}$.
>
> **Work**
>
> $H = \sqrt{3(200\times 10^3)(219.1)(110) / [2(200)]} = 6,012.6\ \text{mm} = 6.01$ m
>
> **Answer:** $H = 6.013$ m

> [!question]- Part 2. Find the corresponding loop width $W$ (m) for a standard $2:1$ proportion ($W = H/2$).
> **Hint**
>
> $W = H / 2$.
>
> **Work**
>
> $W = 6.01 / 2 = 3.01$ m
>
> **Answer:** $W = 3.006$ m

### PSAP5

A vertical steam header moves upward by $\Delta_v = 20$ mm from cold to hot operation. The hot operating load is $F_H = 10$ kN, and a candidate variable spring hanger has stiffness $k_s = 100$ N/mm.

> [!question]- Part 1. Find the cold (installed) load $F_C$ (kN).
> **Hint**
>
> Upward thermal travel decompresses the spring: $F_C = F_H + k_s \Delta_v$.
>
> **Work**
>
> $F_C = 10 + (100)(20)/1000 = 12.00$ kN
>
> **Answer:** $F_C = 12.00$ kN

> [!question]- Part 2. Find the spring variability factor $V$ (%).
> **Hint**
>
> $V = (k_s \Delta_v / F_H) \times 100\%$.
>
> **Work**
>
> $V = (100)(20) / (10\times 10^3) \times 100\% = 20.00\%$
>
> **Answer:** $V = 20.00$ %

> [!question]- Part 3. Find the maximum allowable spring rate $k_{\max}$ (N/mm) to keep $V \le 25\%$.
> **Hint**
>
> $k_{\max} = 0.25 F_H / \Delta_v$.
>
> **Work**
>
> $k_{\max} = 0.25(10\times 10^3)/20 = 125.0$ N/mm
>
> **Answer:** $k_max = 125.0$ N/mm


## Terms

> [!question]- PSAT1. Primary (load-controlled) stress
> Stress required to satisfy static equilibrium against imposed external loads or internal pressure; it is not self-limiting and causes gross plastic collapse if yield is exceeded across the section.

> [!question]- PSAT2. Secondary (displacement-controlled) stress
> Self-limiting stress produced by constraint against a fixed thermal expansion or anchor displacement; local yielding relieves the load, so failure is governed by cyclic fatigue stress range.

> [!question]- PSAT3. Shakedown (self-springing)
> The process in which localized first-cycle thermal yielding leaves residual cold stress so that all later startup-shutdown cycles stay purely elastic within a $2 S_y$ stress range.

> [!question]- PSAT4. Karman effect (elbow ovalization)
> Flattening of a curved pipe elbow's circular cross-section into an oval under bending, which increases bending flexibility ($k > 1$) while concentrating hoop bending stress at the elbow flanks ($i > 1$).

> [!question]- PSAT5. Cold spring
> Cutting a pipe short during installation to reduce hot reaction forces on equipment nozzles (max $2/3$ code credit); it gives zero reduction in cyclic displacement stress range $S_E$.

> [!question]- PSAT6. Bellows pressure thrust ($F_p = P A_{\text{eff}}$)
> Axial force generated by internal pressure across the effective corrugation area of an untied expansion joint, which must be carried directly by main pipe anchors.

> [!question]- PSAT7. Variable vs. constant spring hanger
> A variable spring supports vertical travel up to about 50 mm with variability $V \le 25\%$; a constant-effort spring uses a lever-cam linkage to hold load within $\pm 6\%$ for large travel or sensitive nozzles.

> [!question]- PSAT8. Pipe snubber
> A dynamic restraint that permits slow thermal movement freely but locks rigid under sudden shock loads such as earthquakes, water hammer, or safety-valve discharge.


## Theory check

> [!question]- PSAQ1. Why does ASME B31 allow thermal stress range $S_A$ to exceed $S_h$ while capping sustained stress $S_L$ at $S_h$?
> Thermal expansion is self-limiting and shakes down to elastic cycling within $2 S_y$, whereas sustained pressure and weight loads are load-controlled and cause plastic collapse if they exceed yield.

> [!question]- PSAQ2. How does upgrading an elbow from Schedule 40 to Schedule 80 affect both its SIF and the system's nozzle loads?
> Thicker wall raises $h$ and lowers the elbow SIF $i$, but also lowers flexibility $k$ and raises $I$, stiffening the loop and increasing thermal moments and nozzle loads.

> [!question]- PSAQ3. If you halve the leg height $H$ of a U-loop, by what factors do bending stress and anchor thrust increase?
> Bending stress multiplies by $4$ ($\propto 1/H^2$) and anchor reaction force multiplies by $8$ ($\propto 1/H^3$).

> [!question]- PSAQ4. Which wall thickness (nominal or corroded) does ASME B31.3 use for sustained stress $S_L$ vs. thermal displacement stress $S_E$?
> ASME B31.3 uses corroded thickness ($t - c$, $Z_{\text{corr}}$) for sustained stress $S_L$, and nominal thickness ($Z$) for thermal displacement stress range $S_E$.

> [!question]- PSAQ5. What four conditions must hold before using the ASME B31.3 formal flexibility screening equation $DY/(L-U)^2 \le 208.3$?
> Uniform pipe size, no more than two anchors, no intermediate restraints, and non-severe cyclic service.

> [!question]- PSAQ6. Which equipment standards govern allowable piping nozzle loads on centrifugal pumps, steam turbines, and pressure vessels?
> API 610 for centrifugal pumps, NEMA SM 23 for steam turbines, and WRC 107 / WRC 537 for pressure-vessel nozzles.
