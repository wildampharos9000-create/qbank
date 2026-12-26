---
type: reviewer
area: "Machine Design, Materials and Shop Practice"
subject: Engineering Drawing
topic: "Projections, sections & working drawings"
drill: edraw-projections-sections-and-working
board-subject: MD
tags:
  - engineering-drawing
  - reviewer
---

# Projections, sections & working drawings - Reviewer

> [!abstract] What this lesson asks for
> - Align principal views, transfer depth with a 45-degree miter line, and classify surfaces.
> - Select primary or secondary auxiliary views; compute true length, slope, grade, and bearing.
> - Choose development methods and size conical frustum flat patterns.
> - Apply section conventions, unhatched longitudinal features, and conventional breaks.
> - Compare isometric, cavalier, cabinet, and perspective scales.
> - Evaluate chain vs. baseline stack-up, decode thread callouts, and read surface texture and AWS welding symbols.
> - Distinguish detail drawings, assemblies, balloons, BOMs, and ECO revisions.

Full treatment and derivations: [[Projections, sections & working drawings]].

## 1. Terms

- **Orthographic projection:** Parallel projectors strike the projection plane at $90^\circ$. Parallel edges show true length; parallel faces show true size.
- **45-degree miter line:** Transfers depth 1:1 between top and side views. Front/top share width; front/side share height.
- **Surface classes:** **Normal** (true size in 1 view, edge in 2); **inclined** (edge in 1, foreshortened in 2); **oblique** (foreshortened in all 3).
- **Auxiliary views:** **Primary** projects off an inclined face's edge view. **Secondary** projects off an oblique face's edge view (found via a true-length line).
- **Bearing, slope, dihedral angle:** **Bearing** is the horizontal top-view angle from N/S toward E/W. **Slope** is read in a true-length elevation view. **Dihedral angle** appears where two planes' intersection shows as a point view.
- **Development methods:** **Parallel-line** for prisms/cylinders (seam at shortest element); **radial-line** for pyramids/cones; **triangulation** for transitions. Non-developable double-curved surfaces use **gores** or **zones**.
- **Section types:** **Full** (straight cut); **half** (quarter removed, centerline divider, no exterior hidden lines); **offset** (stepped cut, no line at $90^\circ$ bends); **broken-out** (freehand short-break cutaway, no cutting-plane line); **revolved** (rotated $90^\circ$ in place); **removed** (placed elsewhere, labelled); **aligned** (odd holes/spokes rotated into alignment).
- **Unhatched rules and breaks:** Reverse $45^\circ$ hatching on mating parts. Leave shafts, axles, pins, keys, rivets, bolts, nuts, studs, washers, bearings, gear teeth, spokes, and thin ribs/webs **unhatched** longitudinally. Breaks: S-curve (solid shaft), double S-curve (hollow pipe), zigzag (wood).
- **Dimensioning rules:** **Unidirectional** (ASME Y14.5) reads horizontally; **aligned** (ISO 129) reads from bottom/right. Clear outline by $10\text{ mm}$; space rows $6\text{ mm}$; arrowheads $3:1$.
- **Thread views:** **Simplified** (minor-diameter lines; ISO $270^\circ$ end circle); **schematic** (alternating crest/root lines); **detailed** (actual $60^\circ$ V-profile, $\varnothing\ge 25\text{ mm}$).
- **Surface texture (ASME B46.1 / ISO 1302):** Open V = any process; closed triangle = machining required; circle in V = no material removal. Number above V is $R_a$ ($\mu\text{m}$ or $\mu\text{in}$).
- **AWS A2.4 welding symbol:** **Below** reference line = **arrow side**; **above** = **other side**. Circle at bend = weld-all-around; flag = field weld. Size left, length/pitch right.
- **Working drawings:** **Detail** drawings specify one part per sheet. **Assemblies** show fitted position, envelope/mounting dims, numbered balloons, and a **BOM** above the title block. Post-release changes use an **ECO** in the upper-right Revision Block.

![[ed2-01-multiview-miter-and-surfaces.webp|420]]
*Third-angle multiview alignment with shared dimensions and 45-degree miter line. Section 1.2.*

![[ed2-04-section-types-and-conventions.webp|420]]
*Half section, offset section, unhatched rib, and cylindrical S-breaks. Section 4.2.*

## 2. Formulas

### Orthographic and Descriptive Geometry

$$L_{\text{top}}=L\cos\theta,\quad L_{\text{side}}=L\sin\theta$$ $$H=\sqrt{\Delta x^2+\Delta y^2},\quad TL=\sqrt{H^2+\Delta z^2},\quad \tan\alpha=\frac{\Delta z}{H}$$

- $L$: true inclined length (mm); $\theta$: tilt from horizontal (deg); $\Delta x,\Delta y,\Delta z$: coordinate diffs (m or mm); $\text{Grade}=(\Delta z/H)\times 100\%$; bearing $\beta=\arctan(|\Delta x/\Delta y|)$ in top view.

![[ed2-02-auxiliary-view-and-true-length.webp|420]]
*Primary depth auxiliary view with H/F and F/1 folding lines, plus true-length triangle. Section 2.1.*

### Sheet-Metal Developments

$$L_{\text{cyl}}=\pi D,\quad H_{\text{full}}=\frac{h R_1}{R_1-R_2},\quad s=\sqrt{R^2+H^2}$$ $$\theta=360^\circ!\left(\frac{R_1}{s_1}\right),\quad c_{\text{outer}}=2s_1\sin!\left(\frac{\theta}{2}\right),\quad A_{\text{lat}}=\pi(R_1+R_2)(s_1-s_2)$$

- $D$: cylinder dia (mm); $h$: frustum height; $R_1,R_2$: base/top radii; $s_1,s_2$: virtual-apex slant radii (mm); $\theta$: sector angle (deg); $A_{\text{lat}}$: lateral area ($\text{mm}^2$).

![[ed2-03-cone-cylinder-developments.webp|420]]
*Truncated cylinder parallel-line layout and conical frustum radial-line layout. Section 3.2.*

### Pictorial Scales and Tolerance Stack-Up

$$k_{\text{iso}}=\sqrt{\frac{2}{3}}\approx 0.8165,\quad \frac{1}{k_{\text{iso}}}=\sqrt{\frac{3}{2}}\approx 1.2247,\quad D_{\text{cav}}=D,\quad D_{\text{cab}}=0.5D$$

- Isometric axes sit $120^\circ$ apart ($30^\circ$ from horizontal). Isometric drawings use 1:1 scale ($1.2247\times$ larger than true isometric projections).
- Worst-case bilateral stack-up ($\pm t$ per link): chain $=nt$; baseline from datum $=t$; baseline between two features $=2t$.

![[ed2-05-pictorial-projections-comparison.webp|420]]
*Bored block in isometric drawing, cabinet vs. cavalier oblique, and two-point perspective. Section 5.3.*

### Screw Threads ($60^\circ$ ISO Metric and Unified)

$$L=nP,\quad P_{\text{Unified}}=\frac{1}{\text{TPI}},\quad H_{\text{th}}=\frac{\sqrt{3}}{2}P$$ $$d_2=d-0.75H_{\text{th}},\quad d_1=d-1.25H_{\text{th}},\quad D_{\text{tap}}\approx d-P$$

- $n$: starts; $P$: pitch (mm or in.); $d,d_2,d_1$: major, pitch, minor diameters; $D_{\text{tap}}$: 75% engagement tap drill.
- Unified: `A` = external, `B` = internal. ISO metric: lowercase (`6g`) = external, uppercase (`6H`) = internal.

![[ed2-07-thread-representations-and-symbols.webp|420]]
*Thread views, metric callout, surface finish, and AWS welding symbol. Section 7.3.*

## 3. Worked answers

**1. Inclined bracket** ($L=80.0\text{ mm}$, $\theta=35^\circ$, hole $d=20.0\text{ mm}$):

- $L_{\text{top}}=80.0\cos 35^\circ=\boxed{65.53\text{ mm}}$; $L_{\text{side}}=80.0\sin 35^\circ=\boxed{45.89\text{ mm}}$
- Top ellipse: $20.00\times(20.0\cos 35^\circ)=\boxed{20.00\times 16.38\text{ mm}}$
- Side ellipse: $20.00\times(20.0\sin 35^\circ)=\boxed{20.00\times 11.47\text{ mm}}$

**2. Oblique conduit** ($A(0,0,0)$ to $B(4.0\text{ E}, 3.0\text{ N}, 2.5\text{ Up})\text{ m}$):

- $H=\sqrt{4.0^2+3.0^2}=\boxed{5.00\text{ m}}$; $TL=\sqrt{5.00^2+2.50^2}=\boxed{5.59\text{ m}}$
- $\alpha=\arctan(2.50/5.00)=\boxed{26.57^\circ}$; $\text{Grade}=(2.50/5.00)\times 100\%=\boxed{50.0\%}$
- $\beta=\arctan(4.0/3.0)=53.13^\circ\implies\boxed{\text{N }53.13^\circ\text{ E}}$

**3. Conical reducer** ($D_1=300\text{ mm}$, $D_2=150\text{ mm}$, $h=200\text{ mm}$):

- $R_1=150.0\text{ mm}$, $R_2=75.0\text{ mm}$
- $H_{\text{full}}=200(150.0)/(150.0-75.0)=400.0\text{ mm}$; $H_{\text{top}}=200.0\text{ mm}$
- $s_1=\sqrt{150.0^2+400.0^2}=\boxed{427.20\text{ mm}}$; $s_2=\sqrt{75.0^2+200.0^2}=\boxed{213.60\text{ mm}}$
- $\theta=360^\circ(150.0/427.200)=\boxed{126.40^\circ}$
- $c_{\text{outer}}=2(427.200)\sin 63.202^\circ=\boxed{762.64\text{ mm}}$
- $A_{\text{lat}}=\pi(150.0+75.0)(213.600)=\boxed{150{,}985\text{ mm}^2\ (0.1510\text{ m}^2)}$

**4. Block pictorials** ($80.0\times 50.0\times 40.0\text{ mm}$):

- True isometric ($k=0.81650$): $\boxed{65.32\times 40.82\times 32.66\text{ mm}}$
- Isometric drawing ($1:1$): $\boxed{80.00\times 50.00\times 40.00\text{ mm}}$
- Cavalier ($1:1$ depth): $\boxed{80.00\times 50.00\times 40.00\text{ mm}}$
- Cabinet ($1:2$ depth): $\boxed{80.00\times 50.00\times 20.00\text{ mm}}$

**5. Four-hole bar stack-up** (holes at $20,50,80,110\text{ mm}$; $\pm 0.15\text{ mm}$ each):

- Chain datum-to-$D$: $110.00\pm 4(0.15)=\boxed{110.00\pm 0.60\text{ mm}}$ (band $1.20\text{ mm}$)
- Chain $C$-to-$D$: $\boxed{30.00\pm 0.15\text{ mm}}$ (band $0.30\text{ mm}$)
- Baseline datum-to-$D$: $\boxed{110.00\pm 0.15\text{ mm}}$ (band $0.30\text{ mm}$)
- Baseline $C$-to-$D$: $30.00\pm 2(0.15)=\boxed{30.00\pm 0.30\text{ mm}}$ (band $0.60\text{ mm}$)

**6. Thread callouts and tap drills**:

- `M16 × 2 - 6g`: external metric, $d=16.0\text{ mm}$, $P=2.0\text{ mm}$, $H_{\text{th}}=0.86603(2.0)=1.732\text{ mm}$
- $d_2=16.0-0.75(1.7321)=\boxed{14.70\text{ mm}}$; $d_1=16.0-1.25(1.7321)=\boxed{13.83\text{ mm}}$
- $D_{\text{tap,metric}}\approx 16.0-2.0=\boxed{14.0\text{ mm}}$
- `1/2 - 13 UNC - 2B`: internal Unified coarse, $d=0.500\text{ in.}$, $P=1/13=\boxed{0.07692\text{ in.}}$
- $D_{\text{tap,inch}}\approx 0.500-0.07692=0.4231\text{ in.}\to\boxed{27/64\text{ in.}\ (0.4219\text{ in.})}$

## 4. Traps

- **Inclined vs. oblique:** Inclined shows an edge in one principal view (primary auxiliary); oblique never does (secondary auxiliary).
- **Grade denominator:** Grade is $\Delta z/H\times 100\%$ over horizontal run $H$, never true length $TL$.
- **Cone frustum apex and radius:** Measure $s_1,s_2$ from the virtual apex, never height $h$. Use radius $R_1$, not diameter $D_1$, in $\theta=360^\circ(R_1/s_1)$.
- **Longitudinal sectioning:** Never hatch shafts, bolts, nuts, keys, pins, bearings, gear teeth, spokes, or thin ribs/webs cut lengthwise. Hatch them only transversely.
- **Section dividers:** No visible line at offset cutting-plane bends. Divide a half section with a centerline, and omit exterior hidden lines.
- **Isometric and oblique scales:** True isometric scales by $0.8165$; isometric drawing uses 1:1 ($1.2247\times$ larger). Cavalier uses 1:1 depth; cabinet uses 1:2.
- **Dimensioning rules:** Never dimension to hidden lines; put repeated values in parentheses `(110)`. Use $\varnothing$ for full circles/holes, $R$ for arcs $<180^\circ$.
- **Thread letters and weld sides:** Unified `A` = external, `B` = internal; ISO lowercase (`6g`) = external, uppercase (`6H`) = internal. AWS A2.4: **below** line = arrow side; **above** = other side. (ISO 2553 System A uses solid line = arrow side, dashed line = other side.)
- **Assemblies:** Keep machining detail dims off assembly drawings; show envelope/mounting dims and balloons tied to the BOM.
