---
type: drill-set
generated: drill_to_md
drill: mshop-tolerances-fits-and-standards
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Machine Shop Theory
semester: 3rd Year - 1st Semester
topic: "Tolerances, fits & standards"
companion: "[[Tolerances, fits & standards - Reviewer]]"
tags:
  - drill
---
# Tolerances, fits & standards - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Tolerances, fits & standards - Reviewer]].

## Formulas from memory

> [!question]- TF1F1. Upper and lower signed deviations for a hole ($ES, EI$) and a shaft ($es, ei$) relative to basic size $B$
> $$ES = H_{\max} - B, \quad EI = H_{\min} - B, \quad es = S_{\max} - B, \quad ei = S_{\min} - B$$ in $\text{mm}$, $\mu\text{m}$, or $\text{in}$ (always signed).

> [!question]- TF1F2. Part tolerance ($T_H$ for a hole, $T_S$ for a shaft) from limits or deviations
> $$T_H = H_{\max} - H_{\min} = ES - EI, \quad T_S = S_{\max} - S_{\min} = es - ei$$ Always positive (unsigned magnitude).

> [!question]- TF1F3. Assembly allowance between a mating hole and shaft at Maximum Material Condition (MMC)
> $$\text{Allowance} = H_{\min} - S_{\max}$$ Signed: positive indicates minimum clearance; negative indicates maximum interference.

> [!question]- TF1F4. Maximum and minimum clearance ($C_{\max}, C_{\min}$) and maximum and minimum interference ($I_{\max}, I_{\min}$)
> $$C_{\max} = H_{\max} - S_{\min}, \quad C_{\min} = H_{\min} - S_{\max}$$ $$I_{\max} = S_{\max} - H_{\min}, \quad I_{\min} = S_{\min} - H_{\max}$$

> [!question]- TF1F5. Universal fit-spread verification check relating fit extremes to part tolerances $T_H$ and $T_S$
> $$(H_{\max} - S_{\min}) - (H_{\min} - S_{\max}) = T_H + T_S$$ Equivalently: $C_{\max} - C_{\min} = T_H + T_S$ (clearance), $I_{\max} - I_{\min} = T_H + T_S$ (interference), or $C_{\max} + I_{\max} = T_H + T_S$ (transition).

> [!question]- TF1F6. Required hub temperature rise $\Delta T$ for a shrink-fit assembly with maximum interference $I_{\max}$ and assembly clearance $c_{\text{assy}}$
> $$\Delta T = \frac{I_{\max} + c_{\text{assy}}}{\alpha_{\text{hub}}\,d}$$ in ${}^{\circ}\text{C}$ (with $I_{\max}, c_{\text{assy}}, d$ in the same length unit and $\alpha_{\text{hub}}$ in $/{}^{\circ}\text{C}$).

> [!question]- TF1F7. Differential clearance change $\Delta C$ when a mating hole and shaft of different metals experience temperature change $\Delta T$
> $$\Delta C = (\alpha_{\text{hole}} - \alpha_{\text{shaft}})\,d\,\Delta T$$ Positive $\Delta C$ means a looser fit (more clearance or less interference).

> [!question]- TF1F8. ISO 286 geometric mean diameter $D$ and standard tolerance unit $i$ (for $1\text{ mm} < D \le 500\text{ mm}$)
> $$D = \sqrt{D_{\min}\,D_{\max}}, \qquad i = 0.45\sqrt[3]{D} + 0.001\,D$$ Enter $D$ in $\text{mm}$; $i$ comes out in $\mu\text{m}$.

> [!question]- TF1F9. ISO 286 IT grade multipliers in terms of standard tolerance unit $i$ for IT5 through IT11
> $$\text{IT5} = 7i, \quad \text{IT6} = 10i, \quad \text{IT7} = 16i, \quad \text{IT8} = 25i, \quad \text{IT9} = 40i, \quad \text{IT10} = 64i, \quad \text{IT11} = 100i$$ (all in $\mu\text{m}$).

> [!question]- TF1F10. Renard preferred number geometric step ratio $q$ for series R$n$ ($n = 5, 10, 20, 40$)
> $$q = 10^{1/n}$$ Gives $q \approx 1.5849$ (R5), $1.2589$ (R10), $1.1220$ (R20), and $1.0593$ (R40).

> [!question]- TF1F11. Worst-case ($t_{\text{WC}}$) and statistical root-sum-square ($t_{\text{RSS}}$) tolerance stack-up for $k$ independent bilateral dimensions
> $$t_{\text{WC}} = \sum_{j=1}^{k} t_j, \qquad t_{\text{RSS}} = \sqrt{\sum_{j=1}^{k} t_j^2}$$ Tolerances always add even when nominal dimensions subtract.

> [!question]- TF1F12. GD&T bonus tolerance at MMC and Virtual Condition (VC) for a hole and a shaft at MMC
> $$t_{\text{bonus}} = |\text{Actual Size} - \text{MMC}|, \quad t_{\text{total}} = t_{\text{MMC}} + t_{\text{bonus}}$$ $$\text{VC}_{\text{hole}} = H_{\min} - t_{\text{MMC}}, \quad \text{VC}_{\text{shaft}} = S_{\max} + t_{\text{MMC}}$$


## Problems with fresh numbers

### TF1P1

A mating hole and shaft have a basic size of $40.000\text{ mm}$. The hole is specified unilaterally as $40.000^{+0.032}_{-0.000}\text{ mm}$, and the shaft is specified bilaterally as $39.970 \pm 0.006\text{ mm}$.

> [!question]- Part 1. Find the shaft upper deviation $es$ relative to the basic size, in mm.
> **Hint**
>
> $S_{\max} = S_{\text{nom}} + t_{S}/2$, then $es = S_{\max} - B$.
>
> **Work**
>
> $S_{\max} = 39.970 + 0.006 = 39.976\text{ mm}$; $es = 39.976 - 40.000 = -0.024\text{ mm}$
>
> **Answer:** $es = -0.02400$ mm

> [!question]- Part 2. Find the shaft tolerance $T_S$ and the assembly allowance, both in mm.
> **Hint**
>
> $T_S = S_{\max} - S_{\min}$ (unsigned); $\text{Allowance} = H_{\min} - S_{\max}$.
>
> **Work**
>
> $T_S = 39.976 - 39.964 = 0.012\text{ mm}$; $\text{Allowance} = 40.000 - 39.976 = 0.024\text{ mm}$
>
> **Answer:** $T_S = 0.01200$ mm; $Allowance = 0.02400$ mm

### TF1P2

An interference fit at basic size $30.000\text{ mm}$ uses a hole with limits $30.000\text{ mm}$ to $30.036\text{ mm}$ and a shaft with limits $30.065\text{ mm}$ to $30.089\text{ mm}$.

> [!question]- Part 1. Compute the maximum interference $I_{\max}$ and minimum interference $I_{\min}$, in mm.
> **Hint**
>
> $I_{\max} = S_{\max} - H_{\min}$ and $I_{\min} = S_{\min} - H_{\max}$. Check $I_{\max} - I_{\min} = T_H + T_S$.
>
> **Work**
>
> $I_{\max} = 30.089 - 30.000 = 0.089\text{ mm}$; $I_{\min} = 30.065 - 30.036 = 0.029\text{ mm}$
>
> **Answer:** $I_max = 0.08900$ mm; $I_min = 0.02900$ mm

> [!question]- Part 2. State the signed assembly allowance in mm.
> **Hint**
>
> $\text{Allowance} = H_{\min} - S_{\max} = -I_{\max}$.
>
> **Work**
>
> $\text{Allowance} = 30.000 - 30.089 = -0.089\text{ mm}$
>
> **Answer:** $Allowance = -0.08900$ mm

### TF1P3

A steel gear hub ($\alpha = 12.0 \times 10^{-6}\ /{}^{\circ}\text{C}$) is shrink-fitted onto a $50\text{ mm}$ shaft with maximum interference $I_{\max} = 0.050\text{ mm}$. Ambient shop temperature is $20\ {}^{\circ}\text{C}$, and the bore needs $0.030\text{ mm}$ assembly clearance to slip on freely.

> [!question]- Part 1. Find the required temperature rise $\Delta T$ of the hub in ${}^{\circ}\text{C}$.
> **Hint**
>
> $\Delta d_{\text{req}} = I_{\max} + c_{\text{assy}}$ and $\Delta T = \Delta d_{\text{req}} / (\alpha d)$.
>
> **Work**
>
> $\Delta d_{\text{req}} = 0.050 + 0.030 = 0.080\text{ mm}$; $\Delta T = 0.080 / (12.0 \times 10^{-6} \times 50) = 133.33\ {}^{\circ}\text{C}$
>
> **Answer:** $dT = 133.3$ °C

> [!question]- Part 2. Find the minimum required hub heating temperature $T_{\text{hub}}$ in ${}^{\circ}\text{C}$.
> **Hint**
>
> $T_{\text{hub}} = T_0 + \Delta T$.
>
> **Work**
>
> $T_{\text{hub}} = 20 + 133.33 = 153.33\ {}^{\circ}\text{C}$
>
> **Answer:** $T_hub = 153.3$ °C

### TF1P4

An ISO 286 shaft and bore fall inside a diameter step from $D_{\min} = 24\text{ mm}$ to $D_{\max} = 36\text{ mm}$.

> [!question]- Part 1. Calculate the geometric mean diameter $D$ (in mm) and the standard tolerance unit $i$ (in $\mu\text{m}$).
> **Hint**
>
> $D = \sqrt{D_{\min} D_{\max}}$ and $i = 0.45\sqrt[3]{D} + 0.001 D$.
>
> **Work**
>
> $D = \sqrt{(24)(36)} = 29.39\text{ mm}$; $i = 0.45(29.39)^{1/3} + 0.001(29.39) = 1.418\ \mu\text{m}$
>
> **Answer:** $D = 29.39$ mm; $i = 1.418$ µm

> [!question]- Part 2. Compute the unrounded IT7 and IT8 tolerance widths in $\mu\text{m}$.
> **Hint**
>
> $\text{IT7} = 16i$ and $\text{IT8} = 25i$.
>
> **Work**
>
> $\text{IT7} = 16(1.418) = 22.69\ \mu\text{m}$; $\text{IT8} = 25(1.418) = 35.45\ \mu\text{m}$
>
> **Answer:** $IT7 = 22.69$ µm; $IT8 = 35.45$ µm

### TF1P5

A machine-tool builder sizes a family of spindle collars using the ISO 3 Renard preferred number series R20, starting from $a_0 = 16\text{ mm}$.

> [!question]- Part 1. Compute the exact geometric step ratio $q$ of the R20 series.
> **Hint**
>
> $q = 10^{1/n}$.
>
> **Work**
>
> $q = 10^{1/20} = 1.1220$
>
> **Answer:** $q = 1.1220$

> [!question]- Part 2. Find the theoretical term $a_{ 4 }$ (step $4$ above $a_0$) in mm.
> **Hint**
>
> $a_k = a_0 \cdot q^k$.
>
> **Work**
>
> $a_{ 4 } = 16(1.1220)^{ 4 } = 25.36\text{ mm}$
>
> **Answer:** $a_k = 25.36$ mm

### TF1P6

Three ground spacers with thicknesses $A = 16.00 \pm 0.03\text{ mm}$, $B = 24.00 \pm 0.07\text{ mm}$, and $C = 13.00 \pm 0.04\text{ mm}$ sit side-by-side inside a clevis slot of width $D = 53.55 \pm 0.05\text{ mm}$.

> [!question]- Part 1. Find the worst-case stack-up tolerance $t_{\text{WC}}$ and minimum worst-case gap $G_{\text{WC,min}}$, in mm.
> **Hint**
>
> Tolerances always add: $t_{\text{WC}} = t_D + t_A + t_B + t_C$, and $G_{\text{WC,min}} = G_{\text{nom}} - t_{\text{WC}}$.
>
> **Work**
>
> $G_{\text{nom}} = 53.55 - (16.00 + 24.00 + 13.00) = 0.550\text{ mm}$; $t_{\text{WC}} = 0.05 + 0.03 + 0.07 + 0.04 = 0.190\text{ mm}$; $G_{\text{WC,min}} = 0.550 - 0.190 = 0.360\text{ mm}$
>
> **Answer:** $t_WC = 0.1900$ mm; $G_WC,min = 0.3600$ mm

> [!question]- Part 2. Find the statistical (RSS) tolerance $t_{\text{RSS}}$ and minimum RSS gap $G_{\text{RSS,min}}$, in mm.
> **Hint**
>
> $t_{\text{RSS}} = \sqrt{t_D^2 + t_A^2 + t_B^2 + t_C^2}$ and $G_{\text{RSS,min}} = G_{\text{nom}} - t_{\text{RSS}}$.
>
> **Work**
>
> $t_{\text{RSS}} = \sqrt{0.05^2 + 0.03^2 + 0.07^2 + 0.04^2} = 0.0995\text{ mm}$; $G_{\text{RSS,min}} = 0.550 - 0.099 = 0.451\text{ mm}$
>
> **Answer:** $t_RSS = 0.09950$ mm; $G_RSS,min = 0.4505$ mm

### TF1P7

A clearance bolt hole is specified as $\varnothing 10.00^{+0.12}_{-0.03}\text{ mm}$ with a GD&T Feature Control Frame calling for Position $\varnothing 0.10\ \text{(M)}$ relative to datums A | B | C. An inspected hole measures $10.10\text{ mm}$.

> [!question]- Part 1. Find the hole MMC and its Virtual Condition (VC) in mm.
> **Hint**
>
> For a hole, $\text{MMC} = H_{\min}$ and $\text{VC}_{\text{hole}} = H_{\min} - t_{\text{MMC}}$.
>
> **Work**
>
> $\text{MMC} = 10.00 - 0.03 = 9.97\text{ mm}$; $\text{VC} = 9.97 - 0.10 = 9.87\text{ mm}$
>
> **Answer:** $MMC = 9.970$ mm; $VC = 9.870$ mm

> [!question]- Part 2. Calculate the bonus tolerance and total allowable positional tolerance for the inspected hole, in mm.
> **Hint**
>
> $t_{\text{bonus}} = |\text{Actual} - \text{MMC}|$ and $t_{\text{total}} = t_{\text{MMC}} + t_{\text{bonus}}$.
>
> **Work**
>
> $t_{\text{bonus}} = 10.10 - 9.97 = 0.13\text{ mm}$; $t_{\text{total}} = 0.10 + 0.13 = 0.23\text{ mm}$
>
> **Answer:** $t_bonus = 0.1300$ mm; $t_total = 0.2300$ mm

### TF1P8

A steel ball bearing outer ring ($\alpha_{\text{shaft}} = 12.0 \times 10^{-6}\ /{}^{\circ}\text{C}$, nominal OD $75\text{ mm}$) is press-fitted into an aluminum housing ($\alpha_{\text{hole}} = 22.5 \times 10^{-6}\ /{}^{\circ}\text{C}$) at $20\ {}^{\circ}\text{C}$. In service, the gearbox warms uniformly to $70\ {}^{\circ}\text{C}$.

> [!question]- Part 1. Find the change in radial/diametral clearance $\Delta C$ (reduction in interference) in mm.
> **Hint**
>
> $\Delta C = (\alpha_{\text{hole}} - \alpha_{\text{shaft}})\,d\,\Delta T$.
>
> **Work**
>
> $\Delta T = 70 - 20 = 50\ {}^{\circ}\text{C}$; $\Delta C = (22.5 - 12.0) \times 10^{-6} \times 75 \times 50 = 0.0394\text{ mm}$
>
> **Answer:** $dC = 0.03938$ mm


## Terms

> [!question]- TF1T1. Interchangeability
> The ability to assemble any finished mating part drawn randomly from a batch with any mating counterpart without hand-fitting or rework, while meeting functional requirements.

> [!question]- TF1T2. Nominal size vs. Basic size
> Nominal size is a rounded identification name (e.g., 1/2 in Schedule 40 pipe with actual OD 0.840 in). Basic size ($B$ or $D$) is the exact theoretical size (the zero line) from which deviations establish size limits.

> [!question]- TF1T3. Fundamental deviation
> Whichever of the two deviations (upper or lower) lies closest to the zero line; it sets the position of the tolerance zone relative to the basic size.

> [!question]- TF1T4. Unilateral tolerance vs. Bilateral tolerance
> Unilateral permits variation in one direction only from basic size (one deviation is zero, preserving MMC if widened). Bilateral permits variation in both directions (equally or unequally).

> [!question]- TF1T5. Maximum Material Condition (MMC) and Least Material Condition (LMC)
> MMC is the size limit with the most material ($H_{\min}$ for a hole, $S_{\max}$ for a shaft). LMC is the size limit with the least material ($H_{\max}$ for a hole, $S_{\min}$ for a shaft).

> [!question]- TF1T6. Selective assembly
> Machining parts to wider, cheaper tolerances, measuring and sorting them into graded size bins, and mating bin-for-bin to achieve tight clearances at lower cost (trading away field interchangeability).

> [!question]- TF1T7. Hole-basis system (H) vs. Shaft-basis system (h)
> Hole-basis fixes the hole lower deviation at zero ($EI = 0$, $H_{\min} = B$) and varies shafts. Shaft-basis fixes the shaft upper deviation at zero ($es = 0$, $S_{\max} = B$) and varies holes.

> [!question]- TF1T8. ANSI/ASME B4.1 fit categories (RC, LC, LT, LN, FN)
> RC = Running/Sliding clearance, LC = Locational Clearance, LT = Locational Transition, LN = Locational Interference, and FN = Force and Shrink (heavy interference).

> [!question]- TF1T9. ASME Y14.5 Rule #1 (Envelope Principle)
> Where only a size tolerance is specified on a regular feature of size, perfect form is required at Maximum Material Condition (MMC); form error is allowed only as the actual size departs toward LMC.

> [!question]- TF1T10. Circular runout vs. Total runout
> Circular runout is the dial-indicator Full Indicator Movement (FIM) at each individual circular cross-section during one $360^{\circ}$ rotation about a datum axis; total runout is simultaneous FIM across the entire length as the indicator traverses axially.


## Theory check

> [!question]- TF1C1. Why is unilateral tolerancing preferred over bilateral tolerancing for interchangeable mating fits?
> Changing the tolerance width on a unilateral dimension keeps the MMC limit fixed, so the assembly allowance does not shift and existing GO limit gauges remain valid.

> [!question]- TF1C2. How do you distinguish clearance, transition, and interference fits from the signs of $A = H_{\max} - S_{\min}$ and $B = H_{\min} - S_{\max}$?
> Both $\ge 0$ means clearance fit; $A > 0$ and $B < 0$ means transition fit (zones overlap, intentional precision centering, not a defect); both $< 0$ means interference fit.

> [!question]- TF1C3. Why does the hole-basis system (H) dominate machine shops, and when is the shaft-basis system (h) preferred instead?
> Holes rely on fixed-size tools (drills, reamers, broaches) and fixed plug gauges, while shafts are easily turned or ground to any size. Shaft-basis is preferred when mounting several hubs with different fits onto commercial cold-drawn bar stock.

> [!question]- TF1C4. In ISO 286 callout $\varnothing 50\ \text{H7/g6}$, which part is the hole, which has the tighter tolerance, and which five letters are omitted from ISO 286?
> Uppercase H7 is the hole ($EI = 0$); lowercase g6 is the shaft with the tighter tolerance (IT6 is narrower than IT7). Letters I, L, O, Q, and W are omitted to avoid confusion with digits or symbols.

> [!question]- TF1C5. How do Unified thread classes 1A/1B, 2A/2B, and 3A/3B differ in feature type and allowance?
> A is external (bolt) and B is internal (nut). Class 1A/1B has the largest allowance (loose, quick assembly); Class 2A/2B is standard commercial with moderate positive allowance on 2A (room for plating); Class 3A/3B is tightest with zero allowance.

> [!question]- TF1C6. What happens to a steel bearing outer ring press-fitted into an aluminum housing when the gearbox warms up in service?
> Because $\alpha_{\text{Al}} \approx 23 \times 10^{-6}\ /{}^{\circ}\text{C}$ is roughly twice $\alpha_{\text{steel}} \approx 11.7 \times 10^{-6}\ /{}^{\circ}\text{C}$, the aluminum bore expands faster than the steel ring, increasing clearance (reducing interference) and risking ring spin if cold interference was too small.

> [!question]- TF1C7. Why is baseline (datum) dimensioning preferred over chain (point-to-point) dimensioning, and how does machining cost scale as tolerance tightens?
> Baseline dimensioning references every feature to one common datum to prevent tolerance stack-up across steps. Machining cost rises sharply (roughly hyperbolically) as tolerance approaches zero, and surface roughness $R_a$ should stay around 5% to 10% of the IT width.

> [!question]- TF1C8. Which GD&T categories never use a datum, and which always require a datum?
> Form tolerances (straightness, flatness, circularity, cylindricity) never use a datum because they control a feature relative to itself. Orientation, Location, and Runout always require a datum (Profile is optional).
