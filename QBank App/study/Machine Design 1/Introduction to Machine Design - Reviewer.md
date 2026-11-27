---
type: reviewer
area: "Machine Design, Materials and Shop Practice"
subject: Machine Design 1
topic: "Design stress, factor of safety & fatigue"
lesson: "Lesson 01 Introduction to Machine Design"
drill: md1-intro
board-subject: MD
tags:
  - machine-design-1
  - reviewer
semester: 4th Year - 1st Semester
---
# Introduction to Machine Design - Reviewer

> [!abstract] What this lesson asks for
> - Simple stresses
> - Elastic constants
> - Thermal and impact stress
> - Torsion and bending
> - Fatigue and cyclic stress
> - Engineering materials

Full treatment, derivations and every worked step: [[D5A.1 Introduction to Machine Design]].

## 1. Terms

- **Stress** is the internal resistance, per unit area, that a material offers against deformation when an external load acts on it. Formula: $\sigma = \dfrac{F}{A}$
- **Normal stress** acts when the force is perpendicular to the cross-section. It is **tensile** when the force stretches the part and **compressive** when the force shortens it. Formula: $\sigma = \dfrac{F}{A}$, with $A$ the cross-sectional area perpendicular to the force.
- **Shear stress** acts when the force is parallel to the resisting area, so that layers of the material tend to slide past one another. Formula: $\tau = \dfrac{V}{A}$, with $V$ the shear force and $A$ the area parallel to it.
- **Bearing stress** is the localized compressive stress at the contact surface between two parts, such as a bolt against the wall of its hole. Formula: $\sigma_b = \dfrac{P}{A_b} = \dfrac{P}{d\,t}$, with $d$ the fastener diameter and $t$ the plate thickness.
- **Hooke's law** states that, within the elastic limit, stress is directly proportional to the strain it produces. Formulas: $\sigma = E\,\varepsilon$ for normal stress; $\tau = G\,\gamma$ for shear stress.
- **Young's modulus** $E$, the modulus of elasticity, is the ratio of normal stress to linear strain. It measures **stiffness**: the resistance to stretching.
- **Shear modulus** $G$, the modulus of rigidity, is the ratio of shear stress to shear strain. It measures resistance to shearing distortion, and it is the modulus that governs twist in shafts.
- **Linear strain** is the change in length divided by the original length under an axial load. Formula: $\varepsilon = \dfrac{\Delta L}{L}$
- **Poisson's ratio** $\nu$ is the ratio of lateral strain to linear strain. A bar that is stretched gets thinner; a bar that is compressed gets thicker. Formula: $\nu = -\dfrac{\varepsilon_{\text{lateral}}}{\varepsilon_{\text{linear}}}$
- **Bulk modulus** $K$ is the resistance of a material to uniform compression: the direct (hydrostatic) stress divided by the volumetric strain $\varepsilon_v = \Delta V / V$. Formula: $K = \dfrac{\sigma}{\varepsilon_v} = \dfrac{-p}{\Delta V / V}$
- **Working stress** $\sigma_w$, also called the allowable or design stress, is the maximum stress a part is designed to carry in actual operation.
- **Factor of safety** $N$ is the ratio of the material's failure stress to the working stress. Formula: $N = \dfrac{\sigma_y}{\sigma_w}$ for ductile materials under static load, where failure means yielding. For brittle materials, which have no yield point, the ultimate strength takes the place of $\sigma_y$.
- **Thermal deformation** is the change in length of a part caused by a temperature change. Formula: $\delta_T = \alpha\,L\,\Delta T$, with $\alpha$ the coefficient of thermal expansion.
- **Thermal stress** is the stress produced when thermal expansion or contraction is prevented. Formula, **fully restrained** part: $\sigma_{\text{thermal}} = E\,\alpha\,\Delta T$
- **Impact stress** is the magnified stress produced when a moving load strikes a part, because the kinetic energy of the load has to be absorbed as strain energy. Formula: $\sigma' = \sigma_{st}\left(1 + \sqrt{1 + \dfrac{2h}{\delta_{st}}}\right)$
- **Strain energy** $U$ is the energy stored in a material when it is deformed. For a bar loaded gradually within the elastic range, $U = \tfrac{1}{2}P\,\delta$, or per unit volume $u = \dfrac{\sigma^2}{2E}$.
- **Resilience** is the capacity of a material to absorb energy when deformed elastically and to release it on unloading.
- **Modulus of resilience** $U_r$ is the largest strain energy per unit volume that a material can absorb without permanent deformation. Formula: $U_r = \dfrac{\sigma_y^2}{2E}$
- **Torsion** is the twisting of a member under a torque about its own axis. The shear stress is zero at the centre and largest at the outer surface. Formula: $\tau_{max} = \dfrac{T\,r}{J}$, with $T$ the torque, $r$ the outer radius and $J$ the polar moment of inertia.
- **Angle of twist** $\theta$ is the rotation of one end of a shaft relative to the other. Formula: $\theta = \dfrac{T\,L}{J\,G}$
- **Bending stress** is the normal stress produced by a bending moment: tension on one side of the beam, compression on the other. Formula: $\sigma_b = \dfrac{M\,c}{I}$, with $M$ the bending moment, $c$ the distance from the neutral axis to the outermost fibre, and $I$ the area moment of inertia about the neutral axis.
- **Neutral axis** is the line through the centroid of the cross-section along which the bending stress is zero; the fibres there are neither stretched nor compressed.
- **Fatigue failure** is a sudden, brittle-looking fracture under repeated or cyclic loading, at a maximum stress that can be **below the yield strength**.
- **Fatigue strength** is the maximum stress a material can endure for a **specified number of cycles** without failing.
- **Endurance limit** $S_e$ is the stress level below which a material can withstand an **unlimited number of cycles** without failing. In testing it is taken at $10^6$ to $10^7$ cycles.
- **Embeddability** is the ability of a soft bearing metal to let a hard particle (dirt, a metal chip in the oil) sink into it instead of scoring the shaft.
- **Conformability** is the ability of a soft bearing metal to mould itself to small misalignments of the shaft, so that the load is spread evenly.
- **Creep** is slow, permanent deformation under a **constant** load over time, even when the stress is below the yield strength. It is a critical failure mode of plastics.
- A **composite** is a material made of two or more distinct constituents. In carbon fibre reinforced polymer (CFRP), the **fibres are the reinforcement and carry the load**; the **epoxy resin is the matrix**, which holds the fibres in position and transfers load between them.
- A material is **isotropic** when its properties are the same in every direction (steel) and **anisotropic** when they depend on direction. Composites are very strong along the fibres and weak across them.

## 2. Formulas

**Stress**

| Quantity | Formula | Notes |
|---|---|---|
| Normal stress | $\sigma = F/A$ | $A$ perpendicular to $F$ |
| Shear stress | $\tau = V/A$ | $A$ parallel to $V$ |
| Bearing stress | $\sigma_b = P/(d\,t)$ | projected area |
| Punching force | $F = \tau_{ult}\,\pi d\,t$ | round hole |
| Factor of safety | $N = \sigma_y/\sigma_w$ | ultimate strength for brittle materials |

![[14.1-07-bearing-stress-lap-joint.png|420]]
*Bearing stress: the projected area d × t of the hole carries the load. Slide 10.*

**Strain and elastic constants**

| Quantity | Formula |
|---|---|
| Hooke's law | $\sigma = E\varepsilon$, $\tau = G\gamma$ |
| Linear strain | $\varepsilon = \Delta L/L$ |
| Axial deformation | $\delta = FL/(AE)$ |
| Poisson's ratio | $\nu = -\varepsilon_{\text{lateral}}/\varepsilon_{\text{linear}}$ |
| Bulk modulus | $K = \sigma/\varepsilon_v$ |
| Relations | $E = 2G(1+\nu) = 3K(1-2\nu) = 9KG/(3K+G)$ |

![[14.1-11-poissons-ratio.png|420]]
*Poisson's ratio: lateral strain over longitudinal strain. Slide 15.*

**Thermal, impact, energy**

| Quantity | Formula |
|---|---|
| Thermal deformation | $\delta_T = \alpha L \Delta T$ |
| Thermal stress, fully restrained | $\sigma = E\alpha\Delta T$ |
| Thermal stress, with a gap | $\sigma = E(\alpha L\Delta T - \text{gap})/L$ |
| Impact stress | $\sigma' = \sigma_{st}\left(1 + \sqrt{1 + 2h/\delta_{st}}\right)$ |
| Modulus of resilience | $U_r = \sigma_y^2/(2E)$ |

![[14.1-14-impact-on-collar.png|420]]
*Impact: weight W falls through h onto the collar and stretches the bar by δl. Slide 19.*

![[14.1-15-toughness-and-resilience.png|420]]
*Toughness is the whole area under the curve; resilience the elastic part only. Slide 20.*

**Torsion and bending**

| Quantity | Formula |
|---|---|
| Torsional shear stress | $\tau = Tr/J$; solid: $16T/(\pi d^3)$ |
| Polar moment | solid $\pi d^4/32$; hollow $\pi(d_o^4 - d_i^4)/32$ |
| Angle of twist | $\theta = TL/(JG)$, radians |
| Series shafts | $T$ equal, $\theta$ adds |
| Parallel shafts | $\theta$ equal, $T$ adds, $T_1/T_2 = J_1G_1/(J_2G_2)$ for equal lengths |
| Bending stress | $\sigma_b = Mc/I$; solid round: $32M/(\pi d^3)$ |

![[14.1-16-torsion-shear-element.png|420]]
*Torsion: shear stress grows linearly to τ_max = Tr/J at the surface. Slide 21.*

**Cyclic stress**

| Quantity | Formula |
|---|---|
| Mean stress | $\sigma_m = (\sigma_{max} + \sigma_{min})/2$ |
| Alternating stress | $\sigma_a = (\sigma_{max} - \sigma_{min})/2$ |

![[14.1-21-fluctuating-stress-types.png|420]]
*Reversed, repeated and fluctuating stress cycles, with mean and alternating parts. Slide 25.*

## 3. Worked answers

- **Worked Example 1. Punching force and punch stress (Problem 1):** $F = 188.5\ \text{kN}$. The punch stress is **600 MPa, above the 400 MPa allowable**, so the punch fails in compression before it cuts the hole.
- **Worked Example 2. Thermal stress with a gap (Problem 2):** $\sigma = 83\ \text{MPa}$, compressive.
- **Worked Example 3. Diameter change from K and G (Problem 3):** The diameter decreases by **0.00493 mm** (about 4.9 µm).
- **Worked Example 4. Composite shaft in parallel (Problem 4):** $\tau_{max,\ \text{brass}} = 157.5\ \text{MPa}$
- **Worked Example 5. Cyclic stress with a static stress added (Problem 5):** $\sigma_{max} = 190\ \text{MPa}$, $\sigma_{min} = -110\ \text{MPa}$, $\sigma_m = 40\ \text{MPa}$, $\sigma_a = 150\ \text{MPa}$

## 4. Traps

1. **Shear area in punching is $\pi d t$**, the wall of the slug, not the face of the punch $\pi d^2/4$.
2. **Bearing area is the projected rectangle $d\,t$**, not half the cylinder surface.
3. **Single and double shear:** a pin through a clevis is sheared on two sections; halve the stress.
4. **N and mm give MPa.** Convert kN to N and m to mm before substituting; torque in N·m must become N·mm.
5. **Thermal stress needs restraint.** A free bar has zero stress at any temperature. With a gap, subtract the gap first.
6. **Thermal stress does not depend on length** when the restraint is complete; with a gap it does.
7. **Suddenly applied load gives twice the static stress**, not the static stress.
8. **Factor of safety is based on yield for ductile materials and on ultimate strength for brittle ones.** Read which strength the problem gives.
9. **Poisson's ratio relates strains, not stresses**, and the diameter change is $\nu\varepsilon d$, not $\nu\varepsilon L$.
10. **Angle of twist comes out in radians.**
11. **Parallel shafts share torque by $JG$**, not equally and not by area.
12. **In SAE numbers the last two digits are hundredths of a percent of carbon:** 1020 has 0.20 % C, not 20 %.
13. **Endurance limit belongs to ferrous metals.** Aluminium and copper have fatigue strength at a stated life only.
14. **Resilience is energy to yield; toughness is energy to fracture.**
15. **Brass is copper-zinc; bronze is copper-tin.**
16. **Hardness resists indentation; toughness absorbs energy.** A hard material is usually not tough.
