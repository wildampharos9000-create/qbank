---
type: drill-set
generated: drill_to_md
drill: cad-2d-cad-fundamentals
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Computer-Aided Drafting
semester: 2nd Year - 1st Semester
topic: "2D CAD fundamentals"
companion: "[[2D CAD fundamentals - Reviewer]]"
tags:
  - drill
---
# 2D CAD fundamentals - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[2D CAD fundamentals - Reviewer]].

## Formulas from memory

> [!question]- CAD4F1. Relative Cartesian coordinate update (`@dX,dY`) from previous point $(X_{k-1}, Y_{k-1})$
> $$X_k = X_{k-1} + \Delta X, \qquad Y_k = Y_{k-1} + \Delta Y$$ All coordinates in consistent real-world units ($\text{mm}$ or $\text{in.}$).

> [!question]- CAD4F2. Relative polar coordinate entry (`@L<theta`) resolved into Cartesian displacements $\Delta X$ and $\Delta Y$
> $$\Delta X = L\cos\theta, \qquad \Delta Y = L\sin\theta$$ where $L$ is distance and $\theta$ is measured counterclockwise (CCW) from the $+X$ axis.

> [!question]- CAD4F3. Closing vector length $L$ and displacement components from last vertex $(X_n, Y_n)$ back to start $(X_1, Y_1)$
> $$\Delta X = X_1 - X_n, \qquad \Delta Y = Y_1 - Y_n, \qquad L = \sqrt{\Delta X^2 + \Delta Y^2}$$ Determine the polar angle $\theta$ in $[0^\circ, 360^\circ)$ from the quadrant signs of $(\Delta X, \Delta Y)$.

> [!question]- CAD4F4. Regular $n$-gon relation between circumscribed radius $r$ (apothem), inscribed radius $R$ (circumradius), and side length $s$ (plus the hexagon $F/D$ ratio)
> $$r = R\cos\!\left(\frac{180^\circ}{n}\right), \qquad s = 2R\sin\!\left(\frac{180^\circ}{n}\right) = 2r\tan\!\left(\frac{180^\circ}{n}\right)$$ For a regular hexagon ($n = 6$), $F = 2r = \frac{\sqrt{3}}{2}D \approx 0.8660\,D$ and $s = R = D/2$.

> [!question]- CAD4F5. Circular arc sagitta (arch height) $h$, included central angle $\theta$, and arc length $L_{\text{arc}}$ from chord $c$ and radius $R_{\text{arc}}$
> $$h = R_{\text{arc}} - \sqrt{R_{\text{arc}}^2 - (c/2)^2}, \qquad \theta = 2\arcsin\!\left(\frac{c/2}{R_{\text{arc}}}\right), \qquad L_{\text{arc}} = R_{\text{arc}}\,\theta_{\text{rad}}$$

> [!question]- CAD4F6. Polar array angular increment $\Delta\theta$ for $N$ items over a full circle ($360^\circ$) vs. an open arc fill angle $\Delta\theta_{\text{fill}} < 360^\circ$
> Full circle: $$\Delta\theta = \frac{360^\circ}{N}$$ Open arc ($\Delta\theta_{\text{fill}} < 360^\circ$): $$\Delta\theta = \frac{\Delta\theta_{\text{fill}}}{N - 1}$$

> [!question]- CAD4F7. Bolt-circle hole center coordinates $(X_k, Y_k)$ and adjacent center-to-center chord distance $c_{\text{adj}}$ on pitch circle diameter $\text{PCD}$
> $$X_k = X_c + R_{\text{pcd}}\cos\theta_k, \qquad Y_k = Y_c + R_{\text{pcd}}\sin\theta_k, \qquad c_{\text{adj}} = 2 R_{\text{pcd}}\sin\!\left(\frac{\Delta\theta}{2}\right)$$ where $R_{\text{pcd}} = \text{PCD}/2$.

> [!question]- CAD4F8. Distance-Angle chamfer second setback $D_2$ and bevel face length $L_{\text{ch}}$ on a $90^\circ$ corner given first setback $D_1$ and bevel angle $\theta$
> $$D_2 = D_1\tan\theta, \qquad L_{\text{ch}} = \frac{D_1}{\cos\theta}$$ For a $45^\circ$ chamfer, $D_2 = D_1$ and $L_{\text{ch}} = \sqrt{2}\,D_1$.

> [!question]- CAD4F9. Usable ISO 5457 drawing field width $W_{\text{field}}$ and height $H_{\text{field}}$ from trimmed sheet dimensions $W_{\text{sheet}} \times H_{\text{sheet}}$
> $$W_{\text{field}} = W_{\text{sheet}} - 20\text{ mm} - 10\text{ mm}, \qquad H_{\text{field}} = H_{\text{sheet}} - 10\text{ mm} - 10\text{ mm}$$ ($20\text{ mm}$ left filing margin; $10\text{ mm}$ top, right, and bottom margins).

> [!question]- CAD4F10. Viewport scale representative fraction $\text{RF}$ and plotted paper length $L_{\text{paper}}$ from full-scale Model Space length $L_{\text{model}}$
> $$\text{RF} = \frac{L_{\text{paper}}}{L_{\text{model}}}, \qquad L_{\text{paper}} = L_{\text{model}} \times \text{RF}$$ with Paper Space layouts always plotted at $1:1$.

> [!question]- CAD4F11. Non-annotative Model Space text height $h_{\text{model}}$ required to plot at paper height $h_{\text{paper}}$ through a viewport of scale $\text{RF}$
> $$h_{\text{model}} = \frac{h_{\text{paper}}}{\text{RF}}$$ For a $1:n$ reduced viewport, $h_{\text{model}} = n\cdot h_{\text{paper}}$; for an $n:1$ enlarged detail viewport, $h_{\text{model}} = h_{\text{paper}}/n$.


## Problems with fresh numbers

### CAD4P1

A drafter traces a closed steel mounting bracket profile in Model Space (mm) starting at absolute point $P_1 = (40, 10)\text{ mm}$ with sequential entries: `@110,0` to $P_2$, `@50<90` to $P_3$, `@65<150` to $P_4$, `@-40,0` to $P_5$, and `C` (Close back to $P_1$).

> [!question]- Part 1. Find the absolute coordinates $(X_5, Y_5)$ of vertex $P_5$ in mm.
> **Hint**
>
> Accumulate $X_k = X_{k-1} + \Delta X$ and $Y_k = Y_{k-1} + \Delta Y$, resolving `@65<150` with $\cos(150^\circ)$ and $\sin(150^\circ)$.
>
> **Work**
>
> $P_2 = (150.00, 10.00)$, $P_3 = (150.00, 60.00)$, $P_4 = (93.71, 92.50)$, so $X_5 = 93.71 - 40 = 53.71\text{ mm}$ and $Y_5 = 92.50\text{ mm}$.
>
> **Answer:** $X_5 = 53.71$ mm; $Y_5 = 92.50$ mm

> [!question]- Part 2. Find the closing vector from $P_5$ to $P_1$: relative Cartesian $(\Delta X, \Delta Y)$ and length $L_{51}$ in mm.
> **Hint**
>
> $\Delta X = X_1 - X_5$, $\Delta Y = Y_1 - Y_5$, and $L_{51} = \sqrt{\Delta X^2 + \Delta Y^2}$.
>
> **Work**
>
> $\Delta X = 40 - 53.71 = -13.71\text{ mm}$, $\Delta Y = 10 - 92.50 = -82.50\text{ mm}$, $L_{51} = \sqrt{(-13.71)^2 + (-82.50)^2} = 83.63\text{ mm}$.
>
> **Answer:** $Delta X = -13.71$ mm; $Delta Y = -82.50$ mm; $L_51 = 83.63$ mm

> [!question]- Part 3. Find the closing vector CCW polar angle $\theta_{51}$ (deg), total perimeter $P_{\text{total}}$ (mm), and enclosed area $A$ ($\text{mm}^2$).
> **Hint**
>
> Both $\Delta X < 0$ and $\Delta Y < 0$ (Quadrant III), so $\theta_{51} = 180^\circ + \arctan(|\Delta Y|/|\Delta X|)$; sum all five edges for $P_{\text{total}}$ and use the Shoelace formula for $A$.
>
> **Work**
>
> $\theta_{51} = 180^\circ + \arctan(|-82.50|/|-13.71|) = 260.57^\circ$; $P_{\text{total}} = 110 + 50 + 65 + 40 + 83.63 = 348.63\text{ mm}$; Shoelace area $A = 7,594.79\text{ mm}^2$.
>
> **Answer:** $theta_51 = 260.57$ deg; $P_total = 348.63$ mm; $A = 7,594.79$ mm^2

### CAD4P2

A drafter draws the top view of a standard ISO hexagonal nut specified by wrench size (distance across flats) $F = 50.0\text{ mm}$ using `POLYGON` (6 sides).

> [!question]- Part 1. Using Circumscribed about circle (`C`), find the required input radius $r$, resulting across-corners diameter $D$, and side length $s$ in mm.
> **Hint**
>
> $r = F/2$, $R = r/\cos 30^\circ$, $D = 2R$, and $s = R$ for a regular hexagon.
>
> **Work**
>
> $r = 50.0/2 = 25.00\text{ mm}$, $R = 25.00/\cos 30^\circ = 28.87\text{ mm}$, $D = 2(28.87) = 57.74\text{ mm}$, $s = 28.87\text{ mm}$.
>
> **Answer:** $r = 25.00$ mm; $D = 57.74$ mm; $s = 28.87$ mm

> [!question]- Part 2. If the drafter mistakenly picks Inscribed (`I`) with radius $25.00\text{ mm}$, find the resulting across-flats width $F_{\text{wrong}}$ and the undersize error $\Delta F = F - F_{\text{wrong}}$ in mm.
> **Hint**
>
> $F_{\text{wrong}} = 2 R_{\text{wrong}} \cos 30^\circ$ where $R_{\text{wrong}} = r$.
>
> **Work**
>
> $F_{\text{wrong}} = 2(25.00)\cos 30^\circ = 43.30\text{ mm}$; $\Delta F = 50.0 - 43.30 = 6.70\text{ mm}$ ($13.40\%$ undersized).
>
> **Answer:** $F_wrong = 43.30$ mm; $Delta F = 6.699$ mm

### CAD4P3

A circular cover plate cutout has chord length $c = 112.0\text{ mm}$ and circular arc radius $R_{\text{arc}} = 74.0\text{ mm}$. You need to verify the 3-point `ARC` midpoint and arc length.

> [!question]- Part 1. Find the sagitta (arch height) $h$ in mm.
> **Hint**
>
> $h = R_{\text{arc}} - \sqrt{R_{\text{arc}}^2 - (c/2)^2}$.
>
> **Work**
>
> $c/2 = 56.0\text{ mm}$; $h = 74.0 - \sqrt{74.0^2 - 56.0^2} = 25.63\text{ mm}$.
>
> **Answer:** $h = 25.63$ mm

> [!question]- Part 2. Find the included central angle $\theta$ (deg) and true arc length $L_{\text{arc}}$ (mm).
> **Hint**
>
> $\theta = 2\arcsin((c/2)/R_{\text{arc}})$ and $L_{\text{arc}} = R_{\text{arc}}\cdot\theta_{\text{rad}}$.
>
> **Work**
>
> $\theta = 2\arcsin(56.0/74.0) = 98.36^\circ$; $L_{\text{arc}} = (74.0)(1.7167) = 127.03\text{ mm}$.
>
> **Answer:** $theta = 98.36$ deg; $L_arc = 127.03$ mm

### CAD4P4

A circular pipe flange centered at $(X_c, Y_c) = (100.0, 80.0)\text{ mm}$ has $N = 8$ equally spaced bolt holes in a full-circle polar array on pitch circle diameter $\text{PCD} = 160.0\text{ mm}$, with Hole 1 at $\theta_1 = 0.0^\circ$ CCW from $+X$. Separately, a $90^\circ$ shaft shoulder corner receives a Distance-Angle chamfer of $D_1 = 7.0\text{ mm} \times 50^\circ$.

> [!question]- Part 1. Find the polar array angular spacing $\Delta\theta$ (deg) and adjacent bolt-hole chord distance $c_{\text{adj}}$ (mm).
> **Hint**
>
> $R_{\text{pcd}} = \text{PCD}/2$, $\Delta\theta = 360^\circ/N$, and $c_{\text{adj}} = 2R_{\text{pcd}}\sin(\Delta\theta/2)$.
>
> **Work**
>
> $R_{\text{pcd}} = 80.0\text{ mm}$, $\Delta\theta = 360^\circ/8 = 45.00^\circ$, $c_{\text{adj}} = 2(80.0)\sin(45.00^\circ/2) = 61.23\text{ mm}$.
>
> **Answer:** $Delta theta = 45.00$ deg; $c_adj = 61.23$ mm

> [!question]- Part 2. Find the exact center coordinates $(X_1, Y_1)$ of Hole 1 in mm.
> **Hint**
>
> $X_1 = X_c + R_{\text{pcd}}\cos\theta_1$ and $Y_1 = Y_c + R_{\text{pcd}}\sin\theta_1$.
>
> **Work**
>
> $X_1 = 100.0 + 80.0\cos(0.0^\circ) = 180.00\text{ mm}$, $Y_1 = 80.0 + 80.0\sin(0.0^\circ) = 80.00\text{ mm}$.
>
> **Answer:** $X_1 = 180.00$ mm; $Y_1 = 80.00$ mm

> [!question]- Part 3. Find the chamfer second setback $D_2$ (mm) and bevel face length $L_{\text{ch}}$ (mm).
> **Hint**
>
> $D_2 = D_1\tan\theta_{\text{ch}}$ and $L_{\text{ch}} = D_1/\cos\theta_{\text{ch}}$.
>
> **Work**
>
> $D_2 = (7.0)\tan(50^\circ) = 8.34\text{ mm}$; $L_{\text{ch}} = 7.0/\cos(50^\circ) = 10.89\text{ mm}$.
>
> **Answer:** $D_2 = 8.342$ mm; $L_ch = 10.89$ mm

### CAD4P5

A Paper Space layout displays a pump skid ($W_{\text{model}} = 1300\text{ mm} \times H_{\text{model}} = 560\text{ mm}$) through a $1:5$ reduced main viewport and a seal housing ($w_{\text{det}} = 30\text{ mm}$ wide) through a $4:1$ enlarged detail viewport. Target printed text height is $h_{\text{paper}} = 3.5\text{ mm}$.

> [!question]- Part 1. Find the main-view paper footprint $(W_{\text{paper},1}, H_{\text{paper},1})$ and detail-view paper width $W_{\text{paper},2}$ in mm.
> **Hint**
>
> $L_{\text{paper}} = L_{\text{model}} \times \text{RF}$, where $\text{RF}_1 = 1/5$ and $\text{RF}_2 = 4$.
>
> **Work**
>
> $W_{\text{paper},1} = 1300/5 = 260.0\text{ mm}$, $H_{\text{paper},1} = 560/5 = 112.0\text{ mm}$, $W_{\text{paper},2} = (30)(4) = 120.0\text{ mm}$.
>
> **Answer:** $W_paper,1 = 260.0$ mm; $H_paper,1 = 112.0$ mm; $W_paper,2 = 120.0$ mm

> [!question]- Part 2. Find the required non-annotative Model Space text heights $h_{\text{model},1}$ (main view) and $h_{\text{model},2}$ (detail view), plus the plotted height $h_{\text{plotted}}$ if the main-view text appears inside the $4:1$ detail viewport.
> **Hint**
>
> $h_{\text{model}} = h_{\text{paper}}/\text{RF}$; cross-viewport plotted height is $h_{\text{plotted}} = h_{\text{model},1} \times \text{RF}_2$.
>
> **Work**
>
> $h_{\text{model},1} = (3.5)(5) = 17.50\text{ mm}$; $h_{\text{model},2} = 3.5/4 = 0.88\text{ mm}$; $h_{\text{plotted}} = (17.50)(4) = 70.0\text{ mm}$.
>
> **Answer:** $h_model,1 = 17.50$ mm; $h_model,2 = 0.8750$ mm; $h_plotted = 70.00$ mm

### CAD4P6

A line starts at absolute point $(50, 50)\text{ mm}$ and extends by relative polar input `@90<145`. Separately, an open-arc polar array places $N = 6$ equally spaced cooling slots across a total fill angle of $\Delta\theta_{\text{fill}} = 210^\circ$.

> [!question]- Part 1. Find the relative displacement $\Delta X$ and the absolute endpoint coordinates $(X_{\text{end}}, Y_{\text{end}})$ in mm.
> **Hint**
>
> $\Delta X = L\cos\theta$, $X_{\text{end}} = X_0 + \Delta X$, and $Y_{\text{end}} = Y_0 + L\sin\theta$. Watch signs in Quadrants II and III.
>
> **Work**
>
> $\Delta X = (90)\cos(145^\circ) = -73.72\text{ mm}$; $X_{\text{end}} = 50 + (-73.72) = -23.72\text{ mm}$; $Y_{\text{end}} = 50 + (90)\sin(145^\circ) = 101.62\text{ mm}$.
>
> **Answer:** $Delta X = -73.72$ mm; $X_end = -23.72$ mm; $Y_end = 101.62$ mm

> [!question]- Part 2. Find the angular spacing $\Delta\theta_{\text{open}}$ between adjacent slots in the open-arc polar array (deg).
> **Hint**
>
> For an open arc ($\Delta\theta_{\text{fill}} < 360^\circ$), $N$ items create $N - 1$ spaces: $\Delta\theta_{\text{open}} = \Delta\theta_{\text{fill}}/(N - 1)$.
>
> **Work**
>
> $\Delta\theta_{\text{open}} = 210^\circ / (6 - 1) = 42.00^\circ$.
>
> **Answer:** $Delta theta_open = 42.00$ deg


## Terms

> [!question]- CAD4T1. World Coordinate System (WCS) vs. User Coordinate System (UCS)
> **WCS** is the fixed, permanent 3D Cartesian frame in every CAD file with origin $(0,0,0)$, $+X$ right, $+Y$ up, and $+Z$ out. **UCS** is a temporary shifted or rotated local frame aligned to an inclined edge or local datum while leaving the WCS unchanged underneath.

> [!question]- CAD4T2. Object Snap (OSNAP, `F3`) and the running-OSNAP rule for `Nearest`
> **OSNAP** locks the cursor to exact mathematical features (Endpoint, Midpoint, Center, Quadrant, Intersection, Tangent, Perpendicular) with zero gap. Never leave **Nearest** active in running OSNAP because it pulls lines off exact endpoints and creates tiny gaps that break hatching and 3D extrusion.

> [!question]- CAD4T3. Ortho (`F8`), Polar Tracking (`F10`), and Object Snap Tracking (`OTRACK`, `F11`)
> **Ortho (`F8`)** restricts movement to $90^\circ$ increments; **Polar Tracking (`F10`)** snaps along preset angle increments (e.g., $15^\circ, 30^\circ, 45^\circ$) and is mutually exclusive with Ortho; **OTRACK (`F11`)** projects temporary alignment rays from hovered OSNAP points.

> [!question]- CAD4T4. `LINE` vs. `PLINE` (2D Polyline)
> **`LINE`** creates independent straight segments. **`PLINE`** joins straight and circular arc segments into one continuous entity for one-click area/perimeter queries, simultaneous offsets, closed hatch boundaries, CNC cutting paths, and 3D extrusion.

> [!question]- CAD4T5. `POLYGON` creation options: Inscribed (`I`), Circumscribed (`C`), and Edge (`E`)
> **Inscribed (`I`)** places vertices on a circle of radius $R$ (across corners $D = 2R$). **Circumscribed (`C`)** places flat midpoints tangent to radius $r$ (across flats $F = 2r$, used for hex bolt heads and nuts). **Edge (`E`)** sets one side length $s$ directly.

> [!question]- CAD4T6. Window selection (left-to-right) vs. Crossing selection (right-to-left)
> **Window** (drag left-to-right, solid blue box) selects only objects completely enclosed inside the box. **Crossing** (drag right-to-left, dashed green box) selects objects enclosed inside or touched by the box boundary (required for `STRETCH`).

> [!question]- CAD4T7. `ByLayer` discipline and Layer `0` block inheritance
> **`ByLayer`** lets the layer govern color, linetype, and lineweight instead of hard-coded object overrides. Block source geometry drawn on **Layer `0`** with `ByLayer` properties acts like a chameleon and inherits the target layer's properties upon insertion.

> [!question]- CAD4T8. Layer states: `Off`, `Freeze`, `VP Freeze`, `Lock`, and `Defpoints`
> **Off** hides objects but still scans them in regeneration; **Freeze** hides and excludes them from regeneration; **VP Freeze** hides a layer in one Paper Space viewport only; **Lock** blocks edits while keeping OSNAP active; **`Defpoints`** is a fixed No-Plot system layer for dimension points.

> [!question]- CAD4T9. Standard ANSI mechanical section hatch patterns (`ANSI31`, `ANSI32`, `ANSI33`, `ANSI37`)
> **`ANSI31`**: cast iron / general-purpose $45^\circ$ lines; **`ANSI32`**: steel (paired $45^\circ$ lines); **`ANSI33`**: bronze, brass, and copper alloys (alternating solid/dashed); **`ANSI37`**: lead, zinc, white metal, and bearing babbitt (cross-hatched $45^\circ$ grid).

> [!question]- CAD4T10. Plot style tables (`.ctb` vs. `.stb`) and core 2D CAD file formats (`.dwg`, `.dxf`, `.dwt`, `.bak`)
> **`.ctb`** maps ACI screen colors to plotted lineweights; **`.stb`** assigns named plot styles independent of screen color. **`.dwg`** is native binary, **`.dxf`** is open CNC/exchange format, **`.dwt`** is a drawing template, and **`.bak`** is the previous-save backup.


## Theory check

> [!question]- CAD4C1. Why must Model Space geometry always be drawn at $1:1$ full scale, and why must Paper Space layouts always be plotted at $1:1$ (never Fit to Paper)?
> Drawing at $1:1$ preserves exact real-world dimensions for CNC/CAM export, associative dimensions, area queries, and multi-viewport XREFs. Plotting Paper Space at Fit to Paper applies an arbitrary scale distortion (e.g., $1:1.043$) that invalidates the sheet's stated engineering scale.

> [!question]- CAD4C2. With Dynamic Input (`DYNMODE`) enabled, how does CAD interpret bare `110,0`, and what prefix forces an absolute coordinate?
> With Dynamic Input on, bare `110,0` in the on-screen tooltip defaults to **relative** coordinates (`@110,0`). Prefix the entry with `#` (for example, `#20,15`) to force an absolute coordinate.

> [!question]- CAD4C3. Why should you never substitute a NURBS `SPLINE` for a circular fillet or machined arc?
> A NURBS `SPLINE` has continuously varying curvature, so it cannot be dimensioned with a true single radius `R` or machined with a single CNC circular interpolation command (`G02`/`G03`). Use `ARC` or `FILLET` for circular blends.

> [!question]- CAD4C4. What happens if you use a left-to-right blue Window box to select the right edge of a plate inside `STRETCH`?
> Nothing stretches: objects completely enclosed inside the blue Window move rigidly (like `MOVE`). `STRETCH` requires a right-to-left green dashed **Crossing** window so the horizontal top and bottom edges cross the selection box and elongate.

> [!question]- CAD4C5. A drafter builds an M16 bolt block on Layer `M-OBJECT` (blue, thick) and inserts it onto Layer `M-PHANTOM` (purple, thin, phantom). How does the inserted bolt display?
> It stays **blue, thick, and continuous** (locked to `M-OBJECT`). To inherit the target layer's properties on insertion, the block's source geometry must be drawn on **Layer `0`** with properties set to **`ByLayer`**.

> [!question]- CAD4C6. What is the difference between XREF `Attach` and `Overlay`, and which one prevents circular reference loops?
> **`Attach`** propagates nested XREFs into downstream host drawings, risking circular reference loops if two files cross-reference each other. **`Overlay`** displays only in the immediate host drawing, ignores nested levels, and prevents circular loops.

> [!question]- CAD4C7. Why do dashed hidden lines sometimes plot as solid continuous lines in a Paper Space viewport even when they look dashed in Model Space, and what settings fix this?
> `PSLTSCALE` is set to `0` (scaling dashes in Model Space units instead of Paper Space units) or `LTSCALE` mismatches the viewport scale. Setting **`PSLTSCALE = 1`**, **`MSLTSCALE = 1`**, and **`LTSCALE = 1`** keeps physical dash lengths uniform across all viewports.

> [!question]- CAD4C8. Under ASME Y14.5, how does leading-zero suppression in `DIMSTYLE` differ between metric and inch drawings, and what do `DIMASSOC = 2`, `MIRRTEXT = 0`, and `FILLET` with $R = 0$ do?
> Metric retains leading zeros (`0.50`) while inch omits them (`.50`). `DIMASSOC = 2` keeps dimensions linked to geometry, `MIRRTEXT = 0` keeps mirrored text readable, and `FILLET` with $R = 0$ joins two non-parallel lines into a sharp corner.
