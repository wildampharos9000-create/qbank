---
type: drill-set
generated: drill_to_md
drill: ppe-foundations-alco
area: Power and Industrial Plant Engineering (PIPE)
subject: Power Plant Engineering
semester: 4th Year - 1st Semester
topic: "9.15 Machine Foundations (ALCO additions)"
companion: "[[Machine Foundations]]"
tags:
  - drill
---
# Machine Foundations, ALCO board problems - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Machine Foundations]].

## Formulas from memory

> [!question]- MFF1. Foundation weight, empirical coefficient
> $W_f = e\,W_e\sqrt{N}$, $N$ in rpm; $e = 0.11$ if not given

> [!question]- MFF2. Base area from the soil
> $A = (W_e + W_f)(0.00981)/S_b$ with weights in kg and $S_b$ in kPa

> [!question]- MFF3. Materials per cubic yard of 1 : 2 : 4 concrete
> 6 sacks of cement, 0.44 yd³ of sand, 0.88 yd³ of stone

> [!question]- MFF4. Volume conversions
> 1 m³ = 1.308 yd³ (= $3.281^3/27$); 1 yd³ = 27 ft³

> [!question]- MFF5. Engine weight from the soil and the foundation multiple
> $W_e(1 + k) = S_bA/g$, with $W_f = kW_e$

> [!question]- MFF6. Steel reinforcement
> 1/2 % to 1 % of the foundation weight

> [!question]- MFF7. Trapezoidal cross-section
> $A = (b_1 + b_2)h/2$; $V = AL$

> [!question]- MFF8. Foundation plan dimensions from bedplate and clearance
> $L = L_B + 2c$, $a = w + 2c$ ($c = 150\text{ to }300\text{ mm}$; $120\text{ to }300\text{ mm}$ in theory keys)

> [!question]- MFF9. Lower width from soil bearing capacity and factor of safety
> $b = \dfrac{FS(W_m + W_f)}{S_b L}$ ($FS = 5$); if $b < a$, set $b = a$ (rectangular section)

> [!question]- MFF10. Foundation depth from trapezoidal volume and from engine stroke
> $h = \dfrac{2V_f}{(a+b)L}$ (rectangle: $V_f/(aL)$); stroke rule: $3.2\text{ to }4.2 \times \text{stroke}$

> [!question]- MFF11. Anchor bolt and pipe sleeve rules
> $d \ge 12\text{ mm}$; embedment $\ge 30d$; pipe sleeve ID $\ge 3d$, length $\ge 18d$

> [!question]- MFF12. Cement bags by volume parts when cement density is given
> $V_c = V_f\dfrac{c}{c+s+g}$, $\text{bags} = \rho_c V_c / 40\text{ kg}$


## Problems with fresh numbers

### MFN1

Find the base area of the foundation of an engine of 9000 kg running at 1200 rpm. The soil bearing capacity is 47.867 kPa (used directly, no factor of safety); $e$ = 0.11.

> [!question]- Part 1. Find the foundation weight.
> **Hint**
>
> $W_f = eW_e\sqrt N$
>
> **Work**
>
> $W_f = 0.11(9000)\sqrt{ 1200 } = 34,295$ kg
>
> **Answer:** $W_f = 34,295$ kg

> [!question]- Part 2. Find the base area.
> **Hint**
>
> $A = (W_e + W_f)(0.00981)/S_b$
>
> **Work**
>
> $A = 8.87$ m²
>
> **Answer:** $A = 8.873$ m²

### MFN2

A foundation measures 3 m × 4 m × 5 m and is made of 1 : 2 : 4 concrete (per cubic yard: 6 sacks of cement, 0.44 yd³ of sand, 0.88 yd³ of stone).

> [!question]- Part 1. Find the volume in cubic yards.
> **Hint**
>
> $m^3 \times 3.281^3/27$
>
> **Work**
>
> $V = 60$ m³ $= 78.49$ yd³
>
> **Answer:** $V = 78.49$ yd³

> [!question]- Part 2. Find the stone needed in cubic yards.
> **Hint**
>
> 0.88 yd³ per yd³
>
> **Work**
>
> stone $= 69.1$ yd³
>
> **Answer:** $stone = 69.07$ yd³

> [!question]- Part 3. Find the sacks of cement.
> **Hint**
>
> 6 sacks per yd³
>
> **Work**
>
> cement $= 471$ sacks
>
> **Answer:** $sacks = 470.9$ sacks

### MFN3

A foundation measures 8 ft × 10 ft × 18 ft. Find the number of sacks of cement for a 1 : 2 : 4 mixture, at 6 sacks per cubic yard of concrete.

> [!question]- Part 1. Find the sacks of cement.
> **Hint**
>
> ft³/27 = yd³
>
> **Work**
>
> $V = 53.33$ yd³; sacks $= 320$
>
> **Answer:** $sacks = 320.0$ sacks

### MFN4

A foundation has a trapezoidal cross-section with parallel sides 2 m and 3.5 m, height 1.8 m and length 5 m. It is made of 1 : 2 : 4 concrete at 0.44 yd³ of sand per cubic yard of concrete.

> [!question]- Part 1. Find the volume in m³ and in yd³.
> **Hint**
>
> $A = (b_1 + b_2)h/2$
>
> **Work**
>
> $A = 4.950$ m²; $V = 24.75$ m³ $= 32.38$ yd³
>
> **Answer:** $V = 24.75$ m³

> [!question]- Part 2. Find the sand in cubic yards.
> **Hint**
>
> 0.44 yd³ per yd³
>
> **Work**
>
> sand $= 14.25$ yd³
>
> **Answer:** $sand = 14.25$ yd³

### MFN5

A foundation weighs 3 times the engine. The safe bearing pressure of the soil is 50 kPa and the foundation base is 2.5 m × 4 m.

> [!question]- Part 1. Find the total load the soil carries, in kN.
> **Hint**
>
> $F = S_bA$
>
> **Work**
>
> $F = 500$ kN
>
> **Answer:** $F = 500.0$ kN

> [!question]- Part 2. Find the maximum engine mass in kg.
> **Hint**
>
> $W_e(1 + k) = F$; divide by 9.81
>
> **Work**
>
> $m_e = 12,742$ kg
>
> **Answer:** $m_e = 12,742$ kg

### MFN6

A rectangular foundation has a bed plate 5 ft × 10 ft with a uniform clearance of 1 ft each side and a height of 3 ft. Concrete is 2400 kg/m³ and the steel reinforcement is 0.01 of the foundation weight (1 ft = 0.3048 m).

> [!question]- Part 1. Find the foundation weight.
> **Hint**
>
> $V = (a + 2c)(b + 2c)h$, converted to m³
>
> **Work**
>
> $V = 7.136$ m³; $W = 17,126$ kg
>
> **Answer:** $W = 17,126$ kg

> [!question]- Part 2. Find the weight of the steel bars.
> **Hint**
>
> fraction times $W$
>
> **Work**
>
> steel $= 171.3$ kg
>
> **Answer:** $steel = 171.3$ kg

### MFN7

A machine foundation weighs 50000 kg and requires steel reinforcement equal to 0.75% of the foundation weight. The reinforcing bars have diameter 0.5 in, standard length 20 ft (240 in), and specific weight 0.283 lb/in³ (1 kg = 2.20462 lb).

> [!question]- Part 1. Find the required weight of steel reinforcement in kg.
> **Hint**
>
> $W_{SB} = (\text{fraction})\,W_f$
>
> **Work**
>
> $W_{SB} = (0.75/100)(50000) = 375.0$ kg
>
> **Answer:** $W_SB = 375.0$ kg

> [!question]- Part 2. Find the theoretical number of 20 ft steel bars (before rounding up).
> **Hint**
>
> $W_{\text{bar}} = (\pi/4)d^2 L (0.283)$; divide $W_{SB}$ in lb by $W_{\text{bar}}$
>
> **Work**
>
> $W_{\text{bar}} = 13.34$ lb; $n_{\text{bars}} = 826.7 / 13.34 = 61.99$ bars
>
> **Answer:** $n_bars = 61.99$ bars


## Terms

> [!question]- MFT1. Foundation
> A mass of concrete under a machine, heavy enough and wide enough to carry it and to damp vibration.

> [!question]- MFT2. Isolation gap
> At least 25 mm around the perimeter, separating the foundation from floor slabs and footings.

> [!question]- MFT3. Grout
> A thin mixture of 1 part cement to 1 part sand placed under the machine bed.

> [!question]- MFT4. Guyed stack
> Seldom more than 1.83 m in diameter and 30.48 m high; guys at about 60° to the stack, 120° apart in a set of three.

> [!question]- MFT5. Unit weight of the foundation in a board problem
> Weights in kg become forces by 0.00981 kN/kg.


## Theory check

> [!question]- MFQ1. How many times the machine weight should the foundation mass be?
> 3 to 5 times.

> [!question]- MFQ2. How much mass if the unbalanced forces can be calculated?
> 10 to 20 times the forces.

> [!question]- MFQ3. Where must the common center of gravity lie?
> Below the top of the foundation.

> [!question]- MFQ4. How long before a general machine is placed and run, and a diesel engine?
> General machine 7 days then 7 more; diesel engine 10 days then 10 more.

> [!question]- MFQ5. Steam turbine foundation: concrete mix, extra load, and unit pressure limit?
> 1 : 2 : 4; machine load plus 25 %; 17.62 kg/cm² on the reinforced concrete.

> [!question]- MFQ6. Diesel foundation: stone size and the wetting rule?
> 50 mm maximum stone; one pour; wet down twice daily until the forms come off on the 3rd or 4th day.

> [!question]- MFQ7. The key of ALCO No. 34 prints 9,736 kg. What is the correct engine mass?
> 9,786 kg; the key transposed two digits.
