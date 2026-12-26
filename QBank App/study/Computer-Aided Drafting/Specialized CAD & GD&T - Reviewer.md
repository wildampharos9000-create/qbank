---
type: reviewer
area: "Machine Design, Materials and Shop Practice"
subject: Computer-Aided Drafting
topic: "Specialized CAD & GD&T"
drill: cad-specialized-cad-and-gdandt
board-subject: MD
tags:
  - computer-aided-drafting
  - reviewer
---

# Specialized CAD & GD&T - Reviewer

> [!abstract] What this lesson asks for
> - Sheet metal bending: K-factor, $BA$, $OSSB$, $BD$, flat blank length, relief cuts, minimum bend radius, and springback.
> - Surfacing: Bezier, B-spline, and NURBS properties, cubic Bezier evaluation, and $G^0$ to $G^3$ continuity.
> - Production prints: 1:1 flat patterns, Weldment Cut Lists, AWS A2.4 welding symbols, and MBD semantic PMI.
> - Advanced GD&T: 3-2-1 DRF, datum targets, MMB datum shift vs. bonus, True Position (+57.1% gain), floating/fixed fasteners, `(P)`, composite position, profile `(U)`, and ASME vs. ISO rules.
> - Data exchange: `STEP AP242`, `IGES`, `Parasolid`, `DXF`, `STL`, `3MF`, translator counts, and STL chordal error.

Full treatment, derivations and every worked step: [[Specialized CAD & GD&T]].

## 1. Terms

- **K-factor ($K$):** Ratio $t/T$ from inside bend face to the inward-shifted neutral axis ($0.33$-$0.40$ soft aluminum, $0.38$-$0.44$ mild steel, $0.42$-$0.46$ stainless; nears $0.50$ for $R \ge 4T$).
- **Sheet metal features:** **Hem** folds an edge $180^{\circ}$ to stiffen lips and remove sharp edges; **Jog** makes two opposing bends for a step offset; **Bend Relief** slots partial bends ($\text{width} \ge T$, $\text{depth} \ge R+T$) to stop tearing; **Springback** ($1^{\circ}$ to $5^{\circ}$ elastic opening) is offset by over-bending or coining. Typical $R_{\min}$: $0.5T$-$1.0T$ mild steel, $2T$-$3T$ 6061-T6 aluminum.
- **Parametric curves:** **Bezier** curves (degree $n$, $n+1$ points) stay inside the convex hull, interpolate endpoints only, and have **global control**; **B-splines** use piecewise spans for **local control**; **NURBS** add weights $w_i > 0$ to represent exact conics and freeform curves in one form.
- **Surface continuity and checks:** $G^0$ (contact, sharp crease, broken Zebra Stripes), $G^1$ (tangent, kinked stripes, circular fillets), $G^2$ (matching curvature $\kappa=1/\rho$, smooth stripes and combs, Class-A panels), $G^3$ (matching $d\kappa/ds$). $C^k$ implies $G^k$. **Knit** stitches patches into a solid; **Thicken** offsets a quilt by $t$; **Draft Analysis** checks mold pull angle.
- **Flat patterns, Cut Lists, and AWS A2.4:** Export 1:1 flat patterns to `.dxf` without borders; bend notes list `UP`/`DOWN`, $\theta$, and $R$. Multibody frames use a **Weldment Cut List** (profile, length, miter angles). In **AWS A2.4**, symbols **below** the reference line are **arrow side**, **above** are **other side**, size is left, length-pitch (`50-150`) is right, circle = all around, flag = field weld, tail = process.

![[cadspec-03-flat-pattern-and-weld-symbol.webp|420]]
*1:1 flat pattern with bend notes and relief notches, and AWS A2.4 welding symbol anatomy. Based on Planchard Ch. 11 and AWS A2.4.*

- **MBD and Semantic PMI (ASME Y14.41):** Annotated 3D solid is the master authority; **semantic PMI** in `STEP AP242` is machine-readable by CMM and CAM software.
- **3-2-1 DRF and Datum Targets:** Locks 6 DOF in precedence order: Primary `A` (3 points: $T_z, R_x, R_y$), Secondary `B` (2 points: $T_y, R_z$), Tertiary `C` (1 point: $T_x$). **Datum Targets** (point `X`, line, hatched area) locate rough castings repeatably.
- **RMB, MMB, and Datum Shift:** **RMB** (default) uses an expanding simulator (zero shift). **MMB `(M)`** uses a fixed virtual-condition gauge; clearance gives **datum shift**, moving the **entire pattern rigidly** without changing hole-to-hole spacing (unlike individual hole **bonus tolerance**).

![[cadspec-04-321-datum-frame-and-targets.webp|420]]
*3-2-1 Datum Reference Frame (6 DOF), datum target symbols, and MMB datum shift vs. individual bonus tolerance. Based on ASME Y14.5-2018 and Cogorno Ch. 4-5.*

- **Position, Composite, Profile `(U)`, and ASME vs. ISO:** Boxed **basic dimensions** define True Position (+57.1% zone area over $\pm$ squares). **Projected Tolerance Zone `(P)`** extends the zone by cover thickness $h$ to prevent tilted-stud binding. **Composite Position** stacks loose pattern location (PLTZF) over tight hole-to-hole control (FRTZF). **Profile `(U)`** states the portion of band $t$ outside material (`0.6 (U) 0.2` = $0.2$ outside, $0.4$ inside). **ASME Y14.5-2018** defaults to Rule #1 (Envelope) with **12 symbols** (Concentricity and Symmetry removed); **ISO 8015/1101** defaults to Independency unless `(E)` is shown and uses `UZ`.
- **Neutral formats:** `STEP AP242` (watertight B-Rep + semantic PMI, best for CNC/FEA), `IGES` (surfaces only, gap-prone), `Parasolid`/`ACIS` (native kernel B-Rep), `DXF` (1:1 2D vectors), `STL` (unitless triangles, shrinks bores by $2e$), `3MF` (watertight mesh with units). **Healing** stitches gaps before CAM/FEA.

## 2. Formulas

**Sheet metal bending** ($T$ thickness, $R$ inside radius, $K$ K-factor, $\theta$ sweep angle in deg, $L_i$ outside legs to apex; for $90^{\circ}$, $OSSB = R + T$):

$$R_n = R + KT, \qquad BA = \frac{\pi}{180},\theta,(R + KT)$$

$$OSSB = (R + T)\tan!\left(\frac{\theta}{2}\right), \qquad BD = 2,OSSB - BA, \qquad L_{\text{flat}} = \sum_{i=1}^{m+1} L_i - \sum_{j=1}^{m} BD_j = \sum L_{\text{straight}} + \sum_{j=1}^{m} BA_j$$

![[cadspec-01-sheet-metal-bend-geometry.webp|420]]
*Press-brake bend cross-section ($R$, $T$, $KT$, $OSSB$) and U-channel flat pattern. Based on Planchard Ch. 11 and Tickoo Ch. 14.*

**Cubic Bezier and NURBS** ($u \in [0,1]$, control points $\mathbf{P}_i$, weights $w_i > 0$; at $u=0.5$, Bernstein weights are $0.125, 0.375, 0.375, 0.125$):

$$\mathbf{P}(u) = (1-u)^3\mathbf{P}_0 + 3u(1-u)^2\mathbf{P}_1 + 3u^2(1-u)\mathbf{P}_2 + u^3\mathbf{P}_3, \qquad \mathbf{P}'(0) = 3(\mathbf{P}_1 - \mathbf{P}_0)$$

$$\mathbf{P}_{\text{NURBS}}(u) = \frac{\sum N_{i,p}(u),w_i,\mathbf{P}_i}{\sum N_{i,p}(u),w_i}$$

![[cadspec-02-nurbs-and-surface-continuity.webp|420]]
*Cubic Bezier control polygon, convex hull, and $G^0$, $G^1$, $G^2$ continuity with curvature combs. Based on Zeid Ch. 4-5 and Planchard Ch. 12.*

**GD&T True Position, fasteners, and MMB shift** ($\Delta x, \Delta y$ CMM offsets, $H_{\text{MMC}}$ smallest hole, $F_{\text{MMC}}$ largest shank, $\text{AME}$ actual mating envelope; external shaft uses $\text{MMB} = B_{\text{MMC}} + t_{\text{geom}}$ and $\text{Shift} = \text{MMB} - \text{AME}$):

$$\frac{A_{\text{circle}}}{A_{\text{square}}} = \frac{\pi}{2} \approx 1.5708\ (+57.1\%), \qquad t_{\text{actual}} = 2\sqrt{(\Delta x)^2 + (\Delta y)^2}$$

$$T_{\text{float}} = H_{\text{MMC}} - F_{\text{MMC}}, \qquad T_1 + T_2 = H_{\text{MMC}} - F_{\text{MMC}}\text{ (fixed; equal split } \tfrac{H_{\text{MMC}} - F_{\text{MMC}}}{2}\text{)}$$

$$\text{MMB}_{\text{bore}} = B_{\text{MMC}} - t_{\text{geom}}, \qquad \text{Shift}_{\text{bore}} = \text{AME} - \text{MMB}_{\text{bore}}$$

![[cadspec-05-true-position-and-fastener-zones.webp|420]]
*Square coordinate vs. circumscribed $\varnothing$ True Position (+57.1% area), and floating vs. fixed fastener with `(P)`. Based on ASME Y14.5-2018 and Cogorno Ch. 8.*

**Translators and STL chordal error** ($N$ systems, radius $R$, facet angle $\phi = 360^{\circ}/n$, sagitta $e$):

$$\text{Direct} = N(N-1), \qquad \text{Neutral} = 2N\text{ (neutral wins for } N \ge 4\text{)}$$

$$e = R!\left(1 - \cos\frac{\phi}{2}\right) \approx \frac{R\phi^2}{8}, \qquad \phi_{\max} = 2\arccos!\left(1 - \frac{e_{\max}}{R}\right), \qquad n_{\min} = \left\lceil\frac{360^{\circ}}{\phi_{\max\text{ (deg)}}}\right\rceil$$

![[cadspec-06-cad-data-exchange-and-stl-chord-error.webp|420]]
*Direct $N(N-1)$ vs. neutral $2N$ translators and STL chordal sagitta $e = R(1 - \cos(\phi/2))$. Based on Zeid Ch. 11.*

## 3. Worked answers

**1. U-channel flat length.** $T=2.0\text{ mm}$, $R=3.0\text{ mm}$, $K=0.40$, two $90^{\circ}$ bends, $L_1=40.0\text{ mm}$, $L_w=100.0\text{ mm}$, $L_2=40.0\text{ mm}$. $$R_n = 3.0\text{ mm} + (0.40)(2.0\text{ mm}) = \boxed{3.80\text{ mm}}$$ $$BA = \frac{\pi}{180}(90^{\circ})(3.80\text{ mm}) = \boxed{5.97\text{ mm}}\ (5.9690\text{ mm})$$ $$OSSB = (3.0\text{ mm} + 2.0\text{ mm})\tan 45^{\circ} = \boxed{5.00\text{ mm}}$$ $$BD = 2(5.00\text{ mm}) - 5.9690\text{ mm} = \boxed{4.03\text{ mm}}\ (4.0310\text{ mm})$$ $$L_{\text{flat}} = 40.0\text{ mm} + 100.0\text{ mm} + 40.0\text{ mm} - 2(4.0310\text{ mm}) = \boxed{171.94\text{ mm}}$$

**2. Cubic Bezier midpoint and tangent.** $\mathbf{P}_0(0,0)$, $\mathbf{P}_1(20,40)$, $\mathbf{P}_2(60,40)$, $\mathbf{P}_3(80,0)\text{ mm}$, $u=0.5$. $$x(0.5) = 0.125(0)+0.375(20)+0.375(60)+0.125(80) = 40.0\text{ mm}$$ $$y(0.5) = 0.125(0)+0.375(40)+0.375(40)+0.125(0) = 30.0\text{ mm} \implies \mathbf{P}(0.5)=\boxed{(40.0,30.0)\text{ mm}}$$ $$x'(0.5) = 15+60+15 = 90.0\text{ mm}, \quad y'(0.5) = 30+0-30 = 0.0\text{ mm} \implies \frac{dy}{dx}=\boxed{0}$$ $$\mathbf{P}'(0) = 3(20,40)\text{ mm} = \boxed{(60.0,120.0)\text{ mm}}, \quad \text{slope} = \frac{120.0}{60.0} = \boxed{2.00}\ (63.43^{\circ})$$

**3. MMB datum shift vs. bonus.** Bore `B` $\varnothing 20.00^{+0.12}_{-0.00}\text{ mm}$, $\perp \varnothing 0.04\text{ (M)}$ to `A`, $\text{AME}B=20.09\text{ mm}$; hole $\varnothing 8.20^{+0.10}{-0.00}\text{ mm}$, `Position | Ø0.16 (M) | A | B (M)`, $H_{\text{act}}=8.26\text{ mm}$. $$\text{MMB}_B = 20.00\text{ mm} - 0.04\text{ mm} = \boxed{19.96\text{ mm}}$$ $$\text{Datum Shift} = 20.09\text{ mm} - 19.96\text{ mm} = \boxed{0.13\text{ mm}}$$ $$t_{\text{bonus}} = 8.26\text{ mm} - 8.20\text{ mm} = \boxed{0.06\text{ mm}}, \quad t_{\text{total}} = 0.16\text{ mm} + 0.06\text{ mm} = \boxed{\varnothing 0.22\text{ mm}}$$

**4. True Position CMM check.** Hole $\varnothing 10.00^{+0.10}_{-0.00}\text{ mm}$, `Position | Ø0.14 (M) | A | B | C`, $H_{\text{act}}=10.04\text{ mm}$, $\Delta x=+0.06\text{ mm}$, $\Delta y=-0.05\text{ mm}$. $$r = \sqrt{(0.06\text{ mm})^2 + (-0.05\text{ mm})^2} = 0.07810\text{ mm}$$ $$t_{\text{actual}} = 2(0.07810\text{ mm}) = \boxed{\varnothing 0.156\text{ mm}}$$ $$t_{\text{allowable}} = 0.140\text{ mm} + (10.04\text{ mm} - 10.00\text{ mm}) = \boxed{\varnothing 0.180\text{ mm}} \implies \boxed{\text{PASS at (M)}}$$

**5. Floating vs. fixed fasteners.** M10 bolt $F_{\text{MMC}}=10.00\text{ mm}$, hole $\varnothing 10.80^{+0.20}_{-0.10}\text{ mm}$ ($H_{\text{MMC}}=10.70\text{ mm}$), cover $16\text{ mm}$ thick. $$T_{\text{float}} = 10.70\text{ mm} - 10.00\text{ mm} = \boxed{\varnothing 0.70\text{ (M)}}\text{ per plate}$$ $$T_{\text{fixed, 50/50}} = \frac{0.70\text{ mm}}{2} = \boxed{\varnothing 0.35\text{ (M)}}\text{ each}$$ $$T_{\text{tapped, 60\%}} = 0.60(0.70\text{ mm}) = \boxed{\varnothing 0.42\text{ (M)}}, \quad T_{\text{clr, 40\%}} = 0.40(0.70\text{ mm}) = \boxed{\varnothing 0.28\text{ (M)}}$$ $$\text{Minimum projected zone on tapped hole} = \boxed{\text{(P) }16}$$

**6. Translators and STL chordal error.** $N=6$ systems; $\varnothing 50.0\text{ mm}$ bore ($R=25.0\text{ mm}$), $e_{\max}=0.02\text{ mm}$. $$\text{Direct} = 6(5) = \boxed{30}, \quad \text{Neutral} = 2(6) = \boxed{12}$$ $$\phi_{\max} = 2\arccos!\left(1 - \frac{0.02\text{ mm}}{25.0\text{ mm}}\right) = \boxed{4.58^{\circ}}\ (4.5840^{\circ})$$ $$n_{\min} = \left\lceil\frac{360^{\circ}}{4.5840^{\circ}}\right\rceil = \boxed{79\text{ facets}}, \quad e_{\text{actual}} = 25.0\text{ mm}\left(1 - \cos\frac{180^{\circ}}{79}\right) = \boxed{0.0198\text{ mm}}$$

## 4. Traps

- **Adding $BA$ to outside legs:** Outside legs double-count the corner by $2,OSSB$; subtract $BD$ from outside dimensions or add $BA$ only to straight flat legs ($L - OSSB$).
- **Included angle vs. sweep angle $\theta$:** A $60^{\circ}$ included V-angle sweeps $\theta = 180^{\circ} - 60^{\circ} = 120^{\circ}$; always use $\theta$ in $BA$ and $OSSB$.
- **Bezier vs. B-spline control:** Bezier edits move the entire curve (global); B-splines and NURBS stay local.
- **$G^1$ fillets vs. Class-A $G^2$:** Circular fillets are $G^1$ (curvature jumps $0 \to 1/R$) with a visible kink; Class-A panels require $G^2$.
- **AWS A2.4 sides:** Below the reference line is arrow side; above is other side.
- **Cut List vs. BOM:** Multibody weldments use a Weldment Cut List (profile lengths and miter angles), in place of an assembly BOM.
- **Missing the factor of 2 in True Position:** Always compute $t_{\text{actual}} = 2\sqrt{\Delta x^2 + \Delta y^2}$ before comparing to a $\varnothing$ tolerance.
- **Adding datum shift to individual bonus:** Bonus relaxes each hole independently; MMB datum shift moves the whole pattern rigidly without relaxing hole-to-hole spacing.
- **Floating formula on tapped holes:** Tapped holes or studs use the fixed fastener formula ($T_1 + T_2 = H_{\text{MMC}} - F_{\text{MMC}}$) plus `(P)`.
- **ASME Y14.5-2018 vs. ISO 8015/1101:** ASME has 12 active symbols (Concentricity and Symmetry removed) and defaults to Rule #1 (Envelope); ISO defaults to Independency unless `(E)` is present.
- **IGES or STL for CNC:** `IGES` drops solid topology and `STL` is unitless triangles; use `STEP AP242` or native `Parasolid` for CAM/FEA.
- **Diameter vs. radius in STL error:** Plug $R = D/2$ into $e = R(1 - \cos(\phi/2))$, round $n_{\min}$ **up**, and note STL stores no units (prefer `3MF`).
