---
type: reviewer
area: "Machine Design, Materials and Shop Practice"
subject: Machine Design 1
topic: "Shafts & keys"
lesson: "Lesson 04 Keys and Couplings"
drill: md1-keys
board-subject: MD
tags:
  - machine-design-1
  - reviewer
semester: 4th Year - 1st Semester
---
# Keys and Couplings - Reviewer

> [!abstract] What this lesson asks for
> - Types of keys
> - Key strength in shear and crushing
> - Splines
> - Effect of a keyway on the shaft
> - Rigid and flexible couplings
> - Muff coupling design
> - Flange coupling design

Full treatment, derivations and every worked step: [[D5A.4 Keys and Couplings]].

## 1. Terms

- A **key** is a temporary fastening inserted **parallel to the axis of the shaft**, between the shaft and the hub. It prevents relative rotation between the two, so that the full torque is transmitted.
- A **keyway** is the slot cut in the shaft and in the hub to receive the key. The slot in the shaft is also called the keyseat.
- A **coupling** is a mechanical device that connects two shafts together at their ends.
- A **sunk key** sits half in the keyway of the shaft and half in the keyway of the hub.
- A **saddle key** has a keyway **in the hub only**. Its underside is curved to sit on the plain surface of the shaft.
- **Splines** are several keys machined **integral with the shaft**, fitting into matching grooves in the hub. They are used when the torque is too high for a single key.
- **Shear of a key:** $T = S_s\,w\,L\,\dfrac{D}{2}$, so $S_s = \dfrac{2T}{w\,L\,D}$
- **Crushing of a key:** $T = S_c\,\dfrac{h}{2}\,L\,\dfrac{D}{2}$, so $S_c = \dfrac{4T}{h\,L\,D}$
- The **shaft strength factor** $e$ is the ratio of the torsional strength of the shaft with a keyway to that of the same shaft without one (H. F. Moore's formula). Formula: $e = 1 - 0.2\left(\dfrac{w}{d}\right) - 1.1\left(\dfrac{h}{d}\right)$
- In a **protective-type** flange coupling the bolt heads and nuts are recessed inside a projecting rim on each flange, so that they cannot catch a worker's clothing.

## 2. Formulas

**Keys**

| Quantity | Formula |
|---|---|
| Force on the key | $F = 2T/D$ |
| Shear | $T = S_s\,w\,L\,(D/2)$; $S_s = 2T/(wLD)$ |
| Crushing | $T = S_c\,(h/2)\,L\,(D/2)$; $S_c = 4T/(hLD)$ |
| Splines in shear | $S_s = 2T/(wLDN_t)$ |
| Square key | $w = h = D/4$; $S_c = 2S_s$ |
| Shaft strength factor | $e = 1 - 0.2(w/d) - 1.1(h/d)$, $h$ = keyway depth $= t/2$ |
| Torque of a keyed shaft | $T = e\,(\pi/16)\,S_s\,d^3$ |

![[14.4-04-square-and-rectangular-sunk-key.png|420]]
*Square sunk key (b = h) and rectangular sunk key (b > h). Slide 9.*

![[14.4-12-key-shear-and-crushing-areas.png|420]]
*Shearing area w × L and crushing area (h/2) × L of a key. The slide labels the crushing stress S_s; it is S_c. Slide 16.*

![[14.4-14-keyway-in-shaft-proportions.png|420]]
*Keyway proportions: width D/4, depth D/8. Slide 18.*

**Muff coupling**

| Quantity | Formula |
|---|---|
| Sleeve | $D = 2d + 13\ \text{mm}$; $L = 3.5d$ |
| Sleeve stress | $\tau_c = 16TD/[\pi(D^4 - d^4)]$ |
| Key length per shaft | $l = L/2$ |

![[14.4-16-sleeve-muff-coupling.png|420]]
*Sleeve (muff) coupling. Slide 29.*

**Flange coupling**

| Quantity | Formula |
|---|---|
| Proportions | $D = 2d$; $L = 1.5d$; $D_1 = 3d$; $D_2 = 4d$; $t_f = 0.5d$; $t_p = 0.25d$ |
| Hub | $T = (\pi/16)\,\tau_c\,(D^4 - d^4)/D$ |
| Flange | $T = (\pi D^2/2)\,\tau_c\,t_f$ |
| Bolts, shear | $T = n\,(\pi/4)\,d_1^2\,\tau_b\,(D_1/2)$ |
| Bolts, crushing | $T = n\,d_1\,t_f\,\sigma_{cb}\,(D_1/2)$ |
| Design torque | $T_{max} = T_{mean} \times SF$ |

![[14.4-24-unprotected-flange-coupling-proportions.png|420]]
*Flange coupling proportions: D = 2d, L = 1.5d, D1 = 3d, D2 = 4d, flange thickness tf. Slide 39.*

![[14.4-25-bolt-shear-forces-on-pitch-circle.png|420]]
*Bolt forces P on the pitch circle D, bolt diameter d1. Slide 40.*

## 3. Worked answers

- **Worked Example 1. Rectangular key for a 50 mm shaft (Example 13.1):** Crushing governs. Key: **16 mm wide, 10 mm thick, 120 mm long** (117.8 mm rounded up).
- **Worked Example 2. Key for a motor shaft, and comparison with the shaft (Example 13.3):** Key **10 mm × 10 mm**, keyway **5 mm deep** in the shaft, 75 mm long. The key in shear is **1.47 times** as strong as the keyed shaft.
- **Worked Example 3. Muff coupling (Example 13.4):** Shaft **55 mm**; muff **125 mm** outside diameter, **195 mm** long; key **18 mm × 18 mm**, 195 mm in total (97.5 mm in each shaft).
**Worked Example 4. Protective flange coupling (Example 13.6)**

| Part | Dimensions |
|---|---|
| Shaft | 35 mm |
| Hub | 70 mm diameter, 52.5 mm long |
| Key | 12 mm × 8 mm × 52.5 mm |
| Flange | 17.5 mm thick, 140 mm outside diameter, 9 mm protective rim |
| Bolts | 3 of M8 on a 105 mm pitch circle |

- **Worked Example 5. Checking an existing flange coupling (Example 13.10):** (1) $d_1 = 6.96\ \text{mm}$, use M8. (2) $t_f = 10.39\ \text{mm}$, use 11 mm. (3) Key 12 mm × 8 mm × 83 mm. (4) Hub length 83 mm. (5) $P = 29.32\ \text{kW}$.
- **Worked Example 6. Key length by the maximum shear stress theory (Example 13.2, bonus question):** Crushing governs: $l = 103.9\ \text{mm}$; use **104 mm**.

## 4. Traps

1. **Shear area is $w \times L$; crushing area is $(h/2) \times L$.**
2. **The force on the key acts at the shaft radius**, $F = 2T/D$, not at the hub radius.
3. **Use the longer of the two key lengths**, shear and crushing.
4. **Torque in N·mm** with stresses in MPa.
5. **$h$ in the shaft strength factor is the keyway depth**, half the key thickness, not the full thickness.
6. **When no torque is given, the key is designed for the full torque capacity of the shaft.**
7. **A muff coupling key is in two halves:** each shaft has $L/2$ of key length.
8. **Bolts act at the pitch circle radius $D_1/2$**; the flange shears at the hub radius $D/2$.
9. **Bolt crushing area is $d_1 \times t_f$ per bolt**, the projected area.
10. **Apply the service factor to the torque before sizing anything.**
11. **The hub must be at least as long as the key.**
12. **The capacity of a coupling is that of its weakest part.**
13. **Oldham: parallel offset. Universal joint: angle. Bushed-pin: shock.**
14. **A saddle key has no keyway in the shaft and drives by friction.**
15. **Rigid couplings need accurate alignment;** they do not tolerate any.
16. **Splines divide the key shear stress by the number of teeth.**
