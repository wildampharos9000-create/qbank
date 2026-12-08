---
type: drill-set
generated: drill_to_md
drill: md1-fasteners
area: Machine Design, Materials and Shop Practice
subject: Machine Design 1
semester: 4th Year - 1st Semester
topic: "Lesson 05 Screws and Fasteners"
companion: "[[Screws and Fasteners]]"
board-subject: MD
tags:
  - drill
---
# Screws and Fasteners - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Screws and Fasteners]].

## Formulas from memory

> [!question]- FAF1. Lead
> $l = \text{starts} \times p$

> [!question]- FAF2. Stress area
> $A_s = \dfrac{\pi}{4}\left(\dfrac{d_p + d_c}{2}\right)^2$; take from the table

> [!question]- FAF3. Tensile stress
> $\sigma_t = P/A_s$

> [!question]- FAF4. Initial tension, tight joint
> $P_i = 2840\,d$ N, $d$ in mm

> [!question]- FAF5. Tightening torque
> $T = 0.20\,F_i D$ dry; $0.15\,F_i D$ lubricated

> [!question]- FAF6. Thread shear, screw
> $\tau_s = P/(\pi d_c b n)$

> [!question]- FAF7. Thread shear, nut
> $\tau_n = P/(\pi d b n)$

> [!question]- FAF8. Thread crushing
> $\sigma_c = P/[\pi(d^2 - d_c^2)n]$ as printed

> [!question]- FAF9. Bending from misalignment
> $\sigma_b = xE/(2l)$

> [!question]- FAF10. Combined, shear
> $\tau_{max} = \tfrac{1}{2}\sqrt{\sigma_t^2 + 4\tau^2}$

> [!question]- FAF11. Combined, tensile
> $\sigma_{t(max)} = \sigma_t/2 + \tfrac{1}{2}\sqrt{\sigma_t^2 + 4\tau^2}$

> [!question]- FAF12. Resultant bolt load
> $P = P_1 + KP_2$

> [!question]- FAF13. Joint constant
> $K = a/(1 + a) = k_b/(k_b + k_m)$

> [!question]- FAF14. Coupling bolts
> $T = F \times R \times n$

> [!question]- FAF15. BSW
> 55°

> [!question]- FAF16. BA
> 47.5°

> [!question]- FAF17. American National, Unified, Metric
> 60°

> [!question]- FAF18. Joint separation load
> $F_o = \dfrac{P_1}{1 - K}$ (bolt carries the entire external load once $P_2 \ge F_o$)

> [!question]- FAF19. Axial hole for a bolt of uniform strength
> $D = \sqrt{D_o^2 - D_c^2}$

> [!question]- FAF20. Eccentric load parallel to bolt axes (4-bolt rectangular bracket)
> $W_{t1} = W/4$, $w = \dfrac{W L}{2(L_1^2 + L_2^2)}$, $W_{t2} = w L_2$, $W_t = W_{t1} + W_{t2}$

> [!question]- FAF21. Eccentric load perpendicular to bolt axes (tilting bracket)
> $W_s = W/n$ (shear), $W_{t2} = \dfrac{W L L_2}{2(L_1^2 + L_2^2)}$ (tension on farthest row), combine via principal stresses

> [!question]- FAF22. Circular-base pillar crane (rotating eccentric load)
> $W_t = \dfrac{2 W L (R + r)}{n (2 R^2 + r^2)}$, where $L = e - R$

## Problems with fresh numbers

### FA1

A bolt has a stress area of 561 mm². The safe tensile stress is 60 MPa.

> [!question]- Part 1. Find the safe tensile load.
> **Hint**
>
> $P = \sigma_t A_s$
>
> **Work**
>
> $P = 60 \times 561 = 33.66$ kN
>
> **Answer:** $P = 33.66$ kN

### FA2

A 16 mm bolt is tightened to make a fluid-tight joint.

> [!question]- Part 1. Find the initial tension by the empirical rule.
> **Hint**
>
> $P_i = 2840\,d$ newtons
>
> **Work**
>
> $P_i = 2840 \times 16 = 45,440$ N
>
> **Answer:** $P_i = 45,440$ N

> [!question]- Part 2. Find the tightening torque for that tension, dry and lubricated.
> **Hint**
>
> $T = 0.20F_iD$ dry; $0.15F_iD$ lubricated
>
> **Work**
>
> Dry: $145.4$ N·m; lubricated: $109.1$ N·m
>
> **Answer:** $T_{dry} = 145.4$ N·m; $T_{lub} = 109.1$ N·m

### FA3

An eye bolt lifts 30 kN. The tensile stress is not to exceed 80 MPa.

> [!question]- Part 1. Find the required stress area.
> **Hint**
>
> $A_s = P/\sigma_t$; then choose the next bolt above it from the table.
>
> **Work**
>
> $A_s = 30 \times 10^3/80 = 375.0$ mm²
>
> **Answer:** $A_s = 375.0$ mm²

### FA4

A flange coupling transmits 25 N·m through 6 bolts at a radius of 30 mm. The allowable shear stress is 40 MPa.

> [!question]- Part 1. Find the shear force on each bolt.
> **Hint**
>
> $T = F \times R \times n$
>
> **Work**
>
> $F = 25 \times 10^3/(30 \times 6) = 138.89$ N
>
> **Answer:** $F = 138.89$ N

> [!question]- Part 2. Find the required bolt diameter.
> **Hint**
>
> $\tau = F/(\pi d^2/4)$
>
> **Work**
>
> $d = \sqrt{4 \times 138.89/(\pi \times 40)} = 2.10$ mm
>
> **Answer:** $d = 2.10$ mm

### FA5

A bolt has a preload of 40 kN. The clamped members are 3 times as stiff as the bolt. An external load of 20 kN is applied.

> [!question]- Part 1. Find the joint constant.
> **Hint**
>
> $K = k_b/(k_b + k_m)$
>
> **Work**
>
> $K = 1/(1 + 3) = 0.25$
>
> **Answer:** $K = 0.25$

> [!question]- Part 2. Find the resultant load on the bolt.
> **Hint**
>
> $P = P_1 + KP_2$
>
> **Work**
>
> $P = 40 + 0.25 \times 20 = 45.00$ kN
>
> **Answer:** $P = 45.00$ kN

### FA6

At one section a bolt carries a tensile stress of 120 MPa and a shear stress of 50 MPa.

> [!question]- Part 1. Find the maximum shear stress.
> **Hint**
>
> $\tau_{max} = \tfrac{1}{2}\sqrt{\sigma_t^2 + 4\tau^2}$
>
> **Work**
>
> $\tau_{max} = 78.1$ MPa
>
> **Answer:** $\tau_{max} = 78.1$ MPa

> [!question]- Part 2. Find the maximum tensile stress.
> **Hint**
>
> $\sigma_{t(max)} = \sigma_t/2 + \tau_{max}$
>
> **Work**
>
> $\sigma_{t(max)} = 120/2 + 78.1 = 138.1$ MPa
>
> **Answer:** $\sigma_{t(max)} = 138.1$ MPa

### FA7

A lever safety valve has a diameter of 100 mm and blows off at 1.6 N/mm². The leverage ratio is 8. The permissible tensile stress of the fulcrum stud is 50 MPa.

> [!question]- Part 1. Find the force on the valve and the weight needed on the lever.
> **Hint**
>
> $F = pA$; moments about the fulcrum: $W = F/\text{ratio}$
>
> **Work**
>
> $F = 12,566$ N; $W = 1,571$ N
>
> **Answer:** $F = 12,566$ N; $W = 1,571$ N

> [!question]- Part 2. Find the load on the fulcrum and the stress area it needs.
> **Hint**
>
> Equilibrium of the lever: $P = F - W$
>
> **Work**
>
> $P = 12,566 - 1,571 = 10,996$ N
>
> $A_s = 10,996/50 = 219.9$ mm²
>
> **Answer:** $P = 10,996$ N; $A_s = 219.9$ mm²

### FA8

A metric bolt with nominal diameter 48 mm is to be made a bolt of uniform strength by drilling an axial hole through the head and shank. Use the coarse-thread approximation $D_c = 0.84\,D_o$.

> [!question]- Part 1. Find the core diameter $D_c$ and the required axial hole diameter $D$.
> **Hint**
>
> $D_c = 0.84\,D_o$ and $D = \sqrt{D_o^2 - D_c^2}$
>
> **Work**
>
> $D_c = 0.84 \times 48 = 40.32$ mm
>
> $D = \sqrt{48^2 - 40.32^2} = 26.04$ mm
>
> **Answer:** $D_c = 40.32$ mm; $D = 26.04$ mm

### FA9

A rectangular bracket is bolted to a ceiling with 4 identical bolts in two rows at distances $L_1 = 80$ mm and $L_2 = 250$ mm from the tilting edge. A downward load of 30 kN acts parallel to the bolt axes at 500 mm from the tilting edge.

> [!question]- Part 1. Find the direct tensile load $W_{t1}$ and the maximum eccentric tensile load $W_{t2}$ on a bolt in the farthest row.
> **Hint**
>
> $W_{t1} = W/4$, $w = \dfrac{W L}{2(L_1^2 + L_2^2)}$, and $W_{t2} = w L_2$
>
> **Work**
>
> $W_{t1} = 30/4 = 7.50$ kN
>
> $w = \dfrac{30 \times 500}{2(80^2 + 250^2)} = 0.10885$ kN/mm
>
> $W_{t2} = 0.10885 \times 250 = 27.21$ kN
>
> **Answer:** $W_{t1} = 7.50$ kN; $W_{t2} = 27.21$ kN

> [!question]- Part 2. Find the total tensile load $W_t$ on each heavily loaded bolt.
> **Hint**
>
> $W_t = W_{t1} + W_{t2}$
>
> **Work**
>
> $W_t = 7.50 + 27.21 = 34.71$ kN
>
> **Answer:** $W_t = 34.71$ kN

### FA10

A pillar crane has a circular base of radius $R = 1.0$ m held down by 8 identical bolts on a bolt-circle radius $r = 0.8$ m. A rotating load of 100 kN hangs at a radial distance $e = 5$ m from the column centerline.

> [!question]- Part 1. Find the overturning lever arm $L$ about the base edge and the maximum tensile load $W_t$ on a bolt.
> **Hint**
>
> $L = e - R$ and $W_t = \dfrac{2 W L (R + r)}{n (2 R^2 + r^2)}$
>
> **Work**
>
> $L = 5 - 1.0 = 4.00$ m
>
> $W_t = \dfrac{2(100)(4.00)(1.0 + 0.8)}{8(2(1.0)^2 + 0.8^2)} = 68.18$ kN
>
> **Answer:** $L = 4.00$ m; $W_t = 68.18$ kN

### FA11

A bolted joint has a preload of 40 kN. The clamped members are 3 times as stiff as the bolt.

> [!question]- Part 1. Find the external tensile load $F_o$ at which the clamped members just separate.
> **Hint**
>
> $K = \dfrac{1}{1 + k_m/k_b}$ and $F_o = \dfrac{P_1}{1 - K}$
>
> **Work**
>
> $K = \dfrac{1}{1 + 3} = 0.25$
>
> $F_o = \dfrac{40}{1 - 0.25} = 53.33$ kN
>
> **Answer:** $F_o = 53.33$ kN

## Terms

> [!question]- FAT1. Define or state: Screw.
> A **screw** is a simple machine that converts rotational motion into linear motion.

> [!question]- FAT2. Define or state: Screwed joint.
> A **screwed joint** is a **temporary** fastening: the parts are held together by the clamping force, and the friction it produces, generated by the threads, and can be taken apart without damage.

> [!question]- FAT3. Define or state: Stress area.
> The **stress area** $A_s$ is the area used to compute the tensile stress in a threaded part. It is based on the mean of the pitch and core diameters.
>
> Formula: $A_s = \dfrac{\pi}{4}\left(\dfrac{d_p + d_c}{2}\right)^2$
>
> Units: mm².

> [!question]- FAT4. Define or state: Preload.
> **Preload** (initial tension) is the tension created in a bolt when it is tightened.
>
> Purpose: it prevents the joint from separating under load and protects the bolt against fatigue failure.

> [!question]- FAT5. Define or state: Resultant load on a bolt.
> $P = P_1 + K\,P_2$

> [!question]- FAT6. Define or state: Joint constant.
> $K = \dfrac{a}{1 + a} = \dfrac{k_b}{k_b + k_m}$

> [!question]- FAT7. Define or state: Bolt of uniform strength.
> A **bolt of uniform strength** has its shank area reduced (by turning down the shank or drilling an axial hole of diameter $D = \sqrt{D_o^2 - D_c^2}$) to match the thread core area so strain energy under shock or impact is absorbed along the entire shank instead of concentrating at the thread roots.

> [!question]- FAT8. Define or state: Joint separation load.
> The **joint separation load** $F_o = P_1 / (1 - K)$ is the external tensile load at which the clamping force between the joined members drops to zero. Beyond $F_o$, the joint opens and the bolt carries 100 % of the external load.

## Theory check

> [!question]- FAC1. What is the difference between a bolt, a screw and a stud?
> A bolt passes through clearance holes in both parts and takes a nut. A screw passes through one part and threads into a tapped hole in the other, with no nut. A stud is headless and threaded at both ends: one end goes into a tapped hole and the other takes a nut.

> [!question]- FAC2. Read the designation 3/4-10 UNC 2B.
> Nominal diameter 3/4 inch, 10 threads per inch, Unified National Coarse series, class 2 fit, internal thread (B).

> [!question]- FAC3. A double-start thread has a pitch of 3 mm. How far does the nut move in one turn?
> Lead = number of starts × pitch = 2 × 3 = 6 mm.

> [!question]- FAC4. An M20 bolt is to be tightened to an initial tension of 40 kN. Find the tightening torque, dry and lubricated.
> Dry: $T = 0.20\,F_i D = 0.20(40\,000)(20) = 160\,000\ \text{N·mm} = 160\ \text{N·m}$. Lubricated: $T = 0.15(40\,000)(20) = 120\ \text{N·m}$. Applying the dry torque to a lubricated bolt would overload it by a third.

> [!question]- FAC5. A bolt has a preload of 30 kN. The bolt stiffness is one third of the member stiffness. An external load of 20 kN is applied. Find the resultant bolt load.
> $K = k_b/(k_b + k_m) = 1/(1 + 3) = 0.25$. $P = P_1 + KP_2 = 30 + 0.25(20) = 35\ \text{kN}$. The bolt takes 5 kN of the 20 kN; the other 15 kN relieves the compression of the members.

> [!question]- FAC6. Why is a metal-to-metal joint better than a gasketed joint for a bolt under fluctuating load?
> The members are much stiffer than the bolt, so $K$ is near 0.1 and the bolt feels under 10 % of the fluctuation. With a soft gasket $K$ approaches 1 and the bolt carries nearly the whole fluctuating load, which leads to fatigue.

> [!question]- FAC7. A bolt carries a tensile stress of 80 MPa and a shear stress of 60 MPa at the same section. Find the maximum shear and maximum tensile stresses.
> $\tau_{max} = \tfrac{1}{2}\sqrt{80^2 + 4(60)^2} = \tfrac{1}{2}(144.2) = 72.1\ \text{MPa}$. $\sigma_{t(max)} = 80/2 + 72.1 = 112.1\ \text{MPa}$.

> [!question]- FAC8. A calculation gives a required stress area of 561 mm² exactly, and another gives 562 mm². Which bolt is chosen in each case?
> 561 mm²: M30, whose stress area is 561 mm². 562 mm²: M33 (694 mm²), because the chosen bolt must have at least the required area.

> [!question]- FAC9. Why does reducing the shank diameter of a bolt improve its resistance to impact loads?
> In a standard bolt, the thread root has a smaller cross section than the shank, so stress and deformation concentrate in the short threaded length. Reducing the shank area to match the core area lets the entire shank stretch elastically at the same stress, increasing the strain energy absorbed before yielding.

> [!question]- FAC10. In a 4-bolt wall bracket under a downward load perpendicular to the bolt axes, why is the tilting axis taken at the bottom edge of the bracket instead of the centroid of the bolt group?
> The wall pushes back on the lower edge of the bracket in compression, so the bracket pivots about that bottom edge rather than rotating freely in space. Taking moments about the bottom edge gives each bolt a tensile stretch proportional to its distance from that edge.
