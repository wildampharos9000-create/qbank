---
type: drill-set
generated: drill_to_md
drill: def-torsion
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Mechanics of Deformable Bodies
semester: 3rd Year - 1st Semester
topic: "Torsion"
companion: "[[Torsion - Reviewer]]"
tags:
  - drill
---
# Torsion - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Torsion - Reviewer]].

## Formulas from memory

> [!question]- TORF1. Torsion equation for an elastic circular shaft relating torque $T$, polar moment of inertia $J$, shear stress $\tau$ at radius $\rho$, shear modulus $G$, angle of twist $\phi$, and length $L$
> $$\frac{T}{J} = \frac{\tau}{\rho} = \frac{G\phi}{L}$$ At the outer surface $\rho = c = d/2$, $\tau_{\max} = Tc/J$ (with $\phi$ in radians).

> [!question]- TORF2. Polar moment of inertia $J$, polar section modulus $Z_p$, and torque capacity $T$ for solid ($d$) and hollow ($d_o, d_i$, $k = d_i/d_o$) circular shafts
> Solid: $$J = \frac{\pi d^4}{32}, \qquad Z_p = \frac{\pi d^3}{16}, \qquad T = \frac{\pi}{16}\tau_{\max} d^3$$ Hollow: $$J = \frac{\pi}{32}(d_o^4 - d_i^4) = \frac{\pi d_o^4}{32}(1 - k^4), \qquad T = \frac{\pi}{16}\tau_{\max} d_o^3(1 - k^4)$$ with $\tau_{\text{inner}} = k\,\tau_{\max}$.

> [!question]- TORF3. Angle of twist $\phi$ for a uniform shaft and a stepped shaft in series, plus torsional rigidity and torsional stiffness $k_t$
> $$\phi = \frac{TL}{GJ} \text{ (rad)}, \qquad \phi_{\text{total}} = \sum \frac{T_i L_i}{G_i J_i}$$ Torsional rigidity is $GJ$ ($\text{N}\cdot\text{mm}^2$), and torsional stiffness is $k_t = T/\phi = GJ/L$ ($\text{N}\cdot\text{mm/rad}$).

> [!question]- TORF4. Torsional strain energy $U$ of a uniform shaft and elastic strain energy density $u$ of a solid circular shaft
> $$U = \frac{1}{2}T\phi = \frac{T^2 L}{2GJ} = \frac{GJ\phi^2}{2L}, \qquad u = \frac{\tau_{\max}^2}{4G} \text{ (solid shaft)}$$

> [!question]- TORF5. Power transmission equation $P = T\omega$ and the working torque formulas for kW/rpm, hp/rpm (lb-in and lb-ft), and W/Hz
> $$P = T\omega = \frac{2\pi N T}{60}$$ Working constants: $$T = \frac{9549\,P_{\text{kW}}}{N}\text{ (N}\cdot\text{m)}, \quad T = \frac{63{,}025\,P_{\text{hp}}}{N}\text{ (lb-in)}, \quad T = \frac{5252\,P_{\text{hp}}}{N}\text{ (lb-ft)}, \quad T = \frac{P_{\text{W}}}{2\pi f}\text{ (N}\cdot\text{m)}$$

> [!question]- TORF6. Minimum shaft diameter formulas for strength ($\tau_{\text{all}}$) and for stiffness ($\phi_{\text{all}}$ in radians), for both solid and hollow ($k = d_i/d_o$) shafts
> Strength: $$d = \left(\frac{16T}{\pi\tau_{\text{all}}}\right)^{1/3}, \qquad d_o = \left(\frac{16T}{\pi\tau_{\text{all}}(1-k^4)}\right)^{1/3}$$ Stiffness: $$d = \left(\frac{32TL}{\pi G\phi_{\text{all}}}\right)^{1/4}, \qquad d_o = \left(\frac{32TL}{\pi G\phi_{\text{all}}(1-k^4)}\right)^{1/4}$$ The larger diameter governs.

> [!question]- TORF7. Equal-strength condition and weight ratio $w$ when replacing a solid shaft ($d$) by a hollow shaft ($d_o, d_i, k = d_i/d_o$) of the same material and length
> Equal strength: $$d_o^3(1 - k^4) = d^3 \quad \text{or} \quad d_o^4 - d_i^4 = d^3 d_o$$ Weight ratio: $$w = \frac{d_o^2 - d_i^2}{d^2} = \frac{d_o^2(1 - k^2)}{d^2}$$ Combining both gives $d_o(1 + k^2) = d/w$.

> [!question]- TORF8. Torque sharing formulas for (a) two shafts in parallel, (b) a uniform shaft fixed at both ends with torque $T$ at distance $a$ from $A$ and $b$ from $B$, and (c) a bonded composite shaft
> Parallel: $$\frac{T_1}{T_2} = \frac{G_1 J_1 / L_1}{G_2 J_2 / L_2}, \quad T_1 + T_2 = T$$ Fixed-fixed uniform shaft: $$T_A = \frac{Tb}{L}, \quad T_B = \frac{Ta}{L}$$ Bonded composite: $$T_1 = T\frac{G_1 J_1}{G_1 J_1 + G_2 J_2}$$

> [!question]- TORF9. Shoulder-fillet stress concentration formula and the elastic-plastic torque relations ($T_Y$, $T$ with elastic core $\rho_Y$, and fully plastic torque $T_p$) for a solid circular shaft
> Fillet: $$\tau_{\max} = K_t\frac{Tc}{J} \text{ (using smaller diameter)}$$ Inelastic solid shaft: $$T_Y = \frac{\pi}{2}\tau_Y c^3, \qquad T = \frac{\pi\tau_Y}{6}(4c^3 - \rho_Y^3), \qquad T_p = \frac{4}{3}T_Y$$

> [!question]- TORF10. Maximum shear stress and angle of twist for a rectangular bar ($b \ge t$, coefficients $\alpha, \beta$) and an elliptical bar (semi-axes $a, b$)
> Rectangle: $$\tau_{\max} = \frac{T}{\alpha b t^2}, \qquad \phi = \frac{TL}{\beta b t^3 G}$$ Ellipse: $$\tau_{\max} = \frac{2T}{\pi a b^2}, \qquad \phi = \frac{TL(a^2 + b^2)}{\pi a^3 b^3 G}$$

> [!question]- TORF11. Shear flow $q$, Bredt-Batho shear stress $\tau$, and angle of twist $\phi$ for a thin-walled closed tube, plus $J_{\text{eff}}$ for an open thin-walled section
> Closed tube: $$q = \tau t = \frac{T}{2A_m}, \qquad \tau = \frac{T}{2t A_m}, \qquad \phi = \frac{TL}{4A_m^2 G}\oint \frac{ds}{t}$$ Open thin-walled strip section: $$J_{\text{eff}} = \sum \frac{b_i t_i^3}{3}, \qquad \tau_{\max} = \frac{T t_{\max}}{J_{\text{eff}}}$$

> [!question]- TORF12. Close-coiled helical spring wire torsional shear stress $\tau$, axial deflection $\delta$, and Wahl curvature-shear factor $K_w$ (spring index $C = D/d$)
> $$\tau = \frac{8PD}{\pi d^3}, \qquad \delta = \frac{8PD^3 n}{G d^4}, \qquad K_w = \frac{4C - 1}{4C - 4} + \frac{0.615}{C}$$


## Problems with fresh numbers

### TORP1

A torque of 1.5 $\text{kN}\cdot\text{m}$ acts on (a) a solid shaft of diameter $d = 70\text{ mm}$ and (b) a hollow shaft with outside diameter $d_o = 70\text{ mm}$ and inside diameter $d_i = 45.5\text{ mm}$.

> [!question]- Part 1. Find the maximum torsional shear stress in the solid shaft (MPa).
> **Hint**
>
> $\tau_{\max} = 16T/(\pi d^3)$ with $T$ in $\text{N}\cdot\text{mm}$.
>
> **Work**
>
> $T = 1.5 \times 10^6\text{ N}\cdot\text{mm}$, $\tau_{\text{solid}} = \dfrac{16(1.5 \times 10^6)}{\pi(70)^3} = 22.27\text{ MPa}$
>
> **Answer:** $tau_solid = 22.27$ MPa

> [!question]- Part 2. Find the shear stress at the outer surface and at the inner surface of the hollow shaft (MPa).
> **Hint**
>
> $J_{\text{hollow}} = \frac{\pi}{32}(d_o^4 - d_i^4)$, $\tau_{\text{out}} = T(d_o/2)/J$, and $\tau_{\text{in}} = (d_i/d_o)\tau_{\text{out}}$.
>
> **Work**
>
> $J = \dfrac{\pi}{32}(70^4 - 45.5^4) = 1,936,406\text{ mm}^4$; $\tau_{\text{out}} = 27.11\text{ MPa}$, $\tau_{\text{in}} = 17.62\text{ MPa}$
>
> **Answer:** $tau_out = 27.11$ MPa; $tau_in = 17.62$ MPa

### TORP2

A stepped steel shaft $ABC$ ($G = 80\text{ GPa}$) is fixed at $A$. Segment $AB$ has length 0.8 m and diameter 75 mm; segment $BC$ has length 0.9 m and diameter 35 mm. Torques of 1.8 $\text{kN}\cdot\text{m}$ at $B$ and 0.6 $\text{kN}\cdot\text{m}$ at $C$ act in the same sense.

> [!question]- Part 1. Find the maximum shear stress in segment $AB$ and in segment $BC$ (MPa).
> **Hint**
>
> Internal torques are $T_{BC} = T_C$ and $T_{AB} = T_B + T_C$; apply $\tau = 16T/(\pi d^3)$ to each segment.
>
> **Work**
>
> $T_{AB} = 2.4\text{ kN}\cdot\text{m}$, $T_{BC} = 0.6\text{ kN}\cdot\text{m}$; $\tau_{AB} = 28.97\text{ MPa}$, $\tau_{BC} = 71.27\text{ MPa}$
>
> **Answer:** $tau_AB = 28.97$ MPa; $tau_BC = 71.27$ MPa

> [!question]- Part 2. Find the total angle of twist at the free end $C$ (degrees).
> **Hint**
>
> $\phi_C = \frac{T_{AB}L_{AB}}{G J_{AB}} + \frac{T_{BC}L_{BC}}{G J_{BC}}$ in radians, then multiply by $180/\pi$.
>
> **Work**
>
> $\phi_{B/A} = 0.00773\text{ rad}$, $\phi_{C/B} = 0.04582\text{ rad}$; $\phi_C = (0.00773 + 0.04582)(180/\pi) = 3.07^\circ$
>
> **Answer:** $phi_C = 3.068$ deg

### TORP3

A hollow steel shaft with diameter ratio $k = d_i/d_o = 0.500$ transmits 300 kW at 150 rpm, with maximum torque 1.00 times the mean torque. The shear stress must not exceed 55 MPa, and the twist must not exceed 1.2 degrees over a length of 3.0 m ($G = 84\text{ GPa}$).

> [!question]- Part 1. Find the maximum design torque $T_{\max}$ ($\text{kN}\cdot\text{m}$).
> **Hint**
>
> $T_{\text{mean}} = 60P/(2\pi N)$ and $T_{\max} = f_m T_{\text{mean}}$.
>
> **Work**
>
> $T_{\text{mean}} = 19,098.6\text{ N}\cdot\text{m}$, $T_{\max} = 1.00(19,098.6) = 19.10\text{ kN}\cdot\text{m}$
>
> **Answer:** $T_max = 19.10$ kN*m

> [!question]- Part 2. Find the minimum outer diameter for strength ($d_{\text{str}}$), for stiffness ($d_{\text{stiff}}$), and the governing minimum outer diameter ($d_{\text{gov}}$) in mm.
> **Hint**
>
> $d_{\text{str}} = [16T_{\max}/(\pi\tau_{\text{all}}(1-k^4))]^{1/3}$ and $d_{\text{stiff}} = [32T_{\max}L/(\pi G\phi_{\text{rad}}(1-k^4))]^{1/4}$; the larger governs.
>
> **Work**
>
> $1 - k^4 = 0.93750$, $\phi = 0.02094\text{ rad}$; $d_{\text{str}} = 123.6\text{ mm}$, $d_{\text{stiff}} = 137.2\text{ mm}$, so $d_{\text{gov}} = 137.2\text{ mm}$
>
> **Answer:** $d_str = 123.6$ mm; $d_stiff = 137.2$ mm; $d_gov = 137.2$ mm

### TORP4

A solid steel shaft transmits 80 hp at 1800 rpm with an allowable shear stress of 12000 psi.

> [!question]- Part 1. Find the transmitted torque $T$ (lb-in).
> **Hint**
>
> Use $T = 63{,}025\,P_{\text{hp}}/N$.
>
> **Work**
>
> $T = \dfrac{63{,}025(80)}{ 1800 } = 2,801.1\text{ lb-in}$
>
> **Answer:** $T = 2,801.1$ lb-in

> [!question]- Part 2. Find the minimum required solid shaft diameter $d$ (in).
> **Hint**
>
> $d = [16T/(\pi\tau_{\text{all}})]^{1/3}$.
>
> **Work**
>
> $d = \left[\dfrac{16(2,801.1)}{\pi(12000)}\right]^{1/3} = 1.059\text{ in}$
>
> **Answer:** $d = 1.059$ in

### TORP5

A solid shaft of diameter $d = 86\text{ mm}$ is replaced by a hollow shaft of the same material, length, and torsional strength having an outside diameter of $d_o = 108\text{ mm}$.

> [!question]- Part 1. Find the required inside diameter $d_i$ of the hollow shaft (mm).
> **Hint**
>
> Equal torsional strength requires $Z_{p,\text{hollow}} = Z_{p,\text{solid}}$, so $d_o^4 - d_i^4 = d^3 d_o$.
>
> **Work**
>
> $d_i^4 = 108^4 - (86)^3(108) = 67,354,848\text{ mm}^4$, giving $d_i = 90.59\text{ mm}$
>
> **Answer:** $d_i = 90.59$ mm

> [!question]- Part 2. Find the percentage of weight saved (%).
> **Hint**
>
> Weight ratio is $(d_o^2 - d_i^2)/d^2$; percentage saved is $(1 - \text{ratio}) \times 100\%$.
>
> **Work**
>
> $w = \dfrac{ 108^2 - 90.59^2}{ 86^2 } = 0.4674$, so weight saved $= (1 - 0.4674) \times 100\% = 53.26\%$
>
> **Answer:** $Weight saved = 53.26$ %

### TORP6

A uniform steel shaft ($G = 82\text{ GPa}$) of diameter 60 mm and total length 2.8 m is fixed at both ends $A$ and $B$. A torque of 3.0 $\text{kN}\cdot\text{m}$ is applied at section $C$, located $a = 0.84\text{ m}$ from end $A$.

> [!question]- Part 1. Find the support reaction torques $T_A$ and $T_B$ ($\text{kN}\cdot\text{m}$).
> **Hint**
>
> For a uniform fixed-fixed shaft, $T_A = Tb/L$ and $T_B = Ta/L$ with $b = L - a$.
>
> **Work**
>
> $b = 2.8 - 0.84 = 1.96\text{ m}$; $T_A = (3.0)(1.96)/2.8 = 2.100\text{ kN}\cdot\text{m}$, $T_B = 0.900\text{ kN}\cdot\text{m}$
>
> **Answer:** $T_A = 2.100$ kN*m; $T_B = 0.9000$ kN*m

> [!question]- Part 2. Find the maximum shear stress in the shaft (MPa) and the rotation at section $C$ (degrees).
> **Hint**
>
> Maximum shear stress occurs in the shorter segment ($AC$); $\phi_C = T_A a/(GJ)$ in radians.
>
> **Work**
>
> $\tau_{\max} = \dfrac{16(2.100 \times 10^6)}{\pi(60)^3} = 49.51\text{ MPa}$; $\phi_C = 0.01691\text{ rad} = 0.97^\circ$
>
> **Answer:** $tau_max = 49.51$ MPa; $phi_C = 0.9687$ deg

### TORP7

A solid steel core of diameter $d_1 = 45\text{ mm}$ ($G_1 = 80\text{ GPa}$) is bonded inside a concentric outer tube of inside diameter 45 mm and outside diameter $d_2 = 57\text{ mm}$ ($G_2 = 38\text{ GPa}$). The composite shaft carries a torque of 1.0 $\text{kN}\cdot\text{m}$.

> [!question]- Part 1. Find the torque carried by the inner core ($T_1$) and by the outer tube ($T_2$) in $\text{kN}\cdot\text{m}$.
> **Hint**
>
> Equal twist requires $T_1 = T\,G_1J_1/(G_1J_1 + G_2J_2)$ and $T_2 = T - T_1$.
>
> **Work**
>
> $J_1 = 402,578\text{ mm}^4$, $J_2 = 633,755\text{ mm}^4$; $T_1 = 0.572\text{ kN}\cdot\text{m}$, $T_2 = 0.428\text{ kN}\cdot\text{m}$
>
> **Answer:** $T_1 = 0.5722$ kN*m; $T_2 = 0.4278$ kN*m

> [!question]- Part 2. Find the maximum shear stress in the core ($\tau_{1,\max}$, MPa), the maximum shear stress in the outer tube ($\tau_{2,\max}$, MPa), and the twist per metre ($\phi/L$, deg/m).
> **Hint**
>
> $\tau_{1,\max} = T_1(d_1/2)/J_1$, $\tau_{2,\max} = T_2(d_2/2)/J_2$, and $\phi/L = T_1/(G_1J_1)$ in rad/mm (multiply by $1000 \times 180/\pi$ for deg/m).
>
> **Work**
>
> $\tau_{1,\max} = 31.98\text{ MPa}$, $\tau_{2,\max} = 19.24\text{ MPa}$, $\phi/L = 1.02^\circ/\text{m}$
>
> **Answer:** $tau_1_max = 31.98$ MPa; $tau_2_max = 19.24$ MPa; $phi/L = 1.018$ deg/m

### TORP8

A solid circular shaft of diameter $d = 64\text{ mm}$ is made of an elastic, perfectly plastic steel with yield shear stress $\tau_Y = 150\text{ MPa}$. It is twisted until an elastic core of radius $\rho_Y = 19.2\text{ mm}$ remains, and then the torque is completely removed.

> [!question]- Part 1. Find the yield torque $T_Y$ and the fully plastic limit torque $T_p$ ($\text{kN}\cdot\text{m}$).
> **Hint**
>
> $T_Y = \tau_Y J / c = \frac{\pi}{2}\tau_Y c^3$ and $T_p = \frac{4}{3}T_Y$.
>
> **Work**
>
> $c = 32.0\text{ mm}$, $T_Y = 7.721\text{ kN}\cdot\text{m}$, $T_p = \frac{4}{3}(7.721) = 10.294\text{ kN}\cdot\text{m}$
>
> **Answer:** $T_Y = 7.721$ kN*m; $T_p = 10.294$ kN*m

> [!question]- Part 2. Find the applied elastic-plastic torque $T$ ($\text{kN}\cdot\text{m}$), the residual shear stress at the outer surface ($\tau_{\text{res,surf}}$, MPa, include sign), and the residual shear stress at the core boundary ($\tau_{\text{res,core}}$, MPa).
> **Hint**
>
> $T = \frac{\pi\tau_Y}{6}(4c^3 - \rho_Y^3)$; elastic unloading subtracts $\tau_{\text{rec}} = T\rho/J$ from $\tau_Y$.
>
> **Work**
>
> $T = 9.738\text{ kN}\cdot\text{m}$; unloading gives $\tau_{\text{res,surf}} = 150 - 189.2 = -39.2\text{ MPa}$ and $\tau_{\text{res,core}} = 150 - 113.5 = 36.5\text{ MPa}$
>
> **Answer:** $T = 9.738$ kN*m; $tau_res_surf = -39.20$ MPa; $tau_res_core = 36.48$ MPa


## Terms

> [!question]- TORT1. Pure shear (in a twisted shaft)
> A stress state at the shaft surface with shear stress $\tau$ on the cross-sectional and longitudinal faces and zero normal stress; rotated $45^\circ$, it becomes principal normal stresses $\sigma_1 = +\tau$ and $\sigma_2 = -\tau$ with zero shear.

> [!question]- TORT2. Polar moment of inertia ($J$)
> The geometric property $J = \int_A \rho^2\,dA = I_{xx} + I_{yy}$ that measures a circular cross-section's resistance to twisting ($\pi d^4/32$ for a solid circle, $\frac{\pi}{32}(d_o^4 - d_i^4)$ for a hollow circle).

> [!question]- TORT3. Polar section modulus ($Z_p$)
> The ratio $Z_p = J/c$ relating torque capacity to maximum shear stress via $T = \tau_{\max} Z_p$ ($\pi d^3/16$ solid; $\frac{\pi}{16} d_o^3(1 - k^4)$ hollow).

> [!question]- TORT4. Torsional rigidity ($GJ$)
> The product of shear modulus $G$ and polar moment of inertia $J$, equal to the torque required to produce a unit angle of twist per unit length ($T/(\phi/L)$).

> [!question]- TORT5. Torsional stiffness ($k_t$)
> The torque required to produce one radian of twist in a shaft of length $L$, equal to $k_t = T/\phi = GJ/L$ (the rotational analogue of axial stiffness $AE/L$).

> [!question]- TORT6. Specific angle of twist ($\phi/L$)
> The angle of twist per unit length of shaft, $\phi/L = T/(GJ)$, commonly constrained in design as degrees per metre or degrees per foot.

> [!question]- TORT7. Warping (in non-circular torsion)
> Out-of-plane distortion of a non-circular cross-section under torque, which violates the plane-sections assumption and makes $\tau = Tc/J$ invalid.

> [!question]- TORT8. Shear flow ($q$) in a thin-walled closed tube
> The shear force per unit perimeter length of the tube wall, $q = \tau t = T/(2A_m)$, which stays constant around any single-cell closed tube regardless of wall-thickness changes.

> [!question]- TORT9. Elastic core and torsional shape factor ($T_p/T_Y$)
> In elastic-plastic torsion, the inner region ($\rho < \rho_Y$) that remains elastic while the outer shell yields at $\tau_Y$; the shape factor $T_p/T_Y$ is $4/3$ for a solid circular shaft and smaller for a hollow shaft.

> [!question]- TORT10. Torsional stress concentration factor ($K_t$)
> The ratio $K_t = \tau_{\max}/\tau_{\text{nom}}$ quantifying the local shear-stress peak at a shoulder fillet, keyway, groove, or cross hole, evaluated against the nominal stress on the smaller diameter.


## Theory check

> [!question]- TORC1. Why does a hollow shaft carry nearly as much torque as a solid shaft of the same outside diameter while weighing much less?
> Torsional shear stress varies linearly from zero at the centre to $\tau_{\max}$ at the outer surface, so the core carries little stress and contributes little torque. Removing the core reduces torque capacity as $1 - k^4$ while reducing weight as $1 - k^2$ (at $k = 0.5$, weight drops $25\%$ and torque drops only $6.25\%$).

> [!question]- TORC2. If a solid circular shaft's diameter is doubled at the same torque and length, how do $\tau_{\max}$, $\phi$, and strain energy $U$ change?
> $\tau_{\max} \propto 1/d^3$ drops to $1/8$, while both $\phi \propto 1/d^4$ and $U = T^2L/(2GJ) \propto 1/d^4$ drop to $1/16$.

> [!question]- TORC3. Why does a brittle shaft (such as cast iron or chalk) break along a $45^\circ$ helix under torsion, whereas a ductile steel shaft shears across the cross-section?
> Pure shear produces principal tensile stress $\sigma_1 = \tau$ on $45^\circ$ planes. Brittle materials are weaker in tension than in shear and crack normal to $\sigma_1$ along a $45^\circ$ helix, whereas ductile steel is weaker in shear and fails across the $0^\circ$/$90^\circ$ maximum-shear planes.

> [!question]- TORC4. Can $\tau = Tc/J$ be used on a square or rectangular bar if the exact polar moment of inertia is plugged in, and where is the maximum stress?
> No. Non-circular cross-sections warp, so shear stress is not proportional to radius. The corners carry zero shear stress, and the maximum shear stress occurs at the middle of the longest side ($\tau_{\max} = T/(\alpha b t^2)$).

> [!question]- TORC5. In a bonded composite shaft (for example, a steel core inside an aluminium tube), is shear strain or shear stress continuous across the interface?
> Shear strain $\gamma = \rho\phi/L$ is continuous because the two materials stay bonded and twist together. Shear stress $\tau = G\gamma$ jumps at the interface by the ratio of shear moduli ($G_1/G_2$), so the stiffer material carries the higher stress there.

> [!question]- TORC6. When a torque is applied at an intermediate section of a uniform shaft fixed at both ends, which support takes the larger reaction torque and why?
> The nearer support takes the larger share ($T_A = Tb/L$ for $a < b$) because both segments twist by the same angle and the shorter segment has higher torsional stiffness ($GJ/a > GJ/b$).

> [!question]- TORC7. Why does slitting a closed thin-walled tube along its length cause a huge jump in both shear stress and angle of twist?
> A closed tube carries torque by a circulating shear flow around the whole enclosed area $A_m$ (stiffness scales with $A_m^2 t$), whereas a slit tube can only develop shear within its thin wall ($J_{\text{eff}} = \sum b_i t_i^3/3$, scaling with $t^3$).

> [!question]- TORC8. When sizing a shaft for both strength and stiffness, which diameter governs, and when is the stress concentration factor $K_t$ applied?
> The larger of the strength diameter and stiffness diameter governs (stiffness usually governs long, lightly stressed shafts). $K_t$ is applied for fatigue and brittle materials using the smaller diameter, whereas static ductile design usually relies on local yielding and uses nominal stress.
