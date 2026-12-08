---
type: drill-set
generated: drill_to_md
drill: md2-welded-joints
area: Machine Design, Materials and Shop Practice
subject: Machine Design 2
semester: 4th Year - 2nd Semester
topic: "Khurmi Ch. 10 Welded Joints"
companion: "[[Welded Joints]]"
board-subject: MD
tags:
  - drill
---
# Welded Joints - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Welded Joints]].

## Formulas from memory

> [!question]- WJF1. Throat thickness of a fillet weld
> $t = 0.707s$

> [!question]- WJF2. Double transverse fillet strength
> $P = 1.414sl\sigma_t$

> [!question]- WJF3. Double parallel fillet strength
> $P = 1.414sl\tau$

> [!question]- WJF4. Butt weld strength
> $P = tl\sigma_t$; double-V $(t_1 + t_2)l\sigma_t$

> [!question]- WJF5. Circular fillet weld in torsion
> $\tau = 2.83T/(\pi s d^2)$

> [!question]- WJF6. Circular fillet weld in bending
> $\sigma_b = 5.66M/(\pi s d^2)$

> [!question]- WJF7. Long fillet weld in torsion
> $\tau = 4.242T/(sl^2)$

> [!question]- WJF8. Combined bending and shear in a weld
> $\tau_{max} = \frac{1}{2}\sqrt{\sigma_b^2 + 4\tau^2}$

> [!question]- WJF9. Weld lengths on an unsymmetrical section
> $l_a = lb/(a + b)$, $l_b = la/(a + b)$

> [!question]- WJF10. Secondary shear in a twisted weld group
> $\tau_2 = Per_2/J$

> [!question]- WJF11. Stress concentration factors (fatigue)
> butt 1.2; transverse toe 1.5; parallel end 2.7; T-butt sharp 2.0

> [!question]- WJF12. Section modulus of a rectangular weld group (depth $b$ in bending plane, width $l$) welded all around
> $Z = t(bl + b^2/3)$ with $t = 0.707s$


## Problems with fresh numbers

### WJ1

A plate is joined by double parallel fillets of size 8 mm carrying 80 kN; allowable shear 55 MPa.

> [!question]- Part 1. Find the length of each weld, including 12.5 mm for start and stop.
> **Hint**
>
> $P = 1.414sl\tau$
>
> **Work**
>
> $l = 128.6$ mm; plus 12.5: 141.1 mm
>
> **Answer:** $l = 141.1$ mm

### WJ2

A plate 75 mm wide and 15 mm thick is joined by one transverse fillet and two parallel fillets, all of size 15 mm. $\sigma_t$ = 70, $\tau$ = 56 MPa; design for the full plate strength, static load.

> [!question]- Part 1. Find the load carried by the transverse weld.
> **Hint**
>
> $l_1 = b - 12.5$; $P_1 = 0.707sl_1\sigma_t$
>
> **Work**
>
> $P = 78,750$ N; $P_1 = 46,397$ N
>
> **Answer:** $P_1 = 46,397$ N

> [!question]- Part 2. Find the length of each parallel fillet, with 12.5 mm added.
> **Hint**
>
> $l_2 = (P - P_1)/(1.414s\tau) + 12.5$
>
> **Work**
>
> $l_2 = 39.7$ mm
>
> **Answer:** $l_2 = 39.74$ mm

### WJ3

A solid shaft 60 mm in diameter is welded all round to a plate by a 10 mm fillet. Allowable shear in the weld 80 MPa.

> [!question]- Part 1. Find the largest torque the weld can carry.
> **Hint**
>
> $\tau = 2.83T/(\pi s d^2)$
>
> **Work**
>
> $T = 80\pi(10)(60)^2/2.83 = 3.197$ kN·m
>
> **Answer:** $T = 3.197$ kN·m

### WJ4

A bracket is welded by two fillets each 40 mm long and carries 3 kN at 120 mm (load in the plane of bending). Allowable shear 25 MPa.

> [!question]- Part 1. Find the weld size.
> **Hint**
>
> $\tau = P/(1.414sl)$; $\sigma_b = 4.242Pe/(sl^2)$; $\tau_{max} = \frac{1}{2}\sqrt{\sigma_b^2 + 4\tau^2}$
>
> **Work**
>
> $\tau_{max} = 480.2/s$; $s = 19.21$ mm
>
> **Answer:** $s = 19.21$ mm

### WJ5

A 200 × 150 × 10 mm angle (the 200 mm leg against the plate) carries 200 kN through its centroid. It is held by two single parallel fillets of 10 mm; $\tau$ = 75 MPa.

> [!question]- Part 1. Find the total weld length.
> **Hint**
>
> $P = 0.707sl\tau$
>
> **Work**
>
> $l = 377.2$ mm
>
> **Answer:** $l = 377.2$ mm

> [!question]- Part 2. Find the weld length on the edge farther from the centroid.
> **Hint**
>
> centroid 60.9 mm from the bottom; $l_a = lb/(a + b)$
>
> **Work**
>
> $l_a = 114.8$ mm, $l_b = 262.4$ mm
>
> **Answer:** $l_a = 114.8$ mm

### WJ6

A bracket is welded by two horizontal fillets, each 50 mm long and 80 mm apart. A load of 15 kN acts 100 mm from the weld centroid in the plane of the welds. $\tau$ = 80 MPa.

> [!question]- Part 1. Find the weld size.
> **Hint**
>
> $J = t l(3b^2 + l^2)/6$; $\cos\theta = (l/2)/r_2$
>
> **Work**
>
> $\tau_1 = 212.2/s$, $\tau_2 = 553.4/s$; $s = 8.62$ mm
>
> **Answer:** $s = 8.622$ mm

### WJ7

A rectangular bar 180 mm deep and 100 mm wide is welded all around to a rigid support and carries a vertical load of 20 kN at 600 mm from the support. Permissible maximum shear stress is 70 MPa.

> [!question]- Part 1. Find the required fillet weld size $s$.
> **Hint**
>
> $A = 0.707s(2b + 2l)$; $Z = 0.707s(bl + b^2/3)$; $\tau_{\max} = \frac{1}{2}\sqrt{\sigma_b^2 + 4\tau^2}$
>
> **Work**
>
> $\tau = 50.52/s$, $\sigma_b = 589.3/s$, $\tau_{\max} = 299.0/s$; $s = 4.27$ mm
>
> **Answer:** $s = 4.271$ mm


## Terms

> [!question]- WJT1. Thermit welding
> Iron oxide and aluminium ignited to molten iron poured round the joint; low residual stress.

> [!question]- WJT2. Arc crater
> Small depression formed in the base metal under the arc.

> [!question]- WJT3. Shielded arc welding
> Arc welding with coated electrodes whose coating gives a gas shield against oxygen and nitrogen.

> [!question]- WJT4. Throat of a fillet
> Perpendicular from the root to the hypotenuse, $0.707s$.

> [!question]- WJT5. Forge welding
> Heating and hammering; resistance welding (spot, seam, projection, upset, flash) is a form of it.

> [!question]- WJT6. Reinforcement
> Extra weld metal, about 10% of plate thickness, beyond the triangle.

> [!question]- WJT7. AWS electrode code E6010
> E = electrode; 60 = 60 ksi minimum tensile strength; 10 = welding position, polarity, and coating type.


## Theory check

> [!question]- WJQ1. Why is a single transverse fillet joint weak?
> The unwelded plate edge can buckle or warp.

> [!question]- WJQ2. Main disadvantages of welding?
> Distortion and residual stresses, skilled labour, cracking risk, harder inspection.

> [!question]- WJQ3. Ratio of parallel to transverse fillet strength in shear?
> About 0.85 (planes at 45° and 67.5°).

> [!question]- WJQ4. Edges of a butt joint for 5 to 12.5 mm plate?
> Bevelled to a V or U groove; below 5 mm no bevel needed.

> [!question]- WJQ5. Why combine eccentric weld stresses as vectors in Case 2?
> Both primary and secondary stresses are shears in the plane of the weld.
