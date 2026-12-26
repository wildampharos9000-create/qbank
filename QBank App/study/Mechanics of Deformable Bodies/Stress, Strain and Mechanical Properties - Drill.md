---
type: drill-set
generated: drill_to_md
drill: def-stress-strain-and-mechanical
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Mechanics of Deformable Bodies
semester: 3rd Year - 1st Semester
topic: "Stress, Strain and Mechanical Properties"
companion: "[[Stress, Strain and Mechanical Properties - Reviewer]]"
tags:
  - drill
---
# Stress, Strain and Mechanical Properties - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Stress, Strain and Mechanical Properties - Reviewer]].

## Formulas from memory

> [!question]- SS1F1. Normal stress, normal strain, Hooke's law, and axial elongation of a uniform bar
> $$\sigma = \frac{P}{A}, \quad \epsilon = \frac{\delta}{L}, \quad \sigma = E\epsilon, \quad \delta = \frac{PL}{AE}$$ with $P$ in N, $A$ in $\text{mm}^2$, $\sigma$ and $E$ in MPa ($\text{N/mm}^2$), and $L, \delta$ in mm.

> [!question]- SS1F2. Average shear stress on a circular pin in single shear versus double shear
> Single shear (1 plane): $$\tau = \frac{P}{\pi d^2/4} = \frac{4P}{\pi d^2}$$ Double shear (2 planes): $$\tau = \frac{P}{2(\pi d^2/4)} = \frac{2P}{\pi d^2}$$

> [!question]- SS1F3. Force to punch a circular hole of diameter $d$ in a plate of thickness $t$, and the smallest punchable hole diameter
> Punching force: $$P = \pi d t \tau_u$$ Smallest punchable hole (limited by punch compressive stress $\sigma_c$): $$d_{\min} = \frac{4 t \tau_u}{\sigma_c}$$

> [!question]- SS1F4. Bearing (crushing) stress for $n$ pins/rivets and average bearing pressure on a journal
> Bearing stress: $$\sigma_b = \frac{P}{d t n}$$ Bearing pressure (members in relative motion): $$p_b = \frac{P}{l d}$$ both computed on the projected rectangular area.

> [!question]- SS1F5. Normal stress and shear stress on an inclined plane whose normal makes angle $\theta$ with an axially loaded bar
> $$\sigma_\theta = \sigma_0 \cos^2\theta, \quad \tau_\theta = \sigma_0 \sin\theta\cos\theta = \frac{\sigma_0}{2}\sin 2\theta$$ where $\sigma_0 = P/A$ and $\tau_{\max} = \sigma_0/2$ at $\theta = 45^\circ$.

> [!question]- SS1F6. Factor of safety $N$ and allowable stress $\sigma_{\text{all}}$
> $$N = \frac{\sigma_{\text{fail}}}{\sigma_{\text{all}}}, \quad \sigma_{\text{all}} = \frac{\sigma_{\text{fail}}}{N}$$ Use yield stress $\sigma_y$ for ductile materials and ultimate stress $\sigma_u$ for brittle materials.

> [!question]- SS1F7. Percent elongation and percent reduction in area from a tensile test
> $$\text{Percent elongation} = \frac{L_f - L_0}{L_0} \times 100\%, \quad \text{Percent RA} = \frac{A_0 - A_f}{A_0} \times 100\%$$ using original gauge length $L_0$ and original area $A_0$ in the denominators.

> [!question]- SS1F8. Axial elastic strain energy $U$, modulus of resilience $u_r$, and shear strain energy per unit volume
> $$U = \frac{\sigma^2}{2E}V, \quad u_r = \frac{\sigma_{pl}^2}{2E} \approx \frac{\sigma_y^2}{2E}, \quad u_{\text{shear}} = \frac{\tau^2}{2G}$$ with $U$ in J ($\text{N}\cdot\text{m}$) and $u_r$ in $\text{J/m}^3$ (Pa).

> [!question]- SS1F9. Poisson's ratio $\nu$, shear strain $\gamma$, and Hooke's law in shear
> $$\nu = -\frac{\epsilon_{\text{lat}}}{\epsilon_{\text{long}}}, \quad \gamma = \frac{\delta_s}{h}, \quad \tau = G\gamma$$ where $G$ is the shear modulus (modulus of rigidity).

> [!question]- SS1F10. Volumetric strain under uniaxial load, and the relations connecting $E$, $G$, $K$, and $\nu$
> $$\epsilon_v = \epsilon(1 - 2\nu), \quad G = \frac{E}{2(1+\nu)}, \quad K = \frac{E}{3(1-2\nu)}$$ Inverse forms: $$E = \frac{9KG}{3K+G}, \quad \nu = \frac{3K-2G}{2(3K+G)}$$

> [!question]- SS1F11. Generalized Hooke's law for 3D normal stresses ($\sigma_x, \sigma_y, \sigma_z$)
> $$\epsilon_x = \frac{1}{E}[\sigma_x - \nu(\sigma_y + \sigma_z)]$$ with cyclic permutations for $\epsilon_y$ and $\epsilon_z$, and $\epsilon_v = \epsilon_x + \epsilon_y + \epsilon_z = \frac{1-2\nu}{E}(\sigma_x + \sigma_y + \sigma_z)$.

> [!question]- SS1F12. Free thermal expansion, fully restrained thermal stress, and impact stress for a weight $W$ dropped through height $h$
> $$\delta_T = \alpha L \Delta T, \quad \sigma_{th} = E\alpha\Delta T$$ Impact: $$\sigma_i = \frac{W}{A}\left(1 + \sqrt{1 + \frac{2hAE}{WL}}\right) = \sigma_{st}\left(1 + \sqrt{1 + \frac{2h}{\delta_{st}}}\right)$$


## Problems with fresh numbers

### SS1P1

A hydraulic press exerts a total tensile load of 3800 kN carried equally by two identical steel tie rods, each 3.25 m long. The allowable tensile stress is 95 MPa and $E = 190$ GPa.

> [!question]- Part 1. Find the minimum required diameter of each rod in mm.
> **Hint**
>
> Each rod carries $P_1 = P_{\text{tot}}/2$; use $A = P_1/\sigma_{\text{all}}$ and $d = \sqrt{4A/\pi}$.
>
> **Work**
>
> $P_1 = 3800\times 1000/2 = 1,900,000\text{ N}$, $A = 1,900,000/95 = 20,000.0\text{ mm}^2$, $d = \sqrt{4(20,000.0)/\pi} = 159.58\text{ mm}$.
>
> **Answer:** $d = 159.58$ mm

> [!question]- Part 2. Find the axial elongation of each rod in mm at the allowable stress.
> **Hint**
>
> Use $\delta = \sigma_{\text{all}} L / E$ with $L$ in mm and $E$ in MPa.
>
> **Work**
>
> $\delta = (95)(3.25\times 1000)/(190\times 1000) = 1.625\text{ mm}$.
>
> **Answer:** $delta = 1.625$ mm

### SS1P2

A circular hole of diameter 50 mm is to be punched in a steel plate 13 mm thick having an ultimate shear strength $\tau_u = 300$ MPa. The punch material has an allowable compressive stress $\sigma_c = 1200$ MPa.

> [!question]- Part 1. Find the force required to punch the hole in kN.
> **Hint**
>
> The sheared area is the cylindrical slug surface $A = \pi d t$, and $P = \pi d t \tau_u$.
>
> **Work**
>
> $A = \pi(50)(13) = 2,042.04\text{ mm}^2$; $P = (2,042.04)(300)/1000 = 612.61\text{ kN}$.
>
> **Answer:** $P = 612.61$ kN

> [!question]- Part 2. Find the smallest hole diameter that can be punched in this plate in mm.
> **Hint**
>
> Equate punching force to punch compressive capacity: $d_{\min} = 4 t \tau_u / \sigma_c$.
>
> **Work**
>
> $d_{\min} = 4(13)(300)/(1200) = 13.00\text{ mm}$.
>
> **Answer:** $d_min = 13.00$ mm

### SS1P3

A rod eye of thickness 18 mm is connected to a clevis made of two plates, each 13 mm thick, by a 34 mm diameter pin in double shear. The joint carries an axial pull of 85 kN.

> [!question]- Part 1. Find the average shear stress in the pin in MPa.
> **Hint**
>
> In double shear, two cross-sections resist the load: $\tau = P / [2(\pi/4)d_p^2]$.
>
> **Work**
>
> $\tau = (85\times 1000)/[2(\pi/4)(34)^2] = 46.81\text{ MPa}$.
>
> **Answer:** $tau = 46.81$ MPa

> [!question]- Part 2. Find the bearing stress on the rod eye and on the clevis plates in MPa.
> **Hint**
>
> Use projected area $d_p t_e$ for the eye and $2 d_p t_c$ for the two clevis plates.
>
> **Work**
>
> Eye: $\sigma_{b,e} = (85\times 1000)/[(34)(18)] = 138.89\text{ MPa}$. Clevis: $\sigma_{b,c} = (85\times 1000)/[2(34)(13)] = 96.15\text{ MPa}$.
>
> **Answer:** $sigma_b,eye = 138.89$ MPa; $sigma_b,clevis = 96.15$ MPa

### SS1P4

A square bar of side 30 mm carries an axial tensile load of 90 kN. Consider an inclined plane whose normal makes an angle $\theta = 30^\circ$ with the bar axis.

> [!question]- Part 1. Find the normal stress $\sigma_\theta$ and shear stress $\tau_\theta$ on the inclined plane in MPa.
> **Hint**
>
> First find $\sigma_0 = P/b^2$, then $\sigma_\theta = \sigma_0\cos^2\theta$ and $\tau_\theta = \sigma_0\sin\theta\cos\theta$.
>
> **Work**
>
> $\sigma_0 = (90\times 1000)/(30)^2 = 100.00\text{ MPa}$; $\sigma_\theta = 100.00\cos^2(30^\circ) = 75.00\text{ MPa}$; $\tau_\theta = 100.00\sin(30^\circ)\cos(30^\circ) = 43.30\text{ MPa}$.
>
> **Answer:** $sigma_theta = 75.00$ MPa; $tau_theta = 43.30$ MPa

### SS1P5

A mild steel tensile specimen of original diameter 12 mm and gauge length 50 mm yields at a load of 29.4 kN and reaches a maximum load of 51.5 kN. After fracture, the final gauge length is 65.0 mm and the neck diameter is 8.2 mm.

> [!question]- Part 1. Find the engineering yield stress $\sigma_y$ and ultimate stress $\sigma_u$ in MPa.
> **Hint**
>
> Divide both loads by the original cross-sectional area $A_0 = (\pi/4)d_0^2$.
>
> **Work**
>
> $A_0 = (\pi/4)(12)^2 = 113.10\text{ mm}^2$; $\sigma_y = (29.4\times 1000)/113.10 = 260.0\text{ MPa}$; $\sigma_u = (51.5\times 1000)/113.10 = 455.4\text{ MPa}$.
>
> **Answer:** $sigma_y = 260.0$ MPa; $sigma_u = 455.4$ MPa

> [!question]- Part 2. Find the percent elongation and percent reduction in area.
> **Hint**
>
> Use original gauge length $L_0$ and original area $A_0$ in the denominators.
>
> **Work**
>
> $\text{Elongation} = ((65.0 - 50)/50)\times 100 = 30.0\%$; $A_f = (\pi/4)(8.2)^2 = 52.81\text{ mm}^2$; $\text{RA} = ((113.10 - 52.81)/113.10)\times 100 = 53.3\%$.
>
> **Answer:** $Elongation = 30.00$ %; $RA = 53.31$ %

### SS1P6

An isotropic metal element with $E = 210$ GPa and $\nu = 0.29$ is in plane stress ($\sigma_z = 0$) under $\sigma_x = 120$ MPa (tension) and $\sigma_y = -80$ MPa (compression).

> [!question]- Part 1. Find the shear modulus $G$ and bulk modulus $K$ in GPa.
> **Hint**
>
> Use $G = E/[2(1+\nu)]$ and $K = E/[3(1-2\nu)]$.
>
> **Work**
>
> $G = 210/[2(1 + 0.29)] = 81.40\text{ GPa}$; $K = 210/[3(1 - 2(0.29))] = 166.67\text{ GPa}$.
>
> **Answer:** $G = 81.40$ GPa; $K = 166.67$ GPa

> [!question]- Part 2. Find the three normal strains $\epsilon_x$, $\epsilon_y$, and $\epsilon_z$ in microstrain ($10^{-6}$).
> **Hint**
>
> Use generalized Hooke's law with $\sigma_z = 0$: $\epsilon_x = (\sigma_x - \nu\sigma_y)/E$, $\epsilon_y = (\sigma_y - \nu\sigma_x)/E$, $\epsilon_z = -\nu(\sigma_x + \sigma_y)/E$, then multiply by $10^6$ (or $1000/E_{\text{GPa}}$).
>
> **Work**
>
> $\epsilon_x = 1000[120 - 0.29(-80)]/210 = 681.9\ \mu\varepsilon$; $\epsilon_y = 1000[-80 - 0.29(120)]/210 = -546.7\ \mu\varepsilon$; $\epsilon_z = 1000[-0.29(120 - 80)]/210 = -55.2\ \mu\varepsilon$.
>
> **Answer:** $eps_x = 681.9$ microstrain; $eps_y = -546.7$ microstrain; $eps_z = -55.24$ microstrain

### SS1P7

A weight of 1200 N falls through a free-fall height of 35 mm onto a collar at the bottom end of a vertical round steel rod of diameter 24 mm, length 4.5 m, and $E = 200$ GPa.

> [!question]- Part 1. Find the static stress $\sigma_{st}$ in MPa and static elongation $\delta_{st}$ in mm.
> **Hint**
>
> Use $A = (\pi/4)d^2$, $\sigma_{st} = W/A$, and $\delta_{st} = WL/(AE)$.
>
> **Work**
>
> $A = (\pi/4)(24)^2 = 452.39\text{ mm}^2$; $\sigma_{st} = 1200/452.39 = 2.653\text{ MPa}$; $\delta_{st} = (1200)(4.5\times 1000)/[(452.39)(200\times 1000)] = 0.0597\text{ mm}$.
>
> **Answer:** $sigma_st = 2.653$ MPa; $delta_st = 0.05968$ mm

> [!question]- Part 2. Find the impact factor $n$ and the maximum instantaneous impact stress $\sigma_i$ in MPa.
> **Hint**
>
> Use $n = 1 + \sqrt{1 + 2h/\delta_{st}}$ and $\sigma_i = n\sigma_{st}$.
>
> **Work**
>
> $n = 1 + \sqrt{1 + 2(35)/0.0597} = 35.26$; $\sigma_i = (35.26)(2.653) = 93.5\text{ MPa}$.
>
> **Answer:** $n = 35.26$; $sigma_i = 93.53$ MPa


## Terms

> [!question]- SS1T1. Normal stress versus shear stress
> Normal stress ($\sigma = P/A$) acts perpendicular to the resisting cross-section (tension or compression); shear stress ($\tau = V/A$) acts tangentially, parallel to the resisting section.

> [!question]- SS1T2. Bearing (crushing) stress versus bearing pressure
> Both are localized compressive stresses on the projected contact area ($d t$ or $l d$). Bearing stress applies to contacting members at rest (rivet and plate), while bearing pressure applies to members in relative motion (journal and bearing).

> [!question]- SS1T3. Proportional limit versus elastic limit
> The proportional limit is the highest stress at which stress remains linearly proportional to strain (Hooke's law ends). The elastic limit is the highest stress that produces no permanent set upon unloading.

> [!question]- SS1T4. 0.2 percent offset yield strength
> The yield stress defined for metals without a sharp yield point (such as aluminium alloys) by drawing a line parallel to the elastic slope from strain $0.002$ ($0.2\%$) to intersect the stress-strain curve.

> [!question]- SS1T5. Engineering (nominal) stress versus true stress
> Engineering stress divides load by the original cross-sectional area $A_0$; true stress divides load by the actual instantaneous area, so after necking true stress keeps rising even as engineering stress drops.

> [!question]- SS1T6. Ductile material versus brittle material
> A ductile material (mild steel, aluminium, copper) undergoes large plastic deformation before fracture (typically $> 5\%$ elongation). A brittle material (cast iron, glass, concrete) fractures with little plastic strain and has no useful yield point.

> [!question]- SS1T7. Proof resilience and modulus of resilience
> Proof resilience is the maximum elastic strain energy a body can store up to the elastic limit. Modulus of resilience ($u_r = \sigma_{pl}^2/2E$) is proof resilience per unit volume, measuring shock absorption without permanent deformation.

> [!question]- SS1T8. Modulus of toughness
> The total strain energy per unit volume absorbed up to fracture, equal to the entire area under the stress-strain curve. It measures a material's ability to absorb energy through plastic deformation without breaking.

> [!question]- SS1T9. Poisson's ratio ($\nu$)
> Within the elastic range, the negative ratio of lateral (transverse) strain to longitudinal (axial) strain under uniaxial stress: $\nu = -\epsilon_{\text{lat}}/\epsilon_{\text{long}}$.

> [!question]- SS1T10. Volumetric strain (dilatation) and bulk modulus ($K$)
> Volumetric strain is the change in volume divided by original volume ($\epsilon_v = \delta V/V = \epsilon_x + \epsilon_y + \epsilon_z$). Bulk modulus is the ratio of equal hydrostatic stress on all faces to the resulting volumetric strain ($K = \sigma/\epsilon_v$).


## Theory check

> [!question]- SS1C1. For the same load and allowable shear stress, how does a pin's required diameter in double shear compare with single shear?
> Double shear provides two resisting planes, doubling the shear area, so the required pin diameter is $1/\sqrt{2} \approx 0.707$ times the single-shear diameter.

> [!question]- SS1C2. Why is the bearing area of a pin in a plate taken as $d \times t$ rather than $\pi d t$?
> The resultant of the contact pressure in the direction of the load acts over the projected flat rectangle $d \times t$. By contrast, $\pi d t$ is the cylindrical shear surface cut during punching.

> [!question]- SS1C3. At what plane angle does maximum shear stress occur in a bar under pure axial tension, and what is its magnitude?
> Maximum shear stress occurs on planes at $45^\circ$ to the bar axis with magnitude $\tau_{\max} = \sigma_0/2$, which is why ductile mild steel exhibits $45^\circ$ slip lines when pulled.

> [!question]- SS1C4. How does the failure-stress basis for the factor of safety differ between mild steel, cast iron, and aluminium?
> Mild steel (ductile with a clear yield) uses yield stress; cast iron (brittle) uses ultimate stress; aluminium (ductile with no sharp yield point) uses its $0.2\%$ offset yield strength.

> [!question]- SS1C5. What is the theoretical range of Poisson's ratio $\nu$ for an isotropic elastic solid, and what happens to $K$ as $\nu \to 0.5$?
> For an isotropic elastic solid, $-1 < \nu \le 0.5$ (ordinary engineering materials lie between $0$ and $0.5$). As $\nu \to 0.5$, the material becomes incompressible and the bulk modulus $K = E/[3(1-2\nu)]$ approaches infinity.

> [!question]- SS1C6. In a thin plate under plane stress ($\sigma_z = 0$), is the out-of-plane strain $\epsilon_z$ equal to zero?
> No. Because of Poisson's effect, $\epsilon_z = -(\nu/E)(\sigma_x + \sigma_y) \ne 0$, so the plate still thins or thickens. Only in plane strain is $\epsilon_z = 0$, which requires $\sigma_z = \nu(\sigma_x + \sigma_y)$.

> [!question]- SS1C7. Does the thermal stress in a fully restrained uniform bar depend on its length $L$?
> No. While free thermal expansion $\delta_T = \alpha L \Delta T$ is proportional to $L$, the restrained thermal stress $\sigma_{th} = E\alpha\Delta T$ is independent of length (heating causes compression, cooling causes tension).

> [!question]- SS1C8. How do stress and strain energy change under a suddenly applied load ($h = 0$) compared to a gradual load, and why does a longer bar resist impact better?
> A suddenly applied load produces twice the stress ($2W/A$) and four times the strain energy at maximum extension compared to a gradual load. A longer bar has larger static deflection $\delta_{st}$ and volume $V$, lowering the impact factor and spreading impact energy over more material.
