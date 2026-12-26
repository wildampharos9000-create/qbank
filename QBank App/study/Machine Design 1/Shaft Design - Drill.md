---
type: drill-set
generated: drill_to_md
drill: md1-shafts
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Machine Design 1
semester: 4th Year - 1st Semester
topic: "Lesson 03 Shaft Design"
companion: "[[Shaft Design]]"
tags:
  - drill
---
# Shaft Design - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Shaft Design]].

## Formulas from memory

> [!question]- SHF1. Power and torque: Power
> $P = 2\pi NT/60$ (W, N·m, rpm)

> [!question]- SHF2. Power and torque: SI shortcut
> $P_{\text{kW}} = NT/9550$

> [!question]- SHF3. Power and torque: English
> $P_{\text{hp}} = TN/63\,025$ (lb·in, rpm)

> [!question]- SHF4. Power and torque: Belt pulley
> bending force $T_1 + T_2$; torque $(T_1 - T_2)R$

> [!question]- SHF5. Power and torque: Gear
> $F_t = T/R$; $F_r = F_t \tan\phi$

> [!question]- SHF6. Power and torque: Empirical, hp, in, rpm
> main $D^3N/80$; line $D^3N/53.5$; short $D^3N/38$

> [!question]- SHF7. Stress and sizing, solid shaft (for hollow, replace $D^3$ by $D_o^3(1 - k^4)$): Torsion
> $S_s = 16T/(\pi D^3)$ ; $D = \sqrt[3]{16T/(\pi S_s)}$

> [!question]- SHF8. Stress and sizing, solid shaft (for hollow, replace $D^3$ by $D_o^3(1 - k^4)$): Bending
> $S_t = 32M/(\pi D^3)$ ; $D = \sqrt[3]{32M/(\pi S_t)}$

> [!question]- SHF9. Stress and sizing, solid shaft (for hollow, replace $D^3$ by $D_o^3(1 - k^4)$): Combined, shear theory
> $S_s = 16T_e/(\pi D^3)$ ; $T_e = \sqrt{(k_mM)^2 + (k_tT)^2}$

> [!question]- SHF10. Stress and sizing, solid shaft (for hollow, replace $D^3$ by $D_o^3(1 - k^4)$): Combined, normal stress theory
> $S_t = 32M_e/(\pi D^3)$ ; $M_e = \tfrac{1}{2}(k_mM + T_e)$

> [!question]- SHF11. Stress and sizing, solid shaft (for hollow, replace $D^3$ by $D_o^3(1 - k^4)$): Transverse shear
> $S_s = 4V/(3A)$

> [!question]- SHF12. Bending moments: Central load
> $FL/4$

> [!question]- SHF13. Bending moments: Off-centre load
> $Fab/L$

> [!question]- SHF14. Bending moments: Overhung load
> $Fa$

> [!question]- SHF15. Bending moments: Two planes
> $M = \sqrt{M_v^2 + M_h^2}$ at each station

> [!question]- SHF16. Rigidity and hollow shafts: Angle of twist
> $\theta = TL/(JG)$ rad

> [!question]- SHF17. Rigidity and hollow shafts: Diameter for a twist limit
> $D = \sqrt[4]{32TL/(\pi G\theta)}$

> [!question]- SHF18. Rigidity and hollow shafts: Hollow to solid, same $D_o$
> weight $1 - k^2$; strength and stiffness $1 - k^4$

> [!question]- SHF19. Rigidity and hollow shafts: Stress concentration
> $\sigma_{max} = K_t\sigma_{nom}$; $\tau_{max} = K_{ts}\tau_{nom}$

> [!question]- SHF20. ASME commercial steel shafting allowable stresses (without and with keyway)
> Without keyway: 56 MPa shear, 112 MPa tension; with keyway (25% reduction): 42 MPa shear, 84 MPa tension. Specified steel: $\tau = \min(0.30\sigma_{el}, 0.18\sigma_u)$.

> [!question]- SHF21. Combined bending, torsion and axial load $F$: modified bending term
> Replace $k_m M$ by $k_m M + \dfrac{\alpha F D_o(1 + k^2)}{8}$ ($\alpha = 1$ tension; $\alpha = 1/[1 - 0.0044(L/K)]$ compression for $L/K < 115$)

> [!question]- SHF22. Machinery's Handbook lateral deflection limit and max bearing spacing (ft, $D$ in in)
> Linear deflection $\le 0.010$ in/ft; $L = 8.95 D^{2/3}$ ft (self-weight only), $L = 5.2 D^{2/3}$ ft (with pulleys)


## Problems with fresh numbers

### SH1

A line shaft rotating at 200 rpm transmits 50 kW. The allowable shear stress is 40 MPa. Neglect bending.

> [!question]- Part 1. Find the torque.
> **Hint**
>
> $T = 60P/(2\pi N)$, with $P$ in watts
>
> **Work**
>
> $T = 60(50 \times 10^3)/(2\pi \times 200) = 2,387.3$ N·m
>
> **Answer:** $T = 2,387.3$ N·m

> [!question]- Part 2. Find the shaft diameter.
> **Hint**
>
> $D = \sqrt[3]{16T/(\pi S_s)}$, torque in N·mm
>
> **Work**
>
> $D = \sqrt[3]{16(2,387.3 \times 10^3)/(\pi \times 40)} = 67.2$ mm
>
> **Answer:** $D = 67.24$ mm

### SH2

A hollow shaft with $k = D_i/D_o = 0.6$ transmits 25 kW at 200 rpm. The allowable shear stress is 50 MPa.

> [!question]- Part 1. Find the outside diameter.
> **Hint**
>
> $D_o = \sqrt[3]{16T/[\pi S_s(1 - k^4)]}$
>
> **Work**
>
> $T = 1,193.7$ N·m
>
> $D_o = \sqrt[3]{16(1,193.7 \times 10^3)/[\pi \times 50(1 - 0.6^4)]} = 51.89$ mm
>
> **Answer:** $D_o = 51.89$ mm

> [!question]- Part 2. Find the inside diameter.
> **Hint**
>
> $D_i = kD_o$
>
> **Work**
>
> $D_i = 0.6 \times 51.89 = 31.13$ mm
>
> **Answer:** $D_i = 31.13$ mm

### SH3

A solid shaft carries a bending moment of 1000 N·m and a torque of 6000 N·m. Allowable stresses: 83.3 MPa in shear, 120 MPa in tension.

> [!question]- Part 1. Find the equivalent twisting moment and the diameter by the shear theory.
> **Hint**
>
> $T_e = \sqrt{M^2 + T^2}$; $D = \sqrt[3]{16T_e/(\pi S_s)}$
>
> **Work**
>
> $T_e = 6,082.8$ N·m
>
> $D = 71.9$ mm
>
> **Answer:** $T_e = 6,082.8$ N·m; $D = 71.91$ mm

> [!question]- Part 2. Find the equivalent bending moment and the diameter by the normal stress theory.
> **Hint**
>
> $M_e = \tfrac{1}{2}(M + T_e)$; $D = \sqrt[3]{32M_e/(\pi S_t)}$
>
> **Work**
>
> $M_e = 3,541.4$ N·m
>
> $D = 67.0$ mm
>
> **Answer:** $M_e = 3,541.4$ N·m; $D = 66.99$ mm

> [!question]- Part 3. Which diameter governs?
> **Hint**
>
> The larger.
>
> **Work**
>
> $D = 71.9$ mm
>
> **Answer:** $D = 71.91$ mm

### SH4

A pulley is overhung 400 mm from the bearing. The belt tensions are 4000 N and 2000 N, both vertically downward. The pulley diameter is 1.2 m. The allowable shear stress is 42 MPa.

> [!question]- Part 1. Find the bending moment at the bearing and the torque.
> **Hint**
>
> Sum of tensions bends; difference twists.
>
> **Work**
>
> $M = (4000 + 2000)(400/1000) = 2,400.0$ N·m
>
> $T = (4000 - 2000)(1.2/2) = 1,200.0$ N·m
>
> **Answer:** $M = 2,400.0$ N·m; $T = 1,200.0$ N·m

> [!question]- Part 2. Find the shaft diameter.
> **Hint**
>
> $T_e = \sqrt{M^2 + T^2}$
>
> **Work**
>
> $T_e = 2,683.3$ N·m
>
> $D = 68.8$ mm
>
> **Answer:** $D = 68.78$ mm

### SH5

A rotating shaft carries a central load of 1500 N between bearings 2 m apart and a torque of 1200 N·m. The load is gradually applied: $k_m = 1.5$, $k_t = 1.0$. Allowable stresses: 42 MPa in shear, 56 MPa in tension.

> [!question]- Part 1. Find the bending moment and the factored equivalent twisting moment.
> **Hint**
>
> $M = WL/4$; $T_e = \sqrt{(k_mM)^2 + (k_tT)^2}$
>
> **Work**
>
> $M = 750.0$ N·m
>
> $T_e = \sqrt{(1.5 \times 750.0)^2 + 1200^2} = 1,644.9$ N·m
>
> **Answer:** $M = 750.0$ N·m; $T_e = 1,644.9$ N·m

> [!question]- Part 2. Find the diameter by each theory.
> **Hint**
>
> $M_e = \tfrac{1}{2}(k_mM + T_e)$
>
> **Work**
>
> Shear: $D = 58.4$ mm
>
> $M_e = 1,384.9$ N·m; normal stress: $D = 63.2$ mm
>
> **Answer:** $D_{shear} = 58.43$ mm; $D_{normal} = 63.16$ mm

### SH6

A steel spindle transmits 5 kW at 600 rpm. The twist must not exceed 0.25° per metre. $G = 84$ GPa.

> [!question]- Part 1. Find the diameter for rigidity.
> **Hint**
>
> $D^4 = 32TL/(\pi G\theta)$, $\theta$ in radians, $L = 1000$ mm
>
> **Work**
>
> $T = 79.58$ N·m; $\theta = 0.004363$ rad
>
> $D = 38.56$ mm
>
> **Answer:** $D = 38.56$ mm

> [!question]- Part 2. Find the shear stress at that diameter.
> **Hint**
>
> $\tau = 16T/(\pi D^3)$
>
> **Work**
>
> $\tau = 7.07$ MPa
>
> **Answer:** $\tau = 7.067$ MPa

### SH7

A transmission shaft is to deliver 30 hp at 200 rpm. Use the PSME empirical formulas.

> [!question]- Part 1. Find the required diameter as a main power-transmitting shaft.
> **Hint**
>
> $P = D^3 N / 80$ (hp, in, rpm)
>
> **Work**
>
> $D = \sqrt[3]{80(30)/200} = 2.29$ in
>
> **Answer:** $D_{main} = 2.289$ in

> [!question]- Part 2. Find the required diameter as a line shaft carrying pulleys.
> **Hint**
>
> $P = D^3 N / 53.5$ (hp, in, rpm)
>
> **Work**
>
> $D = \sqrt[3]{53.5(30)/200} = 2.00$ in
>
> **Answer:** $D_{line} = 2.002$ in


## Terms

> [!question]- SHT1. Define or state: Shaft.
> A **shaft** is a rotating machine element, usually circular in cross-section, used to transmit power from one part to another, or from a machine that produces power to a machine that absorbs it.

> [!question]- SHT2. Define or state: Polar moment of inertia.
> **Polar moment of inertia** $J$ is the geometric measure of a section's resistance to twisting. It governs the angle of twist.
>
> Formula, solid shaft: $J = \dfrac{\pi D^4}{32}$
>
> Units: mm⁴.

> [!question]- SHT3. Define or state: Polar section modulus.
> **Polar section modulus** $Z_p$ is the geometric measure of a section's strength in torsion. It links torque directly to the peak shear stress at the surface: $T = S_s Z_p$.
>
> Formula, solid shaft: $Z_p = \dfrac{J}{r_{max}} = \dfrac{\pi D^3}{16}$

> [!question]- SHT4. Define or state: Equivalent twisting moment.
> The **equivalent twisting moment** $T_e$ is the single torque that, acting alone, would produce the same maximum shear stress as $M$ and $T$ acting together.
>
> Formula: $T_e = \sqrt{M^2 + T^2}$

> [!question]- SHT5. Define or state: Equivalent bending moment.
> The **equivalent bending moment** $M_e$ is the single bending moment that, acting alone, would produce the same maximum normal stress as $M$ and $T$ acting together.
>
> Formula: $M_e = \tfrac{1}{2}\left(M + \sqrt{M^2 + T^2}\right) = \tfrac{1}{2}(M + T_e)$

> [!question]- SHT6. Define or state: Stress concentration factor.
> The **theoretical stress concentration factor** is the ratio of the peak local stress at a change of section to the nominal stress computed from the simple formula.
>
> Formulas: $\sigma_{max} = K_t\,\sigma_{nom}$ for normal stress; $\tau_{max} = K_{ts}\,\tau_{nom}$ for shear stress.


## Theory check

> [!question]- SHC1. A shaft transmits 30 kW at 500 rpm in pure torsion with an allowable shear stress of 40 MPa. Find the diameter.
> $T = 60(30\,000)/(2\pi \times 500) = 573.0\ \text{N·m} = 572\,960\ \text{N·mm}$. $D = \sqrt[3]{16(572\,960)/(\pi \times 40)} = 41.8\ \text{mm}$; use 42 mm.

> [!question]- SHC2. A problem gives $M$, $T$ and only an allowable shear stress. Which equivalent moment is used, and with which constant?
> The equivalent twisting moment $T_e = \sqrt{M^2 + T^2}$, with $D = \sqrt[3]{16T_e/(\pi S_s)}$. The constant 32 belongs to $M_e$ and the tensile stress.

> [!question]- SHC3. A rotating shaft carries a perfectly steady belt pull. Why is $k_m = 1.5$ and not 1.0?
> Rotation under a load of fixed direction makes the bending stress in every fibre completely reversed, once per revolution. The load is steady but the stress is cyclic, so a fatigue allowance is needed even with no shock. The torque does not reverse, so $k_t = 1.0$.

> [!question]- SHC4. In a two-plane problem the vertical moment is largest at station 1 and the horizontal moment is largest at station 2. A student combines those two maxima. What is wrong?
> The resultant must be formed at one station from the two moments acting there. Combining maxima from different stations gives a moment that exists nowhere on the shaft and oversizes it. Compute $M = \sqrt{M_v^2 + M_h^2}$ at each station and take the largest.

> [!question]- SHC5. A belt pulley has tensions of 3000 N and 1000 N on a 400 mm diameter pulley. What force bends the shaft and what torque twists it?
> Bending force: the sum, 4000 N (when both tensions act in the same direction). Torque: the difference times the radius, $(3000 - 1000)(0.2) = 400\ \text{N·m}$.

> [!question]- SHC6. A hollow shaft has $k = 0.6$. For the same outside diameter as a solid shaft, what fractions of the weight and of the torsional strength does it have?
> Weight: $1 - 0.6^2 = 0.64$. Strength: $1 - 0.6^4 = 0.870$. It keeps 87 % of the strength with 64 % of the weight.

> [!question]- SHC7. A general transmission shaft is 50 mm in diameter. Over what length may it twist 1°, and what torque produces that twist if $G = 80\ \text{GPa}$?
> Length: 20 diameters, 1000 mm. $J = \pi(50)^4/32 = 613\,592\ \text{mm}^4$. $T = \theta JG/L = (0.017\,453)(613\,592)(80\,000)/1000 = 856\,700\ \text{N·mm} = 857\ \text{N·m}$.

> [!question]- SHC8. Rank the three empirical formulas by the power they allow for the same shaft and speed.
> Short shafts and countershafts ($D^3N/38$) allow the most, line shafts carrying pulleys ($D^3N/53.5$) less, main power-transmitting shafts ($D^3N/80$) the least.
