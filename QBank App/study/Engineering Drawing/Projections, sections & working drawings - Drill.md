---
type: drill-set
generated: drill_to_md
drill: edraw-projections-sections-and-working
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Engineering Drawing
semester: 1st Year - 2nd Semester
topic: "Projections, sections & working drawings"
companion: "[[Projections, sections & working drawings - Reviewer]]"
tags:
  - drill
---
# Projections, sections & working drawings - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Projections, sections & working drawings - Reviewer]].

## Formulas from memory

> [!question]- PSW1F1. Foreshortened top-view length $L_{\text{top}}$, right-side height $L_{\text{side}}$, and projected hole minor axes $b_{\text{top}}, b_{\text{side}}$ for a face of true length $L$ and hole diameter $d$ inclined at $\theta$ from horizontal
> $$L_{\text{top}} = L\cos\theta, \quad L_{\text{side}} = L\sin\theta, \quad b_{\text{top}} = d\cos\theta, \quad b_{\text{side}} = d\sin\theta$$ The major axis of the projected ellipse stays true length $d$ along the hinge-line direction.

> [!question]- PSW1F2. Horizontal plan-view length $H$ and 3D true length $TL$ of an oblique line with coordinate differences $\Delta x, \Delta y, \Delta z$
> $$H = \sqrt{\Delta x^2 + \Delta y^2}, \qquad TL = \sqrt{H^2 + \Delta z^2} = \sqrt{\Delta x^2 + \Delta y^2 + \Delta z^2}$$ with $\Delta x, \Delta y, \Delta z$ in consistent length units (m or mm).

> [!question]- PSW1F3. True slope angle $\alpha$ and percent grade of an oblique 3D line from elevation rise $\Delta z$ and horizontal plan length $H$
> $$\tan\alpha = \frac{\Delta z}{H} \implies \alpha = \arctan\left(\frac{\Delta z}{H}\right), \qquad \text{Grade} = \frac{\Delta z}{H} \times 100\%$$ Always divide by horizontal run $H$, never by true length $TL$.

> [!question]- PSW1F4. Compass bearing angle $\beta$ of a 3D line measured from North or South toward East or West
> $$\beta = \arctan\left(\left|\frac{\Delta x}{\Delta y}\right|\right)$$ Measured strictly in the horizontal top view; elevation $\Delta z$ never affects bearing.

> [!question]- PSW1F5. Stretchout length $L_{\text{cyl}}$ for the parallel-line flat-pattern development of a right circular cylinder of diameter $D$
> $$L_{\text{cyl}} = \pi D$$ Lay out perpendicular element heights along this stretchout line, placing the seam at the shortest element.

> [!question]- PSW1F6. Virtual full cone height $H_{\text{full}}$ and top cone height $H_{\text{top}}$ for a right circular cone frustum with base radius $R_1$, top radius $R_2$, and vertical height $h$
> $$H_{\text{full}} = \frac{h R_1}{R_1 - R_2}, \qquad H_{\text{top}} = H_{\text{full}} - h$$ derived from similar right triangles extending the frustum sides to the virtual apex.

> [!question]- PSW1F7. Outer and inner development slant radii $s_1, s_2$ and central sector angle $\theta$ (in degrees) of a right circular cone frustum
> $$s_1 = \sqrt{R_1^2 + H_{\text{full}}^2}, \quad s_2 = \sqrt{R_2^2 + H_{\text{top}}^2}, \quad \theta = 360^\circ\left(\frac{R_1}{s_1}\right)$$ Use base radius $R_1$ (never diameter $D_1$) and full slant radius $s_1$.

> [!question]- PSW1F8. Outer chord width $c_{\text{outer}}$ and net lateral sheet-metal area $A_{\text{lat}}$ of a right circular cone frustum flat pattern
> $$c_{\text{outer}} = 2 s_1 \sin\left(\frac{\theta}{2}\right), \qquad A_{\text{lat}} = \pi (R_1 + R_2)(s_1 - s_2)$$ with radii and slant heights in mm (or m) and $\theta$ in degrees.

> [!question]- PSW1F9. True isometric projection foreshortening factor $k_{\text{iso}}$ and the linear enlargement ratio of a standard isometric drawing relative to a true isometric projection
> $$k_{\text{iso}} = \sqrt{\frac{2}{3}} \approx 0.8165, \qquad \frac{1}{k_{\text{iso}}} = \sqrt{\frac{3}{2}} \approx 1.2247$$ A standard isometric drawing uses $100\%$ lengths on $30^\circ$ axes, making it $22.47\%$ larger linearly.

> [!question]- PSW1F10. Drawn receding depths for cavalier oblique ($D_{\text{cav}}$) and cabinet oblique ($D_{\text{cab}}$) projections of true depth $D$
> $$D_{\text{cav}} = D \quad (1:1), \qquad D_{\text{cab}} = 0.5 D \quad (1:2)$$ Both draw the front face at exact $1:1$ true size and shape.

> [!question]- PSW1F11. Worst-case bilateral tolerance stack-up for $n$ chained dimensions ($T_{\text{chain}, n}$) vs. baseline dimensioning from a datum and between two intermediate features, each with $\pm t$
> $$T_{\text{chain}, n} = \sum_{i=1}^{n} t_i = n t, \qquad T_{\text{base, datum}} = t, \qquad T_{\text{base}, AB} = 2t$$ Total permissible tolerance band equals $2T$.

> [!question]- PSW1F12. ISO $60^\circ$ thread fundamental triangle height $H$, basic pitch diameter $d_2$, basic minor diameter $d_1$, thread lead $L$, and quick $75\%$ tap-drill diameters $D_{\text{tap}}$
> $$H = \frac{\sqrt{3}}{2}P, \quad d_2 = d - 0.75 H, \quad d_1 = d - 1.25 H, \quad L = n P$$ Quick tap drill: $D_{\text{tap, metric}} \approx d - P$ and $D_{\text{tap, inch}} \approx d - 1/\text{TPI}$ (with Unified pitch $P = 1/\text{TPI}$).


## Problems with fresh numbers

### PSW1P1

A machined steel bracket has an inclined mounting face of true slope length 105.0 mm. The face appears as a straight edge in the front view inclined at $\theta = 20^\circ$ from the horizontal. A circular mounting hole of diameter $d = 14.0$ mm is drilled perpendicular to the inclined face.

> [!question]- Part 1. Find the projected length of the inclined face in the top view ($L_{\text{top}}$) and its projected height in the right-side view ($L_{\text{side}}$), both in mm.
> **Hint**
>
> $L_{\text{top}} = L\cos\theta$ and $L_{\text{side}} = L\sin\theta$
>
> **Work**
>
> $L_{\text{top}} = (105.0)\cos(20^\circ) = 98.67\text{ mm}$, $L_{\text{side}} = (105.0)\sin(20^\circ) = 35.91\text{ mm}$
>
> **Answer:** $L_top = 98.67$ mm; $L_side = 35.91$ mm

> [!question]- Part 2. Find the minor axes of the projected elliptical hole in the top view ($b_{\text{top}}$) and right-side view ($b_{\text{side}}$), both in mm.
> **Hint**
>
> Major axis equals $d$; minor axes are $b_{\text{top}} = d\cos\theta$ and $b_{\text{side}} = d\sin\theta$.
>
> **Work**
>
> $b_{\text{top}} = (14.0)\cos(20^\circ) = 13.16\text{ mm}$, $b_{\text{side}} = (14.0)\sin(20^\circ) = 4.79\text{ mm}$
>
> **Answer:** $b_top = 13.16$ mm; $b_side = 4.788$ mm

### PSW1P2

A rigid steel conduit runs straight from point $A(0, 0, 0)$ to point $B(3.5\text{ m East}, 3.5\text{ m North}, 2.5\text{ m Up})$ inside a pump house.

> [!question]- Part 1. Find the horizontal plan-view length $H$ and the true length $TL$ of the conduit in meters.
> **Hint**
>
> $H = \sqrt{\Delta x^2 + \Delta y^2}$ and $TL = \sqrt{H^2 + \Delta z^2}$
>
> **Work**
>
> $H = \sqrt{3.5^2 + 3.5^2} = 4.95\text{ m}$, $TL = \sqrt{4.95^2 + 2.5^2} = 5.55\text{ m}$
>
> **Answer:** $H = 4.950$ m; $TL = 5.545$ m

> [!question]- Part 2. Find the true slope angle $\alpha$ (in degrees) and the percent grade.
> **Hint**
>
> $\alpha = \arctan(\Delta z / H)$ and $\text{Grade} = (\Delta z / H) \times 100\%$
>
> **Work**
>
> $\alpha = \arctan(2.5/4.95) = 26.80^\circ$, $\text{Grade} = (2.5/4.95)\times 100\% = 50.5\%$
>
> **Answer:** $alpha = 26.80$ deg; $Grade = 50.51$ %

> [!question]- Part 3. Find the compass bearing angle $\beta$ measured East of North (in degrees).
> **Hint**
>
> $\beta = \arctan(\Delta x / \Delta y)$ in the horizontal top view.
>
> **Work**
>
> $\beta = \arctan(3.5/3.5) = 45.00^\circ$ (so bearing is $\text{N } 45.00^\circ \text{ E}$)
>
> **Answer:** $beta = 45.00$ deg

### PSW1P3

A galvanized sheet-metal hopper reducer is a frustum of a right circular cone with base diameter $D_1 = 280\text{ mm}$, top diameter $D_2 = 140\text{ mm}$, and vertical height $h = 200\text{ mm}$ (neglect seam allowance).

> [!question]- Part 1. Find the outer development slant radius $s_1$ and inner development slant radius $s_2$ in mm.
> **Hint**
>
> Find $R_1 = D_1/2$, $R_2 = D_2/2$, $H_{\text{full}} = h R_1/(R_1 - R_2)$, $H_{\text{top}} = H_{\text{full}} - h$, then $s = \sqrt{R^2 + H^2}$.
>
> **Work**
>
> $R_1 = 140.0\text{ mm}$, $R_2 = 70.0\text{ mm}$, $H_{\text{full}} = 400.0\text{ mm}$, $H_{\text{top}} = 200.0\text{ mm}$; $s_1 = \sqrt{140.0^2 + 400.0^2} = 423.79\text{ mm}$, $s_2 = \sqrt{70.0^2 + 200.0^2} = 211.90\text{ mm}$
>
> **Answer:** $s_1 = 423.79$ mm; $s_2 = 211.90$ mm

> [!question]- Part 2. Find the central sector angle $\theta$ (in degrees) and the outer chord width $c_{\text{outer}}$ (in mm).
> **Hint**
>
> $\theta = 360^\circ(R_1/s_1)$ and $c_{\text{outer}} = 2 s_1 \sin(\theta/2)$
>
> **Work**
>
> $\theta = 360^\circ(140.0/423.79) = 118.93^\circ$, $c_{\text{outer}} = 2(423.79)\sin(118.93^\circ/2) = 730.03\text{ mm}$
>
> **Answer:** $theta = 118.93$ deg; $c_outer = 730.03$ mm

> [!question]- Part 3. Find the net lateral sheet-metal blank area $A_{\text{lat}}$ in $\text{m}^2$.
> **Hint**
>
> $A_{\text{lat}} = \pi(R_1 + R_2)(s_1 - s_2)$, then divide by $10^6$ to convert $\text{mm}^2$ to $\text{m}^2$.
>
> **Work**
>
> $A_{\text{lat}} = \pi(140.0 + 70.0)(423.79 - 211.90)/10^6 = 0.1398\text{ m}^2$
>
> **Answer:** $A_lat = 0.1398$ m^2

### PSW1P4

A rectangular cast-iron block measures width $W = 85.0\text{ mm}$, height $H = 50.0\text{ mm}$, and depth $D = 40.0\text{ mm}$.

> [!question]- Part 1. Find the drawn width $W_{\text{iso}}$, height $H_{\text{iso}}$, and depth $D_{\text{iso}}$ (in mm) for a true isometric projection.
> **Hint**
>
> Multiply every principal edge by $k_{\text{iso}} = \sqrt{2/3} \approx 0.81650$.
>
> **Work**
>
> $W_{\text{iso}} = (85.0)\sqrt{2/3} = 69.40\text{ mm}$, $H_{\text{iso}} = (50.0)\sqrt{2/3} = 40.82\text{ mm}$, $D_{\text{iso}} = (40.0)\sqrt{2/3} = 32.66\text{ mm}$
>
> **Answer:** $W_iso = 69.40$ mm; $H_iso = 40.82$ mm; $D_iso = 32.66$ mm

> [!question]- Part 2. Find the drawn receding depth $D_{\text{cab}}$ (in mm) for a cabinet oblique drawing (front face $W \times H$ parallel to the projection plane).
> **Hint**
>
> Cabinet oblique scales receding depth to half ($1:2$), whereas cavalier uses full ($1:1$).
>
> **Work**
>
> $D_{\text{cab}} = 0.5(40.0) = 20.00\text{ mm}$
>
> **Answer:** $D_cab = 20.00$ mm

### PSW1P5

A steel mounting bar has 6 inline holes spaced at a nominal pitch of 40 mm, with the first hole located 20 mm from the left datum edge (so the last hole is nominally 220 mm from the datum). Each individual dimension on the drawing carries a bilateral tolerance of $\pm 0.25\text{ mm}$.

> [!question]- Part 1. Under chain dimensioning, find the worst-case maximum distance from the datum to the last hole ($L_{\max,\text{chain}}$) and its total tolerance band ($B_{\text{chain}}$), both in mm.
> **Hint**
>
> Chain tolerance adds across all $n$ links: $T_{\text{chain}} = nt$, $L_{\max} = L_n + T_{\text{chain}}$, total band $B = 2 T_{\text{chain}}$.
>
> **Work**
>
> $T_{\text{chain}} = (6)(0.25) = 1.50\text{ mm}$, $L_{\max,\text{chain}} = 220 + 1.50 = 221.50\text{ mm}$, $B_{\text{chain}} = 2(1.50) = 3.00\text{ mm}$
>
> **Answer:** $L_max,chain = 221.50$ mm; $B_chain = 3.000$ mm

> [!question]- Part 2. Under baseline dimensioning from the left datum, find the total tolerance band from the datum to the last hole ($B_{\text{base,datum}}$) and the worst-case minimum spacing between the last two holes ($L_{\min,\text{adj}}$), both in mm.
> **Hint**
>
> From datum, tolerance is $\pm t$ (band $2t$). Between two holes, difference of two baseline dimensions gives $\pm 2t$.
>
> **Work**
>
> $B_{\text{base,datum}} = 2(0.25) = 0.50\text{ mm}$, $L_{\min,\text{adj}} = 40 - 2(0.25) = 39.50\text{ mm}$
>
> **Answer:** $B_base,datum = 0.5000$ mm; $L_min,adj = 39.50$ mm

### PSW1P6

A working drawing specifies an external ISO metric $60^\circ$ thread `M27 x 3.50 - 6g` with nominal major diameter $d = 27.0\text{ mm}$ and pitch $P = 3.50\text{ mm}$.

> [!question]- Part 1. Find the fundamental triangle height $H$, basic pitch diameter $d_2$, and basic minor diameter $d_1$, all in mm.
> **Hint**
>
> $H = (\sqrt{3}/2)P$, $d_2 = d - 0.75 H$, $d_1 = d - 1.25 H$
>
> **Work**
>
> $H = (\sqrt{3}/2)(3.50) = 3.031\text{ mm}$, $d_2 = 27.0 - 0.75(3.031) = 24.73\text{ mm}$, $d_1 = 27.0 - 1.25(3.031) = 23.21\text{ mm}$
>
> **Answer:** $H = 3.031$ mm; $d_2 = 24.73$ mm; $d_1 = 23.21$ mm

> [!question]- Part 2. Find the recommended quick $75\%$ internal tap-drill diameter $D_{\text{tap}}$ (in mm) for a mating tapped hole.
> **Hint**
>
> $D_{\text{tap, metric}} \approx d - P$
>
> **Work**
>
> $D_{\text{tap}} = 27.0 - 3.50 = 23.50\text{ mm}$
>
> **Answer:** $D_tap = 23.50$ mm

### PSW1P7

A working drawing calls out an internal Unified inch thread with nominal major diameter $d = 0.3750\text{ in.}$, $28\text{ TPI}$, and $2$ thread start(s).

> [!question]- Part 1. Find the thread pitch $P$ and axial lead $L$, both in inches.
> **Hint**
>
> $P = 1/\text{TPI}$ and $L = n P$
>
> **Work**
>
> $P = 1/28 = 0.0357\text{ in.}$, $L = (2)(0.0357) = 0.0714\text{ in.}$
>
> **Answer:** $P = 0.03571$ in.; $L = 0.07143$ in.

> [!question]- Part 2. Find the quick $75\%$ tap-drill diameter $D_{\text{tap}}$ in inches.
> **Hint**
>
> $D_{\text{tap, inch}} \approx d - 1/\text{TPI}$
>
> **Work**
>
> $D_{\text{tap}} = 0.3750 - 0.0357 = 0.3393\text{ in.}$
>
> **Answer:** $D_tap = 0.3393$ in.


## Terms

> [!question]- PSW1T1. Orthographic projection and the glass box
> A parallel projection system where all projectors strike the projection plane at $90^\circ$ (observer at infinity). Placing the part inside a six-sided transparent glass box and unfolding along hinge lines produces the six principal views at true length/shape for parallel edges and faces.

> [!question]- PSW1T2. 45-degree miter line
> A $45^\circ$ construction line placed between the top and right-side (or left-side) views to transfer depth dimensions 1:1 without re-measuring, while front/top align vertically (width) and front/side align horizontally (height).

> [!question]- PSW1T3. Normal, inclined, and oblique surfaces
> Normal: parallel to one principal plane (true size in 1 view, edge in 2). Inclined: perpendicular to one principal plane and tilted to two (edge in 1 view, foreshortened in 2). Oblique: tilted to all three principal planes (foreshortened in all 3 views).

> [!question]- PSW1T4. Primary auxiliary view vs. secondary (successive) auxiliary view
> A primary auxiliary view projects from a principal view onto a plane perpendicular to one principal plane to show an inclined surface in true size. A secondary auxiliary view projects from a primary auxiliary view to show an oblique surface in true size.

> [!question]- PSW1T5. Bearing, true slope angle, and dihedral angle
> Bearing is the horizontal compass angle measured strictly in the top view from N/S toward E/W. True slope angle is measured in a true-length elevation view. Dihedral angle is the true angle between two intersecting planes, seen where their line of intersection appears as a point view.

> [!question]- PSW1T6. Developable vs. non-developable surfaces (gores and zones)
> Developable surfaces (prisms, cylinders, pyramids, cones, convolutes) unfold flat with zero stretching. Non-developable double-curved or warped surfaces (spheres, tori, paraboloids, helicoids) cannot unfold without stretching and are approximated with narrow meridian strips (gores) or horizontal frustum bands (zones).

> [!question]- PSW1T7. Stretchout line and standard sheet-metal seam placement
> The stretchout line is the flat baseline along which the true perimeter of a prism or cylinder is laid out. Standard shop practice places the seam along the shortest element to minimize weld length and draws the flat pattern inside-up.

> [!question]- PSW1T8. Full, half, offset, and broken-out sectional views
> Full cuts straight across the part; half removes one quarter of a symmetrical part (divided by a centerline); offset steps at $90^\circ$ through staggered features (no line at bends); broken-out exposes a local feature with a freehand short-break line and no cutting-plane line.

> [!question]- PSW1T9. Revolved, removed, and aligned sectional views
> Revolved rotates a cross-section $90^\circ$ in place on a bar or spoke; removed places that cross-section elsewhere on the sheet with a label (`SECTION A-A`); aligned bends the cutting plane through odd holes or spokes and rotates them into alignment to avoid foreshortened distortion.

> [!question]- PSW1T10. Unidirectional vs. aligned dimensioning systems
> Unidirectional (ASME Y14.5 standard) letters every dimension numeral horizontally so all numbers read from the bottom edge. Aligned (ISO 129 alternative) aligns numerals parallel to dimension lines so they read from the bottom and right-hand edges.

> [!question]- PSW1T11. Simplified, schematic, and detailed screw thread representations
> Simplified (industry standard) uses offset minor-diameter lines and an ISO $270^\circ$ three-quarter end circle; schematic uses alternating long thin crest and short thick root lines; detailed draws the actual $60^\circ$ V-profile (reserved for large threads $\varnothing \ge 25\text{ mm}$).

> [!question]- PSW1T12. Detail drawing, assembly drawing, numbered balloons, BOM, and ECO
> A detail drawing specifies one component per sheet for manufacturing. An assembly drawing shows parts in operating position with envelope/mounting dimensions, numbered balloons tied to a Bill of Materials (BOM) above the title block. Post-release changes require an Engineering Change Order (ECO) logged in the upper-right Revision Block.


## Theory check

> [!question]- PSW1C1. What is the exact four-step descriptive geometry chain used to recover the true size and shape of an oblique surface?
> Find a True Length (TL) line on the plane; project perpendicular to that TL line to get its Point View (PV), which turns the oblique plane into an Edge View (EV) in the primary auxiliary; then project parallel to that EV in a secondary auxiliary to obtain True Size and Shape (TS).

> [!question]- PSW1C2. Which development method applies to (a) prisms and cylinders, (b) pyramids and cones, and (c) square-to-round duct transitions, and what shape does an oblique cut on a right cylinder form on the flat pattern?
> (a) Parallel-line development, (b) radial-line development, and (c) triangulation. An oblique elliptical cut on a right circular cylinder unrolls into a smooth sinusoidal curve.

> [!question]- PSW1C3. Which mechanical features are left UNHATCHED when cut longitudinally along their axis in a sectional view, and when ARE they hatched?
> Solid shafts, axles, pins, keys, rivets, bolts, nuts, studs, washers, bearings, gear teeth, spokes, and thin ribs/webs stay unhatched when cut longitudinally along their axis. They ARE hatched normally when cut transversely (perpendicular to their axis).

> [!question]- PSW1C4. State the four key drawing rules for sectional views regarding (a) half-section dividers, (b) offset-section bends, (c) touching mating parts, and (d) hidden lines.
> (a) Separate the exterior and sectioned halves with a centerline (never a solid line) and omit exterior hidden lines; (b) draw no visible line at $90^\circ$ offset bends; (c) reverse $45^\circ$ hatch directions on touching mating parts; (d) omit hidden lines in sections unless strictly needed for clarity.

> [!question]- PSW1C5. What conventional break profiles represent a solid round shaft, a hollow pipe, wood, and a rectangular bar, and what length is written on the dimension line?
> Solid shaft: S-curve break; hollow pipe/tube: double S-curve break exposing the bore; wood: jagged zigzag; rectangular bar: freehand short-break line. Always write the true uncut length on the dimension line.

> [!question]- PSW1C6. How are non-isometric lines constructed in an isometric drawing, and how do the major and minor axes of an isometric ellipse align on a cylinder?
> Never measure non-isometric lines directly; plot their endpoints using coordinate offsets along the three isometric axes (box method). On any cylinder, the major axis of the isometric ellipse runs perpendicular to the cylinder centerline and the minor axis runs along the centerline.

> [!question]- PSW1C7. What are the two orientation rules for oblique drawings, and why are perspective projections never used as dimensioned shop drawings?
> Place the face with the most circles/arcs and the longest dimension parallel to the front projection plane so circles draw true and receding distortion is minimized. Perspective views shrink continuously toward vanishing points, so they cannot be scaled accurately for manufacturing.

> [!question]- PSW1C8. State the ASME Y14.5 rules for dimension row spacing, arrowhead ratio, diameter vs. radius symbols, hidden-line dimensioning, and reference dimensions.
> First dimension row at least $10\text{ mm}$ from outline, subsequent rows at least $6\text{ mm}$ apart; arrowheads $3:1$; use $\varnothing$ for full circles/holes and $R$ for arcs $< 180^\circ$; never dimension to hidden lines (cut a section instead); enclose repeated convenience dimensions in parentheses like `(110)` with no inspection tolerance.

> [!question]- PSW1C9. How do you distinguish external vs. internal threads in Unified and ISO metric callouts, what do the three surface texture symbols mean, and how are AWS A2.4 welding symbol sides and bend modifiers read?
> Unified `A` and ISO lowercase (`6g`) = external; Unified `B` and ISO uppercase (`6H`) = internal. Surface texture: open V = any process, closed triangle = machining required, circle in V = no material removal. AWS A2.4: below reference line = arrow side, above = other side, circle at bend = weld-all-around, filled flag = field weld.
