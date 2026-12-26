---
type: reviewer
area: "Machine Design, Materials and Shop Practice"
subject: Computer-Aided Drafting
topic: "Specialized CAD & GD&T"
drill: cad-production-drawing-generation-bill
board-subject: MD
tags:
  - computer-aided-drafting
  - production-drawings
  - bill-of-materials
  - pdm
  - revision-control
  - reviewer
---

# Production Drawing Generation, Bill of Materials (BOM), and PDM Revision Control - Reviewer

> [!abstract] What this lesson asks for
> - Separate drawing templates from sheet formats, driving from driven dimensions, and specialized associative views.
> - Size ISO sheets with broken and enlarged detail views while keeping true full-scale dimensions.
> - Link `$PRP` and `$PRPSHEET` custom properties, apply ISO 7200/ASME Y14.100/Y14.24 rules, and calculate configuration mass.
> - Explode multi-level BOMs with shared-part rollups, phantom subassemblies, and scrap-adjusted orders.
> - Apply 3-tier PDM vault locking, `Where Used` impact analysis, Version vs. Revision, and the Form-Fit-Function (FFF) test.
> - Sequence ASME Y14.35 revisions, compare ECO rework vs. scrap economics, and audit neutral release packages.

Full treatment, derivations and every worked step: [[Production Drawing Generation, Bill of Materials (BOM), and PDM Revision Control]].

## 1. Terms

- **Drawing Template (`.drwdot` / `.dwt`):** Document properties (standard, units, precision, fonts, projection angle), read once at file creation.
- **Sheet Format (`.slddrt`):** Paper graphics (border, zones, title block, linked notes); swappable at any time.
- **Parent-Child View Tree:** The base view is the parent; projected, section, auxiliary, and detail views inherit alignment, scale, and configuration.
- **Specialized Views:** **Broken** removes a uniform mid-span while keeping true length; **Detail** enlarges a small feature with an explicit scale; **Crop** trims a view inside a closed sketch; **Alternate Position** overlays motion states using phantom lines.
- **Driving vs. Driven Dimensions:** Driving dimensions (Model Items) edit the 3D solid. Driven (reference) dimensions follow the model without altering it.
- **Custom Properties:** `$PRP` is file-level (`DrawnBy`, `Project`); `$PRPSHEET` is configuration-specific (`PartNo`, `Material`, `Finish`, `Mass`).
- **ASME Y14.24 Drawing Types:** **Detail** (one fabricated part), **Assembly** (joined parts and parts list), **ICD** (mating boundary only), **Altered Item** (modified COTS part), **SCD** (approved-vendor performance spec), **Tabular** (family table of dash-numbered parts).
- **Continuation Title Block:** Reduced block on Sheets 2 to $N$ showing drawing number, revision, sheet count, scale, and size.
- **Coordinate Hole Table:** `TAG | X | Y | SIZE/CALLOUT` table from a `(0, 0)` datum for CNC reference.
- **Parts List Codes (ASME Y14.34 / ISO 7573):** `AR` (As Required) for bulk consumables; `REF` (Reference) for context items excluded from purchasing.
- **Subassembly BOM Display:** **Show** (parent plus children), **Hide** (purchased sealed module only), **Promote/Phantom** (dissolves subassembly and moves children to parent BOM).
- **BOM Views:** **EBOM** (CAD, by function), **MBOM** (ERP, by build sequence with raw stock, consumables, and scrap), **SBOM** (service wear kits).
- **Part Numbering:** **Intelligent** (encodes attributes, breaks on change), **semi-intelligent** (prefix + sequence), **non-intelligent** (sequential ID; attributes in PDM metadata).
- **3-Tier PDM Vault:** **SQL Database** (metadata, links, locks), **Archive Server** (immutable binary versions), **Local Cache** (working copy).
- **Check-Out / Check-In:** Check-Out locks write access to one user; Check-In uploads changes, increments Version, and unlocks. Undo discards edits; Get Latest updates cache.
- **`Contains` / `Where Used`:** Downward child list vs. upward parent/drawing impact list.
- **Version vs. Revision:** **Version** (`v1, v2...`) is an internal Check-In save counter; **Revision** (`Rev A, B...`) is an approved `Released` milestone.
- **Form-Fit-Function (FFF):** Two-way interchangeability test. Form (envelope, mass), Fit (mating geometry), Function (performance, safety). Preserved: same P/N, bump revision. Broken: new P/N at `Rev A`.
- **PDM Lifecycle:** `In Work` (`PRELIMINARY` watermark), `Under Review` (checker lock), `Released` (immutable, revision stamped), `Obsolete` (retired, archived).
- **ECR / ECO / ECN:** Request (proposal for CCB), Order (approved execution, effectivity, disposition: `Use-As-Is`, `Rework`, `Scrap`), Notice (release broadcast).
- **Neutral Release Files:** `PDF/A` (`UNCONTROLLED WHEN PRINTED`), `STEP AP242` (3D solids with PMI), `DXF 1:1` (flat patterns, bend lines separated, no borders), `CSV/XML` BOM.

![[cadpdm-01-associative-drawing-views-and-template.webp|420]]
*Drawing Template vs. Sheet Format separation and ISO A3 broken/detail layout. Figure 1.*

![[cadpdm-02-custom-properties-and-multisheet-package.webp|420]]
*Custom property linking (`$PRP`, `$PRPSHEET`) and multi-sheet package. Figure 2.*

![[cadpdm-04-pdm-vault-checkin-checkout-architecture.webp|420]]
*Three-tier PDM vault architecture and `Where Used` tree. Figure 4.*

## 2. Formulas

**Sheet sizing & broken view (ISO 216 / ISO 5457):** Margins $m_{\text{left}}=20\text{ mm}$, others $10\text{ mm}$. A3 is $420\times297\text{ mm}$. $$W_{\text{usable}}=W_{\text{sheet}}-m_{\text{left}}-m_{\text{right}},\qquad H_{\text{usable}}=H_{\text{sheet}}-m_{\text{top}}-m_{\text{bottom}}$$ $$L_{\text{drawn}}=(L-L_{\text{rem}})\cdot S+g_{\text{break}}$$ where $L$ is true length, $L_{\text{rem}}$ is removed mid-span, $S$ is scale factor ($1:2\to 0.5$, $2:1\to 2.0$), $g_{\text{break}}$ is paper gap (mm). Dimension text stays $L$.

**Title blocks & mass:** ISO 7200 max width $180\text{ mm}$ (first-angle default); ASME Y14.100 typical $159\text{ mm}$ (third-angle default). Configuration mass: $m=\rho\cdot V$.

**BOM explosion & scrap-adjusted order:** $$Q_{\text{unit},i}=\sum_k(\text{Parent Mult}_k\times q_{i,k}),\qquad Q_{\text{net},i}=N\cdot Q_{\text{unit},i},\qquad Q_{\text{order},i}=\left\lceil\frac{Q_{\text{net},i}}{1-s_i}\right\rceil$$ where $N$ is batch size and $s_i$ is fractional scrap ($0\le s_i<1$).

![[cadpdm-03-multilevel-bom-ebom-mbom-tree.webp|420]]
*Multi-level BOM explosion, shared-part rollup, and EBOM-to-MBOM view. Figure 3.*

**ASME Y14.35 revisions:** Exclude `I, O, Q, S, X, Z` (`1, 0, 0, 5, ×, 2`), leaving 20 letters: `A..H, J..N, P, R, T..W, Y` (then `AA, AB...`).

**ECO rework vs. scrap break-even:** $$C_{\text{rework}}=C_{\text{setup}}+N_{\text{stock}}\cdot c_{\text{rw}},\qquad C_{\text{scrap}}=N_{\text{stock}}\cdot(c_{\text{new}}-c_{\text{salvage}})$$ $$c_{\text{rw,max}}=(c_{\text{new}}-c_{\text{salvage}})-\frac{C_{\text{setup}}}{N_{\text{stock}}}$$

![[cadpdm-05-pdm-lifecycle-and-eco-workflow.webp|420]]
*Four-state PDM lifecycle and FFF gate inside ECR-ECO-ECN loop. Figure 5.*

![[cadpdm-06-release-package-and-audit-pipeline.webp|420]]
*Five-point pre-release audit and automated neutral deliverables. Figure 6.*

## 3. Worked answers

**1. ISO A3 broken view and detail scale.** A3 ($420\times297\text{ mm}$), margins $(20,10,10,10\text{ mm})$, TB $180\times55\text{ mm}$, $L=840\text{ mm}$, $D_{\max}=160\text{ mm}$, $L_{\text{rem}}=340\text{ mm}$, $g_{\text{break}}=10\text{ mm}$, $g_{\text{view}}=30\text{ mm}$, groove $2.15\times1.80\text{ mm}$.

- $W_{\text{usable}}=420-20-10=390\text{ mm}$; $H_{\text{usable}}=297-10-10=277\text{ mm}$; clear above TB $=222\text{ mm}$.
- Unbroken $1:2$: $840(0.5)=420\text{ mm}>390\text{ mm}$ (fails by $30\text{ mm}$).
- Broken $1:2$: $L_{\text{drawn}}=(840-340)(0.5)+10=260\text{ mm}$; end view $D_{\text{drawn}}=160(0.5)=80\text{ mm}$.
- Total width $=260+30+80=\boxed{370\text{ mm}\le 390\text{ mm}}$ ($20\text{ mm}$ spare).
- Detail A ($2:1$): $\boxed{4.30\text{ mm}\times3.60\text{ mm}}$.

**2. Configuration mass rollup.** $V_h=3.25\times10^{-3}\text{ m}^3$; `-01` CI $\rho=7200\text{ kg/m}^3$; `-02` Al $\rho=2700\text{ kg/m}^3$; internals $=4.80+2.65+2(0.42)+0.35+8(0.045)=9.000\text{ kg}$.

- $m_{\text{total},-01}=7200(3.25\times10^{-3})+9.000=23.400+9.000=\boxed{32.400\text{ kg}}$.
- $m_{\text{total},-02}=2700(3.25\times10^{-3})+9.000=8.775+9.000=\boxed{17.775\text{ kg}}$.
- Savings: $\Delta m=\boxed{14.625\text{ kg}}$; $(14.625/32.400)\times100\%=\boxed{45.14\%}$.

**3. Multi-level BOM explosion ($N=25$ skids).** Per skid: `1 W-101` ($18.5\text{ kg}$, \$95, $s=0$), `2 S-200` (`1 C-201` $4.2\text{ kg}$, \$38, $s=0.05$; `1 B-202` $0.36\text{ kg}$, \$14.50, $s=0$; `4 F-901` $0.045\text{ kg}$, \$0.40, $s=0.02$), `1 S-300` (`1 G-301` $2.1\text{ kg}$, \$22, $s=0.04$; `6 F-901`), plus `4 F-901` at Level 1.

- `F-901`/skid $=2(4)+1(6)+4=\boxed{18\text{ screws/skid}}$.
- $m_{\text{skid}}=18.500+8.400+0.720+2.100+0.810=\boxed{30.530\text{ kg}}$.
- $C_{\text{skid}}=95.00+76.00+29.00+22.00+7.20=\boxed{\text{\$}229.20}$.
- Gross orders: `W-101` $=25$ (\$2,375); `C-201` $=\lceil 50/0.95\rceil=53$ (\$2,014); `B-202` $=50$ (\$725); `G-301` $=\lceil 25/0.96\rceil=27$ (\$594); `F-901` $=\lceil 450/0.98\rceil=460$ (\$184).
- Net $=25(\text{\$}229.20)=\text{\$}5{,}730.00$; gross $=\boxed{\text{\$}5{,}892.00}$ (+\$162.00).

**4. PDM `Where Used` impact.** `100240-Flange` (`Rev C`) feeds `200100-PumpHead` (`300100-Skid-A`, `300200-Skid-B`) and `200150-FilterUnit` (`300300-Skid-C`), each with a linked `.slddrw`.

- Case A (fillet $R2\to R3$, FFF kept): revise `100240` model + drawing (`Rev C` $\to$ `Rev D`) $=\boxed{2\text{ files}}$.
- Case B (BCD $120\to 130\text{ mm}$, Fit broken): create `100512 Rev A` model + drawing ($\boxed{2\text{ new}}$); revise `200100`, `300100`, `300200` + 3 drawings ($\boxed{6\text{ parent files}}$); `200150` and `300300` stay unchanged.

**5. ASME Y14.35 & ECO disposition.** `Rev H`; $N_{\text{stock}}=80$, $c_{\text{new}}=\text{\$}140$, $c_{\text{salvage}}=\text{\$}12$, $C_{\text{setup}}=\text{\$}480$, $c_{\text{rw}}=18.50+4.00=\text{\$}22.50/\text{unit}$.

- Next three valid letters after `H` (skip `I`): $\boxed{\text{J, K, L}}$.
- $C_{\text{rework}}=480+80(22.50)=\boxed{\text{\$}2{,}280.00}$ (\$28.50/unit).
- $C_{\text{scrap}}=80(140-12)=\boxed{\text{\$}10{,}240.00}$ (\$128.00/unit); rework saves \$7,960.00.
- $c_{\text{rw,max}}=(140-12)-480/80=\boxed{\text{\$}122.00/\text{unit}}$.

**6. Release package audit.** 1 top assembly, 1 multi-sheet weldment (3 laser-cut plates on continuation sheets), 4 custom CNC parts, 2 COTS lines.

- Native drawings $=1+1+4+0=\boxed{6\text{ drawings}}$.
- Neutral files $=6\text{ PDF/A}+5\text{ STEP AP242}+3\text{ DXF 1:1}+1\text{ CSV BOM}=\boxed{15\text{ files}}$.

## 4. Traps

- **Static title-block text:** Link material and mass to `$PRPSHEET`, never static text.
- **Shortened broken-view dimensions:** Use associative model dimensions so the print shows $L$, not paper length.
- **Scrap formula:** Divide by $(1-s)$ and round up; never multiply by $(1+s)$.
- **Manual BOM overrides:** Fix 3D instance counts; use `AR` for consumables.
- **Shared parts and linked drawings:** Sum shared fasteners across all branches; count both model and `.slddrw` in `Where Used` totals.
- **Renaming outside PDM:** Windows File Explorer breaks SQL links; rename and run `Copy Tree` inside PDM.
- **Revising non-interchangeable parts:** Broken FFF requires a new part number at `Rev A`, never a revision bump.
- **Illegal ASME Y14.35 letters:** Skip `I, O, Q, S, X, Z`.
- **Salvage value:** Subtract $c_{\text{salvage}}$ from $c_{\text{new}}$ in scrap cost.
- **DXF from drawing sheet:** Export `DXF 1:1` from the flat pattern so laser cutters ignore borders.
