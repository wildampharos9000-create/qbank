---
type: drill-set
generated: drill_to_md
drill: edraw-engineering-drawing-and-standards
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Engineering Drawing
semester: 1st Year - 2nd Semester
topic: "Engineering drawing & standards"
companion: "[[Engineering drawing & standards - Reviewer]]"
tags:
  - drill
---
# Engineering drawing & standards - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Engineering drawing & standards - Reviewer]].

## Formulas from memory

> [!question]- EDSF1. ISO 216 A-series constant sheet aspect ratio $L/W$ and base A0 exact dimensions
> $$\frac{L}{W} = \sqrt{2} \approx 1.4142$$ A0 has nominal area $1\text{ m}^2$ with $W_0 = 2^{-1/4}\text{ m} \approx 841\text{ mm}$ and $L_0 = 2^{1/4}\text{ m} \approx 1189\text{ mm}$.

> [!question]- EDSF2. Nominal area $A_n$ of an ISO 216 $\text{A}n$ sheet and linear scaling factor between $\text{A}n_1$ and $\text{A}n_2$
> $$A_n = 2^{-n}\text{ m}^2 \qquad \text{Linear factor} = (\sqrt{2})^{n_1 - n_2}$$ Stepping up one size (e.g., A4 to A3) multiplies linear dimensions by $\sqrt{2} \approx 141.4\%$ and doubles area.

> [!question]- EDSF3. ISO 5457 usable drawing-field width and height for landscape A2 to A4 sheets ($20\text{ mm}$ left filing margin, $10\text{ mm}$ other borders)
> $$W_{\text{usable}} = L_{\text{sheet}} - 20\text{ mm} - 10\text{ mm} = L_{\text{sheet}} - 30\text{ mm}$$ $$H_{\text{usable}} = W_{\text{sheet}} - 10\text{ mm} - 10\text{ mm} = W_{\text{sheet}} - 20\text{ mm}$$

> [!question]- EDSF4. Drawing scale (representative fraction $\text{RF}$) relating drawn length to actual object length
> $$\text{Scale} = \text{RF} = \frac{L_{\text{drawing}}}{L_{\text{actual}}}$$ Dimensionless ratio (same units for both lengths): $1:n$ reduced, $1:1$ full size, $n:1$ enlarged.

> [!question]- EDSF5. Area scale factor relating drawn area $A_{\text{drawing}}$ to actual area $A_{\text{actual}}$ at linear scale $\text{RF}$
> $$\frac{A_{\text{drawing}}}{A_{\text{actual}}} = \text{RF}^2$$ Drawn area scales by the square of the linear representative fraction.

> [!question]- EDSF6. Regular hexagon distance across flats $F$ in terms of distance across corners $D$ (and its inverse)
> $$F = \frac{\sqrt{3}}{2}D \approx 0.8660\,D \qquad \Longleftrightarrow \qquad D = \frac{2}{\sqrt{3}}F \approx 1.1547\,F$$ Each hexagon side equals $s = D/2$.

> [!question]- EDSF7. Center-to-center distance $C$ for two externally tangent circles and two internally tangent circles of radii $R_1$ and $R_2$
> $$C_{\text{external}} = R_1 + R_2 \qquad C_{\text{internal}} = |R_1 - R_2|$$ The exact point of tangency $T$ lies on the straight line connecting the two centers.

> [!question]- EDSF8. Cartesian coordinates $(x_a, y_a)$ of an arc center at distances $C_1$ from $O_1(0, 0)$ and $C_2$ from $O_2(d, 0)$
> $$x_a = \frac{d^2 + C_1^2 - C_2^2}{2d} \qquad y_a = \sqrt{C_1^2 - x_a^2}$$ Requires $C_1 + C_2 > d$ (triangle inequality) for a real intersection.

> [!question]- EDSF9. Exact coordinates of the external tangent point $T_1$ on boss $O_1(0, 0)$ (radius $R_1$) toward fillet center $O_{\text{arc}}(x_a, y_a)$ at distance $C_1 = R_1 + R$
> $$T_1 = \left(\frac{R_1}{C_1}x_a,\; \frac{R_1}{C_1}y_a\right)$$ Lies on segment $O_1 O_{\text{arc}}$ at fraction $R_1 / C_1$ from $O_1$.

> [!question]- EDSF10. Single-part tolerance $T$ from upper and lower limits of size
> $$T = \text{Upper limit} - \text{Lower limit}$$ Expressed in $\text{mm}$ or $\text{in.}$, and always a positive (unsigned) magnitude.

> [!question]- EDSF11. Allowance (minimum clearance) and maximum clearance $C_{\max}$ for a mating hole and shaft
> $$\text{Allowance} = C_{\min} = H_{\min} - S_{\max} \qquad C_{\max} = H_{\max} - S_{\min}$$ Positive allowance guarantees clearance; negative allowance gives maximum interference.

> [!question]- EDSF12. Sum-of-tolerances verification check for a mating hole ($T_h$) and shaft ($T_s$)
> $$C_{\max} - C_{\min} = T_h + T_s$$ The spread between maximum and minimum clearance must equal the sum of the two part tolerances.


## Problems with fresh numbers

### EDSP1

A detail view on an ISO 216 A3 sheet contains a reference line of length 150 mm and a shaded region of area 3500 $\text{mm}^2$. The sheet is enlarged without distortion to ISO size A1 (stepping up 2 ISO size step(s)).

> [!question]- Part 1. Find the enlarged line length $L_2$ on the A1 sheet (in mm).
> **Hint**
>
> Each ISO step up multiplies linear dimensions by $\sqrt{2}$, so $L_2 = L_1 (\sqrt{2})^{n_1 - n_2}$.
>
> **Work**
>
> $L_2 = (150)(\sqrt{2})^2 = (150)(2.0000) = 300.0\text{ mm}$ (linear enlargement $200.0\%$).
>
> **Answer:** $L_2 = 300.0$ mm

> [!question]- Part 2. Find the enlarged shaded area $A_2$ on the A1 sheet (in $\text{mm}^2$).
> **Hint**
>
> Each ISO step up doubles area: $A_2 = A_1 \cdot 2^{n_1 - n_2}$.
>
> **Work**
>
> $A_2 = (3500)(2^2) = (3500)(4) = 14,000\text{ mm}^2$.
>
> **Answer:** $A_2 = 14,000$ mm^2

### EDSP2

A stepped drive shaft with actual length 1350 mm and maximum diameter 190 mm is drawn at a reduced scale of 1:5 in landscape orientation on an ISO 5457 sheet of trimmed width 594 mm (with a 20 mm left filing margin and 10 mm right border).

> [!question]- Part 1. Find the drawn shaft length $L_{\text{drawing}}$ and drawn diameter $D_{\text{drawing}}$ on paper (in mm).
> **Hint**
>
> Multiply actual dimensions by $\text{RF} = 1/n$.
>
> **Work**
>
> $L_{\text{drawing}} = 1350/5 = 270.0\text{ mm}$; $D_{\text{drawing}} = 190/5 = 38.0\text{ mm}$.
>
> **Answer:** $L_drawing = 270.0$ mm; $D_drawing = 38.00$ mm

> [!question]- Part 2. Find the remaining horizontal space $M_x$ inside the usable drawing frame (in mm).
> **Hint**
>
> Usable width is $W_{\text{usable}} = L_{\text{sheet}} - 20 - 10$; then $M_x = W_{\text{usable}} - L_{\text{drawing}}$.
>
> **Work**
>
> $W_{\text{usable}} = 594 - 30 = 564\text{ mm}$; $M_x = 564 - 270.0 = 294.0\text{ mm}$.
>
> **Answer:** $M_x = 294.0$ mm

### EDSP3

A miniature instrument pawl is drawn at an enlarged ISO 5455 scale of 10:1. On paper, a slot length measures 55.0 mm and its projected face area measures 1,600 $\text{mm}^2$.

> [!question]- Part 1. Find the true slot length $L_{\text{actual}}$ (the numerical dimension written on the drawing, in mm).
> **Hint**
>
> For enlarged scale $n:1$, $\text{RF} = n$, so $L_{\text{actual}} = L_{\text{drawing}} / n$.
>
> **Work**
>
> $L_{\text{actual}} = 55.0 / 10 = 5.50\text{ mm}$.
>
> **Answer:** $L_actual = 5.500$ mm

> [!question]- Part 2. Find the actual face area $A_{\text{actual}}$ of the pawl (in $\text{mm}^2$).
> **Hint**
>
> Area scales by $\text{RF}^2 = n^2$, so $A_{\text{actual}} = A_{\text{drawing}} / n^2$.
>
> **Work**
>
> $A_{\text{actual}} = 1,600 / 10^2 = 16.00\text{ mm}^2$.
>
> **Answer:** $A_actual = 16.00$ mm^2

### EDSP4

A standard hexagonal bolt head is dimensioned across flats as $F_1 = 38$ mm. On the same assembly, a separate hexagonal locknut must fit inside a circular counterbore that limits its across-corners diameter to $D_2 = 64$ mm.

> [!question]- Part 1. Find the bolt head distance across corners $D_1$ and side length $s_1$ (in mm).
> **Hint**
>
> $D = (2/\sqrt{3})F$ and each side of a regular hexagon equals $s = D/2$.
>
> **Work**
>
> $D_1 = \frac{2}{\sqrt{3}}(38) = 43.88\text{ mm}$; $s_1 = D_1/2 = 21.94\text{ mm}$.
>
> **Answer:** $D_1 = 43.88$ mm; $s_1 = 21.94$ mm

> [!question]- Part 2. Find the maximum across-flats wrench size $F_2$ for the locknut (in mm).
> **Hint**
>
> $F = (\sqrt{3}/2)D$.
>
> **Work**
>
> $F_2 = \frac{\sqrt{3}}{2}(64) = 55.43\text{ mm}$.
>
> **Answer:** $F_2 = 55.43$ mm

### EDSP5

A forged machine link has two circular bosses centered on the $x$-axis at $O_1(0, 0)$ with radius $R_1 = 30$ mm and $O_2(115, 0)$ with radius $R_2 = 28$ mm. The upper profile joins both bosses with a concave external tangent fillet arc of radius $R = 75$ mm.

> [!question]- Part 1. Find the construction-arc radii $C_1$ and $C_2$ swung from $O_1$ and $O_2$ (in mm).
> **Hint**
>
> For external circle tangency, $C_1 = R_1 + R$ and $C_2 = R_2 + R$.
>
> **Work**
>
> $C_1 = 30 + 75 = 105.0\text{ mm}$; $C_2 = 28 + 75 = 103.0\text{ mm}$.
>
> **Answer:** $C_1 = 105.0$ mm; $C_2 = 103.0$ mm

> [!question]- Part 2. Compute the fillet center coordinates $(x_a, y_a)$ in mm.
> **Hint**
>
> $x_a = (d^2 + C_1^2 - C_2^2)/(2d)$ and $y_a = \sqrt{C_1^2 - x_a^2}$.
>
> **Work**
>
> $x_a = (115^2 + 105^2 - 103^2)/(2\cdot115) = 59.31\text{ mm}$; $y_a = \sqrt{105^2 - 59.31^2} = 86.65\text{ mm}$.
>
> **Answer:** $x_a = 59.31$ mm; $y_a = 86.65$ mm

> [!question]- Part 3. Find the exact coordinates $(T_{1x}, T_{1y})$ of the tangent point on boss $O_1$ (in mm).
> **Hint**
>
> $T_1$ lies on segment $O_1 O_{\text{arc}}$ at fraction $R_1/C_1$ from $O_1$.
>
> **Work**
>
> $T_{1x} = (30/105)(59.31) = 16.95\text{ mm}$; $T_{1y} = (30/105)(86.65) = 24.76\text{ mm}$.
>
> **Answer:** $T_1x = 16.95$ mm; $T_1y = 24.76$ mm

### EDSP6

Two circular bosses centered at $O_1(0, 0)$ (radius $R_1 = 24$ mm) and $O_2(120, 0)$ (radius $R_2 = 18$ mm) are enclosed by a single internal tangent arc of radius $R_{\text{enc}} = 120$ mm.

> [!question]- Part 1. Find the internal-tangency construction radii $C_{1,\text{int}}$ and $C_{2,\text{int}}$ (in mm).
> **Hint**
>
> For an enclosing internal tangent arc, subtract each boss radius: $C_{i,\text{int}} = R_{\text{enc}} - R_i$.
>
> **Work**
>
> $C_{1,\text{int}} = 120 - 24 = 96.0\text{ mm}$; $C_{2,\text{int}} = 120 - 18 = 102.0\text{ mm}$.
>
> **Answer:** $C_1,int = 96.00$ mm; $C_2,int = 102.0$ mm

> [!question]- Part 2. Compute the enclosing arc center abscissa $x_e$ and vertical offset magnitude $y_e$ from the $x$-axis (in mm).
> **Hint**
>
> Use $x_e = (d^2 + C_{1,\text{int}}^2 - C_{2,\text{int}}^2)/(2d)$ and $y_e = \sqrt{C_{1,\text{int}}^2 - x_e^2}$.
>
> **Work**
>
> $x_e = (120^2 + 96^2 - 102^2)/(2\cdot120) = 55.05\text{ mm}$; $y_e = \sqrt{96^2 - 55.05^2} = 78.65\text{ mm}$.
>
> **Answer:** $x_e = 55.05$ mm; $y_e = 78.65$ mm

### EDSP7

A working drawing specifies a mating bore with limits $H_{\max} = 40.035$ mm and $H_{\min} = 40.000$ mm, and a journal shaft with limits $S_{\max} = 39.990$ mm and $S_{\min} = 39.970$ mm.

> [!question]- Part 1. Find the hole tolerance $T_h$ and shaft tolerance $T_s$ (in mm).
> **Hint**
>
> Tolerance is always positive: $T = \text{Upper limit} - \text{Lower limit}$.
>
> **Work**
>
> $T_h = 40.035 - 40.000 = 0.035\text{ mm}$; $T_s = 39.990 - 39.970 = 0.020\text{ mm}$.
>
> **Answer:** $T_h = 0.03500$ mm; $T_s = 0.02000$ mm

> [!question]- Part 2. Compute the allowance ($H_{\min} - S_{\max}$, keep sign) and maximum clearance $C_{\max}$ (in mm).
> **Hint**
>
> $\text{Allowance} = H_{\min} - S_{\max}$ (negative means interference at MMC); $C_{\max} = H_{\max} - S_{\min}$. Check $C_{\max} - \text{Allowance} = T_h + T_s$.
>
> **Work**
>
> $\text{Allowance} = 40.000 - 39.990 = 0.010\text{ mm}$; $C_{\max} = 40.035 - 39.970 = 0.065\text{ mm}$.
>
> **Answer:** $Allowance = 0.010000$ mm; $C_max = 0.06500$ mm


## Terms

> [!question]- EDST1. Standard vs. Code (Shigley Ch. 1)
> A **standard** is a set of specifications for parts, materials, or processes to achieve uniformity, efficiency, and specified quality (e.g., ISO 216, ASME Y14.2). A **code** governs analysis, design, manufacture, and construction to achieve safety, efficiency, and performance (e.g., ASME BPVC, PSME Code), and is often adopted into law.

> [!question]- EDST2. Key ASME Y14 mechanical drafting standards (Y14.1, Y14.2, Y14.3, Y14.5, Y14.100)
> **Y14.1/Y14.1M**: inch and metric drawing sheets; **Y14.2**: line conventions and lettering; **Y14.3**: orthographic and pictorial views; **Y14.5**: dimensioning and tolerancing (GD&T); **Y14.100**: engineering drawing practices.

> [!question]- EDST3. Key ISO mechanical drafting standards (ISO 128, 216, 3098, 5455, 5456-2, 5457)
> **ISO 128**: lines; **ISO 216**: A-series paper sizes; **ISO 3098**: technical lettering; **ISO 5455**: scales; **ISO 5456-2**: orthographic projection; **ISO 5457**: sheet layout and title-block borders.

> [!question]- EDST4. Title block, revision block, and Bill of Materials (BOM) locations on an ISO 5457 sheet
> **Title block**: lower-right corner (max $180\text{ mm}$ wide so it stays visible when folded to A4). **Revision block**: upper-right corner reading downward. **BOM / Parts List**: stacked directly above the title block reading upward (or upper-right below the revision block).

> [!question]- EDST5. Alphabet of Lines two-width system ($2:1$ ratio)
> **Thick lines** ($\approx 0.6\text{ mm}$): visible (object), cutting-plane, short break, and chain (surface treatment). **Thin lines** ($\approx 0.3\text{ mm}$): hidden, center, dimension, extension, leader, section/hatch, phantom, and long break.

> [!question]- EDST6. Phantom line vs. Chain line
> A **phantom line** is **thin** (long dash, two short dashes) showing alternate positions of moving parts, adjacent mating parts, or repeated detail. A **chain line** is **thick** (alternating long and short dashes) marking a surface that receives special treatment such as heat treatment or plating.

> [!question]- EDST7. Single-stroke Commercial Gothic lettering and its four horizontal guidelines
> Sans-serif letters of uniform stroke width equal to one pen or pencil stroke ($3\text{ to }3.5\text{ mm}$ high for notes, $5\text{ to }7\text{ mm}$ for titles). Guidelines: **cap line**, **waist line** ($\approx 2/3$ cap height), **base line**, and **drop line** ($\approx 1/3$ below base).

> [!question]- EDST8. Graphite lead hardness scale (`9H` to `7B`) and meaning of `F`
> Ordered hardest/lightest to softest/darkest: $9\text{H} \to 2\text{H} \to \text{H} \to \text{F} \to \text{HB} \to \text{B} \to 7\text{B}$. **F** means *Fine point* (between H and HB). Use **4H-6H** for construction lines, **2H-3H** for thin lines, and **H-HB** for thick visible lines and lettering.

> [!question]- EDST9. Compass vs. dividers vs. French (irregular) curve
> A **compass** draws circles and arcs; **dividers** transfer equal distances or step off divisions without marking lead; a **French curve** draws smooth non-circular curves by matching at least three consecutive plotted points per segment.

> [!question]- EDST10. Ogee (reverse) curve
> A smooth S-shaped curve connecting two parallel offset lines using two circular arcs of opposite curvature that are externally tangent to each other at an inflection point $T$.

> [!question]- EDST11. Involute, cycloid, and Archimedean spiral (definitions and mechanical uses)
> **Involute**: path of the end of a taut string unwound from a base circle (standard gear teeth). **Cycloid**: path of a point on a circle rolling along a line or another circle (cycloidal gears, Roots lobes). **Archimedean spiral**: $r = a\theta$, constant radial advance per revolution (uniform-velocity cams, scroll vanes).

> [!question]- EDST12. Limits of size, tolerance, and allowance
> **Limits of size**: the two extreme permissible sizes of a feature. **Tolerance**: total permissible single-part variation ($\text{Upper} - \text{Lower}$, always positive). **Allowance**: intentional difference between MMC of two mating parts ($H_{\min} - S_{\max}$, signed).


## Theory check

> [!question]- EDSC1. Why does halving an ISO 216 A-series sheet along its long side preserve the exact same shape, whereas ANSI A-E sheets do not?
> ISO 216 fixes $L/W = \sqrt{2}$, so halving $L$ gives $W/(L/2) = 2/\sqrt{2} = \sqrt{2}$. ANSI starts at $8.5 \times 11\text{ in.}$ ($1.294 \neq \sqrt{2}$) and doubles the short side, alternating aspect ratios between $1.294$ and $1.545$.

> [!question]- EDSC2. If a $240\text{ mm}$ bracket with a $30^\circ$ chamfer is drawn at $1:4$ scale, what line length is drawn on paper, what linear dimension is printed, and what chamfer angle is drawn?
> The line on paper is $240/4 = 60\text{ mm}$ long, the printed dimension text still reads **$240$** (true full-size dimension), and the angle remains **$30^\circ$** (angles are never scaled).

> [!question]- EDSC3. State the precedence of coincident lines in orthographic views, and note what happens when a cutting plane lies on an axis of symmetry.
> Strict hierarchy: **Visible line > Hidden line > Centerline**. When a cutting plane coincides with a symmetry axis, the thick **cutting-plane line** overrides the thin centerline.

> [!question]- EDSC4. Which way do cutting-plane arrowheads point, and how does an extension line meet the object outline and dimension line?
> Cutting-plane arrows point in the **direction of sight** (looking at the cut surface). An extension line leaves a visible **$1.5\text{ mm}$ gap** from the part outline and extends **$3\text{ mm}$** past the dimension arrowhead.

> [!question]- EDSC5. Why are second-angle (Quadrant II) and fourth-angle (Quadrant IV) orthographic projections never used on engineering drawings?
> Unfolding the horizontal plane $H$ by rotating it $90^\circ$ clockwise into the frontal plane $V$ causes the top view and front view to fold directly on top of each other and overlap.

> [!question]- EDSC6. Compare observer-object-plane order, Top view placement, Right-side view placement, and title-block symbol for First-Angle (ISO) vs. Third-Angle (ASME) projection.
> **First-Angle (ISO)**: Observer -> Object -> Plane; Top sits **below** Front; Right-side sits on the **left**; symbol has **trapezoid on the left, circles on the right**. **Third-Angle (ASME)**: Observer -> Plane -> Object; Top sits **above** Front; Right-side sits on the **right**; symbol has **circles on the left, trapezoid on the right**.

> [!question]- EDSC7. What projection convention split exists in Philippine engineering practice, and how do you avoid reading a drawing backward?
> Philippine engineering schools and US-aligned shops predominantly use **third-angle (ASME Y14.3)**, whereas PNS/ISO standards and imported European or Asian OEM drawings use **first-angle (ISO 5456-2)**. Always check the truncated-cone projection symbol in the title block first.

> [!question]- EDSC8. What inclination angle is specified for inclined Gothic lettering under ISO 3098 vs. ASME/US texts, and when are lowercase letters used on drawings?
> ISO 3098 specifies **$75^\circ$** from the horizontal ($15^\circ$ from vertical), while ASME/US texts specify **$68^\circ$** (a $2:5$ slope). Notes use all uppercase by default; lowercase appears only for standard unit symbols or abbreviations like `mm`, `kg`, `kPa`, and `rpm`.

> [!question]- EDSC9. What angle increments can a paired $45^\circ$ and $30^\circ\text{-}60^\circ$ triangle draw, and what is the primary geometric requirement of a freehand technical sketch?
> Paired triangles draw any multiple of **$15^\circ$** ($15^\circ, 75^\circ, 105^\circ, \dots$). A freehand sketch is not drawn to ruler scale, but it must stay **strictly proportional** (blocked in first, with circles sketched via a square and $0.707\,r$ diagonal marks).

> [!question]- EDSC10. How does the word 'drawing' differ in metalworking vs. technical drafting, and why can an allowance be negative while a tolerance cannot?
> In metalworking, *drawing out*, *cold drawing*, and *spinning* are plastic metal-forming processes rather than drafting. A **tolerance** is the unsigned width of one part's scatter ($\text{Upper} - \text{Lower} > 0$), whereas **allowance** ($H_{\min} - S_{\max}$) is signed: positive for clearance fits, negative for interference fits.
