---
type: drill-set
generated: drill_to_md
drill: edraw-dimensioning-conventions-welding
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Engineering Drawing
semester: 1st Year - 2nd Semester
topic: "Dimensioning Conventions, Welding-Fastener Symbols, and Assembly Working Drawings"
companion: "[[Dimensioning Conventions, Welding-Fastener Symbols, and Assembly Working Drawings - Reviewer]]"
tags:
  - drill
---
# Dimensioning Conventions, Welding-Fastener Symbols, and Assembly Working Drawings - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Dimensioning Conventions, Welding-Fastener Symbols, and Assembly Working Drawings - Reviewer]].

## Formulas from memory

> [!question]- DCW1F1. Conical taper ratio $C$ and included cone angle $\alpha$ from large diameter $D$, small diameter $d$, and axial length $L$
> $$C = \frac{D - d}{L}, \qquad \tan\left(\frac{\alpha}{2}\right) = \frac{D - d}{2L} = \frac{C}{2} \implies \alpha = 2\arctan\left(\frac{C}{2}\right)$$ with $D, d, L$ in consistent length units (mm or in.).

> [!question]- DCW1F2. Slope $S$ of a flat inclined wedge or gib from end heights $H, h$ and axial length $L$
> $$S = \frac{H - h}{L}$$ denoted on drawings by the right-triangle slope symbol.

> [!question]- DCW1F3. Worst-case (arithmetic) tolerance stack-up $T_{\text{WC}}$ for $n$ bilateral half-tolerances $t_i$
> $$T_{\text{WC}} = \sum_{i=1}^{n} |t_i|$$ guarantees 100% interchangeability when every part simultaneously hits its worst limit.

> [!question]- DCW1F4. Statistical Root-Sum-Square (RSS) tolerance stack-up $T_{\text{RSS}}$ for $n$ independent bilateral half-tolerances $t_i$
> $$T_{\text{RSS}} = \sqrt{\sum_{i=1}^{n} t_i^2}$$ assuming independent, centered normal part distributions (typically $\pm 3\sigma$).

> [!question]- DCW1F5. GD&T Virtual Condition ($VC$) at MMC for an internal feature (hole) and an external feature (pin or shaft)
> $$VC_{\text{hole}} = \text{MMC}_{\text{hole}} - t_{\text{FCF}}, \qquad VC_{\text{pin}} = \text{MMC}_{\text{pin}} + t_{\text{FCF}}$$ where $\text{MMC}_{\text{hole}} = d_{\min}$ and $\text{MMC}_{\text{pin}} = d_{\max}$.

> [!question]- DCW1F6. GD&T MMC bonus tolerance $t_{\text{bonus}}$ and total allowable positional tolerance zone $t_{\text{total}}$
> $$t_{\text{bonus}} = |\text{Actual Size} - \text{MMC}|, \qquad t_{\text{total}} = t_{\text{FCF}} + t_{\text{bonus}}$$ applies only when the `(M)` modifier is specified in the Feature Control Frame.

> [!question]- DCW1F7. Actual cylindrical positional error diameter $D_{\text{actual, pos}}$ from measured coordinate offsets $\Delta x$ and $\Delta y$
> $$D_{\text{actual, pos}} = 2\sqrt{\Delta x^2 + \Delta y^2}$$ Passes inspection when $D_{\text{actual, pos}} \le t_{\text{total}}$.

> [!question]- DCW1F8. Metric tap-drill approximation $D_{\text{tap}}$, minimum thread engagement $L_e$ (steel, cast iron, aluminum), and $118^\circ$ drill-point cone height $h_{\text{cone}}$
> $$D_{\text{tap}} \approx d - P, \qquad h_{\text{cone}} = \frac{D_{\text{tap}}/2}{\tan(59^\circ)} \approx 0.300\,D_{\text{tap}}$$ Minimum engagement $L_e \ge 1.0D$ (steel), $1.5D$ (cast iron or bronze), $2.0D$ (aluminum), with $3P$ to $5P$ runout added for cylindrical drill depth.

> [!question]- DCW1F9. Standard drafting proportions for a hexagonal bolt and nut in terms of nominal diameter $D$: width across flats $W$, head height $H$, and nut height $T$
> $$W = 1.5D, \qquad H = \frac{2}{3}D, \qquad T = \frac{7}{8}D$$ (width across corners $\approx 1.732\,W$; draw 3 visible faces in the main view).

> [!question]- DCW1F10. Theoretical throat thickness $t$ of an equal-leg $45^\circ$ fillet weld with leg size $s$
> $$t = s\cos(45^\circ) = 0.7071\,s$$ where $s$ is the AWS leg size (ISO `z`) and $t$ is the ISO throat size (`a`).

> [!question]- DCW1F11. Intermittent fillet weld clear gap $e$, starting-side segment count $n_1$, and staggered opposite-side segment count $n_2$
> $$e = P - L, \qquad n_1 = \left\lfloor \frac{L_{\text{joint}} - L}{P} \right\rfloor + 1, \qquad n_2 = \left\lfloor \frac{L_{\text{joint}} - P/2 - L}{P} \right\rfloor + 1$$ with allowable shear load $F_{\text{allow}} = \tau_{\text{allow}}\, t\, (n_1 + n_2) L$.

> [!question]- DCW1F12. Arithmetic average surface roughness $R_a$ (integral and discrete forms) and unit conversion between $\mu\text{m}$ and $\mu\text{in}$
> $$R_a = \frac{1}{L}\int_0^L |y(x)|\,dx \approx \frac{1}{N}\sum_{i=1}^{N} |y_i|$$ with $1\ \mu\text{m} = 39.37\ \mu\text{in}$ (or $R_{a,\text{in}} = R_a / 0.0254$).


## Problems with fresh numbers

### DCW1P1

A lathe spindle nose tapers uniformly from a large diameter $D = 48.0\text{ mm}$ to a small diameter $d = 30.0\text{ mm}$ over an axial taper length $L = 120.0\text{ mm}$.

> [!question]- Part 1. Compute the conical taper ratio $C$ (as a decimal) and the included cone angle $\alpha$ in degrees.
> **Hint**
>
> $C = (D - d)/L$ and $\alpha = 2\arctan(C/2)$.
>
> **Work**
>
> $C = (48.0 - 30.0) / 120.0 = 0.1500$. Half-angle $= \arctan(0.1500/2) = 4.289^\circ$, so $\alpha = 2(4.289^\circ) = 8.58^\circ$.
>
> **Answer:** $C = 0.1500$; $alpha = 8.578$ deg

### DCW1P2

Inside a cast-iron housing cavity of length $L_h = 80.00 \pm 0.14\text{ mm}$, two identical bearings ($L_1 = L_3 = 24.00 \pm 0.05\text{ mm}$) and a central spacer ($L_2 = 31.40 \pm 0.10\text{ mm}$) sit in series.

> [!question]- Part 1. Find the nominal axial gap $G_{\text{nom}}$, the Worst-Case bilateral tolerance $T_{\text{WC}}$, and the minimum Worst-Case gap $G_{\min,\text{WC}}$ in mm.
> **Hint**
>
> $G_{\text{nom}} = L_h - (L_1 + L_2 + L_3)$, $T_{\text{WC}} = t_h + t_1 + t_2 + t_3$, and $G_{\min,\text{WC}} = G_{\text{nom}} - T_{\text{WC}}$.
>
> **Work**
>
> $G_{\text{nom}} = 80.00 - (2 \times 24.00 + 31.40) = 0.60\text{ mm}$; $T_{\text{WC}} = 0.14 + 0.05 + 0.10 + 0.05 = 0.34\text{ mm}$; $G_{\min,\text{WC}} = 0.60 - 0.34 = 0.26\text{ mm}$.
>
> **Answer:** $G_nom = 0.6000$ mm; $T_WC = 0.3400$ mm; $G_min,WC = 0.2600$ mm

> [!question]- Part 2. Find the statistical Root-Sum-Square (RSS) bilateral tolerance $T_{\text{RSS}}$ in mm.
> **Hint**
>
> $T_{\text{RSS}} = \sqrt{t_h^2 + t_1^2 + t_2^2 + t_3^2}$.
>
> **Work**
>
> $T_{\text{RSS}} = \sqrt{0.14^2 + 0.05^2 + 0.10^2 + 0.05^2} = 0.186\text{ mm}$.
>
> **Answer:** $T_RSS = 0.1860$ mm

### DCW1P3

A pump mounting flange specifies clearance holes as $\varnothing 18.20 +0.15 / -0.10\text{ mm}$ with a Feature Control Frame calling for Position $\varnothing 0.30$ `(M)` relative to datums `A | B | C`. During CMM inspection, Hole #1 measures an actual diameter of $18.22\text{ mm}$ with center offsets $\Delta x = +0.20\text{ mm}$ and $\Delta y = -0.10\text{ mm}$ from basic true position.

> [!question]- Part 1. Determine the hole's MMC and Virtual Condition $VC$ in mm.
> **Hint**
>
> For an internal hole, $\text{MMC} = d_{\min}$ and $VC = \text{MMC} - t_{\text{FCF}}$.
>
> **Work**
>
> $\text{MMC} = 18.20 - 0.10 = 18.10\text{ mm}$; $VC = 18.10 - 0.30 = 17.80\text{ mm}$.
>
> **Answer:** $MMC = 18.10$ mm; $VC = 17.80$ mm

> [!question]- Part 2. Compute the total allowable positional tolerance diameter $t_{\text{total}}$ and the actual measured positional error diameter $D_{\text{pos}}$ in mm.
> **Hint**
>
> $t_{\text{total}} = t_{\text{FCF}} + (d_{\text{act}} - \text{MMC})$ and $D_{\text{pos}} = 2\sqrt{\Delta x^2 + \Delta y^2}$.
>
> **Work**
>
> Bonus $= 18.22 - 18.10 = 0.12\text{ mm}$, so $t_{\text{total}} = 0.30 + 0.12 = 0.42\text{ mm}$. Actual error $D_{\text{pos}} = 2\sqrt{0.20^2 + 0.10^2} = 0.447\text{ mm}$.
>
> **Answer:** $t_total = 0.4200$ mm; $D_pos = 0.4472$ mm

### DCW1P4

A steel flange is fastened to a cast-iron pump casing using an `M24 x 3.00 - 6H/6g` hex cap screw in a blind tapped hole. Use minimum cast-iron thread engagement $L_e = 1.5D$ and a cylindrical runout allowance of $3P$.

> [!question]- Part 1. Find the approximate tap-drill diameter $D_{\text{tap}}$, the required cylindrical tap-drill depth $L_{\text{drill}}$, and the $118^\circ$ drill-point cone height $h_{\text{cone}}$ in mm.
> **Hint**
>
> $D_{\text{tap}} \approx d - P$, $L_{\text{drill}} = 1.5d + kP$, and $h_{\text{cone}} = (D_{\text{tap}}/2)/\tan(59^\circ)$.
>
> **Work**
>
> $D_{\text{tap}} = 24 - 3.00 = 21.00\text{ mm}$; $L_e = 1.5(24) = 36.0\text{ mm}$; $L_{\text{drill}} = 36.0 + 3(3.00) = 45.00\text{ mm}$; $h_{\text{cone}} = (21.00/2)/\tan(59^\circ) = 6.31\text{ mm}$.
>
> **Answer:** $D_tap = 21.00$ mm; $L_drill = 45.00$ mm; $h_cone = 6.309$ mm

> [!question]- Part 2. Compute the standard drafting hex bolt head height $H$ and hex nut height $T$ in mm.
> **Hint**
>
> $H = \frac{2}{3}D$ and $T = \frac{7}{8}D$.
>
> **Work**
>
> $H = \frac{2}{3}(24) = 16.00\text{ mm}$; $T = \frac{7}{8}(24) = 21.00\text{ mm}$.
>
> **Answer:** $H = 16.00$ mm; $T = 21.00$ mm

### DCW1P5

A $1320\text{ mm}$ long T-joint carries an AWS A2.4 staggered intermittent fillet weld symbol on both sides of the reference line, with leg size `6` on the left, `60-180` on the right, and allowable fillet shear stress $\tau_{\text{allow}} = 130\text{ MPa}$.

> [!question]- Part 1. Compute the effective throat thickness $t$, the clear unwelded gap $e$ between consecutive beads on the same side, and the combined effective weld length $L_{\text{total}}$ across both sides (in mm).
> **Hint**
>
> $t = 0.7071s$, $e = P - L$, arrow side $n_1 = \lfloor(L_{\text{joint}} - L)/P\rfloor + 1$, staggered other side $n_2 = \lfloor(L_{\text{joint}} - P/2 - L)/P\rfloor + 1$.
>
> **Work**
>
> $t = 0.7071(6) = 4.243\text{ mm}$; $e = 180 - 60 = 120\text{ mm}$; $n_1 = (1320 - 60)/180 + 1 = 8$, $n_2 = 7$; $L_{\text{total}} = (8 + 7)(60) = 900\text{ mm}$.
>
> **Answer:** $t = 4.243$ mm; $e = 120.0$ mm; $L_total = 900.0$ mm

> [!question]- Part 2. Find the joint's allowable shear load $F_{\text{allow}}$ in kN.
> **Hint**
>
> $F_{\text{allow}} = \tau_{\text{allow}} t L_{\text{total}} / 1000$.
>
> **Work**
>
> $F_{\text{allow}} = (130\text{ N/mm}^2)(4.243\text{ mm})(900\text{ mm}) / 1000 = 496.4\text{ kN}$.
>
> **Answer:** $F_allow = 496.4$ kN

### DCW1P6

A stylus profilometer records 6 equally spaced vertical deviations from the centerline mean across a $0.8\text{ mm}$ cutoff length on a ground shaft journal (in $\mu\text{m}$): $+1.0, +1.2, +1.1, -1.1, -1.2, -1.0$.

> [!question]- Part 1. Compute the arithmetic average roughness $R_a$ in $\mu\text{m}$ and in $\mu\text{in}$, plus the total peak-to-valley height $R_t$ in $\mu\text{m}$.
> **Hint**
>
> $R_a = \frac{1}{N}\sum |y_i|$, $R_{a,\text{in}} = R_a / 0.0254$, and $R_t = y_{\max} - y_{\min}$.
>
> **Work**
>
> $\sum |y_i| = 1.0 + 1.2 + 1.1 + 1.1 + 1.2 + 1.0$; $R_a = 1.10\ \mu\text{m}$; $R_{a,\text{in}} = 1.10 / 0.0254 = 43.3\ \mu\text{in}$; $R_t = 1.2 - (-1.2) = 2.40\ \mu\text{m}$.
>
> **Answer:** $Ra = 1.100$ um; $Ra (uin) = 43.31$ uin; $Rt = 2.400$ um

### DCW1P7

A flanged bearing housing subassembly has housing bore depth $L_{\text{hs}} = 98.00 \pm 0.10\text{ mm}$, compressed-fibre gasket thickness $t_{\text{gk}} = 0.60 \pm 0.10\text{ mm}$ between the housing face and cover flange, bearing cover spigot projection $L_{\text{sp}} = 6.00 \pm 0.05\text{ mm}$, and bronze bushing axial length $L_{\text{bu}} = 92.00 \pm 0.06\text{ mm}$.

> [!question]- Part 1. Compute the nominal axial clearance $c_{\text{nom}}$, the minimum Worst-Case clearance $c_{\min}$, and the maximum Worst-Case clearance $c_{\max}$ between the cover spigot and bronze bushing (in mm).
> **Hint**
>
> The gasket increases cavity depth: $c_{\text{nom}} = L_{\text{hs}} + t_{\text{gk}} - L_{\text{sp}} - L_{\text{bu}}$ and $T_{\text{WC}} = \sum |t_i|$.
>
> **Work**
>
> $c_{\text{nom}} = 98.00 + 0.60 - 6.00 - 92.00 = 0.60\text{ mm}$; $T_{\text{WC}} = 0.10 + 0.10 + 0.05 + 0.06 = 0.31\text{ mm}$; $c_{\min} = 0.60 - 0.31 = 0.29\text{ mm}$; $c_{\max} = 0.60 + 0.31 = 0.91\text{ mm}$.
>
> **Answer:** $c_nom = 0.6000$ mm; $c_min = 0.2900$ mm; $c_max = 0.9100$ mm


## Terms

> [!question]- DCW1T1. Functional dimension (F) vs. Auxiliary / reference dimension (AUX)
> A functional dimension directly governs assembly fit, clearance, or load transfer and gets direct tolerances from functional datums. An auxiliary (reference) dimension sits in parentheses like `(140)` for shop convenience only, carries no inspection tolerance, and never enters a tolerance loop.

> [!question]- DCW1T2. Ordinate (arrowless) dimensioning vs. Coordinate (tabular) dimensioning
> Ordinate dimensioning omits dimension lines and arrowheads, placing coordinates at the ends of extension lines measured from a single `0` datum origin. Coordinate (tabular) dimensioning tags holes (`A1`, `B1`) on the view and lists `X`, `Y`, `DIA`, and `DEPTH` in a CNC table beside the view.

> [!question]- DCW1T3. Counterbore (`CBORE`) vs. Spotface (`SF`)
> Both use the $\sqcup$ symbol, but a counterbore cuts a deep cylindrical pocket to recess a socket-head cap screw flush below the surface, whereas a spotface cuts a shallow flat seat (typically 1 to 2 mm deep) on a rough casting just to give a bolt head or washer a smooth bearing face.

> [!question]- DCW1T4. Feature Control Frame (FCF)
> A rectangular GD&T box read strictly left to right: (1) geometric characteristic symbol, (2) tolerance zone shape ($\varnothing$ if cylindrical), total tolerance width, and optional material condition modifier (`M` or `L`), followed by (3) Primary, Secondary, and Tertiary datum references.

> [!question]- DCW1T5. 3-2-1 Datum Reference Frame
> The inspection contact sequence locking all 6 rigid-body degrees of freedom: Primary Datum `A` contacts at least 3 non-collinear points (locks 3 DOF), Secondary Datum `B` contacts at least 2 points (locks 2 DOF), and Tertiary Datum `C` contacts 1 point (locks the final 1 DOF).

> [!question]- DCW1T6. Rule #1 (Envelope Principle) vs. ISO 8015 Independence Principle
> Under ASME Y14.5 Rule #1, a regular feature of size must have perfect form at Maximum Material Condition (MMC) automatically. Under ISO 8015's default Independence Principle, size and form tolerances act independently unless the envelope modifier `(E)` is explicitly added.

> [!question]- DCW1T7. Maximum Material Condition (MMC), Least Material Condition (LMC), and Regardless of Feature Size (RFS)
> MMC is the size limit with the most material (smallest hole, largest shaft); LMC has the least material (largest hole, smallest shaft). RFS is the ASME Y14.5 default when no modifier is shown, meaning zero bonus tolerance is allowed.

> [!question]- DCW1T8. Virtual Condition (VC)
> The worst-case constant mating boundary generated by the combined effect of a feature's MMC size and its geometric tolerance at MMC ($VC_{\text{hole}} = \text{MMC} - t_{\text{FCF}}$; $VC_{\text{pin}} = \text{MMC} + t_{\text{FCF}}$).

> [!question]- DCW1T9. Roughness vs. Waviness vs. Flaws on a machined surface
> Roughness consists of fine, closely spaced tool or abrasive marks measured over a short cutoff length (default $0.8\text{ mm}$). Waviness consists of wider macro-scale undulations from vibration or deflection, and flaws are isolated random defects like cracks or blowholes excluded from $R_a$.

> [!question]- DCW1T10. Engineering Change Order (ECO) and Drawing Zoning
> An ECO is the formal post-release change document logged in the upper-right Revision Block (`REV`, `ZONE`, `DESCRIPTION`, `DATE`, `APPROVED`) with a matching revision triangle on the view. Drawing zoning uses border letters (bottom to top) and numbers (right to left) like `B3` to locate each edit.


## Theory check

> [!question]- DCW1C1. Why must a shaft keyseat be dimensioned by width $b$ and distance $S$ from the opposite side of the shaft rather than depth from the outer circumference?
> Milling the keyseat cuts away the curved outer arc where the depth would be measured, leaving no physical surface for a micrometer anvil. Measuring $S$ from the untouched opposite side of the shaft (or $T$ from the opposite side of a hub bore) allows direct, repeatable shop inspection.

> [!question]- DCW1C2. Why does a GD&T cylindrical positional tolerance zone reduce scrap compared to a traditional coordinate $\pm$ square tolerance zone?
> A round bolt entering a round hole depends only on radial offset from true center. Replacing an inscribed square coordinate box with a circumscribed cylindrical zone of the same worst-case diagonal clearance provides $57\%$ more usable tolerance area without harming assembly fit.

> [!question]- DCW1C3. Which ASME Y14.5 geometric characteristic category NEVER uses a datum reference, and which two legacy symbols were retired in ASME Y14.5-2018?
> Form controls (Straightness, Flatness, Circularity, Cylindricity) never reference a datum because they control a feature relative to itself. Concentricity and Symmetry were retired in ASME Y14.5-2018 in favor of Position and Runout.

> [!question]- DCW1C4. Why does a blind tapped hole need $3P$ to $5P$ of cylindrical runout below the full threads, and is the $118^\circ$ drill cone included in the stated drill depth?
> A standard plug tap has 3 to 5 chamfered lead-in threads and needs chip clearance so it does not bottom out and snap. The $118^\circ$ conical drill point (drawn at $30^\circ$ from horizontal) is excluded from the stated cylindrical drill-depth dimension.

> [!question]- DCW1C5. How do you distinguish a hex head from a square head in an orthographic view, and which thread takes precedence when an external bolt is sectioned inside a tapped hole?
> Draw a hexagonal head showing 3 visible faces (width across corners) and a square head showing 2 visible faces. Where an external bolt overlaps an internal tapped hole in section, the external thread always takes visual precedence (draw the bolt unhatched and show internal threads only past the bolt tip).

> [!question]- DCW1C6. Compare the profiles and engineering jobs of NPT/NPTF, Acme, Square, and Buttress threads.
> NPT/NPTF use $60^\circ$ threads on a $1:16$ diametral taper for pressure-tight pipe joints (`NPTF` seals metal-to-metal without sealant). Acme ($29^\circ$, metric Trapezoidal $30^\circ$) handles lead screws with split nuts, Square ($90^\circ$) gives highest power-screw efficiency, and Buttress ($7^\circ$ load / $45^\circ$ back) takes heavy one-way axial thrust.

> [!question]- DCW1C7. How do AWS A2.4 and ISO 2553 System A differ on arrow-side placement, fillet size letters, and intermittent weld notation?
> AWS A2.4 uses a single solid line (below = arrow side, above = other side), states leg size $s$ directly, and writes `L-P` (length and center-to-center pitch). ISO 2553 System A uses a solid plus dashed line (solid = arrow side, dashed = other side regardless of position), prefixes `a` (throat) or `z` (leg), and writes `n x l (e)` using the clear gap $e = P - l$.

> [!question]- DCW1C8. In AWS A2.4 welding symbols, what do a kinked arrow line, a circle at the bend, a filled flag at the bend, and the fillet triangle's vertical leg position signify?
> A kink (break) in the arrow line points explicitly to the one member that requires edge preparation (bevel/J-groove). A circle at the bend means weld-all-around, a filled flag means field weld (on site), and the vertical leg of fillet, bevel, or J-groove symbols always sits on the left.

> [!question]- DCW1C9. State the key ASME assembly sectioning rules (mating parts, thin gaskets, longitudinal fasteners) and the ASME Y14.1 BOM placement rule.
> Hatch adjacent mating parts in opposite $45^\circ$ directions, keep the same part's hatch identical across views, fill thin gaskets or shims solid black, and leave shafts, bolts, nuts, keys, pins, and thin webs unhatched longitudinally. Place the BOM directly above the title block building upward from Item 1 at the bottom, and omit separate detail drawings for standard commercial hardware.
