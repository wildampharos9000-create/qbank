---
type: reviewer
area: "Machine Design, Materials and Shop Practice"
subject: Computer-Aided Drafting
topic: "2D CAD fundamentals"
drill: cad-2d-cad-fundamentals
board-subject: MD
tags:
  - computer-aided-drafting
  - 2d-cad
  - reviewer
---

# 2D CAD fundamentals - Reviewer

> [!abstract] What this lesson asks for
> - Convert between absolute, relative Cartesian (`@dX,dY`), and relative polar (`@L<theta`) coordinates and closing vectors.
> - Distinguish `LINE`, `PLINE`, `POLYGON` (Inscribed vs. Circumscribed), `ARC`, and `SPLINE`.
> - Apply `MOVE`, `COPY`, `ROTATE`, `MIRROR`, `SCALE`, `STRETCH`, `FILLET`, `CHAMFER`, and `ARRAY` with Window vs. Crossing selection.
> - Organize layers (`ByLayer`, `Off`, `Freeze`, `Lock`, `VP Freeze`, `Defpoints`), `LTSCALE`, hatches (`ANSI31` to `ANSI37`), and `DIMSTYLE`.
> - Manage blocks, Layer `0` inheritance, attributes, and XREFs (`Attach` vs. `Overlay`).
> - Compute Paper Space viewport scales, paper footprints, and Model Space text heights; distinguish `.ctb` vs. `.stb`.

Full treatment, derivations and every worked step: [[2D CAD fundamentals]].

## 1. Terms

- **WCS:** Fixed 3D Cartesian frame in every CAD file; origin $(0,0,0)$, $+X$ right, $+Y$ up, $+Z$ out. Angles run CCW from $+X$.
- **UCS:** Temporary shifted or rotated local coordinate frame for inclined edges; leaves WCS unchanged.
- **Coordinate entry:** `X,Y` (absolute), `@dX,dY` (relative Cartesian), `@L<theta` (relative polar), and Direct Distance Entry. With `DYNMODE` on, bare `X,Y` is relative unless prefixed with `#`.
- **OSNAP (`F3`):** Locks to exact geometry (Endpoint, Midpoint, Center, Quadrant, Intersection, Tangent, Perpendicular). Leave `Nearest` off in running OSNAP.
- **Drafting aids:** Ortho (`F8`) locks to $90^\circ$ increments; Polar Tracking (`F10`) snaps to angle steps (mutually exclusive with Ortho); `OTRACK` (`F11`) projects rays from OSNAP points.
- **`LINE` vs. `PLINE`:** `LINE` makes separate segments. `PLINE` joins straight and arc segments into one entity for area queries, offsets, hatches, CNC paths, and 3D extrusion.
- **`POLYGON`:** Inscribed (`I`) places vertices on circle radius $R$ (across corners $D=2R$). Circumscribed (`C`) puts flats tangent to radius $r$ (across flats $F=2r$, used for nuts and bolt heads). Edge (`E`) sets side length directly.
- **`ARC` and `SPLINE`:** Default `ARC` draws CCW; in Start-End-Radius mode, positive radius gives the minor arc ($<180^\circ$) and negative gives the major arc ($>180^\circ$). `SPLINE` stores NURBS curves for freeform contours, not circular fillets.
- **Window vs. Crossing:** Left-to-right (blue Window) selects fully enclosed objects only. Right-to-left (green dashed Crossing) selects enclosed plus touched objects. `STRETCH` requires Crossing.
- **Modify commands:** `MIRRTEXT = 0` keeps mirrored text readable. `FILLET` with $R=0$ makes a sharp corner. `CHAMFER` bevels by Distance-Distance or Distance-Angle. `ARRAYRECT`, `ARRAYPOLAR`, and `ARRAYPATH` build associative patterns.
- **Layer states:** `ByLayer` lets each layer govern color, linetype, and lineweight. `Off` hides objects but still scans them. `Freeze` hides and excludes them from regeneration. `VP Freeze` hides in one viewport only. `Lock` blocks edits while keeping OSNAP active. `Defpoints` is fixed No-Plot.
- **ISO 13567 & linetypes:** Layer naming uses `Agent-Element-Presentation` (e.g., `M-PIPE-H`). Set `PSLTSCALE = 1`, `MSLTSCALE = 1`, and `LTSCALE = 1` for uniform dashed paper lengths across viewports.
- **Section hatches:** `ANSI31` (cast iron / general $45^\circ$), `ANSI32` (steel), `ANSI33` (bronze, brass, copper), `ANSI37` (lead, zinc, white metal, babbitt). Keep Associative Hatch ON.
- **Annotation & `DIMSTYLE`:** `MTEXT` supports `%%C` ($\varnothing$), `%%D` ($^\circ$), and `%%P` ($\pm$). Keep `DIMASSOC = 2`. Under ASME Y14.5, metric keeps leading zeros (`0.50`); inch drops them (`.50`).
- **Blocks & XREFs:** Draw block geometry on Layer `0` (`ByLayer`) so instances inherit the target layer. `BLOCK` stores internally; `WBLOCK` exports a `.dwg`. Dynamic blocks pair parameters with actions; `ATTDEF` holds data for `DATAEXTRACTION`. XREF `Attach` propagates nested files (risking circular loops); `Overlay` stops nesting.
- **Model vs. Paper Space:** Model Space holds parts at $1:1$. Paper Space holds the sheet at $1:1$ with locked viewports (`MVIEW`, `Display Locked = Yes`, border on No-Plot layer `G-VPORT`).
- **Plot styles & files:** `.ctb` maps ACI screen color to lineweight; `.stb` maps named styles independent of color. `.dwg` is native binary, `.dxf` is open CNC/exchange, `.dwt` is a template, and `.bak` is the previous-save backup.

![[cad2d-01-coordinates-and-osnap.webp|420]]
*WCS, rotated local UCS, mixed coordinate path, and running OSNAP markers. Bethune Ch. 2 and Omura Ch. 3.*

![[cad2d-02-primitives-and-polygons.webp|420]]
*Closed `PLINE` vs. separate `LINE` segments, NURBS `SPLINE`, and Inscribed vs. Circumscribed hexagon. Bethune Ch. 3.*

![[cad2d-03-modify-transforms-and-arrays.webp|420]]
*Window vs. Crossing selection for `STRETCH`, `FILLET` vs. `CHAMFER`, and 6-bolt polar array. Bethune Ch. 4.*

![[cad2d-05-dimstyle-and-hatch-anatomy.webp|420]]
*`DIMSTYLE` geometry parameters and standard ANSI section hatch patterns. ASME Y14.2 and Bethune Ch. 6 to 7.*

![[cad2d-06-blocks-and-xref-hierarchy.webp|420]]
*Layer `0` block inheritance and XREF Attach vs. Overlay nesting. Omura Ch. 4 and Ch. 15.*

![[cad2d-07-model-vs-paper-space-viewports.webp|420]]
*Model Space $1:1$ parts mapped to an ISO A3 Paper Space layout with $1:5$ and $2:1$ viewports. ISO 5455 and Omura Ch. 16.*

## 2. Formulas

$$\Delta X = L\cos\theta, \qquad \Delta Y = L\sin\theta$$

$$X_k = X_{k-1} + \Delta X, \qquad Y_k = Y_{k-1} + \Delta Y, \qquad L = \sqrt{(X_1-X_n)^2 + (Y_1-Y_n)^2}$$

$$r = R\cos\left(\frac{180^\circ}{n}\right), \qquad s = 2R\sin\left(\frac{180^\circ}{n}\right) = 2r\tan\left(\frac{180^\circ}{n}\right)$$

$$h = R_{\text{arc}} - \sqrt{R_{\text{arc}}^2 - (c/2)^2}, \qquad L_{\text{arc}} = R_{\text{arc}},\theta_{\text{rad}}, \qquad \theta = 2\arcsin\left(\frac{c/2}{R_{\text{arc}}}\right)$$

$$\Delta\theta = \frac{360^\circ}{N} \text{ (full)}, \qquad \Delta\theta = \frac{\Delta\theta_{\text{fill}}}{N-1} \text{ (open arc)}, \qquad c_{\text{adj}} = 2R_{\text{pcd}}\sin\left(\frac{\Delta\theta}{2}\right)$$

$$D_2 = D_1\tan\theta, \qquad L_{\text{ch}} = \frac{D_1}{\cos\theta}$$

$$L_{\text{paper}} = L_{\text{model}} \times \text{RF}, \qquad h_{\text{model}} = \frac{h_{\text{paper}}}{\text{RF}}$$

- $L$: length ($\text{mm}$ or $\text{in.}$); $\theta$: CCW angle from $+X$ ($^\circ$).
- $n$: side count; $R$: circumradius (Inscribed, $D=2R$); $r$: apothem (Circumscribed, $F=2r$); $s$: side ($\text{mm}$). Hexagon: $F/D = \sqrt{3}/2 \approx 0.8660$.
- $h$: sagitta; $R_{\text{arc}}$: radius; $c$: chord ($\text{mm}$).
- $N$: item count; $R_{\text{pcd}} = \text{PCD}/2$ ($\text{mm}$); $c_{\text{adj}}$: adjacent hole chord ($\text{mm}$).
- $D_1, D_2$: chamfer setbacks ($90^\circ$ corner); $L_{\text{ch}}$: bevel length ($\text{mm}$).
- $\text{RF} = L_{\text{paper}}/L_{\text{model}}$: ISO 5455 scale ($1:1, 1:2, 1:5, 1:10, 1:20, 2:1, 5:1$). Reduced $1:n$ gives $h_{\text{model}}=n,h_{\text{paper}}$; enlarged $n:1$ gives $h_{\text{model}}=h_{\text{paper}}/n$. Metric paper text height: $2.5$ to $3.5\text{ mm}$.

## 3. Worked answers

### 1. Mixed coordinate bracket profile

Given: $P_1=(20,15)\text{ mm}$; steps `@110,0`, `@60<90`, `@50<150`, `@-40,0`, close to $P_1$.

- $P_2 = (130.00,;15.00)\text{ mm}$
- $P_3 = (130.00,;75.00)\text{ mm}$
- $P_4 = (130+50\cos 150^\circ,;75+50\sin 150^\circ) = (86.70,;100.00)\text{ mm}$
- $P_5 = (86.6987-40,;100.00) = (46.70,;100.00)\text{ mm}$
- $\Delta X = -26.6987\text{ mm}$, $\Delta Y = -85.0000\text{ mm}$
- $L_{51} = \sqrt{(-26.6987)^2+(-85)^2} = 89.09\text{ mm}$
- $\theta_{51} = 180^\circ + \arctan(85/26.6987) = 252.56^\circ$
- $P = 110+60+50+40+89.0945 = 349.09\text{ mm}$
- $\boxed{\text{@-26.70,-85.00} \text{ or } \text{@89.09<252.56};; P=349.09\text{ mm};; A=7674.04\text{ mm}^2}$

### 2. M24 hexagonal nut and arc cutout

Given: $F=36.0\text{ mm}$ ($n=6$); chord $c=80.0\text{ mm}$, $R_{\text{arc}}=50.0\text{ mm}$.

- Circumscribed (`C`): $r = 36.0/2 = 18.00\text{ mm}$
- $R = 18.00/\cos 30^\circ = 20.7846\text{ mm}$, $D = 41.57\text{ mm}$, $s = 20.78\text{ mm}$
- Wrong Inscribed (`I`): $F_{\text{wrong}} = 2(18.0)\cos 30^\circ = 31.18\text{ mm}$ ($4.82\text{ mm}$ or $13.40\%$ undersized)
- $h = 50 - \sqrt{50^2-40^2} = 20.00\text{ mm}$
- $\theta = 2\arcsin(40/50) = 106.26^\circ$
- $L_{\text{arc}} = 50(106.2602^\circ \times \pi/180^\circ) = 92.73\text{ mm}$
- $\boxed{\text{C}, r=18.00\text{ mm}, D=41.57\text{ mm};; h=20.00\text{ mm}, \theta=106.26^\circ, L_{\text{arc}}=92.73\text{ mm}}$

### 3. Six-bolt polar array and chamfer

Given: Center $(100,100)\text{ mm}$, $N=6$, $\text{PCD}=160.0\text{ mm}$, $\theta_1=30^\circ$; chamfer $8.0\text{ mm}\times 30^\circ$.

- $R_{\text{pcd}}=80.0\text{ mm}$, $\Delta\theta=360^\circ/6=60.0^\circ$
- $H_1(30^\circ)=(169.28,140.00)$, $H_2(90^\circ)=(100.00,180.00)$, $H_3(150^\circ)=(30.72,140.00)\text{ mm}$
- $H_4(210^\circ)=(30.72,60.00)$, $H_5(270^\circ)=(100.00,20.00)$, $H_6(330^\circ)=(169.28,60.00)\text{ mm}$
- $c_{\text{adj}} = 2(80.0)\sin 30^\circ = 80.00\text{ mm}$
- $D_2 = 8.0\tan 30^\circ = 4.62\text{ mm}$, $L_{\text{ch}} = 8.0/\cos 30^\circ = 9.24\text{ mm}$
- $\boxed{\Delta\theta=60.0^\circ;; c_{\text{adj}}=80.00\text{ mm};; D_2=4.62\text{ mm};; L_{\text{ch}}=9.24\text{ mm}}$

### 4. ISO A3 multi-viewport layout and text height

Given: A3 ($420\times 297\text{ mm}$), margins $20\text{ mm}$ left, $10\text{ mm}$ others; main $1200\times 720\text{ mm}$ in $260\times 180\text{ mm}$; detail $45\times 30\text{ mm}$ at $2:1$; $h_{\text{paper}}=3.0\text{ mm}$.

- Field: $(420-20-10)\times(297-10-10) = 390.0\times 277.0\text{ mm}$
- $\text{RF}_{\max} = \min(260/1200,,180/720) = 0.2167 \to$ standard $1:5$ ($\text{RF}_1=0.20$)
- Main paper size: $240.0\times 144.0\text{ mm}$; detail ($2:1$): $90.0\times 60.0\text{ mm}$
- $h_{\text{model},1} = 3.0/0.20 = 15.0\text{ mm}$; $h_{\text{model},2} = 3.0/2.0 = 1.5\text{ mm}$
- Main text in $2:1$ viewport: $15.0\times 2.0 = 30.0\text{ mm}$ ($10\times$ oversized)
- $\boxed{390\times 277\text{ mm field};; 1:5\text{ main};; h_{\text{model},1}=15.0\text{ mm},; h_{\text{model},2}=1.5\text{ mm}}$

## 4. Traps

- **Scaling Model Space:** Always draw at $1:1$; scale only inside Paper Space viewports.
- **Plotting "Fit to Paper":** Destroys true scale. Always plot layouts at $1:1$.
- **Inscribed vs. Circumscribed hexagon:** Nuts and bolt heads use across flats ($F$), requiring Circumscribed (`C`), $r=F/2$. Inscribed (`I`) shrinks width by $13.4\%$.
- **Running `Nearest` OSNAP:** Creates tiny endpoint gaps that break hatching and 3D extrusion.
- **Window in `STRETCH`:** Left-to-right moves objects rigidly; `STRETCH` needs right-to-left Crossing.
- **Closing-vector quadrant:** Add $180^\circ$ (QII/QIII) or $360^\circ$ (QIV) to $\arctan(\Delta Y/\Delta X)$.
- **Enlarged-view text height:** A $2:1$ detail needs *smaller* Model Space text ($h_{\text{paper}}/2$).
- **PCD vs. radius:** Use $R_{\text{pcd}}=\text{PCD}/2$. On 6 holes, adjacent chord equals $R_{\text{pcd}}$.
- **Block Layer `0` & `Defpoints`:** Put block internals on Layer `0` (`ByLayer`) so instances inherit target layers. Never draw parts on `Defpoints` (No-Plot).
- **Overrides & fake text:** Object overrides break CTB plots; typed fake dimensions corrupt CNC data. Keep `DIMASSOC = 2`.
- **Splines & XREF `Attach`:** Use `ARC`/`FILLET` for circular CNC arcs (`G02`/`G03`). Use XREF `Overlay` to prevent circular loops.
- **Leading zero (ASME Y14.5):** Metric keeps it (`0.50`); decimal inch drops it (`.50`).
