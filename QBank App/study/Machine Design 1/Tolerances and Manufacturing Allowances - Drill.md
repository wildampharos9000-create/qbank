---
type: drill-set
generated: drill_to_md
drill: md1-tolerances
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Machine Design 1
semester: 4th Year - 1st Semester
topic: "Lesson 02 Tolerance and Manufacturing Allowance"
companion: "[[Tolerances and Manufacturing Allowances]]"
tags:
  - drill
---
# Tolerances and Manufacturing Allowances - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Tolerances and Manufacturing Allowances]].

## Formulas from memory

> [!question]- TOF1. Tolerance
> Upper limit − Lower limit (always positive)

> [!question]- TOF2. Upper deviation
> Upper limit − Basic size

> [!question]- TOF3. Lower deviation
> Lower limit − Basic size

> [!question]- TOF4. Allowance
> Lower limit of hole − Upper limit of shaft

> [!question]- TOF5. Maximum clearance
> Upper limit of hole − Lower limit of shaft

> [!question]- TOF6. Minimum clearance
> Lower limit of hole − Upper limit of shaft

> [!question]- TOF7. Maximum interference
> Upper limit of shaft − Lower limit of hole

> [!question]- TOF8. Minimum interference
> Lower limit of shaft − Upper limit of hole

> [!question]- TOF9. Check
> (Max − min clearance) or (max − min interference) or (max clearance + max interference, transition) = hole tolerance + shaft tolerance

> [!question]- TOF10. Worst-case stack-up
> Sum of basic sizes ± sum of tolerances

> [!question]- TOF11. Change of fit with temperature
> $(\alpha_{\text{hole part}} - \alpha_{\text{shaft part}})\,d\,\Delta T$ added to the clearance

> [!question]- TOF12. Capital letter
> Hole fundamental deviation (position of zone)

> [!question]- TOF13. Lowercase letter
> Shaft fundamental deviation

> [!question]- TOF14. Number
> IT grade (size of zone); lower is tighter

> [!question]- TOF15. H
> Hole with lower deviation zero (hole-basis)

> [!question]- TOF16. h
> Shaft with upper deviation zero (shaft-basis)

> [!question]- TOF17. ISO 286 standard tolerance unit i (D <= 500 mm)
> $i = 0.45\sqrt[3]{D} + 0.001\,D$ ($\mu\text{m}$), where $D = \sqrt{D_1 D_2}$ in mm

> [!question]- TOF18. Shrink-fit heating temperature
> $T_{\text{heat}} = T_{\text{room}} + \dfrac{I_{\max} + c_{\text{asm}}}{\alpha_{\text{hub}}\,d}$


## Problems with fresh numbers

### TO1

Clearance fit. Hole: 80.000 to 80.046 mm. Shaft: 79.910 to 79.940 mm.

> [!question]- Part 1. Find the maximum clearance.
> **Hint**
>
> Largest hole minus smallest shaft.
>
> **Work**
>
> $C_{max} = 80.046 - 79.910 = 0.136$ mm
>
> **Answer:** $C_{max} = 0.1360$ mm

> [!question]- Part 2. Find the minimum clearance (allowance).
> **Hint**
>
> Smallest hole minus largest shaft.
>
> **Work**
>
> $C_{min} = 80.000 - 79.940 = 0.060$ mm
>
> **Answer:** $C_{min} = 0.06000$ mm

### TO2

Interference fit. Hole: 30.000 to 30.025 mm. Shaft: 30.026 to 30.042 mm.

> [!question]- Part 1. Find the maximum interference.
> **Hint**
>
> Largest shaft minus smallest hole.
>
> **Work**
>
> $I_{max} = 30.042 - 30.000 = 0.042$ mm
>
> **Answer:** $I_{max} = 0.04200$ mm

> [!question]- Part 2. Find the minimum interference.
> **Hint**
>
> Smallest shaft minus largest hole.
>
> **Work**
>
> $I_{min} = 30.026 - 30.025 = 0.001$ mm
>
> **Answer:** $I_{min} = 0.001000$ mm

### TO3

Transition fit. Hole: 30.000 to 30.030 mm. Shaft: 30.002 to 30.018 mm.

> [!question]- Part 1. Find the maximum clearance.
> **Hint**
>
> Largest hole minus smallest shaft.
>
> **Work**
>
> $C_{max} = 30.030 - 30.002 = 0.028$ mm
>
> **Answer:** $C_{max} = 0.02800$ mm

> [!question]- Part 2. Find the maximum interference.
> **Hint**
>
> Largest shaft minus smallest hole.
>
> **Work**
>
> $I_{max} = 30.018 - 30.000 = 0.018$ mm
>
> **Answer:** $I_{max} = 0.01800$ mm

### TO4

5 plates, each $10 \pm 0.2$ mm thick, are stacked.

> [!question]- Part 1. Find the largest and smallest stack.
> **Hint**
>
> Tolerances add: sum of basic sizes ± sum of tolerances.
>
> **Work**
>
> Largest: $5(10 + 0.2) = 51.00$ mm; smallest: $5(10 - 0.2) = 49.00$ mm
>
> **Answer:** $max = 51.00$ mm; $min = 49.00$ mm

### TO5

A steel bearing is pressed into an aluminium housing at a fit diameter of 40 mm. $\alpha_{Al} = 23 \times 10^{-6}$ /°C, $\alpha_{steel} = 12 \times 10^{-6}$ /°C. The assembly warms from 20 °C to 100 °C.

> [!question]- Part 1. By how much is the interference reduced?
> **Hint**
>
> $\Delta = (\alpha_{Al} - \alpha_{steel})\,d\,\Delta T$
>
> **Work**
>
> $\Delta = 11 \times 10^{-6} \times 40 \times (100 - 20) = 0.0352$ mm
>
> **Answer:** $\Delta = 0.03520$ mm

### TO6

A steel gear hub ($\alpha = 12 \times 10^{-6}$ /°C) is shrink-fitted onto a 40 mm steel shaft with a maximum interference of 0.042 mm at 20 °C. An assembly clearance of 0.015 mm is required.

> [!question]- Part 1. Find the required heating temperature of the hub.
> **Hint**
>
> $T_{\text{heat}} = 20 + (I_{\max} + c_{\text{asm}}) / (\alpha d)$
>
> **Work**
>
> $\Delta d = 0.042 + 0.015 = 0.057$ mm; $\Delta T = 0.057 / (12 \times 10^{-6} \times 40) = 118.8$ °C; $T_{\text{heat}} = 20 + 118.8 = 138.8$ °C
>
> **Answer:** $T_{\text{heat}} = 138.8$ °C


## Terms

> [!question]- TOT1. Define or state: Nominal size.
> **Nominal size** is the size used for general identification, such as a "1/2 inch" pipe. It is often a name only, not the exact dimension.

> [!question]- TOT2. Define or state: Basic size.
> **Basic size** is the exact theoretical size from which the limits of variation are derived. On a diagram it is the **zero line**.

> [!question]- TOT3. Define or state: Actual size.
> **Actual size** is the measured dimension of the finished part.

> [!question]- TOT4. Define or state: Deviation.
> **Deviation** is the algebraic difference between a size (actual, maximum or minimum) and the basic size. The **upper deviation** belongs to the maximum limit and the **lower deviation** to the minimum limit. A deviation has a sign.

> [!question]- TOT5. Define or state: Limits of size.
> **Limits of size** are the two extreme permissible sizes between which the actual size must lie: the **upper (maximum) limit** and the **lower (minimum) limit**.

> [!question]- TOT6. Define or state: Tolerance.
> **Tolerance** is the total permissible variation in size.
>
> Formula: $\text{Tolerance} = \text{Upper limit} - \text{Lower limit}$

> [!question]- TOT7. Define or state: Allowance.
> **Allowance** is the **intentional** difference between the maximum material limits of two mating parts: the largest shaft and the smallest hole.
>
> Formula: $\text{Allowance} = \text{Lower limit of hole} - \text{Upper limit of shaft}$

> [!question]- TOT8. Define or state: Maximum material condition (MMC).
> **Maximum material condition** is the condition in which a part contains the most material its limits permit.

> [!question]- TOT9. Define or state: Fit.
> **Fit** is the relationship that results from the difference in size between two mating parts before assembly.

> [!question]- TOT10. Define or state: International Tolerance (IT) grade.
> An **IT grade** is one of a standard series of numbers, IT01, IT0, IT1 up to IT18, that fixes the magnitude of the tolerance for a given size range.

> [!question]- TOT11. Define or state: Selective assembly.
> **Selective assembly** is the practice of making parts to wide, inexpensive tolerances, measuring every part, sorting the parts into groups by actual size, and assembling each part with a mate from the matching group.

> [!question]- TOT12. Define or state: GD&T.
> **Geometric dimensioning and tolerancing** is a system of symbols and rules that describes the nominal geometry of a part and its allowable geometric variation.
>
> Standards: **ASME Y14.5** and **ISO 1101**.

> [!question]- TOT13. Define or state: Datum.
> A **datum** is a reference plane, axis or point from which a geometric tolerance is measured. Form tolerances need none; orientation, location and runout tolerances do.


## Theory check

> [!question]- TOC1. A hole is dimensioned 25.000 to 25.021 mm and its shaft 24.980 to 24.993 mm. Find the tolerance on each, the allowance, and the type of fit.
> Hole tolerance $25.021 - 25.000 = 0.021$ mm. Shaft tolerance $24.993 - 24.980 = 0.013$ mm. Allowance $=$ smallest hole $-$ largest shaft $= 25.000 - 24.993 = 0.007$ mm, positive, so a clearance fit. Maximum clearance $25.021 - 24.980 = 0.041$ mm.

> [!question]- TOC2. Is $30^{+0.02}_{-0.01}$ a unilateral or a bilateral tolerance, and what is its tolerance?
> Bilateral: variation is allowed on both sides of the basic size, although not equally. Tolerance $= 0.02 - (-0.01) = 0.03$ mm.

> [!question]- TOC3. For a shaft, is the maximum material condition the upper or the lower limit? For a hole?
> Shaft: upper limit, because the largest shaft has the most material. Hole: lower limit, because the smallest hole leaves the most material in the part.

> [!question]- TOC4. In 80 G7/h6, which system is used, which part has the closer tolerance, and what kind of fit results?
> Shaft-basis, because the shaft is h (upper limit at the basic size) and the hole letter is not H. The shaft has the closer tolerance, IT6 against IT7. G is on the clearance side, so it is a clearance (sliding) fit, the shaft-basis counterpart of H7/g6.

> [!question]- TOC5. Why is the hole-basis system preferred?
> Holes are made with fixed-size tools (drills, reamers, broaches), while a shaft diameter is freely adjustable on a lathe. Holding the hole to one standard size and varying the shaft needs fewer special tools.

> [!question]- TOC6. A calculation for a supposed clearance fit gives a minimum clearance of −0.004 mm and a maximum clearance of +0.030 mm. What kind of fit is it?
> A transition fit. The negative value is a maximum interference of 0.004 mm; the fit can come out either way.

> [!question]- TOC7. A shaft is within its diameter limits at every cross-section but will not pass through two aligned bearings. Which kind of tolerance was missing from the drawing?
> A geometric (form) tolerance, here straightness of the axis. Size limits control diameter only, not shape.

> [!question]- TOC8. Four spacers of $12.5 \pm 0.05$ mm are stacked. What are the limits of the stack?
> $4 \times 12.5 = 50$ mm, with tolerances adding: $50 \pm 0.20$ mm, that is 49.80 to 50.20 mm.
