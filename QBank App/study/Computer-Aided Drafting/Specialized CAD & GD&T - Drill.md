---
type: drill-set
generated: drill_to_md
drill: cad-specialized-cad-and-gdandt
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Computer-Aided Drafting
semester: 2nd Year - 1st Semester
topic: "Specialized CAD & GD&T"
companion: "[[Specialized CAD & GD&T - Reviewer]]"
tags:
  - drill
---
# Specialized CAD & GD&T - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Specialized CAD & GD&T - Reviewer]].

## Formulas from memory

> [!question]- CAD7F1. Sheet metal K-factor ($K$) in terms of neutral-axis distance $t$ from the inside bend face and sheet thickness $T$
> $$K = \frac{t}{T}$$ Dimensionless (typically $0.30$ to $0.50$; shifts inward from $0.50$ during plastic press-brake bending).

> [!question]- CAD7F2. Neutral bend radius $R_n$ and Bend Allowance ($BA$) for bend sweep angle $\theta$ (in degrees)
> $$R_n = R + KT, \qquad BA = \frac{\pi}{180}\,\theta\,(R + KT)$$ with $R$ and $T$ in mm (or in) and $\theta$ as the sweep angle in degrees.

> [!question]- CAD7F3. Outside Setback ($OSSB$) for a general bend sweep angle $\theta$ and its simplified form for a $90^{\circ}$ bend
> $$OSSB = (R + T)\tan\!\left(\frac{\theta}{2}\right)$$ For $\theta = 90^{\circ}$, $\tan(45^{\circ}) = 1$, so $OSSB = R + T$.

> [!question]- CAD7F4. Bend Deduction ($BD$) and developed flat blank length $L_{\text{flat}}$ for a multi-bend sheet metal part
> $$BD = 2\,OSSB - BA, \qquad L_{\text{flat}} = \sum_{i=1}^{m+1} L_i - \sum_{j=1}^{m} BD_j$$ Equivalently, $L_{\text{flat}} = \sum L_{\text{flat, straight}} + \sum BA_j$.

> [!question]- CAD7F5. Cubic Bezier curve equation $\mathbf{P}(u)$ for $u \in [0, 1]$ and starting tangent vector $\mathbf{P}'(0)$
> $$\mathbf{P}(u) = (1-u)^3\mathbf{P}_0 + 3u(1-u)^2\mathbf{P}_1 + 3u^2(1-u)\mathbf{P}_2 + u^3\mathbf{P}_3$$ Starting tangent: $\mathbf{P}'(0) = 3(\mathbf{P}_1 - \mathbf{P}_0)$ (at $u = 0.5$, weights are $0.125, 0.375, 0.375, 0.125$).

> [!question]- CAD7F6. NURBS curve equation $\mathbf{P}(u)$ with B-spline basis functions $N_{i,p}(u)$ and rational weights $w_i > 0$
> $$\mathbf{P}(u) = \frac{\sum_{i=0}^{n} N_{i,p}(u)\,w_i\,\mathbf{P}_i}{\sum_{i=0}^{n} N_{i,p}(u)\,w_i}$$ Setting all $w_i = 1$ reduces NURBS to a non-rational B-spline.

> [!question]- CAD7F7. Maximum Material Boundary (MMB) and Datum Shift for an internal datum bore referenced at `(M)`
> $$\text{MMB} = B_{\text{MMC}} - t_{\text{geom}}, \qquad \text{Datum Shift} = \text{AME} - \text{MMB}$$ where $\text{AME}$ is the actual mating envelope of the bore. (For an external shaft, $\text{MMB} = B_{\text{MMC}} + t_{\text{geom}}$ and $\text{Shift} = \text{MMB} - \text{AME}$.)

> [!question]- CAD7F8. Area ratio of a circumscribed circular True Position zone ($D = \sqrt{2}\,s$) to an $s \times s$ square coordinate zone
> $$\frac{A_{\text{circle}}}{A_{\text{square}}} = \frac{\frac{\pi}{4}(\sqrt{2}\,s)^2}{s^2} = \frac{\pi}{2} \approx 1.5708$$ This gives a $+57.1\%$ larger acceptable tolerance zone with zero loss of assembly fit.

> [!question]- CAD7F9. Actual diametral True Position error $t_{\text{actual}}$ from CMM Cartesian offsets $(\Delta x, \Delta y)$
> $$t_{\text{actual}} = 2\sqrt{(\Delta x)^2 + (\Delta y)^2}$$ The hole passes if and only if $t_{\text{actual}} \le t_{\text{MMC}} + t_{\text{bonus}}$ (when `(M)` is specified).

> [!question]- CAD7F10. Floating fastener formula (clearance holes in both mating parts) for positional tolerance $T$ at MMC
> $$T = H_{\text{MMC}} - F_{\text{MMC}}$$ Applied to each mating part at `(M)`, where $H_{\text{MMC}}$ is the smallest clearance hole and $F_{\text{MMC}}$ is the largest fastener diameter.

> [!question]- CAD7F11. Fixed fastener formula (clearance hole mating with a tapped hole or press-fit stud)
> $$T_1 + T_2 = H_{\text{MMC}} - F_{\text{MMC}}$$ Equal 50/50 split gives $T_1 = T_2 = (H_{\text{MMC}} - F_{\text{MMC}})/2$; shop practice often uses 60% tapped / 40% clearance.

> [!question]- CAD7F12. Direct vs. neutral translator counts across $N$ CAD systems, and STL chordal tessellation error (sagitta) $e$
> $$\text{Direct} = N(N-1), \quad \text{Neutral} = 2N; \qquad e = R\!\left(1 - \cos\frac{\phi}{2}\right) \approx \frac{R\phi^2}{8}$$ with $\phi_{\max} = 2\arccos(1 - e_{\max}/R)$ and $n_{\min} = \lceil 360^{\circ}/\phi_{\max\text{ (deg)}} \rceil$.


## Problems with fresh numbers

### CAD7P1

A sheet-metal U-channel bracket is formed from $T = 1.5$ mm mild steel with two $90^{\circ}$ bends, each having inside bend radius $R = 4.0$ mm and K-factor $K = 0.42$. The finished outside dimensions (measured to the outside mold lines) are left flange $L_1 = 40.0$ mm, bottom web $L_w = 130.0$ mm, and right flange $L_2 = 40.0$ mm.

> [!question]- Part 1. Find the Bend Allowance ($BA$) and Bend Deduction ($BD$) for one $90^{\circ}$ bend, in mm.
> **Hint**
>
> $R_n = R + KT$, $BA = (\pi/180)(90)R_n$, $OSSB = R + T$, and $BD = 2\,OSSB - BA$.
>
> **Work**
>
> $R_n = 4.0 + (0.42)(1.5) = 4.630\text{ mm}$; $BA = \frac{\pi}{180}(90)(4.630) = 7.27\text{ mm}$; $OSSB = 4.0 + 1.5 = 5.50\text{ mm}$; $BD = 2(5.50) - 7.27 = 3.73\text{ mm}$.
>
> **Answer:** $BA = 7.273$ mm; $BD = 3.727$ mm

> [!question]- Part 2. Compute the developed flat blank length $L_{\text{flat}}$ in mm.
> **Hint**
>
> $L_{\text{flat}} = L_1 + L_w + L_2 - 2\,BD$.
>
> **Work**
>
> $L_{\text{flat}} = 40.0 + 130.0 + 40.0 - 2(3.727) = 202.55\text{ mm}$.
>
> **Answer:** $L_flat = 202.55$ mm

### CAD7P2

A symmetric aerodynamic fairing profile in the $xy$-plane is defined by a cubic Bezier curve ($n = 3$) with control points $\mathbf{P}_0 = (0, 0)$ mm, $\mathbf{P}_1 = (30, 36)$ mm, $\mathbf{P}_2 = (90, 36)$ mm, and $\mathbf{P}_3 = (120, 0)$ mm.

> [!question]- Part 1. Evaluate the midpoint coordinates $x(0.5)$ and $y(0.5)$ at $u = 0.5$, in mm.
> **Hint**
>
> At $u = 0.5$, the cubic Bernstein weights are $(0.125, 0.375, 0.375, 0.125)$.
>
> **Work**
>
> $x(0.5) = 0.375(30) + 0.375(90) + 0.125(120) = 60.00\text{ mm}$; $y(0.5) = 0.375(36) + 0.375(36) = 27.00\text{ mm}$.
>
> **Answer:** $x(0.5) = 60.00$ mm; $y(0.5) = 27.00$ mm

> [!question]- Part 2. Find the starting slope $dy/dx$ at $u = 0$ and the starting tangent angle $\theta_0$ in degrees.
> **Hint**
>
> $\mathbf{P}'(0) = 3(\mathbf{P}_1 - \mathbf{P}_0)$, so $dy/dx|_{u=0} = y_1/x_1$ and $\theta_0 = \arctan(dy/dx)$.
>
> **Work**
>
> $\mathbf{P}'(0) = (90.0, 108.0)\text{ mm}$; $dy/dx = 108.0/90.0 = 1.200$; $\theta_0 = \arctan(1.200) = 50.19^{\circ}$.
>
> **Answer:** $dy/dx = 1.200$; $theta_0 = 50.19$ deg

### CAD7P3

A flange coupling rests on Primary Datum `A` and locates on a central pilot bore (Secondary Datum `B`) with $B_{\text{MMC}} = 20.00$ mm ($+0.14/-0.00$) and perpendicularity $\varnothing 0.05$ `(M)` to `A`. Four bolt holes with $H_{\text{MMC}} = 6.40$ mm ($+0.12/-0.00$) carry `Position | Ø0.22 (M) | A | B (M)`. On a finished part, pilot bore `B` has an actual mating envelope of $20.10$ mm, and one bolt hole measures $6.43$ mm.

> [!question]- Part 1. Compute Datum `B`'s Maximum Material Boundary ($\text{MMB}_B$) and the available pattern-wide datum shift, in mm.
> **Hint**
>
> For an internal bore, $\text{MMB}_B = B_{\text{MMC}} - t_{\perp}$ and $\text{Shift} = \text{AME}_B - \text{MMB}_B$.
>
> **Work**
>
> $\text{MMB}_B = 20.00 - 0.05 = 19.95\text{ mm}$; $\text{Datum Shift} = 20.10 - 19.95 = 0.15\text{ mm}$.
>
> **Answer:** $MMB_B = 19.95$ mm; $Datum Shift = 0.1500$ mm

> [!question]- Part 2. Compute the individual bonus tolerance and total allowable positional tolerance for the $6.43$ mm bolt hole, in mm.
> **Hint**
>
> $t_{\text{bonus}} = H_{\text{actual}} - H_{\text{MMC}}$ and $t_{\text{total}} = t_{\text{MMC}} + t_{\text{bonus}}$. Do not add datum shift here.
>
> **Work**
>
> $t_{\text{bonus}} = 6.43 - 6.40 = 0.03\text{ mm}$; $t_{\text{total}} = 0.22 + 0.03 = 0.25\text{ mm}$.
>
> **Answer:** $t_bonus = 0.03000$ mm; $t_total = 0.2500$ mm

### CAD7P4

A mounting plate hole sized $\varnothing 10.00$ mm ($+0.12/-0.00$) is controlled by `Position | Ø0.12 (M) | A | B | C`. A CMM measures the finished hole at actual diameter $10.08$ mm with center offsets $\Delta x = +0.06$ mm and $\Delta y = -0.06$ mm from its basic true position.

> [!question]- Part 1. Calculate the radial offset $r$ and the actual diametral True Position error $t_{\text{actual}}$, in mm.
> **Hint**
>
> $r = \sqrt{(\Delta x)^2 + (\Delta y)^2}$ and $t_{\text{actual}} = 2r$.
>
> **Work**
>
> $r = \sqrt{(0.06)^2 + (-0.06)^2} = 0.0849\text{ mm}$; $t_{\text{actual}} = 2(0.0849) = 0.170\text{ mm}$.
>
> **Answer:** $r = 0.08485$ mm; $t_actual = 0.1697$ mm

> [!question]- Part 2. Find the total allowable positional tolerance $t_{\text{allowable}}$ with MMC bonus, in mm.
> **Hint**
>
> $t_{\text{allowable}} = t_{\text{MMC}} + (H_{\text{actual}} - H_{\text{MMC}})$.
>
> **Work**
>
> $t_{\text{bonus}} = 10.08 - 10.00 = 0.080\text{ mm}$; $t_{\text{allowable}} = 0.12 + 0.080 = 0.200\text{ mm}$.
>
> **Answer:** $t_allowable = 0.2000$ mm

### CAD7P5

Two steel plates are bolted together with metric hex bolts having maximum major shank diameter $F_{\text{MMC}} = 12.00$ mm. Clearance holes are drilled to $\varnothing 12.70$ mm ($+0.20/-0.05$).

> [!question]- Part 1. If both plates use clearance holes (floating fastener), find the maximum positional tolerance $T_{\text{float}}$ at MMC on each plate, in mm.
> **Hint**
>
> First find $H_{\text{MMC}} = H_{\text{nom}} - \text{lower tol}$, then $T_{\text{float}} = H_{\text{MMC}} - F_{\text{MMC}}$.
>
> **Work**
>
> $H_{\text{MMC}} = 12.70 - 0.05 = 12.65\text{ mm}$; $T_{\text{float}} = 12.65 - 12.00 = 0.65\text{ mm}$.
>
> **Answer:** $T_float = 0.6500$ mm

> [!question]- Part 2. If the bottom plate is tapped (fixed fastener), find the equal 50/50 split tolerance $T_{\text{eq}}$ per plate and the tapped-hole tolerance $T_{\text{tapped}}$ under a 60/40 split, in mm.
> **Hint**
>
> $T_1 + T_2 = H_{\text{MMC}} - F_{\text{MMC}}$, with $T_{\text{eq}} = T_{\text{float}}/2$ and $T_{\text{tapped}} = 0.60\,T_{\text{float}}$.
>
> **Work**
>
> $T_{\text{eq}} = 0.65/2 = 0.325\text{ mm}$; $T_{\text{tapped}} = 0.60(0.65) = 0.390\text{ mm}$ (leaving $T_{\text{clearance}} = 0.260\text{ mm}$).
>
> **Answer:** $T_eq = 0.3250$ mm; $T_tapped = 0.3900$ mm

### CAD7P6

A manufacturing group operates $N = 5$ distinct CAD, CAM, and FEA packages that exchange 3D models. Separately, a bearing housing with a $\varnothing 70.0$ mm bore is exported to STL with a maximum allowable chordal error $e_{\max} = 0.015$ mm.

> [!question]- Part 1. Find the number of direct pairwise translators ($N_{\text{direct}}$) and single-neutral-format translators ($N_{\text{neutral}}$) needed for the $5$ software packages.
> **Hint**
>
> Direct pairwise $= N(N-1)$; neutral format $= 2N$.
>
> **Work**
>
> $N_{\text{direct}} = 5(5 - 1) = 20$; $N_{\text{neutral}} = 2(5) = 10$.
>
> **Answer:** $N_direct = 20.00$ translators; $N_neutral = 10.00$ translators

> [!question]- Part 2. For the STL bore ($R = 35.0$ mm), compute the maximum central angle $\phi_{\max}$ (in degrees) and minimum circumferential facet count $n_{\min}$ (rounded up to a whole number).
> **Hint**
>
> $\phi_{\max} = 2\arccos(1 - e_{\max}/R)$ and $n_{\min} = \lceil 360^{\circ}/\phi_{\max} \rceil$.
>
> **Work**
>
> $\phi_{\max} = 2\arccos(1 - 0.015/35.0) = 3.36^{\circ}$; $n_{\min} = \lceil 360^{\circ}/3.36^{\circ} \rceil = 108$ facets.
>
> **Answer:** $phi_max = 3.355$ deg; $n_min = 108.0$ facets


## Terms

> [!question]- CAD7T1. K-factor ($K$) and neutral axis shift in press-brake bending
> Dimensionless ratio $K = t/T$ locating the zero-strain neutral axis from the inside bend face; plastic bending shifts it inward below $0.50T$ ($0.33$ to $0.40$ soft aluminum, $0.38$ to $0.44$ mild steel, $0.42$ to $0.46$ stainless).

> [!question]- CAD7T2. Hem, Jog, Bend Relief, and Springback in sheet metal fabrication
> A **Hem** folds an edge $180^{\circ}$ to stiffen lips and remove sharp edges; a **Jog** makes two opposing bends for a step offset; **Bend Relief** slots partial bends ($\text{width} \ge T$, $\text{depth} \ge R + T$) to prevent tearing; **Springback** is $1^{\circ}$ to $5^{\circ}$ elastic opening compensated by over-bending or coining.

> [!question]- CAD7T3. NURBS (Non-Uniform Rational B-Spline)
> A piecewise rational parametric curve/surface defined by control points, scalar weights $w_i > 0$, degree $p$, and a non-uniform knot vector; it represents both exact analytic conics (circles, ellipses) and freeform splines in one math kernel.

> [!question]- CAD7T4. Geometric Continuity levels $G^0$, $G^1$, $G^2$, and $G^3$
> $G^0$: shared boundary contact (sharp crease). $G^1$: collinear unit tangents (circular fillets, reflection kink). $G^2$: equal curvature $\kappa = 1/\rho$ (smooth reflections, Class-A panels). $G^3$: matching rate of change of curvature $d\kappa/ds$.

> [!question]- CAD7T5. Knit Surface, Thicken, Curvature Combs, and Draft Analysis
> **Knit** stitches trimmed surface patches into a watertight quilt (or solid); **Thicken** offsets a quilt by uniform wall thickness $t$; **Curvature Combs** plot spikes proportional to $\kappa = 1/\rho$; **Draft Analysis** color-codes faces by angle to a mold pull direction.

> [!question]- CAD7T6. Weldment Cut List vs. Assembly BOM
> A **Weldment Cut List** tabulates individual structural-steel bodies (profile description, cut length, saw miter angles) inside a single multibody weldment part, whereas an **Assembly BOM** lists separate part files in an assembly.

> [!question]- CAD7T7. Model-Based Definition (MBD) and Semantic PMI (ASME Y14.41)
> **MBD** makes the annotated 3D CAD solid the legal master authority instead of a 2D print; **Semantic PMI** embeds machine-readable tolerances and datums linked to B-Rep faces inside STEP AP242 for direct CMM and CAM parsing.

> [!question]- CAD7T8. 3-2-1 Datum Reference Frame (DRF) and Datum Targets
> A **3-2-1 DRF** locks all 6 DOF in precedence order: Primary `A` (3 points: $T_z, R_x, R_y$), Secondary `B` (2 points: $T_y, R_z$), Tertiary `C` (1 point: $T_x$). **Datum Targets** (point `X`, line, hatched area) define repeatable fixture contacts on rough castings or forgings.

> [!question]- CAD7T9. RMB, MMB, LMB, and Datum Shift
> **RMB** (default) uses an expanding simulator with zero shift. **MMB `(M)`** uses a fixed virtual-condition gauge whose clearance with the actual datum feature gives **Datum Shift**, moving the entire pattern rigidly. **LMB `(L)`** preserves minimum wall thickness.

> [!question]- CAD7T10. Projected Tolerance Zone `(P)`, Composite Position, and Unequally Disposed Profile `(U)`
> **`(P)`** extends a tapped hole's tolerance cylinder above the surface by cover thickness $h$ to prevent tilted-stud binding. **Composite Position** stacks loose pattern location (PLTZF) over tight hole-to-hole control (FRTZF). **`(U)`** states how much of profile band $t$ lies outside material (e.g., `0.6 (U) 0.2` = $0.2$ out, $0.4$ in).


## Theory check

> [!question]- CAD7C1. What happens to the calculated sheet metal blank length if a designer mistakenly enters $K = 0.50$ instead of $K = 0.33$?
> Entering $K = 0.50$ overestimates $R_n = R + KT$, which overestimates Bend Allowance ($BA$), underestimates Bend Deduction ($BD$), and makes the cut flat blank (and finished bent part) too long.

> [!question]- CAD7C2. How does editing one interior control point differ between a Bezier curve and a B-spline/NURBS curve, and why can NURBS represent exact circles?
> A **Bezier curve** has global control (moving one point shifts the whole curve and raises degree with point count), whereas a **B-spline/NURBS** has local control at fixed low degree. NURBS adds rational weights $w_i$ in a polynomial fraction, enabling exact conics and circles.

> [!question]- CAD7C3. On a Zebra Stripes surface plot, reflection bands meet without offset at a seam but bend sharply in a V-shape. What continuity level is present?
> **$G^1$ (Tangent) continuity.** Continuous contact without offset rules out $G^0$ (normals match), while the sharp kink shows a discontinuous jump in curvature across the seam (failing $G^2$).

> [!question]- CAD7C4. Under AWS A2.4, translate a fillet weld symbol placed above the reference line with `8` on the left, `40-120` on the right, and a darkened flag at the bend.
> Place an intermittent $8$ mm fillet weld on the **other side** of the joint (above the line), using $40$ mm weld lengths spaced $120$ mm center-to-center, welded **in the field** (on-site).

> [!question]- CAD7C5. Why can MMB datum shift from `B (M)` never rescue two bolt holes that were drilled too close to each other?
> **Datum shift** translates or rotates the entire pattern together as a single rigid group relative to Datum `B`; it never changes the relative hole-to-hole spacing inside the pattern (only individual hole bonus tolerance relaxes individual holes).

> [!question]- CAD7C6. Why must CMM Cartesian deviations $(\Delta x, \Delta y)$ be multiplied by 2 before comparing to a True Position callout?
> The radial error $r = \sqrt{\Delta x^2 + \Delta y^2}$ is a radius, whereas the GD&T positional tolerance zone $\varnothing t$ is specified as a **diameter**, so $t_{\text{actual}} = 2r$.

> [!question]- CAD7C7. State three concrete differences between ASME Y14.5-2018 and ISO 8015 / ISO 1101.
> 1. ASME defaults to **Rule #1 (Envelope)** unless `(I)` is added; ISO defaults to **Independency** unless `(E)` is added. 2. ASME Y14.5-2018 removed Concentricity and Symmetry (12 symbols); ISO retains them. 3. ASME uses `(U)` (amount outside material) for unequal profile; ISO uses `UZ` (signed zone-center offset).

> [!question]- CAD7C8. Why should you export STEP AP242 (not IGES or STL) for 5-axis CNC machining, and what two pitfalls affect STL for 3D-printed bores?
> **STEP AP242** preserves watertight B-Rep NURBS solids plus semantic PMI, whereas **IGES** drops solid topology (causing surface gaps) and **STL** replaces curves with faceted triangles. STL also stores **no unit header** and inscribed facets shrink circular bores radially by $e = R(1 - \cos(\phi/2))$ (up to $2e$ on diameter).
