---
type: drill-set
generated: drill_to_md
drill: stat-centroids-center-of-gravity-and
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Statics of Rigid Bodies
semester: 2nd Year - 2nd Semester
topic: "Centroids, Center of Gravity, and Moments of Inertia"
companion: "[[Centroids, Center of Gravity, and Moments of Inertia - Reviewer]]"
tags:
  - drill
---
# Centroids, Center of Gravity, and Moments of Inertia - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Centroids, Center of Gravity, and Moments of Inertia - Reviewer]].

## Formulas from memory

> [!question]- CGMIF1. General composite-body centroid equations for $\bar{x}$, $\bar{y}$, and $\bar{z}$
> $$\bar{x} = \frac{\sum \tilde{x}_i M_i}{\sum M_i}, \qquad \bar{y} = \frac{\sum \tilde{y}_i M_i}{\sum M_i}, \qquad \bar{z} = \frac{\sum \tilde{z}_i M_i}{\sum M_i}$$ where $M_i$ is weight $W_i$, mass $m_i$, volume $V_i$, area $A_i$, or length $L_i$ (cutouts enter as negative).

> [!question]- CGMIF2. Area and centroid location of a semicircle (radius $r$) from its flat base diameter
> $$A = \frac{1}{2}\pi r^2, \qquad \bar{y} = \frac{4r}{3\pi}$$ measured perpendicular from the flat diameter.

> [!question]- CGMIF3. Area and centroid of a circular sector (radius $r$, half-angle $\theta$ in rad) from its center
> $$A = r^2 \theta, \qquad \bar{x} = \frac{2r\sin\theta}{3\theta}$$ along the axis of symmetry, with $\theta$ in radians.

> [!question]- CGMIF4. Areas and centroids from the vertex for Parabola Type 1 (spandrel) and Type 2 (half-segment)
> Type 1 (spandrel, below $y = kx^2$): $A = \frac{1}{3}bh$, $\bar{x} = \frac{3}{4}b$, $\bar{y} = \frac{3}{10}h$. Type 2 (half-segment, above curve): $A = \frac{2}{3}bh$, $\bar{x} = \frac{3}{8}b$, $\bar{y} = \frac{3}{5}h$.

> [!question]- CGMIF5. First and Second Theorems of Pappus and Guldinus (revolution through $\theta$ rad about a non-intersecting axis)
> Surface area: $$A = \theta\bar{r}L = \theta\sum \bar{r}_i L_i$$ Volume: $$V = \theta\bar{r}A = \theta\sum \bar{r}_i A_i$$ with $\theta$ in radians ($2\pi$ for a full turn) and $\bar{r}$ the perpendicular distance to the axis.

> [!question]- CGMIF6. Resultant hydrostatic force $F_R$ on a flat submerged plate and trapezoidal center of pressure $h$ from the deeper edge
> $$F_R = \gamma \bar{z} A, \qquad h = \frac{1}{3}\left(\frac{2w_1 + w_2}{w_1 + w_2}\right)L$$ where $\bar{z}$ is the vertical centroid depth, $w_1$ is the shallower load intensity, $w_2$ is the deeper load intensity, and $L$ is the plate length.

> [!question]- CGMIF7. Parallel-Axis Theorem (Steiner's Theorem) for $I_x$, $I_y$, $J_O$, and $I_{xy}$
> $$I_x = \bar{I}_{x'} + A d_y^2, \qquad I_y = \bar{I}_{y'} + A d_x^2, \qquad J_O = \bar{J}_C + A d^2, \qquad I_{xy} = \bar{I}_{x'y'} + A d_x d_y$$ Always transfer from a centroidal axis, preserving the signs of $d_x$ and $d_y$ in $I_{xy}$.

> [!question]- CGMIF8. Radius of gyration $k_x$ for an area and diametral/polar $k$ shortcuts for an annular wheel ($D_o, D_i$)
> $$k_x = \sqrt{\frac{I_x}{A}}$$ For an annular wheel: $$k_x = \sqrt{\frac{D_o^2 + D_i^2}{16}}, \qquad k_O = \sqrt{\frac{D_o^2 + D_i^2}{8}}$$

> [!question]- CGMIF9. Centroidal and base area moments of inertia for a rectangle ($b \times h$), triangle ($b \times h$), and circle ($d$)
> Rectangle: $\bar{I}_{x'} = \frac{bh^3}{12}$, $I_{x,\text{base}} = \frac{bh^3}{3}$. Triangle: $\bar{I}_{x'} = \frac{bh^3}{36}$, $I_{x,\text{base}} = \frac{bh^3}{12}$. Circle: $\bar{I}_x = \frac{\pi d^4}{64}$, $\bar{J}_C = \frac{\pi d^4}{32}$.

> [!question]- CGMIF10. Principal moments of inertia ($I_{\max}, I_{\min}$) and principal-axis angle ($\theta_p$)
> $$I_{\max,\min} = \frac{I_x + I_y}{2} \pm \sqrt{\left(\frac{I_x - I_y}{2}\right)^2 + I_{xy}^2}, \qquad \tan 2\theta_p = \frac{-I_{xy}}{(I_x - I_y)/2}$$

> [!question]- CGMIF11. Mass moment of inertia Parallel-Axis Theorem and mass radius of gyration
> $$I = I_G + m d^2, \qquad I = m k^2 \implies k = \sqrt{\frac{I}{m}}$$ Units: $\text{kg}\cdot\text{m}^2$ in SI or $\text{slug}\cdot\text{ft}^2$ in English ($m = W/g$).

> [!question]- CGMIF12. Standard mass moments of inertia for a slender rod (center and end), solid cylinder, thin hoop, solid sphere, and right cone
> Slender rod: $\frac{1}{12}mL^2$ (center), $\frac{1}{3}mL^2$ (end). Solid cylinder: $\frac{1}{2}mR^2$. Thin hoop: $mR^2$. Solid sphere: $\frac{2}{5}mR^2$. Right cone: $\frac{3}{10}mR^2$.


## Problems with fresh numbers

### CGMIP1

A composite plate consists of a right triangle with vertices at $(0,0)$, $(5.0, 0)$, and $(0, 5.0)$ ft, a square spanning $x \in [-5.0, 0]$ ft and $y \in [0, 5.0]$ ft, minus a rectangular cutout of width 1.5 ft and height 2.5 ft removed from the upper-left corner of the square ($x \in [-5.0, -5.0+1.5]$, $y \in [5.0-2.5, 5.0]$).

> [!question]- Part 1. Find the $x$-coordinate $\bar{x}$ of the composite centroid in ft (include sign).
> **Hint**
>
> $\bar{x} = \dfrac{\sum \tilde{x}_i A_i}{\sum A_i}$ with negative cutout area $A_3 = -wh$ and $\tilde{x}_3 = -a + w/2$.
>
> **Work**
>
> $A_1 = 12.50$, $\tilde{x}_1 = 1.667$; $A_2 = 25.00$, $\tilde{x}_2 = -2.500$; $A_3 = -3.75$, $\tilde{x}_3 = -4.250$. $\bar{x} = \dfrac{ -25.729 }{ 33.75 } = -0.762\text{ ft}$.
>
> **Answer:** $x_bar = -0.7623$ ft

> [!question]- Part 2. Find the $y$-coordinate $\bar{y}$ of the composite centroid in ft.
> **Hint**
>
> $\bar{y} = \dfrac{\sum \tilde{y}_i A_i}{\sum A_i}$ with $\tilde{y}_1 = a/3$, $\tilde{y}_2 = a/2$, and $\tilde{y}_3 = a - h/2$.
>
> **Work**
>
> $\sum \tilde{y}_i A_i = 69.271\text{ ft}^3$, $\sum A_i = 33.75\text{ ft}^2$, so $\bar{y} = \dfrac{ 69.271 }{ 33.75 } = 2.05\text{ ft}$.
>
> **Answer:** $y_bar = 2.052$ ft

### CGMIP2

A closed trapezoidal cross-section spans $r \in [1.5, 4.0]$ in. with a flat bottom at $z = 0$, an inner vertical wall of height 4.0 in. at $r = 1.5$ in., an outer vertical wall of height 5.0 in. at $r = 4.0$ in., and a straight slanted top connecting the two wall tops. The profile is revolved $360^\circ$ about the $z$-axis.

> [!question]- Part 1. Find the total surface area of revolution $A$ in $\text{in.}^2$.
> **Hint**
>
> Use the First Theorem of Pappus and Guldinus: $A = 2\pi \sum \bar{r}_i L_i$ over all four perimeter segments.
>
> **Work**
>
> $L_{\text{top}} = \sqrt{ 2.5^2 + 1.0^2} = 2.693\text{ in.}$; $\sum \bar{r}_i L_i = (1.5)(4.0) + (2.75)(2.693) + (4.0)(5.0) + (2.75)(2.5) = 40.280\text{ in.}^2$; $A = 2\pi(40.280) = 253.1\text{ in.}^2$.
>
> **Answer:** $A = 253.1$ in^2

> [!question]- Part 2. Find the volume of revolution $V$ in $\text{in.}^3$.
> **Hint**
>
> Split the section into a $w \times h_1$ rectangle and a top right triangle, then apply $V = 2\pi \sum \bar{r}_i A_i$.
>
> **Work**
>
> $A_{\text{rect}} = 10.00$ at $\bar{r} = 2.75$; $A_{\text{tri}} = 1.25$ at $\bar{r} = 3.167$. $V = 2\pi(31.458) = 197.7\text{ in.}^3$.
>
> **Answer:** $V = 197.7$ in^3

### CGMIP3

A vertical rectangular submerged gate $AB$ of height $L = 5.0$ m and width $b = 3.0$ m holds back fresh water ($\gamma_w = 9.81\text{ kN/m}^3$). Its top edge $A$ sits 1.5 m below the free water surface and its bottom edge $B$ sits 6.5 m below the surface.

> [!question]- Part 1. Find the resultant hydrostatic force $F_R$ on the gate in kN.
> **Hint**
>
> $F_R = \gamma_w \bar{z} A = \frac{1}{2}(w_1 + w_2)L$ where $\bar{z} = z_1 + L/2$.
>
> **Work**
>
> $w_1 = (9.81)(1.5)(3.0) = 44.14\text{ kN/m}$, $w_2 = (9.81)(6.5)(3.0) = 191.30\text{ kN/m}$; $F_R = \frac{1}{2}(5.0)(44.14 + 191.30) = 588.6\text{ kN}$.
>
> **Answer:** $F_R = 588.6$ kN

> [!question]- Part 2. Find the height $h$ of the center of pressure measured upward from bottom edge $B$ in m.
> **Hint**
>
> Trapezoidal centroid from the deeper edge: $h = \dfrac{L}{3}\left(\dfrac{2w_1 + w_2}{w_1 + w_2}\right)$.
>
> **Work**
>
> $h = \dfrac{ 5.0 }{3}\left(\dfrac{2(44.14) + 191.30 }{ 44.14 + 191.30 }\right) = 1.98\text{ m}$ above $B$.
>
> **Answer:** $h = 1.979$ m

### CGMIP4

A rectangular plate of width $b = 140$ mm and height $h = 180$ mm rests with its bottom edge on the $x$-axis ($y \in [0, 180]$ mm). A circular hole of radius $r = 20$ mm is centered at mid-height ($y = h/2$).

> [!question]- Part 1. Find the net area moment of inertia $I_x$ about the base $x$-axis in $10^6\text{ mm}^4$.
> **Hint**
>
> $I_x = \dfrac{bh^3}{3} - \left(\dfrac{\pi r^4}{4} + \pi r^2 (h/2)^2\right)$.
>
> **Work**
>
> $I_{x,\text{rect}} = \dfrac{(140)(180)^3}{3}$, $I_{x,\text{hole}} = \dfrac{\pi(20)^4}{4} + \pi(20)^2(180/2)^2$; subtracting gives $I_x = 261.86\times 10^6\text{ mm}^4$.
>
> **Answer:** $I_x = 261.86$ 10^6 mm^4

> [!question]- Part 2. Find the radius of gyration $k_x$ about the base $x$-axis in mm.
> **Hint**
>
> $k_x = \sqrt{I_x / A_{\text{net}} }$ where $A_{\text{net}} = bh - \pi r^2$.
>
> **Work**
>
> $A_{\text{net}} = (140)(180) - \pi(20)^2 = 23,943.4\text{ mm}^2$; $k_x = \sqrt{\dfrac{ 261.86\times 10^6}{ 23,943.4 }} = 104.6\text{ mm}$.
>
> **Answer:** $k_x = 104.6$ mm

### CGMIP5

A flat annular wheel (neglecting arms and hub) has an outside diameter $D_o = 1.10$ m and an inside diameter $D_i = 0.65$ m.

> [!question]- Part 1. Find its diametral radius of gyration $k_x$ in m.
> **Hint**
>
> $I_x = \frac{\pi}{64}(D_o^4 - D_i^4)$ and $A = \frac{\pi}{4}(D_o^2 - D_i^2)$ simplify to $k_x = \sqrt{\dfrac{D_o^2 + D_i^2}{16}}$.
>
> **Work**
>
> $k_x = \sqrt{\dfrac{ 1.10^2 + 0.65^2}{16}} = 0.3194\text{ m}$.
>
> **Answer:** $k_x = 0.3194$ m

> [!question]- Part 2. Find its polar radius of gyration $k_O$ about the central axis perpendicular to the wheel in m.
> **Hint**
>
> $J_O = I_x + I_y = 2I_x$, so $k_O = \sqrt{\dfrac{D_o^2 + D_i^2}{8}}$.
>
> **Work**
>
> $k_O = \sqrt{\dfrac{ 1.10^2 + 0.65^2}{8}} = 0.4517\text{ m}$.
>
> **Answer:** $k_O = 0.4517$ m

### CGMIP6

A symmetric Z-section has a horizontal web of width 500 mm and thickness 80 mm centered at the origin, plus two vertical flanges of thickness 80 mm and height 250 mm: one at the top left with centroid $(-210.0, +165.0)$ mm and one at the bottom right with centroid $(+210.0, -165.0)$ mm.

> [!question]- Part 1. Find the centroidal product of inertia $I_{xy}$ in $10^9\text{ mm}^4$ (include sign).
> **Hint**
>
> Each rectangle has $\bar{I}_{x'y'} = 0$, so $I_{xy} = \sum A_i d_{x,i} d_{y,i}$ with signed $d_x, d_y$.
>
> **Work**
>
> Web gives $0$; each flange has $A_f = 20000\text{ mm}^2$ and $d_x d_y = -(210.0)(165.0)$. $I_{xy} = 2(20000)(-210.0)(165.0) = -1.39\times 10^9\text{ mm}^4$.
>
> **Answer:** $I_xy = -1.386$ 10^9 mm^4

> [!question]- Part 2. Find the maximum and minimum principal moments of inertia $I_{\max}$ and $I_{\min}$ in $10^9\text{ mm}^4$.
> **Hint**
>
> Compute $I_x$ and $I_y$ by Parallel-Axis Theorem, then $I_{\max,\min} = \dfrac{I_x + I_y}{2} \pm \sqrt{\left(\dfrac{I_x - I_y}{2}\right)^2 + I_{xy}^2}$.
>
> **Work**
>
> $I_x = 1.32\times 10^9$, $I_y = 2.62\times 10^9$, $a = 1.97\times 10^9$, $R = 1.531\times 10^9$; $I_{\max} = 3.50\times 10^9\text{ mm}^4$, $I_{\min} = 0.438\times 10^9\text{ mm}^4$.
>
> **Answer:** $I_max = 3.500$ 10^9 mm^4; $I_min = 0.4378$ 10^9 mm^4

### CGMIP7

A pendulum consists of two identical uniform slender rods $OA$ and $BC$, each of length $L = 4.5$ ft and weight $W = 22$ lb, joined in an inverted T (rod $OA$ vertical from pin $O$ down to midpoint $A$ of horizontal rod $BC$). Take $g = 32.2\text{ ft/s}^2$.

> [!question]- Part 1. Find the mass moment of inertia $I_O$ of the pendulum about pin $O$ in $\text{slug}\cdot\text{ft}^2$.
> **Hint**
>
> Convert $m = W/32.2$; sum $I_{OA,O} = \frac{1}{3}mL^2$ and $I_{BC,O} = \frac{1}{12}mL^2 + mL^2$.
>
> **Work**
>
> $m = 22/32.2 = 0.6832\text{ slug}$; $I_{OA,O} = 4.6118$, $I_{BC,O} = 14.9884$; $I_O = 19.60\text{ slug}\cdot\text{ft}^2$.
>
> **Answer:** $I_O = 19.60$ slug*ft^2

> [!question]- Part 2. Find the mass moment of inertia $I_G$ about the pendulum's composite mass center $G$ in $\text{slug}\cdot\text{ft}^2$.
> **Hint**
>
> Locate $\bar{y} = (0.5L + L)/2 = 0.75L$ below $O$, then reverse-transfer $I_G = I_O - (2m)\bar{y}^2$.
>
> **Work**
>
> $\bar{y} = 3.38\text{ ft}$; $I_G = 19.6002 - 2(0.6832)(3.38)^2 = 4.035\text{ slug}\cdot\text{ft}^2$.
>
> **Answer:** $I_G = 4.035$ slug*ft^2


## Terms

> [!question]- CGMIT1. Center of gravity ($G$)
> The single fixed point through which the resultant gravitational weight of a rigid body acts for any orientation in a uniform gravity field.

> [!question]- CGMIT2. Center of mass ($C_m$)
> The mass-weighted average position of a body ($\bar{x} = \int \tilde{x}\,dm / \int dm$); it coincides with $G$ whenever gravitational acceleration $g$ is uniform.

> [!question]- CGMIT3. Centroid ($C$, or barycenter)
> The purely geometric center of a line, area, or volume. It coincides with $G$ and $C_m$ only for a homogeneous material (constant density $\rho$) and can sit in open space outside the material.

> [!question]- CGMIT4. Theorems of Pappus and Guldinus
> Two geometric theorems giving surface area ($A = \theta\bar{r}L$) and volume ($V = \theta\bar{r}A$) generated by revolving a plane curve or area through angle $\theta$ (rad) about a non-intersecting coplanar axis.

> [!question]- CGMIT5. Center of pressure ($P$)
> The point on a submerged plate where the resultant hydrostatic force acts, found by projecting the centroid of the fluid pressure volume onto the plate.

> [!question]- CGMIT6. Area moment of inertia ($I_x, I_y$)
> The second moment of area ($\int y^2\,dA$ or $\int x^2\,dA$, units $\text{mm}^4$ or $\text{in.}^4$), always positive, measuring a cross-section's geometric resistance to bending.

> [!question]- CGMIT7. Polar moment of inertia ($J_O$)
> The second moment of area about an axis perpendicular to the plane ($J_O = \int r^2\,dA = I_x + I_y$), governing torsional stiffness of circular shafts.

> [!question]- CGMIT8. Radius of gyration ($k$)
> The distance from a reference axis at which the entire area or mass could be concentrated as a thin strip without changing the moment of inertia ($k = \sqrt{I/A}$ or $\sqrt{I/m}$).

> [!question]- CGMIT9. Product of inertia ($I_{xy}$)
> The mixed second moment $\int xy\,dA$ measuring cross-sectional asymmetry across the $x$ and $y$ axes. It can be positive, negative, or zero, and equals zero if either axis is an axis of symmetry.

> [!question]- CGMIT10. Principal axes and mass moment of inertia ($I_m$)
> Principal axes are the orthogonal centroidal axes where $I_{xy} = 0$ and $I$ reaches $I_{\max}$ and $I_{\min}$. Mass moment of inertia ($I_m = \int r^2\,dm$) measures a rigid body's resistance to angular acceleration about an axis.


## Theory check

> [!question]- CGMIC1. When do the center of gravity $G$, center of mass $C_m$, and geometric centroid $C$ all coincide at the exact same point?
> $G$ and $C_m$ coincide whenever gravity $g$ is uniform across the body; all three coincide with the geometric centroid $C$ only when the material is also homogeneous (constant density $\rho$).

> [!question]- CGMIC2. Why is it wrong to transfer a triangle's inertia from its base ($I_b = \frac{1}{12}bh^3$) directly to its apex via $I_{\text{apex}} = I_b + Ah^2$?
> The Parallel-Axis Theorem ($I = \bar{I} + Ad^2$) applies only starting from a centroidal axis, never between two non-centroidal axes. Recover $\bar{I} = \frac{1}{36}bh^3$ first, then add $A(2h/3)^2$ to get $\frac{1}{4}bh^3$.

> [!question]- CGMIC3. Why does the center of pressure $P$ on a vertical submerged gate always sit below the gate's centroid $C'$, and when do they coincide?
> Hydrostatic pressure $p = \gamma z$ increases linearly with depth, putting heavier load on the lower half and pulling the pressure-volume centroid downward. $P$ and $C'$ coincide only on a horizontal plate where pressure is uniform.

> [!question]- CGMIC4. Why does Pappus and Guldinus fail if the axis of revolution cuts through the interior of the generating area?
> Opposite sides of the area sweep overlapping volumes (or surfaces) on opposite sides of the axis, so $\theta\bar{r}A$ no longer equals the true generated volume. The axis may touch an edge or vertex, but must not cross the interior.

> [!question]- CGMIC5. A board problem gives a steel rod's diameter ($0.25$ in.) and length ($14$ in.) and asks for its moment of inertia in $\text{in.}^4$. Why is the length unused?
> The unit $\text{in.}^4$ identifies an area moment of inertia for bending of the circular cross-section ($I = \pi d^4/64$), not a mass moment of inertia ($\text{slug}\cdot\text{ft}^2$), so the axial length is extraneous.

> [!question]- CGMIC6. For a right triangle with legs $b$ and $h$ in the first quadrant and its right angle at the origin $(0,0)$, is its centroidal product of inertia $\bar{I}_{x'y'}$ positive, negative, or zero?
> Negative ($\bar{I}_{x'y'} = -\frac{b^2 h^2}{72}$), because relative to its centroidal axes $x', y'$, more of the triangle's area lies in the second and fourth quadrants ($x'y' < 0$) than in the first and third.

> [!question]- CGMIC7. On Mohr's Circle for moments of inertia, why is $I_{uv} = 0$ at $I_{\max}$ and $I_{\min}$, and how does the circle angle map to the physical cross-section?
> $I_{\max}$ and $I_{\min}$ lie where the circle crosses the horizontal $I$-axis (where vertical coordinate $I_{xy} = 0$). Any rotation angle $2\theta_p$ on Mohr's Circle corresponds to half that angle ($\theta_p$) in the exact same rotational sense (CCW or CW) on the physical section.

> [!question]- CGMIC8. A solid disk and a thin hoop have equal mass $m$ and radius $R$. Which has the larger radius of gyration about its central axis, and by what factor?
> The thin hoop has $I = mR^2 \implies k = R$, while the solid disk has $I = \frac{1}{2}mR^2 \implies k = R/\sqrt{2} \approx 0.707R$. The hoop's radius of gyration is larger by a factor of $\sqrt{2}$.
