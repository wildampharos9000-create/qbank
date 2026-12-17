---
type: reading-pack
area: "Machine Design, Materials and Shop Practice"
subject: Computer-Aided Drafting
topic: "Production Drawing Generation, Bill of Materials (BOM), and PDM Revision Control"
subtopic:
  - Associative production drawing templates, view trees, and sheet sizing
  - Custom property linking, title block governance, and multi-sheet packages
  - Multi-level BOM explosion, EBOM vs. MBOM, and part numbering schemes
  - PDM vault architecture, check-out locking, and reference integrity
  - Form-Fit-Function (FFF) rule, ASME Y14.35 revision control, and ECO workflows
  - Automated neutral release packages and pre-release drawing audits
concepts:
  - drawing template (.drwdot/.dwt) vs. sheet format (.slddrt) separation
  - associative parent-child drawing views (projected, section, detail, broken, crop, alternate position)
  - driving (model items) vs. driven (reference) dimensions
  - broken-view sheet sizing and enlarged detail view scaling
  - file-level ($PRP) vs. configuration-specific ($PRPSHEET) custom properties
  - ISO 7200 and ASME Y14.100 title block governance and ASME Y14.24 drawing types
  - multi-sheet continuation title blocks, zone cross-referencing, and coordinate hole tables
  - ASME Y14.34 and ISO 7573 parts lists, AR/REF quantities, and phantom subassemblies
  - multi-level BOM explosion, shared-part rollup, and scrap-adjusted procurement
  - Engineering BOM (EBOM) vs. Manufacturing BOM (MBOM) vs. Service BOM (SBOM)
  - intelligent, semi-intelligent, and non-intelligent part numbering schemes
  - 3-tier PDM vault architecture (SQL database, archive server, local cache)
  - Check-Out, Check-In, Get Latest, Contains, and Where Used reference graphs
  - Version (file save counter) vs. Revision (approved release milestone)
  - Form-Fit-Function (FFF) two-way interchangeability test
  - PDM lifecycle state machine (In Work, Under Review, Released, Obsolete)
  - ASME Y14.35 alphabetic revision sequencing (excluding I, O, Q, S, X, Z) vs. ISO 11442
  - ECR, ECO, ECN workflow, effectivity, and inventory disposition (Use-As-Is, Rework, Scrap)
  - automated release deliverables (PDF/A, STEP AP242, DXF 1:1, CSV/XML BOM) and pre-release audit
sources:
  - "Planchard, Engineering Design with SolidWorks 2023, Ch. 9-10 (Drawings, BOMs, Templates, Custom Properties)"
  - "Tickoo, SolidWorks 2023 for Designers, 21st ed., Ch. 11-12 (Working Drawings, Tables, Sheet Formats)"
  - "Zeid, Mastering CAD/CAM, 2nd ed., Ch. 8, 11, 18 (Assemblies, Data Exchange, PDM/PLM)"
  - "Giesecke et al., Technical Drawing with Engineering Graphics, 15th ed., Ch. 14-15 (Working Drawings, Reproduction, Control)"
  - "ASME Y14.100 (Engineering Drawing Practices); ASME Y14.24 (Types and Applications of Engineering Drawings); ASME Y14.34 (Associated Lists); ASME Y14.35 (Revision of Engineering Drawings and Associated Documents)"
  - "ISO 7200 (Title Blocks); ISO 7573 (Parts Lists); ISO 11442 (Document Management); ISO 10303-242 (STEP AP242)"
status: unread
board-subject: MD
tags:
  - computer-aided-drafting
  - production-drawings
  - bill-of-materials
  - pdm
  - revision-control
  - reading-pack
semester: 2nd Year - 1st Semester
needs:
  - "[[3D parametric & assembly modeling]]"
  - "[[Dimensioning Conventions, Welding-Fastener Symbols, and Assembly Working Drawings]]"
---
# Production Drawing Generation, Bill of Materials (BOM), and PDM Revision Control

> [!abstract] Overview
> A 3D assembly that passes interference checks on an engineer's screen cannot yet be machined, purchased, or inspected on a shop floor. Turning parametric models into legal manufacturing instructions requires three linked systems: associative production drawings with standardized templates and metadata, structured Bills of Materials (BOMs) that reconcile engineering design with procurement and assembly routing, and Product Data Management (PDM) revision control that prevents outdated prints from reaching production.
>
> **Prerequisites:** [[3D parametric & assembly modeling]] (parametric feature trees, configurations, basic 3D-to-2D associativity, and CAD BOM rollup modes) and [[Dimensioning Conventions, Welding-Fastener Symbols, and Assembly Working Drawings]] (working drawing taxonomy, section hatching, balloon placement, drawing zones, and basic revision blocks).
>
> **What you will master:**
> - Separating drawing templates from sheet formats, sizing sheets with broken and enlarged detail views, and controlling driving versus driven dimensions.
> - Linking file-level and configuration-specific custom properties to title blocks and multi-sheet packages under ISO 7200, ASME Y14.100, and ASME Y14.24.
> - Executing multi-level BOM explosions with shared-part rollups, phantom subassemblies, scrap-adjusted order quantities, and EBOM-to-MBOM conversion.
> - Managing multi-engineer CAD files in a 3-tier PDM vault using Check-Out locking, `Where Used` impact trees, and Version-versus-Revision discipline.
> - Applying the Form-Fit-Function (FFF) interchangeability rule, ASME Y14.35 revision lettering, ECR/ECO/ECN disposition economics, and automated neutral release audits.

---

## 1. Associative production drawings and view control

In [[3D parametric & assembly modeling]], you saw that a parametric CAD drawing stays bidirectionally linked to its 3D solid model so geometry updates propagate automatically. In a production engineering department, however, consistency across hundreds of drawings depends on how the drawing file itself is constructed before the first view is placed.

### 1.1 Drawing templates vs. sheet formats

A common drafting mistake is treating a drawing template and a sheet format as the same file. Modern parametric CAD systems deliberately separate them into two distinct layers (Planchard, Ch. 9, pp. 9-1 to 9-24; Tickoo, Ch. 11, pp. 11-1 to 11-32):

- **Drawing Template (`.drwdot` in SolidWorks, `.dwt` in AutoCAD/Inventor):** Stores **Document Properties** that govern drafting behavior across every sheet in the file. These include the drafting standard (ASME or ISO), unit system (mm or inches), decimal precision, trailing-zero suppression, font family, arrow style, line-weight mapping, and default projection angle (third-angle for ASME/US practice, first-angle for ISO/European practice).
- **Sheet Format (`.slddrt` or border block):** Stores the **visual graphics and linked text fields** of a specific paper size, including the outer trim boundary, inner border, alphanumeric zone markers (`A–D`, `1–4`), title block grid, company logo, and property-linked annotation notes.

Keeping these two files separate solves a real maintenance problem. When a drawing grows too crowded on an ISO A3 sheet, an engineer can swap the Sheet Format to ISO A2 in two seconds without resetting unit precision, arrow sizes, or GD&T font rules stored in the Drawing Template. Conversely, if corporate branding updates the title block logo, reloading the updated `.slddrt` file updates the border cleanly without touching any views or dimensions.

> [!tip] Quick fact
> A **Drawing Template** controls *how the drawing behaves* (standard, units, fonts, projection angle). A **Sheet Format** controls *what the paper looks like* (border size, zones, title block lines, and linked property notes). You can swap a Sheet Format on an existing drawing at any time; a Drawing Template is read only once when the file is created.

### 1.2 Parent-child view trees and specialized views

Just as a 3D part has a parent-child feature tree, a production drawing has a **parent-child view tree**. The initial orthogonal projection placed from the 3D model (typically the Front View) is the **Parent View**. Every projected, section, auxiliary, and detail view derived from it is a **Child View** that inherits alignment, scale (unless explicitly overridden), and configuration state from its parent. Deleting or suppressing the parent view breaks or removes its dependent children.

Standard orthogonal views alone cannot clearly document long shafts, tiny retaining-ring grooves, or moving linkages on a standard paper sheet. Production drafters use four specialized associative views to preserve readability without wasting paper (Giesecke et al., Ch. 14; Tickoo, Ch. 11, pp. 11-12 to 11-28):

1. **Broken View (Interrupted View):** Removes a uniform, featureless middle span of a long part (such as a pump shaft, tie rod, or structural channel) using zig-zag or S-curve break lines so the remaining ends can be drawn at a larger, legible scale. Crucially, the CAD dimension across a broken view always displays the **true full-scale length** of the 3D model, never the shortened paper length.
2. **Detail View (Enlarged View):** Circles a small local feature (such as a retaining-ring groove, O-ring gland, or thread relief) on a parent view and projects a magnified view (for example, $2:1$ or $5:1$) elsewhere on the sheet. The view label must explicitly state its enlarged scale (`DETAIL A, SCALE 2:1`).
3. **Crop View:** Trims away unneeded regions of an existing view using a closed sketch boundary so only the region of interest remains. This saves sheet space without creating a second view.
4. **Alternate Position View:** Superimposes a second configuration of a moving assembly (such as a pneumatic clamp open vs. closed, or a valve lever at $0^\circ$ vs. $90^\circ$) onto the primary view using **phantom lines** (long dash, two short dashes) to show stroke envelope and swing clearance on a single view.

![[cadpdm-01-associative-drawing-views-and-template.webp|480]]
*Figure 1. (a) Separation between the Drawing Template (document properties) and Sheet Format (border and title block links) feeding an associative production drawing. (b) ISO A3 sheet layout using a $1:2$ broken front view and a $2:1$ enlarged Detail A to document a stepped pump shaft without cramping dimensions.*

### 1.3 Driving vs. driven dimensions

When dimensioning a 2D drawing generated from a 3D solid, CAD offers two fundamentally different dimension types (Planchard, Ch. 9, pp. 9-18 to 9-34):

> [!info] Driving vs. Driven Dimensions
> - **Driving Dimensions (Model Items):** Imported directly from the 3D part's sketches and features. Editing a driving dimension on the 2D drawing immediately modifies the 3D solid model and updates every other view and assembly using that part.
> - **Driven Dimensions (Reference / Smart Dimensions):** Created independently inside the 2D drawing by clicking projected view edges. They read the geometry from the 3D model and update automatically when the 3D model changes, but editing them in the drawing does **not** alter the 3D solid.

In production workflows, engineers rarely import every sketch dimension blindly. Sketches are often constrained for modeling convenience (for example, symmetric about a mid-plane), whereas production drawings must be dimensioned from **functional datums** that match CNC setups and CMM inspection probes. Importing only key design-intent driving dimensions and adding clean, datum-referenced driven dimensions prevents cluttered sheets and accidental geometry edits during drafting cleanup.

### 1.4 Sheet sizing and broken-view scaling

Under ISO 216 / ISO 5457, standard metric drawing sheets follow a $\sqrt{2}:1$ aspect ratio so folding or scaling between sizes preserves proportions: **A4** ($210 \times 297\text{ mm}$), **A3** ($420 \times 297\text{ mm}$), **A2** ($594 \times 420\text{ mm}$), **A1** ($841 \times 594\text{ mm}$), and **A0** ($1189 \times 841\text{ mm}$). Standard ISO filing margins leave $20\text{ mm}$ on the left edge (for binding punches) and $10\text{ mm}$ on the top, right, and bottom edges.

For a sheet of outer width $W_{\text{sheet}}$ and height $H_{\text{sheet}}$, the usable drawing area inside the border is:

$$W_{\text{usable}} = W_{\text{sheet}} - m_{\text{left}} - m_{\text{right}}, \qquad H_{\text{usable}} = H_{\text{sheet}} - m_{\text{top}} - m_{\text{bottom}}$$

When a part of true length $L$ is drawn at scale factor $S$ (where $1:2$ means $S = 0.5$ and $2:1$ means $S = 2.0$) using a broken view that removes a uniform mid-span $L_{\text{rem}}$ and leaves a visual break gap $g_{\text{break}}$ on paper, the drawn length on the sheet is:

$$L_{\text{drawn}} = (L - L_{\text{rem}}) \cdot S + g_{\text{break}}$$

The drawn views plus inter-view spacing $g_{\text{view}}$ and dimension clearance must fit cleanly inside $W_{\text{usable}}$ without colliding with the title block in the bottom-right corner.

> [!example] Worked Example 1: ISO A3 Sheet Sizing, Broken-View Math, and Enlarged Detail Scale
> A stepped centrifugal pump shaft has a true overall length $L = 840\text{ mm}$ and maximum flange diameter $D_{\max} = 160\text{ mm}$. A retaining-ring groove near the right journal measures $2.15\text{ mm}$ wide by $1.80\text{ mm}$ deep. You must document this shaft on an **ISO A3** sheet ($420 \times 297\text{ mm}$) with standard filing margins ($20\text{ mm}$ left, $10\text{ mm}$ top/right/bottom) and a $180 \times 55\text{ mm}$ title block.
>
> 1. Compute the usable sheet width and height.
> 2. Verify whether an unbroken Front View fits at $1:2$ scale, and check the visual size at $1:5$ scale.
> 3. Using a $1:2$ broken Front View that removes $L_{\text{rem}} = 340\text{ mm}$ of uniform mid-span with a $10\text{ mm}$ paper break gap, verify whether the Front View plus a projected Right End View (with a $30\text{ mm}$ inter-view gap) fit horizontally inside the usable border.
> 4. Find the drawn dimensions of the retaining-ring groove inside an enlarged Detail View A at $2:1$ scale.
>
> **Solution:**
>
> **Step 1: Usable sheet dimensions.**
>
> $$W_{\text{usable}} = 420 - 20 - 10 = 390\text{ mm}, \qquad H_{\text{usable}} = 297 - 10 - 10 = 277\text{ mm}$$
>
> Above the $55\text{ mm}$ title block, the vertical clearance on the right side is $277 - 55 = 222\text{ mm}$.
>
> **Step 2: Unbroken Front View checks.**
> At $1:2$ scale ($S = 0.5$), the unbroken length is:
>
> $$L_{1:2} = 840 \times 0.5 = 420\text{ mm} > 390\text{ mm}$$
>
> This exceeds the usable width by $30\text{ mm}$ even before adding an end view or dimension lines. Dropping to $1:5$ scale ($S = 0.2$) shrinks the shaft length to $840 \times 0.2 = 168\text{ mm}$ and the maximum OD to $160 \times 0.2 = 32\text{ mm}$ (making the $60\text{ mm}$ journal only $12\text{ mm}$ tall on paper, far too cramped for toleranced dimensions).
>
> **Step 3: Broken Front View + Right End View at $1:2$ scale.**
> Removing $L_{\text{rem}} = 340\text{ mm}$ of uniform shaft body with a $10\text{ mm}$ paper gap gives:
>
> $$L_{\text{drawn}} = (840 - 340) \times 0.5 + 10 = 250 + 10 = 260\text{ mm}$$
>
> The projected Right End View diameter at $1:2$ scale is $D_{\text{drawn}} = 160 \times 0.5 = 80\text{ mm}$. Adding the $30\text{ mm}$ inter-view gap yields the total horizontal footprint:
>
> $$W_{\text{total}} = 260 + 30 + 80 = 370\text{ mm} \le 390\text{ mm}$$
>
> This leaves $20\text{ mm}$ of spare horizontal margin inside the border, while the overall dimension still reads the true length `840`.
>
> **Step 4: Detail View A at $2:1$ scale.**
> Multiplying the true groove geometry by $S = 2.0$:
>
> $$w_{\text{groove,drawn}} = 2.15 \times 2 = 4.30\text{ mm}, \qquad d_{\text{groove,drawn}} = 1.80 \times 2 = 3.60\text{ mm}$$
>
> > [!success] Answer
> > 1. Usable ISO A3 area: **$390\text{ mm} \times 277\text{ mm}$** ($222\text{ mm}$ clear above the title block).
> > 2. Unbroken $1:2$ fails ($420\text{ mm} > 390\text{ mm}$, over by $30\text{ mm}$); $1:5$ shrinks the OD to $32\text{ mm}$ (too cramped).
> > 3. Broken $1:2$ Front View ($260\text{ mm}$) + $30\text{ mm}$ gap + End View ($80\text{ mm}$) = **$370\text{ mm} \le 390\text{ mm}$** ($20\text{ mm}$ spare width).
> > 4. Detail View A ($2:1$) draws the groove at **$4.30\text{ mm} \times 3.60\text{ mm}$**.

---

## 2. Custom properties and multi-sheet drawing packages

In [[Dimensioning Conventions, Welding-Fastener Symbols, and Assembly Working Drawings]], you learned the standard zones and fields of a title block. Typing part numbers, materials, and weights manually into a title block works on a single classroom sheet, but in industry it guarantees discrepancies: someone changes the 3D part from cast iron to aluminum, forgets to edit the typed text on the drawing, and the shipping department quotes freight for the wrong weight.

### 2.1 File-level vs. configuration-specific custom properties

Production CAD eliminates manual title-block typing by storing metadata inside the 3D model as **Custom Properties** and linking drawing notes to those fields. Two property scopes exist (Planchard, Ch. 9, pp. 9-18 to 9-34):

- **File-Level Custom Properties (\$PRP / General):** Apply to the entire CAD file regardless of which configuration is active. Typical fields include `DrawnBy`, `Project`, `DraftingStandard`, and `DesignDate`.
- **Configuration-Specific Properties (\$PRPSHEET):** Bound to a specific configuration (variant) of a part or assembly. Typical fields include `PartNo`, `Material`, `Finish`, and `Mass` (dynamically evaluated from the solid's volume and assigned material density via `"SW-Mass@Part.SLDPRT"`).

When a drawing's title block uses \$PRPSHEET:"Mass" and \$PRPSHEET:"Material", switching the active configuration of the drawing view immediately updates the title block, the BOM row, and the PDM data card from the single 3D source of truth.

> [!tip] Quick fact
> Never type a part's mass, material, or part number as static text in a title block. Link title-block notes to configuration-specific properties (\$PRPSHEET) so changing a part's material or switching a drawing view to a different configuration updates the title block and BOM automatically.

### 2.2 Title block governance (ISO 7200 vs. ASME Y14.100) and ASME Y14.24 drawing types

Title blocks act as legal contracts between engineering, manufacturing, and suppliers. Two primary standards govern their fields:

| Feature | ISO 7200 (Metric / International) | ASME Y14.100 (North American / Inch-Metric) |
| :--- | :--- | :--- |
| **Max Title Block Width** | Strictly capped at **$180\text{ mm}$** (so folded A0–A3 prints fit an A4 binder with the title block visible on top) | Variable by sheet size (A–E); typically $159\text{ mm}$ ($6.25\text{ in}$) wide on B–E sheets |
| **Mandatory Identification Fields** | Legal owner, identification number, date of issue, segment/sheet number, title, approval person, document type | Drawing number, title, CAGE code (for defense/aerospace), scale, sheet count, revision letter, approval signatures |
| **Default Projection Symbol** | First-Angle (ISO E) unless third-angle symbol is explicitly shown | Third-Angle (ASME) standard projection symbol |
| **General Tolerance Block** | Often cites ISO 2768-mK (medium linear, K geometric class) | Explicit decimal-place tolerance block (e.g., `.X = ±0.5`, `.XX = ±0.25`, angles `±0.5°`) |

Beyond part and assembly prints, **ASME Y14.24** classifies engineering drawings by legal purpose so purchasing and QA know what authority a print carries:

- **Detail Drawing:** Fully defines a single fabricated part (geometry, material, heat treatment, surface finish, GD&T).
- **Assembly Drawing:** Defines how two or more parts or subassemblies join together, including installation dimensions, torque notes, and balloons linked to a Parts List.
- **Interface Control Drawing (ICD):** Defines only the mechanical, electrical, or fluid boundary geometry (mounting bolt patterns, port threads, envelope clearances) where two separate subsystems or suppliers meet, without disclosing internal proprietary details.
- **Altered Item Drawing:** Starts with an existing commercial off-the-shelf (COTS) part (such as a standard pulley or enclosure) and documents only the secondary machining or modification added in-house while referencing the original vendor part number.
- **Source Control Drawing (SCD):** Specifies performance, testing, and qualification requirements for a commercial item that can be purchased only from listed approved vendors.
- **Tabular Drawing:** Uses one master graphic view with lettered dimensions ($A, B, C$) and a table listing numeric values for an entire family of geometrically similar parts (such as standard bushings or flanges). Each row receives a unique dash-numbered part number.

### 2.3 Multi-sheet packages and coordinate hole tables

Complex assemblies and multi-operation castings rarely fit legibly on one sheet. Spreading views across a **multi-sheet drawing package** follows three rules under ASME Y14.100 (Giesecke et al., Ch. 14):

1. **Full vs. Reduced Continuation Title Block:** Sheet 1 carries the full title block (approvals, tolerances, finish, material, and `SHEET 1 OF N`), the main Revision History Block, General Notes, and the Bill of Materials. Continuation sheets (`SHEET 2 OF N`, `SHEET 3 OF N`) use a **reduced continuation title block** containing only the Drawing Number, Revision Letter, Sheet Number (`2 OF 3`), Scale, and Size, maximizing space for views and preventing conflicting tolerance blocks across sheets.
2. **Zone Cross-Referencing:** Whenever a section or detail view is placed on a different sheet from its cutting plane or detail circle, both ends must cross-reference each other by sheet and alphanumeric zone. For example, Sheet 1 displays `DETAIL B (SH 2, ZN C4)`, and Sheet 2's enlarged view displays `DETAIL B (FROM SH 1, ZN B3) - SCALE 2:1`.
3. **Coordinate Hole Tables:** For plates, manifolds, or baseplates with dozens of drilled and tapped holes, placing linear dimensions on every hole turns the view into an unreadable web of crossing extension lines. Instead, engineers establish a `(0, 0)` datum origin on the part, tag each hole (`A1`, `A2`, `B1`), and place an associative **Coordinate Hole Table** listing `TAG | X | Y | SIZE/CALLOUT`. This format maps directly to CNC vertical machining center (VMC) G-code coordinates.

![[cadpdm-02-custom-properties-and-multisheet-package.webp|480]]
*Figure 2. (a) Single-source custom property linking from file-level (\$PRP) and configuration-specific (\$PRPSHEET) fields into the title block and associative BOM. (b) Three-sheet production package showing full vs. reduced continuation title blocks, cross-sheet zone referencing, and a CNC coordinate hole table.*

> [!example] Worked Example 2: Configuration-Specific Custom Properties and Assembly Mass Rollup
> A centrifugal pump assembly (`100420`) is offered in two CAD configurations controlled by \$PRPSHEET properties. Both share the same cast housing CAD geometry with solid volume $V_h = 3.25 \times 10^{-3}\text{ m}^3$:
> - **Configuration `-01` (Heavy-Duty Industrial):** Gray Cast Iron ASTM A48 Class 30 ($\rho_{\text{CI}} = 7200\text{ kg/m}^3$).
> - **Configuration `-02` (Lightweight Portable):** Aluminum 6061-T6 ($\rho_{\text{Al}} = 2700\text{ kg/m}^3$).
>
> Both configurations share identical internal components: Shaft ($4.80\text{ kg}$), Impeller ($2.65\text{ kg}$), two rolling bearings ($0.42\text{ kg}$ each), Mechanical Seal ($0.35\text{ kg}$), and eight M10 casing bolts ($0.045\text{ kg}$ each).
>
> 1. Compute the CAD-evaluated \$PRPSHEET:"Mass" of the housing for Configuration `-01` and Configuration `-02`.
> 2. Compute the total assembly mass displayed in the title block for each configuration.
> 3. Find the exact mass reduction (in kg and percent) achieved by switching from `-01` to `-02`.
>
> **Solution:**
>
> **Step 1: Housing mass per configuration ($m = \rho V$).**
>
> $$m_{h,\text{CI}} = 7200 \times 3.25 \times 10^{-3} = 23.400\text{ kg}$$
>
> $$m_{h,\text{Al}} = 2700 \times 3.25 \times 10^{-3} = 8.775\text{ kg}$$
>
> **Step 2: Shared internal component mass.**
>
> $$m_{\text{int}} = 4.80 + 2.65 + 2(0.42) + 0.35 + 8(0.045) = 4.80 + 2.65 + 0.84 + 0.35 + 0.36 = 9.000\text{ kg}$$
>
> Adding the housing mass for each configuration gives the title-block assembly mass:
>
> $$m_{\text{total},-01} = 23.400 + 9.000 = 32.400\text{ kg}$$
>
> $$m_{\text{total},-02} = 8.775 + 9.000 = 17.775\text{ kg}$$
>
> **Step 3: Mass reduction and percentage savings.**
>
> $$\Delta m = 32.400 - 17.775 = 14.625\text{ kg}$$
>
> $$\text{Percent reduction} = \frac{14.625}{32.400} \times 100\% = 45.1389\% \approx 45.14\%$$
>
> > [!success] Answer
> > 1. Housing \$PRPSHEET:"Mass": **`-01` = $23.40\text{ kg}$**, **`-02` = $8.775\text{ kg}$**.
> > 2. Total assembly mass: **`-01` = $32.40\text{ kg}$**, **`-02` = $17.775\text{ kg}$**.
> > 3. Switching to Aluminum 6061-T6 saves **$14.625\text{ kg}$ ($45.14\%$)**.

---

## 3. Bill of Materials (BOM) architecture and multi-level explosion

You already know from [[3D parametric & assembly modeling]] that CAD can generate a BOM in three rollup modes (**Top-Level Only**, **Parts Only**, and **Indented**), and from [[Dimensioning Conventions, Welding-Fastener Symbols, and Assembly Working Drawings]] that an assembly BOM builds upward from the title block with balloons matching item numbers. What follows is the engineering and manufacturing structure behind those tables: how BOMs govern purchasing, how multi-level quantities explode, and why engineering BOMs differ from shop-floor BOMs.

### 3.1 Parts list standards (ASME Y14.34 / ISO 7573) and quantity codes

Under **ASME Y14.34** (Associated Lists) and **ISO 7573** (Technical Drawings: Item Lists), a formal Parts List / BOM is either integral to the assembly drawing or issued as a separate controlled document linked to the assembly number. Essential columns include **Item/Find Number**, **Part Number**, **Description**, **Material/Spec**, **Unit Mass**, **Quantity (QTY)**, and **Make/Buy or Source**.

Two non-numeric quantity codes appear regularly on production BOMs and board exams:
- **`AR` (As Required):** Used for bulk consumables whose exact discrete count cannot be specified per unit, such as anaerobic threadlocker (Loctite 243), RTV silicone gasket maker, lithium bearing grease, shim stock, paint, or weld filler wire.
- **`REF` (Reference):** Used when a component is shown on the assembly drawing strictly for spatial context or mating clarity (for example, a customer-supplied electric motor bolted to a pump baseplate) and must **not** be purchased or kitted by the assembly's BOM.

> [!warning] Never Override a CAD BOM Quantity Manually
> Typing a manual number into a CAD BOM quantity cell breaks parametric associativity. If a designer later adds two extra bolts to the 3D assembly, the overridden cell stays frozen at the old count. That mismatch causes a line stoppage on the assembly floor. Fix the 3D assembly instance count (or use an `AR` custom property for bulk consumables) instead.

### 3.2 Phantom subassemblies and child component display

Engineers often group parts into subassemblies purely for CAD convenience (such as grouping a bolt, two flat washers, and a locknut into a `Fastener_Kit.sldasm`, or grouping a bearing and snap ring for easy mating). On the shop floor, however, nobody pre-builds a loose bolt and washer on a separate bench.

To resolve this, CAD and ERP systems support three BOM display behaviors for any subassembly:
- **Show:** Lists the subassembly as a single parent row (and its children underneath in an indented BOM). Used for true stocked subassemblies built on a separate work order.
- **Hide:** Lists only the subassembly row and hides all internal children. Used for purchased sealed modules (such as a commercial gearmotor or mechanical seal cartridge) that are ordered under one vendor part number.
- **Promote (Phantom Subassembly):** Dissolves the subassembly row itself from the BOM and promotes its child components up one level directly into the parent assembly's BOM and multiplies their quantities by the subassembly count.

### 3.3 Multi-level BOM explosion and scrap-adjusted ordering

In a multi-level assembly, a single fastener or bearing often appears in multiple subassemblies and at the top level simultaneously. Computing total procurement demand for a production batch of $N$ finished units requires **exploding** the indented BOM tree down to leaf-level parts, summing every occurrence of each shared part number, and applying a **scrap/yield allowance** $s$ ($0 \le s < 1$):

$$Q_{\text{unit},i} = \sum_{k} \left( \text{Parent Multiplier}_{k} \times q_{i,k} \right), \qquad Q_{\text{net},i} = N \cdot Q_{\text{unit},i}$$

Because scrap is defined as the fraction of ordered parts lost during machining, casting, or assembly, the good yield fraction is $(1 - s)$. The gross order quantity (rounded up to whole discrete units via the ceiling function) is:

$$Q_{\text{order},i} = \left\lceil \frac{Q_{\text{net},i}}{1 - s_i} \right\rceil$$

Note the common exam trap: dividing by $(1 - s_i)$ is **not** the same as multiplying by $(1 + s_i)$. For a $5\%$ scrap rate on $50$ net castings, $50 / 0.95 = 52.63 \to 53$ units (so $53 \times 0.95 = 50.35 \ge 50$ good castings), whereas $50 \times 1.05 = 52.5 \to 53$ happens to match at small counts but under-orders at larger scrap rates or batch sizes. Always divide by $(1 - s)$ unless a problem explicitly defines an "extra buffer percentage" added on top of net demand.

### 3.4 Engineering, manufacturing, and service BOMs

A single product actually has three distinct BOM views across its lifecycle (Zeid, Ch. 18):

| BOM Type | Owner | Grouping Logic | What It Includes / Excludes |
| :--- | :--- | :--- | :--- |
| **Engineering BOM (EBOM)** | Design Engineering (CAD / PDM) | Organized by **product function** (Rotor, Housing, Guard) | Finished part geometries, nominal masses, CAD subassemblies; excludes raw bar stock lengths, paint volume, and shop fixtures |
| **Manufacturing BOM (MBOM)** | Manufacturing / Process Engineering (ERP) | Organized by **build sequence & work centers** | Re-groups parts by assembly station, promotes phantom kits, adds **raw stock** (cut lengths, plate blanks), **consumables** (`AR`), scrap factors, and packaging |
| **Service / Spare-Parts BOM (SBOM)** | Aftermarket / Field Service | Organized by **replaceable wear kits** | Highlights field-serviceable wear items (seals, bearings, impellers, O-ring kits) with service intervals and replacement kit numbers |

![[cadpdm-03-multilevel-bom-ebom-mbom-tree.webp|480]]
*Figure 3. (a) Multi-level indented BOM explosion for Pump Skid `P-1000` (Worked Example 3) with the shared-part rollup for `F-901` hex cap screws across three tree branches. (b) Structural transformation from a function-driven CAD EBOM to a build-sequence ERP MBOM.*

### 3.5 Part numbering schemes

Every row in a BOM is keyed by its **Part Number (P/N)**, the primary database key linking CAD, PDM, ERP, purchasing, and warehouse bins. Companies choose among three schemes:

1. **Intelligent (Significant) Numbering:** Encodes attributes directly into the digits (e.g., `SHF-4140-050-840` for a 4140 steel shaft, $50\text{ mm}$ OD, $840\text{ mm}$ long). *Failure mode:* Breaks down when a material changes slightly, dimensions exceed digit limits, or parts fit two categories. Engineers then have to invent inconsistent exceptions.
2. **Semi-Intelligent Numbering:** Uses a short 2- to 3-character commodity prefix followed by a sequential number (e.g., `100-0420` for machined parts, `200-0100` for subassemblies, `900-0015` for hardware). Balances quick human recognition with long-term scalability.
3. **Non-Intelligent (Sequential / "Dumb") Numbering:** Assigns a pure auto-incrementing number from PDM/ERP (e.g., `0014829`), storing material, category, and size exclusively in searchable PDM metadata fields. This is the modern PLM/ERP best practice because a part number never becomes obsolete or misleading when attributes evolve.

> [!example] Worked Example 3: Multi-Level BOM Explosion, Shared-Part Rollup, and Scrap-Adjusted Cost
> A manufacturing order calls for a batch of $N = 25$ **Pump Skids (`P-1000`)**. The indented CAD EBOM for one skid is:
> - **Level 1:** `1x W-101` Welded Baseplate ($18.5\text{ kg}$, \$95.00, $0\%$ scrap)
> - **Level 1:** `2x S-200` Bearing Pedestal Subassembly (each contains `1x C-201` Casting at $4.2\text{ kg}$, \$38.00, $5\%$ scrap; `1x B-202` 6208 Bearing at $0.36\text{ kg}$, \$14.50, $0\%$ scrap; `4x F-901` M10×30 Hex Screw at $0.045\text{ kg}$, \$0.40, $2\%$ scrap)
> - **Level 1:** `1x S-300` Coupling Guard Subassembly (contains `1x G-301` Guard Plate at $2.1\text{ kg}$, \$22.00, $4\%$ scrap; `6x F-901` Hex Screw)
> - **Level 1:** `4x F-901` Hex Screw (mounting pedestals to baseplate)
>
> 1. Roll up the Parts-Only quantities per skid (especially shared part `F-901`) and compute the unit skid mass and unit BOM cost.
> 2. Compute the net batch demand and scrap-adjusted gross order quantity for every leaf part for $N = 25$ skids.
> 3. Compute the total net batch cost vs. the scrap-adjusted procurement cost.
>
> **Solution:**
>
> **Step 1: Per-skid Parts-Only rollup, mass, and cost.**
> Multiply each Level 2 child by its parent subassembly quantity:
> - `W-101`: $1/\text{skid}$ (mass $= 18.500\text{ kg}$, cost $= \$95.00$)
> - `C-201`: $2 \times 1 = 2/\text{skid}$ (mass $= 8.400\text{ kg}$, cost $= \$76.00$)
> - `B-202`: $2 \times 1 = 2/\text{skid}$ (mass $= 0.720\text{ kg}$, cost $= \$29.00$)
> - `G-301`: $1 \times 1 = 1/\text{skid}$ (mass $= 2.100\text{ kg}$, cost $= \$22.00$)
> - `F-901` (shared across 3 branches): $(2 \times 4) + (1 \times 6) + 4 = 8 + 6 + 4 = 18/\text{skid}$ (mass $= 18 \times 0.045 = 0.810\text{ kg}$, cost $= 18 \times \$0.40 = \$7.20$)
>
> Summing across all leaf parts per skid:
>
> $$m_{\text{skid}} = 18.500 + 8.400 + 0.720 + 2.100 + 0.810 = 30.530\text{ kg}$$
>
> $$C_{\text{skid}} = 95.00 + 76.00 + 29.00 + 22.00 + 7.20 = \$229.20$$
>
> **Step 2: 25-skid batch net demand and scrap-adjusted order quantities.**
> Using $Q_{\text{order}} = \lceil Q_{\text{net}} / (1 - s) \rceil$:
> - `W-101`: $Q_{\text{net}} = 25 \times 1 = 25 \implies Q_{\text{order}} = 25$ (cost $= \$2{,}375.00$)
> - `C-201` ($s = 0.05$): $Q_{\text{net}} = 25 \times 2 = 50 \implies Q_{\text{order}} = \lceil 50 / 0.95 \rceil = \lceil 52.63 \rceil = 53$ (cost $= 53 \times \$38.00 = \$2{,}014.00$)
> - `B-202` ($s = 0$): $Q_{\text{net}} = 25 \times 2 = 50 \implies Q_{\text{order}} = 50$ (cost $= 50 \times \$14.50 = \$725.00$)
> - `G-301` ($s = 0.04$): $Q_{\text{net}} = 25 \times 1 = 25 \implies Q_{\text{order}} = \lceil 25 / 0.96 \rceil = \lceil 26.04 \rceil = 27$ (cost $= 27 \times \$22.00 = \$594.00$)
> - `F-901` ($s = 0.02$): $Q_{\text{net}} = 25 \times 18 = 450 \implies Q_{\text{order}} = \lceil 450 / 0.98 \rceil = \lceil 459.18 \rceil = 460$ (cost $= 460 \times \$0.40 = \$184.00$)
>
> **Step 3: Net vs. scrap-adjusted batch cost.**
>
> $$C_{\text{batch,net}} = 25 \times \$229.20 = \$5{,}730.00$$
>
> $$C_{\text{batch,order}} = 2375 + 2014 + 725 + 594 + 184 = \$5{,}892.00$$
>
> The scrap allowance adds $\$5{,}892.00 - \$5{,}730.00 = \$162.00$ to the purchase order.
>
> > [!success] Answer
> > 1. Shared `F-901` count = **$18\text{ screws/skid}$**; unit skid mass = **$30.530\text{ kg}$**; unit BOM cost = **\$229.20**.
> > 2. Gross orders for 25 skids: **`W-101`: 25**, **`C-201`: 53**, **`B-202`: 50**, **`G-301`: 27**, **`F-901`: 460**.
> > 3. Net batch cost = **\$5,730.00**; scrap-adjusted procurement cost = **\$5,892.00** (an extra **\$162.00**).

---

## 4. Product Data Management (PDM) vault architecture

When a single student models a gearbox on a laptop, Windows folders work fine. The moment three engineers collaborate on the same pump skid over a shared network drive (`\\Server\Projects\Pump\`), unmanaged folders fail in three predictable ways:

1. **Silent Overwrites:** Engineer A and Engineer B both open `Flange.sldprt`. Engineer A saves first; Engineer B saves ten minutes later and overwrites Engineer A's work without warning.
2. **Broken External References:** Someone renames `Flange.sldprt` to `Flange_v2_FINAL.sldprt` in Windows File Explorer. Every parent assembly and drawing that points to the old filename opens with missing-file errors and blank views.
3. **File Proliferation:** Engineers copy entire project folders to their desktops ("just to be safe"), creating conflicting copies where nobody knows which file matches the released shop print.

### 4.1 Three-tier PDM vault architecture and check-out locking

A **Product Data Management (PDM)** system (such as SolidWorks PDM, Autodesk Vault, or Windchill) eliminates those failures using a **3-tier vault architecture** (Zeid, Ch. 18):

1. **SQL Metadata Database:** Tracks every file's unique ID, custom properties, parent-child references (`Contains` and `Where Used`), active check-out owner, lifecycle state, revision history, and user permissions.
2. **Archive Server:** Stores compressed, immutable binary snapshots of every checked-in version of every CAD file (`v1`, `v2`, ..., `v14`). Users never browse or edit the Archive Server directly.
3. **Local Workstation Cache:** When an engineer opens a file from the vault, PDM copies it to a local working folder for fast CAD graphics performance.

Concurrency is governed by **Check-Out / Check-In locking**:
- **Check Out:** Grants exclusive **write ownership** of a file to one engineer. Every other user can still open, view, and mate that part in assemblies as **read-only**, and sees exactly who holds the lock so silent overwrites cannot happen.
- **Check In:** Uploads the modified file back to the Archive Server, increments the file's **Version** counter (`v14` -> `v15`), records a mandatory check-in comment in the audit log, and releases the write lock.
- **Undo Check-Out:** Discards local edits and releases the lock without creating a new version.
- **Get Latest:** Pulls newly checked-in versions from the Archive Server into a teammate's local cache.

### 4.2 Reference integrity: `Contains` and `Where Used`

Because the SQL database indexes every CAD file link, PDM exposes two live relational queries:
- **`Contains` (Downward Tree):** Lists every child part, subassembly, and Toolbox fastener referenced by a selected assembly or drawing.
- **`Where Used` (Upward Impact Tree):** Lists every parent subassembly, top-level machine, and drawing that references a selected part.

Before editing any shared component (such as a standard flange or bearing housing), an engineer runs **`Where Used`** to see every downstream product affected by the change. Moreover, renaming or moving a file **inside the PDM vault** automatically updates every parent assembly and drawing reference in the SQL database so zero links ever break. To branch an existing assembly into a new customer project without mutating the original, engineers use **Copy Tree** (or Pack and Go), which duplicates the assembly hierarchy with fresh filenames and re-points all internal references cleanly.

### 4.3 Version vs. revision

> [!info] Version vs. Revision
> - **Version (`v1`, `v2`, `v3`, ...):** An automatic, internal save-history counter that increments every time a file is **Checked In** during active design work. Versions are private engineering checkpoints used for rollback and never appear on a released shop print's revision block.
> - **Revision (`Rev A`, `Rev B`, `Rev C`, ...):** A formal, human-approved **release milestone** stamped only when a drawing and model pass review and enter the `Released` state (typically under an Engineering Change Order). A part at `Rev C` might correspond to internal file version `v14`.

![[cadpdm-04-pdm-vault-checkin-checkout-architecture.webp|480]]
*Figure 4. (a) Three-tier PDM vault architecture separating SQL metadata, archived CAD binaries, and local caches with exclusive Check-Out write locking. (b) `Where Used` upward impact tree for `100240-Flange.sldprt` (Worked Example 4), showing how issuing a new part number (`100512 Rev A`) isolates unaffected product lines.*

> [!example] Worked Example 4: PDM `Where Used` Impact Analysis on a Shared Flange
> In a PDM vault, a shared machined component `100240-Flange.sldprt` (currently `Rev C`, file version `v14`, with linked drawing `100240-Flange.slddrw`) appears in the `Where Used` tree of two subassemblies:
> - `200100-PumpHead.sldasm` (`Rev B`), which is used in two top-level machines: `300100-Skid-A` (`Rev D`) and `300200-Skid-B` (`Rev A`).
> - `200150-FilterUnit.sldasm` (`Rev C`), which is used in `300300-Skid-C` (`Rev B`).
>
> Every assembly has its own controlled `.slddrw` drawing file. Compare the exact vault file impact under two change scenarios:
> - **Case A:** An internal stress-relief fillet on `100240-Flange` is increased from $R2\text{ mm}$ to $R3\text{ mm}$. External dimensions, bolt pattern, and mating clearances remain unchanged (fully interchangeable).
> - **Case B:** The bolt circle diameter (BCD) must increase from $120\text{ mm}$ to $130\text{ mm}$ for higher torque capacity. This change breaks physical interchangeability. Only `200100-PumpHead` (and its parent skids) will adopt the new flange; `200150-FilterUnit` must keep the existing $120\text{ mm}$ BCD flange.
>
> **Solution:**
>
> **Case A (Interchangeable change -> Revision Bump):**
> Because Form, Fit, and Function are preserved, the part keeps Part Number `100240`. Under an approved ECO, `100240-Flange.sldprt` and `100240-Flange.slddrw` transition from `Rev C` to **`Rev D`** (at a new file version, e.g., `v15`). Because parent assembly BOMs reference part number `100240` (and its latest released revision), none of the parent assemblies or their drawings require a revision bump.
> - **Total files revised:** **$2$ files** (`100240-Flange.sldprt` and `100240-Flange.slddrw`).
>
> **Case B (Non-interchangeable change -> New Part Number):**
> Changing the BCD from $120\text{ mm}$ to $130\text{ mm}$ breaks **Fit** (the new flange will not bolt onto existing `FilterUnit` housings). Therefore, `100240-Flange` must remain untouched at `Rev C` so `200150-FilterUnit` and `300300-Skid-C` stay completely valid.
> 1. **New files created (2):** `100512-Flange.sldprt` (`Rev A`) and `100512-Flange.slddrw` (`Rev A`).
> 2. **Affected parent assemblies & drawings revised (6):**
>    - `200100-PumpHead.sldasm` + `.slddrw` (`Rev B` -> `Rev C`, replacing `100240` with `100512` in the BOM)
>    - `300100-Skid-A.sldasm` + `.slddrw` (`Rev D` -> `Rev E`)
>    - `300200-Skid-B.sldasm` + `.slddrw` (`Rev A` -> `Rev B`)
> 3. **Unaffected files (0 changes):** `100240-Flange`, `200150-FilterUnit`, and `300300-Skid-C` remain locked at their released revisions.
>
> > [!success] Answer
> > - **Case A (FFF preserved):** **$2$ files** bumped (`100240` model + drawing, `Rev C` -> `Rev D`); zero parent assemblies disturbed.
> > - **Case B (Fit broken):** **$2$ new files** created (`100512 Rev A` model + drawing) and **$6$ parent files** revised (`200100`, `300100`, `300200` + their 3 drawings); `FilterUnit` (`200150`) and `Skid-C` (`300300`) remain safely isolated on `100240 Rev C`.

---

## 5. Revision control and engineering change management

A PDM vault stores files cleanly, but without disciplined rules governing *when* a part gets a new revision versus a new part number, a warehouse can easily mix incompatible parts in the same storage bin.

### 5.1 The Form-Fit-Function (FFF) interchangeability rule

The governing rule of engineering configuration management (ASME Y14.100; ASME Y14.35) is the **Form-Fit-Function (FFF) Interchangeability Test**:

> [!info] Form-Fit-Function (FFF) Rule
> - **Form:** External shape, overall envelope dimensions, mass, and visual appearance that affect handling or packaging.
> - **Fit:** Ability of a part to physically interface, mate, clear, or interconnect with adjacent parts (bolt circles, shaft/bore tolerances, thread pitch, keyways).
> - **Function:** Performance capability, load rating, pressure/temperature rating, corrosion resistance, or safety rating of the part.
>
> **Decision Rule:** If the modified part is **two-way interchangeable** with the old part (the new part works in old assemblies, *and* the old part still works in new assemblies without rework), **keep the same Part Number and increment the Revision Letter**. If two-way interchangeability is broken in any of Form, Fit, or Function, you **must assign a brand-new Part Number (starting at Rev A)**.

Consider a quick mental test: suppose a warehouse bin labeled `100240` holds 40 old flanges ($120\text{ mm}$ BCD) and 40 new flanges ($130\text{ mm}$ BCD) because an engineer bumped the revision instead of creating a new part number. A mechanic pulling a flange from bin `100240` for a field repair now has a 50% chance of grabbing a flange whose bolt holes will not line up. Creating a new part number guarantees separate ERP inventory records and separate warehouse bins.

### 5.2 PDM document lifecycle state machine

A PDM workflow enforces document maturity through four controlled states:

1. **In Work (WIP):** Editable by the assigned design engineer (via Check-Out). Internal versions increment (`v1, v2, v3...`). Any PDF exported in this state is automatically stamped with a diagonal **`PRELIMINARY - NOT FOR PRODUCTION`** watermark.
2. **Under Review (Pending Approval):** Write-locked for the designer; routed electronically to a Checker, Lead Engineer, or QA reviewer to verify GD&T, BOM accuracy, FFF compliance, and manufacturability. If defects exist, the reviewer clicks **Reject** to return the file to `In Work`.
3. **Released:** Permanently write-locked (immutable). PDM automatically stamps the official **Revision Letter** (`Rev A`), writes the approver's name and timestamp into the title block, and triggers automated neutral exports (`PDF/A`, `STEP`, `DXF`, `BOM`). Nobody can edit a `Released` file directly; modifying it requires a formal ECO transition back to `In Work` (or `Under Change`), which increments the revision upon re-approval.
4. **Obsolete:** Permanently retired and hidden from new BOM searches, yet preserved in the archive for warranty, regulatory, and product-liability audits.

### 5.3 Revision lettering: ASME Y14.35 vs. ISO 11442

Under **ASME Y14.35** (Revision of Engineering Drawings and Associated Documents), released revisions use single uppercase English letters (`A, B, C, ...`), **strictly excluding six ambiguous letters**:

$$\text{Excluded under ASME Y14.35: } \{\mathbf{I},\; \mathbf{O},\; \mathbf{Q},\; \mathbf{S},\; \mathbf{X},\; \mathbf{Z}\}$$

Each exclusion prevents a specific shop-floor misreading: `I` looks like `1`; `O` and `Q` look like `0`; `S` looks like `5`; `X` looks like a multiplication/cross mark or dimension placeholder; and `Z` looks like `2`. That leaves **20 valid single-letter revisions**:

`A, B, C, D, E, F, G, H, J, K, L, M, N, P, R, T, U, V, W, Y`

If a long-lived drawing passes `Rev Y`, it rolls over to double letters (`AA, AB, AC, ...`, still excluding the same six letters). Initial release is `Rev A` (or `-` / `NC` for "No Change" in some legacy defense shops before the first revision `A`).

By contrast, **ISO 11442** and many European/automotive PDM vaults use a **numeric-to-alphabetic split**: pre-release prototypes use numeric identifiers (`01, 02, 03` or `P1, P2`) so prototype prints are instantly distinguishable from released production prints (`A, B, C` or `1.0, 2.0`).

> [!tip] Quick fact
> Memorize the six forbidden ASME Y14.35 revision letters using the visual lookalike mnemonic **I-O-Q-S-X-Z** (`1-0-0-5-×-2`). Never assign `Rev I`, `Rev O`, `Rev Q`, `Rev S`, `Rev X`, or `Rev Z` to a production drawing.

### 5.4 The ECR-ECO-ECN loop and inventory disposition

Once a drawing is `Released`, every design modification follows a three-document audit chain:

1. **ECR (Engineering Change Request):** Filed by any stakeholder (production, QA, field service, or design) to document a problem, root cause, proposed solution, and estimated cost/schedule impact. Reviewed by a cross-functional **Change Control Board (CCB)** representing Engineering, Manufacturing, Purchasing, and QA.
2. **ECO (Engineering Change Order):** The formal, approved execution authorization issued after CCB sign-off. It directs CAD updates, BOM edits, PDM revision increments, **Effectivity** (whether the change takes effect on a specific calendar date or a specific machine serial number, e.g., `S/N 1045 and up`), and **Inventory Disposition** for existing stock and work-in-process (WIP):
   - **Use-As-Is:** Exhaust existing inventory first (valid only when FFF is preserved and no safety/reliability failure exists).
   - **Rework:** Modify existing parts on the shop floor to match the new revision when rework cost is lower than net replacement cost.
   - **Scrap:** Discard existing stock immediately (mandatory for safety defects or when rework exceeds replacement cost).
3. **ECN (Engineering Change Notice):** The broadcast notification sent to the shop floor, suppliers, purchasing, and field service announcing that the ECO is complete and the new revision is live.

The economic break-even point between **Rework** and **Scrap & Replace** for $N_{\text{stock}}$ in-stock units with fixed rework setup cost $C_{\text{setup}}$, variable rework + inspection cost $c_{\text{rw}}$ per unit, new replacement cost $c_{\text{new}}$ per unit, and scrap salvage value $c_{\text{salvage}}$ per unit is:

$$C_{\text{rework}} = C_{\text{setup}} + N_{\text{stock}} \cdot c_{\text{rw}}, \qquad C_{\text{scrap}} = N_{\text{stock}} \cdot (c_{\text{new}} - c_{\text{salvage}})$$

Rework is economical whenever $C_{\text{rework}} < C_{\text{scrap}}$, giving the maximum allowable variable rework cost per unit:

$$c_{\text{rw,max}} = (c_{\text{new}} - c_{\text{salvage}}) - \frac{C_{\text{setup}}}{N_{\text{stock}}}$$

![[cadpdm-05-pdm-lifecycle-and-eco-workflow.webp|480]]
*Figure 5. (a) Four-state PDM document lifecycle machine with immutable `Released` snapshots and formal ECO revision loops. (b) Form-Fit-Function (FFF) interchangeability gate embedded inside the `ECR -> ECO -> ECN` change-control loop.*

> [!example] Worked Example 5: ASME Y14.35 Revision Sequence and ECO Inventory Disposition Economics
> A cast pump housing drawing is currently at **`Rev H`** under ASME Y14.35. An approved ECO requires adding a $1.5\text{ mm}$ chamfer to an internal oil gallery (preserving Form, Fit, and Function).
>
> 1. What are the next **three** legal released revision letters following `Rev H` under ASME Y14.35?
> 2. The warehouse currently holds $N_{\text{stock}} = 80$ machined housings at `Rev H`. Each new replacement housing costs $c_{\text{new}} = \$140.00$, and scrapped castings recover $c_{\text{salvage}} = \$12.00$ each in foundry scrap value. Reworking the 80 housings in-house requires a CNC fixture setup cost of $C_{\text{setup}} = \$480.00$, machining labor of $\$18.50/\text{unit}$, and QA inspection of $\$4.00/\text{unit}$. Compare the total cost of **Rework** vs. **Scrap & Replace**, and compute the break-even variable rework cost per unit.
>
> **Solution:**
>
> **Step 1: ASME Y14.35 revision progression.**
> The standard alphabet after `H` is `I, J, K, L`. Because ASME Y14.35 forbids **`I`** (looks like `1`), we skip `I`. The next three valid letters are **`J`**, **`K`**, and **`L`**.
>
> **Step 2: Total cost of Option 1 (Rework).**
> Variable rework cost per housing:
>
> $$c_{\text{rw}} = 18.50 + 4.00 = \$22.50/\text{unit}$$
>
> $$C_{\text{rework}} = 480.00 + 80(22.50) = 480.00 + 1800.00 = \$2{,}280.00 \quad (\$28.50/\text{unit})$$
>
> **Step 3: Total cost of Option 2 (Scrap & Replace).**
> Net replacement cost per housing after scrap recovery: $140.00 - 12.00 = \$128.00/\text{unit}$.
>
> $$C_{\text{scrap}} = 80 \times 128.00 = \$10{,}240.00$$
>
> Reworking saves $\$10{,}240.00 - \$2{,}280.00 = \$7{,}960.00$.
>
> **Step 4: Break-even variable rework cost per unit.**
>
> $$c_{\text{rw,max}} = \frac{10{,}240.00 - 480.00}{80} = \frac{9{,}760.00}{80} = \$122.00/\text{unit}$$
>
> > [!success] Answer
> > 1. Next three ASME Y14.35 revision letters after `Rev H`: **`J`, `K`, `L`** (skipping `I`).
> > 2. **Rework** costs **\$2,280.00** (\$28.50/unit) vs. **Scrap & Replace** at **\$10,240.00** (\$128.00/unit), saving **\$7,960.00**. Rework remains economical up to a break-even variable cost of **\$122.00/unit**.

---

## 6. Automated release packages and pre-release audits

A machine shop or laser-cutting vendor rarely opens native `.sldprt` or `.slddrw` files directly; they may run a different CAD/CAM platform or have older software versions. Relying on engineers to manually click *Save As PDF* and *Save As STEP* before emailing files to suppliers invites human error (sending yesterday's version or forgetting to update the BOM).

### 6.1 Automated PDM neutral deliverables

In a mature PDM environment, transitioning an assembly package to **`Released`** automatically triggers a background task server to generate four synchronized, neutral manufacturing deliverables directly from the newly locked revision (as introduced for neutral CAD formats in [[Specialized CAD & GD&T]]):

1. **Controlled `PDF/A` Prints:** Archival-grade PDFs with embedded fonts (preventing GD&T symbols from turning into boxes on shop-floor tablets), stamped with the official `RELEASED REV` letter, approver signatures, and an automatic footer reading **`UNCONTROLLED WHEN PRINTED - VERIFY CURRENT REVISION IN PDM`**.
2. **`STEP AP242` (`.stp`) 3D Solid Models:** Exact B-Rep solid geometry plus semantic Product and Manufacturing Information (PMI) for CNC CAM toolpath generation and CMM inspection programming. Generated for every custom machined part and top-level/subassembly needing 3D CAM or fit verification.
3. **`DXF 1:1` Flat Patterns (`.dxf`):** True $1:1$ scale 2D cutting profiles generated exclusively for sheet-metal or flat laser/waterjet-cut plates, with bend lines separated onto a dedicated non-cutting layer and zero title blocks, dimensions, or text clutter that could confuse a laser nesting controller.
4. **Structured BOM Export (`CSV` or `XML`):** Automated EBOM transfer from the PDM SQL database straight into the company's ERP/MRP system (carrying Part Number, Revision, Quantity, Material, and Unit Mass). This removes manual re-keying by purchasing clerks.

### 6.2 The five-point pre-release drawing audit

Before a Checker clicks **Approve** in the `Under Review` state, every production drawing package must clear five verification gates:

1. **Title Block & Projection Integrity:** Correct part number, active configuration material and mass (linked via \$PRPSHEET, never static text), projection symbol matching the view layout, units, scale, and accurate `SHEET X OF Y` count across all continuation sheets.
2. **Balloon-to-BOM 1-to-1 Match:** Every physical item in the assembly has a balloon pointing to it, every balloon number matches the exact BOM row, no manual quantity overrides exist, and all `AR`/`REF` items are tagged properly.
3. **Views, GD&T, and Tolerance Stack-Up Clarity:** No missing dimensions, no double-dimensioned (over-constrained) features, clear broken/detail view scales, complete datum reference frames, and verified mating clearances.
4. **PDM Reference & FFF Compliance:** Zero broken external references, no unresolved lightweight components, `Where Used` impact checked for shared parts, and strict compliance with the Form-Fit-Function interchangeability rule.
5. **Valid Revision & Change Documentation:** Legal ASME Y14.35 revision letter (no `I, O, Q, S, X, Z`), revision triangle clouding matching every entry in the Revision History Block, and linked ECO number with inventory disposition.

![[cadpdm-06-release-package-and-audit-pipeline.webp|480]]
*Figure 6. End-to-end PDM release pipeline showing the 5-point pre-release audit gate and the four neutral deliverables auto-generated upon transition to the `Released` state.*

> [!example] Worked Example 6: Automated Release Package File Audit
> A gear pump assembly is ready for `Rev A` release in PDM. The BOM contains:
> - $1$ Top-Level Assembly (`GP-100`)
> - $1$ Multi-sheet Welded Mounting Bracket Subassembly (`GP-200`) fabricated from $3$ laser-cut steel plates (all $3$ plates are detailed on continuation sheets of `GP-200`'s multi-sheet weldment drawing)
> - $4$ Custom CNC-Machined Parts (Pump Body, Cover, Drive Gear, Idler Gear), each with its own detail drawing
> - $2$ Commercial Off-The-Shelf (COTS) hardware lines (O-rings and socket-head cap screws, purchased by catalog number with no in-house drawings)
>
> Company PDM release rules specify:
> - Generate $1$ `PDF/A` for every controlled native drawing.
> - Generate $1$ `STEP AP242` for every custom CNC-machined part plus $1$ for the top-level assembly (for customer envelope verification).
> - Generate $1$ `DXF 1:1` flat pattern for every laser-cut steel plate.
> - Generate $1$ structured `CSV` EBOM for the top-level assembly.
>
> Count (a) the total number of controlled native CAD drawings and (b) the total number of auto-generated neutral release files in the release package.
>
> **Solution:**
>
> **Step 1: Controlled native CAD drawings.**
> - Top-level assembly drawing (`GP-100.slddrw`): $1$
> - Multi-sheet weldment subassembly drawing (`GP-200.slddrw`, covering the weldment and its 3 plates): $1$
> - Custom CNC-machined part detail drawings: $4$
> - COTS hardware drawings: $0$ (purchased items are specified by vendor catalog number in the BOM)
>
> $$N_{\text{drawings}} = 1 + 1 + 4 = 6\text{ controlled native drawings}$$
>
> **Step 2: Auto-generated neutral release files.**
> - Controlled `PDF/A` prints (1 per native drawing): $6$
> - `STEP AP242` 3D models ($4$ custom CNC parts $+ 1$ top-level assembly): $5$
> - `DXF 1:1` flat patterns ($3$ laser-cut steel plates): $3$
> - Structured `CSV` EBOM ($1$ top-level ERP handoff): $1$
>
> $$N_{\text{neutral}} = 6 + 5 + 3 + 1 = 15\text{ neutral release files}$$
>
> > [!success] Answer
> > - Controlled native CAD drawings: **$6$ drawings** (`1` top-level + `1` multi-sheet weldment + `4` CNC detail parts; `0` for COTS hardware).
> > - Auto-generated neutral release files: **$15$ files** (`6 PDF/A` + `5 STEP AP242` + `3 DXF 1:1` + `1 CSV EBOM`).

---

## 7. Self-checks

Test your grasp of production drawings, BOM math, and PDM revision control before consulting the Solving Guide. Expand each card only after working out your own answer.

> [!question]- 1. Why do CAD systems separate the Drawing Template (`.drwdot`) from the Sheet Format (`.slddrt`)?
> The **Drawing Template** stores Document Properties (drafting standard, units, decimal precision, fonts, arrow styles, projection angle), whereas the **Sheet Format** stores paper-specific graphics (sheet size, border, zone grid, title block geometry, and property-linked notes). Separating them lets a drafter swap an A3 border to an A2 border on an existing drawing without losing drafting standards or recreating views.

> [!question]- 2. A $1200\text{ mm}$ tie rod is drawn at $1:2$ scale using a broken view that removes $500\text{ mm}$ of uniform shank with a $12\text{ mm}$ paper break gap. What length does the rod occupy on paper, and what number does the overall length dimension display?
> Paper length: $L_{\text{drawn}} = (1200 - 500) \times 0.5 + 12 = 350 + 12 = \mathbf{362\text{ mm}}$.
> The overall length dimension still displays the true full-scale model length: **`1200`** (never `362`).

> [!question]- 3. When should a CAD subassembly be set to **Promote (Phantom)** vs. **Hide** in an assembly BOM?
> Set a subassembly to **Promote (Phantom)** when it is grouped only for CAD convenience or shop-floor kitting and has no separate work order (its child parts move up into the parent BOM). Set it to **Hide** when it is a purchased sealed module (such as a commercial gearmotor or mechanical seal cartridge) ordered under a single vendor part number whose internal components are not bought individually.

> [!question]- 4. A machine requires $12$ custom brass bushings per unit. You must build $30$ machines, and machining scrap is $4\%$. How many bushings must be ordered?
> Net demand: $Q_{\text{net}} = 30 \times 12 = 360$ bushings.
> Scrap-adjusted order: $Q_{\text{order}} = \lceil 360 / (1 - 0.04) \rceil = \lceil 360 / 0.96 \rceil = \lceil 375.0 \rceil = \mathbf{375\text{ bushings}}$.

> [!question]- 5. In a PDM vault, what is the difference between a **Version** and a **Revision**, and why should you never rename a CAD part in Windows File Explorer?
> A **Version** (`v1, v2, v3...`) is an automatic internal checkpoint created on every Check-In during design work; a **Revision** (`Rev A, B, C...`) is an official, approved release milestone stamped only upon passing review into the `Released` state. Renaming a file in Windows File Explorer bypasses the PDM SQL database, breaking every parent assembly and drawing reference that points to the old filename.

> [!question]- 6. A stainless-steel pump shaft (`P/N 100850`, currently `Rev N`) has its bearing journal diameter increased from $35.00\text{ mm}$ to $40.00\text{ mm}$ to handle higher radial load. Should you issue `Rev P` or a new part number? What if instead you only changed the surface roughness callout from $R_a\ 1.6\text{ }\mu\text{m}$ to $R_a\ 0.8\text{ }\mu\text{m}$?
> - Increasing the journal from $35\text{ mm}$ to $40\text{ mm}$ breaks **Fit** (old $35\text{ mm}$ bearings will not fit the new shaft), so two-way interchangeability is lost: you **must assign a new Part Number at `Rev A`**.
> - Tightening surface finish from $R_a\ 1.6$ to $R_a\ 0.8\text{ }\mu\text{m}$ preserves Form, Fit, and Function: keep `P/N 100850` and bump the revision from `Rev N` to **`Rev P`** (skipping the forbidden letter `O` under ASME Y14.35).

> [!question]- 7. Why do automated PDM release pipelines stamp `UNCONTROLLED WHEN PRINTED` on `PDF/A` outputs and strip title blocks/dimensions from `DXF 1:1` flat patterns?
> Paper prints can linger on a shop bench after a newer ECO releases `Rev C`, so the footer warns machinists to verify the current revision in PDM before cutting metal. Stripping title blocks and dimensions from `DXF 1:1` flat patterns prevents CNC laser or waterjet nesting software from interpreting text or border lines as cutting paths.

---

## Board-Exam Solving Guide (Under 3 Minutes)

Production drawing, BOM, and PDM problems on Mechanical Engineering exams and industry CAD certification tests (CSWA/CSWP/PDM) reward fast pattern recognition and exact arithmetic.

### 1. Fast problem recognition cues
- **"Fits on ISO A3/A2 sheet?" or "Broken view length"** -> Subtract margins ($20\text{ mm}$ left, $10\text{ mm}$ others for ISO), then apply $L_{\text{drawn}} = (L - L_{\text{rem}})S + g_{\text{break}}$. Remember: the dimension text always stays the true length $L$.
- **"Total fasteners / batch order with scrap rate $s$"** -> Explode every branch of the BOM tree (multiply by parent subassembly QTY!), sum shared part numbers across all branches, multiply by batch size $N$, and divide by $(1 - s)$ with ceiling rounding $\lceil \cdot \rceil$.
- **"Revision bump vs. New Part Number"** -> Run the 2-way **FFF test** (Form, Fit, Function). If old and new parts cannot swap freely in both directions, it is **always** a New Part Number at `Rev A`.
- **"Next revision letter after Rev X"** -> Check the six forbidden ASME Y14.35 letters: **`I, O, Q, S, X, Z`**. Skip them immediately (`H -> J`, `N -> P`, `P -> R`, `R -> T`, `W -> Y`, `Y -> AA`).
- **"Rework vs. Scrap & Replace"** -> Compare $C_{\text{setup}} + N c_{\text{rw}}$ against $N(c_{\text{new}} - c_{\text{salvage}})$. Never forget to subtract scrap salvage recovery from the new part cost.

### 2. Thirty-second sanity checklist
- Did you accidentally multiply by $(1 + s)$ instead of dividing by $(1 - s)$ on a scrap-rate BOM problem?
- Did you count a shared fastener in **every** subassembly where it appears (and multiply by subassembly quantity)?
- On a PDM `Where Used` problem, did you count **both** the 3D model (`.sldprt`/`.sldasm`) and its linked drawing (`.slddrw`) when asked for total files revised?
- On a multi-configuration mass calculation, did you keep \$PRPSHEET (configuration-specific) separate from \$PRP (file-level)?

---

## Appendix A: Master Formula and Standards Quick-Reference Sheet

| Topic | Governing Formula or Rule | Reference Standard |
| :--- | :--- | :--- |
| **Usable ISO Sheet Area** | $W_{\text{usable}} = W_{\text{sheet}} - 20 - 10$; $H_{\text{usable}} = H_{\text{sheet}} - 10 - 10$ (mm) | ISO 216 / ISO 5457 |
| **Broken View Paper Length** | $L_{\text{drawn}} = (L - L_{\text{rem}})\cdot S + g_{\text{break}}$ (dimension text stays $L$) | ASME Y14.3 / ISO 128 |
| **Config Mass Property** | $m = \rho \cdot V$ (auto-evaluated via \$PRPSHEET:"Mass") | CAD Parametric Model |
| **Multi-Level Part Rollup** | $Q_{\text{unit},i} = \sum_k (\text{Parent Mult}_k \times q_{i,k})$; $Q_{\text{net},i} = N \cdot Q_{\text{unit},i}$ | ASME Y14.34 / ISO 7573 |
| **Scrap-Adjusted Gross Order** | $Q_{\text{order},i} = \lceil Q_{\text{net},i} / (1 - s_i) \rceil$ | MRP / Production Control |
| **ISO Title Block Width** | Maximum $180\text{ mm}$ wide (visible after A4 folding) | ISO 7200 |
| **Forbidden Revision Letters** | Exclude `I, O, Q, S, X, Z` (20 valid single letters: `A..H, J..N, P, R, T..W, Y`) | ASME Y14.35 |
| **Rework vs. Scrap Break-Even** | $C_{\text{rework}} = C_{\text{setup}} + N c_{\text{rw}}$ vs. $C_{\text{scrap}} = N(c_{\text{new}} - c_{\text{salvage}})$ | ECO Disposition Analysis |

---

## Appendix B: Common Traps and Diagnostic Error Table

| Mistake / Symptom | Why It Happens | Correct Engineering Practice |
| :--- | :--- | :--- |
| **Wrong mass or material on drawing print** | Drafter typed static text in the title block instead of linking properties. | Link title-block notes to \$PRPSHEET:"Material" and \$PRPSHEET:"Mass". |
| **Broken View shows shortened dimension** | Drafter placed a manual 2D sketch dimension on paper instead of an associative model dimension. | Always use associative CAD dimensions so broken views display the true 3D length. |
| **Line stoppage from missing bolts** | Engineer manually overrode a BOM QTY cell, or forgot a shared screw inside a subassembly. | Never override BOM cells; run a Parts-Only rollup across all branches and include scrap. |
| **Broken links (`File Not Found`) in assemblies** | User renamed or moved a `.sldprt` file in Windows File Explorer outside PDM. | Perform all renames, moves, and branching (`Copy Tree`) strictly inside the PDM vault. |
| **Incompatible parts mixed in one warehouse bin** | Engineer bumped `Rev A -> Rev B` after changing a bolt circle or shaft OD. | Apply the 2-way FFF test; any broken Fit, Form, or Function requires a **New Part Number**. |
| **Illegal revision letter (`Rev I`, `Rev O`, `Rev S`)** | PDM workflow used a naive `A–Z` alphabet counter without exclusions. | Configure PDM revision schemes to skip `I, O, Q, S, X, Z` per ASME Y14.35. |
| **Laser cutter cuts the title block border** | Engineer exported the full `.slddrw` sheet as a DXF instead of the 3D flat pattern. | Export `DXF 1:1` directly from the sheet-metal flat pattern with bend lines on a separate layer. |

---

## Appendix C: Glossary of key terms

- **Altered Item Drawing (ASME Y14.24):** A drawing specifying in-house machining or modification performed on a commercial off-the-shelf (COTS) item.
- **`AR` (As Required):** BOM quantity notation for bulk consumables (grease, adhesive, paint, weld wire) whose exact discrete piece count is not fixed per assembly.
- **Check-Out / Check-In:** PDM concurrency mechanism granting exclusive write-lock ownership to one user (`Check-Out`) and committing a new file version back to the vault while releasing the lock (`Check-In`).
- **`Contains` / `Where Used`:** Relational PDM database queries showing all child components inside a file (`Contains`) and all parent assemblies/drawings referencing a file (`Where Used`).
- **Drawing Template (`.drwdot` / `.dwt`):** Master file storing document-level drafting standards, units, fonts, and projection rules for new drawings.
- **Driven vs. Driving Dimension:** A driving dimension (Model Item) controls 3D model geometry when edited; a driven dimension reads geometry associatively without altering the 3D solid.
- **EBOM / MBOM / SBOM:** Engineering BOM (function-grouped from CAD), Manufacturing BOM (build-sequence grouped in ERP with raw stock, consumables, and scrap), and Service BOM (field-replaceable wear kits).
- **ECR / ECO / ECN:** Engineering Change Request (proposal), Engineering Change Order (approved execution directive with effectivity and stock disposition), and Engineering Change Notice (broadcast release notification).
- **Form-Fit-Function (FFF):** Three-part two-way interchangeability test determining whether a design change receives a revision bump (interchangeable) or a new part number (non-interchangeable).
- **Interface Control Drawing (ICD):** Drawing defining physical, mechanical, or fluid mating boundaries between two subsystems without detailing internal proprietary design.
- **Phantom Subassembly (`Promote`):** A CAD subassembly dissolved during BOM generation so its child components roll up directly into the parent assembly's BOM.
- **`REF` (Reference):** BOM quantity notation for a component shown only for context or mating reference and excluded from procurement.
- **Revision vs. Version:** A Version (`v1, v2...`) tracks internal Check-In saves; a Revision (`Rev A, B...`) marks an officially approved, immutable release state.
- **Sheet Format (`.slddrt`):** Paper-size layer storing drawing borders, zone markers, title block geometry, and linked property notes (\$PRPSHEET).
