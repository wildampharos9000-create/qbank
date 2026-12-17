---
type: reading-pack
area: "Machine Design, Materials and Shop Practice"
subject: Engineering Drawing
topic: "Industrial Design Sketching, Exploded Technical Illustrations, and Patent Drawings (optional)"
subtopic:
  - Industrial Design Sketching
  - Perspective Geometry and Ellipses
  - Surface Shading and Line Weight
  - Exploded Technical Illustrations
  - Patent Drawing Standards
concepts:
  - cone of vision and station point placement
  - perspective ellipse minor-axis alignment
  - line-weight hierarchy and cross-contour sketching
  - 45-degree upper-left light and value zones
  - isometric explosion axes and trail lines
  - fastener stack ordering and BOM ballooning
  - USPTO 37 CFR 1.84, WIPO PCT Rule 11.13, and IPOPHL Rule 414
  - two-thirds photographic reduction legibility
  - utility versus design patent broken-line conventions
sources:
  - "Eissen & Steur, Sketching: Drawing Techniques for Product Designers, Ch. 1-4"
  - "Giesecke et al., Technical Drawing with Engineering Graphics, 15th ed., Ch. 5, 10, 14"
  - "French, Vierck & Foster, Engineering Drawing and Graphic Technology, 14th ed., Ch. 11, 14"
  - "USPTO 37 CFR 1.84 & 1.152; WIPO PCT Rule 11.5, 11.6, 11.13; IPOPHL Memorandum Circular 2022 Rule 414"
  - "ASME Y14.3, ASME Y14.100, ISO 128, ISO 5456-3, ISO 5456-4"
status: unread
board-subject: MD
tags:
  - engineering-drawing
  - reading-pack
  - optional
needs:
  - "[[Projections, sections & working drawings]]"
---
# Industrial design sketching, exploded technical illustrations, and patent drawings

> [!abstract] Overview
> - **Section 1** builds on the perspective basics from [[Projections, sections & working drawings]] to set up distortion-free industrial design sketches using station-point geometry, the $60^\circ$ cone of vision, line-weight hierarchy, and the cylinder minor-axis rule (Worked Example 1).
> - **Section 2** applies the $45^\circ$ upper-left lighting convention, value zones (highlight, core shadow, reflected light, cast shadow), and cross-contour rendering to communicate 3D surface curvature on matte, brushed, and glossy parts.
> - **Section 3** develops exploded isometric assemblies from production working drawings, covering primary and secondary explosion axes, trail lines, fastener-stack order, cutaway housings, and BOM ballooning (Worked Example 2).
> - **Section 4** translates engineering drawings into legally compliant patent figures under **USPTO 37 CFR 1.84**, **WIPO PCT Rule 11.13**, and **IPOPHL Rule 414**, contrasting patent reference numerals against shop balloons and verifying two-thirds reduction legibility (Worked Example 3).
> - **Section 5** provides six folded self-checks, followed by the **Board-Exam Solving Guide (Under 3 Minutes)** and Appendices A through C.

**Sources.** Eissen & Steur, *Sketching: Drawing Techniques for Product Designers* (BIS Publishers, Ch. 1 to 4), cited as *(Eissen & Steur Ch. n)*; Giesecke et al., *Technical Drawing with Engineering Graphics* (15th ed., Ch. 5, 10, 14), cited as *(Giesecke Ch. n)*; French, Vierck & Foster, *Engineering Drawing and Graphic Technology* (14th ed., Ch. 11, 14), cited as *(French Ch. n)*; and statutory patent/drafting standards cited directly (**USPTO 37 CFR 1.84**, **37 CFR 1.152**, **WIPO PCT Rule 11**, **IPOPHL Rule 414**, **ASME Y14.3**, **ASME Y14.100**, **ISO 128**, **ISO 5456**).

**How to read this pack.** This is an optional expanded-reading topic outside the core board syllabus. Sections 1 through 4 emphasize geometric rules, visual communication conventions, and legal drafting standards rather than heavy computation. Worked Examples 1, 2, and 3 quantify cone-of-vision viewing distance, exploded isometric sheet fit, and patent sight-area reduction limits.

**Assumed background.** Glass-box orthographic views, isometric versus oblique projections, perspective vanishing points, section hatching, balloons, and Bills of Materials from [[Projections, sections & working drawings]], plus line types and sheet standards from [[Engineering drawing & standards]].

## 1. Industrial design sketching and perspective construction

Before a mechanical engineer opens parametric CAD to model a cast gearbox cover or handheld power tool housing, early concept iterations happen on paper in minutes. A poorly proportioned sketch misleads teammates about clearance, ergonomics, and parting-line geometry before a single dimension is typed. In [[Projections, sections & working drawings]], Section 5.3 introduced one-point, two-point, and three-point perspective qualitatively. Here we lock down the exact geometric rules that keep freehand industrial sketches proportional and free of edge distortion. *(Eissen & Steur Ch. 1–2, pp. 14–48; Giesecke Ch. 10, pp. 310–322)*

### 1.1 Line-weight hierarchy and construction strokes

A raw sketch drawn at one uniform pen thickness reads like a flat wireframe because foreground edges and background construction lines compete equally for attention. Product designers separate depth planes and geometry roles using a three-tier **line-weight hierarchy**:

- **Construction and layout lines (light, $0.15$ to $0.25\text{ mm}$):** Faint ghosted strokes drawn from the shoulder and elbow to establish bounding boxes, horizon lines, vanishing rays, and centerlines. Never erase these; light construction lines guide the eye and prove geometric alignment.
- **Interior edges and tangent seams (medium, $0.35$ to $0.50\text{ mm}$):** Visible corners, fillet tangent lines, and part-break seams inside the object boundary.
- **Outer silhouette and ground shadow contour (heavy, $0.70$ to $1.00\text{ mm}$):** The outermost perimeter separating the object from empty space, plus edges that overhang an open gap. *(Eissen & Steur Ch. 1, pp. 14–21)*

> [!tip] Quick fact
> **Three-weight sketching rule:** Keep construction grids faint ($0.2\text{ mm}$), interior creases medium ($0.4\text{ mm}$), and the outer silhouette bold ($0.8\text{ mm}$). Heavy outer contours anchor the part visually without erasing construction lines.

### 1.2 Station point, picture plane, and the cone of vision

Perspective distortion happens when the viewer stands too close to the object relative to its width. In perspective geometry, the observer's eye sits at the **Station Point (SP)** at a perpendicular distance $D$ behind the **Picture Plane (PP)**. Visual rays fan outward from SP toward the left and right extremes of the object.

> [!info] Cone of Vision
> The **cone of vision** is the circular viewing cone centered on the observer's central line of sight from the station point (SP).
>
> Keeping the entire object inside a **$60^\circ$ total cone** (half-angle $\le 30^\circ$ from the central line of sight) prevents severe edge stretching at the corners. For critical product proportions, designers tighten this to a **$30^\circ$ cone** (half-angle $\le 15^\circ$).
>
> Formula: $D_{\min} = \dfrac{W / 2}{\tan(\theta_{\text{cone}} / 2)}$
>
> *(Giesecke Ch. 10, p. 318; Eissen & Steur Ch. 2, p. 36)*

If a designer places two vanishing points too close together on the sheet, the effective cone of vision exceeds $60^\circ$, so cube corners near the page edges look sharply pointed or warped. Placing vanishing points wide apart (often off the physical sheet edge onto the desk) keeps the cone below $60^\circ$ and maintains natural foreshortening. *(Eissen & Steur Ch. 2; ISO 5456-4)*

![[ed3-01-perspective-cone-and-ellipse-axis.webp|480]]
*(a) Plan view showing the Station Point (SP), Picture Plane (PP), and the 60-degree maximum cone of vision separating undistorted framing from corner distortion; (b) Perspective cylinder showing the ellipse minor axis locked along the cylinder centerline. Based on Eissen & Steur Ch. 2 and Giesecke Ch. 10.*

### 1.3 Ellipses in perspective and the minor-axis rule

A circle seen at any angle other than face-on projects as an ellipse. In [[Projections, sections & working drawings]], Section 5.1 noted that on an isometric cylinder, the major axis runs perpendicular to the cylinder centerline and the minor axis runs along it. That same geometric invariant holds in **true perspective**, regardless of how many vanishing points are active.

> [!tip] Quick fact
> **Cylinder minor-axis rule:** For every circular flange, bore, or shaft drawn in perspective, the **minor axis** of the ellipse always coincides with the **cylinder centerline** (the axis perpendicular to the circular face). The **major axis** is always perpendicular to that centerline.

In addition to axis alignment, **ellipse degree** (the foreshortening angle $\alpha$ between the circular face normal and the viewer's line of sight) governs how wide or thin the ellipse opens:

$$\frac{b}{a} = \cos\alpha$$

where $a$ is the major axis, $b$ is the minor axis, and $\alpha$ is the tilt angle away from a face-on view ($\alpha = 0^\circ$ gives a true circle $b = a$; $\alpha = 90^\circ$ reduces the circle to a straight line). As a cylinder extends away from the viewer along a receding axis, the far end sits closer to the horizon line or sees a slightly different viewing angle, and its overall bounding square shrinks toward the vanishing point. Sketching the **perspective bounding square** first (finding its center via diagonals) guarantees the ellipse touches all four midpoints cleanly without flat corners. *(Eissen & Steur Ch. 2, pp. 34–48)*

### 1.4 Box doubling, halving, and cross-contour lines

Freehand designers transfer proportions across perspective planes without a ruler using **diagonal subdivision**:
- **Halving a rectangle in perspective:** Draw both diagonals of a perspective face; their intersection marks the exact perspective center, which automatically shifts closer to the vanishing point than the geometric midpoint on paper.
- **Doubling (mirroring) a unit length:** Extend the top and bottom edges toward the vanishing point, draw a ray from one front corner through the midpoint of the opposite vertical edge, and extend it until it intersects the extended opposite horizontal edge.

For curved housings (molded handles, turbine cowlings, ergonomic grips), straight bounding boxes do not show surface curvature. Designers overlay thin **cross-contour lines** (slices running across the surface perpendicular to its spine) to show where a flat chamfer transitions into a convex dome. *(Eissen & Steur Ch. 3, pp. 62–71)*

> [!example] Worked Example 1. Perspective Cone of Vision and Cylinder Ellipse Proportions
> **Problem.** An industrial designer sketches a cylindrical pump housing of outer width $W = 180.0\text{ mm}$ centered on the Picture Plane (PP). (a) Compute the minimum perpendicular viewing distance $D_{\min}$ from the Station Point (SP) to the PP to stay within the $60^\circ$ distortion limit, and compare it with the tighter $30^\circ$ product-design cone. (b) On the same housing, a circular inspection port of major diameter $a = 60.0\text{ mm}$ tilts at $\alpha = 35^\circ$ from the line of sight. Compute its minor axis $b$ and state its orientation. *(Based on Eissen & Steur Ch. 2 and Giesecke Ch. 10)*
>
> **Basis.** Half-width $W/2 = 90.0\text{ mm}$; cone half-angle $= \theta_{\text{cone}}/2$; local ellipse ratio $b/a = \cos\alpha$.
>
> **Step 1. Minimum viewing distance for the $60^\circ$ cone (half-angle $30^\circ$)**
> $$D_{\min, 60} = \frac{W/2}{\tan(30^\circ)}$$
> $D_{\min, 60} = \dfrac{90.0\text{ mm}}{0.57735} = 155.88\text{ mm}$
>
> **Step 2. Viewing distance for the tight $30^\circ$ cone (half-angle $15^\circ$)**
> $$D_{\min, 30} = \frac{W/2}{\tan(15^\circ)}$$
> $D_{\min, 30} = \dfrac{90.0\text{ mm}}{0.26795} = 335.88\text{ mm}$
>
> **Step 3. Minor axis of the tilted circular port**
> $$b = a \cos\alpha$$
> $b = (60.0\text{ mm}) \cos(35^\circ) = (60.0\text{ mm})(0.81915) = 49.15\text{ mm}$
>
> Because the port axis points along the tilted normal, the $49.15\text{ mm}$ minor axis aligns along the port centerline and the $60.0\text{ mm}$ major axis runs perpendicular to it.
>
> > [!success] Answer
> > **(a)** $D_{\min, 60} = 155.88\text{ mm}$ for the $60^\circ$ maximum cone and $D_{\min, 30} = 335.88\text{ mm}$ for the $30^\circ$ tight cone; **(b)** Minor axis $b = 49.15\text{ mm}$, aligned strictly along the port centerline.

## 2. Surface shading, material rendering, and form communication

A line-only perspective sketch of a turned steel shaft and a flat rectangular bar can share identical outer silhouettes if end caps are hidden. Adding directional shading immediately separates curved surfaces from flat planes, shows which faces catch overhead shop light, and reveals recessed pockets or raised bosses. *(Eissen & Steur Ch. 4; French Ch. 11)*

### 2.1 The 45-degree upper-left light convention and value zones

In technical illustration and patent drafting alike, standard practice places the primary light source **above and to the left at $45^\circ$** to the picture plane. Consistent light placement ensures that raised bosses cast shadows down and to the right while recessed pockets appear dark along their upper and left inner walls. *(Giesecke Ch. 10; 37 CFR 1.84)*

As light wraps around a curved cylinder or sphere, five distinct tonal zones appear in order from the lit side to the dark side:
1. **Lit plane / highlight:** The face or tangent band perpendicular to the incoming light rays; left bright white on paper.
2. **Midtone:** Surfaces turning away from the light source, rendered with light even hatching or low-value marker.
3. **Core shadow:** The darkest band on the object itself, sitting just past the **terminator** (the tangent line where direct light rays graze off the curved surface and can no longer reach).
4. **Reflected light:** A slightly lighter band along the far dark edge caused by ambient light bouncing off the ground or table back onto the shadow side. Leaving reflected light prevents the dark edge from merging into the cast shadow.
5. **Cast shadow:** The dark silhouette projected onto the ground plane or adjacent part, sharpest near the contact edge and softer farther away. *(Eissen & Steur Ch. 4, pp. 88–104)*

![[ed3-02-surface-shading-and-line-weight.webp|480]]
*(a) Three-tier line-weight hierarchy separating outer silhouettes, interior seams, and cross-contour lines; (b) Standard 45-degree upper-left lighting on a cylinder showing highlight, midtone, core shadow, reflected light, and ground cast shadow. Based on Eissen & Steur Ch. 1 and 4.*

### 2.2 Hatching, stippling, and material cues

Designers and technical illustrators distinguish surface finishes using controlled stroke patterns rather than photographic airbrushing:

| Surface / Material | Rendering Pattern | Key Visual Cue |
|---|---|---|
| **Matte plastic / cast iron** | Even, soft gradient hatching or stippling | Broad soft highlight; low contrast between lit side and midtone |
| **Brushed / machined metal** | High-contrast parallel strokes along the grain or turning direction | Sharp bright highlight band immediately beside a dark reflection band |
| **Glossy / painted housing** | Crisp white specular streaks + sharp horizon reflection | High contrast; reflected environment lines follow cross-contours |
| **Transparent / acrylic cover** | Faint edge tint + visible interior lines at reduced weight | Specular diagonal white slash across the flat face |

*(Eissen & Steur Ch. 4, pp. 88–104)*

> [!tip] Quick fact
> **Core shadow vs. edge:** On a rounded cylinder, the **core shadow** sits slightly inside the dark edge, never flush against the outer contour, because ambient **reflected light** illuminates the far rim.

## 3. Exploded technical illustrations and assembly documentation

When a maintenance crew overhauls a centrifugal pump or planetary gearbox, an assembled orthographic section shows parts overlapping along the shaft centerline, which hides spacer orientation and fastener order. An **exploded technical illustration** pulls the components apart in 3D space along their physical disassembly paths so every washer, seal, key, and bearing reads in exact sequence without ambiguity. *(Giesecke Ch. 14, pp. 462–474; French Ch. 14, pp. 412–425)*

### 3.1 Choosing the pictorial base and explosion axes

Most mechanical exploded illustrations use an **isometric drawing** base ($30^\circ / 30^\circ$ receding axes at $1:1$ scale along the axes, as established in [[Projections, sections & working drawings]], Section 5.1) because isometric templates, CAD snap angles, and circular ellipse orientations stay uniform across all subassemblies. Dimetric or trimetric views are chosen when an asymmetric flange or housing needs one face emphasized without hiding rear fasteners. *(Giesecke Ch. 14; ISO 5456-3)*

Every exploded part moves along a straight **explosion axis** aligned with one of the three principal isometric axes:
- **Primary explosion axis:** Usually the main shaft, cylinder bore, or assembly centerline along which major housings, bearings, and rotors slide apart.
- **Secondary (offset) explosion axes:** Parallel to the other two isometric axes, used for cover plates, radial inspection caps, or perpendicular bolt patterns.

Never explode a part diagonally off the isometric grid unless its physical motion (such as a hinged latch or bevel-mounted bracket) follows an inclined axis. Keeping parts aligned on the isometric axes makes the assembly path immediately readable. *(Giesecke Ch. 14, pp. 462–474)*

### 3.2 Trail lines, fastener stacks, and cutaway housings

Separating parts on paper creates empty gaps; **trail lines** (also called **explosion lines**) bridge those gaps to prove which hole each pin or bolt enters:
- **Trail-line style:** Draw trail lines as thin, continuous **chain (centerline) or phantom lines** ($0.2\text{ mm}$), lighter than object outlines, and run them directly from the center of a fastener or shaft to its mating bore.
- **Jogs and crossings:** If a direct trail line crosses another part, step it cleanly at $90^\circ$ along the isometric axes (**jogged trail line**) rather than running through solid geometry.
- **Hidden-line suppression:** Omit hidden lines in exploded pictorials; exploded spacing already reveals internal components, and dashed hidden edges add visual clutter.
- **Fastener stacks:** Arrange repeated hardware in strict assembly order along one trail line (for example: hex bolt $\to$ flat washer $\to$ housing flange $\to$ lockwasher $\to$ hex nut). If four identical bolts fasten a symmetric flange, explode one full fastener stack in detail and draw short trail lines or center marks for the remaining three holes. *(Giesecke Ch. 14; ASME Y14.3)*

![[ed3-03-exploded-assembly-and-trail-lines.webp|480]]
*Isometric exploded assembly of the five-part pump shaft subassembly from Worked Example 2 along a 30-degree primary explosion axis, showing thin dashed-dot trail lines and circled BOM balloons. Based on Giesecke Ch. 14 and ASME Y14.100.*

### 3.3 Ballooning, Bill of Materials linkage, and ghosted views

An exploded assembly serves the same documentation role as the sectioned assembly drawing in [[Projections, sections & working drawings]], Section 8.2: every unique part receives a **circled item number (balloon)** tied by a straight angled leader (never horizontal or vertical) to its component, matching the **Bill of Materials (BOM)** item number, part name, material, and quantity. Order balloons **clockwise or sequentially along the explosion axis** so a technician scanning left-to-right finds items `1, 2, 3, 4, 5` in order. *(ASME Y14.100; Giesecke Ch. 14)*

When a large outer housing hides small internal gears or seals even after exploding, illustrators use either a **partial cutaway** (removing one quadrant of the outer casing along isometric planes) or **ghosted (phantom) outlines** drawn in thin dashed lines so the outer shell remains visible in position while internal parts stay clear. *(Giesecke Ch. 14, pp. 462–474)*

> [!example] Worked Example 2. Exploded Isometric Stack Length and Sheet-Sight Fit
> **Problem.** A five-part centrifugal pump shaft subassembly is laid out as an exploded isometric drawing (axes at $30^\circ$ above horizontal) at **$1:2$ scale** on a landscape drawing sheet whose usable sight area measures $260.0\text{ mm}$ wide by $170.0\text{ mm}$ high. Along the $30^\circ$ primary explosion axis, the axial lengths of the five parts are: (1) Bearing cap $= 24.0\text{ mm}$, (2) Ball bearing $= 18.0\text{ mm}$, (3) Spacer sleeve $= 40.0\text{ mm}$, (4) Impeller hub $= 52.0\text{ mm}$, and (5) Lockwasher and nut $= 16.0\text{ mm}$. Clear explosion gaps between consecutive parts are $30.0\text{ mm}, 30.0\text{ mm}, 30.0\text{ mm},$ and $35.0\text{ mm}$ (full-size equivalents). Compute (a) the total full-size exploded length along the isometric axis, (b) the drawn length at $1:2$ scale, and (c) the horizontal and vertical spans on the sheet to verify fit inside the $260.0 \times 170.0\text{ mm}$ sight. *(Standard assembly layout check based on Giesecke Ch. 14)*
>
> **Basis.** Standard isometric drawing lays off true-scale dimensions along the $30^\circ$ axis (no $0.8165$ foreshortening). At $1:2$ scale, drawn lengths multiply by $0.5$.
>
> **Step 1. Full-size exploded length along the isometric axis**
> $$L_{\text{total}} = \sum L_{\text{parts}} + \sum g_{\text{gaps}}$$
> $L_{\text{total}} = (24.0 + 18.0 + 40.0 + 52.0 + 16.0)\text{ mm} + (30.0 + 30.0 + 30.0 + 35.0)\text{ mm}$
> $L_{\text{total}} = 150.0\text{ mm} + 125.0\text{ mm} = 275.0\text{ mm}$
>
> **Step 2. Drawn length along the $30^\circ$ axis at $1:2$ scale**
> $$L_{\text{drawn}} = 0.5 \, L_{\text{total}}$$
> $L_{\text{drawn}} = (0.5)(275.0\text{ mm}) = 137.5\text{ mm}$
>
> **Step 3. Horizontal and vertical sheet spans**
> $$\Delta x = L_{\text{drawn}} \cos(30^\circ)$$
> $\Delta x = (137.5\text{ mm})(0.86603) = 119.08\text{ mm} \le 260.0\text{ mm}\text{ (fits horizontally)}$
> $$\Delta y = L_{\text{drawn}} \sin(30^\circ)$$
> $\Delta y = (137.5\text{ mm})(0.50000) = 68.75\text{ mm} \le 170.0\text{ mm}\text{ (fits vertically)}$
>
> > [!success] Answer
> > **(a)** $L_{\text{total}} = 275.0\text{ mm}$; **(b)** $L_{\text{drawn}} = 137.5\text{ mm}$; **(c)** $\Delta x = 119.08\text{ mm}$ and $\Delta y = 68.75\text{ mm}$, so the assembly fits inside the $260.0 \times 170.0\text{ mm}$ sight with room for outer radii and balloons.

## 4. Patent drawings: legal standards, views, and execution rules

A production shop print tells a machinist how to cut metal to tolerance; a **patent drawing** serves a legal examiner and the public by disclosing how an invention is structured and works. Because patent offices reject or issue office actions for formatting errors even when the engineering is sound, drafters must follow strict statutory rules on paper size, margins, line weight, shading, and reference characters. *(USPTO 37 CFR 1.84; WIPO PCT Rule 11.13; IPOPHL Rule 414)*

### 4.1 Patent drawings vs. engineering working drawings

Engineering students often fail patent drawing checks because they apply ASME Y14.5 shop-print habits where patent rules forbid them:

| Feature | Engineering Working Drawing (ASME Y14.100) | Patent Drawing (37 CFR 1.84 / PCT Rule 11.13) |
|---|---|---|
| **Primary purpose** | Manufacture and inspect parts to tolerance | Legally disclose invention structure and claims |
| **Dimensions & tolerances** | Required on every feature | **Omitted** (unless critical to patentability; scales are graphical only) |
| **Part identifiers** | Numbers inside **circles (balloons)** tied to BOM | **Bare Arabic numerals** ($\ge 3.2\text{ mm}$); **no circles, brackets, or quotes** |
| **Title block & borders** | Standard border frame + full title block | **No border frame** around sight; only figure labels (`FIG. 1`) and sheet count (`1/3`) |
| **Centerlines & hidden lines** | Standard thin centerlines and dashed hidden lines | Allowed sparingly; **no hidden lines** if a sectional view clarifies better |
| **Shading** | Rarely used on orthographic prints | **Encouraged** on curved/perspective surfaces using spaced lines or stippling |

*(37 CFR 1.84; PCT Rule 11.13; Giesecke Ch. 14)*

> [!tip] Quick fact
> **No balloons in patent drawings:** Under **PCT Rule 11.13(e)** and **37 CFR 1.84(p)**, reference numerals must stand alone as bare Arabic numerals without circles, parentheses, brackets, or quotation marks.

### 4.2 Sheet sizes, margins, and two-thirds reduction rule

Patent offices standardize sheet geometry so drawings can be scanned, archived, and printed at reduced size in published patent documents:

- **Paper size:** **DIN A4 ($21.0\text{ cm} \times 29.7\text{ cm}$)** is mandatory for **WIPO PCT** international filings and **IPOPHL (Philippines)** filings. The **USPTO** accepts either **A4** or **US Letter ($21.6\text{ cm} \times 27.9\text{ cm}$, $8.5 \times 11\text{ in.}$)**, provided all sheets in an application use the same size.
- **Minimum margins (PCT Rule 11.6(c) & 37 CFR 1.84(g)):**
  - **Top:** $\ge 2.5\text{ cm}$ ($1\text{ in.}$)
  - **Left:** $\ge 2.5\text{ cm}$ ($1\text{ in.}$)
  - **Right:** $\ge 1.5\text{ cm}$ ($5/8\text{ in.}$)
  - **Bottom:** $\ge 1.0\text{ cm}$ ($3/8\text{ in.}$)
  This leaves a maximum usable **sight** of **$17.0\text{ cm} \times 26.2\text{ cm}$** on A4 paper (or $17.6\text{ cm} \times 24.4\text{ cm}$ on US Letter).[^ipophl-top]
- **Two-thirds reduction legibility (PCT Rule 11.13(c) & 37 CFR 1.84(k)):** Every line, hatching stroke, and numeral must remain sharp and distinguishable when the sheet is **photographically reduced linearly to two-thirds ($2/3$)** of its drawn size.
- **Sheet numbering and crosshairs:** Place sheet numbers (`1/4`, `2/4`) centered in the top margin. Border frames around the sight are prohibited; **37 CFR 1.84(g)** recommends placing two cater-corner **scan target crosshairs** ($2\text{ cm}$ arms) at opposite margin corners. *(37 CFR 1.84; PCT Rule 11)*

![[ed3-04-patent-sheet-margins-and-rules.webp|480]]
*(a) Standard A4 patent sheet showing mandatory margins (2.5 cm top/left, 1.5 cm right, 1.0 cm bottom), 17.0 x 26.2 cm usable sight, and cater-corner crosshairs; (b) Compliant bare Arabic numerals and spaced hatching versus rejected solid black fills and circled balloons. Based on PCT Rule 11 and 37 CFR 1.84.*

### 4.3 Line work, hatching, shading, and reference numerals

All patent drawings must be executed in **durable, uniform, pure black lines on matte white paper** with **no color** (color drawings require a formal petition in utility patents and are banned in standard PCT filings). *(PCT Rule 11.13(a); IPOPHL Rule 414.4)*

Key execution rules include:
1. **Line thickness:** IP5/PCT practical guidance sets solid object outlines near **$0.4\text{ mm}$** and leader/dashed lines near **$0.2\text{ mm}$** so lines neither disappear nor bleed together at $2/3$ reduction.
2. **Section hatching:** Cut surfaces take **$45^\circ$ parallel oblique hatching** spaced wide enough to stay open after $2/3$ reduction. Whenever a reference numeral or lead line must pass through a hatched region, **break the hatching cleanly** around the numeral.
3. **Surface shading:** Cylindrical, spherical, and conical elements are shaded with **thin spaced parallel lines** (or stippling dots) following the **$45^\circ$ upper-left light rule**. **Solid black fills are strictly prohibited**, except when representing the color black itself or solid bar graphs. *(37 CFR 1.84(m); IPOPHL Rule 414.4)*
4. **Reference numerals ($\ge 3.2\text{ mm}$):** Numerals must be at least **$3.2\text{ mm}$ ($1/8\text{ in.}$)** tall, placed outside the figure whenever possible, connected by crisp lead lines (no arrowheads required unless indicating motion/flow), and numbered **consistently across all figures** (if `12` denotes the housing in `FIG. 1`, `12` must denote the same housing in `FIG. 2` through `FIG. 5`, and every numeral in the drawings must appear in the written specification). *(PCT Rule 11.13(h),(l),(m); 37 CFR 1.84(p))*

### 4.4 Utility patent views vs. design patent conventions

In a **utility patent** (protecting functional structure and operation), drafters combine orthogonal elevations, sectional views, enlarged partial views (`FIG. 3` showing a zoomed valve seat), and **exploded isometric/perspective views** linked by brackets or explosion axes to clarify internal assembly. *(37 CFR 1.84(h))*

In a **design patent** (or industrial design registration, protecting ornamental appearance under **37 CFR 1.152** and **IPOPHL** rules), the drawing itself defines the legal scope of the claim rather than written claims:
- Standard six orthographic views (front, rear, top, bottom, left, right) plus a perspective view are normally required.
- **Solid lines** define the **claimed ornamental design**.
- **Broken (dashed) lines** show **unclaimed environment or context** (for example, the bottle body when only the cap shape is claimed).
- Shading is mandatory in design patents to unambiguously define surface contour (flat vs. concave vs. convex). *(37 CFR 1.152)*

> [!example] Worked Example 3. Patent Sheet Sight Area and Two-Thirds Reduction Check
> **Problem.** A mechanical engineer prepares a utility patent drawing sheet on standard **DIN A4 paper ($210.0\text{ mm} \times 297.0\text{ mm}$)** under **PCT Rule 11.6 / 37 CFR 1.84** margins (top $25.0\text{ mm}$, left $25.0\text{ mm}$, right $15.0\text{ mm}$, bottom $10.0\text{ mm}$). The engineer draws reference numerals at the minimum height of $3.20\text{ mm}$, solid object outlines at $0.40\text{ mm}$, leader lines at $0.20\text{ mm}$, and section hatching spaced at $1.50\text{ mm}$ center-to-center. Compute (a) the usable sight width, height, and area in $\text{cm}^2$, and (b) the resulting character height, line widths, and hatching spacing after mandatory **$2/3$ linear photographic reduction**. *(Based on PCT Rule 11.6, 11.13 and 37 CFR 1.84)*
>
> **Basis.** Sight width $W_{\text{sight}} = W_{\text{sheet}} - m_{\text{left}} - m_{\text{right}}$; sight height $H_{\text{sight}} = H_{\text{sheet}} - m_{\text{top}} - m_{\text{bottom}}$; linear reduction factor $= 2/3$.
>
> **Step 1. Usable sight dimensions and area**
> $$W_{\text{sight}} = 210.0\text{ mm} - 25.0\text{ mm} - 15.0\text{ mm} = 170.0\text{ mm} = 17.0\text{ cm}$$
> $$H_{\text{sight}} = 297.0\text{ mm} - 25.0\text{ mm} - 10.0\text{ mm} = 262.0\text{ mm} = 26.2\text{ cm}$$
> $$A_{\text{sight}} = (17.0\text{ cm})(26.2\text{ cm}) = 445.40\text{ cm}^2$$
>
> **Step 2. Dimensions after $2/3$ linear reduction**
> $$h_{\text{red}} = \frac{2}{3}(3.20\text{ mm}) = 2.13\text{ mm}$$
> $$w_{\text{solid, red}} = \frac{2}{3}(0.40\text{ mm}) = 0.267\text{ mm}$$
> $$w_{\text{leader, red}} = \frac{2}{3}(0.20\text{ mm}) = 0.133\text{ mm}$$
> $$s_{\text{hatch, red}} = \frac{2}{3}(1.50\text{ mm}) = 1.00\text{ mm}$$
>
> At $2.13\text{ mm}$ character height and $1.00\text{ mm}$ hatch spacing, numerals stay sharp and adjacent hatch lines remain distinct without ink bleed.
>
> > [!success] Answer
> > **(a)** Sight $= 17.0\text{ cm} \times 26.2\text{ cm}$, area $= 445.40\text{ cm}^2$; **(b)** Reduced character height $= 2.13\text{ mm}$, solid line $= 0.267\text{ mm}$, leader line $= 0.133\text{ mm}$, hatch spacing $= 1.00\text{ mm}$.

## 5. Self-checks

> [!question]- 1. Why does placing vanishing points too close together on a 2-point perspective sketch distort the front corners of a rectangular machine housing?
> > [!success]- Answer
> > Placing vanishing points too close together forces the viewing angle from the Station Point to exceed the **$60^\circ$ cone of vision** (half-angle $> 30^\circ$). Corners outside the $60^\circ$ cone stretch unnaturally and appear sharper than $90^\circ$.

> [!question]- 2. On a perspective sketch of an inclined shaft with a circular flange, how do you orient the ellipse axes?
> > [!success]- Answer
> > Align the **minor axis** of the ellipse directly along the **shaft centerline** (perpendicular to the flange face), and draw the **major axis** perpendicular to the shaft centerline.

> [!question]- 3. When shading a cylinder under the standard $45^\circ$ upper-left light convention, why should the darkest band (core shadow) stop slightly short of the right-hand outer edge?
> > [!success]- Answer
> > Ambient **reflected light** bounces off the supporting surface onto the far right rim, which leaves a lighter reflected-light strip along the outer contour. This keeps the cylinder silhouette distinct from its ground cast shadow.

> [!question]- 4. In an exploded isometric illustration of a bolted flange assembly, how are fastener stacks and crossing trail lines handled?
> > [!success]- Answer
> > Arrange fasteners in exact physical assembly order along one thin chain/phantom trail line (bolt $\to$ flat washer $\to$ flange $\to$ lockwasher $\to$ nut), omit hidden lines, and **jog** any trail line at $90^\circ$ along the isometric axes rather than crossing over another solid part.

> [!question]- 5. List three drafting practices that are standard on an ASME Y14.100 shop assembly drawing but trigger rejection on a USPTO or PCT patent drawing.
> > [!success]- Answer
> > (1) Enclosing part numbers inside **circles (balloons)** instead of using bare Arabic numerals; (2) including **border frames, title blocks, and machining tolerances/dimensions**; and (3) using **solid black fills** (or colored lines without a petition) instead of open spaced hatching.

> [!question]- 6. In a design patent drawing (37 CFR 1.152), what is the legal difference between solid lines and broken (dashed) lines?
> > [!success]- Answer
> > **Solid lines** define the **claimed ornamental design** protected by the patent, whereas **broken (dashed) lines** depict **unclaimed environmental structure** shown only for context.

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Perspective Cone of Vision and Ellipse Geometry
- **Spot it:** Given object width $W$ and cone angle $\theta_{\text{cone}}$ ($60^\circ$ max or $30^\circ$ tight), asks for minimum viewing distance $D_{\min}$; or given tilt angle $\alpha$ and major diameter $a$, asks for ellipse minor axis $b$.
- **3-Minute Steps:**
  1. Halve the object width ($W/2$) and halve the total cone angle ($\theta_{\text{cone}}/2$).
  2. Compute $D_{\min} = (W/2) / \tan(\theta_{\text{cone}}/2)$.
  3. For ellipse proportions, compute $b = a \cos\alpha$ and lock the minor axis along the cylinder centerline.
- **Traps & conventions:** Never plug the full cone angle ($60^\circ$) into $\tan(\theta)$; always use the half-angle ($30^\circ$). Never confuse the major axis with the cylinder axis; the **minor axis** follows the cylinder centerline.
- **Sanity check:** For a $60^\circ$ cone ($\tan 30^\circ = 0.5774$), $D_{\min} \approx 0.866 W$ (nearly equal to the object width).

### Pattern 2: Exploded Isometric Stack Length and Sheet Fit
- **Spot it:** Multi-part shaft or housing assembly exploded along a $30^\circ$ isometric axis at drawing scale $S$; asks for total drawn length and horizontal/vertical sheet spans.
- **3-Minute Steps:**
  1. Sum all axial part lengths and all clearance gaps: $L_{\text{total}} = \sum L_i + \sum g_j$.
  2. Multiply by drawing scale $S$: $L_{\text{drawn}} = S \cdot L_{\text{total}}$.
  3. Project onto sheet axes: $\Delta x = L_{\text{drawn}}\cos(30^\circ)$ and $\Delta y = L_{\text{drawn}}\sin(30^\circ)$.
- **Traps & conventions:** Isometric drawings use $1:1$ true lengths along the $30^\circ$ axes before applying sheet scale $S$ (do not apply the $0.8165$ true-projection factor unless specifically asked for a true isometric projection).
- **Sanity check:** $\Delta y = 0.5\,L_{\text{drawn}}$ exactly, and $\Delta x \approx 0.866\,L_{\text{drawn}}$.

### Pattern 3: Patent Sheet Sight Area and Two-Thirds Reduction
- **Spot it:** Given A4 ($210 \times 297\text{ mm}$) or US Letter ($216 \times 279\text{ mm}$) margins, asks for usable sight area or reduced numeral/line sizes under the $2/3$ rule.
- **3-Minute Steps:**
  1. Subtract left + right margins from sheet width, and top + bottom margins from sheet height: $W_{\text{sight}} = W - m_L - m_R$, $H_{\text{sight}} = H - m_T - m_B$.
  2. Multiply $W_{\text{sight}} \times H_{\text{sight}}$ (convert mm to cm for $\text{cm}^2$).
  3. Multiply drawn numeral height ($\ge 3.2\text{ mm}$) and line widths by $2/3$ to verify reduced legibility.
- **Traps & conventions:** Margins are asymmetric ($2.5\text{ cm}$ top/left, $1.5\text{ cm}$ right, $1.0\text{ cm}$ bottom); do not subtract $2.5\text{ cm}$ on all four sides.
- **Sanity check:** Standard A4 sight is always **$17.0\text{ cm} \times 26.2\text{ cm} = 445.4\text{ cm}^2$**.

## Appendix A. Formula Sheet

| Quantity | Formula | Symbols & Units |
|---|---|---|
| Minimum perspective viewing distance | $D_{\min} = \dfrac{W / 2}{\tan(\theta_{\text{cone}} / 2)}$ | $W$: object width (mm); $\theta_{\text{cone}}$: total cone angle ($60^\circ$ max, $30^\circ$ tight) |
| Perspective ellipse minor-to-major ratio | $b = a \cos\alpha$ | $a$: major axis, $b$: minor axis (mm); $\alpha$: tilt from line of sight (deg) |
| Exploded isometric stack length | $L_{\text{total}} = \sum L_i + \sum g_j$, $L_{\text{drawn}} = S \cdot L_{\text{total}}$ | $L_i$: part length, $g_j$: gap (mm); $S$: drawing scale |
| Isometric axis sheet spans | $\Delta x = L_{\text{drawn}}\cos(30^\circ)$, $\Delta y = L_{\text{drawn}}\sin(30^\circ)$ | $\Delta x, \Delta y$: horizontal & vertical sheet spans (mm) |
| Patent usable sight dimensions | $W_{\text{sight}} = W - m_L - m_R$, $H_{\text{sight}} = H - m_T - m_B$ | $m_L, m_R, m_T, m_B$: left, right, top, bottom margins (cm or mm) |
| Patent $2/3$ photographic reduction | $x_{\text{red}} = \dfrac{2}{3} x_{\text{drawn}}$ | $x$: numeral height ($\ge 3.2\text{ mm}$), line width, or hatch spacing |

## Appendix B. Conventions and Traps

1. **Cone of vision exceeded:** Drawing outside a $60^\circ$ total cone (half-angle $> 30^\circ$) stretches corners unnaturally. Keep vanishing points wide apart.
2. **Swapping ellipse major and minor axes:** On any cylinder in perspective or isometric view, the **minor axis** aligns with the cylinder centerline, never the major axis.
3. **Uniform pen weight in design sketches:** Using one pen thickness hides depth; separate construction ($0.2\text{ mm}$), interior seams ($0.4\text{ mm}$), and outer silhouettes ($0.8\text{ mm}$).
4. **Core shadow touching the far cylinder rim:** Always leave a lighter **reflected-light** band along the dark outer rim so the part separates cleanly from its cast shadow.
5. **Reversing the light source direction:** Standard technical illustration and patent shading place light from the **upper left at $45^\circ$**, never from the bottom right.
6. **Drawing hidden lines on exploded illustrations:** Omit dashed hidden edges in exploded pictorials; explosion gaps already reveal internal geometry.
7. **Crossing solid parts with trail lines:** Jog trail lines at $90^\circ$ along the isometric axes rather than running them across neighboring parts.
8. **Putting circled BOM balloons on patent drawings:** Shop assemblies use circled balloons; **patent drawings forbid circles, brackets, or quotes** around reference numerals.
9. **Using solid black fills in patent drawings:** Solid black areas are banned by **37 CFR 1.84(m)** and **IPOPHL Rule 414.4** (except bar graphs or explicit black color); use open $45^\circ$ hatching or spaced shading lines.
10. **Leaving hatching unbroken under patent numerals:** Always break $45^\circ$ section hatching cleanly around any reference numeral or lead line passing through it.
11. **Forgetting asymmetric patent margins:** Standard PCT and USPTO margins are **2.5 cm top, 2.5 cm left, 1.5 cm right, and 1.0 cm bottom** (leaving $17.0 \times 26.2\text{ cm}$ on A4), with **no border frame** drawn around the sight.
12. **Mixing up solid and broken lines in design patents:** In design patents (**37 CFR 1.152**), solid lines define the **claimed** ornamental shape, while broken lines show **unclaimed** context.

## Appendix C. Source Index and Figure Specifications

### Source Index

| Source | Chapters / Rules | Pack Sections |
|---|---|---|
| Eissen & Steur, *Sketching: Drawing Techniques for Product Designers* | Ch. 1–4 (line weight, perspective cone, ellipses, shading) | Sections 1–2, Worked Example 1 |
| Giesecke et al., *Technical Drawing with Engineering Graphics* (15th ed.) | Ch. 5, 10, 14 (perspective, illustration, exploded assemblies) | Sections 1, 3, Worked Examples 1–2 |
| French, Vierck & Foster, *Engineering Drawing and Graphic Technology* (14th ed.) | Ch. 11, 14 (pictorials, shading, assembly illustrations) | Sections 2–3 |
| USPTO **37 CFR 1.84** & **37 CFR 1.152** | Utility and design patent drawing standards, margins, shading | Section 4, Worked Example 3 |
| WIPO **PCT Rule 11.5, 11.6, 11.13**; IP5 Drawing Guidelines | A4 sheet, margins, $2/3$ reduction, bare numerals, line weights | Section 4, Worked Example 3 |
| **IPOPHL** Memorandum Circular 2022, **Rule 414** | Philippine patent drawing paper, ink, margins, numerals | Section 4 |
| **ASME Y14.3, Y14.100**; **ISO 128, 5456** | Isometric exploded assemblies, trail lines, balloons, BOM | Section 3, Worked Example 2 |

### Figure Specifications (`Images/`)

All four figures are generated as `.webp` files in `Images/`:

| Filename | Section | Content & Drawing Specification |
|---|---|---|
| `ed3-01-perspective-cone-and-ellipse-axis.webp` | Section 1.2 | (a) Top-down plan view of Station Point (SP), Picture Plane (PP), $60^\circ$ max / $30^\circ$ tight cone of vision, and $D_{\min}$; (b) Perspective cylinder showing minor axis locked along cylinder centerline and perpendicular major axis |
| `ed3-02-surface-shading-and-line-weight.webp` | Section 2.1 | (a) Three-tier line-weight hierarchy (silhouette $0.8\text{ mm}$, interior edge $0.4\text{ mm}$, cross-contour $0.2\text{ mm}$); (b) $45^\circ$ upper-left light on a cylinder showing highlight, midtone, core shadow, reflected light, and cast shadow |
| `ed3-03-exploded-assembly-and-trail-lines.webp` | Section 3.2 | Isometric ($30^\circ$) exploded assembly of the five-part pump shaft subassembly from Worked Example 2 with dashed-dot trail lines and sequential BOM balloons (1–5) |
| `ed3-04-patent-sheet-margins-and-rules.webp` | Section 4.2 | (a) DIN A4 ($21.0 \times 29.7\text{ cm}$) patent sheet showing mandatory margins ($2.5, 2.5, 1.5, 1.0\text{ cm}$), $17.0 \times 26.2\text{ cm}$ sight, sheet number `1/3`, and scan crosshairs; (b) Compliant bare numerals and open hatching vs. rejected solid black fill and circled balloons |

[^ipophl-top]: Under **IPOPHL Memorandum Circular No. 2022 (Rule 414.3)**, the baseline A4 margins match PCT ($2.5\text{ cm}$ left, $1.5\text{ cm}$ right, $1.0\text{ cm}$ bottom), while the top margin specifies $5.5\text{ cm}$ (or $2.5\text{ cm}$ plus a $3.0\text{ cm}$ blank heading zone for application title, applicant name, and filing number in earlier IRR Rule 414.3).
