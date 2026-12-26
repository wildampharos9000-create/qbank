---
type: drill-set
generated: drill_to_md
drill: gearbox-system-layout
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Machine Design 2
semester: 4th Year - 2nd Semester
topic: "Gearbox System Layout, Housing Stiffness, Thermal Rating, and Seal Selection (optional)"
tags:
  - drill
---
# Gearbox System Layout, Housing Stiffness, Thermal Rating, and Seal Selection (optional) - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.

## Formulas and key concepts

> [!question]- gsl-rec-1. State the differential axial thermal growth equation for a steel shaft relative to its gearbox housing.
> $$\Delta L_{\text{diff}} = L \,\alpha\, (\Delta T_{\text{shaft}} - \Delta T_{\text{housing}})$$, where $\alpha \approx 12 \times 10^{-6}\ \text{K}^{-1}$ for steel and $L$ is the bearing span.

> [!question]- gsl-rec-2. Why does double-locating a double-helical (herringbone) gear shaft cause premature gear failure?
> A double-helical mesh centers itself axially at the apex. Locking the shaft at both bearings over-constrains the mesh and forces one helix to carry disproportionate load.

> [!question]- gsl-rec-3. What are the ISO/TR 14179-1 / ANSI/AGMA 6013 standard sump and ambient temperatures for enclosed mineral-oil gear drives?
> Maximum oil sump temperature $T_{\text{sump}} = 95\ ^\circ\text{C}$ at $T_{\text{amb}} = 25\ ^\circ\text{C}$ ($\Delta T = 70\ \text{K}$) in indoor air ($\le 1.4\ \text{m/s}$), sea level, continuous duty.

> [!question]- gsl-rec-4. Why must a radial lip seal shaft journal be plunge-ground ($R_a = 0.2$ to $0.8\ \mu\text{m}$) rather than traverse-ground?
> Traverse grinding leaves spiral feed marks (axial lead) that act like a screw pump and force oil past the elastomer lip.


## Practice problems

### gsl-num-1

A two-stage helical gearbox receives 44 kW at 1800 rpm with stage ratios i1 = 4 and i2 = 4, and stage efficiency eta = 0.97 per mesh.

> [!question]- Part 1. Compute the output shaft torque T_out (N*m).
> **Hint**
>
> Find T_in = 9550 * P / Nin, then multiply by i1 * i2 * eta^2.
>
> **Work**
>
> T_in = 9550 * 44 / 1800; T_out = T_in * 4 * 4 * (0.97)^2.
>
> **Answer:** $T_out = 3,514.37$ N*m

### gsl-num-2

A steel shaft spans L = 1050 mm between bearings. In service the shaft warms by dTs = 65 K while the housing warms by dTh = 20 K (alpha = 12e-6 /K).

> [!question]- Part 1. Compute the differential axial thermal expansion dL_diff (mm).
> **Hint**
>
> dL_diff = L * 12e-6 * (dTs - dTh).
>
> **Work**
>
> dL_diff = 1050 * 12e-6 * (65 - 20).
>
> **Answer:** $dL_diff = 0.5670$ mm

### gsl-num-3

An enclosed helical gearbox transmits P_A = 170 kW continuously at efficiency eta = 0.98 with no-load losses P_N = 1.6 kW. Housing area is A_c = 2.4 m^2, natural heat transfer coefficient is k = 0.016 kW/(m^2*K), ambient temperature is T_amb = 30 C, and max sump temperature is 95 C.

> [!question]- Part 1. Compute the required auxiliary cooling capacity Q_cool (kW) to hold the sump at 95 C.
> **Hint**
>
> Compute P_V = PA*(1 - eta) + PN and P_Q = k * Ac * (95 - Tamb), then Q_cool = P_V - P_Q.
>
> **Work**
>
> P_V = 170 * (1 - 0.98) + 1.6; P_Q = 0.016 * 2.4 * (95 - 30); Q_cool = P_V - P_Q.
>
> **Answer:** $Q_cool = 2.504$ kW

### gsl-num-4

A gearbox shaft of diameter d_s = 100 mm rotates at N = 1500 rpm.

> [!question]- Part 1. Compute the shaft circumferential surface speed v (m/s) at the lip seal.
> **Hint**
>
> v = pi * d_s * N / 60000.
>
> **Work**
>
> v = pi * 100 * 1500 / 60000.
>
> **Answer:** $v = 7.854$ m/s

> [!question]- Part 2. Estimate the radial lip seal friction power loss P_S (W) using P_S = 7.69e-6 * d_s^2 * N.
> **Hint**
>
> Substitute d_s in mm and N in rpm directly into 7.69e-6 * d_s^2 * N.
>
> **Work**
>
> P_S = 7.69e-6 * (100)^2 * 1500.
>
> **Answer:** $P_S = 115.35$ W
