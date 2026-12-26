---
type: drill-set
generated: drill_to_md
drill: cad-production-drawing-generation-bill
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Computer-Aided Drafting
semester: 2nd Year - 1st Semester
topic: "Production Drawing Generation, Bill of Materials (BOM), and PDM Revision Control"
companion: "[[Production Drawing Generation, Bill of Materials (BOM), and PDM Revision Control - Reviewer]]"
tags:
  - drill
---
# Production Drawing Generation, Bill of Materials (BOM), and PDM Revision Control - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Production Drawing Generation, Bill of Materials (BOM), and PDM Revision Control - Reviewer]].

## Formulas from memory

> [!question]- CAD6F1. Usable drawing width $W_{\text{usable}}$ and height $H_{\text{usable}}$ inside standard ISO 5457 filing margins
> $$W_{\text{usable}} = W_{\text{sheet}} - m_{\text{left}} - m_{\text{right}} = W_{\text{sheet}} - 20 - 10$$ $$H_{\text{usable}} = H_{\text{sheet}} - m_{\text{top}} - m_{\text{bottom}} = H_{\text{sheet}} - 10 - 10$$ (all dimensions in mm; $20\text{ mm}$ left filing margin, $10\text{ mm}$ top, right, and bottom).

> [!question]- CAD6F2. Drawn paper length $L_{\text{drawn}}$ of a broken view with true length $L$, removed uniform mid-span $L_{\text{rem}}$, scale factor $S$, and paper break gap $g_{\text{break}}$
> $$L_{\text{drawn}} = (L - L_{\text{rem}})\cdot S + g_{\text{break}}$$ The associative overall dimension on the drawing still displays the true full-scale length $L$.

> [!question]- CAD6F3. Drawn paper size of a local feature inside an enlarged Detail View at scale factor $S$ (e.g., $2:1 \implies S = 2$)
> $$d_{\text{drawn}} = d_{\text{true}}\cdot S$$ The view label must explicitly state its scale (for example, `DETAIL A, SCALE 2:1`).

> [!question]- CAD6F4. Configuration-specific part mass (`$PRPSHEET:"Mass"`) from CAD solid volume $V$ and material density $\rho$, plus percent mass reduction
> $$m = \rho V, \qquad \%\text{ reduction} = \frac{m_1 - m_2}{m_1} \times 100\%$$ with $\rho$ in $\text{kg/m}^3$, $V$ in $\text{m}^3$, and $m$ in kg.

> [!question]- CAD6F5. Multi-level BOM per-unit rollup $Q_{\text{unit},i}$ and net batch demand $Q_{\text{net},i}$ for $N$ finished assemblies
> $$Q_{\text{unit},i} = \sum_k \left(\text{Parent Multiplier}_k \times q_{i,k}\right), \qquad Q_{\text{net},i} = N\cdot Q_{\text{unit},i}$$ summing across every tree branch where part $i$ appears.

> [!question]- CAD6F6. Scrap-adjusted gross order quantity $Q_{\text{order},i}$ for net demand $Q_{\text{net},i}$ and scrap fraction $s_i$ ($0 \le s_i < 1$)
> $$Q_{\text{order},i} = \left\lceil \frac{Q_{\text{net},i}}{1 - s_i} \right\rceil$$ Always divide by the good yield fraction $(1 - s_i)$ and round up to whole discrete units.

> [!question]- CAD6F7. Total ECO Rework cost $C_{\text{rework}}$ vs. Scrap & Replace cost $C_{\text{scrap}}$ for $N_{\text{stock}}$ in-stock units
> $$C_{\text{rework}} = C_{\text{setup}} + N_{\text{stock}}\cdot c_{\text{rw}}, \qquad C_{\text{scrap}} = N_{\text{stock}}\cdot (c_{\text{new}} - c_{\text{salvage}})$$ where $c_{\text{rw}}$ includes both variable rework labor and inspection per unit.

> [!question]- CAD6F8. Break-even maximum allowable variable rework cost per unit $c_{\text{rw,max}}$ for ECO inventory disposition
> $$c_{\text{rw,max}} = (c_{\text{new}} - c_{\text{salvage}}) - \frac{C_{\text{setup}}}{N_{\text{stock}}}$$ Rework is economical whenever $c_{\text{rw}} < c_{\text{rw,max}}$.

> [!question]- CAD6F9. Six forbidden revision letters under ASME Y14.35 and total count of valid single-letter revisions
> Excluded: **`I, O, Q, S, X, Z`** (lookalikes for `1, 0, 0, 5, x, 2`), leaving **20 valid single-letter revisions** (`A` through `Y` minus those six, then `AA, AB, ...`).

> [!question]- CAD6F10. Standard ISO 216 sheet dimensions (A4 to A0) and maximum ISO 7200 title block width
> A4: $210 \times 297\text{ mm}$, A3: $420 \times 297\text{ mm}$, A2: $594 \times 420\text{ mm}$, A1: $841 \times 594\text{ mm}$, A0: $1189 \times 841\text{ mm}$ ($\sqrt{2}:1$ aspect ratio). ISO 7200 caps title block width at **$180\text{ mm}$**.


## Problems with fresh numbers

### CAD6P1

A stepped pump shaft has true overall length $L = 1160$ mm and maximum flange diameter $D_{\max} = 170$ mm. It is documented on an ISO sheet of width $W_{\text{sheet}} = 594$ mm with standard ISO filing margins ($20$ mm left, $10$ mm right). A $1:2$ ($S = 0.5$) broken Front View removes $L_{\text{rem}} = 320$ mm of uniform mid-span with a $8$ mm paper break gap, placed next to a projected Right End View with a $25$ mm inter-view gap. A retaining-ring groove measures $1.85$ mm wide by $1.30$ mm deep and is shown in Detail View A at $5:1$ scale.

> [!question]- Part 1. Find the broken Front View drawn length $L_{\text{drawn}}$ and the spare horizontal width $W_{\text{spare}}$ remaining inside the usable border (in mm).
> **Hint**
>
> $W_{\text{usable}} = W_{\text{sheet}} - 30$, $L_{\text{drawn}} = (L - L_{\text{rem}})S + g_{\text{break}}$, and $W_{\text{spare}} = W_{\text{usable}} - (L_{\text{drawn}} + g_{\text{view}} + D_{\max}S)$.
>
> **Work**
>
> $W_{\text{usable}} = 594 - 20 - 10 = 564.0\text{ mm}$. $L_{\text{drawn}} = (1160 - 320)(0.5) + 8 = 428.0\text{ mm}$. $D_{\text{drawn}} = 170(0.5) = 85.0\text{ mm}$. $W_{\text{total}} = 428.0 + 25 + 85.0 = 538.0\text{ mm}$, leaving $W_{\text{spare}} = 564.0 - 538.0 = 26.0\text{ mm}$.
>
> **Answer:** $L_drawn = 428.0$ mm; $W_spare = 26.00$ mm

> [!question]- Part 2. Find the drawn groove width $w_{\text{det}}$ and depth $d_{\text{det}}$ inside Detail View A (in mm).
> **Hint**
>
> Multiply true feature dimensions by the Detail View scale factor $5$.
>
> **Work**
>
> $w_{\text{det}} = (1.85)(5) = 9.25\text{ mm}$, $d_{\text{det}} = (1.30)(5) = 6.50\text{ mm}$.
>
> **Answer:** $w_det = 9.250$ mm; $d_det = 6.500$ mm

### CAD6P2

A pump assembly has two CAD configurations controlled by `$PRPSHEET` properties sharing a cast housing of solid volume $V = 3500\text{ cm}^3$. Configuration `-01` uses cast iron ($\rho_1 = 7200\text{ kg/m}^3$) and Configuration `-02` uses aluminum ($\rho_2 = 2700\text{ kg/m}^3$). Both share identical internals: shaft ($4.80$ kg), impeller ($2.25$ kg), $2$ bearings ($0.54$ kg each), mechanical seal ($0.45$ kg), and $8$ casing bolts ($0.055$ kg each).

> [!question]- Part 1. Compute the total title-block assembly mass for Configuration `-01` ($m_{\text{tot},1}$) and Configuration `-02` ($m_{\text{tot},2}$) in kg.
> **Hint**
>
> Convert $V$ to $\text{m}^3$ (divide $\text{cm}^3$ by $10^6$), compute $m_h = \rho V$ for each material, and add the shared internal mass $m_{\text{int}}$.
>
> **Work**
>
> $m_{h,1} = 7200(3500 \times 10^{-6}) = 25.200\text{ kg}$; $m_{h,2} = 2700(3500 \times 10^{-6}) = 9.450\text{ kg}$. Shared internals: $m_{\text{int}} = 4.80 + 2.25 + 2(0.54) + 0.45 + 8(0.055) = 9.020\text{ kg}$. Totals: $m_{\text{tot},1} = 34.220\text{ kg}$, $m_{\text{tot},2} = 18.470\text{ kg}$.
>
> **Answer:** $m_tot,1 = 34.220$ kg; $m_tot,2 = 18.470$ kg

> [!question]- Part 2. Find the mass reduction $\Delta m$ (kg) and percent reduction achieved by switching from `-01` to `-02`.
> **Hint**
>
> $\Delta m = m_{\text{tot},1} - m_{\text{tot},2}$ and $\%\text{ reduction} = (\Delta m / m_{\text{tot},1}) \times 100\%$.
>
> **Work**
>
> $\Delta m = 34.220 - 18.470 = 15.750\text{ kg}$; $\%\text{ reduction} = (15.750 / 34.220) \times 100\% = 46.03\%$.
>
> **Answer:** $dm = 15.750$ kg; $Reduction = 46.03$ %

### CAD6P3

A batch of $N = 35$ Pump Skids (`P-1000`) is scheduled. One skid's indented BOM contains: `1x` Baseplate (USD 85.00, $0\%$ scrap), `3x` Bearing Pedestal Subassemblies (each with `1x` Casting at USD 38.00 and $6\%$ scrap, `1x` Bearing at USD 14.50 and $0\%$ scrap, and `6x` `F-901` Screws), `1x` Coupling Guard Subassembly (with `1x` Guard Plate at USD 26.00 and $5\%$ scrap plus `4x` `F-901` Screws), and `6x` top-level `F-901` Screws. Each `F-901` screw costs USD 0.50 with $3\%$ scrap.

> [!question]- Part 1. Find the rolled-up `F-901` screw count per skid ($Q_{f,\text{unit}}$) and the net unit BOM cost per skid ($C_{\text{unit}}$ in USD).
> **Hint**
>
> Sum `F-901` across all 3 branches (multiplying by `3` pedestals), then sum all leaf part costs per skid.
>
> **Work**
>
> $Q_{f,\text{unit}} = (3)(6) + 1(4) + 6 = 28$ screws/skid. $C_{\text{unit}} = 85.00 + 3(38.00) + 3(14.50) + 26.00 + 28(0.50) = \text{USD } 282.50$.
>
> **Answer:** $Q_f,unit = 28.00$ screws/skid; $C_unit = 282.50$ USD

> [!question]- Part 2. For $N = 35$ skids, find the scrap-adjusted gross order quantities for Castings ($Q_{c,\text{ord}}$) and `F-901` Screws ($Q_{f,\text{ord}}$), plus the total scrap-adjusted batch cost ($C_{\text{ord}}$ in USD).
> **Hint**
>
> Use $Q_{\text{order}} = \lceil Q_{\text{net}} / (1 - s) \rceil$ for Castings, Guard Plates, and Screws, then sum all batch part costs.
>
> **Work**
>
> Castings: $Q_{c,\text{ord}} = \lceil 105 / (1 - 0.06) \rceil = 112$. Guard plates: $Q_{g,\text{ord}} = \lceil 35 / (1 - 0.05) \rceil = 37$. Screws: $Q_{f,\text{ord}} = \lceil 980 / (1 - 0.03) \rceil = 1011$. Total batch cost: $C_{\text{ord}} = 35(85.00) + 112(38.00) + 105(14.50) + 37(26.00) + 1011(0.50) = \text{USD } 10,221.00$.
>
> **Answer:** $Q_c,ord = 112.0$ castings; $Q_f,ord = 1,011$ screws; $C_ord = 10,221.00$ USD

### CAD6P4

In a PDM vault, a shared flange (`100240-Flange.sldprt`, version `v20`, plus its linked `.slddrw` drawing) appears in `Where Used` across two product branches. Branch 1 (adopting a new bolt circle diameter that breaks Fit) has $1$ affected subassembly(ies) feeding $12$ top-level machine(s). Branch 2 (staying on the legacy flange) has $4$ subassembly(ies) feeding $10$ top-level machine(s). Every part and assembly has its own controlled `.slddrw` drawing.

> [!question]- Part 1. Because Fit is broken, a new Part Number (model + drawing at `Rev A`) is issued for Branch 1. Find the number of affected parent assembly and drawing files revised ($F_{\text{par},B}$) and the total vault files created or revised ($F_{\text{tot},B}$).
> **Hint**
>
> Each affected parent subassembly and top-level machine has 2 files (`.sldasm` + `.slddrw`). Add 2 new files for the new Part Number.
>
> **Work**
>
> Affected parent assemblies $= 1 + 12$; each has a model and drawing, so $F_{\text{par},B} = 2(1 + 12) = 26$ files. Adding the $2$ new P/N files gives $F_{\text{tot},B} = 2 + 26 = 28$ files created/revised.
>
> **Answer:** $F_par,B = 26.00$ files; $F_tot,B = 28.00$ files

> [!question]- Part 2. Find how many legacy Branch 2 + original flange files remain safely untouched ($F_{\text{iso},B}$) and the total controlled files in the entire `Where Used` tree before the change ($F_{\text{all}}$).
> **Hint**
>
> Count 2 files (model + drawing) for the original flange and every assembly in Branch 2 for $F_{\text{iso},B}$, and across both branches for $F_{\text{all}}$.
>
> **Work**
>
> Untouched legacy files: $F_{\text{iso},B} = 2(1 + 4 + 10) = 30$ files. Total pre-change tree: $F_{\text{all}} = 2(1 + 1 + 12 + 4 + 10) = 56$ files.
>
> **Answer:** $F_iso,B = 30.00$ files; $F_all = 56.00$ files

### CAD6P5

An approved ECO affects $N_{\text{stock}} = 130$ machined pump housings in warehouse inventory. Each new replacement housing costs USD 130.00, and scrapped castings recover USD 18.00 each in foundry salvage value. Reworking the stock in-house requires a CNC fixture setup cost of USD 360.00, machining labor of USD 34.50/unit, and QA inspection of USD 5.00/unit.

> [!question]- Part 1. Compute the total Rework cost ($C_{\text{rework}}$) and the total Scrap & Replace cost ($C_{\text{scrap}}$) in USD.
> **Hint**
>
> $C_{\text{rework}} = C_{\text{setup}} + N_{\text{stock}}(c_{\text{mach}} + c_{\text{qa}})$ and $C_{\text{scrap}} = N_{\text{stock}}(c_{\text{new}} - c_{\text{salvage}})$.
>
> **Work**
>
> $c_{\text{rw}} = 34.50 + 5.00 = \text{USD } 39.50/\text{unit}$. $C_{\text{rework}} = 360.00 + 130(39.50) = \text{USD } 5,495.00$. $C_{\text{scrap}} = 130(130.00 - 18.00) = \text{USD } 14,560.00$.
>
> **Answer:** $C_rework = 5,495.00$ USD; $C_scrap = 14,560.00$ USD

> [!question]- Part 2. Find the total savings achieved by reworking ($\Delta C$, in USD) and the break-even maximum variable rework cost per unit ($c_{\text{rw,max}}$, in USD/unit).
> **Hint**
>
> $\Delta C = C_{\text{scrap}} - C_{\text{rework}}$ and $c_{\text{rw,max}} = (c_{\text{new}} - c_{\text{salvage}}) - C_{\text{setup}}/N_{\text{stock}}$.
>
> **Work**
>
> $\Delta C = 14,560.00 - 5,495.00 = \text{USD } 9,065.00$. $c_{\text{rw,max}} = (130.00 - 18.00) - (360.00/130) = \text{USD } 109.23/\text{unit}$.
>
> **Answer:** $Savings = 9,065.00$ USD; $c_rw,max = 109.23$ USD/unit

### CAD6P6

A gear pump assembly is ready for `Rev A` release in PDM. Its BOM contains: $1$ Top-Level Assembly, $4$ multi-sheet welded subassembly(ies) fabricated from a total of $5$ laser-cut steel plates (all plates are detailed on continuation sheets of their weldment drawing(s)), $3$ custom CNC-machined parts (each with its own detail drawing), and $8$ COTS hardware lines (purchased by catalog number with no in-house drawings). PDM release rules auto-generate: $1$ `PDF/A` per controlled native drawing, $1$ `STEP AP242` per custom CNC part plus $1$ for the top-level assembly, $1$ `DXF 1:1` per laser-cut plate, and $1$ top-level `CSV` EBOM.

> [!question]- Part 1. Count the total number of controlled native CAD drawings ($N_{\text{drawings}}$) and the total number of auto-generated neutral release files ($N_{\text{neutral}}$).
> **Hint**
>
> COTS items have 0 native drawings and 0 STEP/DXF files. Sum `PDF/A` + `STEP AP242` + `DXF 1:1` + `CSV` EBOM.
>
> **Work**
>
> Controlled native drawings: $N_{\text{drawings}} = 1 + 4 + 3 = 8$. Neutral files: `PDF/A` $= 8$, `STEP AP242` $= 3 + 1 = 4$, `DXF 1:1` $= 5$, `CSV` EBOM $= 1$. Total $N_{\text{neutral}} = 8 + 4 + 5 + 1 = 18$.
>
> **Answer:** $N_drawings = 8.000$ drawings; $N_neutral = 18.00$ files


## Terms

> [!question]- CAD6T1. Drawing Template (`.drwdot` / `.dwt`) vs. Sheet Format (`.slddrt`)
> A **Drawing Template** stores document properties (standard, units, precision, fonts, projection angle) read once at file creation; a **Sheet Format** stores paper graphics (border, zones, title block, linked notes) and can be swapped at any time.

> [!question]- CAD6T2. Driving Dimensions (Model Items) vs. Driven Dimensions (Reference)
> **Driving dimensions** are imported from 3D sketches/features and modify the 3D solid when edited on the drawing; **driven dimensions** follow the 3D geometry associatively without altering the model.

> [!question]- CAD6T3. File-level (`$PRP`) vs. Configuration-specific (`$PRPSHEET`) custom properties
> `$PRP` properties apply to the entire file (`DrawnBy`, `Project`), whereas `$PRPSHEET` properties are bound to a specific model configuration (`PartNo`, `Material`, `Finish`, `Mass`) so switching variants updates the title block and BOM automatically.

> [!question]- CAD6T4. Interface Control Drawing (ICD) vs. Altered Item Drawing vs. Source Control Drawing (SCD) under ASME Y14.24
> **ICD** defines only physical/fluid/electrical mating boundaries between subsystems; **Altered Item** documents in-house modification to a COTS part; **SCD** sets performance and qualification specs restricted to approved vendors.

> [!question]- CAD6T5. Continuation Title Block and Coordinate Hole Table
> A **Continuation Title Block** on Sheets 2 to $N$ carries only Drawing Number, Revision, Sheet Number, Scale, and Size to prevent conflicting tolerance blocks. A **Coordinate Hole Table** (`TAG | X | Y | SIZE`) references a `(0, 0)` datum for CNC machining.

> [!question]- CAD6T6. `AR` (As Required) and `REF` (Reference) parts list quantity codes (ASME Y14.34 / ISO 7573)
> `AR` marks bulk consumables without a discrete piece count (threadlocker, grease, paint, weld wire); `REF` marks components shown only for spatial or mating context that must not be purchased by the BOM.

> [!question]- CAD6T7. Phantom Subassembly (`Promote`) vs. `Hide` in CAD BOM display
> **Promote (Phantom)** dissolves a CAD-convenience subassembly row and pushes its child parts up into the parent BOM; **Hide** lists only the subassembly row and conceals internal parts (used for purchased sealed modules).

> [!question]- CAD6T8. EBOM vs. MBOM vs. SBOM
> **EBOM** (CAD/PDM) groups parts by product function; **MBOM** (ERP) regroups by build sequence/work centers and adds raw stock, consumables (`AR`), and scrap; **SBOM** groups field-replaceable wear kits and service intervals.

> [!question]- CAD6T9. Three-tier PDM vault architecture
> 1. **SQL Metadata Database** (properties, `Contains`/`Where Used` links, locks, revisions); 2. **Archive Server** (immutable compressed binary versions); 3. **Local Workstation Cache** (working copy for fast CAD graphics).

> [!question]- CAD6T10. `Contains` vs. `Where Used` and `Copy Tree` in PDM
> `Contains` lists all downward child components inside a file; `Where Used` lists all upward parent assemblies and drawings referencing a part; `Copy Tree` clones an assembly hierarchy with new filenames and re-pointed references.

> [!question]- CAD6T11. Version (`v1, v2...`) vs. Revision (`Rev A, B...`)
> A **Version** is an internal save-history counter incremented on every Check-In during active design; a **Revision** is an approved, immutable release milestone stamped when a document enters the `Released` state.

> [!question]- CAD6T12. ECR vs. ECO vs. ECN
> **ECR** (Engineering Change Request) proposes a change for CCB review; **ECO** (Engineering Change Order) is the approved execution directive with effectivity and stock disposition; **ECN** (Engineering Change Notice) broadcasts the completed release.


## Theory check

> [!question]- CAD6C1. Why does separating the Drawing Template from the Sheet Format prevent drafting errors during layout changes?
> It allows a drafter to swap paper sizes (for example, ISO A3 to A2) or reload an updated company title block without resetting drafting standards, unit precision, arrow styles, or projection angle stored in the template.

> [!question]- CAD6C2. How does an Alternate Position View represent motion states, and what happens to the dimension text on a Broken View?
> An **Alternate Position View** overlays the second motion state in **phantom lines** (long dash, two short dashes) to show stroke envelope. On a **Broken View**, the associative CAD dimension always shows the true full-scale 3D length, never the shortened paper length.

> [!question]- CAD6C3. Why should a drafter never manually override a quantity cell in a CAD BOM table?
> Manual overrides break parametric associativity. If extra fasteners or parts are later added to the 3D assembly, the overridden BOM cell stays frozen at the old count, causing purchasing shortages and shop-floor line stoppages.

> [!question]- CAD6C4. Why is non-intelligent (sequential) part numbering preferred over intelligent (significant) numbering in modern PLM/ERP systems?
> Intelligent numbers encode attributes (material, size, category) in the digits and become misleading or run out of digits when designs evolve; sequential numbers stay stable forever while searchable PDM metadata stores all attributes.

> [!question]- CAD6C5. What happens if an engineer renames a CAD part in Windows File Explorer instead of inside the PDM vault?
> Renaming in Windows bypasses the PDM SQL database, breaking external references so every parent assembly and drawing pointing to the old filename opens with missing-file errors and blank views.

> [!question]- CAD6C6. State the Form-Fit-Function (FFF) decision rule for issuing a revision bump vs. a new part number.
> If the modified part is **two-way interchangeable** with the old part across Form (envelope/mass), Fit (mating geometry), and Function (performance/safety), keep the Part Number and bump the Revision. If any of the three is broken, assign a **new Part Number at Rev A** so incompatible parts never mix in the same warehouse bin.

> [!question]- CAD6C7. A drawing is at `Rev N` under ASME Y14.35 and undergoes an FFF-preserving ECO. What is the next legal revision letter, and why?
> **`Rev P`**, because ASME Y14.35 strictly excludes `O` (along with `I, Q, S, X, Z`) to prevent shop-floor misreading of `O` as zero (`0`).

> [!question]- CAD6C8. Why do automated PDM release pipelines stamp `UNCONTROLLED WHEN PRINTED` on `PDF/A` prints and strip borders/dimensions from `DXF 1:1` flat patterns?
> The `PDF/A` footer warns machinists to verify the live PDM revision so outdated paper prints are not built; stripping borders and text from `DXF 1:1` flat patterns prevents laser or waterjet nesting software from cutting title blocks as part geometry.
