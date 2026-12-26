---
type: drill-set
generated: drill_to_md
drill: md1-fracture-mechanics
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Machine Design 1
semester: 4th Year - 1st Semester
topic: "Design stress, factor of safety & fatigue"
companion: "[[Fracture Mechanics, Crack Growth (Paris Law), and Damage-Tolerant Design (optional)]]"
tags:
  - drill
---
# Fracture Mechanics, Crack Growth (Paris Law), and Damage-Tolerant Design (optional) - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Fracture Mechanics, Crack Growth (Paris Law), and Damage-Tolerant Design (optional)]].

## Part 1. Formula & Concept Recall

> [!question]- R1. Write the Mode I stress intensity factor formula $K_I$ and state the units and meaning of each symbol.
> $$K_I = Y \sigma \sqrt{\pi a}$$
>
> where $K_I$ is the Mode I stress intensity factor ($\text{MPa}\sqrt{\text{m}}$), $Y$ is the dimensionless geometry factor, $\sigma$ is the remote nominal tensile stress (MPa), and $a$ is the crack length in meters (half-length for a center crack of total length $2a$; full depth for an edge crack).

> [!question]- R2. State the critical fracture stress $\sigma_c$ and critical crack length $a_c$ from LEFM.
> $$\sigma_c = \frac{K_{Ic}}{Y\sqrt{\pi a}}, \qquad a_c = \frac{1}{\pi}\left(\frac{K_{Ic}}{Y\sigma}\right)^2$$

> [!question]- R3. Give the standard geometry factor $Y$ for: (a) infinite-plate center crack, (b) semi-infinite edge crack, and (c) internal penny-shaped crack.
> - Center crack (infinite plate): $Y = 1.0$ (using half-length $a$)
> - Edge crack (semi-infinite plate): $Y = 1.12$ (using full depth $a$)
> - Internal penny-shaped crack: $Y = 2/\pi \approx 0.637$ (using radius $a$)

> [!question]- R4. Write the Feddersen finite-width geometry factor $Y$ for a center crack of total length $2a$ in a plate of width $W$.
> $$Y = \sqrt{\sec\left(\frac{\pi a}{W}\right)} \qquad \left(\frac{2a}{W} \le 0.8\right)$$

> [!question]- R5. Write Irwin's crack-tip plastic zone radius $r_p$ for plane stress and plane strain.
> $$r_p(\text{plane stress}) = \frac{1}{2\pi}\left(\frac{K_I}{\sigma_y}\right)^2, \qquad r_p(\text{plane strain}) = \frac{1}{6\pi}\left(\frac{K_I}{\sigma_y}\right)^2$$

> [!question]- R6. State the ASTM E399 minimum thickness and crack-length criterion for valid plane-strain $K_{Ic}$.
> $$B \ge 2.5\left(\frac{K_{Ic}}{\sigma_y}\right)^2 \qquad \text{and} \qquad a \ge 2.5\left(\frac{K_{Ic}}{\sigma_y}\right)^2$$

> [!question]- R7. Write the Paris-Erdogan fatigue crack growth law and the definition of $\Delta K$.
> $$\frac{da}{dN} = C(\Delta K)^m, \qquad \Delta K = Y\,\Delta\sigma\,\sqrt{\pi a}$$

> [!question]- R8. Write the integrated Paris-law cycles to failure $N_f$ for constant $Y$ when $m \neq 2$ and when $m = 2$.
> $$N_f = \frac{a_c^{1 - m/2} - a_i^{1 - m/2}}{C(1 - m/2)(Y\,\Delta\sigma\,\sqrt{\pi})^m} \quad (m \neq 2)$$
> $$N_f = \frac{1}{C(Y\,\Delta\sigma\,\sqrt{\pi})^2}\ln\left(\frac{a_c}{a_i}\right) \quad (m = 2)$$

> [!question]- R9. How is $\Delta\sigma_{\text{eff}}$ computed when a cyclic load has $R < 0$ ($\sigma_{\min} < 0$)?
> Compressive stress closes the crack faces, so only the tensile portion opens the crack tip: $\Delta\sigma_{\text{eff}} = \sigma_{\max} - 0 = \sigma_{\max}$.

> [!question]- R10. State the damage-tolerant inspection interval $N_{\text{insp}}$ and the Leak-Before-Break (LBB) criterion.
> - Inspection interval: $N_{\text{insp}} = N_f / S.F.$ (integrating from NDI limit $a_0$ to $a_c$)
> - Leak-Before-Break: $a_c = \frac{1}{\pi}\left(\frac{K_{Ic}}{Y\sigma_h}\right)^2 > t$, where $\sigma_h = p r_i / t$


## Part 2. Numeric Problems

### P1. Critical Stress and Critical Crack Length

A wide plate of high-strength steel has plane-strain fracture toughness $K_{Ic} = 70 \text{ MPa}\sqrt{\text{m}}$ and yield strength $\sigma_y = 950 \text{ MPa}$.

Part (a): The plate contains a central through-crack of total length $2a = 12 \text{ mm}$ ($Y = 1.0$). Part (b): The same steel has an edge crack ($Y = 1.12$) under uniform tension $\sigma = 270 \text{ MPa}$.

> [!question]- Part 1. Find the critical remote tensile stress $\sigma_c$ (MPa) for the central crack in Part (a).
> **Hint**
>
> Use half-length $a = (2a)/2$ in meters and $Y = 1.0$.
>
> **Work**
>
> $a = 12 / 2 = 0.0060 \text{ m}$
>
> $\sigma_c = \dfrac{K_{Ic}}{Y\sqrt{\pi a}} = \dfrac{70}{1.0\sqrt{\pi(0.0060)}} = 509.86 \text{ MPa}$
>
> **Answer:** $\sigma_c = 509.9$ MPa

> [!question]- Part 2. Find the critical edge crack length $a_c$ (mm) in Part (b).
> **Hint**
>
> Solve $K_{Ic} = 1.12\,\sigma\sqrt{\pi a_c}$ for $a_c$ in meters, then convert to mm.
>
> **Work**
>
> $a_c = \dfrac{1}{\pi}\left(\dfrac{70}{1.12 \times 270}\right)^2 = 0.01706 \text{ m} = 17.06 \text{ mm}$
>
> **Answer:** $a_c = 17.06$ mm

### P2. ASTM E399 Plane-Strain Thickness and Plastic Zone

An engineering alloy has yield strength $\sigma_y = 1350 \text{ MPa}$ and plane-strain fracture toughness $K_{Ic} = 36 \text{ MPa}\sqrt{\text{m}}$.

> [!question]- Part 1. Compute the minimum plate thickness $B_{\min}$ (mm) required for valid plane-strain $K_{Ic}$ conditions per ASTM E399.
> **Hint**
>
> $B_{\min} = 2.5(K_{Ic}/\sigma_y)^2$ in meters.
>
> **Work**
>
> $B_{\min} = 2.5\left(\dfrac{36}{1350}\right)^2 \times 1000 = 1.78 \text{ mm}$
>
> **Answer:** $B_{\min} = 1.778$ mm

> [!question]- Part 2. Compute the Irwin plane-strain plastic-zone radius $r_p$ (mm) at fracture ($K_I = K_{Ic}$).
> **Hint**
>
> Use $r_p = \frac{1}{6\pi}(K_{Ic}/\sigma_y)^2$.
>
> **Work**
>
> $r_p(\text{plane strain}) = \dfrac{1}{6\pi}\left(\dfrac{36}{1350}\right)^2 \times 1000 = 0.038 \text{ mm}$
>
> **Answer:** $r_p = 0.03773$ mm

### P3. Paris Law Remaining Life (Tension-Tension)

A steel plate ($K_{Ic} = 70 \text{ MPa}\sqrt{\text{m}}$, $C = 6.9 \times 10^{-12} \text{ (m/cycle)/(MPa}\sqrt{\text{m}})^3$, $m = 3.0$) contains an edge crack ($Y = 1.12$) of initial depth $a_i = 3 \text{ mm}$.

The plate cycles in tension between $\sigma_{\min} = 20 \text{ MPa}$ and $\sigma_{\max} = 240 \text{ MPa}$.

> [!question]- Part 1. Determine the critical crack length $a_c$ (mm) at $\sigma_{\max}$.
> **Hint**
>
> Use $\sigma_{\max}$, not $\Delta\sigma$, to find $a_c$.
>
> **Work**
>
> $a_c = \dfrac{1}{\pi}\left(\dfrac{70}{1.12 \times 240}\right)^2 = 0.02159 \text{ m} = 21.59 \text{ mm}$
>
> **Answer:** $a_c = 21.59$ mm

> [!question]- Part 2. Compute the remaining fatigue life $N_f$ (cycles) from $a_i$ to $a_c$.
> **Hint**
>
> $\Delta\sigma = \sigma_{\max} - \sigma_{\min}$ and $1 - m/2 = -0.5$.
>
> **Work**
>
> $\Delta\sigma = 240 - 20 = 220 \text{ MPa}$
>
> $N_f = \dfrac{0.02159^{-0.5} - 0.0030^{-0.5}}{(6.9\times 10^{-12})(-0.5)(1.12 \times 220 \times \sqrt{\pi})^3} = 39,846 \text{ cycles}$
>
> **Answer:** $N_f = 39846$ cycles

### P4. Reversed Cyclic Loading (R < 0) with Crack Closure

A structural plate ($K_{Ic} = 65 \text{ MPa}\sqrt{\text{m}}$, $C = 6.9 \times 10^{-12} \text{ (m/cycle)/(MPa}\sqrt{\text{m}})^3$, $m = 3.0$) has an edge crack ($Y = 1.12$) of initial depth $a_i = 3 \text{ mm}$.

The plate experiences reversed loading between $\sigma_{\min} = -80 \text{ MPa}$ and $\sigma_{\max} = +160 \text{ MPa}$.

> [!question]- Part 1. State the effective stress range $\Delta\sigma_{\text{eff}}$ (MPa) and find $a_c$ (mm).
> **Hint**
>
> Because $\sigma_{\min} < 0$, set $\Delta\sigma_{\text{eff}} = \sigma_{\max}$.
>
> **Work**
>
> $\Delta\sigma_{\text{eff}} = \sigma_{\max} = 160 \text{ MPa}$
>
> $a_c = \dfrac{1}{\pi}\left(\dfrac{65}{1.12 \times 160}\right)^2 = 41.88 \text{ mm}$
>
> **Answer:** $\Delta\sigma_{\text{eff}} = 160.0$ MPa; $a_c = 41.88$ mm

> [!question]- Part 2. Calculate the remaining life $N_f$ (cycles).
> **Hint**
>
> Integrate the Paris Law using $\Delta\sigma_{\text{eff}} = \sigma_{\max}$.
>
> **Work**
>
> $N_f = \dfrac{0.04188^{-0.5} - 0.0030^{-0.5}}{(6.9\times 10^{-12})(-0.5)(1.12 \times 160 \times \sqrt{\pi})^3} = 120,949 \text{ cycles}$
>
> **Answer:** $N_f = 120949$ cycles

### P5. Damage-Tolerant Inspection Interval

An aluminum 7075-T651 lug ($K_{Ic} = 28 \text{ MPa}\sqrt{\text{m}}$, $C = 2.0 \times 10^{-11} \text{ (m/cycle)/(MPa}\sqrt{\text{m}})^{3.4}$, $m = 3.4$, $Y = 1.15$) cycles between $\sigma_{\min} = 10 \text{ MPa}$ and $\sigma_{\max} = 120 \text{ MPa}$.

NDI reliably detects flaws of size $a_0 \ge 1.75 \text{ mm}$, and the required cycle safety factor is $S.F. = 4$.

> [!question]- Part 1. Find the total fatigue life $N_f$ (cycles) from $a_0$ to $a_c$.
> **Hint**
>
> Compute $a_c$ at $\sigma_{\max}$, then integrate with $1 - m/2 = -0.7$.
>
> **Work**
>
> $a_c = 13.10 \text{ mm} = 0.01310 \text{ m}$
>
> $N_f = \dfrac{0.01310^{-0.7} - 0.0018^{-0.7}}{(2.0\times 10^{-11})(-0.7)(1.15 \times 110 \times \sqrt{\pi})^{3.4}} = 46,755 \text{ cycles}$
>
> **Answer:** $N_f = 46755$ cycles

> [!question]- Part 2. Determine the maximum safe inspection interval $N_{\text{insp}}$ (cycles).
> **Hint**
>
> $N_{\text{insp}} = N_f / S.F.$
>
> **Work**
>
> $N_{\text{insp}} = \dfrac{46,755}{4} = 11,689 \text{ cycles}$
>
> **Answer:** $N_{\text{insp}} = 11689$ cycles

### P6. Pressure-Vessel Leak-Before-Break Check

A cylindrical pressure vessel has inner radius $r_i = 1.4 \text{ m}$, wall thickness $t = 35 \text{ mm}$, and internal pressure $p = 8 \text{ MPa}$. Assume $Y = 1.0$ for a through-wall axial crack.

The candidate vessel steel has fracture toughness $K_{Ic} = 120 \text{ MPa}\sqrt{\text{m}}$.

> [!question]- Part 1. Compute the operating hoop stress $\sigma_h$ (MPa) and the critical through-wall half-length $a_c$ (mm).
> **Hint**
>
> $\sigma_h = p r_i / t$ and $a_c = (K_{Ic}/\sigma_h)^2 / \pi$.
>
> **Work**
>
> $\sigma_h = \dfrac{8 \times 1.4}{0.0350} = 320.0 \text{ MPa}$
>
> $a_c = \dfrac{1}{\pi}\left(\dfrac{120}{320.0}\right)^2 = 0.04476 \text{ m} = 44.76 \text{ mm}$
>
> **Answer:** $\sigma_h = 320.0$ MPa; $a_c = 44.76$ mm

> [!question]- Part 2. Find the minimum $K_{Ic,\text{req}}$ ($\text{MPa}\sqrt{\text{m}}$) needed to satisfy Leak-Before-Break ($a_c > t$).
> **Hint**
>
> Set $a_c = t$ so $K_{Ic,\text{req}} = \sigma_h \sqrt{\pi t}$.
>
> **Work**
>
> $K_{Ic,\text{req}} = 320.0 \sqrt{\pi (0.0350)} = 106.1 \text{ MPa}\sqrt{\text{m}}$
>
> **Answer:** $K_{Ic,\text{req}} = 106.1$ MPa\sqrt{m}


## Part 3. Terms & Theory Check

> [!question]- T1. Define Mode I, Mode II, and Mode III fracture loading.
> - **Mode I (Opening):** Tensile stress normal to the crack plane pulls the crack faces apart (lowest toughness, governs most designs).
> - **Mode II (In-plane shear):** Shear stress slides the crack faces parallel to the crack plane and perpendicular to the crack front.
> - **Mode III (Out-of-plane tearing):** Shear stress tears the faces parallel to both the crack plane and crack front (e.g., torsion).

> [!question]- T2. Explain why a thick plate fractures at a lower apparent toughness ($K_{Ic}$) than a thin sheet ($K_c$) of the same alloy.
> A thick plate restricts through-thickness contraction ($\varepsilon_{zz} = 0$, plane strain), creating tensile triaxiality $\sigma_{zz}$ that suppresses $45^\circ$ shear yielding and shrinks the plastic zone by a factor of $3$. Less energy is absorbed by plastic deformation, resulting in flat, brittle fracture at the lower-bound toughness $K_{Ic}$.

> [!question]- T3. Name the three regions of a log-log $da/dN$ vs. $\Delta K$ curve and state which region the Paris Law models.
> - **Region I:** Near-threshold regime below $\Delta K_{\text{th}}$ where cracks do not grow measurably.
> - **Region II:** Stable linear log-log growth modeled by the Paris Law, $da/dN = C(\Delta K)^m$.
> - **Region III:** Rapid acceleration as $K_{\max} \to K_{Ic}$ leading to unstable fracture.

> [!question]- T4. Contrast Safe-Life design with Damage-Tolerant design.
> Safe-life assumes an initially defect-free part and keeps stresses below $\sigma_e$ (or limits total cycles). Damage-tolerant design assumes an initial flaw of size $a_0$ (equal to the NDI detection limit) already exists and schedules periodic inspections at $N_{\text{insp}} = N_f / S.F.$ before the crack can reach $a_c$.
