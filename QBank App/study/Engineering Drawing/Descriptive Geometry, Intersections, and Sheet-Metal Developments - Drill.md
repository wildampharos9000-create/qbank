---
type: drill-set
generated: drill_to_md
drill: edraw-descriptive-geometry-intersections
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Engineering Drawing
semester: 1st Year - 2nd Semester
topic: "Descriptive Geometry, Intersections, and Sheet-Metal Developments"
companion: "[[Descriptive Geometry, Intersections, and Sheet-Metal Developments - Reviewer]]"
tags:
  - drill
---
# Descriptive Geometry, Intersections, and Sheet-Metal Developments - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Descriptive Geometry, Intersections, and Sheet-Metal Developments - Reviewer]].

## Formulas from memory

> [!question]- DGF1. Horizontal plan length $H$, true length $TL$, and true slope angle $\alpha$ of an oblique 3D line from coordinate differences $\Delta x, \Delta y, \Delta z$
> $$H = \sqrt{\Delta x^2 + \Delta y^2}, \quad TL = \sqrt{H^2 + \Delta z^2}, \quad \tan\alpha = \frac{\Delta z}{H}$$ with lengths in m or mm and $\alpha$ in degrees.

> [!question]- DGF2. Shortest perpendicular clearance $d_{\min}$ between two skew lines with direction vectors $\mathbf{u} = P_2 - P_1$, $\mathbf{v} = Q_2 - Q_1$, and connector $\mathbf{w}_0 = Q_1 - P_1$
> $$d_{\min} = \frac{|(Q_1 - P_1) \cdot (\mathbf{u} \times \mathbf{v})|}{\|\mathbf{u} \times \mathbf{v}\|}$$ Subtract both outside pipe radii ($R_1 + R_2$) from $d_{\min}$ to get the clear surface-to-surface gap.

> [!question]- DGF3. True angle $\psi$ between a 3D line (direction vector $\mathbf{u}$) and an oblique plane (normal vector $\mathbf{n}$)
> $$\sin\psi = \frac{|\mathbf{u} \cdot \mathbf{n}|}{\|\mathbf{u}\|\|\mathbf{n}\|}$$ Uses sine (not cosine) because $\mathbf{n}$ is perpendicular to the plane.

> [!question]- DGF4. Interior dihedral angle $\phi_{\text{int}}$ and exterior press-brake bend angle $\theta_{\text{bend}}$ between two intersecting plates with inward normals $\mathbf{n}_1$ and $\mathbf{n}_2$
> $$\theta_{\text{bend}} = \arccos\left(\frac{\mathbf{n}_1 \cdot \mathbf{n}_2}{\|\mathbf{n}_1\|\|\mathbf{n}_2\|}\right), \quad \phi_{\text{int}} = 180^\circ - \theta_{\text{bend}}$$

> [!question]- DGF5. Cylinder-to-cylinder saddle elevation $z(\theta)$ and branch element length $L(\theta)$ for header radius $R$, branch radius $r$, lateral offset $e$ ($e + r \le R$), and top flange height $H_{\text{top}}$
> $$z(\theta) = \sqrt{R^2 - (e + r\sin\theta)^2}, \quad L(\theta) = H_{\text{top}} - z(\theta)$$ with $R, r, e, H_{\text{top}}$ in mm.

> [!question]- DGF6. Maximum saddle drop $\Delta z_{\max}$ below the header crown for a centered perpendicular cylinder-to-cylinder tee ($r < R, e = 0$)
> $$\Delta z_{\max} = R - \sqrt{R^2 - r^2}$$ Occurs at the front and back centerlines ($\theta = 90^\circ, 270^\circ$).

> [!question]- DGF7. Miter angle $\alpha_m$ of an $N$-piece cylindrical elbow turning through total angle $\Phi$
> $$\alpha_m = \frac{\Phi}{2(N - 1)}$$ For a $90^\circ$ turn: 2-piece gives $45^\circ$, 3-piece gives $22.5^\circ$, 4-piece gives $15^\circ$, and 5-piece gives $11.25^\circ$.

> [!question]- DGF8. End-piece element height $h_{\text{end}}(\theta)$, middle-gore height $h_{\text{mid}}(\theta)$, stretchout $L$, and zero-waste nested sheet height $H_{\text{nested}}$ of an $N$-piece mitered elbow
> $$h_{\text{end}}(\theta) = (R_c - R\cos\theta)\tan\alpha_m, \quad h_{\text{mid}}(\theta) = 2h_{\text{end}}(\theta)$$ $$L = \pi D, \quad H_{\text{nested}} = 2(N - 1)R_c\tan\alpha_m$$ where $\theta = 0^\circ$ is the inner throat and $\theta = 180^\circ$ is the outer heel.

> [!question]- DGF9. Virtual apex height $H_{\text{full}}$ and horizontal apex offset $x_V$ of an oblique (eccentric) conical reducer with radii $R_1 > R_2$, axial height $h$, and centerline offset $e$
> $$H_{\text{full}} = \frac{h R_1}{R_1 - R_2}, \quad x_V = e\,\frac{H_{\text{full}}}{h} = \frac{e R_1}{R_1 - R_2}$$ For a flat-bottom eccentric reducer, $e = R_1 - R_2$, placing $x_V = R_1$ directly above the tangent edge.

> [!question]- DGF10. True outer and inner slant lengths ($s_{1,i}, s_{2,i}$) of an oblique conical frustum and the 12-division circular chord length $c$
> $$s_{1,i} = \sqrt{r_i^2 + H_{\text{full}}^2}, \quad s_{2,i} = s_{1,i}\left(\frac{H_{\text{full}} - h}{H_{\text{full}}}\right), \quad c = 2R\sin 15^\circ$$ where $r_i$ is the horizontal plan distance from the apex projection to base station $i$.

> [!question]- DGF11. Sheet-metal bend allowance ($BA$), outside setback ($OSSB$), and bend deduction ($BD$) for bend angle $\theta$ (in degrees), inside radius $R_i$, thickness $t$, and $K$-factor
> $$BA = \frac{\pi \theta}{180^\circ}(R_i + K t), \quad OSSB = (R_i + t)\tan\left(\frac{\theta}{2}\right), \quad BD = 2\cdot OSSB - BA$$ where $r_n = R_i + Kt$ is the neutral-axis bend radius.

> [!question]- DGF12. Flat blank length $L_{\text{flat}}$ of a bent sheet-metal part by both the bend-deduction method and the straight-leg bend-allowance method
> $$L_{\text{flat}} = \sum L_{\text{outside}} - \sum BD_i = \sum L_{\text{straight flat}} + \sum BA_i$$ where each straight flat segment has $OSSB$ subtracted at every bend end it touches.


## Problems with fresh numbers

### DGP1

A straight steel tie rod $CD$ runs across an equipment bay from $C(0.0, 2.0, 1.2)$ m to $D(5.5, 0.0, 3.6)$ m. Using the cone-of-revolution relations around a vertical axis through $C$, determine its geometric properties.

> [!question]- Part 1. Find the horizontal plan length (revolution radius) $H$ in m.
> **Hint**
>
> $H = \sqrt{\Delta x^2 + \Delta y^2}$
>
> **Work**
>
> $H = \sqrt{(5.5)^2 + (-2.0)^2} = 5.85\text{ m}$
>
> **Answer:** $H = 5.852$ m

> [!question]- Part 2. Find the true length $TL$ in m and the true slope angle $\alpha$ in degrees.
> **Hint**
>
> $TL = \sqrt{H^2 + \Delta z^2}$ and $\alpha = \arctan(\Delta z / H)$
>
> **Work**
>
> $\Delta z = 3.6 - 1.2 = 2.40\text{ m}$; $TL = \sqrt{5.85^2 + 2.40^2} = 6.33\text{ m}$; $\alpha = \arctan(2.40/5.85) = 22.30^\circ$
>
> **Answer:** $TL = 6.325$ m; $alpha = 22.30$ deg

### DGP2

Two straight steam pipe centerlines run through a turbine room: pipe $P$ runs from $P_1(0.0, 0.0, 1.0)$ m to $P_2(3.0, 2.5, 3.5)$ m, and pipe $Q$ runs from $Q_1(0.0, 3.5, 2.5)$ m to $Q_2(3.0, 1.0, 1.5)$ m. Both insulated pipes have outside diameter $\varnothing 250$ mm.

> [!question]- Part 1. Compute the minimum center-to-center clearance $d_{\min}$ in m.
> **Hint**
>
> $d_{\min} = |\mathbf{w}_0 \cdot (\mathbf{u} \times \mathbf{v})| / \|\mathbf{u} \times \mathbf{v}\|$
>
> **Work**
>
> $\mathbf{u}\times\mathbf{v} = \langle 3.75, 10.50, -15.00 \rangle$, $\|\mathbf{u}\times\mathbf{v}\| = 18.690\text{ m}^2$, $|\mathbf{w}_0\cdot(\mathbf{u}\times\mathbf{v})| = 14.25$ (abs), so $d_{\min} = 0.762\text{ m}$
>
> **Answer:** $d_min = 0.7624$ m

> [!question]- Part 2. Find the clear surface-to-surface gap $c_{\text{gap}}$ between the two insulated pipes in m.
> **Hint**
>
> $c_{\text{gap}} = d_{\min} - (R_1 + R_2) = d_{\min} - D_{\text{OD}}$
>
> **Work**
>
> $c_{\text{gap}} = 0.762 - 250/1000 = 0.512\text{ m}$
>
> **Answer:** $c_gap = 0.5124$ m

### DGP3

A sheet-metal hopper tapers symmetrically along the $z$-axis from a $1.6\text{ m} \times 1.8\text{ m}$ horizontal top opening at $z = 1.4\text{ m}$ to a $0.5\text{ m} \times 0.5\text{ m}$ horizontal discharge at $z = 0.0\text{ m}$.

> [!question]- Part 1. Compute the exterior press-brake bend angle $\theta_{\text{bend}}$ between the Front plate and the Right plate in degrees.
> **Hint**
>
> Inward normals $\mathbf{n}_1 = \langle 0, 1, s_y \rangle$ and $\mathbf{n}_2 = \langle -1, 0, s_x \rangle$ where $s_x = (L_1-L_2)/(2h)$ and $s_y = (W_1-W_2)/(2h)$
>
> **Work**
>
> $s_x = 0.393$, $s_y = 0.464$; $\theta_{\text{bend}} = \arccos\left(\frac{(0.393)(0.464)}{(1.1025)(1.0744)}\right) = 81.14^\circ$
>
> **Answer:** $theta_bend = 81.14$ deg

> [!question]- Part 2. Compute the interior dihedral angle $\phi_{\text{int}}$ inside the hopper along the shared hip edge in degrees.
> **Hint**
>
> $\phi_{\text{int}} = 180^\circ - \theta_{\text{bend}}$
>
> **Work**
>
> $\phi_{\text{int}} = 180^\circ - 81.14^\circ = 98.86^\circ$
>
> **Answer:** $phi_int = 98.86$ deg

### DGP4

A vertical $\varnothing 100$ mm exhaust branch pipe connects perpendicularly to a horizontal $\varnothing 200$ mm main header. The flat top flange of the branch sits $H_{\text{top}} = 250$ mm above the header centerline.

> [!question]- Part 1. If the branch is centered ($e = 0$), find the maximum saddle drop $\Delta z_{\max}$ in mm.
> **Hint**
>
> $\Delta z_{\max} = R - \sqrt{R^2 - r^2}$
>
> **Work**
>
> $R = 100.0\text{ mm}$, $r = 50.0\text{ mm}$; $\Delta z_{\max} = 100.0 - \sqrt{100.0^2 - 50.0^2} = 13.40\text{ mm}$
>
> **Answer:** $dz_max = 13.40$ mm

> [!question]- Part 2. If the branch is shifted laterally by offset $e = 25$ mm, find the longest branch element $L_{\max}$ in mm.
> **Hint**
>
> $y_{\max} = e + r$, $z_{\min} = \sqrt{R^2 - y_{\max}^2}$, $L_{\max} = H_{\text{top}} - z_{\min}$
>
> **Work**
>
> $y_{\max} = 25 + 50.0 = 75.0\text{ mm}$; $z_{\min} = \sqrt{100.0^2 - 75.0^2} = 66.14\text{ mm}$; $L_{\max} = 250 - 66.14 = 183.86\text{ mm}$
>
> **Answer:** $L_max = 183.86$ mm

> [!question]- Part 3. For the offset branch, find the first circumferential angle $\theta_1$ (between $180^\circ$ and $270^\circ$) where the shortest element strikes the header crown ($y = 0$).
> **Hint**
>
> $e + r\sin\theta = 0 \implies \theta_1 = 180^\circ + \arcsin(e/r)$
>
> **Work**
>
> $\sin\theta = -25/50.0 \implies \theta_1 = 180^\circ + \arcsin(25/50.0) = 210.00^\circ$
>
> **Answer:** $theta_1 = 210.00$ deg

### DGP5

An HVAC exhaust line requires a 3-piece $75^\circ$ cylindrical mitered elbow of diameter $D = 250$ mm and centerline bend radius $R_c = 300.0$ mm. Neglect seam allowances.

> [!question]- Part 1. Compute the miter angle $\alpha_m$ in degrees.
> **Hint**
>
> $\alpha_m = \Phi / [2(N - 1)]$
>
> **Work**
>
> $\alpha_m = 75^\circ / [2(3 - 1)] = 18.75^\circ$
>
> **Answer:** $alpha_m = 18.75$ deg

> [!question]- Part 2. Find the end-piece throat height $h_{\text{end}}(0^\circ)$ and the middle-gore heel height $h_{\text{mid}}(180^\circ)$ in mm.
> **Hint**
>
> $h_{\text{end}}(\theta) = (R_c - R\cos\theta)\tan\alpha_m$ and $h_{\text{mid}} = 2h_{\text{end}}$
>
> **Work**
>
> $h_{\text{end}}(0^\circ) = (300.0 - 125.0)\tan(18.75^\circ) = 59.40\text{ mm}$; $h_{\text{mid}}(180^\circ) = 2(300.0 + 125.0)\tan(18.75^\circ) = 288.54\text{ mm}$
>
> **Answer:** $h_end(0) = 59.40$ mm; $h_mid(180) = 288.54$ mm

> [!question]- Part 3. Find the stretchout width $L$ and zero-waste nested blank height $H_{\text{nested}}$ in mm.
> **Hint**
>
> $L = \pi D$ and $H_{\text{nested}} = 2(N - 1)R_c\tan\alpha_m$
>
> **Work**
>
> $L = \pi(250) = 785.40\text{ mm}$; $H_{\text{nested}} = 2(3-1)(300.0)\tan(18.75^\circ) = 407.35\text{ mm}$
>
> **Answer:** $L = 785.40$ mm; $H_nested = 407.35$ mm

### DGP6

A horizontal centrifugal pump suction requires a flat-bottom eccentric conical reducer tapering from $D_1 = 200$ mm to $D_2 = 120$ mm over axial length $h = 240$ mm, with centerline offset $e = R_1 - R_2 = 40.0$ mm.

> [!question]- Part 1. Compute the virtual apex height $H_{\text{full}}$ in mm.
> **Hint**
>
> $H_{\text{full}} = h R_1 / (R_1 - R_2)$
>
> **Work**
>
> $H_{\text{full}} = (240)(100.0) / (100.0 - 60.0) = 600.0\text{ mm}$
>
> **Answer:** $H_full = 600.0$ mm

> [!question]- Part 2. Compute the 12-division base chord length $c_1$ in mm.
> **Hint**
>
> $c_1 = 2 R_1 \sin 15^\circ$
>
> **Work**
>
> $c_1 = 2(100.0)\sin 15^\circ = 51.76\text{ mm}$
>
> **Answer:** $c_1 = 51.76$ mm

> [!question]- Part 3. Compute the outer and inner true slant lengths $s_1(180^\circ)$ and $s_2(180^\circ)$ at the longest heel element in mm.
> **Hint**
>
> At $\theta = 180^\circ$, plan distance from apex ($x_V = R_1$) to heel ($-R_1$) is $r_{180} = 2R_1$; $s_1 = \sqrt{(2R_1)^2 + H_{\text{full}}^2}$ and $s_2 = s_1 (H_{\text{full}}-h)/H_{\text{full}}$
>
> **Work**
>
> $s_1(180^\circ) = \sqrt{(200)^2 + (600.0)^2} = 632.46\text{ mm}$; $s_2(180^\circ) = 632.46(600.0 - 240)/600.0 = 379.47\text{ mm}$
>
> **Answer:** $s_1(180) = 632.46$ mm; $s_2(180) = 379.47$ mm

### DGP7

A centered sheet-metal transition connects a $320\text{ mm} \times 320\text{ mm}$ square air-handler outlet to a $\varnothing 200$ mm round duct over vertical height $h = 350$ mm. The layout uses a 12-division circle with the seam $S$-$1$ placed at the midpoint $S$ of one straight side.

> [!question]- Part 1. Compute the true length of the seam $TL_{S1}$ in mm.
> **Hint**
>
> $H_{S1} = W/2 - r$ and $TL_{S1} = \sqrt{H_{S1}^2 + h^2}$
>
> **Work**
>
> $H_{S1} = 160.0 - 100.0 = 60.0\text{ mm}$; $TL_{S1} = \sqrt{60.0^2 + 350^2} = 355.11\text{ mm}$
>
> **Answer:** $TL_S1 = 355.11$ mm

> [!question]- Part 2. Compute the 12-division circular chord length $c$ in mm.
> **Hint**
>
> $c = 2r\sin 15^\circ$
>
> **Work**
>
> $c = 2(100.0)\sin 15^\circ = 51.76\text{ mm}$
>
> **Answer:** $c = 51.76$ mm

> [!question]- Part 3. Compute the true length of the corner-cone element $TL_{A1}$ in mm.
> **Hint**
>
> Flat triangle $S$-$A$-$1$ is a right triangle: $TL_{A1} = \sqrt{(W/2)^2 + TL_{S1}^2}$
>
> **Work**
>
> $TL_{A1} = \sqrt{160.0^2 + 355.11^2} = 389.49\text{ mm}$
>
> **Answer:** $TL_A1 = 389.49$ mm

### DGP8

A $2.0$ mm thick galvanized steel channel ($K = 0.40$) is brake-formed with two identical $120^\circ$ bends of inside radius $R_i = 5.0$ mm to outside dimensions $70$ mm (left flange), $120$ mm (center web), and $70$ mm (right flange). The left flange carries a $12$ mm single hem and the right flange carries a full $W = 10$ mm grooved lock seam allowance ($3W$).

> [!question]- Part 1. Compute the bend allowance $BA$ and bend deduction $BD$ for one bend in mm.
> **Hint**
>
> $BA = (\pi\theta/180^\circ)(R_i + Kt)$, $OSSB = (R_i + t)\tan(\theta/2)$, $BD = 2\cdot OSSB - BA$
>
> **Work**
>
> $r_n = 5.0 + (0.40)(2.0) = 5.800\text{ mm}$; $BA = \frac{\pi(120)}{180}(5.800) = 12.147\text{ mm}$; $OSSB = (5.0 + 2.0)\tan(120/2) = 12.124\text{ mm}$; $BD = 2(12.124) - 12.147 = 12.101\text{ mm}$
>
> **Answer:** $BA = 12.147$ mm; $BD = 12.101$ mm

> [!question]- Part 2. Compute the exact flat blank length $L_{\text{flat}}$ before edge allowances in mm.
> **Hint**
>
> $L_{\text{flat}} = \sum L_{\text{outside}} - 2\cdot BD$
>
> **Work**
>
> $L_{\text{flat}} = (70 + 120 + 70) - 2(12.101) = 235.80\text{ mm}$
>
> **Answer:** $L_flat = 235.80$ mm

> [!question]- Part 3. Compute the total sheared blank width $L_{\text{total}}$ including the single hem and grooved lock seam in mm.
> **Hint**
>
> $L_{\text{total}} = L_{\text{flat}} + \text{hem} + 3W$
>
> **Work**
>
> $L_{\text{total}} = 235.80 + 12 + 3(10) = 277.80\text{ mm}$
>
> **Answer:** $L_total = 277.80$ mm


## Terms

> [!question]- DGT1. Folding line (`H/F`, `F/1`, `1/2`)
> Reference line between two adjacent orthographic projection planes; perpendicular projectors connect corresponding points across it.

> [!question]- DGT2. Skew lines
> Non-parallel, non-intersecting 3D lines whose apparent crossings in adjacent orthographic views do not align on a common projector.

> [!question]- DGT3. Apparent-crossing visibility test (third-angle projection)
> Project from an apparent crossing in one view to the adjacent view; the line struck first (closer to the `H/F` folding line, meaning higher $z$ in Top view or smaller depth $y$ in Front view) is visible.

> [!question]- DGT4. Revolution method vs. auxiliary-view method
> An auxiliary view moves the observer to a new projection plane while the object stays fixed; revolution rotates the object around an axis perpendicular to a principal plane until parallel to a principal plane, keeping the layout compact.

> [!question]- DGT5. Strike and dip of an oblique plane
> Strike is the compass bearing of any horizontal line in the plane (measured in the Top view). Dip is the acute dihedral angle between the plane and the horizontal plane (seen in an elevation edge view looking along the strike) plus the downward slope quadrant.

> [!question]- DGT6. Piercing point
> The exact point where a straight line enters or passes through a plane or solid surface, located either in an edge view of the plane or by passing a vertical cutting plane through the line.

> [!question]- DGT7. Dihedral angle ($\phi_{\text{int}}$) and press-brake bend angle ($\theta_{\text{bend}}$)
> The dihedral angle is the true interior angle between two intersecting planes, seen where their shared line of intersection appears as a point view; its supplement ($180^\circ - \phi_{\text{int}}$) is the exterior press-brake bend angle.

> [!question]- DGT8. Limiting (critical) cutting planes
> Cutting planes placed tangent to the extreme boundaries of the smaller intersecting solid plus planes through the axes or contour elements of the larger solid so exact peaks, valleys, and visibility-reversal points are captured.

> [!question]- DGT9. Right section
> A cross-section cut by a plane perpendicular to the parallel lateral edges or elements of a prism or cylinder; its true perimeter serves as the straight stretchout baseline for parallel-line development.

> [!question]- DGT10. Triangulation and true-length diagram
> Triangulation unfolds non-parallel, non-conical transition surfaces one triangle at a time using true side lengths. A true-length diagram is a single right-angle chart with vertical leg $h$ and horizontal plan lengths $H_{ij}$ so every hypotenuse equals $TL_{ij} = \sqrt{H_{ij}^2 + h^2}$.

> [!question]- DGT11. Polyconic (zone) vs. polyhedral (gore or lune) sphere development
> The polyconic (zone) method slices a sphere horizontally along parallels of latitude into conical frustum bands developed by radial-line layout. The polyhedral (gore) method slices vertically along meridians into cylindrical orange-peel strips developed by parallel-line layout.

> [!question]- DGT12. Neutral axis and $K$-factor
> The neutral axis is the unstretched cylindrical layer inside a bent sheet; the $K$-factor locates it from the inside face as a fraction of thickness ($r_n = R_i + Kt$), typically $0.33$ for sharp bends, $0.38$ to $0.44$ for standard air bends, and $0.50$ for large-radius rolling.


## Theory check

> [!question]- DGC1. In third-angle projection, two straight pipes cross in the top view at $x = 3.2\text{ m}$ and in the front view at $x = 3.2\text{ m}$. Do they intersect or are they skew?
> They intersect (physically collide) at $x = 3.2\text{ m}$. Because their apparent crossings in two adjacent orthographic views align on the exact same vertical projector perpendicular to `H/F`, both lines share identical $(x, y, z)$ coordinates there.

> [!question]- DGC2. Why is the vertical clearance $|z_1 - z_2|$ at the top-view crossing of two skew pipes not equal to their shortest 3D clearance $d_{\min}$?
> The vertical segment at the top-view crossing is perpendicular to the horizontal plane, not to both sloped pipes. The unique common perpendicular $d_{\min}$ is perpendicular to both pipes and is always less than or equal to the vertical gap.

> [!question]- DGC3. What two conditions must a projection view satisfy to show the true angle between a line and an oblique plane, and why does the vector formula use $\sin\psi$?
> The view must show both the plane as an edge view (EV) and the line in true length (TL). The vector formula uses $\sin\psi = |\mathbf{u}\cdot\mathbf{n}|/(\|\mathbf{u}\|\|\mathbf{n}\|)$ because the dot product with the normal $\mathbf{n}$ yields the cosine of the complementary angle ($90^\circ - \psi$).

> [!question]- DGC4. State the double-visibility rule for drawing a line of intersection between two solids.
> A segment of a line of intersection is drawn as a visible solid line if and only if it lies on a visible face of solid A AND a visible face of solid B in that view. If either face is hidden, the segment is dashed.

> [!question]- DGC5. Two equal-diameter cylinders ($d = D$) intersect perpendicularly with coplanar axes. What does their line of intersection look like in the front view normal to both axes?
> Two straight diagonal lines crossing at $90^\circ$ at the center. In 3D space, those diagonals are two planar ellipses viewed edge-on.

> [!question]- DGC6. Why can you not unroll an oblique prism or oblique cylinder along its horizontal base perimeter?
> Because the lateral edges or elements of an oblique prism or cylinder are not perpendicular to the base plane. You must cut a right section perpendicular to the true-length elements and use that right-section perimeter as the stretchout baseline.

> [!question]- DGC7. Why does the right-cone sector-angle formula $\theta = 360^\circ(R_1/s_1)$ fail for an oblique (eccentric) conical reducer?
> The sector-angle formula assumes a constant slant length $s_1$ around the entire base, which unrolls into a circular arc. In an oblique cone, the offset apex gives every station a different true slant length $s_{1,i}$, so the pattern must be stepped off with individual slant lengths and base chords.

> [!question]- DGC8. On a symmetric square-to-round duct transition, why is the seam placed at the midpoint of one straight side rather than at a corner, and how are the corner cones formed?
> The midpoint-to-quadrant element ($S$-$1$) is strictly shorter than the corner element ($A$-$1$), minimizing seam length and keeping the pattern symmetric. Each of the four corner cones is formed with three light bump bends on a press brake rather than sharp $90^\circ$ corners.

> [!question]- DGC9. If a shop cuts a $90^\circ$ L-bracket blank to the exact sum of the outside leg dimensions ($L_1 + L_2$) without subtracting bend deduction ($BD$), will the bent part come out too long or too short?
> Too long by exactly $BD = 2(R_i + t) - \frac{\pi}{2}(R_i + Kt)$ per $90^\circ$ bend, because the outer fibers stretch while only the neutral axis ($r_n = R_i + Kt$) retains its original length. Never add $BA$ directly to outside leg dimensions.

> [!question]- DGC10. State the standard shop flat-pattern allowances for a grooved lock seam, a Pittsburgh lock seam, and a wired edge, and explain why corner notches are cut where hems meet.
> Grooved lock seam adds $3W$ total ($1.5W$ per edge); Pittsburgh lock adds $25$ to $32\text{ mm}$ on the female pocket side and $6$ to $9\text{ mm}$ on the male edge; a wired edge adds $2.5\,d_{\text{wire}}$. Corner notches ($45^\circ$ miter or square reliefs) prevent overlapping metal layers from bunching up in the press brake.
