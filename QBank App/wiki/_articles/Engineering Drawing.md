# Engineering Drawing

A drawing is engineering's contract: a flat document precise enough that a stranger on another continent can make the part correctly, and legally exact enough that acceptance or rejection follows from it. The course teaches the language — orthographic projection and its two angle conventions, the line and lettering alphabet, dimensioning practice, sections and auxiliary views, tolerancing, and the working-drawing package — with CAD serving as the modern pen writing over entirely unchanged grammar.

The language is Gaspard Monge's descriptive geometry (1795), kept a French military secret for a full decade because fortress design depended on it. Standardization followed industry: line conventions, projection angles, and dimensioning rules hardened into national standards (ANSI in the American orbit, ISO elsewhere) so that a drawing means one thing everywhere — which is the entire point of having drawing rules at all.

Board items are convention questions: identify the projection angle from its symbol, name the line type or the view, read a dimension or a section convention, and place the drafting instruments — recognition territory that a single illustrated review pass covers completely.

## Engineering drawing and standards

> [!summary]
> Orthographic views flatten a solid onto planes; the angle convention places the views; line types and dimensions carry the information; sections reveal interiors. Every question is a convention correctly recalled.

### Projection and views

**Orthographic projection** looks at the object square-on from several directions and arranges the flat views by convention. The two systems differ only in where the object sits relative to the projection planes:

- **third-angle projection** (ANSI, Philippine and American practice): the view is drawn on the *near* side — top view above the front, right view to the right; symbol: the truncated cone with its small circle *left* of the triangle
- **first-angle projection** (ISO, European): views land on the *far* side — top view *below* the front, right view to the *left*; the cone symbol reversed

The projection symbol in the title block declares the system, and misreading it swaps every view — which is why the symbol identification is the exam's favorite drawing question. Six principal views exist; three (front, top, right side) usually suffice, the front view chosen to show the most characteristic shape with the fewest hidden lines. **Auxiliary views** project onto inclined planes to show slanted faces true-size; **isometric** and other pictorials (axes at 120°, one scale) sell the three-dimensional shape to the eye while the orthographic set carries the truth. Instrument vocabulary rides along: T-square and triangles (30-60 and 45), compasses and dividers, French curves, scales (metric reductions 1:2, 1:5, 1:10), and drawing sheet sizes (A4 through A0, each halving downward in area).

> [!example] Which angle is this?
> A drawing shows the top view *below* the front view, and the left-side view placed to the right. Both placements are "far side" — **first-angle projection**, and the title-block symbol should show the cone's circle on the right. Spotting one displaced view answers the question; checking two confirms it against a mirrored print.

### The alphabet of lines and lettering

Line conventions distinguish meaning by weight and pattern, and the exam names them:

- **visible (object) lines** — thick, continuous: edges seen
- **hidden lines** — thin dashes: edges behind faces
- **center lines** — thin, long-short alternation: axes and symmetry
- **dimension and extension lines** — thin continuous, arrowheads on dimensions
- **cutting-plane lines** — thick, with arrows showing the viewing direction for a section
- **section (hatch) lines** — thin diagonals filling cut material, pattern by material convention
- **phantom lines** — long-dash-double-short: alternate positions, adjacent parts
- **break lines** — freehand or zigzag: shortened views of long uniform pieces

Lettering is single-stroke Gothic, uppercase, uniform height — legibility enforced as a rule, never left as a preference — and the drafting order (centerlines first, arcs before straights, thin construction hardened to final weights) survives intact as good CAD sketching habit.

### Dimensioning and tolerancing

Dimensioning rules read like etiquette with force of law: dimension each feature **once**, on the view that shows it most clearly, outside the outline where possible; diameters marked ⌀ and radii R; holes located to centers and called out with depth; chamfers by size × angle; never dimension to hidden lines. Two schemes organize placement — **chain** dimensioning (feature to feature, tolerances accumulating) versus **baseline/datum** dimensioning (all from one edge, error contained) — the drawing-office version of the layout-bench datum rule, asked as a comparison. **Tolerances** ride every dimension explicitly or through the title block's general note; limit, unilateral, and bilateral forms restate the machine-shop chapter's system, and the fit callouts (H7/g6 and kin) reappear here as drawing text. **Geometric dimensioning and tolerancing (GD&T)** extends control from sizes to shapes — flatness, perpendicularity, position, runout — each with its feature-control-frame symbol; the exam samples the symbols at recognition depth, position and flatness most often, concentricity and runout for rotating parts. Surface-finish marks (the check-mark lifted from Ra values in micrometers) close the annotation family, tying back to the metrology chapter's roughness scale.

> [!example] Chain against baseline
> Three holes spaced by chain dimensions of 25 ± 0.1 mm each can land the third hole ±0.3 from the first — tolerances stack. Baseline dimensioning from the left edge (25, 50, 75, each ± 0.1) caps every hole's error at ±0.1 alone. Same part, same nominal spacing, three times the accumulated uncertainty — the arithmetic behind the baseline preference for anything that must assemble.

### Scale and geometric construction

The scale statement converts drawing space to reality, and its arithmetic occasionally graduates from convention to computation:

$$\text{true length} = \text{measured length} \times \text{scale denominator}$$

— a 48 mm feature on a 1:5 drawing is 240 mm of metal, and an enlargement scale (2:1) divides instead. Choosing scale is choosing legibility: the part as large as the sheet allows, standard ratios only, and never a scaled measurement taken from a print in preference to a written dimension — "do not scale drawing" is stamped precisely because paper stretches and copiers lie. The geometric constructions of the drafting board — bisecting lines and angles, dividing a line into equal parts by parallels, tangents to circles, ellipses by trammel or concentric circles, and the polygon constructions — survive as exam items and as the underlying moves every CAD sketch constraint automates: the software's "tangent" and "midpoint" snaps are Monge's compass work, executed silently.

### Sections, working drawings and CAD

**Sections** cut the object open to replace hidden-line clutter with visible interior: **full section** (cut straight through), **half section** (one quadrant removed — half interior, half exterior, symmetric parts), **offset section** (the cutting plane staggered through features), **revolved and removed sections** (a cross-section rotated in place or set aside — spokes and ribs), and **broken-out sections** for local peeks. Convention's fine print supplies questions: ribs, webs, shafts, bolts, and keys are *not* hatched in section even when the plane passes through them, precisely to keep the drawing readable.

The **working-drawing package** is the deliverable: **detail drawings** (one part each, complete for manufacture), the **assembly drawing** (parts together, balloon numbers keyed to the parts list, no manufacturing dimensions), the **bill of materials** tying balloons to part numbers and quantities, and the **title block** carrying identity — name, number, scale, projection symbol, material, revision. Revision discipline (letters, clouds, a revision table) makes the drawing a controlled document, the configuration-management idea in its oldest and most durable form. **CAD** replatformed all of it — layers standing in for line weights, model space and paper space, associative dimensions that follow geometry, and 3D models from which views are generated rather than drawn — but the standards govern the output unchanged: a CAD drawing with the wrong projection symbol is wrong in exactly the old way, and the exam's conventions outlive every software release.

> [!tip] Read drawings the way they were made
> Orient by the title block, confirm the projection symbol, find the front view, then walk the others against it — hidden lines in one view resolving to visible edges in another. Ten minutes with any real machine drawing, read in that order, teaches more convention than an hour of lists; the exam's questions are that walk, one step at a time.

## Further study

Books, in the order a reviewer would reach for them:

- **French and Vierck, *Engineering Drawing and Graphic Technology*** — the classic the conventions come from.
- **Giesecke et al., *Technical Drawing*** — the standard classroom text, exhaustively illustrated.
- **Jensen and Helsel, *Engineering Drawing and Design*** — the trade-friendly alternative.
- **ASME Y14.5 (GD&T) primers** — the tolerancing symbols decoded.

Video, for topics that resist reading:

- **first- versus third-angle explainers (The Efficient Engineer, CAD channels)** — the projection conventions animated.
- **GD&T Basics** — feature-control frames symbol by symbol.
- **SolidWorks/Fusion tutorial channels** — modern practice atop the old grammar.
- **Technical drawing course playlists (NPTEL, engineering graphics)** — full traditional treatment.

*Curriculum source: CHED Memorandum Order No. 97, s. 2017 — BSME program.*
