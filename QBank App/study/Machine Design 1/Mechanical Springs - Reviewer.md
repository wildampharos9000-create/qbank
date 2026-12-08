---
type: reviewer
area: "Machine Design, Materials and Shop Practice"
subject: Machine Design 1
topic: "Springs"
lesson: "Lesson 07 Mechanical Springs"
drill: md1-springs
board-subject: MD
tags:
  - machine-design-1
  - reviewer
semester: 4th Year - 1st Semester
---
# Mechanical Springs - Reviewer

> [!abstract] What this lesson asks for
> - Functions and types of springs
> - Helical spring terminology
> - Stress and the Wahl factor
> - Deflection and stiffness
> - End types, lengths and buckling
> - Spring materials and design procedure
> - Springs in series and parallel; concentric springs
> - Extension and torsion springs
> - Leaf springs and nipping

Full treatment, derivations and every worked step: [[Mechanical Springs]].

## 1. Terms

- **Shear stress factor:** $K_S = 1 + \dfrac{1}{2C}$ accounts for the direct shear only.
- The **Wahl factor** $K_W$ accounts for both the direct shear and the curvature of the wire. Formula: $K_W = \dfrac{4C - 1}{4C - 4} + \dfrac{0.615}{C}$
- **Maximum shear stress in a helical spring:** $\tau_{max} = K_W\,\dfrac{8WD}{\pi d^3} = K_W\,\dfrac{8WC}{\pi d^2}$
- The **spring rate** is the load per unit deflection. Formula: $k = \dfrac{W}{\delta} = \dfrac{Gd^4}{8D^3n} = \dfrac{Gd}{8C^3n}$
- The **clash allowance** is the gap kept between the operating length and the solid length so that the coils never strike one another: **10 to 15 % of the maximum deflection**. Formula, with 15 %: $L_F = L_S + \delta_{max} + 0.15\,\delta_{max} = L_S + 1.15\,\delta_{max}$
- **Nipping** is the pre-stressing of a leaf spring by giving the full-length leaves a **larger radius of curvature** than the graduated leaves, so that a gap, the **nip**, exists between them before the centre bolt is tightened. Tightening the bolt closes the gap and stresses the full-length leaves opposite to the service load, so that **under load all leaves reach the same stress**.

## 2. Formulas

**Helical compression springs**

| Quantity | Formula |
|---|---|
| Spring index | $C = D/d$ |
| Direct shear factor | $K_S = 1 + 1/(2C)$ |
| Wahl factor | $K_W = \dfrac{4C - 1}{4C - 4} + \dfrac{0.615}{C}$ |
| Maximum shear stress | $\tau = K_W\,\dfrac{8WD}{\pi d^3} = K_W\,\dfrac{8WC}{\pi d^2}$ |
| Deflection | $\delta = \dfrac{8WD^3n}{Gd^4} = \dfrac{8WC^3n}{Gd}$ |
| Rate | $k = \dfrac{Gd^4}{8D^3n} = \dfrac{Gd}{8C^3n}$ |
| Energy stored | $U = \tfrac{1}{2}W\delta$ |
| Squared and ground ends | $n_t = n + 2$; $L_S = n_td$; $p = (L_F - 2d)/n$ |
| Free length, 15 % clash | $L_F = L_S + 1.15\,\delta_{max}$ |
| Buckling | $L_F \le 4D$; $W_{cr} = kK_BL_F$ |
| Parallel | $k_{eq} = k_1 + k_2$ |
| Series | $1/k_{eq} = 1/k_1 + 1/k_2$ |
| Concentric, equal stress and index | $W_1/W_2 = d_1^2/d_2^2$ |

![[14.7-07-helical-spring-dimensions.webp|420]]
*Spring dimensions: wire diameter d, mean diameter D, pitch, free length. Slide 10.*

![[14.7-10-stress-superposition-across-wire.webp|420]]
*Torsional plus direct shear: the peak is at the inner fibre of the coil. Slide 13.*

![[14.7-01-wahl-factor-versus-spring-index.webp|420]]
*Wahl factor and direct shear factor against spring index, redrawn from the formulas (slide 15 chart).*

![[14.7-12-compression-spring-end-types.webp|420]]
*End types: plain, plain and ground, squared, squared and ground. Slide 17.*

**Extension and torsion springs**

| Quantity | Formula |
|---|---|
| Extension spring load | $W = W_i + k\delta$ |
| Torsion spring stress | $\sigma_b = K_i\,\dfrac{32M}{\pi d^3}$, $K_i = \dfrac{4C^2 - C - 1}{4C(C - 1)}$ |
| Torsion spring deflection | $\theta = \dfrac{64MDn}{Ed^4}$ rad |

**Leaf springs** ($W$ = load at each end, half the central load)

| Quantity | Formula |
|---|---|
| Effective length | $2L = 2L_1 - l$ |
| Full-length leaf stress | $\sigma_F = \dfrac{18WL}{bt^2(2n_G + 3n_F)}$ |
| Graduated leaf stress | $\sigma_G = \dfrac{12WL}{bt^2(2n_G + 3n_F)}$ |
| Deflection | $\delta = \dfrac{12WL^3}{Ebt^3(2n_G + 3n_F)}$ |
| Nip | $C = \dfrac{2WL^3}{nEbt^3}$ |
| Bolt load | $W_b = \dfrac{2n_Fn_GW}{n(2n_G + 3n_F)}$ |
| Stress with nipping | $\sigma = \dfrac{6WL}{nbt^2}$ |

![[14.7-20-leaf-spring-parts.webp|420]]
*Leaf spring: master leaf with eyes, graduated leaves, central clamp, span 2L. Slide 30.*

![[14.7-21-leaf-spring-nip.webp|420]]
*Nipping: the gap C between full-length and graduated leaves before clamping. Slide 32.*

## 3. Worked answers

- **Worked Example 1. Helical compression spring, direct method (Classroom Problem 1):** $K_W = 1.3105$; $d = 6.30\ \text{mm}$, use 6.5 mm; $D = 32.5$, $D_o = 39$, $D_i = 26\ \text{mm}$; $n = 14$, $n_t = 16$; $L_S = 104\ \text{mm}$, $L_F = 133.5\ \text{mm}$, $p = 8.61\ \text{mm}$; $L_F/D = 4.11$, just over 4, so the spring should be guided.
- **Worked Example 2. Plunger spring by the design procedure (Classroom Problem 2):** $k = 10\ \text{N/mm}$, $C = 7$; $\tau_o = 540.5\ \text{MPa}$ against 730 MPa; $n = 11.56$, $n_t = 13.56$; $L_S = 54.2$, $L_F = 100.2$, $L_i = 85.2$, $L_o = 60.2\ \text{mm}$; $\tau_s = 621.6\ \text{MPa}$ against 1040 MPa; $L_F/D = 3.58$. The trial wire is satisfactory.
- **Worked Example 3. Ten-leaf truck spring (Classroom Problem 3):** $t = 17.09\ \text{mm}$ (18 mm as a standard plate); $\delta = 13.82\ \text{mm}$; nip $= 5.07\ \text{mm}$; $W_b = 3636\ \text{N}$.

## 4. Traps

1. **$D$ is the mean coil diameter**, not the outside diameter: $D = D_o - d$.
2. **The Wahl factor multiplies the torsional stress $8WD/(\pi d^3)$**, not the direct shear.
3. **$8WC/(\pi d^2)$ and $8WD/(\pi d^3)$ are the same quantity.** Use whichever matches the data.
4. **Deflection uses the active coils $n$; solid length uses the total coils $n_t$.**
5. **Squared and ground ends add two coils.**
6. **Round the number of coils up, then recompute the rate.**
7. **Clash allowance is 15 % of the deflection, added to the free length.**
8. **A compression spring is in torsion; a torsion spring is in bending** and uses $E$.
9. **Rate goes with $d^4$ and with $1/D^3$.**
10. **Heat treatment does not change $G$ or the rate.**
11. **Parallel adds rates; series adds reciprocals.**
12. **In a leaf spring $W$ is half the central load** and $L$ is half the effective span, after deducting the clamped band.
13. **$\sigma_F$ has 18, $\sigma_G$ has 12, the deflection has 12.**
14. **The full-length leaves are the more highly stressed**, by 50 %, unless the spring is nipped.
15. **$n_F$ includes the master leaf.**
16. **Spring index below 4 cannot be wound; above 12 buckles and tangles.**
