---
type: drill-set
generated: drill_to_md
drill: md1-fatigue
area: Machine Design, Materials and Shop Practice
subject: Machine Design 1
semester: 4th Year - 1st Semester
topic: "Khurmi Ch. 6 Variable Stresses in Machine Parts"
companion: "[[Variable Stresses and Fatigue]]"
board-subject: MD
tags:
  - drill
---
# Variable Stresses and Fatigue - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Variable Stresses and Fatigue]].

## Formulas from memory

> [!question]- FAF1. Mean and variable stress
> $\sigma_m = (\sigma_{\max} + \sigma_{\min})/2$; $\sigma_v = (\sigma_{\max} - \sigma_{\min})/2$

> [!question]- FAF2. Stress ratio, reversed and repeated values
> $R = \sigma_{\min}/\sigma_{\max}$; $-1$ reversed, $0$ repeated

> [!question]- FAF3. Endurance limit from ultimate strength (Khurmi)
> steel $0.5\sigma_u$; cast steel $0.4\sigma_u$; cast iron $0.35\sigma_u$; non-ferrous $0.3\sigma_u$

> [!question]- FAF4. Load correction factors (Khurmi)
> bending $K_b = 1$; axial $K_a = 0.8$; torsion $K_s = 0.55$ ductile, $0.8$ brittle

> [!question]- FAF5. Size factor steps (Khurmi)
> 1.0 at 7.657 mm; 0.85 up to 50 mm; 0.75 above 50 mm

> [!question]- FAF6. Stress concentration at an elliptical hole
> $K_t = 1 + 2a/b$; circular hole $K_t = 3$

> [!question]- FAF7. Fatigue stress concentration factor from notch sensitivity
> $K_f = 1 + q(K_t - 1)$

> [!question]- FAF8. Gerber relation
> $1/F.S. = (\sigma_m/\sigma_u)^2 F.S. + \sigma_v/\sigma_e$

> [!question]- FAF9. Goodman relation with stress concentration
> $1/F.S. = \sigma_m/\sigma_u + K_f\sigma_v/(\sigma_e K_{sur} K_{sz})$

> [!question]- FAF10. Soderberg relation with stress concentration
> $1/F.S. = \sigma_m/\sigma_y + K_f\sigma_v/(\sigma_e K_{sur} K_{sz})$

> [!question]- FAF11. Equivalent normal stress (Soderberg form)
> $\sigma_{ne} = \sigma_m + \sigma_v\,\sigma_y K_f/(\sigma_e K_{sur} K_{sz})$

> [!question]- FAF12. Combined variable bending and torsion, ductile shaft
> $\tfrac{1}{2}\sqrt{\sigma_{ne}^2 + 4\tau_{es}^2} = \tau_y/F.S.$

## Problems with fresh numbers

### FA1

A uniform plate 100 mm wide carries a tensile load that varies from 150 kN to 200 kN. Endurance limit 225 MPa, yield point 280 MPa, factor of safety 2 on yield. Use Soderberg.

> [!question]- Part 1. Find the mean and variable loads.
> **Hint**
>
> $W_m = (W_{\max}+W_{\min})/2$
>
> **Work**
>
> $W_m = (200 + 150)/2 = 175.0$ kN; $W_v = (200 - 150)/2 = 25.0$ kN
>
> **Answer:** $W_m = 175.0$ kN; $W_v = 25.0$ kN

> [!question]- Part 2. Find the plate thickness.
> **Hint**
>
> $1/F.S. = W_m/(bt\sigma_y) + W_v/(bt\sigma_e)$
>
> **Work**
>
> $t = 2\,[175.0 \times 10^3/(100 \times 280) + 25.0 \times 10^3/(100 \times 225)] = 14.72$ mm
>
> **Answer:** $t = 14.72$ mm

### FA2

A ductile rod carries an axial load that varies from -100 kN to 600 kN (negative = compression). $\sigma_e$ = 240 MPa, $\sigma_y$ = 380 MPa, $K_f$ = 1.8, factor of safety 2. Use Soderberg.

> [!question]- Part 1. Find the diameter of the rod.
> **Hint**
>
> $1/F.S. = \sigma_m/\sigma_y + K_f\sigma_v/\sigma_e$, $A = \pi d^2/4$
>
> **Work**
>
> $W_m = 250$ kN, $W_v = 350$ kN; $d^2 = 2[250 \times 10^3/(0.7854 \times 380) + 1.8 \times 350 \times 10^3/(0.7854 \times 240)]$; $d = 91.4$ mm
>
> **Answer:** $d = 91.4$ mm

### FA3

A 40 mm carbon steel shaft ($\sigma_u$ = 660 MPa, $\sigma_y$ = 480 MPa) carries a torque that fluctuates between 1500 N·m and -800 N·m. Take $\tau_e = 0.55(0.5\sigma_u)$, $\tau_y = 0.5\sigma_y$, $K_{sur}$ = 0.87, $K_{sz}$ = 0.85, $K_{fs}$ = 1. Use Soderberg.

> [!question]- Part 1. Find the mean and variable shear stresses.
> **Hint**
>
> $\tau = 16T/(\pi d^3)$
>
> **Work**
>
> $T_m = 350$ N·m, $\tau_m = 27.85$ MPa; $T_v = 1150$ N·m, $\tau_v = 91.51$ MPa
>
> **Answer:** $\tau_m = 27.85$ MPa; $\tau_v = 91.51$ MPa

> [!question]- Part 2. Find the factor of safety.
> **Hint**
>
> $1/F.S. = \tau_m/\tau_y + \tau_v/(\tau_e K_{sur} K_{sz})$
>
> **Work**
>
> $\tau_e = 181.50$ MPa, $\tau_y = 240.0$ MPa; $F.S. = 1/[27.85/240.0 + 91.51/(181.50 \times 0.87 \times 0.85)] = 1.25$
>
> **Answer:** $F.S. = 1.25$

### FA4

A bending stress fluctuates between 250 MPa and -200 MPa. Take $\sigma_y = 0.55\sigma_u$, $\sigma_e = 0.5\sigma_u$ and a factor of safety of 2.

> [!question]- Part 1. Find the minimum ultimate strength by Goodman.
> **Hint**
>
> $1/F.S. = \sigma_m/\sigma_u + \sigma_v/(0.5\sigma_u)$
>
> **Work**
>
> $\sigma_m = 25.0$, $\sigma_v = 225.0$ MPa; $\sigma_u = 2(25.0 + 225.0/0.5) = 950.0$ MPa
>
> **Answer:** $\sigma_u = 950.0$ MPa

> [!question]- Part 2. Find the minimum ultimate strength by Soderberg.
> **Hint**
>
> $1/F.S. = \sigma_m/(0.55\sigma_u) + \sigma_v/(0.5\sigma_u)$
>
> **Work**
>
> $\sigma_u = 2(25.0/0.55 + 225.0/0.5) = 990.9$ MPa
>
> **Answer:** $\sigma_u = 990.9$ MPa

### FA5

A steel rod carries a completely reversed axial load of 150 kN. $\sigma_u$ = 900 MPa, $\sigma_e = 0.5\sigma_u$, axial load factor 0.7, surface factor 0.8, size factor 0.85, no stress concentration, factor of safety 2.

> [!question]- Part 1. Find the endurance limit for reversed axial load.
> **Hint**
>
> $\sigma_{ea} = 0.5\sigma_u K_a$
>
> **Work**
>
> $\sigma_{ea} = 0.5 \times 900 \times 0.7 = 315.0$ MPa
>
> **Answer:** $\sigma_{ea} = 315.0$ MPa

> [!question]- Part 2. Find the rod diameter.
> **Hint**
>
> $\sigma_m = 0$; $1/F.S. = \sigma_v/(\sigma_{ea}K_{sur}K_{sz})$
>
> **Work**
>
> $d^2 = 2 \times 150 \times 10^3/(0.7854 \times 315.0 \times 0.8 \times 0.85)$; $d = 42.2$ mm
>
> **Answer:** $d = 42.2$ mm

### FA6

A plate 60 mm × 10 mm has a central hole of 15 mm and carries 12 kN in tension. Take $K_t$ = 2.5 from Table 6.1 and notch sensitivity 0.9.

> [!question]- Part 1. Find the nominal stress on the net section.
> **Hint**
>
> $A = (b - d)t$
>
> **Work**
>
> $A = (60 - 15)(10) = 450$ mm²; $\sigma = 12 \times 10^3/450 = 26.67$ MPa
>
> **Answer:** $\sigma_{\text{nom}} = 26.67$ MPa

> [!question]- Part 2. Find the peak static stress and the fatigue factor.
> **Hint**
>
> $\sigma_{\max} = K_t\sigma$; $K_f = 1 + q(K_t - 1)$
>
> **Work**
>
> $\sigma_{\max} = 2.5 \times 26.67 = 66.67$ MPa; $K_f = 1 + 0.9(2.5 - 1) = 2.35$
>
> **Answer:** $\sigma_{\max} = 66.67$ MPa; $K_f = 2.35$

### FA7

A hot-rolled steel shaft without a keyway carries a bending moment varying from -220 N·m to 440 N·m and a torque varying from -110 N·m to 330 N·m. Material properties: $\sigma_u$ = 550 MPa, $\sigma_y$ = 410 MPa, $\sigma_e = 0.5\sigma_u$, $\tau_e = 0.55\sigma_e$, $\tau_y = 0.5\sigma_y$, $K_{sur}$ = 0.62, $K_{sz}$ = 0.85, $K_f = K_{fs} = 1$, $F.S.$ = 2. Use Soderberg equivalent stresses with maximum shear stress theory.

> [!question]- Part 1. Find the mean and variable bending moments and torques.
> **Hint**
>
> $M_m = (M_{\max}+M_{\min})/2$, $M_v = (M_{\max}-M_{\min})/2$
>
> **Work**
>
> $M_m = 110.0$ N·m, $M_v = 330.0$ N·m; $T_m = 110.0$ N·m, $T_v = 220.0$ N·m
>
> **Answer:** $M_v = 330.0$ N·m; $T_v = 220.0$ N·m

> [!question]- Part 2. Find the required shaft diameter.
> **Hint**
>
> $\tfrac{1}{2}\sqrt{\sigma_{ne}^2 + 4\tau_{es}^2} = \tau_y/F.S.$
>
> **Work**
>
> $\sigma_{ne} = 10.63 \times 10^6/d^3$, $\tau_{es} = 3.44 \times 10^6/d^3$; $d = 39.5$ mm
>
> **Answer:** $d = 39.5$ mm

## Terms

> [!question]- FAT1. Fatigue
> Failure under repeated stress below the yield point, by a crack that grows a little each cycle.

> [!question]- FAT2. Endurance limit
> Maximum completely reversed bending stress a polished standard specimen withstands for an infinite number of cycles (about $10^7$).

> [!question]- FAT3. Completely reversed stress
> Stress that varies from a compressive value to the same tensile value; $R = -1$.

> [!question]- FAT4. Repeated stress
> Stress that varies from zero to a maximum; $R = 0$, $\sigma_m = \sigma_v$.

> [!question]- FAT5. Fluctuating stress
> Stress that varies between two values of the same sign.

> [!question]- FAT6. Theoretical stress concentration factor
> Maximum stress at the notch divided by the nominal stress on the net section; depends on geometry only.

> [!question]- FAT7. Notch sensitivity
> Degree to which the theoretical stress concentration is actually reached in fatigue; $q = (K_f - 1)/(K_t - 1)$.

> [!question]- FAT8. Soderberg line
> Straight line from $\sigma_e$ to $\sigma_y$ on the mean stress and variable stress plane; design on yield.

> [!question]- FAT9. Goodman line
> Straight line from $\sigma_e$ to $\sigma_u$; design on ultimate strength.

> [!question]- FAT10. Gerber parabola
> Parabola from $\sigma_e$ to $\sigma_u$; closest to test data for ductile metals.

## Theory check

> [!question]- FAQ1. Which of Gerber, Goodman and Soderberg is the most conservative?
> Soderberg: its line ends at the yield strength, so it needs the strongest material or the largest section.

> [!question]- FAQ2. For a ductile part, which stress gets the fatigue stress concentration factor?
> The variable stress only. For a brittle part, $K_t$ also multiplies the mean stress.

> [!question]- FAQ3. Why is stress concentration serious in fatigue even for ductile materials?
> Local yielding relieves a static peak but cannot stop a fatigue crack starting wherever the local stress exceeds the endurance limit.

> [!question]- FAQ4. Does a compressive mean stress shorten fatigue life?
> Hardly: tests show failure depends little on a compressive mean stress because compression presses crack faces shut, whereas tensile mean stress pulls cracks open.

> [!question]- FAQ5. Name four ways to raise the fatigue strength of a part.
> Gradual changes of section with fillets; smooth surface finish; protection from corrosion; residual compressive surface stress (shot peening, rolling, surface hardening).

> [!question]- FAQ6. Why does a larger part have a lower endurance limit?
> It contains a larger volume of highly stressed material and more defects, so a crack is more likely to start; hence the size factor below 1.

> [!question]- FAQ7. Why is the axial load factor (0.8) lower than the bending load factor (1.0)?
> Under axial loading, 100% of the cross-section experiences the full peak stress simultaneously (plus minor load eccentricity), whereas in bending only the outer skin sees peak stress.

> [!question]- FAQ8. Why does shot peening improve fatigue life?
> It induces residual compressive stress in the outer skin; because fatigue cracks only open under tension, applied tensile loads must first overcome that compression.
