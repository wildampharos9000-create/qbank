---
type: drill-set
generated: drill_to_md
drill: md1-keys
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Machine Design 1
semester: 4th Year - 1st Semester
topic: "Lesson 04 Keys and Couplings"
companion: "[[Keys and Couplings]]"
tags:
  - drill
---
# Keys and Couplings - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Keys and Couplings]].

## Formulas from memory

> [!question]- KEF1. Keys: Force on the key
> $F = 2T/D$

> [!question]- KEF2. Keys: Shear
> $T = S_s\,w\,L\,(D/2)$; $S_s = 2T/(wLD)$

> [!question]- KEF3. Keys: Crushing
> $T = S_c\,(h/2)\,L\,(D/2)$; $S_c = 4T/(hLD)$

> [!question]- KEF4. Keys: Splines in shear
> $S_s = 2T/(wLDN_t)$

> [!question]- KEF5. Keys: Square key
> $w = h = D/4$; $S_c = 2S_s$

> [!question]- KEF6. Keys: Shaft strength factor
> $e = 1 - 0.2(w/d) - 1.1(h/d)$, $h$ = keyway depth $= t/2$

> [!question]- KEF7. Keys: Torque of a keyed shaft
> $T = e\,(\pi/16)\,S_s\,d^3$

> [!question]- KEF8. Muff coupling: Sleeve
> $D = 2d + 13\ \text{mm}$; $L = 3.5d$

> [!question]- KEF9. Muff coupling: Sleeve stress
> $\tau_c = 16TD/[\pi(D^4 - d^4)]$

> [!question]- KEF10. Muff coupling: Key length per shaft
> $l = L/2$

> [!question]- KEF11. Flange coupling: Proportions
> $D = 2d$; $L = 1.5d$; $D_1 = 3d$; $D_2 = 4d$; $t_f = 0.5d$; $t_p = 0.25d$

> [!question]- KEF12. Flange coupling: Hub
> $T = (\pi/16)\,\tau_c\,(D^4 - d^4)/D$

> [!question]- KEF13. Flange coupling: Flange
> $T = (\pi D^2/2)\,\tau_c\,t_f$

> [!question]- KEF14. Flange coupling: Bolts, shear
> $T = n\,(\pi/4)\,d_1^2\,\tau_b\,(D_1/2)$

> [!question]- KEF15. Flange coupling: Bolts, crushing
> $T = n\,d_1\,t_f\,\sigma_{cb}\,(D_1/2)$

> [!question]- KEF16. Flange coupling: Design torque
> $T_{max} = T_{mean} \times SF$

> [!question]- KEF17. Keys: Equal-strength square key length (same steel as unkeyed shaft)
> $L = (\pi/2)D \approx 1.571D$ (with ASME 25% keyway reduction $e = 0.75$: $L = 1.178D$)

> [!question]- KEF18. Flange coupling: Standard bolt count schedule $n$
> $n = 3$ for $d \le 40$ mm; $n = 4$ for $40 < d \le 100$ mm; $n = 6$ for $100 < d \le 180$ mm

> [!question]- KEF19. Rigidity-governed shaft diameter for $1^\circ$ twist in $20d$
> $d = \sqrt[3]{\dfrac{32(20)T}{\pi G (\pi/180)}}$ (compare with strength diameter and use the larger)


## Problems with fresh numbers

### KE1

A rectangular key 12 mm wide and 10 mm thick is fitted to a 40 mm shaft. Shearing and crushing stresses for the key are 42 MPa and 70 MPa. The key must carry the full torque of the shaft, whose allowable shear stress is 42 MPa.

> [!question]- Part 1. Find the torque the shaft can transmit.
> **Hint**
>
> $T = (\pi/16)\tau d^3$
>
> **Work**
>
> $T = 527,788$ N·mm
>
> **Answer:** $T = 527,788$ N·mm

> [!question]- Part 2. Find the key length for shear and for crushing.
> **Hint**
>
> $T = l\,w\,\tau\,d/2$; $T = l\,(t/2)\,\sigma_c\,d/2$
>
> **Work**
>
> Shear: $l = 52.36$ mm; crushing: $l = 75.40$ mm; use the larger, $75.40$ mm
>
> **Answer:** $l_{shear} = 52.36$ mm; $l_{crush} = 75.40$ mm

### KE2

A 70 mm shaft transmits 1000 N·m through a key 16 mm wide, 12 mm thick and 110 mm long.

> [!question]- Part 1. Find the shear stress in the key.
> **Hint**
>
> $S_s = 2T/(wLD)$
>
> **Work**
>
> $S_s = 2(1000 \times 10^3)/(16 \times 110 \times 70) = 16.2$ MPa
>
> **Answer:** $S_s = 16.23$ MPa

> [!question]- Part 2. Find the crushing stress in the key.
> **Hint**
>
> $S_c = 4T/(hLD)$
>
> **Work**
>
> $S_c = 4(1000 \times 10^3)/(12 \times 110 \times 70) = 43.3$ MPa
>
> **Answer:** $S_c = 43.29$ MPa

### KE3

A keyway 12 mm wide and 4 mm deep is cut in a 40 mm shaft whose allowable shear stress is 56 MPa.

> [!question]- Part 1. Find the shaft strength factor.
> **Hint**
>
> $e = 1 - 0.2(w/d) - 1.1(h/d)$
>
> **Work**
>
> $e = 1 - 0.2(12/40) - 1.1(4/40) = 0.8300$
>
> **Answer:** $e = 0.8300$

> [!question]- Part 2. Find the torque the keyed shaft can carry.
> **Hint**
>
> $T = e(\pi/16)\tau d^3$
>
> **Work**
>
> $T = 584.1$ N·m
>
> **Answer:** $T = 584.1$ N·m

### KE4

A flange coupling transmits 800 N·m through 4 bolts on a 105 mm bolt circle. The allowable shear stress of the bolts is 40 MPa.

> [!question]- Part 1. Find the required bolt diameter.
> **Hint**
>
> $T = n(\pi/4)d_1^2\tau_b(D_1/2)$
>
> **Work**
>
> $d_1 = \sqrt{800 \times 10^3/[4(\pi/4)(40)(105/2)]} = 11.01$ mm
>
> **Answer:** $d_1 = 11.01$ mm

### KE5

A flange coupling hub of 100 mm outside diameter has a flange 11 mm thick, in cast iron with an allowable shear stress of 15 MPa.

> [!question]- Part 1. Find the torque the flange can carry in shear at the hub.
> **Hint**
>
> $T = (\pi D^2/2)\tau_c t_f$
>
> **Work**
>
> $T = (\pi \times 100^2/2)(15)(11) = 2,591.8$ N·m
>
> **Answer:** $T = 2,591.8$ N·m

### KE6

Two shafts are joined by a muff coupling transmitting 30 kW at 350 rpm. The allowable shear stress of the shafts is 40 MPa.

> [!question]- Part 1. Find the torque and the minimum shaft diameter.
> **Hint**
>
> $T = 60P/(2\pi N)$; $d = \sqrt[3]{16T/(\pi\tau)}$
>
> **Work**
>
> $T = 818.51$ N·m
>
> $d = 47.1$ mm. The sleeve then has $D = 2d + 13$ mm and $L = 3.5d$ on the adopted shaft size.
>
> **Answer:** $T = 818.51$ N·m; $d = 47.06$ mm

### KE7

A 45 mm splined shaft transmits 1200 N·m through 10 integral splines, each 10 mm wide and 80 mm long.

> [!question]- Part 1. Find the shear stress in the splines.
> **Hint**
>
> $S_s = 2T/(w L D N_t)$
>
> **Work**
>
> $S_s = 2(1200 \times 10^3)/(10 \times 80 \times 45 \times 10) = 6.7$ MPa
>
> **Answer:** $S_s = 6.667$ MPa

### KE8

A protective flange coupling transmits 25 kW at 900 rpm with a service factor of 1.5. The shaft diameter is 35 mm (standard proportions $D_1 = 3d$, $t_f = 0.5d$) and the coupling uses 4 bolts with an allowable shear stress of 50 MPa.

> [!question]- Part 1. Find the design torque $T_{\max}$.
> **Hint**
>
> $T_{\text{mean}} = 60P/(2\pi N)$; $T_{\max} = T_{\text{mean}} \times SF$
>
> **Work**
>
> $T_{\text{mean}} = 265.26$ N·m
>
> $T_{\max} = 265.26 \times 1.5 = 397.89$ N·m
>
> **Answer:** $T_{\max} = 397.89$ N·m

> [!question]- Part 2. Find the required bolt diameter $d_1$ from shear.
> **Hint**
>
> $T_{\max} = n(\pi/4)d_1^2\tau_b(D_1/2)$ with $D_1 = 3d$
>
> **Work**
>
> $D_1 = 3(35) = 105$ mm
>
> $d_1 = \sqrt{397.89 \times 10^3/[4(\pi/4)(50)(105/2)]} = 6.95$ mm
>
> **Answer:** $d_1 = 6.946$ mm

> [!question]- Part 3. Find the bolt crushing stress at the calculated $d_1$.
> **Hint**
>
> $\sigma_{cb} = T_{\max}/[n\,d_1\,t_f\,(D_1/2)]$ with $t_f = 0.5d$
>
> **Work**
>
> $t_f = 0.5(35) = 17.5$ mm
>
> $\sigma_{cb} = 397.89 \times 10^3/[4(6.95)(17.5)(105/2)] = 15.59$ MPa
>
> **Answer:** $\sigma_{cb} = 15.59$ MPa


## Terms

> [!question]- KET1. Define or state: Key.
> A **key** is a temporary fastening inserted **parallel to the axis of the shaft**, between the shaft and the hub. It prevents relative rotation between the two, so that the full torque is transmitted.

> [!question]- KET2. Define or state: Keyway.
> A **keyway** is the slot cut in the shaft and in the hub to receive the key. The slot in the shaft is also called the keyseat.

> [!question]- KET3. Define or state: Coupling.
> A **coupling** is a mechanical device that connects two shafts together at their ends.

> [!question]- KET4. Define or state: Sunk key.
> A **sunk key** sits half in the keyway of the shaft and half in the keyway of the hub.

> [!question]- KET5. Define or state: Saddle key.
> A **saddle key** has a keyway **in the hub only**. Its underside is curved to sit on the plain surface of the shaft.

> [!question]- KET6. Define or state: Spline.
> **Splines** are several keys machined **integral with the shaft**, fitting into matching grooves in the hub. They are used when the torque is too high for a single key.

> [!question]- KET7. Define or state: Shear of a key.
> $T = S_s\,w\,L\,\dfrac{D}{2}$, so $S_s = \dfrac{2T}{w\,L\,D}$

> [!question]- KET8. Define or state: Crushing of a key.
> $T = S_c\,\dfrac{h}{2}\,L\,\dfrac{D}{2}$, so $S_c = \dfrac{4T}{h\,L\,D}$

> [!question]- KET9. Define or state: Shaft strength factor.
> The **shaft strength factor** $e$ is the ratio of the torsional strength of the shaft with a keyway to that of the same shaft without one (H. F. Moore's formula).
>
> Formula: $e = 1 - 0.2\left(\dfrac{w}{d}\right) - 1.1\left(\dfrac{h}{d}\right)$

> [!question]- KET10. Define or state: Protective-type flange coupling.
> In a **protective-type** flange coupling the bolt heads and nuts are recessed inside a projecting rim on each flange, so that they cannot catch a worker's clothing.

> [!question]- KET11. Define or state: Kennedy (tangent) key.
> A **Kennedy (tangent) key** is a pair of tapered square keys placed 90° apart with their diagonals nearly circumferential, carrying heavy reversing loads in compression.

> [!question]- KET12. Define or state: Compression (split-cone) coupling.
> A **compression coupling** draws two split tapered cones together with bolts so their wedging action grips both shafts tightly.

> [!question]- KET13. Distinguish a coupling from a clutch.
> A **coupling** makes a permanent or semi-permanent shaft connection; a **clutch** allows rapid engagement and disengagement at the operator's will.


## Theory check

> [!question]- KEC1. A 60 mm shaft transmits 1500 N·m through a key 18 mm wide, 11 mm thick and 90 mm long. Find the shear and crushing stresses in the key.
> $S_s = 2T/(wLD) = 2(1\,500\,000)/[(18)(90)(60)] = 30.9\ \text{MPa}$. $S_c = 4T/(hLD) = 4(1\,500\,000)/[(11)(90)(60)] = 101\ \text{MPa}$.

> [!question]- KEC2. Why is half the key thickness used in the crushing formula?
> Half of the key lies in the shaft and half in the hub. The force is passed on through the side face of each half, so the bearing area on either part is $(h/2) \times L$.

> [!question]- KEC3. A key material has an allowable crushing stress equal to twice its allowable shear stress. Which key cross-section is equally strong in both modes?
> A square key. $S_c/S_s = 2w/h$, which equals 2 when $w = h$.

> [!question]- KEC4. A shaft carries 2000 N·m through 6 splines, each 8 mm wide and 60 mm long, on a 50 mm shaft. Find the shear stress in the splines.
> $S_s = 2T/(wLDN_t) = 2(2\,000\,000)/[(8)(60)(50)(6)] = 27.8\ \text{MPa}$.

> [!question]- KEC5. Which coupling suits each case: (a) two shafts parallel but offset by a small amount, (b) two shafts meeting at an angle, (c) a drive with shock loading and slight misalignment?
> (a) Oldham coupling. (b) Universal (Hooke's) joint. (c) Bushed-pin flexible coupling.

> [!question]- KEC6. Which key transmits torque by friction alone, and which suits a tapered shaft?
> The saddle key works by friction only and is limited to light loads. The Woodruff key tilts in its seat to align with the hub and suits tapered shafts.

> [!question]- KEC7. A keyway 12 mm wide and 4 mm deep is cut in a 40 mm shaft. By what fraction is the torsional strength reduced?
> $e = 1 - 0.2(12/40) - 1.1(4/40) = 1 - 0.06 - 0.11 = 0.83$. The strength is reduced by 17 %.

> [!question]- KEC8. A shaft transmits 90 kW at 250 rpm. The allowable shear stress is 40 MPa and the twist must not exceed 1° in 20 diameters. Taking $G = 84\ \text{GPa}$, find the diameter.
> $T = 60(90\,000)/(2\pi \times 250) = 3437.7\ \text{N·m}$. Strength: $d = \sqrt[3]{16(3\,437\,700)/(\pi \times 40)} = 75.9\ \text{mm}$. Rigidity, with $L = 20d$ and $\theta = \pi/180$: $d^3 = \dfrac{32\,T(20)}{\pi G\theta} = \dfrac{32(3\,437\,700)(20)}{\pi(84\,000)(0.017\,453)}$, so $d = 78.2\ \text{mm}$. Rigidity governs; use 80 mm.

> [!question]- KEC9. Why are sunk keys normally made of mild steel rather than hardened alloy steel?
> A mild steel key acts as a sacrificial mechanical fuse that shears during a jam or overload before the expensive shaft or gear hub is damaged.

> [!question]- KEC10. What is the purpose of the spigot-and-recess feature on the mating faces of a rigid flange coupling?
> The circular projection (spigot) on one flange nests into the recess on the mating flange to hold both shafts concentric so the bolts carry shear rather than radial alignment loads.
