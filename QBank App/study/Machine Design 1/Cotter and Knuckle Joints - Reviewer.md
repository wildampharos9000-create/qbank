---
type: reviewer
area: "Machine Design, Materials and Shop Practice"
subject: Machine Design 1
topic: "Bolts, screws & power screws"
drill: md1-cotter-knuckle
board-subject: MD
tags:
  - machine-design-1
  - reviewer
  - joints
---

# Cotter and Knuckle Joints - Reviewer

> [!abstract] What this lesson asks for
> - Distinguish cotter joints (rigid coaxial tension or compression), knuckle joints (tensile hinge with angular swing in one plane), and turnbuckles (adjustable opposite-hand screwed tension rods).
> - Recall cotter taper limits, draw clearance, gib width splits, and standard empirical proportions for socket-and-spigot, sleeve-and-cotter, and knuckle joints.
> - Size and check socket-and-spigot, sleeve-and-cotter, and gib-and-cotter joints across slotted tension, double shear, crushing, and bending modes.
> - Size knuckle joints from rod tension, apply empirical ratios, and check pin double shear, eye stresses, fork stresses, and pin bending.
> - Design turnbuckles using $P_d = 1.3,P$ on threaded sections and direct load $P$ on the coupler nut and coupler body.

Full treatment, derivations, and every worked step: [[Cotter and Knuckle Joints]].

## 1. Terms

- **Cotter.** A flat wedge-shaped steel or wrought-iron piece of rectangular cross-section whose width tapers on one or both sides so driving it into a slot draws mating parts tight.
- **Self-locking taper.** Cotter taper of **1 in 48 to 1 in 24** (standard **1 in 25**) without a locking device, so the taper angle stays below the static friction angle. A steeper taper up to **1 in 8** requires a locking taper pin or set screw.
- **Draw (clearance).** A **2 to 3 mm** gap left on opposite non-bearing walls of the spigot and socket slots so driving the cotter pulls the spigot collar tight against the socket end.
- **Cotter joint.** A temporary fastening that rigidly connects two coaxial rods carrying axial tension or compression; it cannot transmit torque. Uses: steam-engine piston rod to crosshead, piston rod to tail or pump rod, connecting-rod strap end, and foundation bolts.
- **Socket and spigot cotter joint.** One rod forms a hollow socket and the other an enlarged spigot with a shoulder collar; tension passes through the cotter into the socket collar, while compression bears directly from the spigot collar onto the socket face.
- **Sleeve and cotter joint.** Two plain rods enter a separate outer sleeve (muff) with a 3 mm gap between rod tips and are locked by two cotters whose tapered faces point toward each other.
- **Gib.** A mild-steel wedge of the same thickness and taper as the cotter, fitted with hooked heads at both ends. It stops the U-strap legs from spreading under cotter friction, widens the bearing surface, and allows parallel-sided slots.
- **Knuckle joint.** A hinged joint connecting two tension rods that need small angular movement in one plane. One rod ends in a **single eye**, the other in a **fork (double eye)**, joined by a **knuckle pin** with a collar and split pin. Uses: roof-truss tie rods, valve rod to eccentric rod, pump rods, suspension-bridge links, and bicycle chains.
- **Turnbuckle.** An adjustable screwed joint with one right-hand thread and one left-hand thread entering a central coupler so rotating the coupler shortens or lengthens both rods without twisting them.

![[14.9-01-socket-and-spigot-cotter-joint.webp|420]]
*Socket and spigot cotter joint with 2 to 3 mm draw clearance and dimension letters. Khurmi Fig. 12.1, p. 432.*

> [!tip] Quick fact
> 

> - Piston rod to crosshead uses a **cotter joint**; valve rod to eccentric rod uses a **knuckle joint**.
> - Standard all-steel stress ratios in Khurmi: $\tau = 0.8,\sigma_t$ and $\sigma_c = 2,\sigma_t$.

## 2. Formulas

Working units: force $P$ in $\text{N}$, dimensions in $\text{mm}$, stresses $\sigma_t, \tau, \sigma_c, \sigma_b$ in $\text{MPa} = \text{N/mm}^2$, moments in $\text{N}\cdot\text{mm}$.

### Socket and spigot cotter joint

Symbols: $d$ rod diameter, $d_1$ socket OD, $d_2$ spigot diameter (socket ID), $d_3$ spigot collar OD, $t_1$ spigot collar thickness, $d_4$ socket collar OD, $c$ socket collar thickness, $b$ mean cotter width, $t$ cotter thickness, $l$ cotter length, $a$ spigot end distance.

| Mode | Design equation |
| :---- | :---- |
| Rod tension / Spigot across slot | $P = \dfrac{\pi}{4}d^2\sigma_t$ ; $P = \left(\dfrac{\pi}{4}d_2^2 - d_2 t\right)\sigma_t$ |
| Spigot or cotter crushing | $P = d_2 t,\sigma_c$ |
| Socket across slot (tension) | $P = \left[\dfrac{\pi}{4}(d_1^2 - d_2^2) - (d_1 - d_2)t\right]\sigma_t$ |
| Cotter double shear | $P = 2bt,\tau$ |
| Socket collar crushing / double shear | $P = (d_4 - d_2)t,\sigma_c$ ; $P = 2(d_4 - d_2)c,\tau$ |
| Spigot end double shear | $P = 2a d_2,\tau$ |
| Spigot collar crushing / shear | $P = \dfrac{\pi}{4}(d_3^2 - d_2^2)\sigma_c$ ; $P = \pi d_2 t_1,\tau$ |

Cotter bending (uniform load $P$ over $d_2$, triangular reactions $P/2$ over each collar ear):

$$M_{\max} = \frac{P}{2}\left(\frac{d_2}{4} + \frac{d_4 - d_2}{6}\right) \qquad \sigma_b = \frac{P(d_4 + 0.5,d_2)}{2,t,b^2}$$

All-steel proportions: $d_1 = 1.75d$, $d_2 = 1.21d$, $d_3 = 1.5d$, $d_4 = 2.4d$, $a = c = 0.75d$, $b = 1.3d$, $t = d_2/4 \approx 0.31d$, $t_1 = 0.45d$, $e = 1.2d$, $l = 4d$, taper 1 in 25. For a tapered piston-rod crosshead joint: $t = 0.3,d_2$, taper 1 in 24 to 1 in 12 (typical 1 in 20), tapered length $L = 2.2,d_2$.

### Sleeve and cotter joint

![[14.9-03-sleeve-and-cotter-joint.webp|420]]
*Sleeve and cotter joint: sleeve length 8d, facing cotter tapers, and 3 mm rod-end clearance. Khurmi Fig. 12.9, p. 439.*

Uses the same rod, slotted-rod, crushing, cotter double-shear, and rod-end double-shear equations as above, plus:

- Sleeve across slot: $P = \left[\frac{\pi}{4}(d_1^2 - d_2^2) - (d_1 - d_2)t\right]\sigma_t$
- Sleeve end double shear: $P = 2(d_1 - d_2)c,\tau$
- Proportions: $d_1 = 2.5d$, $d_2 = 1.25d$, sleeve length $L = 8d$, $t = d_2/4$, $b = 1.25d$, $l = 4d$, $a = c = 1.25d$, taper 1 in 24.

### Gib and cotter joint

![[14.9-05-gib-cotter-strap-end.webp|420]]
*Gib and cotter joint for a connecting-rod strap end, showing strap thicknesses $t_1$, $t_3$, $t_4$ and combined width $B$. Khurmi Fig. 12.12, p. 444.*

- Strap width $B_1 = d$; thickness $t = B_1/4$ (gib thickness, $t_2$, and $l_3$ all equal $t$).
- Strap tension (thinnest section, two legs): $P = 2B_1 t_1 \sigma_t$.
- Strap thickness at slot (equal net area): $t_3(B_1 - t) = t_1 B_1$.
- Gib and cotter double shear: $P = 2Bt,\tau$.
- Width split: **one gib** (gib outside, one-sided cotter taper) $b_1 = 0.55B$, $b = 0.45B$; **two gibs** (both-sides cotter taper) each gib $0.3B$, cotter $0.4B$.
- Strap proportions: $t_4 = 1.15t_1$ to $1.5t_1$, $l_1 = 2t_1$, $l_2 = 2.5t_1$.
- Square rods (side $x$): $P = x^2\sigma_t$, strap at slot $P = 2(x - t)t_1\sigma_t$, crushing $P = 2t_1 t,\sigma_c$, rod end $P = 2l_1 x,\tau$, strap end $P = 4l_2 t_1,\tau$.

### Knuckle joint

![[14.9-07-knuckle-joint.webp|420]]
*Knuckle joint: single eye, double eye (fork), and knuckle pin with collar and split pin. Khurmi Fig. 12.16, p. 456.*

- Proportions: $d_1 = d$ (pin), $d_2 = 2d$ (eye OD), $d_3 = 1.5d$ (pin head and collar), $t = 1.25d$ (single eye), $t_1 = 0.75d$ (each fork leg), $t_2 = 0.5d$ (pin head).
- Solid rod tension: $P = \frac{\pi}{4}d^2\sigma_t$.
- Pin double shear: $P = 2\left(\frac{\pi}{4}d_1^2\right)\tau$.
- Single eye (tension, shear, crushing): $P = (d_2 - d_1)t,\sigma_t$ ; $P = (d_2 - d_1)t,\tau$ ; $P = d_1 t,\sigma_c$.
- Fork (tension, shear, crushing): $P = (d_2 - d_1)2t_1,\sigma_t$ ; $P = (d_2 - d_1)2t_1,\tau$ ; $P = 2d_1 t_1,\sigma_c$.

Pin bending (uniform load $P$ over $t$, triangular reactions $P/2$ over each $t_1$):

$$M_{\max} = \frac{P}{2}\left(\frac{t_1}{3} + \frac{t}{4}\right) \qquad \sigma_b = \frac{32,M_{\max}}{\pi d_1^3}$$

### Turnbuckle

![[14.9-09-turnbuckle.webp|420]]
*Hollow turnbuckle showing coupler, coupler nuts, and opposite-hand threaded rods. Khurmi Fig. 12.19, p. 463.*

- Design load for threaded parts (tightening torsion plus tension): $P_d = 1.3,P$.
- Rod core diameter: $P_d = \frac{\pi}{4}d_c^2\sigma_t$ (pick next coarse metric thread $d$).
- Coupler nut length (shear): $P_d = \pi d_c l,\tau$; practical floor $l = d$ to $1.25d$ (steel) or $1.5d$ to $2d$ (cast iron).
- Thread crushing check: $P_d = \frac{\pi}{4}(d^2 - d_c^2),n,l,\sigma_c$, with $n = 1/p$ threads per mm.
- Coupler nut OD $D$ (direct load $P$): $P = \frac{\pi}{4}(D^2 - d^2)\sigma_t$; practical $D = 1.25d$ to $1.5d$.
- Coupler OD $D_2$ (direct load $P$): $P = \frac{\pi}{4}(D_2^2 - D_1^2)\sigma_t$, with $D_1 = d + 6\text{ mm}$; practical $D_2 = 1.5d$ to $1.7d$, $L = 6d$, coupler wall $0.75d$, nut wall $0.5d$.

## 3. Worked answers

### 1. Socket and spigot cotter joint (Khurmi Example 12.1)

Given: $P = 30,000\text{ N}$ (reversing), $\sigma_t = 50\text{ MPa}$, $\tau = 35\text{ MPa}$, $\sigma_c = 90\text{ MPa}$, $t = d_2/4$.

- $d = \sqrt{\dfrac{4(30,000\text{ N})}{\pi(50\text{ N/mm}^2)}} = 27.64\text{ mm} \to \boxed{d = 28\text{ mm}}$
- $30,000\text{ N} = \left(\dfrac{\pi}{4} - \dfrac{1}{4}\right)d_2^2(50\text{ N/mm}^2) \implies d_2 = 33.48\text{ mm}$ (trial $34\text{ mm}$, $t = 8.5\text{ mm}$)
- Crushing check: $\sigma_c = \dfrac{30,000\text{ N}}{(34\text{ mm})(8.5\text{ mm})} = 103.8\text{ MPa} > 90\text{ MPa}$ (unsafe)
- Re-size $d_2$: $30,000\text{ N} = \dfrac{d_2^2}{4}(90\text{ N/mm}^2) \implies d_2 = 36.51\text{ mm} \to \boxed{d_2 = 40\text{ mm},\ t = 10\text{ mm}}$
- Socket OD: $\dfrac{\pi}{4}(d_1^2 - 40^2) - 10(d_1 - 40) = \dfrac{30,000}{50} \implies d_1^2 - 12.73,d_1 - 1854.6 = 0 \implies d_1 = 49.90\text{ mm} \to \boxed{d_1 = 50\text{ mm}}$
- Cotter width: $b = \dfrac{30,000\text{ N}}{2(10\text{ mm})(35\text{ N/mm}^2)} = 42.86\text{ mm} \to \boxed{b = 43\text{ mm}}$
- Socket collar: $d_4 = 40 + \dfrac{30,000\text{ N}}{(10\text{ mm})(90\text{ N/mm}^2)} = 73.33\text{ mm} \to \boxed{d_4 = 75\text{ mm}}$
- Collar thickness: $c = \dfrac{30,000\text{ N}}{2(75 - 40\text{ mm})(35\text{ N/mm}^2)} = 12.24\text{ mm} \to \boxed{c = 12\text{ mm}}$[^1]
- Spigot end: $a = \dfrac{30,000\text{ N}}{2(40\text{ mm})(35\text{ N/mm}^2)} = 10.71\text{ mm} \to \boxed{a = 11\text{ mm}}$
- Spigot collar: $d_3 = \sqrt{40^2 + \dfrac{4(30,000\text{ N})}{\pi(90\text{ N/mm}^2)}} = 44.99\text{ mm} \to \boxed{d_3 = 45\text{ mm}}$
- Spigot collar shear: $t_1 = \dfrac{30,000\text{ N}}{\pi(40\text{ mm})(35\text{ N/mm}^2)} = 6.82\text{ mm} \to \boxed{t_1 = 8\text{ mm}}$
- Empirical: $\boxed{l = 4(28) = 112\text{ mm}}$, $e = 1.2(28) = 33.6\text{ mm} \to \boxed{e = 34\text{ mm}}$

### 2. Sleeve and cotter joint (Khurmi Example 12.2)

Given: $P = 60,000\text{ N}$, $\sigma_t = 60\text{ MPa}$, $\tau = 70\text{ MPa}$, $\sigma_c = 125\text{ MPa}$, $t = d_2/4$.

- $d = \sqrt{\dfrac{4(60,000\text{ N})}{\pi(60\text{ N/mm}^2)}} = 35.68\text{ mm} \to \boxed{d = 36\text{ mm}}$
- $d_2 = \sqrt{\dfrac{60,000\text{ N}}{0.5354(60\text{ N/mm}^2)}} = 43.22\text{ mm} \to \boxed{d_2 = 44\text{ mm},\ t = 11\text{ mm}}$
- Crushing check: $\sigma_c = \dfrac{60,000\text{ N}}{(44\text{ mm})(11\text{ mm})} = 124.0\text{ MPa} < 125\text{ MPa}$ (safe)
- Sleeve OD: $d_1^2 - 14.01,d_1 - 2593 = 0 \implies d_1 = 58.40\text{ mm} \to \boxed{d_1 = 60\text{ mm}}$
- Cotter width: $b = \dfrac{60,000\text{ N}}{2(11\text{ mm})(70\text{ N/mm}^2)} = 38.96\text{ mm} \to \boxed{b = 40\text{ mm}}$
- End distances: $a = \dfrac{60,000\text{ N}}{2(44\text{ mm})(70\text{ N/mm}^2)} = 9.74\text{ mm} \to \boxed{a = 10\text{ mm}}$; $c = \dfrac{60,000\text{ N}}{2(60 - 44\text{ mm})(70\text{ N/mm}^2)} = 26.79\text{ mm} \to \boxed{c = 28\text{ mm}}$

### 3. Gib and cotter strap end (Khurmi Example 12.3)

Given: $P = 50,000\text{ N}$, $d = 75\text{ mm}$, $\sigma_t = 25\text{ MPa}$, $\tau = 20\text{ MPa}$, single gib.

- $\boxed{B_1 = 75\text{ mm}}$; $t = \dfrac{75\text{ mm}}{4} = 18.75\text{ mm} \to \boxed{t = t_2 = l_3 = 20\text{ mm}}$
- $t_1 = \dfrac{50,000\text{ N}}{2(75\text{ mm})(25\text{ N/mm}^2)} = 13.33\text{ mm} \to \boxed{t_1 = 15\text{ mm}}$
- $t_3 = \dfrac{(15\text{ mm})(75\text{ mm})}{75 - 20\text{ mm}} = 20.45\text{ mm} \to \boxed{t_3 = 21\text{ mm}}$
- $B = \dfrac{50,000\text{ N}}{2(20\text{ mm})(20\text{ N/mm}^2)} = 62.5\text{ mm} \to \boxed{B = 65\text{ mm}}$
- $b_1 = 0.55(65\text{ mm}) = 35.75\text{ mm} \to \boxed{b_1 = 36\text{ mm}}$; $b = 0.45(65\text{ mm}) = 29.25\text{ mm} \to \boxed{b = 30\text{ mm}}$
- $t_4 = 1.25(15\text{ mm}) = 18.75\text{ mm} \to \boxed{t_4 = 20\text{ mm}}$; $\boxed{l_1 = 30\text{ mm}}$; $l_2 = 2.5(15\text{ mm}) = 37.5\text{ mm} \to \boxed{l_2 = 40\text{ mm}}$

### 4. Knuckle joint (Khurmi Example 12.7)

Given: $P = 150,000\text{ N}$, $\sigma_t = 75\text{ MPa}$, $\tau = 60\text{ MPa}$, $\sigma_c = 150\text{ MPa}$.

- $d = \sqrt{\dfrac{4(150,000\text{ N})}{\pi(75\text{ N/mm}^2)}} = 50.46\text{ mm} \to \boxed{d = d_1 = 52\text{ mm}}$
- Empirical: $\boxed{d_2 = 104\text{ mm},\ d_3 = 78\text{ mm},\ t = 65\text{ mm},\ t_1 = 40\text{ mm},\ t_2 = 26\text{ mm}}$ (from $0.75 \times 52 = 39\text{ mm}$)
- Pin double shear: $\tau = \dfrac{150,000\text{ N}}{2(\pi/4)(52\text{ mm})^2} = \boxed{35.3\text{ MPa}} < 60\text{ MPa}$
- Single eye: $\sigma_t = \tau = \sigma_c = \dfrac{150,000\text{ N}}{(104 - 52\text{ mm})(65\text{ mm})} = \boxed{44.4\text{ MPa}}$ (safe)
- Fork: $\sigma_t = \tau = \sigma_c = \dfrac{150,000\text{ N}}{(104 - 52\text{ mm})(2 \times 40\text{ mm})} = \boxed{36.1\text{ MPa}}$ (safe)

### 5. Turnbuckle (Khurmi Example 12.9)

Given: $P = 50,000\text{ N}$, $\sigma_t = 75\text{ MPa}$, $\tau = 37.5\text{ MPa}$, $\sigma_c = 90\text{ MPa}$.

- $P_d = 1.3(50,000\text{ N}) = 65,000\text{ N}$
- $d_c = \sqrt{\dfrac{4(65,000\text{ N})}{\pi(75\text{ N/mm}^2)}} = 33.22\text{ mm} \to$ select $\boxed{\text{M39}\ (d = 39\text{ mm},\ d_c = 34.093\text{ mm},\ p = 4\text{ mm})}$
- Nut length (shear): $l = \dfrac{65,000\text{ N}}{\pi(34.093\text{ mm})(37.5\text{ N/mm}^2)} = 16.18\text{ mm}$[^2]; steel floor $l = d$ governs $\to \boxed{l = 39\text{ mm}}$
- Crushing check ($n = 0.25\text{ mm}^{-1}$): $\sigma_c = \dfrac{65,000\text{ N}}{\frac{\pi}{4}(39^2 - 34.093^2)(0.25)(39)\text{ mm}^2} = \boxed{23.7\text{ MPa}} < 90\text{ MPa}$
- Nut OD: $D = \sqrt{39^2 + \dfrac{4(50,000\text{ N})}{\pi(75\text{ N/mm}^2)}} = 48.68\text{ mm}$; floor $1.25d = 48.75\text{ mm} \to \boxed{D = 50\text{ mm}}$
- Coupler OD ($D_1 = 39 + 6 = 45\text{ mm}$): $D_2 = \sqrt{45^2 + \dfrac{4(50,000\text{ N})}{\pi(75\text{ N/mm}^2)}} = 53.61\text{ mm}$; floor $1.5d = 58.5\text{ mm} \to \boxed{D_2 = 60\text{ mm}}$
- $\boxed{L = 6(39) = 234\text{ mm}}$, coupler wall $\boxed{30\text{ mm}}$, nut wall $\boxed{20\text{ mm}}$

## 4. Traps

1. **Cotter double shear.** A through cotter always shears on two planes: use $2bt$, never $bt$.
2. **Subtract the slot area.** Spigot tension uses $\frac{\pi}{4}d_2^2 - d_2 t$, and socket or sleeve tension uses $\frac{\pi}{4}(d_1^2 - d_2^2) - (d_1 - d_2)t$.
3. **Mandatory crushing check.** A spigot sized for tension across the slot often fails in crushing ($P = d_2 t,\sigma_c$). Check crushing immediately and re-size $d_2$ if it exceeds $\sigma_c$.
4. **Cotter thickness basis.** Use $t = d_2/4$ (spigot or enlarged rod end), not $d/4$. For tapered piston-rod crosshead joints, $t = 0.3,d_2$.
5. **Taper limits and draw clearance.** Taper stays between 1 in 48 and 1 in 24 without a lock (up to 1 in 8 only with a taper pin or set screw). Draw clearance is 2 to 3 mm on opposite walls of the spigot and socket slots.
6. **Sleeve cotter orientation.** The tapered sides of the two cotters must face each other toward the middle of the sleeve.
7. **Gib placement and width split.** Gib thickness equals cotter thickness ($t$). A single gib sits on the outside and takes $0.55B$ (cotter $0.45B$). Do not forget the factor of 2 for the two strap legs in $P = 2B_1 t_1 \sigma_t$.
8. **Knuckle pin double shear and bending split.** Pin shear area is $2(\frac{\pi}{4}d_1^2)$, not $\frac{\pi}{4}d_1^2$. Khurmi sets $d_1 = d$ empirically and omits the bending check in worked examples, whereas Bhandari sizes $d_1$ directly from $\sigma_b = 32M/(\pi d_1^3)$. Follow the convention asked.
9. **Eye net area and fork double thickness.** Eye tension and shear use $(d_2 - d_1)t$, never $d_2 t$. Every fork area uses $2t_1$, and $t_1 = 0.75d > t/2$ to stop the fork legs from deflecting outward.
10. **Cotter vs. knuckle application.** Steam-engine piston rod to crosshead is a cotter joint; valve rod to eccentric rod is a knuckle joint.
11. **Turnbuckle $1.3P$ scope and nut-length floor.** Apply $P_d = 1.3P$ and core diameter $d_c$ to the threaded rod, thread shear, and thread crushing, but use direct load $P$ for nut OD $D$ and coupler OD $D_2$. Compare the shear length $l$ against the practical floor ($d$ for steel, $1.5d$ for cast iron) and keep the larger.

[^1]: Exact division gives $c = 30,000 / 2450 = 12.24\text{ mm}$. Khurmi rounds down to $12\text{ mm}$ ($\tau = 35.7\text{ MPa}$); adopting $13\text{ mm}$ keeps $\tau$ strictly below $35\text{ MPa}$ (Khurmi Ch. 12, p. 438).

[^2]: Khurmi prints $\pi(34.093),l,(37.5) = 4107,l$ (a digit transposition for $4016.5,l$), then divides $65,000 / 4017 = 16.2\text{ mm}$ on the next line (Khurmi Ch. 12, p. 466).
