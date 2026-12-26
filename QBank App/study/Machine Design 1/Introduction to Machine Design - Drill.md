---
type: drill-set
generated: drill_to_md
drill: md1-intro
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Machine Design 1
semester: 4th Year - 1st Semester
topic: "Lesson 01 Introduction to Machine Design"
companion: "[[Introduction to Machine Design]]"
tags:
  - drill
---
# Introduction to Machine Design - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Introduction to Machine Design]].

## Formulas from memory

> [!question]- INF1. Stress: Normal stress
> $\sigma = F/A$ ; $A$ perpendicular to $F$

> [!question]- INF2. Stress: Shear stress
> $\tau = V/A$ ; $A$ parallel to $V$

> [!question]- INF3. Stress: Bearing stress
> $\sigma_b = P/(d\,t)$ ; projected area

> [!question]- INF4. Stress: Punching force
> $F = \tau_{ult}\,\pi d\,t$ ; round hole

> [!question]- INF5. Stress: Factor of safety
> $N = \sigma_y/\sigma_w$ ; ultimate strength for brittle materials

> [!question]- INF6. Strain and elastic constants: Hooke's law
> $\sigma = E\varepsilon$, $\tau = G\gamma$

> [!question]- INF7. Strain and elastic constants: Linear strain
> $\varepsilon = \Delta L/L$

> [!question]- INF8. Strain and elastic constants: Axial deformation
> $\delta = FL/(AE)$

> [!question]- INF9. Strain and elastic constants: Poisson's ratio
> $\nu = -\varepsilon_{\text{lateral}}/\varepsilon_{\text{linear}}$

> [!question]- INF10. Strain and elastic constants: Bulk modulus
> $K = \sigma/\varepsilon_v$

> [!question]- INF11. Strain and elastic constants: Relations
> $E = 2G(1+\nu) = 3K(1-2\nu) = 9KG/(3K+G)$

> [!question]- INF12. Thermal, impact, energy: Thermal deformation
> $\delta_T = \alpha L \Delta T$

> [!question]- INF13. Thermal, impact, energy: Thermal stress, fully restrained
> $\sigma = E\alpha\Delta T$

> [!question]- INF14. Thermal, impact, energy: Thermal stress, with a gap
> $\sigma = E(\alpha L\Delta T - \text{gap})/L$

> [!question]- INF15. Thermal, impact, energy: Impact stress
> $\sigma' = \sigma_{st}\left(1 + \sqrt{1 + 2h/\delta_{st}}\right)$

> [!question]- INF16. Thermal, impact, energy: Modulus of resilience
> $U_r = \sigma_y^2/(2E)$

> [!question]- INF17. Torsion and bending: Torsional shear stress
> $\tau = Tr/J$; solid: $16T/(\pi d^3)$

> [!question]- INF18. Torsion and bending: Polar moment
> solid $\pi d^4/32$; hollow $\pi(d_o^4 - d_i^4)/32$

> [!question]- INF19. Torsion and bending: Angle of twist
> $\theta = TL/(JG)$, radians

> [!question]- INF20. Torsion and bending: Series shafts
> $T$ equal, $\theta$ adds

> [!question]- INF21. Torsion and bending: Parallel shafts
> $\theta$ equal, $T$ adds, $T_1/T_2 = J_1G_1/(J_2G_2)$ for equal lengths

> [!question]- INF22. Torsion and bending: Bending stress
> $\sigma_b = Mc/I$; solid round: $32M/(\pi d^3)$

> [!question]- INF23. Cyclic stress: Mean stress
> $\sigma_m = (\sigma_{max} + \sigma_{min})/2$

> [!question]- INF24. Cyclic stress: Alternating stress
> $\sigma_a = (\sigma_{max} - \sigma_{min})/2$

> [!question]- INF25. Static failure theories: Absolute maximum shear stress (3D)
> $\tau_{\max,\text{abs}} = (\sigma_A - \sigma_C)/2$, where $\sigma_A \ge \sigma_B \ge \sigma_C$ (include $\sigma_3 = 0$ in plane stress)

> [!question]- INF26. Static failure theories: Tresca (Guest's / MSST) criterion and pure shear limit
> $\sigma_A - \sigma_C = S_y / N$; pure shear $S_{ys} = 0.500\,S_y$

> [!question]- INF27. Static failure theories: von Mises (Distortion Energy) stress in plane stress and pure shear limit
> $\sigma' = \sqrt{\sigma_1^2 - \sigma_1\sigma_2 + \sigma_2^2} = \sqrt{\sigma^2 + 3\tau^2} = S_y/N$; pure shear $S_{ys} = S_y/\sqrt{3} \approx 0.577\,S_y$

> [!question]- INF28. Static failure theories: Rankine (Maximum Normal Stress) criterion for brittle shafts
> $\sigma_{\max} = \tfrac{1}{2}\left(\sigma + \sqrt{\sigma^2 + 4\tau^2}\right) = S_{ut}/N$

> [!question]- INF29. Static failure theories: Brittle Coulomb-Mohr criterion (fourth quadrant)
> $\dfrac{\sigma_A}{S_{ut}} - \dfrac{\sigma_C}{S_{uc}} = \dfrac{1}{N}$ for $\sigma_A \ge 0 \ge \sigma_C$

> [!question]- INF30. Static failure theories: Saint-Venant's maximum principal strain criterion
> $\sigma_1 - \nu(\sigma_2 + \sigma_3) = S_y / N$

> [!question]- INF31. Fracture mechanics: Mode I stress intensity factor and safety factor
> $K_I = \beta\,\sigma\sqrt{\pi a}$; $n_f = K_{Ic}/K_I$ ($a$ = half-length for central crack, full length for edge crack)

> [!question]- INF32. Fracture mechanics: Critical crack length $a_c$
> $a_c = \dfrac{1}{\pi}\left(\dfrac{K_{Ic}}{\beta\,\sigma}\right)^2$ (total critical central crack is $2a_c$)


## Problems with fresh numbers

### IN1

A punch press stamps a 28 mm diameter hole in a 6 mm thick steel plate. The ultimate shear strength of the plate is 250 MPa.

> [!question]- Part 1. Find the minimum punching force.
> **Hint**
>
> Sheared area is the wall of the slug: $A_s = \pi d t$
>
> **Work**
>
> $A_s = \pi(28)(6) = 527.79$ mm²
>
> $F = \tau A_s = 250 \times 527.79 = 131.95$ kN
>
> **Answer:** $F = 131.95$ kN

> [!question]- Part 2. Find the compressive stress in the punch.
> **Hint**
>
> $\sigma_c = F/(\pi d^2/4)$
>
> **Work**
>
> $\sigma_c = 131.95 \times 1000 / (\tfrac{\pi}{4} \times 28^2) = 214.3$ MPa
>
> **Answer:** $\sigma_c = 214.3$ MPa

### IN2

A 2500 mm bar sits between two rigid walls with a gap of 0.8 mm at one end. $E = 200$ GPa, $\alpha = 23 \times 10^{-6}$ /°C. Its temperature rises by 80 °C.

> [!question]- Part 1. Find the free thermal expansion.
> **Hint**
>
> $\delta_T = \alpha L \Delta T$
>
> **Work**
>
> $\delta_T = 23 \times 10^{-6} \times 2500 \times 80 = 4.600$ mm
>
> **Answer:** $\delta_T = 4.600$ mm

> [!question]- Part 2. Find the stress in the bar.
> **Hint**
>
> Only the expansion beyond the gap is blocked: $\sigma = E(\delta_T - \text{gap})/L$
>
> **Work**
>
> Blocked: $4.600 - 0.8 = 3.800$ mm
>
> $\sigma = 200 \times 1000 \times 3.800 / 2500 = 304.0$ MPa
>
> **Answer:** $\sigma = 304.0$ MPa

### IN3

An isotropic metal has bulk modulus $K = 140$ GPa and shear modulus $G = 70$ GPa.

> [!question]- Part 1. Find Young's modulus.
> **Hint**
>
> $E = 9KG/(3K + G)$
>
> **Work**
>
> $E = 9(140)(70)/(3 \times 140 + 70) = 180.0$ GPa
>
> **Answer:** $E = 180.0$ GPa

> [!question]- Part 2. Find Poisson's ratio.
> **Hint**
>
> $E = 2G(1 + \nu)$
>
> **Work**
>
> $\nu = 180.0/(2 \times 70) - 1 = 0.286$
>
> **Answer:** $\nu = 0.2857$

### IN4

A solid steel core 20 mm in diameter ($G = 80$ GPa) is pressed into a brass sleeve of 20 mm inside and 30 mm outside diameter ($G = 40$ GPa). The composite shaft carries 1400 N·m.

> [!question]- Part 1. Find the torque carried by the brass sleeve.
> **Hint**
>
> Equal twist: $T_s/T_b = J_sG_s/(J_bG_b)$
>
> **Work**
>
> $J_s = 15,708$, $J_b = 63,814$ mm⁴; $T_s/T_b = 0.4923$
>
> $T_b = 1400/(1 + 0.4923) = 938.1$ N·m
>
> **Answer:** $T_b = 938.1$ N·m

> [!question]- Part 2. Find the maximum shear stress in the brass.
> **Hint**
>
> $\tau = T_b r/J_b$ at the outer radius
>
> **Work**
>
> $\tau_b = 938.1 \times 1000 \times (30/2)/63,814 = 220.5$ MPa
>
> **Answer:** $\tau_b = 220.5$ MPa

### IN5

A rotating axle has a completely reversed bending stress of ±200 MPa at its outer fibres. A steady axial tension then adds a uniform stress of +50 MPa.

> [!question]- Part 1. Find the maximum and minimum stresses.
> **Hint**
>
> The two normal stresses add algebraically.
>
> **Work**
>
> $\sigma_{max} = 200 + 50 = 250$ MPa; $\sigma_{min} = -200 + 50 = -150$ MPa
>
> **Answer:** $\sigma_{max} = 250.0$ MPa; $\sigma_{min} = -150.0$ MPa

> [!question]- Part 2. Find the mean and alternating stresses.
> **Hint**
>
> $\sigma_m = (\sigma_{max} + \sigma_{min})/2$; $\sigma_a = (\sigma_{max} - \sigma_{min})/2$
>
> **Work**
>
> $\sigma_m = 50$ MPa; $\sigma_a = 200$ MPa
>
> **Answer:** $\sigma_m = 50.00$ MPa; $\sigma_a = 200.0$ MPa

### IN6

A weight of 600 N falls 50 mm onto the collar of a vertical steel bar 2 m long with a cross-section of 300 mm². $E = 200$ GPa.

> [!question]- Part 1. Find the static stress and static deflection.
> **Hint**
>
> $\sigma_{st} = W/A$; $\delta_{st} = WL/(AE)$
>
> **Work**
>
> $\sigma_{st} = 2.000$ MPa; $\delta_{st} = 0.02000$ mm
>
> **Answer:** $\sigma_{st} = 2.000$ MPa; $\delta_{st} = 0.02000$ mm

> [!question]- Part 2. Find the impact stress.
> **Hint**
>
> $\sigma' = \sigma_{st}(1 + \sqrt{1 + 2h/\delta_{st}})$
>
> **Work**
>
> Impact factor $= 71.72$
>
> $\sigma' = 2.000 \times 71.72 = 143.4$ MPa
>
> **Answer:** $\sigma' = 143.4$ MPa

### IN7

A closed thin-walled ductile tube carries internal pressure and torque, giving plane-stress principal stresses $\sigma_1 = 90$ MPa and $\sigma_2 = 20$ MPa ($\sigma_3 = 0$). The tensile yield strength is $S_y = 280$ MPa.

> [!question]- Part 1. Find the factor of safety using Tresca's maximum shear stress theory.
> **Hint**
>
> Include $\sigma_3 = 0$: $\sigma_A = \sigma_1$, $\sigma_C = 0$, so $N = S_y / (\sigma_1 - 0)$.
>
> **Work**
>
> $N_{\text{Tresca}} = 280 / (90 - 0) = 3.11$
>
> **Answer:** $N_{Tresca} = 3.111$

> [!question]- Part 2. Find the von Mises equivalent stress and factor of safety.
> **Hint**
>
> $\sigma' = \sqrt{\sigma_1^2 - \sigma_1\sigma_2 + \sigma_2^2}$; $N = S_y / \sigma'$.
>
> **Work**
>
> $\sigma' = \sqrt{ 90^2 - (90)(20) + 20^2 } = 81.85$ MPa; $N_{\text{vM}} = 280 / 81.85 = 3.42$
>
> **Answer:** $\sigma' = 81.85$ MPa; $N_{vM} = 3.421$

### IN8

A gray cast-iron element ($S_{ut} = 220$ MPa, $S_{uc} = 540$ MPa) carries $\sigma_x = 80$ MPa, $\sigma_y = -40$ MPa, and $\tau_{xy} = 25$ MPa.

> [!question]- Part 1. Find the maximum principal tensile stress $\sigma_1$ and minimum principal stress $\sigma_3$.
> **Hint**
>
> $\sigma_{1,3} = \dfrac{\sigma_x + \sigma_y}{2} \pm \sqrt{\left(\dfrac{\sigma_x - \sigma_y}{2}\right)^2 + \tau_{xy}^2}$.
>
> **Work**
>
> $\sigma_{\text{avg}} = 20.00$ MPa, $R = 65.00$ MPa; $\sigma_1 = 85.00$ MPa, $\sigma_3 = -45.00$ MPa
>
> **Answer:** $\sigma_1 = 85.00$ MPa; $\sigma_3 = -45.00$ MPa

> [!question]- Part 2. Find the factor of safety by Rankine's theory and by Brittle Coulomb-Mohr.
> **Hint**
>
> Rankine: $S_{ut}/\sigma_1$; BCM: $1/N = \sigma_1/S_{ut} - \sigma_3/S_{uc}$.
>
> **Work**
>
> $N_{\text{Rankine}} = 220 / 85.00 = 2.59$; $N_{\text{BCM}} = 1 / (85.00/220 - (-45.00)/540) = 2.13$
>
> **Answer:** $N_{Rankine} = 2.588$; $N_{BCM} = 2.129$

### IN9

A ductile steel pin with tensile yield strength $S_y = 360$ MPa is designed with a factor of safety $N = 3.0$ under pure shear.

> [!question]- Part 1. Find the allowable shear stress by Tresca and by Distortion Energy (von Mises).
> **Hint**
>
> Tresca: $0.500\,S_y / N$; Distortion Energy: $(S_y/\sqrt{3})/N \approx 0.577\,S_y/N$.
>
> **Work**
>
> Tresca: $0.5(360)/3.0 = 60.0$ MPa; Distortion Energy: $(360/\sqrt{3})/3.0 = 69.3$ MPa
>
> **Answer:** $\tau_{Tresca} = 60.00$ MPa; $\tau_{DE} = 69.28$ MPa

### IN10

A wide steel plate ($\beta = 1.0$) with fracture toughness $K_{Ic} = 75$ $\text{MPa}\sqrt{\text{m}}$ has a central through-crack of total length $2a = 12$ mm under a uniform tensile stress of $\sigma = 220$ MPa.

> [!question]- Part 1. Find the Mode I stress intensity factor $K_I$ and the fracture safety factor $n_f$.
> **Hint**
>
> Convert half-crack length $a = (2a)/2$ to metres; $K_I = \beta\sigma\sqrt{\pi a}$.
>
> **Work**
>
> $a = 0.0060$ m; $K_I = 220\sqrt{\pi(0.0060)} = 30.20$ $\text{MPa}\sqrt{\text{m}}$; $n_f = 75/30.20 = 2.48$
>
> **Answer:** $K_I = 30.20$ MPa√m; $n_f = 2.483$

> [!question]- Part 2. Find the critical total crack length $2a_c$ in millimetres.
> **Hint**
>
> $a_c = (1/\pi)(K_{Ic}/(\beta\sigma))^2$ in metres; double for $2a_c$.
>
> **Work**
>
> $a_c = (1/\pi)(75/220)^2 = 36.99$ mm; $2a_c = 73.99$ mm
>
> **Answer:** $2a_c = 73.99$ mm


## Terms

> [!question]- INT1. Define or state: Stress.
> **Stress** is the internal resistance, per unit area, that a material offers against deformation when an external load acts on it.
>
> Formula: $\sigma = \dfrac{F}{A}$
>
> Units: Pa (N/m²) in SI, with MPa = N/mm² the working unit; psi in English units.

> [!question]- INT2. Define or state: Normal stress.
> **Normal stress** acts when the force is perpendicular to the cross-section. It is **tensile** when the force stretches the part and **compressive** when the force shortens it.
>
> Formula: $\sigma = \dfrac{F}{A}$, with $A$ the cross-sectional area perpendicular to the force.

> [!question]- INT3. Define or state: Shear stress.
> **Shear stress** acts when the force is parallel to the resisting area, so that layers of the material tend to slide past one another.
>
> Formula: $\tau = \dfrac{V}{A}$, with $V$ the shear force and $A$ the area parallel to it.

> [!question]- INT4. Define or state: Bearing stress.
> **Bearing stress** is the localized compressive stress at the contact surface between two parts, such as a bolt against the wall of its hole.
>
> Formula: $\sigma_b = \dfrac{P}{A_b} = \dfrac{P}{d\,t}$, with $d$ the fastener diameter and $t$ the plate thickness.

> [!question]- INT5. Define or state: Hooke's law.
> **Hooke's law** states that, within the elastic limit, stress is directly proportional to the strain it produces.
>
> Formulas: $\sigma = E\,\varepsilon$ for normal stress; $\tau = G\,\gamma$ for shear stress.

> [!question]- INT6. Define or state: Young's modulus.
> **Young's modulus** $E$, the modulus of elasticity, is the ratio of normal stress to linear strain. It measures **stiffness**: the resistance to stretching.
>
> Units: GPa. Steel is about 200 GPa.

> [!question]- INT7. Define or state: Shear modulus.
> **Shear modulus** $G$, the modulus of rigidity, is the ratio of shear stress to shear strain. It measures resistance to shearing distortion, and it is the modulus that governs twist in shafts.
>
> Units: GPa. Steel is about 80 GPa.

> [!question]- INT8. Define or state: Linear strain.
> **Linear strain** is the change in length divided by the original length under an axial load.
>
> Formula: $\varepsilon = \dfrac{\Delta L}{L}$
>
> Units: none (mm/mm).

> [!question]- INT9. Define or state: Poisson's ratio.
> **Poisson's ratio** $\nu$ is the ratio of lateral strain to linear strain. A bar that is stretched gets thinner; a bar that is compressed gets thicker.
>
> Formula: $\nu = -\dfrac{\varepsilon_{\text{lateral}}}{\varepsilon_{\text{linear}}}$

> [!question]- INT10. Define or state: Bulk modulus.
> **Bulk modulus** $K$ is the resistance of a material to uniform compression: the direct (hydrostatic) stress divided by the volumetric strain $\varepsilon_v = \Delta V / V$.
>
> Formula: $K = \dfrac{\sigma}{\varepsilon_v} = \dfrac{-p}{\Delta V / V}$

> [!question]- INT11. Define or state: Working stress.
> **Working stress** $\sigma_w$, also called the allowable or design stress, is the maximum stress a part is designed to carry in actual operation.

> [!question]- INT12. Define or state: Factor of safety.
> **Factor of safety** $N$ is the ratio of the material's failure stress to the working stress.
>
> Formula: $N = \dfrac{\sigma_y}{\sigma_w}$ for ductile materials under static load, where failure means yielding. For brittle materials, which have no yield point, the ultimate strength takes the place of $\sigma_y$.

> [!question]- INT13. Define or state: Thermal deformation.
> **Thermal deformation** is the change in length of a part caused by a temperature change.
>
> Formula: $\delta_T = \alpha\,L\,\Delta T$, with $\alpha$ the coefficient of thermal expansion.
>
> Units: $\alpha$ in 1/°C; $\delta_T$ in the units of $L$.

> [!question]- INT14. Define or state: Thermal stress.
> **Thermal stress** is the stress produced when thermal expansion or contraction is prevented.
>
> Formula, **fully restrained** part: $\sigma_{\text{thermal}} = E\,\alpha\,\Delta T$

> [!question]- INT15. Define or state: Impact stress.
> **Impact stress** is the magnified stress produced when a moving load strikes a part, because the kinetic energy of the load has to be absorbed as strain energy.
>
> Formula: $\sigma' = \sigma_{st}\left(1 + \sqrt{1 + \dfrac{2h}{\delta_{st}}}\right)$

> [!question]- INT16. Define or state: Strain energy.
> **Strain energy** $U$ is the energy stored in a material when it is deformed. For a bar loaded gradually within the elastic range, $U = \tfrac{1}{2}P\,\delta$, or per unit volume $u = \dfrac{\sigma^2}{2E}$.

> [!question]- INT17. Define or state: Resilience.
> **Resilience** is the capacity of a material to absorb energy when deformed elastically and to release it on unloading.

> [!question]- INT18. Define or state: Modulus of resilience.
> **Modulus of resilience** $U_r$ is the largest strain energy per unit volume that a material can absorb without permanent deformation.
>
> Formula: $U_r = \dfrac{\sigma_y^2}{2E}$
>
> Units: MPa = MJ/m³.

> [!question]- INT19. Define or state: Torsion formula.
> **Torsion** is the twisting of a member under a torque about its own axis. The shear stress is zero at the centre and largest at the outer surface.
>
> Formula: $\tau_{max} = \dfrac{T\,r}{J}$, with $T$ the torque, $r$ the outer radius and $J$ the polar moment of inertia.

> [!question]- INT20. Define or state: Angle of twist.
> **Angle of twist** $\theta$ is the rotation of one end of a shaft relative to the other.
>
> Formula: $\theta = \dfrac{T\,L}{J\,G}$
>
> Units: radians. Multiply by $180/\pi$ for degrees.

> [!question]- INT21. Define or state: Flexure formula.
> **Bending stress** is the normal stress produced by a bending moment: tension on one side of the beam, compression on the other.
>
> Formula: $\sigma_b = \dfrac{M\,c}{I}$, with $M$ the bending moment, $c$ the distance from the neutral axis to the outermost fibre, and $I$ the area moment of inertia about the neutral axis.

> [!question]- INT22. Define or state: Neutral axis.
> **Neutral axis** is the line through the centroid of the cross-section along which the bending stress is zero; the fibres there are neither stretched nor compressed.

> [!question]- INT23. Define or state: Fatigue failure.
> **Fatigue failure** is a sudden, brittle-looking fracture under repeated or cyclic loading, at a maximum stress that can be **below the yield strength**.
>
>

> [!question]- INT24. Define or state: Fatigue strength.
> **Fatigue strength** is the maximum stress a material can endure for a **specified number of cycles** without failing.

> [!question]- INT25. Define or state: Endurance limit.
> **Endurance limit** $S_e$ is the stress level below which a material can withstand an **unlimited number of cycles** without failing. In testing it is taken at $10^6$ to $10^7$ cycles.

> [!question]- INT26. Define or state: Embeddability.
> **Embeddability** is the ability of a soft bearing metal to let a hard particle (dirt, a metal chip in the oil) sink into it instead of scoring the shaft.

> [!question]- INT27. Define or state: Conformability.
> **Conformability** is the ability of a soft bearing metal to mould itself to small misalignments of the shaft, so that the load is spread evenly.

> [!question]- INT28. Define or state: Creep.
> **Creep** is slow, permanent deformation under a **constant** load over time, even when the stress is below the yield strength. It is a critical failure mode of plastics.

> [!question]- INT29. Define or state: Composite.
> A **composite** is a material made of two or more distinct constituents. In carbon fibre reinforced polymer (CFRP), the **fibres are the reinforcement and carry the load**; the **epoxy resin is the matrix**, which holds the fibres in position and transfers load between them.

> [!question]- INT30. Define or state: Anisotropy.
> A material is **isotropic** when its properties are the same in every direction (steel) and **anisotropic** when they depend on direction. Composites are very strong along the fibres and weak across them.

> [!question]- INT31. Tresca (Guest's) theory
> Maximum shear stress theory for ductile materials: yielding begins when $\tau_{\max,\text{abs}} = S_y/2$ (pure shear limit $0.500\,S_y$).

> [!question]- INT32. von Mises (Distortion Energy) theory
> Yielding begins when the distortion strain energy reaches that at uniaxial yield; mathematically identical to the octahedral shear stress theory (pure shear limit $0.577\,S_y$).

> [!question]- INT33. Rankine's theory
> Maximum normal stress theory for brittle materials: fracture begins when the largest principal normal stress reaches $S_{ut}$ (tension) or $S_{uc}$ (compression).

> [!question]- INT34. Saint-Venant's theory
> Maximum principal strain theory: failure occurs when the maximum principal strain reaches the uniaxial yield strain $S_y/E$.

> [!question]- INT35. Octahedral plane
> A plane cutting across a corner of a principal stress element at equal angles to the three principal axes so that eight such planes form an octahedron.

> [!question]- INT36. Mode I fracture toughness $K_{Ic}$
> Material property giving the critical value of the Mode I (opening) stress intensity factor $K_I = \beta\sigma\sqrt{\pi a}$ at which rapid brittle crack propagation begins.


## Theory check

> [!question]- INC1. A bolt in a lap joint carries 30 kN in single shear. The bolt is 20 mm in diameter and the plates are 12 mm thick. Which is larger, the shear stress in the bolt or the bearing stress on the plate?
> Shear: $\tau = 30\,000 / (\tfrac{\pi}{4} \times 20^2) = 95.5\ \text{MPa}$. Bearing: $\sigma_b = 30\,000 / (20 \times 12) = 125\ \text{MPa}$. The bearing stress is larger, because the projected area $d\,t = 240\ \text{mm}^2$ is smaller than the bolt cross-section, 314 mm².

> [!question]- INC2. Two steels have yield strengths of 250 MPa and 700 MPa. A bar of each, with the same dimensions, carries the same load within the elastic range. Which stretches more?
> Neither. Elastic deformation is $\delta = FL/(AE)$, and $E$ is about 200 GPa for both. Yield strength sets where elastic behaviour ends, not how stiff the bar is.

> [!question]- INC3. A weight of 500 N falls 50 mm onto the collar of a steel bar 2 m long with a cross-section of 400 mm², $E = 200\ \text{GPa}$. Find the impact stress and compare it with the static stress.
> $\sigma_{st} = 500/400 = 1.25\ \text{MPa}$. $\delta_{st} = (500)(2000)/[(400)(200\,000)] = 0.0125\ \text{mm}$. Impact factor $= 1 + \sqrt{1 + 2(50)/0.0125} = 1 + \sqrt{8001} = 90.45$. $\sigma' = 1.25 \times 90.45 = 113\ \text{MPa}$, about 90 times the static stress.

> [!question]- INC4. A load is placed on a bar suddenly, without any drop. A student claims the stress equals the static value because $h = 0$. Is that correct?
> No. With $h = 0$ the impact factor is $1 + \sqrt{1} = 2$, so the stress is twice the static value. Only a gradually applied load gives $\sigma_{st}$.

> [!question]- INC5. A steel bar and an aluminium bar are each stressed cyclically at a level far below yield. Which one can be given an unlimited life, and why?
> The steel bar, provided the stress is below its endurance limit. Ferrous metals have a distinct endurance limit; aluminium has none, so its fatigue strength keeps falling with the number of cycles and it will eventually fail.

> [!question]- INC6. A stress cycles between 0 and +200 MPa. Find the mean and alternating stresses and name the type of cycle.
> $\sigma_m = (200 + 0)/2 = 100\ \text{MPa}$; $\sigma_a = (200 - 0)/2 = 100\ \text{MPa}$. This is a repeated stress.

> [!question]- INC7. State the alloy type and carbon content of SAE 1045 and SAE 4140.
> 1045: plain carbon steel, 0.45 % C. 4140: chromium-molybdenum steel, 0.40 % C.

> [!question]- INC8. A material has $E = 200\ \text{GPa}$ and $\nu = 0.30$. Find $G$ and $K$.
> $G = E/[2(1 + \nu)] = 200/2.6 = 76.9\ \text{GPa}$. $K = E/[3(1 - 2\nu)] = 200/1.2 = 166.7\ \text{GPa}$.

> [!question]- INC9. A ductile plate in plane stress has $\sigma_1 = 90$ MPa and $\sigma_2 = 50$ MPa. Why does Tresca give the same safety factor as if $\sigma_2$ were zero?
> Because $\sigma_3 = 0$, the ordered principal stresses are $90, 50, 0$ MPa, so $\sigma_A - \sigma_C = 90 - 0 = 90$ MPa regardless of $\sigma_2$.

> [!question]- INC10. Between Tresca and von Mises, which predicts a smaller required shaft diameter for a ductile steel shaft under combined bending and torsion?
> von Mises predicts the smaller diameter because $\sqrt{\sigma^2 + 3\tau^2} \le \sqrt{\sigma^2 + 4\tau^2}$ and its pure shear limit is $0.577\,S_y$ vs. $0.500\,S_y$ for Tresca.

> [!question]- INC11. If a central crack in a wide tension plate doubles in length from $2a$ to $4a$, by what factor does $K_I$ increase?
> By $\sqrt{2} \approx 1.414$, because $K_I = \beta\sigma\sqrt{\pi a}$ scales with $\sqrt{a}$.
