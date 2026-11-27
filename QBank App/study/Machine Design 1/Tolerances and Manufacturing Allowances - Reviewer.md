---
type: reviewer
area: "Machine Design, Materials and Shop Practice"
subject: Machine Design 1
topic: "Limits, fits and tolerances"
lesson: "Lesson 02 Tolerance and Manufacturing Allowance"
drill: md1-tolerances
board-subject: MD
tags:
  - machine-design-1
  - reviewer
semester: 4th Year - 1st Semester
---
# Tolerances and Manufacturing Allowances - Reviewer

> [!abstract] What this lesson asks for
> - Terminology of limits and tolerance
> - Allowance and types of fit
> - Hole-basis and shaft-basis systems
> - ISO 286 designation and IT grades
> - Tolerance stack-up
> - Geometric dimensioning and tolerancing

Full treatment, derivations and every worked step: [[D5A.2 Tolerances and Manufacturing Allowances]].

## 1. Terms

- **Nominal size** is the size used for general identification, such as a "1/2 inch" pipe. It is often a name only, not the exact dimension.
- **Basic size** is the exact theoretical size from which the limits of variation are derived. On a diagram it is the **zero line**.
- **Actual size** is the measured dimension of the finished part.
- **Deviation** is the algebraic difference between a size (actual, maximum or minimum) and the basic size. The **upper deviation** belongs to the maximum limit and the **lower deviation** to the minimum limit. A deviation has a sign.
- **Limits of size** are the two extreme permissible sizes between which the actual size must lie: the **upper (maximum) limit** and the **lower (minimum) limit**.
- **Tolerance** is the total permissible variation in size. Formula: $\text{Tolerance} = \text{Upper limit} - \text{Lower limit}$
- **Allowance** is the **intentional** difference between the maximum material limits of two mating parts: the largest shaft and the smallest hole. Formula: $\text{Allowance} = \text{Lower limit of hole} - \text{Upper limit of shaft}$
- **Maximum material condition** is the condition in which a part contains the most material its limits permit.
- **Fit** is the relationship that results from the difference in size between two mating parts before assembly.
- An **IT grade** is one of a standard series of numbers, IT01, IT0, IT1 up to IT18, that fixes the magnitude of the tolerance for a given size range.
- **Selective assembly** is the practice of making parts to wide, inexpensive tolerances, measuring every part, sorting the parts into groups by actual size, and assembling each part with a mate from the matching group.
- **Geometric dimensioning and tolerancing** is a system of symbols and rules that describes the nominal geometry of a part and its allowable geometric variation.
- A **datum** is a reference plane, axis or point from which a geometric tolerance is measured. Form tolerances need none; orientation, location and runout tolerances do.

## 2. Formulas

| Quantity | Formula |
|---|---|
| Tolerance | Upper limit − Lower limit (always positive) |
| Upper deviation | Upper limit − Basic size |
| Lower deviation | Lower limit − Basic size |
| Allowance | Lower limit of hole − Upper limit of shaft |
| Maximum clearance | Upper limit of hole − Lower limit of shaft |
| Minimum clearance | Lower limit of hole − Upper limit of shaft |
| Maximum interference | Upper limit of shaft − Lower limit of hole |
| Minimum interference | Lower limit of shaft − Upper limit of hole |
| Check | (Max − min clearance) or (max − min interference) or (max clearance + max interference, transition) = hole tolerance + shaft tolerance |
| Worst-case stack-up | Sum of basic sizes ± sum of tolerances |
| Change of fit with temperature | $(\alpha_{\text{hole part}} - \alpha_{\text{shaft part}})\,d\,\Delta T$ added to the clearance |

![[14.2-03-limits-of-size.png|420]]
*Upper and lower limits of hole and shaft, tolerance of each, and the allowance between them. Slide 4.*

![[14.2-01-tolerance-zones-three-fits.png|420]]
*Tolerance zones of hole and shaft for clearance, transition and interference fits. Slide 7.*

![[14.2-19-tolerance-stack-up.png|420]]
*Stack-up: the tolerances of plates A to D add in the total width X. Slide 22.*

| Symbol in an ISO code | Meaning |
|---|---|
| Capital letter | Hole fundamental deviation (position of zone) |
| Lowercase letter | Shaft fundamental deviation |
| Number | IT grade (size of zone); lower is tighter |
| H | Hole with lower deviation zero (hole-basis) |
| h | Shaft with upper deviation zero (shaft-basis) |

![[14.2-12-hole-basis-and-shaft-basis.png|420]]
*Hole-basis system (hole fixed) and shaft-basis system (shaft fixed). Slide 13.*

![[14.2-14-fundamental-deviation-letters.png|420]]
*Fundamental deviation letters: where each tolerance zone sits against the basic size. Slide 17.*

## 3. Worked answers

- **Worked Example 1. Clearance fit, 60 H7/e7 (Exam Example):** Maximum clearance **0.120 mm**; minimum clearance (allowance) **0.060 mm**.
- **Worked Example 2. Interference fit, 40 H7/p6:** Maximum interference **0.042 mm**; minimum interference **0.001 mm**.
- **Worked Example 3. Transition fit, 50 H7/k6 (Exam Example):** Maximum clearance **0.023 mm**; maximum interference **0.018 mm**.
- **Worked Example 4. Tolerance stack-up of three plates:** **No.** The block is $60 \pm 0.3$ mm. Any block thicker than 60.2 mm does not enter the bracket; the largest overshoots by 0.1 mm.

## 4. Traps

1. **Tolerance has no sign.** Deviations do.
2. **Allowance is not tolerance.** Allowance is between two parts and is intentional; tolerance is on one part.
3. **Allowance is taken at maximum material condition:** smallest hole and largest shaft.
4. **MMC of a hole is its smallest size**, not its largest.
5. **Maximum clearance pairs the largest hole with the smallest shaft.** Pairing largest with largest is the commonest slip.
6. **A transition fit is asked for maximum clearance and maximum interference**, not maximum and minimum of one kind.
7. **Capital letter is the hole, lowercase is the shaft.**
8. **Lower IT number means tighter tolerance.** IT6 is finer than IT7.
9. **H hole: lower limit equals basic size. h shaft: upper limit equals basic size.**
10. **Holes A to H and shafts a to h are on the clearance side; P to ZC and p to zc on the interference side.**
11. **Hole-basis is the usual system** because holes are cut with fixed-size tools.
12. **Tolerances in a stack add;** they do not average out in a worst-case check.
13. **Unilateral means one direction only;** an unequal plus and minus is still bilateral.
14. **A warmer aluminium housing loosens a press fit on a steel part;** it does not tighten it.
15. **Form tolerances need no datum;** orientation, location and runout tolerances do.
16. **GD&T standards are ASME Y14.5 and ISO 1101; limits and fits are ISO 286.**
