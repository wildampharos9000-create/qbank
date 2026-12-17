---
type: reading-pack
area: "Machine Design, Materials and Shop Practice"
subject: Engineering Drawing
topic: "Dimensioning Conventions, Welding-Fastener Symbols, and Assembly Working Drawings"
subtopic:
  - Functional Dimensioning & Datum Systems
  - Tolerance Stack-Up & Statistical Analysis
  - Geometric Dimensioning and Tolerancing (GD&T)
  - Threaded & Non-Threaded Fastener Conventions
  - AWS A2.4 and ISO 2553 Welding Symbols
  - Surface Texture & Machining Callouts
  - Assembly Working Drawings, BOM & Revision Control
concepts:
  - functional vs non-functional dimensioning and coordinate tabular layout
  - conical taper, chamfer, keyseat, knurl, and spotface callouts
  - worst-case vs root-sum-square (RSS) tolerance stack-up
  - ASME Y14.5 feature control frames, 3-2-1 datum reference frame, and Rule 1
  - MMC bonus tolerance and virtual condition calculations
  - blind tapped hole geometry, thread engagement, and standard fastener proportions
  - ISO metric, Unified, pipe (NPT/NPTF), and power thread callouts
  - AWS A2.4 vs ISO 2553 welding symbol anatomy and arrow-side conventions
  - intermittent chain and staggered fillet weld length-pitch calculations
  - ASME B46.1 and ISO 1302 surface texture, roughness Ra, and lay symbols
  - assembly working drawing types, sectioning rules, balloons, BOM, and ECO control
sources:
  - "Giesecke et al., Technical Drawing with Engineering Graphics, 15th ed., Ch. 11-14"
  - "French, Vierck & Foster, Engineering Drawing and Graphic Technology, 14th ed., Ch. 12-15"
  - "ASME Y14.5-2018 (Dimensioning and Tolerancing); ISO 129-1; ISO 8015"
  - "ASME Y14.6, B1.1, B1.20.1, B18.2.1; ISO 6410, ISO 965 (Screw Threads & Fasteners)"
  - "AWS A2.4 (Standard Symbols for Welding, Brazing, and Nondestructive Examination); ISO 2553"
  - "ASME B46.1; ISO 1302 / ISO 21920 (Surface Texture)"
  - "ASME Y14.100 (Engineering Drawing Practices)"
  - "Budynas & Nisbett, Shigley's Mechanical Engineering Design, 11th ed., Ch. 8-9"
status: unread
board-subject: MD
tags:
  - engineering-drawing
  - reading-pack
  - dimensioning
  - gdt
  - fasteners
  - welding-symbols
  - assembly-drawings
semester: 1st Year - 2nd Semester
needs:
  - "[[Projections, sections & working drawings]]"
---

# Dimensioning Conventions, Welding-Fastener Symbols, and Assembly Working Drawings

> [!abstract] Overview
> - **Section 1 (Functional dimensioning and tolerance stack-up):** moves past basic line spacing into functional datum selection, coordinate and ordinate CNC tables, special feature callouts (tapers, chamfers, opposite-side keyseats, knurls), and worst-case versus statistical Root-Sum-Square (RSS) axial stack-up.
> - **Section 2 (GD&T on working drawings):** decodes ASME Y14.5 feature control frames, the 3-2-1 datum reference frame, the 14 geometric characteristic symbols, Rule #1 (Envelope Principle) versus ISO 8015 Independence, MMC bonus tolerance, and virtual condition.
> - **Section 3 (Threaded and non-threaded fasteners):** covers blind tapped hole geometry ($118^\circ$ drill cone, engagement length, runout), pipe threads (NPT/NPTF), power threads (Acme, Square, Buttress), hex fastener drafting proportions, keys, pins, rivets, and schematic springs.
> - **Section 4 (AWS A2.4 and ISO 2553 welding symbols):** dissects every field around the reference line, contrasts AWS single-line versus ISO System A dual-line conventions, converts leg size $s$ to throat $t$, and computes intermittent staggered fillet weld lengths.
> - **Section 5 (Surface texture and shop notes):** explains roughness versus waviness, discrete $R_a$ calculation, all ASME B46.1 / ISO 1302 symbol zones, the seven standard lay codes, and shop process capability ranges.
> - **Section 6 (Assembly working drawings and revision control):** details working drawing taxonomy, assembly sectioning rules, aligned item balloons, upward-building Bills of Materials, drawing zoning, Engineering Change Orders (ECOs), and pre-release checking.

**Sources.** Giesecke et al., *Technical Drawing with Engineering Graphics* (15th ed., Ch. 11-14); French, Vierck & Foster, *Engineering Drawing and Graphic Technology* (14th ed., Ch. 12-15); ASME Y14.5-2018, Y14.6, Y14.100, B1.1, B1.20.1, B18.2.1, B46.1; AWS A2.4; ISO 129-1, ISO 965, ISO 1302 / 21920, ISO 2553, ISO 6410, ISO 8015; Budynas & Nisbett, *Shigley's Mechanical Engineering Design* (11th ed., Ch. 8-9).

**How to read this pack.** Sections 1, 2, 4, and 5 carry the heaviest calculation and symbol-decoding weight for the board exam; work through their examples with a calculator. Sections 3 and 6 bridge drafting standards to machine shop practice and assembly checking.

**Assumed background.** This pack builds directly on Sections 6 through 8 of [[Projections, sections & working drawings]] (basic dimension elements, chain vs. baseline stack-up, introductory thread and weld symbols, basic working drawings) and the line-weight and fit fundamentals in [[Engineering drawing & standards]]. It prepares you directly for [[Tolerances, fits & standards]], [[Tolerances and Manufacturing Allowances]], [[Screws and Fasteners]], [[Keys and Couplings]], and [[Welded Joints]].

---

## 1. Functional dimensioning and tolerance stack-up

A drawing can follow every line-spacing rule from [[Projections, sections & working drawings]] and still fail on the shop floor if the dimensions do not match how the part functions and how an inspector measures it. **Functional dimensioning** places tolerances where mating surfaces actually control clearance, alignment, or load transfer. Non-critical stock dimensions then absorb the leftover variation. *(ASME Y14.5-2018; ISO 129-1; Giesecke Ch. 11, p. 425)*

### 1.1 Functional dimensions and coordinate CNC tables

Every linear dimension on a mechanical print falls into one of three roles:
- **Functional dimension (F):** directly governs assembly fit or operating clearance (for example, the axial width of a bearing seat or the center distance between two meshing gears). Give functional dimensions direct tolerances from functional datums.
- **Non-functional dimension (NF):** defines geometry that does not mate closely with another part (such as external boss wall thickness). Leave it under the title block's general tolerance.
- **Auxiliary / reference dimension (AUX):** repeated solely for shop convenience or stock ordering, enclosed in parentheses such as `(140)`. Reference dimensions carry no inspection tolerance and never appear in a tolerance loop. *(ISO 129-1; Giesecke Ch. 11)*

When a CNC plate carries a dense grid of drilled and tapped holes, traditional baseline dimension lines stack up into an unreadable ladder. Two production alternatives keep the print clean:
1. **Ordinate (arrowless) dimensioning:** omits dimension lines and arrowheads entirely. Thin extension lines run from each feature to a single `0` datum origin along the X and Y axes, and the coordinate number sits directly at the end of each extension line.
2. **Coordinate (tabular) dimensioning:** labels every hole on the view with an alphanumeric tag (`A1`, `A2`, `B1`) and lists `X`, `Y`, `DIA`, and `DEPTH` in a table beside the view. CNC programmers read the table straight into machine coordinates. *(ASME Y14.5-2018; Giesecke Ch. 11)*

### 1.2 Dimensioning special mechanical features

Standard machined features carry dedicated callout conventions so machinists can cut and inspect them with standard shop gages without extra trigonometry:

- **Conical tapers:** a circular cone whose diameter changes uniformly along its length. Define a taper by its **taper ratio** $C$ (change in diameter per unit axial length) plus any two of the three linear dimensions ($D$, $d$, $L$), leaving the third as a reference or omitted so the cone is not over-constrained:
  $$C = \frac{D - d}{L}, \qquad \tan\left(\frac{\alpha}{2}\right) = \frac{D - d}{2L} = \frac{C}{2}$$
  where $D$ is the large diameter, $d$ is the small diameter, $L$ is the axial taper length, and $\alpha$ is the included cone angle. On the drawing, the **conical taper symbol** (an isosceles triangle pointing toward the small end) precedes the ratio, such as `1:10`. For a flat inclined wedge or gib, the **slope symbol** (a right triangle) denotes $S = (H - h)/L$. *(ISO 3040; ASME Y14.5-2018)*
- **Chamfers:** a $45^\circ$ chamfer uses the shorthand `width × 45°` (for example, `2 × 45°`): the cutter removes $2\text{ mm}$ along both legs. Any chamfer at an angle other than $45^\circ$ (such as $30^\circ$) must be dimensioned explicitly with a linear length and an angle.
- **Keyseats (shaft and hub bore):** never dimension a keyseat depth from the curved outer edge of a cylinder, because a machinist cannot seat a micrometer anvil on a sharp corner that was milled away.[^keyseat-std] Instead, dimension a **shaft keyseat** by width $b$ and the distance $S$ from the **opposite side of the shaft** to the bottom of the keyseat (checked directly with a micrometer), and dimension a **hub bore keyseat** by width $b$ and the distance $T$ from the **opposite side of the bore** to the top of the keyseat (checked with a caliper or gage). *(Giesecke Ch. 11; ASME B17.1)*
- **Knurls:** specify the pattern (`DIAMOND KNURL` or `STRAIGHT KNURL`), the pitch or diametral pitch, and the finished diameter after knurling (if a press fit requires it).
- **Counterbore vs. spotface:** both use the $\sqcup$ symbol, yet they serve different shop purposes. A **counterbore** (`CBORE`) cuts a deep cylindrical pocket to recess a socket-head cap screw flush below the surface. A **spotface** (`SF`) cuts a shallow flat seat (typically $1\text{ mm}$ to $2\text{ mm}$ deep, often left undimensioned in depth) on a rough casting solely to give a bolt head or washer a smooth, perpendicular bearing face. *(ASME Y14.5-2018; French Ch. 12)*

> [!info] Worst-Case vs. Root-Sum-Square (RSS) Tolerance Stack-Up
> **Tolerance stack-up** predicts the cumulative variation of a closing assembly gap $G$ caused by individual part tolerances $t_1, t_2, \dots, t_n$ in a 1D dimension loop.
>
> **Worst-case (arithmetic)** assumes every part simultaneously hits its extreme limit in the same unfavorable direction to guarantee $100\%$ interchangeability. **Statistical (RSS)** assumes independent, centered normal part distributions (typically $\pm 3\sigma$) because mass-produced parts rarely hit their worst limits at the same time.
>
> Formula: $T_{\text{WC}} = \sum_{i=1}^{n} |t_i|$ and $T_{\text{RSS}} = \sqrt{\sum_{i=1}^{n} t_i^2}$
>
> Units: $\text{mm}$ or $\text{in.}$ (all bilateral half-tolerances $t_i$ in consistent units).
>
> *(Giesecke Ch. 11, p. 458; Shigley Ch. 1, p. 22)*

### 1.3 Limit dimensioning and ASME vs. ISO defaults

Tolerances on linear sizes appear in three standard formats: **limit dimensioning** (stacked upper and lower limits, such as `25.05 / 24.95`, preferred in high-volume production because operators read pass/fail bounds without mental arithmetic), **equal bilateral** (`25.00 ± 0.05`), and **unilateral** (`25.00 +0.00 / -0.10`, common for shaft-and-hole fits).

Watch for two subtle decimal conventions between ASME Y14.5 (inch) and ISO 129-1 (metric):
- In **metric (SI) drawings**, values less than $1\text{ mm}$ always carry a **leading zero** (`0.25`), and trailing zeros after the decimal point may be omitted on nominal sizes (`25`, not `25.00`) unless matching a limit precision.
- In **ASME inch drawings**, values less than $1\text{ in.}$ **omit the leading zero** (`.250`), and the nominal dimension carries the **same number of decimal places** as its tolerance (`1.500 ± .005`). *(ASME Y14.5-2018; ISO 129-1)*

![[ed3-01-functional-dimensioning-and-stackup.webp|480]]
*(a) Conical taper callout (1:10) and opposite-side shop inspection dimensions for shaft and hub keyseats; (b) 1D axial gap stack-up loop comparing Worst-Case and statistical RSS tolerance bands from Worked Example 1. Based on ASME Y14.5-2018, ISO 3040, and Giesecke Ch. 11.*

> [!tip] Quick fact
> **Keyseat inspection rule:** Always dimension shaft keyseat depth from the **opposite side of the shaft** ($S$) and hub keyseat depth from the **opposite side of the bore** ($T$). Dimensioning from the milled-away arc gives the machinist no physical surface to measure against.

> [!example] Worked Example 1. Conical Taper Ratio and Worst-Case vs. RSS Axial Gap Stack-Up
> **Problem.** (a) A lathe spindle nose tapers uniformly from $D = 48.0\text{ mm}$ to $d = 36.0\text{ mm}$ over an axial length $L = 120.0\text{ mm}$. Compute its taper ratio $C$ and included cone angle $\alpha$. (b) Inside a cast-iron housing cavity of length $L_h = 80.00 \pm 0.12\text{ mm}$, two bearings ($L_1 = 24.00 \pm 0.05\text{ mm}$, $L_3 = 24.00 \pm 0.05\text{ mm}$) and a central spacer ($L_2 = 31.50 \pm 0.08\text{ mm}$) sit in series. Find the nominal axial gap $G$ and its permissible range under both **Worst-Case** and **statistical RSS** stack-up. *(Standard dimensioning exercise based on ASME Y14.5-2018 and Giesecke Ch. 11)*
>
> **Basis.** Conical taper $C = (D - d)/L$; $\tan(\alpha/2) = C/2$. Closing gap $G = L_h - (L_1 + L_2 + L_3)$; $T_{\text{WC}} = \sum |t_i|$; $T_{\text{RSS}} = \sqrt{\sum t_i^2}$.
>
> **Step 1. Conical taper ratio and included angle**
> $$C = \frac{D - d}{L} = \frac{48.0\text{ mm} - 36.0\text{ mm}}{120.0\text{ mm}} = 0.1000 = 1:10$$
> $$\frac{\alpha}{2} = \arctan\left(\frac{C}{2}\right) = \arctan\left(\frac{0.1000}{2}\right) = \arctan(0.0500) = 2.862^\circ$$
> $$\alpha = 2(2.862^\circ) = 5.72^\circ$$
>
> **Step 2. Nominal axial gap**
> $$G_{\text{nom}} = L_h - (L_1 + L_2 + L_3) = 80.00\text{ mm} - (24.00 + 31.50 + 24.00)\text{ mm} = 0.50\text{ mm}$$
>
> **Step 3. Worst-case tolerance and limits**
> $$T_{\text{WC}} = t_h + t_1 + t_2 + t_3 = 0.12 + 0.05 + 0.08 + 0.05 = 0.30\text{ mm}$$
> $$G_{\text{WC}} = 0.50 \pm 0.30\text{ mm} \implies [0.20\text{ mm},\ 0.80\text{ mm}]$$
>
> **Step 4. Statistical (RSS) tolerance and limits**
> $$T_{\text{RSS}} = \sqrt{(0.12\text{ mm})^2 + (0.05\text{ mm})^2 + (0.08\text{ mm})^2 + (0.05\text{ mm})^2} = \sqrt{0.0258\text{ mm}^2} = 0.161\text{ mm}$$
> $$G_{\text{RSS}} = 0.50 \pm 0.16\text{ mm} \implies [0.34\text{ mm},\ 0.66\text{ mm}]$$
>
> > [!success] Answer
> > **(a)** Taper ratio $C = 1:10$, included cone angle $\alpha = 5.72^\circ$. **(b)** Nominal gap $= 0.50\text{ mm}$; Worst-Case range $= 0.20\text{ mm}$ to $0.80\text{ mm}$ ($\pm 0.30\text{ mm}$); RSS range $= 0.34\text{ mm}$ to $0.66\text{ mm}$ ($\pm 0.16\text{ mm}$). Because $G_{\min} > 0$ even in worst-case, axial interference cannot occur.

---

## 2. Geometric Dimensioning and Tolerancing (GD&T) on working drawings

Coordinate plus-minus tolerances (`±0.10` in X and `±0.10` in Y) force a drilled hole's axis to stay inside a **square** zone. Yet a round bolt entering a round hole cares only about radial distance from true center, not whether the offset lies along X, Y, or a $45^\circ$ diagonal. A square zone rejects perfectly functional parts whose centers fall just outside the flat sides while accepting corners $\sqrt{2}$ times farther out. **Geometric Dimensioning and Tolerancing (GD&T)** replaces square coordinate boxes with cylindrical tolerance zones ($57\%$ larger usable area for the same worst-case diagonal clearance) and links features explicitly to physical assembly datums. *(ASME Y14.5-2018; Giesecke Ch. 11)*

### 2.1 Feature Control Frame (FCF) and the 3-2-1 Datum Reference Frame

Every GD&T requirement sits inside a rectangular **Feature Control Frame (FCF)** read strictly from left to right:
1. **Geometric characteristic symbol** (first box): states what geometric property is controlled (for example, Position, Perpendicularity, Flatness, Total Runout).
2. **Tolerance zone box** (second box): shows the zone shape ($\varnothing$ for a cylindrical zone; omitted for parallel planes), the total tolerance width (never a `±` value), and an optional **material condition modifier** (`M` in a circle for MMC, `L` in a circle for LMC).
3. **Datum reference boxes** (third through fifth boxes): list the **Primary**, **Secondary**, and **Tertiary** datums in order of inspection contact. *(ASME Y14.5-2018)*

A rigid body in 3D space has six degrees of freedom (three translations and three rotations). The **3-2-1 Datum Reference Frame** locks all six cleanly during inspection:
- **Primary Datum (`A`):** contacts at least **3 non-collinear points** on a flat face. This locks one translation and two rotations (3 DOF).
- **Secondary Datum (`B`):** contacts at least **2 points** on a perpendicular edge or face. This locks one translation and the remaining rotation (2 DOF).
- **Tertiary Datum (`C`):** contacts **1 point** on a final stop face. This locks the final translation (1 DOF). *(ASME Y14.5-2018; Giesecke Ch. 11)*

### 2.2 The 14 ASME Y14.5 geometric characteristic symbols

| Category | Characteristic | Datum Required? | What It Controls |
|---|---|---|---|
| **Form** | Straightness, Flatness, Circularity (Roundness), Cylindricity | **Never** | Shape of a single line, surface, or cylinder relative to itself |
| **Orientation** | Perpendicularity, Parallelism, Angularity | **Always** | Tilt angle of a surface or axis relative to a datum |
| **Location** | Position, Concentricity, Symmetry | **Always** (Position uses Basic dims) | Location of feature axes or centerplanes relative to datums |
| **Profile** | Profile of a Line, Profile of a Surface | Optional | 2D contour or 3D sculpted surface envelope |
| **Runout** | Circular Runout, Total Runout | **Always** (datum axis) | Combined form and coaxiality while rotating part $360^\circ$ on datum axis |

*(Note: ASME Y14.5-2018 retired Concentricity and Symmetry in favor of Position and Runout, though both still appear on legacy prints and board exam questions.)* *(ASME Y14.5-2018)*

### 2.3 Rule #1, MMC bonus tolerance, and Virtual Condition

Four mechanics turn an FCF into exact inspection numbers:

- **Basic dimensions:** exact theoretical coordinates enclosed in a rectangle (such as `[40.00]`). A basic dimension carries **zero tolerance of its own**; its tolerance comes solely from the FCF linked to the feature.
- **Rule #1 (Envelope Principle):** in ASME Y14.5, a size tolerance automatically limits form error so that a feature of size must have **perfect form at Maximum Material Condition (MMC)**. A shaft at its largest allowed diameter must be perfectly straight and round; only as it shrinks toward Least Material Condition (LMC) may it bend or bow inside that MMC boundary.[^envelope-iso]
- **Maximum Material Condition (MMC) vs. Least Material Condition (LMC):**
  - For an **external feature (shaft or pin):** $\text{MMC} = \text{largest diameter}$ (most metal); $\text{LMC} = \text{smallest diameter}$.
  - For an **internal feature (hole or slot):** $\text{MMC} = \text{smallest diameter}$ (most metal left in the plate); $\text{LMC} = \text{largest diameter}$.
- **Bonus tolerance (at MMC):** when an FCF carries the MMC modifier `(M)`, the stated geometric tolerance applies when the feature is manufactured at its MMC size. As an actual hole is drilled larger than MMC (or a pin is turned smaller than MMC), extra assembly clearance opens up, awarding **1-to-1 bonus positional tolerance**:
  $$t_{\text{bonus}} = |\text{Actual Size} - \text{MMC}|, \qquad t_{\text{total}} = t_{\text{FCF}} + t_{\text{bonus}}$$
  If no modifier appears in the FCF, ASME Y14.5 defaults to **Regardless of Feature Size (RFS)**, which grants zero bonus tolerance.
- **Virtual Condition (VC):** the worst-case constant mating boundary generated by the combined effect of size at MMC and the geometric tolerance at MMC:
  $$VC_{\text{hole}} = \text{MMC}_{\text{hole}} - t_{\text{FCF}} \qquad VC_{\text{pin}} = \text{MMC}_{\text{pin}} + t_{\text{FCF}}$$
  A mating pin whose outer diameter equals $VC_{\text{hole}}$ is guaranteed to pass through every acceptable hole regardless of where the hole sits inside its tolerance zone. *(ASME Y14.5-2018; Giesecke Ch. 11)*

![[ed3-02-gdt-fcf-and-mmc-zone.webp|480]]
*(a) Annotated ASME Y14.5 Feature Control Frame showing Position symbol, cylindrical zone at MMC, 3-2-1 datum sequence, and Rule #1 Virtual Condition equations; (b) Circular true-position zone (+57% area over inscribed coordinate square) expanding with MMC bonus tolerance in Worked Example 2. Based on ASME Y14.5-2018.*

> [!tip] Quick fact
> **MMC for a hole is its SMALLEST size; MMC for a shaft is its LARGEST size.** Ask "which limit leaves more metal on the part?" For Virtual Condition, a hole shrinks ($VC = \text{MMC} - t$) and a pin grows ($VC = \text{MMC} + t$).

> [!example] Worked Example 2. True Position at MMC, Bonus Tolerance, and Virtual Condition
> **Problem.** A pump mounting flange specifies four clearance holes as `4X Ø12.20 +0.20 / -0.10` with a Feature Control Frame calling for Position `Ø0.25 (M)` relative to datums `A | B | C`. (a) Determine the hole's MMC, LMC, and Virtual Condition (largest fixed gage pin guaranteed to clear). (b) During CMM inspection, Hole #1 measures an actual diameter of $12.28\text{ mm}$ with center coordinates $\Delta x = +0.16\text{ mm}$ and $\Delta y = -0.12\text{ mm}$ from basic true position. Compute its bonus tolerance, total allowable positional diameter, and whether Hole #1 passes inspection. *(Standard GD&T exercise based on ASME Y14.5-2018)*
>
> **Basis.** Internal feature: $\text{MMC} = d_{\min}$, $\text{LMC} = d_{\max}$, $VC = \text{MMC} - t_{\text{FCF}}$, $t_{\text{bonus}} = d_{\text{act}} - \text{MMC}$, actual positional diameter $= 2\sqrt{\Delta x^2 + \Delta y^2}$.
>
> **Step 1. MMC, LMC, and Virtual Condition**
> $$\text{MMC} = 12.20\text{ mm} - 0.10\text{ mm} = 12.10\text{ mm}$$
> $$\text{LMC} = 12.20\text{ mm} + 0.20\text{ mm} = 12.40\text{ mm}$$
> $$VC_{\text{hole}} = \text{MMC} - t_{\text{FCF}} = 12.10\text{ mm} - 0.25\text{ mm} = 11.85\text{ mm}$$
>
> **Step 2. Bonus tolerance and total allowable zone at $d_{\text{act}} = 12.28\text{ mm}$**
> $$t_{\text{bonus}} = d_{\text{act}} - \text{MMC} = 12.28\text{ mm} - 12.10\text{ mm} = 0.18\text{ mm}$$
> $$t_{\text{total}} = t_{\text{FCF}} + t_{\text{bonus}} = 0.25\text{ mm} + 0.18\text{ mm} = 0.43\text{ mm}$$
> (At LMC, maximum bonus $= 12.40 - 12.10 = 0.30\text{ mm}$ for a maximum zone of $\varnothing 0.55\text{ mm}$.)
>
> **Step 3. Measured positional deviation**
> $$r_{\text{err}} = \sqrt{(+0.16\text{ mm})^2 + (-0.12\text{ mm})^2} = \sqrt{0.0256 + 0.0144}\text{ mm} = 0.200\text{ mm}$$
> $$D_{\text{actual, pos}} = 2 r_{\text{err}} = 2(0.200\text{ mm}) = 0.400\text{ mm}$$
> Compare against total allowable diameter: $0.400\text{ mm} \le 0.430\text{ mm}$ (Pass). Notice that without the `(M)` bonus tolerance, the hole would have failed the $\varnothing 0.25\text{ mm}$ base zone.
>
> > [!success] Answer
> > **(a)** $\text{MMC} = 12.10\text{ mm}$, $\text{LMC} = 12.40\text{ mm}$, Virtual Condition $= 11.85\text{ mm}$. **(b)** Bonus $= 0.18\text{ mm}$, total allowed zone $= \varnothing 0.43\text{ mm}$, actual positional error $= \varnothing 0.40\text{ mm} \le \varnothing 0.43\text{ mm}$ (**PASS**).

---

## 3. Threaded and non-threaded fastener drawing conventions

In [[Projections, sections & working drawings]] Section 7, we introduced basic ISO metric and Unified thread callouts along with simplified, schematic, and detailed representations. Production assembly drawings go further: they must show how a bolt seats in a blind tapped hole without bottoming out, distinguish tapered pipe threads and power-transmission threads from general fasteners, and depict standard bolts, keys, pins, and springs quickly without wasting drafting time. *(ASME Y14.6; ISO 6410; Giesecke Ch. 12, p. 482; Shigley Ch. 8, p. 412)*

### 3.1 Blind tapped hole geometry and assembly thread rules

A machinist cannot tap full threads all the way to the flat bottom of a blind hole because a standard twist drill leaves a **$118^\circ$ conical point** and a standard plug tap has 3 to 5 chamfered lead-in threads. Every blind tapped hole on a working drawing therefore requires three distinct depths:
1. **Minimum full thread engagement ($L_e$):** the length of full-form thread needed to develop the bolt's tensile strength without stripping the internal threads. Standard shop minimums are $L_e \ge 1.0 d$ for steel into steel, $L_e \ge 1.5 d$ for steel into cast iron or bronze, and $L_e \ge 2.0 d$ for steel into aluminum alloys.
2. **Thread runout / tap clearance:** an extra $3P$ to $5P$ of cylindrical tap-drill depth below the full threads so the tap chamfer and cutting chips clear the bottom.
3. **Drill point cone:** drawn at $30^\circ$ from horizontal ($120^\circ$ drafting triangle approximation of the actual $118^\circ$ drill point) and **excluded** from the stated drill-depth dimension. The cone height is $h_{\text{cone}} = (D_{\text{tap}}/2) / \tan(59^\circ) \approx 0.300 D_{\text{tap}}$. *(Giesecke Ch. 12; French Ch. 13)*

When an external screw is drawn assembled inside an internal tapped hole in section, the **external thread always takes visual precedence** over the internal thread where they overlap; draw the bolt unhatched and show the internal thread lines only past the bolt tip. *(ISO 6410; ASME Y14.6)*

### 3.2 Pipe threads and power-transmission thread callouts

General $60^\circ$ V-threads (`M` and `UNC/UNF`) lock tightly under preload because of flank friction. Two specialized thread families solve different engineering jobs and carry their own callouts:

| Thread Family | Profile Angle | Typical Callout | Engineering Purpose & Key Rule |
|---|---|---|---|
| **ISO Metric** | $60^\circ$ | `M12 × 1.75 - 6H/6g` | General fasteners; slash pairs internal (`6H`) / external (`6g`) fit |
| **Unified Inch** | $60^\circ$ | `1/2 - 13 UNC - 2A` | US general fasteners; `1` loose, `2` standard, `3` close; `A` ext, `B` int |
| **American Pipe (`NPT` / `NPTF`)** | $60^\circ$ (tapered $1:16$) | `3/4 - 14 NPT` | Pressure-tight pipe joints; $1:16$ diametral taper ($3/4\text{ in./ft}$); `NPTF` Dryseal seals metal-to-metal without sealant[^npt-taper] |
| **Acme / Metric Trapezoidal** | $29^\circ$ / $30^\circ$ | `1 - 5 ACME - 2G` or `Tr 36 × 6` | Lathe lead screws and valve stems; angled flanks allow split-nut engagement |
| **Square** | $90^\circ$ ($0^\circ$ flank) | `SQ 30 × 6` | Power jacks and vises; highest mechanical efficiency, hardest to cut and compensate for wear |
| **Buttress** | $7^\circ$ load / $45^\circ$ back | `BUTT 40 × 6` | Heavy **one-way** axial thrust (breech blocks, heavy presses, pipe vises) |

*(ASME B1.1, B1.20.1, B1.5; ISO 2901; Shigley Ch. 8; Giesecke Ch. 12)*

### 3.3 Standard fastener drafting proportions and non-threaded hardware

Draftsmen do not look up every minor chamfer on a standard hex bolt when sketching an assembly; instead, they lay out standard **hexagonal heads and nuts** from the nominal bolt diameter $D$:
- **Width across flats:** $W = 1.5 D$ (width across corners $\approx 1.732 W$ for a regular hexagon; always draw **3 visible faces** in the main view so a hex head cannot be mistaken for a 2-face square head).
- **Bolt / cap screw head height:** $H = \frac{2}{3} D$.
- **Hex nut height:** $T = \frac{7}{8} D$. *(Giesecke Ch. 12; ASME B18.2.1)*

Distinguish the four threaded fastener assemblies on working drawings:
- **Through bolt:** passes completely through clearance holes in both clamped parts and tightens with a nut.
- **Cap screw:** passes through a clearance hole in one part and threads into a tapped hole in the mating part (tightened by turning the head).
- **Stud:** headless threaded rod screwed permanently into a tapped housing; a nut on the protruding end clamps the cover (protects soft cast-iron or aluminum threads during frequent disassembly).
- **Set screw:** headless (socket or slotted) screw threaded through a hub collar to press against a shaft flat and prevent relative rotation.

**Non-threaded fasteners and springs** follow compact drafting conventions (full stress sizing is covered in [[Keys and Couplings]], [[Cotter and Knuckle Joints]], and [[Riveted Joints]]):
- **Keys:** square, rectangular (flat), Woodruff (semicircular disk seated in a milled slot), and gib-head taper keys ($1:100$ top slope). Leave keys unhatched when cut longitudinally.
- **Pins and retaining rings:** dowel pins (precision alignment), taper pins ($1:48$ inch or $1:50$ metric taper), spring/roll pins, cotter pins, and snap rings seated in narrow shaft or bore grooves.
- **Helical springs:** drawn in **schematic** form (single-line zig-zag along the centerline) on assembly prints to save clutter, or in **detailed** form (true wire diameter) on spring detail drawings, accompanied by wire diameter $d$, mean/outside diameter, free length, total/active coils, end type (plain, squared, ground), and material. *(ASME Y14.13M; Giesecke Ch. 12)*

![[ed3-03-fastener-and-thread-conventions.webp|480]]
*(a) Sectioned M12 blind tapped hole in cast iron showing engagement length, 4P runout, 118-degree drill cone, and standard hex cap screw proportions from Worked Example 3; (b) Standard 60-degree, Acme, Square, and Buttress thread profiles plus schematic compression spring convention. Based on ASME Y14.6, B18.2.1, and Giesecke Ch. 12.*

> [!tip] Quick fact
> **Hex head vs. square head in orthographic views:** Draw a hexagonal bolt head showing **3 faces** (width across corners) and a square head showing **2 faces** (width across flats or corners) so a shop reader distinguishes them at a glance without checking the top view.

> [!example] Worked Example 3. Blind Tapped Hole Depths, Hex Proportions, and Pipe Taper
> **Problem.** (a) A steel flange is fastened to a cast-iron pump casing using an `M12 × 1.75 - 6H/6g` hex cap screw in a blind tapped hole. Determine the tap-drill size, minimum thread engagement length $L_e$ for cast iron ($1.5D$), cylindrical tap-drill depth allowing $4P$ runout, $118^\circ$ drill-point cone height, and standard drafting dimensions ($W$, $H$, $T$) for an M12 hex bolt and nut. (b) For a `3/4 - 14 NPT` drain plug on the same casing, compute the thread pitch in inches and millimeters and the half-taper angle. *(Standard fastener drafting exercise based on ASME B1.20.1, B18.2.1, and Giesecke Ch. 12)*
>
> **Basis.** $D_{\text{tap}} \approx d - P$; $L_e = 1.5 D$ (cast iron); $h_{\text{cone}} = (D_{\text{tap}}/2)/\tan(59^\circ)$; $W = 1.5D$, $H = \frac{2}{3}D$, $T = \frac{7}{8}D$; NPT diametral taper $= 1:16$.
>
> **Step 1. Tap drill, engagement, and blind hole depths (`M12 × 1.75`)**
> $$D_{\text{tap}} \approx d - P = 12.0\text{ mm} - 1.75\text{ mm} = 10.25\text{ mm} \quad (\text{standard metric drill: } 10.2\text{ mm})$$
> $$L_e = 1.5 D = 1.5(12.0\text{ mm}) = 18.0\text{ mm}$$
> $$L_{\text{runout}} = 4 P = 4(1.75\text{ mm}) = 7.0\text{ mm}$$
> $$L_{\text{drill, cyl}} = L_e + L_{\text{runout}} = 18.0\text{ mm} + 7.0\text{ mm} = 25.0\text{ mm}$$
> $$h_{\text{cone}} = \frac{D_{\text{tap}}/2}{\tan(59^\circ)} = \frac{5.125\text{ mm}}{1.6643} = 3.08\text{ mm}$$
> Total tip depth below surface $= 25.0\text{ mm} + 3.08\text{ mm} = 28.08\text{ mm}$ (callout on print shows `Ø10.2 ↓ 25` and `M12 × 1.75 - 6H ↓ 18`).
>
> **Step 2. Standard hex fastener drafting proportions ($D = 12.0\text{ mm}$)**
> $$W = 1.5 D = 1.5(12.0\text{ mm}) = 18.0\text{ mm}$$
> $$H = \frac{2}{3} D = \frac{2}{3}(12.0\text{ mm}) = 8.0\text{ mm}$$
> $$T = \frac{7}{8} D = \frac{7}{8}(12.0\text{ mm}) = 10.5\text{ mm}$$
>
> **Step 3. `3/4 - 14 NPT` pitch and taper half-angle**
> $$P = \frac{1}{14\text{ in.}^{-1}} = 0.0714\text{ in.} = (0.0714\text{ in.})(25.4\text{ mm/in.}) = 1.814\text{ mm}$$
> Since NPT diametral taper is $1:16$ ($0.75\text{ in./ft}$), radial taper is $1:32$:
> $$\theta_{\text{half}} = \arctan\left(\frac{1}{32}\right) = 1.79^\circ \quad (1^\circ 47')$$
>
> > [!success] Answer
> > **(a)** Tap drill $= 10.2\text{ mm}$, $L_e = 18.0\text{ mm}$, cylindrical drill depth $= 25.0\text{ mm}$, drill cone $= 3.08\text{ mm}$; hex proportions $W = 18.0\text{ mm}$, $H = 8.0\text{ mm}$, $T = 10.5\text{ mm}$. **(b)** `3/4 - 14 NPT` pitch $= 0.0714\text{ in.}$ ($1.814\text{ mm}$), taper half-angle $= 1.79^\circ$.

---

## 4. AWS A2.4 and ISO 2553 welding symbols

Fabricated pressure vessels, machine frames, and structural brackets are specified almost entirely through compact welding symbols rather than drawn weld beads. Misreading a single symbol position flips a weld to the wrong side of a T-joint or halves its load capacity. Here we unpack the complete **AWS A2.4** grammar introduced in [[Projections, sections & working drawings]] and contrast it directly with **ISO 2553**, linking to weld stress design in [[Welded Joints]] and processes in [[Advanced Joining and Welding Processes]]. *(AWS A2.4; ISO 2553; Giesecke Ch. 14)*

### 4.1 Complete AWS A2.4 symbol anatomy

Every AWS A2.4 welding symbol anchors on a horizontal **reference line** (always drawn horizontal, never tilted) joined to an **arrow line** and an optional **tail**:
- **Arrow line (straight vs. broken):** points directly to the joint. When only **one** member of a bevel-groove or J-groove joint requires edge preparation, the arrow line includes a sharp **kink (break)** pointing explicitly toward the plate to be beveled.
- **Basic weld symbol:** sits on the reference line. For **fillet, bevel-groove, J-groove, and flare-bevel** symbols, the **vertical leg ALWAYS sits on the left**, regardless of which way the arrow points.
- **Left of weld symbol:** **weld size** (leg length $s$ for a fillet weld; depth of bevel and effective throat `(E)` for groove welds).
- **Right of weld symbol:** **length** of each weld segment $L$, followed by a hyphen and **center-to-center pitch** $P$ for intermittent welds (`L-P`, such as `50-150`).
- **Inside or above the groove symbol:** **root opening** $R$ (between symbol and reference line) and **groove angle** (inside the V or bevel opening).
- **Supplementary symbols:**
  - **Circle at the arrow bend:** weld-all-around (continuous weld around the entire perimeter of the joint).
  - **Filled flag at the arrow bend:** field weld (welded on site during installation rather than in the fabrication shop).
  - **Contour and finish symbols:** flat horizontal bar, convex arc, or concave arc placed above the weld symbol, topped by a single finish-method letter (`C` chipping, `G` grinding, `M` machining, `R` rolling, `H` hammering).
- **Tail:** forked wedge at the opposite end holding process codes (`SMAW`, `GMAW`, `GTAW`, `SAW`), filler electrode (`E7018`), WPS reference, or `TYP` (typical). Omit the tail when the weld requires no process or electrode note. *(AWS A2.4; Giesecke Ch. 14)*

### 4.2 Critical convention split: AWS A2.4 vs. ISO 2553

Board exams and international plant drawings frequently mix American and European fabrication prints. Memorize the exact difference between the two standards:[^iso-weld-dual]

| Feature | AWS A2.4 (and ISO 2553 System B) | ISO 2553 System A (European Dual-Line) |
|---|---|---|
| **Reference line** | Single solid horizontal line | **Solid line + parallel dashed identification line** (above or below) |
| **Arrow side** | Symbol placed **BELOW** the solid line | Symbol placed on the **SOLID line** (even if solid line is on top!) |
| **Other side** | Symbol placed **ABOVE** the solid line | Symbol placed on the **DASHED line** |
| **Fillet size notation** | Leg size $s$ directly (e.g., `6`) | Prefix **`a`** = throat thickness (`a4.2`) or **`z`** = leg length (`z6`) |
| **Intermittent format** | `L - P` (length and center-to-center pitch) | `n × l (e)` (count $\times$ length and **clear gap** $e = P - l$) |

*(AWS A2.4; ISO 2553)*

### 4.3 Fillet throat conversion and intermittent weld calculations

For an equal-leg $45^\circ$ fillet weld of leg size $s$, shear failure governs across the minimum **theoretical throat thickness** $t$:
$$t = s \cos(45^\circ) = 0.7071\, s$$

When continuous welding is unnecessary (light machine guards, web-to-flange stiffeners), engineers specify **intermittent fillet welds** to cut heat distortion and filler cost:
- **Chain intermittent:** fillet triangles sit **directly aligned** opposite each other above and below the reference line; weld segments on both sides start and stop at the same axial stations.
- **Staggered intermittent:** fillet triangles are **offset horizontally** across the reference line; segments on the other side sit centered in the gaps of the arrow side (shifted by $P/2$).

Because AWS `L-P` gives **center-to-center pitch** $P$ (not the empty space between beads), the clear unwelded gap between consecutive beads on the same side is $e = P - L$. On a joint of length $L_{\text{joint}}$ starting with a full weld segment at $x = 0$, the number of segments on the starting side is:
$$n_1 = \left\lfloor \frac{L_{\text{joint}} - L}{P} \right\rfloor + 1$$
For a **staggered** opposite side shifted by $P/2$, the segments begin at $x = P/2$, so:
$$n_2 = \left\lfloor \frac{L_{\text{joint}} - P/2 - L}{P} \right\rfloor + 1$$
Total effective throat shear area across both sides is $A_{\text{shear}} = t (n_1 + n_2) L$. *(AWS A2.4; Shigley Ch. 9, p. 475)*

![[ed3-04-aws-iso-welding-symbols.webp|480]]
*(a) Complete AWS A2.4 welding symbol anatomy showing field-weld flag, weld-all-around circle, staggered fillet triangles with vertical legs on the left, size, length-pitch, contour/finish, and tail spec; (b) ISO 2553 System A dual-line comparison and the 950 mm staggered intermittent weld layout of Worked Example 4. Based on AWS A2.4 and ISO 2553.*

> [!tip] Quick fact
> **Vertical leg always on the left:** On every fillet, bevel-groove, or J-groove weld symbol, the vertical leg is drawn on the **LEFT** side of the triangle, no matter whether the arrow points left or right. And in AWS `L-P`, $P$ is always **center-to-center pitch**, never the clear gap.

> [!example] Worked Example 4. Staggered Intermittent Fillet Weld Capacity and ISO 2553 Translation
> **Problem.** A $950\text{ mm}$ long T-joint between a steel web and flange carries an AWS A2.4 welding symbol with staggered fillet triangles on both sides of the reference line, leg size `6` to the left of each triangle, `50-150` to the right, and `SMAW E7018` in the tail. (a) Compute the effective throat thickness $t$, clear gap $e$ between beads on the same side, number of segments on each side, and combined effective weld length. (b) Using an allowable fillet shear stress $\tau_{\text{allow}} = 145\text{ MPa}$ for E7018, find the joint's allowable shear load. (c) Write the equivalent **ISO 2553** throat (`a`) and leg (`z`) size notation. *(Fabrication drawing exercise based on AWS A2.4, ISO 2553, and Shigley Ch. 9)*
>
> **Basis.** $t = 0.7071 s$; $e = P - L$; arrow side starts at $x = 0$, staggered other side starts at $x = P/2$; $F_{\text{allow}} = \tau_{\text{allow}} t L_{\text{total}}$.
>
> **Step 1. Effective throat thickness and clear gap**
> $$t = 0.7071\, s = 0.7071(6.0\text{ mm}) = 4.243\text{ mm}$$
> $$e = P - L = 150\text{ mm} - 50\text{ mm} = 100\text{ mm}$$
>
> **Step 2. Segment count and total effective weld length**
> Arrow side (starts at $0, 150, 300, 450, 600, 750, 900\text{ mm}$):
> $$n_{\text{arrow}} = \left\lfloor \frac{950\text{ mm} - 50\text{ mm}}{150\text{ mm}} \right\rfloor + 1 = \frac{900}{150} + 1 = 7\text{ segments}$$
> Staggered other side (starts at $75, 225, 375, 525, 675, 825\text{ mm}$):
> $$n_{\text{other}} = \left\lfloor \frac{950\text{ mm} - 75\text{ mm} - 50\text{ mm}}{150\text{ mm}} \right\rfloor + 1 = \left\lfloor \frac{825}{150} \right\rfloor + 1 = 5 + 1 = 6\text{ segments}$$
> $$L_{\text{total}} = (7 + 6)(50\text{ mm}) = (13)(50\text{ mm}) = 650\text{ mm}$$
>
> **Step 3. Throat shear area and allowable shear load**
> $$A_{\text{shear}} = t L_{\text{total}} = (4.243\text{ mm})(650\text{ mm}) = 2757.7\text{ mm}^2$$
> $$F_{\text{allow}} = \tau_{\text{allow}} A_{\text{shear}} = (145\text{ N/mm}^2)(2757.7\text{ mm}^2) = 399{,}867\text{ N} = 399.9\text{ kN}$$
>
> **Step 4. ISO 2553 equivalent size notation**
> Throat designator: `a4.2` (from $t = 4.24\text{ mm}$). Leg designator: `z6`. Staggered intermittent length-gap callout on arrow side: `7 × 50 (100)`.
>
> > [!success] Answer
> > **(a)** $t = 4.24\text{ mm}$, clear gap $e = 100\text{ mm}$, $7$ arrow-side and $6$ other-side segments, combined weld length $= 650\text{ mm}$. **(b)** Allowable shear load $= 399.9\text{ kN}$. **(c)** ISO 2553 equivalents: `a4.2` (throat) or `z6` (leg), with clear gap `(100)`.

---

## 5. Surface texture symbols (ASME B46.1 / ISO 1302) and shop notes

A bearing journal and a sand-cast housing flange might both hit their $\pm 0.05\text{ mm}$ diameter tolerance, yet the sand-cast surface would shred a rubber lip seal in ten minutes while grinding a non-mating bracket face would quadruple manufacturing cost. **Surface texture symbols** let the designer specify micro-geometry only where friction, wear, sealing, or fatigue life demands it, linking drafting directly to [[Measuring tools & metrology]] and [[Machine tools & operations]]. *(ASME B46.1; ISO 1302 / ISO 21920; Giesecke Ch. 11)*

### 5.1 Surface profile components and arithmetic average $R_a$

Every real machined surface contains three superimposed irregularities:
- **Roughness:** fine, closely spaced cutting-tool marks or abrasive scratches. Measured over a short **sampling (cutoff) length** $L$ (standard default $0.8\text{ mm}$).
- **Waviness:** wider, macro-scale undulations caused by machine vibration, workpiece deflection, or heat-treat warping. Roughness sits on top of waviness.
- **Flaws:** isolated, random defects (cracks, blowholes, scratches) excluded from normal roughness averages. *(ASME B46.1)*

> [!info] Arithmetic Average Roughness ($R_a$)
> **$R_a$** is the arithmetic mean of the absolute vertical deviations $|y(x)|$ of the filtered roughness profile from its centerline mean over one sampling length $L$.
>
> A smaller $R_a$ denotes a smoother surface and exponentially higher machining time. Peak-to-valley height $R_t$ (or ten-point height $R_z$) captures isolated deep scratches that $R_a$ averages out.
>
> Formula: $R_a = \frac{1}{L}\int_0^L |y(x)|\,dx \approx \frac{1}{N}\sum_{i=1}^N |y_i|$
>
> Units: $\mu\text{m}$ (SI; $1\ \mu\text{m} = 10^{-6}\text{ m}$) or $\mu\text{in}$ (US customary; $1\ \mu\text{m} = 39.37\ \mu\text{in}$).
>
> *(ASME B46.1; ISO 4287)*

### 5.2 Complete ASME B46.1 / ISO 1302 symbol fields and lay codes

Building on the three base checkmark variants introduced in [[Projections, sections & working drawings]] Section 7.3 (open V = any process, closed triangle = **material removal required**, circle inside V = **material removal prohibited**), a complete surface texture symbol carries up to six structured callout zones:[^iso-surface]
1. **Roughness value (above the V):** single number = maximum permissible $R_a$; stacked pair (such as `1.6` over `0.8`) = upper and lower $R_a$ limits (often used on cylinder liners that must retain an oil film).
2. **Production method or coating (above the horizontal extension bar):** specifies a required process such as `GRIND`, `CHROME PLATE`, or `HONED`.
3. **Sampling / cutoff length (below the horizontal extension bar):** default is $0.8\text{ mm}$ ($0.030\text{ in.}$) when omitted.
4. **Machining allowance (to the left of the V):** extra stock (in mm) left on a casting or forging to be machined off.
5. **Lay symbol (to the right of the V vertex):** states the predominant direction of tool marks relative to the viewed surface boundary:

| Lay Symbol | Direction of Tool Marks | Typical Shop Operation |
|---|---|---|
| `=` | Parallel to the plane of projection of the view | Shaping, planing, peripheral milling |
| `⊥` | Perpendicular to the plane of projection | Cylindrical turning/grinding viewed in side elevation |
| `X` | Crossed angular tracks in two directions | Honed engine cylinder bores (oil retention) |
| `M` | Multidirectional (random) | Lapping, sand blasting, EDM |
| `C` | Approximately circular relative to center | Face turning on a lathe |
| `R` | Approximately radial relative to center | Surface grinding on a rotary chuck |
| `P` | Particulate, non-directional, protuberant | Shot peening, thermal spray, casting |

*(ASME B46.1; ISO 1302; Giesecke Ch. 11)*

### 5.3 Typical shop process $R_a$ capability ranges

Specifying a finish tighter than a process can hold forces an extra secondary setup:
- **Sand casting / hot forging:** $12.5$ to $25.0\ \mu\text{m}$
- **Rough turning / drilling:** $3.2$ to $12.5\ \mu\text{m}$
- **Finish milling:** $1.6$ to $6.3\ \mu\text{m}$
- **Finish turning / boring / reaming:** $0.8$ to $3.2\ \mu\text{m}$ (general mating faces)
- **Cylindrical / surface grinding:** $0.2$ to $1.6\ \mu\text{m}$ (rolling-bearing journals and seal lands)
- **Honing:** $0.1$ to $0.8\ \mu\text{m}$ (hydraulic cylinders)
- **Lapping / superfinishing:** $0.025$ to $0.2\ \mu\text{m}$ (gage blocks and mechanical seal faces) *(ASME B46.1; Giesecke Ch. 11)*

![[ed3-05-surface-texture-and-lay.webp|480]]
*(a) Complete ASME B46.1 / ISO 1302 surface texture symbol showing all six callout zones, three material-removal variants, and lay codes; (b) Log-scale shop process roughness capability ranges with Worked Example 5 benchmarked at Ra = 0.78 micrometers. Based on ASME B46.1 and ISO 1302.*

> [!tip] Quick fact
> **Machining required vs. prohibited:** A **horizontal bar closing the V into a triangle** means machining (material removal) is **required**. A **circle inside the V** means material removal is **prohibited** (leave as-cast or as-forged).

> [!example] Worked Example 5. Decoding a Surface Texture Callout and Computing Discrete $R_a$
> **Problem.** A pump shaft journal carries the closed-triangle surface texture symbol shown in Figure 5(a): `1.6` over `0.8` above the V, `GRIND` above the horizontal bar, `0.8` below the bar, `0.4` to the left of the V, and `⊥` to the right of the vertex. (a) Decode every field of this callout in plain shop instructions. (b) A stylus profilometer takes $10$ equally spaced vertical deviations from the mean line across the cutoff length (in $\mu\text{m}$): $+0.6, +1.1, +0.4, -0.7, -1.2, -0.5, +0.8, +1.0, -0.9, -0.6$. Compute $R_a$ (in $\mu\text{m}$ and $\mu\text{in}$) and total peak-to-valley height $R_t$, and state whether the journal meets the print. *(Metrology and drafting exercise based on ASME B46.1 and ISO 1302)*
>
> **Basis.** $R_a = \frac{1}{N}\sum |y_i|$; $R_t = y_{\max} - y_{\min}$; $1\ \mu\text{m} = 39.37\ \mu\text{in}$.
>
> **Step 1. Decode the symbol fields**
> - **Closed triangle:** material removal by machining is required.
> - **`1.6` over `0.8`:** $R_a$ must lie between $0.8\ \mu\text{m}$ (minimum) and $1.6\ \mu\text{m}$ (maximum).
> - **`GRIND`:** finish by grinding.
> - **`0.8` under bar:** sampling/cutoff length $= 0.8\text{ mm}$.
> - **`0.4` on left:** $0.4\text{ mm}$ machining allowance left on the rough blank for grinding.
> - **`⊥` on right:** lay marks perpendicular to the shaft axis line shown in the view (circumferential grinding marks).
>
> **Step 2. Compute discrete $R_a$ and $R_t$**
> Verify mean line: $\sum y_i = 0.6 + 1.1 + 0.4 - 0.7 - 1.2 - 0.5 + 0.8 + 1.0 - 0.9 - 0.6 = 0.0\ \mu\text{m}$.
> $$\sum_{i=1}^{10} |y_i| = 0.6 + 1.1 + 0.4 + 0.7 + 1.2 + 0.5 + 0.8 + 1.0 + 0.9 + 0.6 = 7.8\ \mu\text{m}$$
> $$R_a = \frac{7.8\ \mu\text{m}}{10} = 0.78\ \mu\text{m}$$
> $$R_{a,\text{in}} = \frac{0.78\ \mu\text{m}}{0.0254\ \mu\text{m}/\mu\text{in}} = 30.7\ \mu\text{in}$$
> $$R_t = y_{\max} - y_{\min} = +1.1\ \mu\text{m} - (-1.2\ \mu\text{m}) = 2.30\ \mu\text{m}$$
>
> **Step 3. Compliance check**
> The print specifies a **two-sided** band of $0.8\ \mu\text{m} \le R_a \le 1.6\ \mu\text{m}$. Because $0.78\ \mu\text{m} < 0.80\ \mu\text{m}$, the journal is slightly **too smooth** (below the lower limit required for lubricant retention) and fails strict acceptance.
>
> > [!success] Answer
> > **(a)** Machining required by grinding, $0.8\text{ to }1.6\ \mu\text{m}$ $R_a$, $0.8\text{ mm}$ cutoff, $0.4\text{ mm}$ allowance, perpendicular lay. **(b)** $R_a = 0.78\ \mu\text{m}$ ($30.7\ \mu\text{in}$), $R_t = 2.30\ \mu\text{m}$; **FAILS** the $0.8\ \mu\text{m}$ lower limit.

---

## 6. Assembly working drawings and production packages

Individual part drawings specify how to manufacture components; **assembly working drawings** specify how those components fit, clear, seal, and fasten together in service. Expanding on Section 8 of [[Projections, sections & working drawings]], production engineering packages rely on standardized drawing types, strict section-hatching rules, structured Bills of Materials, and formal revision control so a multi-sheet machine package stays synchronized across design, purchasing, and inspection. *(ASME Y14.100; Giesecke Ch. 14, p. 556; French Ch. 14, p. 478)*

### 6.1 Taxonomy of working drawings

| Drawing Type | Primary Audience | What It Shows | Dimensions Included |
|---|---|---|---|
| **Detail (Part) Drawing** | Machinist, foundry, QC | Single component in full multiview/section | Every size, location, GD&T, finish, and material note |
| **Tabular (Family) Detail** | CNC shop, catalog buyer | One generic part outline with lettered dims (`A`, `B`, `L`) | Table of sizes for multiple part numbers |
| **Subassembly Drawing** | Bench assembler | One self-contained functional module (e.g., pump bearing cartridge) | Overall envelope, critical clearances, balloons + BOM |
| **General / Working Assembly** | Production floor | Complete machine in operating position (often sectioned) | Overall envelope, mounting centers, stroke limits |
| **Installation / Outline Drawing** | Plant / field engineer | External silhouette, anchor bolts, nozzle flanges, weight | Footprint, utility tie-ins, maintenance clearance |
| **Exploded Pictorial Assembly** | Field service, parts catalog | Isometric view with parts pulled apart along assembly axes | None (balloons and spare-parts list only) |
| **Weldment Drawing** | Fabrication shop | Cut-list plates joined into one welded structure | Cut lengths, AWS/ISO weld symbols, post-weld machining |

*(ASME Y14.100; Giesecke Ch. 14; French Ch. 14)*

### 6.2 Assembly sectioning and mating-part conventions

Because most assembly drawings are full or half sections, five graphic rules keep multi-part cross-sections instantly readable:
1. **Adjacent mating parts use opposite hatch directions:** hatch part 1 at $+45^\circ$ and its touching neighbor at $-45^\circ$. Where three parts meet, shift the third part to $30^\circ$ or $60^\circ$, or tighten the hatch spacing.
2. **Same part keeps identical hatching across all views:** if a sectioned housing appears in two places on the same sheet, its hatch angle and spacing must match everywhere.
3. **Thin sections (gaskets, shims, sheet metal) are filled solid black:** cross-hatching a $0.8\text{ mm}$ gasket turns into a muddy dark line; fill it solid black and leave a hairline white gap between touching thin plates.
4. **Standard solid elements stay unhatched when cut longitudinally:** shafts, bolts, cap screws, studs, nuts, washers, keys, pins, rolling balls/rollers, spokes, and thin webs remain **unhatched** along their axes (hatch them only in transverse cross-sections).
5. **Omit hidden lines and detail machining dimensions:** hidden lines clutter multi-part sections; cut another local or offset section instead of stacking dashed lines. *(ASME Y14.3; ISO 128; Giesecke Ch. 14)*

### 6.3 Item balloons, structured BOM, and ECO revision control

- **Item balloons (callouts):** circular tags ($\varnothing 10\text{ mm}$ to $12\text{ mm}$) arranged in neat horizontal or vertical rows outside the views, never crossing leader lines. End a leader with an **arrowhead** on a part's edge or a **filled dot** inside its surface. Standard commercial hardware (`M8 × 25 Hex Cap Screw`, `SAE 6206 Ball Bearing`) receives a balloon and BOM line but **no separate detail drawing**.
- **Bill of Materials (BOM / Parts List):** sits directly above the title block and **builds upward** from Item 1 at the bottom (ASME Y14.1) so newly added items extend upward without colliding with the title block. Minimum columns: `ITEM`, `PART NAME / DESCRIPTION`, `DWG / PART NO.`, `MATERIAL`, and `QTY` (per assembly).
- **Drawing zoning:** letters (`A`, `B`, `C`, `D` from bottom to top) and numbers (`1`, `2`, `3`, `4` from right to left) along the border frame create map coordinates (such as `B3`) so revision notes point directly to the edited feature.
- **Engineering Change Order (ECO) and Revision Block:** after release, every change requires a formal ECO recorded in the upper-right **Revision Block** (`REV`, `ZONE`, `DESCRIPTION`, `DATE`, `APPROVED`), a matching revision letter inside a small triangle or circle beside the edited feature on the view, and an updated `REV` field in the title block.
- **Pre-release checking workflow:** before signing off, a checker verifies (1) title-block projection symbol, units, scale, and `SHEET X OF Y`; (2) complete balloon-to-BOM 1-to-1 match and accurate `QTY` counts; (3) no duplicated or hidden-line dimensions; (4) verified mating clearances and tolerance stack-ups across touching parts; and (5) complete material, finish, and revision entries. Associative 3D-to-2D assembly drawings and automatic BOM links in modern CAD are covered in [[3D parametric & assembly modeling]], while plant-level piping and layout drawings follow in [[Piping Isometrics, P&ID Drafting Symbols, and Plant Layout Drawings (optional)]]. *(ASME Y14.100; Giesecke Ch. 14)*

![[ed3-06-assembly-working-drawing-audit.webp|480]]
*Sectioned bearing housing subassembly working drawing (Worked Example 6) illustrating reversed hatching on adjacent parts, solid-black gasket fill, unhatched shaft and cap screws, aligned balloons 1-6, upward-building BOM, zoning grid, Revision Block with triangle A, and Title Block. Based on ASME Y14.100 and Giesecke Ch. 14.*

> [!tip] Quick fact
> **BOM growth direction & commercial hardware:** In ASME Y14.1, a Bill of Materials placed above the title block **builds upward** starting with Item 1 at the bottom so new rows can be added without redrawing the title block. Standard off-the-shelf fasteners and bearings appear in the BOM but never get separate detail drawings.

> [!example] Worked Example 6. Assembly Working Drawing Axial Clearance and Package Audit
> **Problem.** A flanged bearing housing subassembly (Figure 6) consists of six BOM items: Item 1 Housing Body (bore depth from gasket face $L_{\text{hs}} = 92.00 \pm 0.10\text{ mm}$), Item 2 Bearing Cover Plate (spigot projection into bore $L_{\text{sp}} = 6.00 \pm 0.05\text{ mm}$), Item 3 Compressed-Fibre Gasket (compressed thickness $t_{\text{gk}} = 0.80 \pm 0.10\text{ mm}$, updated under ECO-14 in zone `B3`), Item 4 Bronze Bushing Sleeve (axial length inside cavity $L_{\text{bu}} = 86.20 \pm 0.08\text{ mm}$), Item 5 Drive Shaft (1x), and Item 6 M8 × 25 Hex Cap Screws (4x). (a) Compute the nominal axial clearance between the cover spigot and the bronze bushing and verify under worst-case stack-up whether the cover can ever crush the bushing. (b) State which items require detail drawings and which items stay unhatched in the full section. *(Assembly drawing audit based on ASME Y14.100 and Giesecke Ch. 14)*
>
> **Basis.** Gasket sits between housing face and cover flange, increasing cavity depth: $c = L_{\text{hs}} + t_{\text{gk}} - L_{\text{sp}} - L_{\text{bu}}$; worst-case tolerance $T_{\text{WC}} = \sum |t_i|$.
>
> **Step 1. Nominal axial clearance**
> $$c_{\text{nom}} = L_{\text{hs}} + t_{\text{gk}} - L_{\text{sp}} - L_{\text{bu}} = 92.00\text{ mm} + 0.80\text{ mm} - 6.00\text{ mm} - 86.20\text{ mm} = 0.60\text{ mm}$$
>
> **Step 2. Worst-case clearance limits**
> $$T_{\text{WC}} = 0.10\text{ mm} + 0.10\text{ mm} + 0.05\text{ mm} + 0.08\text{ mm} = 0.33\text{ mm}$$
> $$c_{\min} = 0.60\text{ mm} - 0.33\text{ mm} = 0.27\text{ mm}$$
> $$c_{\max} = 0.60\text{ mm} + 0.33\text{ mm} = 0.93\text{ mm}$$
> Because $c_{\min} = 0.27\text{ mm} > 0$, positive clearance is guaranteed in worst-case assembly (no crushing interference).
>
> **Step 3. Drawing package and sectioning audit**
> - **Detail drawings required:** Items 1, 2, 3 (custom cut gasket), 4, and 5 (custom machined parts). Item 6 (`M8 × 25 Hex Cap Screw`, QTY 4) is standard commercial hardware and needs **no detail drawing**.
> - **Sectioning rules:** Items 5 (solid shaft) and 6 (cap screws) remain **unhatched**; Item 3 (thin gasket) is **filled solid black**; Items 1, 2, and 4 receive distinct hatch angles/patterns.
> - **Revision check:** Revision `A` appears in the Revision Block (zone `B3`), inside a revision triangle next to Item 3, and in the Title Block (`REV: A`).
>
> > [!success] Answer
> > **(a)** Axial clearance $= 0.60 \pm 0.33\text{ mm}$ ($0.27\text{ mm}$ to $0.93\text{ mm}$); guaranteed clearance with zero crushing risk. **(b)** Detail drawings for Items 1-5 only (not Item 6); Items 5 and 6 stay unhatched; Item 3 is filled solid black.

---

## 7. Self-checks

> [!question]- 1. Why does a shaft keyseat drawing specify the distance $S$ from the opposite side of the shaft to the bottom of the keyseat rather than the keyseat depth directly from the shaft's outer circumference?
> > [!success]- Answer
> > Milling the keyseat removes the curved top surface of the shaft right where the depth would be measured. Without that surface, a micrometer or caliper has nothing to seat against. Measuring $S$ from the untouched opposite side of the shaft to the flat keyseat floor gives an exact, directly inspectable shop dimension.

> [!question]- 2. A mounting plate hole is specified as `Ø10.00 +0.20 / -0.00` with Position `Ø0.20 (M) | A | B | C`. What is its Virtual Condition, and what is the maximum allowable positional tolerance zone if the hole is drilled to $10.15\text{ mm}$?
> > [!success]- Answer
> > For an internal hole, $\text{MMC} = 10.00\text{ mm}$ (smallest size). Virtual Condition $VC = \text{MMC} - t_{\text{FCF}} = 10.00 - 0.20 = 9.80\text{ mm}$. At $d_{\text{act}} = 10.15\text{ mm}$, bonus $= 10.15 - 10.00 = 0.15\text{ mm}$, so total allowable positional zone $= \varnothing(0.20 + 0.15) = \varnothing 0.35\text{ mm}$.

> [!question]- 3. Why does a blind tapped hole require an extra $3P$ to $5P$ of cylindrical tap-drill depth below the specified full-thread depth, and how is the $118^\circ$ drill point treated in the depth callout?
> > [!success]- Answer
> > A standard plug tap has 3 to 5 tapered lead-in threads and needs chip clearance so it does not bottom out and snap inside the hole. The $118^\circ$ conical drill point is drawn (usually at $30^\circ$ from horizontal) below the cylindrical depth and is **excluded** from the stated drill-depth dimension.

> [!question]- 4. On an **ISO 2553 System A** welding symbol, the solid reference line sits **above** the dashed identification line, and a fillet triangle labeled `a5` sits on the **solid** line. Which side of the joint receives the weld, and what is its approximate leg size $s$?
> > [!success]- Answer
> > The **arrow side** receives the weld because ISO 2553 System A always ties the arrow side to the **solid** line (even when the solid line is on top). Since `a5` specifies theoretical throat $t = 5\text{ mm}$, leg size $s = t / 0.7071 = 5 / 0.7071 \approx 7.1\text{ mm}$.

> [!question]- 5. In an AWS A2.4 intermittent fillet weld callout `8` on the left and `60-200` on the right, what is the clear unwelded gap between consecutive beads on the same side?
> > [!success]- Answer
> > $P - L = 200\text{ mm} - 60\text{ mm} = 140\text{ mm}$. In AWS A2.4, the second number (`200`) is the **center-to-center pitch**, never the clear space between welds.

> [!question]- 6. A cast-iron pump cover carries an open-V surface texture symbol with a **circle inside the V** on its exterior rib. What does this tell the machinist?
> > [!success]- Answer
> > **Material removal is prohibited.** The exterior rib must remain in its as-cast condition and must not be machined, ground, or filed.

> [!question]- 7. Why does a Bill of Materials placed above the title block build upward from Item 1 at the bottom, and why are standard M10 hex bolts omitted from the detail drawing sheets?
> > [!success]- Answer
> > Building upward lets engineers append new items during revisions without erasing or moving the title block. Standard commercial fasteners are fully defined by their ISO/ASME standard callout in the BOM and are purchased off the shelf, so drawing separate machining prints for them would be redundant.

---

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Taper Ratios, Chamfers, and Worst-Case vs. RSS Stack-Up
- **Spot it:** Conical shaft/spindle (`D`, `d`, `L`), or a series of parts inside a housing cavity asking for minimum/maximum gap or statistical RSS band.
- **3-Minute Steps:**
  1. Taper: $C = (D - d)/L$; half-angle $= \arctan(C/2)$; included angle $= 2\arctan(C/2)$.
  2. Gap loop: write $G_{\text{nom}} = \sum L_{\text{cavity}} - \sum L_{\text{parts}}$ carefully checking sign of gaskets/spacers.
  3. Worst-Case: $T_{\text{WC}} = \sum |t_i|$.
  4. Statistical RSS: $T_{\text{RSS}} = \sqrt{\sum t_i^2}$.
- **Traps & conventions:** Do not divide $(D - d)$ by $L$ to get $\tan(\alpha/2)$ directly (forget the factor of $2$ in $2L$ and your angle doubles). Never include a parenthesized reference dimension `(140)` in a tolerance loop.
- **Sanity check:** $T_{\text{RSS}}$ must always be strictly smaller than $T_{\text{WC}}$ (for $n \ge 2$) and larger than the single largest $t_i$.

### Pattern 2: GD&T MMC Bonus Tolerance and Virtual Condition
- **Spot it:** Hole or pin with size limits plus an FCF containing `(M)` (MMC), asking for Virtual Condition, bonus tolerance, or pass/fail from measured $\Delta x, \Delta y$.
- **3-Minute Steps:**
  1. Identify MMC: **hole** = smallest diameter; **pin/shaft** = largest diameter.
  2. Virtual Condition: hole $VC = \text{MMC} - t_{\text{FCF}}$; pin $VC = \text{MMC} + t_{\text{FCF}}$.
  3. Bonus $= |\text{Actual Size} - \text{MMC}|$; Total allowed zone $= t_{\text{FCF}} + \text{Bonus}$.
  4. Actual positional diameter $= 2\sqrt{\Delta x^2 + \Delta y^2}$; pass if $\le t_{\text{total}}$.
- **Traps & conventions:** Forgetting the factor of **2** when converting radial offset $r = \sqrt{\Delta x^2 + \Delta y^2}$ to positional **diameter**. Applying bonus tolerance when no `(M)` modifier is shown (default is RFS, zero bonus).
- **Sanity check:** A hole's $VC$ must always be **smaller** than its minimum diameter; a pin's $VC$ must always be **larger** than its maximum diameter.

### Pattern 3: Blind Tapped Holes, Fastener Proportions, and Pipe Threads
- **Spot it:** Metric/Unified blind hole depth, `NPT` pipe thread taper, or hex bolt head drafting proportions (`W`, `H`, `T`).
- **3-Minute Steps:**
  1. Tap drill: $D_{\text{tap}} \approx d - P$ (metric) or $d - 1/\text{TPI}$ (inch).
  2. Engagement $L_e$: $1.0D$ steel, $1.5D$ cast iron, $2.0D$ aluminum; add $3P$ to $5P$ runout for cylindrical drill depth.
  3. Hex drafting proportions: $W = 1.5D$, $H = \frac{2}{3}D$, $T = \frac{7}{8}D$.
  4. NPT taper: $1:16$ on diameter ($3/4\text{ in./ft}$), half-angle $= \arctan(1/32) = 1.79^\circ$.
- **Traps & conventions:** Adding the $118^\circ$ drill-point cone into the stated cylindrical drill depth (the cone is excluded). Confusing `A` (external) and `B` (internal) or lowercase `6g` (external) and uppercase `6H` (internal).
- **Sanity check:** Cylindrical drill depth must strictly exceed full-thread depth $L_e$ by $3P$ to $5P$.

### Pattern 4: AWS A2.4 vs. ISO 2553 Welding Symbols and Intermittent `L-P`
- **Spot it:** Reference line with fillet triangle, `L-P` numbers, staggered vs. chain intermittent weld, or ISO `a`/`z` conversion.
- **3-Minute Steps:**
  1. Side rule: AWS **below** = arrow side, **above** = other side; ISO System A **solid line** = arrow side, **dashed line** = other side.
  2. Throat conversion: $t = 0.7071 s$ (AWS gives leg $s$; ISO `a` = throat, `z` = leg).
  3. Intermittent count: $n_1 = \lfloor (L_{\text{joint}} - L)/P \rfloor + 1$; staggered second side $n_2 = \lfloor (L_{\text{joint}} - P/2 - L)/P \rfloor + 1$; clear gap $e = P - L$.
  4. Allowable shear load: $F = \tau_{\text{allow}} t (n_1 + n_2) L$.
- **Traps & conventions:** Treating AWS `P` as the clear gap instead of center-to-center pitch. Drawing the fillet vertical leg on the right (always on the **left**).
- **Sanity check:** Throat $t$ is always about $71\%$ of leg $s$; staggered other-side count $n_2$ equals either $n_1$ or $n_1 - 1$.

### Pattern 5: Surface Texture ($R_a$) and Assembly Working Drawing Audits
- **Spot it:** Checkmark symbol with bar/circle/lay code, discrete profilometer readings, or MCQ on hatching/BOM/revision blocks.
- **3-Minute Steps:**
  1. Base symbol: open V = any process; closed triangle = machining required; circle in V = no material removal.
  2. Discrete $R_a = \frac{1}{N}\sum |y_i|$; convert $\mu\text{m}$ to $\mu\text{in}$ by dividing by $0.0254$ (multiply by $39.37$).
  3. Assembly sectioning: reverse $45^\circ$ hatch on touching parts; solid black for thin gaskets; unhatched longitudinal shafts, bolts, keys, pins, and webs.
- **Traps & conventions:** Forgetting absolute values $|y_i|$ when averaging $R_a$ (signed deviations sum to zero). Missing a **lower** $R_a$ limit in a stacked pair (`1.6 / 0.8`).
- **Sanity check:** $R_a$ is always much smaller than total peak-to-valley $R_t$ (typically $R_t \approx 3 R_a$ to $5 R_a$).

---

## Appendix A. Formula and Symbol Sheet

| Quantity / Rule | Formula or Convention | Symbols & Units |
|---|---|---|
| Conical taper ratio & included angle | $C = (D - d)/L$, $\ \alpha = 2\arctan(C/2)$ | $D, d, L$ in mm; $\alpha$ in deg |
| Flat wedge slope | $S = (H - h)/L$ | $H, h, L$ in mm |
| Worst-case vs. RSS tolerance stack-up | $T_{\text{WC}} = \sum |t_i|$, $\ T_{\text{RSS}} = \sqrt{\sum t_i^2}$ | $t_i$: bilateral half-tolerances (mm) |
| GD&T Virtual Condition (MMC) | Hole: $VC = \text{MMC} - t_{\text{FCF}}$; Pin: $VC = \text{MMC} + t_{\text{FCF}}$ | $\text{MMC}, t_{\text{FCF}}$ in mm |
| GD&T MMC bonus & positional error | $t_{\text{bonus}} = |d_{\text{act}} - \text{MMC}|$; $D_{\text{pos}} = 2\sqrt{\Delta x^2 + \Delta y^2}$ | All lengths in mm |
| Blind hole drill cone height ($118^\circ$) | $h_{\text{cone}} = (D_{\text{tap}}/2)/\tan(59^\circ) \approx 0.300 D_{\text{tap}}$ | $D_{\text{tap}}$ in mm |
| Min. thread engagement $L_e$ | $1.0D$ (steel), $1.5D$ (cast iron), $2.0D$ (aluminum) | $D$: nominal diameter (mm) |
| Hex fastener drafting proportions | $W = 1.5D$, $\ H = \frac{2}{3}D$, $\ T = \frac{7}{8}D$ | $W$ across flats; $H$ head; $T$ nut |
| NPT pipe thread taper | $1:16$ on diameter ($0.75\text{ in./ft}$), $\theta_{\text{half}} = 1.79^\circ$ | $P = 1/\text{TPI}$ |
| Equal-leg fillet weld throat | $t = s\cos(45^\circ) = 0.7071 s$ | $s$: leg size; $t$: throat (mm) |
| Intermittent fillet weld clear gap | $e = P - L$ | $L$: bead length; $P$: pitch (mm) |
| Intermittent weld segment counts | $n_1 = \lfloor (L_{\text{joint}}-L)/P \rfloor + 1$; $n_2 = \lfloor (L_{\text{joint}}-P/2-L)/P \rfloor + 1$ | $n_1$ arrow side; $n_2$ staggered |
| Arithmetic average roughness $R_a$ | $R_a = \frac{1}{L}\int_0^L |y(x)|\,dx \approx \frac{1}{N}\sum |y_i|$ | $1\ \mu\text{m} = 39.37\ \mu\text{in}$ |
| Surface texture base symbols | Open V = any; Closed triangle = machine; Circle in V = no removal | ASME B46.1 / ISO 1302 |

---

## Appendix B. Board Traps

1. **Dimensioning keyseat depth from the curved outer arc:** Milling removes the arc; always dimension from the **opposite side** of the shaft ($S$) or bore ($T$).
2. **Omitting the factor of 2 in conical taper angle:** $\tan(\alpha/2) = (D - d)/(2L)$, not $(D - d)/L$.
3. **Treating a reference dimension `(140)` as a toleranced link:** Parenthesized dimensions carry zero inspection tolerance and never enter a stack-up loop.
4. **Confusing MMC on holes versus pins:** Hole MMC is its **smallest** diameter; shaft/pin MMC is its **largest** diameter.
5. **Forgetting the factor of 2 in GD&T positional error:** Radial offset $r = \sqrt{\Delta x^2 + \Delta y^2}$ must be **doubled** ($2r$) before comparing against a cylindrical $\varnothing$ positional tolerance zone.
6. **Claiming bonus tolerance under RFS:** Bonus tolerance applies **only** when `(M)` or `(L)` appears inside the FCF; ASME Y14.5 defaults to RFS (zero bonus).
7. **Assuming ISO 8015 enforces ASME Rule #1:** ASME Y14.5 enforces perfect form at MMC automatically; ISO 8015 defaults to the **Independence Principle** unless the envelope modifier `Ⓔ` is added.
8. **Including the $118^\circ$ drill-point cone in blind hole depth:** The stated drill depth covers the full cylindrical wall only; the conical point extends beyond it.
9. **Drawing a hex bolt head with 2 visible faces:** Always draw **3 visible faces** for a hex head and 2 for a square head.
10. **Flipping AWS A2.4 and ISO 2553 System A reference lines:** AWS puts arrow side **below** a single line; ISO System A puts arrow side on the **solid** line and other side on the **dashed** line, regardless of which is on top.
11. **Confusing ISO `a` and `z` fillet sizes:** `a` is theoretical **throat** thickness ($0.707s$); `z` is **leg** length ($s$).
12. **Reading AWS `50-150` as $50\text{ mm}$ weld with $150\text{ mm}$ clear gap:** `150` is **center-to-center pitch**; the clear gap is $150 - 50 = 100\text{ mm}$.
13. **Taking the signed mean instead of absolute mean for $R_a$:** Signed profile deviations around the mean line sum to zero; always sum $|y_i|$.
14. **Hatching longitudinal fasteners/shafts or cross-hatching thin gaskets:** Keep shafts, bolts, keys, pins, and thin webs **unhatched** longitudinally, and fill thin gaskets/shims **solid black**.

---

## Appendix C. Source Index and Figure Specifications

### Source Index

| Source | Chapters / Clauses | Pack Sections |
|---|---|---|
| Giesecke et al., *Technical Drawing with Engineering Graphics* (15th ed.) | Ch. 11-14 (Dimensioning, Threads/Fasteners, Working Drawings) | Sections 1-6, Worked Examples 1-6 |
| French, Vierck & Foster, *Engineering Drawing and Graphic Technology* (14th ed.) | Ch. 12-15 (Dimensioning, Fasteners, Assemblies) | Sections 1, 3, 6 |
| ASME Y14.5-2018; ISO 129-1; ISO 8015; ISO 3040 | Functional dims, tapers, GD&T FCF, 3-2-1 datums, Rule #1, MMC/VC | Sections 1-2, Worked Examples 1-2 |
| ASME Y14.6, B1.1, B1.20.1, B18.2.1, B17.1; ISO 6410, ISO 965 | Thread callouts, blind holes, NPT taper, hex proportions, keyseats | Sections 1, 3, Worked Example 3 |
| AWS A2.4; ISO 2553 | Welding symbol anatomy, dual-line split, intermittent `L-P` welds | Section 4, Worked Example 4 |
| ASME B46.1; ISO 1302 / ISO 21920; ISO 4287 | Surface texture symbols, $R_a$, lay codes, process ranges | Section 5, Worked Example 5 |
| ASME Y14.100; ASME Y14.3; ISO 128 | Assembly working drawings, sectioning, balloons, BOM, ECO control | Section 6, Worked Example 6 |
| Budynas & Nisbett, *Shigley's Mechanical Engineering Design* (11th ed.) | Ch. 1, Ch. 8-9 (Stack-up, thread geometry, fillet weld throat) | Sections 1, 3, 4 |

### Figure Specifications (`Images/`)

All six figures are generated as `.webp` files in `Images/`:

| Filename | Section | Content & Drawing Specification |
|---|---|---|
| `ed3-01-functional-dimensioning-and-stackup.webp` | Section 1.3 | (a) 1:10 conical taper callout and opposite-side shaft/hub keyseat inspection dimensions; (b) 1D axial gap stack-up loop comparing Worst-Case and RSS bands (Worked Example 1) |
| `ed3-02-gdt-fcf-and-mmc-zone.webp` | Section 2.3 | (a) Annotated ASME Y14.5 Feature Control Frame with vector Position and MMC symbols and 3-2-1 datum sequence; (b) Circular true-position zone (+57% area) expanding with MMC bonus tolerance (Worked Example 2) |
| `ed3-03-fastener-and-thread-conventions.webp` | Section 3.3 | (a) Sectioned M12 blind tapped hole in cast iron with $L_e$, $4P$ runout, $118^\circ$ drill cone, and hex cap screw proportions (Worked Example 3); (b) 60-degree, Acme, Square, and Buttress profiles plus schematic compression spring |
| `ed3-04-aws-iso-welding-symbols.webp` | Section 4.3 | (a) Complete AWS A2.4 welding symbol anatomy; (b) ISO 2553 System A dual-line comparison and 950 mm staggered intermittent weld layout (Worked Example 4) |
| `ed3-05-surface-texture-and-lay.webp` | Section 5.3 | (a) Complete ASME B46.1 / ISO 1302 surface texture symbol with six callout zones, three base variants, and lay codes; (b) Log-scale shop process $R_a$ capability ranges with Worked Example 5 benchmark |
| `ed3-06-assembly-working-drawing-audit.webp` | Section 6.3 | Sectioned bearing housing subassembly working drawing with reversed adjacent hatching, solid-black gasket, unhatched shaft and cap screws, aligned balloons 1-6, upward-building BOM, zoning grid, Revision Block with triangle A, and Title Block (Worked Example 6) |

[^keyseat-std]: ASME B17.1 and ISO 2491 both standardize keyseat depth from the opposite cylindrical surface ($S$ for shafts, $T$ for hubs) so inspection uses standard micrometers or bore gages without relying on the milled-away intersection arc.

[^envelope-iso]: ASME Y14.5-2018 enforces Rule #1 (Envelope Principle: perfect form at MMC) by default on every regular feature of size. ISO 8015 instead defaults to the **Independence Principle**, under which size and form tolerances act independently unless the envelope modifier `Ⓔ` is placed after the size tolerance.

[^npt-taper]: American Standard Pipe Thread (`NPT`, ASME B1.20.1) uses a $1:16$ diametral taper ($3/4\text{ in./ft}$) with a $60^\circ$ thread angle and normally requires PTFE tape or pipe dope to seal helical root leaks. `NPTF` (Dryseal) controls crest and root truncation so metal flanks crush into a pressure-tight seal without sealant. British Standard Pipe (`BSPT`, ISO 7-1) also tapers $1:16$ but uses a **$55^\circ$ Whitworth** thread angle and is not interchangeable with NPT.

[^iso-weld-dual]: AWS A2.4 (and ISO 2553 System B) uses a single solid horizontal reference line where **below = arrow side** and **above = other side**. ISO 2553 System A (European practice) pairs a solid reference line with a parallel dashed identification line: symbols on the **solid line** always denote the arrow side and symbols on the **dashed line** always denote the other side, regardless of whether the dashed line sits above or below.

[^iso-surface]: ISO 1302 (2002) was technically superseded by ISO 21920-1 (2021), which retains the same three base checkmark symbols (open V, closed triangle, circle inside V) and lay codes while tightening default filtering syntax. Philippine board exams and existing shop prints still reference ASME B46.1 and ISO 1302 terminology.
