---
type: reviewer
area: "Machine Design, Materials and Shop Practice"
subject: Engineering Drawing
topic: "Engineering drawing & standards"
drill: edraw-engineering-drawing-and-standards
board-subject: MD
tags:
  - engineering-drawing
  - reviewer
---

# Engineering drawing & standards - Reviewer

> [!abstract] What this lesson asks for
> - Distinguish a standard from a code and match ISO, ASME Y14, and PNS drafting standards.
> - Compute ISO 216 A-series dimensions, area ratios, drawing scales, and minimum sheet sizes.
> - Identify Alphabet of Lines weights, dash patterns, and coincident-line precedence.
> - Recall Commercial Gothic lettering rules, pencil grades, triangle angles, and sketching rules.
> - Solve external/internal circle tangencies, tangent points, and hexagon flats vs. corners.
> - Distinguish first-angle (ISO) and third-angle (ASME) views, quadrants, and symbols.
> - Calculate drawing-level limits of size, tolerances, allowances, and maximum clearance.

Full treatment, derivations, and every worked step: [[Engineering drawing & standards]].

## 1. Terms

- **Standard vs. code:** A **standard** governs parts, materials, or processes for uniformity, efficiency, and specified quality (ISO 216, ASME Y14.2). A **code** governs analysis, design, manufacture, and construction for safety, efficiency, and performance (ASME BPVC, PSME Code), often adopted into law.
- **Standards bodies:** **ISO** (ISO 128 lines, 216 paper, 3098 lettering, 5455 scales, 5456-2 projection, 5457 layout); **ASME/ANSI** (Y14.1/Y14.1M sheets, Y14.2 lines/lettering, Y14.3 views, Y14.5 GD&T, Y14.100 practices); **PNS/BPS** (Philippine ISO adoptions); **JIS** B 0001; **DIN** 476; **BS** 8888.
- **ISO A-series vs. ANSI sheets:** ISO 216 halves each sheet along its long side with constant $L/W=\sqrt{2}$, from A0 ($841\times1189\text{ mm}$, $1\text{ m}^2$) to A4 ($210\times297\text{ mm}$, $1/16\text{ m}^2$). ANSI/ASME Y14.1 starts at A ($8.5\times11\text{ in.}$) and doubles the short side to E ($34\times44\text{ in.}$), alternating aspect ratios $1.294$ and $1.545$.
- **Sheet blocks (ISO 5457):** $20\text{ mm}$ left filing margin; $10\text{ mm}$ other borders (A2 to A4). Title block sits lower right (max $180\text{ mm}$ wide); revision block sits upper right reading down; BOM sits above the title block reading up.

![[ed-01-iso-sheet-sizes-and-layout.webp|420]]
*ISO 216 A0 to A4 nested sheets and ISO 5457 / ASME Y14.1 layout. Section 2.2.*

- **Alphabet of lines ($2:1$ width ratio):** **Thick** ($\approx0.6\text{ mm}$): visible (solid), cutting-plane (arrows point in direction of sight), short break (wavy), chain (surface treatment). **Thin** ($\approx0.3\text{ mm}$): hidden (short dashes), center (alternating long/short), dimension, extension ($1.5\text{ mm}$ gap from part, $3\text{ mm}$ past arrow), leader (arrow to edge, dot inside), section/hatch ($45^\circ$), phantom (alternate positions), long break (zigzags).
- **Line precedence:** **Visible > Hidden > Centerline**; cutting-plane overrides centerline.

![[ed-02-alphabet-of-lines-and-precedence.webp|420]]
*ASME Y14.2 / ISO 128 line types and coincident-line precedence. Section 3.2.*

- **Commercial Gothic lettering:** Single-stroke, sans-serif, uppercase by default (lowercase for unit symbols like `mm`, `kg`, `kPa`, `rpm`). Height: $3\text{ to }3.5\text{ mm}$ (notes), $5\text{ to }7\text{ mm}$ (titles). Vertical ($90^\circ$) or inclined ($75^\circ$ ISO 3098; $68^\circ$ or $2:5$ slope ASME).[^inclined-angle] Guidelines: cap, waist ($\approx2/3$), base, drop ($\approx1/3$).
- **Lead grades and instruments:** Hardest to softest: $9\text{H}\to2\text{H}\to\text{H}\to\text{F}\to\text{HB}\to\text{B}\to7\text{B}$. Use **4H to 6H** (construction), **2H to 3H** (thin), **H to HB** (visible/lettering). **F** means *fine point*. Paired $45^\circ$ and $30^\circ\text{–}60^\circ$ triangles give **$15^\circ$** increments. **Compass** draws arcs; **dividers** step distances; **French curve** matches at least three points.
- **Sketching:** Not to ruler scale, but strictly proportional. Block in first; sketch circles with a square and diagonals at $0.707\,r$.

![[ed-03-gothic-lettering-and-pencil-grades.webp|420]]
*Commercial Gothic guidelines and 9H to 7B graphite hardness scale. Section 4.2.*

- **Engineering curves:** **Ellipse** (oblique cylinder cut, isometric circles); **parabola** (reflectors, bending moments); **hyperbola** (isotherms, cooling towers); **involute** (standard gear teeth); **cycloid/epi/hypo** (cycloidal gears, Roots lobes); **Archimedean spiral** (uniform-velocity cams, scroll vanes).
- **Projection systems:** Rotating $H$ by $90^\circ$ clockwise keeps views separate in Quadrants I and III only (II and IV overlap). **First-angle (ISO 5456-2):** Observer $\to$ Object $\to$ Plane; Top below Front, Right on Left; symbol has **trapezoid left, circles right**. **Third-angle (ASME Y14.3):** Observer $\to$ Plane $\to$ Object; Top above Front, Right on Right; symbol has **circles left, trapezoid right**.

![[ed-05-first-vs-third-angle-projection.webp|420]]
*First-angle (ISO) vs. third-angle (ASME) layouts and symbols. Section 6.2.*

- **Limits, tolerance, allowance:** **Limits of size** are the two extreme permissible sizes. **Tolerance** is the total permissible variation of one part (always positive). **Allowance** is the intentional MMC difference between mating parts (smallest hole minus largest shaft).

## 2. Formulas

### Sheet Sizes and Scales (ISO 216, 5455, 5457)
$$\frac{L}{W}=\sqrt{2}\approx1.4142, \qquad A_n=2^{-n}\text{ m}^2$$
$$\text{RF}=\frac{L_{\text{drawing}}}{L_{\text{actual}}}, \qquad \frac{A_{\text{drawing}}}{A_{\text{actual}}}=\text{RF}^2$$
- $L,W$: sheet dims ($\text{mm}$); $n=0\text{ to }4$ (A0 to A4); $\text{RF}$: dimensionless scale ($1:n$ reduced, $n:1$ enlarged).
- ISO 5457 usable field (A2 to A4): subtract $30\text{ mm}$ horizontal, $20\text{ mm}$ vertical.

| Size | $\text{mm}$ | Area | Closest ANSI |
|---|---|---|---|
| A0 | $841\times1189$ | $1\text{ m}^2$ | E ($34\times44\text{ in.}$) |
| A1 | $594\times841$ | $1/2\text{ m}^2$ | D ($22\times34\text{ in.}$) |
| A2 | $420\times594$ | $1/4\text{ m}^2$ | C ($17\times22\text{ in.}$) |
| A3 | $297\times420$ | $1/8\text{ m}^2$ | B ($11\times17\text{ in.}$) |
| A4 | $210\times297$ | $1/16\text{ m}^2$ | A ($8.5\times11\text{ in.}$) |

### Geometric Constructions and Tangencies
$$F=\frac{\sqrt{3}}{2}D\approx0.8660\,D \iff D=\frac{2}{\sqrt{3}}F\approx1.1547\,F$$
$$C_{\text{ext}}=R_1+R_2, \qquad C_{\text{int}}=|R_1-R_2|$$
$$x_a=\frac{d^2+C_1^2-C_2^2}{2d}, \qquad y_a=\sqrt{C_1^2-x_a^2}$$
- $F$: hexagon across flats; $D$: across corners; $C$: center distance; $R_1,R_2$: radii; $d$: base center distance (all $\text{mm}$). Check: $C_1+C_2>d$.

![[ed-04-geometric-constructions-and-tangencies.webp|420]]
*External fillet tangent-arc construction and tangency laws. Section 5.2.*

### Limits, Tolerance, and Allowance (ASME Y14.5)
$$T=\text{Upper}-\text{Lower}, \qquad \text{Allowance}=C_{\min}=H_{\min}-S_{\max}$$
$$C_{\max}=H_{\max}-S_{\min}, \qquad C_{\max}-C_{\min}=T_h+T_s$$
- All in $\text{mm}$ (or $\text{in.}$); $T>0$. Positive allowance = clearance; negative = interference.

## 3. Worked answers

### 1. ISO 216 A0, A4, and A4-to-A3 enlargement
- Given: $L_0W_0=1\text{ m}^2$, $L_0/W_0=\sqrt{2}$.
- $W_0=2^{-1/4}\text{ m}=840.9\text{ mm}\approx841\text{ mm}$
- $L_0=2^{1/4}\text{ m}=1189.2\text{ mm}\approx1189\text{ mm}$
- $W_4=840.9/(\sqrt{2})^4=210.2\text{ mm}\approx210\text{ mm}$
- $L_4=1189.2/4=297.3\text{ mm}\approx297\text{ mm}$
- Enlargement: $\sqrt{2}\times100\%=141.4\%$ (copier $141\%$)
- $\boxed{\text{A0}=841\times1189\text{ mm},\; \text{A4}=210\times297\text{ mm},\; 141.4\%}$

### 2. Drawing scale and minimum ISO sheet size
- Given: $L_{\text{act}}=1350\text{ mm}$, $D_{\text{act}}=180\text{ mm}$, scale $1:5$, ISO 5457 landscape ($20\text{ mm}$ left, $10\text{ mm}$ others).
- $L_{\text{drw}}=(1/5)(1350\text{ mm})=270.0\text{ mm}$
- $D_{\text{drw}}=(1/5)(180\text{ mm})=36.0\text{ mm}$
- A4 usable width $=297-30=267\text{ mm}<270.0\text{ mm}$ (fails)
- A3 usable width $=420-30=390\text{ mm}>270.0\text{ mm}$ (fits; height $277\text{ mm}$)
- Written length dimension $=1350$ (true full size)
- $\boxed{270.0\times36.0\text{ mm},\; \text{A3},\; \text{Text}=1350}$

### 3. Tangent fillet arc center and tangent points
- Given: $O_1(0,0), R_1=30\text{ mm}$; $O_2(120,0), R_2=20\text{ mm}$ ($d=120\text{ mm}$); external $R=50\text{ mm}$; internal $R_{\text{enc}}=150\text{ mm}$.
- $C_1=30+50=80.0\text{ mm}$; $C_2=20+50=70.0\text{ mm}$
- $x_a=(120^2+80^2-70^2)/(2\times120)=66.25\text{ mm}$
- $y_a=\sqrt{80^2-66.25^2}=44.84\text{ mm}$
- $T_1=(30/80)(66.25,44.84)=(24.84,16.82)\text{ mm}$
- $T_2=(120+(20/70)(66.25-120),(20/70)(44.84))=(104.64,12.81)\text{ mm}$
- $C_{1,\text{int}}=150-30=120.0\text{ mm}$; $C_{2,\text{int}}=150-20=130.0\text{ mm}$
- $\boxed{O_{\text{arc}}(66.25,44.84),\; T_1(24.84,16.82),\; T_2(104.64,12.81)\text{ mm};\; C_{\text{int}}=120,130\text{ mm}}$

### 4. Mating hole and shaft limits
- Given: hole $40.000^{+0.025}_{-0.000}\text{ mm}$; shaft $39.975/39.950\text{ mm}$.
- $T_h=40.025-40.000=0.025\text{ mm}$; $T_s=39.975-39.950=0.025\text{ mm}$
- $\text{Allowance}=C_{\min}=40.000-39.975=+0.025\text{ mm}$ (clearance)
- $C_{\max}=40.025-39.950=+0.075\text{ mm}$
- Check: $0.075-0.025=0.050\text{ mm}=0.025+0.025$
- $\boxed{T_h=T_s=0.025\text{ mm},\; \text{Allowance}=+0.025\text{ mm},\; C_{\max}=+0.075\text{ mm}}$

## 4. Traps

1. **Standard vs. code:** Uniformity/efficiency/quality = *standard*; safety/efficiency/performance = *code*.
2. **Tolerance vs. limits vs. allowance:** Extreme permissible sizes = *limits*; positive single-part variation = *tolerance*; intentional mating difference ($H_{\min}-S_{\max}$) = *allowance*.
3. **Metalworking "drawing":** *Drawing out*, *cold drawing*, and *spinning* are metal-forming processes, not drafting.
4. **Scaled dimensions:** Only paper line length scales; printed numbers stay true size, angles never change, and area scales by $\text{RF}^2$.
5. **ISO vs. ANSI aspect ratio:** Only ISO A-series keeps $L/W=\sqrt{2}$ across sizes.
6. **Line precedence:** Visible > Hidden > Centerline.
7. **Cutting-plane arrows:** Point in the direction of sight.
8. **First-angle vs. third-angle flip:** First-angle puts Top below Front and Right left of Front. Verify the symbol first: circles left = third-angle; trapezoid left = first-angle.
9. **Quadrants II and IV:** Never used; top and front views overlap after rotating $H$ by $90^\circ$ clockwise.
10. **Pencil grade `F`:** *Fine point*, between `H` and `HB`.
11. **Triangle step:** $45^\circ$ + $30^\circ\text{–}60^\circ$ gives $15^\circ$ increments, not $10^\circ$.
12. **Extension line gap:** Leave $\approx1.5\text{ mm}$ gap from the object outline.
13. **Radius vs. diameter in tangency:** Always add radii ($R_1+R$), never diameters.

[^inclined-angle]: ISO 3098-2 specifies $75^\circ$ from horizontal; US/ASME texts specify a $2:5$ slope ($\approx68.2^\circ$, rounded to $68^\circ$).
