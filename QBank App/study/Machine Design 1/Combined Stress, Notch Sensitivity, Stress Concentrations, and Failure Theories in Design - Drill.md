---
type: drill-set
generated: drill_to_md
drill: md1-combined-stress
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Machine Design 1
semester: 4th Year - 1st Semester
topic: "Machine Design 1"
companion: "[[Combined Stress, Notch Sensitivity, Stress Concentrations, and Failure Theories in Design]]"
tags:
  - drill
---
# Combined Stress, Notch Sensitivity, Stress Concentrations, and Failure Theories in Design - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Combined Stress, Notch Sensitivity, Stress Concentrations, and Failure Theories in Design]].

## Formulas from memory

> [!question]- cs-f1. Write the relation linking the fatigue stress concentration factor $K_f$, the theoretical factor $K_t$, and the notch sensitivity $q$, plus Neuber's equation for $q$.
> $$K_f = 1 + q(K_t - 1), \qquad q = \frac{1}{1 + \sqrt{a}/\sqrt{r}}$$
> where $r$ is the notch radius and $\sqrt{a}$ is the material's Neuber constant (which decreases as $S_{ut}$ increases).

> [!question]- cs-f2. Write the 3D Maximum Shear Stress (Tresca) factor of safety and its simplified form for a shaft element with $\sigma_y = 0$.
> With ordered 3D principal stresses $\sigma_1 \ge \sigma_2 \ge \sigma_3$ (always include $\sigma_z = 0$ in plane stress):
> $$n_{\text{MSS}} = \frac{S_y}{\sigma_1 - \sigma_3}$$
> For a shaft or beam element with $\sigma_y = 0$:
> $$n_{\text{MSS}} = \frac{S_y}{\sqrt{\sigma_x^2 + 4\tau_{xy}^2}}$$

> [!question]- cs-f3. Write the Distortion Energy (von Mises) equivalent stress $\sigma'$ directly in terms of plane-stress components $(\sigma_x, \sigma_y, \tau_{xy})$ and its pure-shear yield strength $S_{sy}$.
> $$\sigma' = \sqrt{\sigma_x^2 - \sigma_x\sigma_y + \sigma_y^2 + 3\tau_{xy}^2}, \qquad n_{\text{DE}} = \frac{S_y}{\sigma'}$$
> In pure shear ($\sigma_x = \sigma_y = 0$), yielding begins at $S_{sy} = S_y / \sqrt{3} = 0.577\,S_y$ ($15.5\%$ higher than Tresca's $0.500\,S_y$).

> [!question]- cs-f4. Write the Quadrant IV ($\sigma_A > 0 > \sigma_B$) failure equations for Brittle Coulomb-Mohr (BCM) and Modified Mohr (MM) when $|\sigma_B / \sigma_A| > 1$.
> Brittle Coulomb-Mohr:
> $$\frac{\sigma_A}{S_{ut}} - \frac{\sigma_B}{S_{uc}} = \frac{1}{n}$$
> Modified Mohr (for $|\sigma_B / \sigma_A| > 1$):
> $$\frac{S_{uc} - S_{ut}}{S_{uc} S_{ut}}\sigma_A - \frac{\sigma_B}{S_{uc}} = \frac{1}{n}$$
> Because $\sigma_B < 0$, the $-\sigma_B/S_{uc}$ term is positive and adds to $1/n$.

> [!question]- cs-f5. Write the Modified Goodman fatigue equation and the Langer first-cycle yield check using von Mises alternating and mean stresses $\sigma'_a$ and $\sigma'_m$.
> Modified Goodman:
> $$\frac{1}{n_f} = \frac{\sigma'_a}{S_e} + \frac{\sigma'_m}{S_{ut}}$$
> Langer first-cycle yield check:
> $$n_y = \frac{S_y}{\sigma'_a + \sigma'_m}$$
> where $\sigma'_a = \sqrt{\sigma_a^2 + 3\tau_a^2}$ and $\sigma'_m = \sqrt{\sigma_m^2 + 3\tau_m^2}$.

> [!question]- cs-f6. Write the Dowling/Shigley mean-stress concentration factor $K_{fm}$ when local first-cycle yielding occurs ($K_f |\sigma_{\max,\text{nom}}| > S_y$).
> $$K_{fm} = \frac{S_y - K_f \sigma_{a,\text{nom}}}{|\sigma_{m,\text{nom}}|}$$
> Localized yielding caps the peak local stress at $S_y$, lowering the effective concentration on the mean stress.


## Problems with fresh numbers

### cs-p1

A solid circular cantilever shaft of diameter $d = 42\text{ mm}$ and length $L = 320\text{ mm}$ carries a downward end load $F_y = 3.2\text{ kN}$, an axial tensile load $F_x = 12\text{ kN}$, and a steady torque $T = 390\text{ N}\cdot\text{m}$. Evaluate the top fiber (Point A) at the fixed support.

> [!question]- Part 1. Find the combined normal stress $\sigma_x$ at Point A (MPa).
> **Hint**
>
> Add axial stress $4F_x/(\pi d^2)$ and bending stress $32(F_y L)/(\pi d^3)$.
>
> **Work**
>
> $A = \pi(42)^2/4 = 1,385.4\text{ mm}^2$, $\sigma_a = 8.66\text{ MPa}$, $\sigma_b = 140.78\text{ MPa}$, so $\sigma_x = 149.45\text{ MPa}$.
>
> **Answer:** 149.45 MPa

> [!question]- Part 2. Find the von Mises equivalent stress $\sigma'$ at Point A (MPa).
> **Hint**
>
> Compute $\tau_t = 16T/(\pi d^3)$, then $\sigma' = \sqrt{\sigma_x^2 + 3\tau_t^2}$.
>
> **Work**
>
> $\tau_t = 26.81\text{ MPa}$; $\sigma' = \sqrt{(149.45)^2 + 3(26.81)^2} = 156.49\text{ MPa}$.
>
> **Answer:** 156.49 MPa

### cs-p2

A brittle gray cast-iron plate ($S_{ut} = 180\text{ MPa}$) of width $w = 70\text{ mm}$ and thickness $t = 14\text{ mm}$ has a central circular hole of diameter $d = 20\text{ mm}$ and carries a steady axial tensile load $F = 30\text{ kN}$. Use Peterson's finite-width polynomial $K_t = 3.00 - 3.13(d/w) + 3.66(d/w)^2 - 1.53(d/w)^3$.

> [!question]- Part 1. Find the nominal net-section stress $\sigma_{\text{nom}}$ (MPa).
> **Hint**
>
> Use $A_{\text{net}} = (w - d)t$, not the gross area $wt$.
>
> **Work**
>
> $A_{\text{net}} = (70 - 20)(14) = 700.0\text{ mm}^2$; $\sigma_{\text{nom}} = 30\times 10^3 / 700.0 = 42.86\text{ MPa}$.
>
> **Answer:** 42.86 MPa

> [!question]- Part 2. Find the static brittle factor of safety $n$.
> **Hint**
>
> Brittle static parts feel full $K_t$: $n = S_{ut} / (K_t \sigma_{\text{nom}})$.
>
> **Work**
>
> $d/w = 0.286$, $K_t = 2.369$, $\sigma_{\max} = 101.52\text{ MPa}$, so $n = 180 / 101.52 = 1.77$.
>
> **Answer:** 1.773

### cs-p3

A ductile steel bracket ($S_y = 480\text{ MPa}$) is in plane stress with $\sigma_x = +110\text{ MPa}$, $\sigma_y = +80\text{ MPa}$, and $\tau_{xy} = +60\text{ MPa}$.

> [!question]- Part 1. Find the Maximum Shear Stress (Tresca) factor of safety $n_{\text{MSS}}$.
> **Hint**
>
> Both in-plane principal stresses are positive; remember to include $\sigma_3 = 0$!
>
> **Work**
>
> $\sigma_A = 156.85\text{ MPa}$, $\sigma_B = 33.15\text{ MPa}$, $\sigma_3 = 0$; $n_{\text{MSS}} = 480 / 156.85 = 3.06$.
>
> **Answer:** 3.060

> [!question]- Part 2. Find the Distortion Energy (von Mises) factor of safety $n_{\text{DE}}$.
> **Hint**
>
> Use $\sigma' = \sqrt{\sigma_x^2 - \sigma_x\sigma_y + \sigma_y^2 + 3\tau_{xy}^2}$.
>
> **Work**
>
> $\sigma' = 143.18\text{ MPa}$; $n_{\text{DE}} = 480 / 143.18 = 3.35$.
>
> **Answer:** 3.352

### cs-p4

A gray cast-iron housing ($S_{ut} = 240\text{ MPa}$, $S_{uc} = 650\text{ MPa}$) has a critical plane-stress state $\sigma_x = +80\text{ MPa}$, $\sigma_y = -180\text{ MPa}$, and $\tau_{xy} = 80\text{ MPa}$.

> [!question]- Part 1. Find the Brittle Coulomb-Mohr (BCM) factor of safety $n_{\text{BCM}}$.
> **Hint**
>
> Find $\sigma_A > 0$ and $\sigma_B < 0$, then solve $\sigma_A/S_{ut} - \sigma_B/S_{uc} = 1/n$.
>
> **Work**
>
> $\sigma_A = 102.64\text{ MPa}$, $\sigma_B = -202.64\text{ MPa}$; $1/n_{\text{BCM}} = 102.64/240 - (-202.64)/650 \implies n_{\text{BCM}} = 1.35$.
>
> **Answer:** 1.352

> [!question]- Part 2. Find the Modified Mohr (MM) factor of safety $n_{\text{MM}}$.
> **Hint**
>
> Since $|\sigma_B/\sigma_A| > 1$, use $\frac{S_{uc}-S_{ut}}{S_{uc}S_{ut}}\sigma_A - \frac{\sigma_B}{S_{uc}} = \frac{1}{n}$.
>
> **Work**
>
> $|\sigma_B/\sigma_A| = 1.97 > 1$, giving $n_{\text{MM}} = 1.72$.
>
> **Answer:** 1.720

### cs-p5

A rotating steel shaft ($S_{ut} = 680\text{ MPa}$, $S_y = 500\text{ MPa}$, $S_e = 230\text{ MPa}$) has a critical fillet of diameter $d = 36\text{ mm}$ with $K_f = 1.6$ (bending) and $K_{fs} = 1.3$ (torsion). It carries a completely reversed bending moment $M_a = 220\text{ N}\cdot\text{m}$ and a steady torque $T_m = 320\text{ N}\cdot\text{m}$. Apply $K_{fs}$ conservatively to the mean shear stress.

> [!question]- Part 1. Find the Modified Goodman fatigue factor of safety $n_f$.
> **Hint**
>
> Compute $\sigma'_a = K_f(32M_a/(\pi d^3))$ and $\sigma'_m = \sqrt{3}\,K_{fs}(16T_m/(\pi d^3))$.
>
> **Work**
>
> $\sigma'_a = 76.85\text{ MPa}$, $\sigma'_m = 78.65\text{ MPa}$; $n_f = (76.85/230 + 78.65/680)^{-1} = 2.22$.
>
> **Answer:** 2.223

> [!question]- Part 2. Find the Langer first-cycle yield factor of safety $n_y$.
> **Hint**
>
> Use $n_y = S_y / (\sigma'_a + \sigma'_m)$.
>
> **Work**
>
> $n_y = 500 / (76.85 + 78.65) = 3.22$.
>
> **Answer:** 3.215


## Terms

> [!question]- cs-t1. Distinguish between the theoretical stress concentration factor $K_t$ and the fatigue stress concentration factor $K_f$.
> $K_t = \sigma_{\max}/\sigma_{\text{nom}}$ is a purely geometric linear-elastic ratio that does not depend on the material. $K_f = S_{e,\text{smooth}}/S_{e,\text{notched}}$ is the reduced effective stress multiplier observed in cyclic fatigue tests after accounting for material notch sensitivity $q$.

> [!question]- cs-t2. Define notch sensitivity $q$ and state its physical bounds.
> Notch sensitivity $q = (K_f - 1)/(K_t - 1)$ measures the fraction of the theoretical elastic stress concentration that a material actually feels in fatigue, ranging from $q = 0$ (totally insensitive, $K_f = 1$) to $q = 1$ (fully sensitive, $K_f = K_t$).

> [!question]- cs-t3. What is proportional loading, and why does it matter for the load-line factor of safety?
> Proportional loading means all applied loads increase together by the same scalar multiplier $n$, moving the stress state along a straight ray from the origin ($n = OB/OA$). When one load is fixed (such as dead weight or preload), you cannot scale the entire stress state uniformly.

> [!question]- cs-t4. What is the Langer first-cycle yield line on a $\sigma'_m$–$\sigma'_a$ diagram?
> The Langer line is the straight boundary $\sigma'_a + \sigma'_m = S_y$ connecting $(0, S_y)$ to $(S_y, 0)$, giving a conservative first-cycle static yield check alongside infinite-life fatigue curves such as Modified Goodman.


## Theory check

> [!question]- cs-q1. Why is $K_t$ omitted in standard static ductile design checks yet strictly required in static brittle and cyclic ductile checks?
> Under static load, a ductile metal yields locally at the notch root and redistributes load smoothly to neighboring elastic fibers. A brittle material cannot yield and snaps at $\sigma_{\max} = K_t \sigma_{\text{nom}}$, while a cyclic ductile part nucleates a fatigue crack from repeated local plastic slip.

> [!question]- cs-q2. Why does Tresca give a wrong, overly optimistic answer if you apply $(\sigma_A - \sigma_B)/2$ to a plane-stress state where both $\sigma_A$ and $\sigma_B$ are tensile?
> In plane stress, the out-of-plane principal stress is $\sigma_z = 0$. When $\sigma_A \ge \sigma_B > 0$, the ordered 3D principal stresses are $(\sigma_A, \sigma_B, 0)$, so the absolute maximum shear stress is out-of-plane: $\tau_{\max,\text{abs}} = (\sigma_A - 0)/2$, which is larger than $(\sigma_A - \sigma_B)/2$.

> [!question]- cs-q3. Why is the Maximum Normal Stress (Rankine) theory unsafe for gray cast iron in Quadrant IV (tension plus compression)?
> Experimental fracture data for gray cast iron show that a large transverse compressive stress lowers the tensile stress needed to trigger cleavage fracture, so real failures occur inside the Rankine corner $(S_{ut}, -S_{uc})$. Modified Mohr or Brittle Coulomb-Mohr must be used in Quadrant IV.

> [!question]- cs-q4. Why does gray cast iron have very low external notch sensitivity ($q \approx 0.20$) compared to quenched-and-tempered alloy steel ($q \approx 0.90$)?
> Gray cast iron already contains microscopic graphite flakes acting as severe internal stress risers throughout the metal, so adding an external machined notch causes little extra fatigue drop. Fine-grained high-strength Q&T steel has a tiny Neuber length $\sqrt{a}$ and feels nearly the full theoretical $K_t$.
