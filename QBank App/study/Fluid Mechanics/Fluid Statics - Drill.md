---
type: drill-set
generated: drill_to_md
drill: fmech-fluid-statics
area: Power and Industrial Plant Engineering (PIPE)
subject: Fluid Mechanics
semester: 3rd Year - 1st Semester
topic: "Fluid Statics"
companion: "[[Fluid Statics - Reviewer]]"
tags:
  - drill
---
# Fluid Statics - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Fluid Statics - Reviewer]].

## Formulas from memory

> [!question]- FS1F1. Hydraulic press force multiplication and stroke relation (for pistons of diameters $D_1$ and $D_2$ at the same level)
> $$F_2 = F_1 \frac{A_2}{A_1} = F_1 \left(\frac{D_2}{D_1}\right)^2, \qquad s_2 = s_1 \frac{A_1}{A_2} = s_1 \left(\frac{D_1}{D_2}\right)^2$$ Work is conserved ($F_1 s_1 = F_2 s_2$) when friction is neglected.

> [!question]- FS1F2. Hydrostatic pressure equation and gauge pressure under layered immiscible liquids
> $$\frac{dp}{dz} = -\gamma, \qquad p = p_0 + \gamma_w \sum_i \text{SG}_i h_i$$ with $\gamma_w = 9.81\text{ kN/m}^3$ and each $h_i$ the vertical thickness of layer $i$.

> [!question]- FS1F3. Absolute pressure in terms of atmospheric pressure, gauge pressure, and vacuum pressure
> $$p_{\text{abs}} = p_{\text{atm}} + p_{\text{gauge}} = p_{\text{atm}} - p_{\text{vac}}$$ Standard atmosphere is $101.325\text{ kPa} = 760\text{ mm Hg} = 14.696\text{ psi} = 10.33\text{ m H}_2\text{O}$.

> [!question]- FS1F4. Isothermal atmosphere pressure-altitude relation
> $$p = p_0 \exp\left(-\frac{g(z - z_0)}{RT}\right) \iff z - z_0 = \frac{RT}{g} \ln\left(\frac{p_0}{p}\right)$$ with $T$ in K and $R = 287\text{ J/(kg}\cdot\text{K)}$ for air.

> [!question]- FS1F5. Inclined-tube manometer pressure difference (including reservoir-to-tube area ratio $a/A$)
> $$\Delta p = \gamma_m L \left(\sin\theta + \frac{a}{A}\right)$$ where $L$ is the meniscus travel along the tube inclined at $\theta$ to the horizontal. For $A \gg a$, $\Delta p = \gamma_m L \sin\theta$.

> [!question]- FS1F6. Resultant hydrostatic force on a submerged plane surface of area $A$
> $$F = \gamma \bar{h} A = p_c A$$ where $\bar{h}$ is the vertical depth of the area's centroid below the free surface and $p_c$ is the gauge pressure at the centroid.

> [!question]- FS1F7. Center of pressure $y_p$ along an inclined plane surface (and vertical depth $h_p$)
> $$y_p = \bar{y} + \frac{\bar{I}}{A\bar{y}}, \qquad h_p = \bar{h} + \frac{\bar{I}\sin^2\theta}{A\bar{h}}$$ where $\bar{y} = \bar{h}/\sin\theta$ is measured along the plane from the free-surface line and $\bar{I}$ is the centroidal second moment of area.

> [!question]- FS1F8. Hydrostatic force and overturning moment per unit width on a vertical-faced dam retaining water of depth $H$
> $$F = \frac{1}{2}\gamma H^2 \text{ (acting at } H/3 \text{ above the base)}, \qquad M = \frac{\gamma H^3}{6}$$ Units are $\text{kN/m}$ for $F$ and $\text{kN}\cdot\text{m/m}$ for $M$.

> [!question]- FS1F9. Horizontal, vertical, and resultant hydrostatic force on a curved surface
> $$F_H = \gamma \bar{h}_{\text{proj}} A_{\text{proj}}, \qquad F_V = \gamma V_{\text{above}}, \qquad F = \sqrt{F_H^2 + F_V^2}, \qquad \tan\alpha = \frac{F_V}{F_H}$$ $V_{\text{above}}$ is the liquid volume (real or imaginary) between the curved surface and the free surface.

> [!question]- FS1F10. Archimedes' buoyant force, apparent weight, and submerged fraction of a floating body
> $$F_B = \gamma_f V_{\text{disp}}, \qquad W_{\text{app}} = W - F_B, \qquad \frac{V_{\text{disp}}}{V} = \frac{\text{SG}_b}{\text{SG}_f} \text{ (floating)}$$

> [!question]- FS1F11. Metacentric height $\overline{GM}$, metacentric radius $\overline{BM}$, and small-angle righting moment $M_R$
> $$\overline{BM} = \frac{I_{wl}}{V_{\text{disp}}}, \qquad \overline{GM} = KB + \overline{BM} - KG, \qquad M_R = W \overline{GM} \sin\theta$$ For a rectangular barge of beam $b$ and draft $d$, $\overline{BM} = b^2/(12d)$; for an upright cylinder of diameter $D$, $\overline{BM} = D^2/(16d)$.

> [!question]- FS1F12. Free-surface tilt under linear acceleration $(a_x, a_z)$ and forced-vortex paraboloid rise in an open cylinder
> $$\tan\theta = \frac{a_x}{g + a_z}, \qquad z = \frac{\omega^2 R^2}{2g}, \qquad h_{\text{wall}} = h_0 + \frac{z}{2}, \qquad h_{\text{axis}} = h_0 - \frac{z}{2}$$ with $\omega = 2\pi N/60$ for $N$ in rpm.


## Problems with fresh numbers

### FS1P1

An open tank holds 3.50 m of water ($\gamma_w = 9.81\text{ kN/m}^3$) covered by 1.2 m of oil with specific gravity 0.78. Take $p_{\text{atm}} = 101.325\text{ kPa}$.

> [!question]- Part 1. Find the gauge pressure at the bottom of the tank in kPa.
> **Hint**
>
> $p_{\text{gauge}} = \gamma_w (\text{SG}_{\text{oil}} h_{\text{oil}} + h_w)$
>
> **Work**
>
> $p_{\text{gauge}} = 9.81[(0.78)(1.2) + (1.00)(3.50)] = 43.52\text{ kPa}$
>
> **Answer:** $p_gauge = 43.52$ kPa

> [!question]- Part 2. Find the absolute pressure at the bottom of the tank in kPa.
> **Hint**
>
> $p_{\text{abs}} = p_{\text{gauge}} + p_{\text{atm}}$
>
> **Work**
>
> $p_{\text{abs}} = 43.52 + 101.325 = 144.84\text{ kPa}$
>
> **Answer:** $p_abs = 144.84$ kPa

### FS1P2

Pipe A carries water and pipe B carries oil (SG = 0.82). A mercury (SG = 13.6) differential manometer connects them: the left mercury interface is 0.55 m below A's centre, the right mercury interface is 0.31 m higher than the left interface, and pipe B's centre is 0.45 m above the right mercury interface.

> [!question]- Part 1. Find the pressure difference $p_A - p_B$ in kPa.
> **Hint**
>
> Walk from A to B: $p_A + \gamma_w h_A - \gamma_m h_m - \gamma_{\text{oil}} h_B = p_B$.
>
> **Work**
>
> $p_A - p_B = 9.81[13.6(0.31) + 0.82(0.45) - 0.55] = 39.58\text{ kPa}$
>
> **Answer:** $p_A - p_B = 39.58$ kPa

### FS1P3

A rectangular gate 2.6 m long (down the slope) and 1.0 m wide is inclined at 40 deg to the horizontal under fresh water ($\gamma = 9.81\text{ kN/m}^3$). Its top edge is 1.5 m vertically below the free surface, and it is hinged along its bottom edge.

> [!question]- Part 1. Find the resultant hydrostatic force $F$ on the gate in kN.
> **Hint**
>
> $\bar{h} = d_{\text{top}} + (L/2)\sin\theta$, then $F = \gamma \bar{h} A$.
>
> **Work**
>
> $\bar{h} = 1.5 + (2.6/2)\sin(40^\circ) = 2.336\text{ m}$; $F = 9.81(2.336)(2.60) = 59.57\text{ kN}$
>
> **Answer:** $F = 59.57$ kN

> [!question]- Part 2. Find the normal force $P$ at the top edge needed to open the gate, in kN.
> **Hint**
>
> Find $y_p = \bar{y} + \bar{I}/(A\bar{y})$ along the slope, get the arm $y_{\text{bot}} - y_p$ from the bottom hinge, and take moments: $P L = F (y_{\text{bot}} - y_p)$.
>
> **Work**
>
> $\bar{y} = 3.634\text{ m}$, $e = 0.1550\text{ m}$, $y_p = 3.789\text{ m}$, $\text{arm} = 1.145\text{ m}$; $P = (59.57)(1.145)/(2.6) = 26.23\text{ kN}$
>
> **Answer:** $P = 26.23$ kN

### FS1P4

A quarter-circle curved gate of radius 2.75 m and width 5.0 m holds fresh water ($\gamma = 9.81\text{ kN/m}^3$) whose free surface is level with the top edge of the gate, with water resting above the curved face.

> [!question]- Part 1. Find the horizontal and vertical force components $F_H$ and $F_V$ in kN.
> **Hint**
>
> $F_H = \gamma (R/2)(Rb)$ on the vertical projection; $F_V = \gamma (\frac{1}{4}\pi R^2 b)$.
>
> **Work**
>
> $F_H = 9.81(2.75/2)(2.75)(5.0) = 185.47\text{ kN}$; $F_V = 9.81(\frac{\pi}{4} 2.75^2 5.0) = 291.34\text{ kN}$
>
> **Answer:** $F_H = 185.47$ kN; $F_V = 291.34$ kN

> [!question]- Part 2. Find the magnitude of the resultant hydrostatic force $F$ in kN.
> **Hint**
>
> $F = \sqrt{F_H^2 + F_V^2}$
>
> **Work**
>
> $F = \sqrt{185.47^2 + 291.34^2} = 345.36\text{ kN}$
>
> **Answer:** $F = 345.36$ kN

### FS1P5

A solid metal part weighs 65 N in air and 30 N when fully submerged and suspended in fresh water ($\gamma_w = 9.81\text{ kN/m}^3$).

> [!question]- Part 1. Find the volume of the part in litres (L).
> **Hint**
>
> $F_B = W_{\text{air}} - W_{\text{water}}$ and $V = F_B / \gamma_w$ (note $1\text{ m}^3 = 1000\text{ L}$, so $V\text{ [L]} = F_B\text{ [N]} / 9.81$).
>
> **Work**
>
> $F_B = 65 - 30 = 35\text{ N}$; $V = 35/9.81 = 3.57\text{ L}$
>
> **Answer:** $V = 3.568$ L

> [!question]- Part 2. Find the specific gravity (SG) of the part.
> **Hint**
>
> $\text{SG} = W_{\text{air}} / F_B$
>
> **Work**
>
> $\text{SG} = 65 / 35 = 1.86$
>
> **Answer:** $SG = 1.857$

### FS1P6

An open-bottomed cylindrical diving bell 3.50 m high is lowered, mouth down, until its rim is 18.0 m below the free surface of fresh water ($\gamma = 9.81\text{ kN/m}^3$). The trapped air starts at $p_{\text{atm}} = 101.325\text{ kPa}$ and compresses isothermally.

> [!question]- Part 1. Find the height $x$ (in m) by which water rises inside the bell.
> **Hint**
>
> Combine $p = p_{\text{atm}} + \gamma(d - x)$ with Boyle's law $p(L - x) = p_{\text{atm}} L$ and solve the quadratic for $x < L$.
>
> **Work**
>
> $9.81 x^2 - 312.240 x + 618.03 = 0 \implies x = 2.121\text{ m}$
>
> **Answer:** $x = 2.121$ m

> [!question]- Part 2. Find the final absolute pressure of the trapped air in kPa.
> **Hint**
>
> $p = p_{\text{atm}} + \gamma(d - x)$
>
> **Work**
>
> $p = 101.325 + 9.81(18.0 - 2.121) = 257.10\text{ kPa}$
>
> **Answer:** $p = 257.10$ kPa

### FS1P7

A homogeneous solid circular cylinder of diameter 1.0 m, length 1.2 m, and specific gravity 0.75 floats upright in fresh water with its axis vertical.

> [!question]- Part 1. Find the submerged draft $d$ (in m) and the metacentric radius $\overline{BM}$ (in m).
> **Hint**
>
> $d = \text{SG} \cdot H$ and $\overline{BM} = I_{wl}/V_{\text{disp}} = D^2/(16d)$.
>
> **Work**
>
> $d = (0.75)(1.2) = 0.900\text{ m}$; $\overline{BM} = 1.0^2 / [16(0.900)] = 0.0694\text{ m}$
>
> **Answer:** $d = 0.9000$ m; $BM = 0.06944$ m

> [!question]- Part 2. Find the metacentric height $\overline{GM}$ in m (negative means unstable).
> **Hint**
>
> $\overline{GM} = KB + \overline{BM} - KG$, with $KB = d/2$ and $KG = H/2$.
>
> **Work**
>
> $\overline{GM} = 0.450 + 0.0694 - 0.600 = -0.081\text{ m}$
>
> **Answer:** $GM = -0.08056$ m

### FS1P8

An open vertical cylinder of diameter 0.70 m and height 1.00 m contains water to a rest depth of 0.55 m. It is spun about its vertical axis until the water just reaches the top rim.

> [!question]- Part 1. Find the required angular velocity $\omega$ in rad/s.
> **Hint**
>
> The wall rises by $z/2 = H - h_0$, so total paraboloid depth is $z = 2(H - h_0) = \omega^2 R^2 / (2g)$.
>
> **Work**
>
> $z = 2(1.00 - 0.55) = 0.90\text{ m}$; $\omega = \sqrt{2(9.81)(0.90)} / (0.350) = 12.01\text{ rad/s}$
>
> **Answer:** $omega = 12.01$ rad/s

> [!question]- Part 2. Find the rotational speed $N$ in rpm.
> **Hint**
>
> $N = 60\omega / (2\pi)$
>
> **Work**
>
> $N = 60(12.01) / (2\pi) = 114.7\text{ rpm}$
>
> **Answer:** $N = 114.7$ rpm


## Terms

> [!question]- FS1T1. Pascal's law
> At any point in a fluid at rest, the pressure is the same in all directions; a pressure applied to a confined static fluid is transmitted undiminished to every point in the fluid and to the container walls.

> [!question]- FS1T2. Hydrostatic paradox
> The fact that hydrostatic pressure and force on a flat horizontal base depend only on liquid depth, specific weight, and base area ($p = \gamma h$, $F = \gamma h A$), regardless of the vessel's shape or total liquid weight.

> [!question]- FS1T3. Pressure head
> The height $h = p/\gamma$ of a static column of a given liquid that would produce the pressure $p$.

> [!question]- FS1T4. Gauge pressure vs. vacuum pressure
> Gauge pressure is measured relative to local atmospheric pressure (positive above it); vacuum pressure is the amount by which a pressure lies below local atmospheric pressure ($p_{\text{abs}} = p_{\text{atm}} - p_{\text{vac}}$).

> [!question]- FS1T5. Piezometer
> An open vertical tube connected to a liquid container or pipe that measures moderate positive gauge pressure directly as a liquid column height $h = p/\gamma$ (unsuitable for gases or high pressures).

> [!question]- FS1T6. Center of pressure (CP)
> The point on a submerged surface through which the resultant hydrostatic pressure force acts; on a vertical or inclined plane surface it always lies below the centroid.

> [!question]- FS1T7. Pressure prism
> The 3D geometric solid formed by plotting hydrostatic pressure normal to a submerged plane surface; its volume equals the resultant force and its centroid locates the center of pressure.

> [!question]- FS1T8. Center of buoyancy (B)
> The centroid of the displaced fluid volume, through which the upward buoyant force acts.

> [!question]- FS1T9. Metacenter (M) and metacentric height ($\overline{GM}$)
> The metacenter M is the intersection of the vertical line through the shifted center of buoyancy with the body's symmetry axis for a small heel; $\overline{GM}$ is the distance from the center of gravity G to M (positive for stability).

> [!question]- FS1T10. Forced vortex
> Rigid-body rotation of a fluid at constant angular velocity $\omega$ ($v = \omega r$) with zero shear stress, producing a paraboloid of revolution as its free surface.


## Theory check

> [!question]- FS1C1. Why can a fluid at rest not carry any shear stress, and what does this imply about the force on a submerged surface?
> Any shear stress causes a fluid to deform continuously, contradicting rest. Therefore, pressure is purely normal and compressive, so the hydrostatic force on any surface element acts perpendicular to that surface.

> [!question]- FS1C2. Why does the center of pressure lie below the centroid on a vertical or inclined plane plate, and what happens to the eccentricity $e = \bar{I}/(A\bar{y})$ as the plate is submerged deeper?
> Pressure increases linearly with depth, weighting the lower portion of the area more heavily than the upper portion. As $\bar{y}$ increases, $e = \bar{I}/(A\bar{y})$ shrinks toward zero, so the CP moves closer to the centroid.

> [!question]- FS1C3. If the water depth behind a vertical-faced dam doubles from $H$ to $2H$, by what factors do the hydrostatic force and the overturning moment about the base increase?
> Force $F = \frac{1}{2}\gamma H^2$ scales as $H^2$ (factor of 4), while overturning moment $M = \gamma H^3/6$ scales as $H^3$ (factor of 8).

> [!question]- FS1C4. How do you determine the vertical hydrostatic force $F_V$ on a curved surface when the liquid lies underneath the surface rather than above it?
> $F_V$ equals the weight of the imaginary column of liquid extending from the curved surface up to the free surface (or its horizontal extension), and it acts upward through the centroid of that imaginary volume.

> [!question]- FS1C5. When a ship sails from seawater (SG 1.025) into fresh water (SG 1.00), how do its buoyant force and draft change?
> The buoyant force stays unchanged because it still equals the ship's weight ($F_B = W$). Because fresh water is less dense, the ship must displace a larger volume and therefore sinks deeper (larger draft).

> [!question]- FS1C6. Compare the stability criteria for a fully submerged body and a floating body in terms of G, B, and M.
> A fully submerged body has a fixed displaced volume so B cannot shift; it is stable only if G lies below B. A floating body can be stable even with G above B as long as the metacenter M lies above G ($\overline{GM} > 0$).

> [!question]- FS1C7. A sealed bottle completely full of water contains one small air bubble and accelerates forward. Which way does the bubble move relative to the bottle, and why?
> Forward. From $\nabla p = \rho(\vec{g} - \vec{a})$, pressure increases toward the rear of the bottle, so the less dense air bubble is pushed toward the lower-pressure front.

> [!question]- FS1C8. Why do we use gauge pressure for hydrostatic forces on open-tank gates, but absolute pressure for trapped-air (diving bell) problems?
> On an open-tank gate, atmospheric pressure acts on both sides and cancels out, leaving gauge pressure. In trapped-air problems, Boyle's law ($pV = \text{const}$) is an ideal-gas relation that holds only with absolute pressure.
