---
type: drill-set
generated: drill_to_md
drill: md1-springs
area: Machine Design, Materials and Shop Practice
subject: Machine Design 1
semester: 4th Year - 1st Semester
topic: "Lesson 07 Mechanical Springs"
companion: "[[Mechanical Springs - Reviewer]]"
board-subject: MD
tags:
  - drill
---
# Mechanical Springs - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Mechanical Springs - Reviewer]].

## Formulas from memory

> [!question]- SPF1. Helical compression springs: Spring index
> $C = D/d$

> [!question]- SPF2. Helical compression springs: Direct shear factor
> $K_S = 1 + 1/(2C)$

> [!question]- SPF3. Helical compression springs: Wahl factor
> $K_W = \dfrac{4C - 1}{4C - 4} + \dfrac{0.615}{C}$

> [!question]- SPF4. Helical compression springs: Maximum shear stress
> $\tau = K_W\,\dfrac{8WD}{\pi d^3} = K_W\,\dfrac{8WC}{\pi d^2}$

> [!question]- SPF5. Helical compression springs: Deflection
> $\delta = \dfrac{8WD^3n}{Gd^4} = \dfrac{8WC^3n}{Gd}$

> [!question]- SPF6. Helical compression springs: Rate
> $k = \dfrac{Gd^4}{8D^3n} = \dfrac{Gd}{8C^3n}$

> [!question]- SPF7. Helical compression springs: Energy stored
> $U = \tfrac{1}{2}W\delta$

> [!question]- SPF8. Helical compression springs: Squared and ground ends
> $n_t = n + 2$; $L_S = n_td$; $p = (L_F - 2d)/n$

> [!question]- SPF9. Helical compression springs: Free length, 15 % clash
> $L_F = L_S + 1.15\,\delta_{max}$

> [!question]- SPF10. Helical compression springs: Buckling
> $L_F \le 4D$; $W_{cr} = kK_BL_F$

> [!question]- SPF11. Helical compression springs: Parallel
> $k_{eq} = k_1 + k_2$

> [!question]- SPF12. Helical compression springs: Series
> $1/k_{eq} = 1/k_1 + 1/k_2$

> [!question]- SPF13. Helical compression springs: Concentric, equal stress and index
> $W_1/W_2 = d_1^2/d_2^2$

> [!question]- SPF14. Extension and torsion springs: Extension spring load
> $W = W_i + k\delta$

> [!question]- SPF15. Extension and torsion springs: Torsion spring stress
> $\sigma_b = K_i\,\dfrac{32M}{\pi d^3}$, $K_i = \dfrac{4C^2 - C - 1}{4C(C - 1)}$

> [!question]- SPF16. Extension and torsion springs: Torsion spring deflection
> $\theta = \dfrac{64MDn}{Ed^4}$ rad

> [!question]- SPF17. Leaf springs** ($W$ = load at each end, half the central load): Effective length
> $2L = 2L_1 - l$

> [!question]- SPF18. Leaf springs** ($W$ = load at each end, half the central load): Full-length leaf stress
> $\sigma_F = \dfrac{18WL}{bt^2(2n_G + 3n_F)}$

> [!question]- SPF19. Leaf springs** ($W$ = load at each end, half the central load): Graduated leaf stress
> $\sigma_G = \dfrac{12WL}{bt^2(2n_G + 3n_F)}$

> [!question]- SPF20. Leaf springs** ($W$ = load at each end, half the central load): Deflection
> $\delta = \dfrac{12WL^3}{Ebt^3(2n_G + 3n_F)}$

> [!question]- SPF21. Leaf springs** ($W$ = load at each end, half the central load): Nip
> $C = \dfrac{2WL^3}{nEbt^3}$

> [!question]- SPF22. Leaf springs** ($W$ = load at each end, half the central load): Bolt load
> $W_b = \dfrac{2n_Fn_GW}{n(2n_G + 3n_F)}$

> [!question]- SPF23. Leaf springs** ($W$ = load at each end, half the central load): Stress with nipping
> $\sigma = \dfrac{6WL}{nbt^2}$


## Problems with fresh numbers

### SP1

A helical compression spring carries 1000 N with a spring index of 5. The permissible shear stress is 400 MPa.

> [!question]- Part 1. Find the Wahl factor.
> **Hint**
>
> $K_W = (4C - 1)/(4C - 4) + 0.615/C$
>
> **Work**
>
> $K_W = 1.3105$
>
> **Answer:** $K_W = 1.3105$

> [!question]- Part 2. Find the minimum wire diameter and the mean coil diameter for it.
> **Hint**
>
> $\tau = K_W\,8WC/(\pi d^2)$
>
> **Work**
>
> $d = \sqrt{1.3105 \times 8 \times 1000 \times 5/(\pi \times 400)} = 6.46$ mm
>
> $D = Cd = 32.29$ mm
>
> **Answer:** $d = 6.459$ mm; $D = 32.29$ mm

### SP2

A spring has wire diameter 6 mm, mean coil diameter 40 mm and 8 active coils. $G = 80$ GPa. It carries 300 N.

> [!question]- Part 1. Find the spring rate and the deflection.
> **Hint**
>
> $k = Gd^4/(8D^3n)$
>
> **Work**
>
> $k = 25.31$ N/mm; $\delta = 300/25.31 = 11.85$ mm
>
> **Answer:** $k = 25.31$ N/mm; $\delta = 11.85$ mm

> [!question]- Part 2. Find the maximum shear stress.
> **Hint**
>
> $\tau = K_W\,8WD/(\pi d^3)$
>
> **Work**
>
> $C = 6.67$; $K_W = 1.2246$
>
> $\tau = 173.2$ MPa
>
> **Answer:** $\tau = 173.2$ MPa

### SP3

A plunger spring must exert 100 N installed and 400 N in operation over a stroke of 25 mm. Trial: $d = 4$ mm, $D = 28$ mm, $G = 79.3$ GPa.

> [!question]- Part 1. Find the spring rate.
> **Hint**
>
> $k = (F_o - F_i)/\Delta L$
>
> **Work**
>
> $k = (400 - 100)/25 = 12.00$ N/mm
>
> **Answer:** $k = 12.00$ N/mm

> [!question]- Part 2. Find the operating stress.
> **Hint**
>
> $C = 7$; $\tau_o = K_W\,8F_oC/(\pi d^2)$
>
> **Work**
>
> $K_W = 1.2129$
>
> $\tau_o = 540.5$ MPa
>
> **Answer:** $\tau_o = 540.5$ MPa

> [!question]- Part 3. Find the number of active coils.
> **Hint**
>
> $n = Gd/(8C^3k)$
>
> **Work**
>
> $n = 79\,300 \times 4/(8 \times 343 \times 12.00) = 9.63$
>
> **Answer:** $n = 9.633$

### SP4

A spring with squared and ground ends has 14 active coils of 6.5 mm wire and a maximum deflection of 30 mm. Use a 15 % clash allowance.

> [!question]- Part 1. Find the total coils and the solid length.
> **Hint**
>
> $n_t = n + 2$; $L_S = n_t d$
>
> **Work**
>
> $n_t = 16$; $L_S = 104.0$ mm
>
> **Answer:** $n_t = 16.00$; $L_S = 104.0$ mm

> [!question]- Part 2. Find the free length and the pitch.
> **Hint**
>
> $L_F = L_S + 1.15\delta$; $p = (L_F - 2d)/n$
>
> **Work**
>
> $L_F = 138.50$ mm; $p = 8.96$ mm
>
> **Answer:** $L_F = 138.50$ mm; $p = 8.964$ mm

### SP5

A semi-elliptic leaf spring carries a central load of 60 kN over an eye-to-eye span of 1100 mm, with a 80 mm clamp band. It has 2 full-length and 8 graduated leaves, 100 mm wide. Permissible stress 350 MPa; $E = 200$ GPa.

> [!question]- Part 1. Find the leaf thickness without nipping.
> **Hint**
>
> $\sigma_F = 18WL/[bt^2(2n_G + 3n_F)]$; $W$ is half the central load, $L = (2L_1 - l)/2$
>
> **Work**
>
> $W = 30,000$ N; $L = 510$ mm; $2n_G + 3n_F = 22$
>
> $t = 18.91$ mm
>
> **Answer:** $t = 18.91$ mm

> [!question]- Part 2. Find the deflection.
> **Hint**
>
> $\delta = 12WL^3/[Ebt^3(2n_G + 3n_F)]$
>
> **Work**
>
> $\delta = 16.05$ mm
>
> **Answer:** $\delta = 16.05$ mm

> [!question]- Part 3. Find the nip and the centre-bolt load.
> **Hint**
>
> $C = 2WL^3/(nEbt^3)$; $W_b = 2n_Fn_GW/[n(2n_G + 3n_F)]$
>
> **Work**
>
> Nip $= 5.88$ mm; $W_b = 4,364$ N
>
> **Answer:** $C = 5.883$ mm; $W_b = 4,364$ N

### SP6

Two springs have rates of 10 N/mm and 60 N/mm.

> [!question]- Part 1. Find the equivalent rate in parallel and in series.
> **Hint**
>
> Parallel adds rates; series adds reciprocals.
>
> **Work**
>
> Parallel: $70$ N/mm; series: $8.57$ N/mm
>
> **Answer:** $k_{par} = 70.00$ N/mm; $k_{ser} = 8.571$ N/mm


## Terms

> [!question]- SPT1. Define or state: Shear stress factor.
> $K_S = 1 + \dfrac{1}{2C}$ accounts for the direct shear only.

> [!question]- SPT2. Define or state: Wahl stress factor.
> The **Wahl factor** $K_W$ accounts for both the direct shear and the curvature of the wire.
>
> Formula: $K_W = \dfrac{4C - 1}{4C - 4} + \dfrac{0.615}{C}$

> [!question]- SPT3. Define or state: Maximum shear stress in a helical spring.
> $\tau_{max} = K_W\,\dfrac{8WD}{\pi d^3} = K_W\,\dfrac{8WC}{\pi d^2}$

> [!question]- SPT4. Define or state: Spring rate (stiffness).
> The **spring rate** is the load per unit deflection.
>
> Formula: $k = \dfrac{W}{\delta} = \dfrac{Gd^4}{8D^3n} = \dfrac{Gd}{8C^3n}$
>
> Units: N/mm.

> [!question]- SPT5. Define or state: Clash allowance.
> The **clash allowance** is the gap kept between the operating length and the solid length so that the coils never strike one another: **10 to 15 % of the maximum deflection**.
>
> Formula, with 15 %: $L_F = L_S + \delta_{max} + 0.15\,\delta_{max} = L_S + 1.15\,\delta_{max}$

> [!question]- SPT6. Define or state: Nipping.
> **Nipping** is the pre-stressing of a leaf spring by giving the full-length leaves a **larger radius of curvature** than the graduated leaves, so that a gap, the **nip**, exists between them before the centre bolt is tightened. Tightening the bolt closes the gap and stresses the full-length leaves opposite to the service load, so that **under load all leaves reach the same stress**.


## Theory check

> [!question]- SPC1. A spring has $d = 5\ \text{mm}$, $D = 40\ \text{mm}$, 10 active coils and $G = 80\ \text{GPa}$. Find its rate, and the maximum shear stress under 300 N.
> $k = Gd^4/(8D^3n) = (80\,000)(625)/[8(64\,000)(10)] = 9.77\ \text{N/mm}$. $C = 8$; $K_W = 31/28 + 0.615/8 = 1.184$. $\tau = (1.184)(8)(300)(40)/[\pi(125)] = 289\ \text{MPa}$.

> [!question]- SPC2. Two springs of 20 N/mm and 30 N/mm are used first side by side and then end to end. Find the equivalent rate in each case.
> Parallel: $20 + 30 = 50\ \text{N/mm}$. Series: $1/k = 1/20 + 1/30$, so $k = 12\ \text{N/mm}$.

> [!question]- SPC3. Where in a helical compression spring is the stress highest, and why?
> At the inner surface of the coil. The torsional and direct shear stresses act in the same direction there, and the curvature of the wire concentrates the shear strain on the shorter inner fibre.

> [!question]- SPC4. A spring with squared and ground ends has 12 active coils of 4 mm wire. Find the total coils and the solid length.
> $n_t = 12 + 2 = 14$; $L_S = n_t d = 14(4) = 56\ \text{mm}$.

> [!question]- SPC5. The wire diameter of a spring is increased by 10 % with everything else unchanged. What happens to the rate, and to the stress under the same load?
> Rate: up by $1.1^4 = 1.464$, 46 % stiffer. The torsional stress $8WD/(\pi d^3)$ falls by $1.1^3 = 1.331$, to about 75 % of its former value, with a small further change because $C$ and $K_W$ change.

> [!question]- SPC6. Which modulus appears in the deflection of a helical compression spring, and which in a helical torsion spring?
> $G$ for the compression spring, whose wire is twisted. $E$ for the torsion spring, whose wire is bent.

> [!question]- SPC7. A leaf spring has 3 full-length and 9 graduated leaves. What fraction of the load do the full-length leaves carry, and how do the stresses compare without nipping?
> $W_F/W = 3n_F/(2n_G + 3n_F) = 9/(18 + 9) = 1/3$. The full-length leaves are a quarter of the pack but carry a third of the load; their stress is 1.5 times that of the graduated leaves.

> [!question]- SPC8. Why are concentric springs wound in opposite hands?
> So that the coils of one cannot slip between and lock with the coils of the other when the springs deflect or shift sideways.
