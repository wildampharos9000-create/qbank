---
type: reviewer
area: "Machine Design, Materials and Shop Practice"
subject: Machine Design 1
topic: "Shafts & keys"
lesson: "Lesson 03 Shaft Design"
drill: md1-shafts
board-subject: MD
tags:
  - machine-design-1
  - reviewer
semester: 4th Year - 1st Semester
---
# Shaft Design - Reviewer

> [!abstract] What this lesson asks for
> - Shaft types and manufacture
> - Power, torque and empirical sizing
> - Pure torsion, solid and hollow shafts
> - Bending and combined loading
> - Equivalent twisting and bending moments
> - ASME shock and fatigue factors
> - Torsional rigidity

Full treatment, derivations and every worked step: [[Shaft Design]].

## 1. Terms

- A **shaft** is a rotating machine element, usually circular in cross-section, used to transmit power from one part to another, or from a machine that produces power to a machine that absorbs it.
- **Polar moment of inertia** $J$ is the geometric measure of a section's resistance to twisting. It governs the angle of twist. Formula, solid shaft: $J = \dfrac{\pi D^4}{32}$
- **Polar section modulus** $Z_p$ is the geometric measure of a section's strength in torsion. It links torque directly to the peak shear stress at the surface: $T = S_s Z_p$. Formula, solid shaft: $Z_p = \dfrac{J}{r_{max}} = \dfrac{\pi D^3}{16}$
- The **equivalent twisting moment** $T_e$ is the single torque that, acting alone, would produce the same maximum shear stress as $M$ and $T$ acting together. Formula: $T_e = \sqrt{M^2 + T^2}$
- The **equivalent bending moment** $M_e$ is the single bending moment that, acting alone, would produce the same maximum normal stress as $M$ and $T$ acting together. Formula: $M_e = \tfrac{1}{2}\left(M + \sqrt{M^2 + T^2}\right) = \tfrac{1}{2}(M + T_e)$
- The **theoretical stress concentration factor** is the ratio of the peak local stress at a change of section to the nominal stress computed from the simple formula. Formulas: $\sigma_{max} = K_t\,\sigma_{nom}$ for normal stress; $\tau_{max} = K_{ts}\,\tau_{nom}$ for shear stress.

## 2. Formulas

**Power and torque**

| Quantity | Formula |
|---|---|
| Power | $P = 2\pi NT/60$ (W, N·m, rpm) |
| SI shortcut | $P_{\text{kW}} = NT/9550$ |
| English | $P_{\text{hp}} = TN/63\,025$ (lb·in, rpm) |
| Belt pulley | bending force $T_1 + T_2$; torque $(T_1 - T_2)R$ |
| Gear | $F_t = T/R$; $F_r = F_t \tan\phi$ |
| Empirical, hp, in, rpm | main $D^3N/80$; line $D^3N/53.5$; short $D^3N/38$ |

![[14.3-06-belt-drive-tensions.webp|420]]
*Belt drive: T1 + T2 bends the shaft, (T1 − T2)R turns it. Slide 8.*

![[14.3-07-gear-tooth-force-components.webp|420]]
*Gear force: tangential F_t (torque) and radial F_r (bending). Slide 8.*

**Stress and sizing, solid shaft** (for hollow, replace $D^3$ by $D_o^3(1 - k^4)$)

| Loading | Stress | Diameter |
|---|---|---|
| Torsion | $S_s = 16T/(\pi D^3)$ | $D = \sqrt[3]{16T/(\pi S_s)}$ |
| Bending | $S_t = 32M/(\pi D^3)$ | $D = \sqrt[3]{32M/(\pi S_t)}$ |
| Combined, shear theory | $S_s = 16T_e/(\pi D^3)$ | $T_e = \sqrt{(k_mM)^2 + (k_tT)^2}$ |
| Combined, normal stress theory | $S_t = 32M_e/(\pi D^3)$ | $M_e = \tfrac{1}{2}(k_mM + T_e)$ |
| Transverse shear | $S_s = 4V/(3A)$ | |

![[14.3-11-torsion-stress-solid-hollow.webp|420]]
*Torsional shear stress, solid and hollow shaft: zero at the centre, largest at the surface. Slide 23.*

**Bending moments**

| Case | $M_{max}$ |
|---|---|
| Central load | $FL/4$ |
| Off-centre load | $Fab/L$ |
| Overhung load | $Fa$ |
| Two planes | $M = \sqrt{M_v^2 + M_h^2}$ at each station |

![[14.3-12-sfd-bmd-simply-supported.webp|420]]
*Central load P on a simple span: shear ±P/2, bending moment PL/4. Slide 29.*

![[14.3-23-gear-and-pulley-example-14.10.webp|420]]
*Loads in two planes: gear C and pulley D between bearings A and B (Example 14.10). Slide 51.*

**Rigidity and hollow shafts**

| Quantity | Formula |
|---|---|
| Angle of twist | $\theta = TL/(JG)$ rad |
| Diameter for a twist limit | $D = \sqrt[4]{32TL/(\pi G\theta)}$ |
| Hollow to solid, same $D_o$ | weight $1 - k^2$; strength and stiffness $1 - k^4$ |
| Stress concentration | $\sigma_{max} = K_t\sigma_{nom}$; $\tau_{max} = K_{ts}\tau_{nom}$ |

![[14.3-32-stress-flow-at-shoulder.webp|420]]
*Stress concentration at a change of section. Slide 66.*

## 3. Worked answers

- **Worked Example 1. Solid shaft in pure torsion (Example 14.1):** $D = 48.7\ \text{mm}$; use **50 mm**.
- **Worked Example 2. Sizing for peak torque (Example 14.2):** $D = 159.4\ \text{mm}$; use **160 mm**.
- **Worked Example 3. Solid and hollow shaft for the same duty (Example 14.3):** Solid: $D = 47.6\ \text{mm}$, use **48 mm**. Hollow: $D_o = 48.67\ \text{mm}$, use **50 mm** outside and **25 mm** inside.
- **Worked Example 4. Railway wagon axle in pure bending (Example 14.4):** $D = 79.86\ \text{mm}$; use **80 mm**.
- **Worked Example 5. Both theories with a factor of safety (Example 14.5):** The larger value governs: $D = 86.1\ \text{mm}$ (shear theory); use **90 mm**.
- **Worked Example 6. Gear at midspan, loads in two planes (Example 14.6):** $D = 32.1\ \text{mm}$; use **35 mm**.
- **Worked Example 7. Overhung belt pulley (Example 14.8):** $D = 78.2\ \text{mm}$; use **80 mm**.
- **Worked Example 8. Gear and pulley, loads in two planes (Example 14.10):** $M_{max} = 887.7\ \text{N·m}$ at the pulley; $D = 52.4\ \text{mm}$; use **55 mm**.
- **Worked Example 9. Two gears in perpendicular planes (Example 14.11):** $D = 46.9\ \text{mm}$; use **50 mm**.
- **Worked Example 10. Rotating shaft, gradually applied load (Example 14.12):** The normal stress theory governs: $D = 57.8\ \text{mm}$; use **60 mm**.
- **Worked Example 11. Overhung pulley with shock factors (Example 14.13):** $D = 34.2\ \text{mm}$; use **35 mm**.
- **Worked Example 12. Pulley and gear overhung at opposite ends (Example 14.14):** $D = 69.7\ \text{mm}$; use **70 mm**.
- **Worked Example 13. Two gears on a long shaft, both theories (Example 14.15):** The normal stress theory governs: $D = 95.8\ \text{mm}$; use **100 mm**.
- **Worked Example 14. Hoisting winch drive (Example 14.16):** (1) $P_{motor} = 8.33\ \text{kW}$. (2) $T = 2000\ \text{N·m}$. (3) The shear theory governs: $D = 74.2\ \text{mm}$; use **75 mm**.
- **Worked Example 15. Spindle sized for rigidity (Example 14.21):** (1) $D = 33.94\ \text{mm}$; use **35 mm**. (2) $\tau = 6.22\ \text{MPa}$ at the computed diameter, 5.67 MPa at 35 mm.
- **Worked Example 16. Hollow against solid, same outside diameter (Example 14.22):** The hollow shaft has **75 %** of the weight and **93.75 %** of both the strength and the stiffness of the solid shaft.

## 4. Traps

1. **Convert torque to N·mm** before dividing by a stress in MPa. N·m with MPa gives a diameter 10 times too small.
2. **Power in watts** in $T = 60P/(2\pi N)$; 20 kW is 20 000.
3. **16 with torque and shear stress; 32 with bending moment and tensile stress.**
4. **$M_e$ is half of $(M + T_e)$.** The half is the term most often dropped.
5. **Apply $k_m$ to $M$ and $k_t$ to $T$ before squaring**, not to $T_e$ afterwards.
6. **Size for the maximum torque** when the problem states that it exceeds the mean.
7. **Belt pulley: sum of tensions bends, difference twists.**
8. **Combine $M_v$ and $M_h$ at the same station.**
9. **Overhung load: maximum moment at the bearing.** Central load: at the centre, $FL/4$, not $FL/2$.
10. **With two allowable stresses given, compute both diameters and take the larger.**
11. **Twist limits need radians** in the formula; 1° is 0.017 45 rad.
12. **Rigidity uses a fourth root, strength a cube root.**
13. **Empirical formulas are in hp, inches and rpm.**
14. **Hollow shaft comparisons depend on what is held equal.** Same outside diameter: weight $1 - k^2$, strength $1 - k^4$. Same strength: the hollow shaft is slightly larger outside.
15. **$k_t$ (ASME torsion factor) is not $K_t$ (stress concentration factor).**
16. **Round up, never down, to the standard size.**
