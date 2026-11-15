---
title: Machine Design One-Night Reading Pack
type: reading-pack
area: Machine Design
topic: Stresses, Shafts, Keys and Couplings
subtopic:
  - Simple stresses
  - Torsional and bending stresses
  - Variable stresses and fatigue
  - Keys and couplings
  - Shafts
source: "Khurmi and Gupta, A Textbook of Machine Design, Chapters 4, 5, 6, 13 and 14; lecture decks Mechanical Shafts and Keys and Coupling (Group 3)"
days: 1
status: unread
board-subject: Machine Design
tags:
  - machine-design
  - board-review
  - reading-pack
created: 2026-09-16
---

# Machine Design One-Night Reading Pack

**Coverage.** Simple stresses (Ch. 4), torsional and bending stresses (Ch. 5), variable stresses and fatigue (Ch. 6), keys and couplings (Ch. 13), and shafts (Ch. 14). The two lecture decks, *Mechanical Shafts* and *Keys and Coupling* (Group 3), are covered too: their extra material sits in the matching sections of Parts B, D and E, labelled with its source.

**What this pack does.** Every formula printed in the five chapters and the two lecture decks is stated here, explained, and used in at least one worked example. The examples are new problems written for this pack, not copies of the textbook examples, so you practise the method rather than recall the book's numbers. Three examples in Part E solve exercises that the shafts lecture leaves unsolved; they are marked optional. Each example follows the same order: **Problem**, **Given**, **Solution**, **Notes**.

**Where the sources are wrong.** The chapters contain a number of misprints, a few of them serious, and the two lecture decks contain some errors of their own. Each one is flagged in an orange warning box where it occurs, and every warning ends with a green **Correct** box that states the formula, value or method to use instead. All of them are collected in the errata table in Part F, with the section of this pack where each is discussed.

**Figures.** The diagrams come from Mallare's Machine Design 1 lesson slides and are cited as Mallare L01, L03 or L04 with the slide number. The same figures appear in [[14.1 Introduction to Machine Design]], [[14.3 Shaft Design]] and [[14.4 Keys and Couplings]].

## How to use tonight

Work in blocks and take the breaks. For each computational example, write down the governing equation and the free-body or stress picture before you read the solution. Most board mistakes happen in that setup step, not in the arithmetic. Convert every angle of twist to radians before it enters $T/J = C\theta/l$. Calculator angle mode matters only for sines, cosines and tangents, and those appear here in degrees (gear pressure angles, belt and load inclinations).

| Block | Clock | Content | Minutes |
|---|---|---|---|
| 0 | 0:00 to 0:10 | Orientation, units, notation | 10 |
| 1 | 0:10 to 1:05 | Part A. Simple stresses, Ch. 4 | 55 |
| Break | 1:05 to 1:10 | Stand up, water | 5 |
| 2 | 1:10 to 2:35 | Part B. Torsion, bending, combined stress, Ch. 5 | 85 |
| Break | 2:35 to 2:45 | Short walk | 10 |
| 3 | 2:45 to 3:50 | Part C. Variable stresses and fatigue, Ch. 6 | 65 |
| Break | 3:50 to 3:55 | Stretch | 5 |
| 4 | 3:55 to 5:00 | Part D. Keys and couplings, Ch. 13 and the keys report | 65 |
| Break | 5:00 to 5:05 | Stand up | 5 |
| 5 | 5:05 to 6:15 | Part E. Shafts, Ch. 14 and the shafts lecture | 70 |
| 6 | 6:15 to 6:35 | Part F. Formula sheet, errata, self-check | 20 |

**Contents**

- [[#Part A. Simple stresses in machine parts, Chapter 4|Part A. Simple stresses, Ch. 4]] (Examples 4.1 to 4.17)
- [[#Part B. Torsional and bending stresses in machine parts, Chapter 5|Part B. Torsion, bending and combined stress, Ch. 5]] (Examples 5.1 to 5.21)
- [[#Part C. Variable stresses in machine parts, Chapter 6|Part C. Variable stresses and fatigue, Ch. 6]] (Examples 6.1 to 6.14)
- [[#Part D. Keys and couplings, Chapter 13|Part D. Keys and couplings, Ch. 13]] (Examples 13.1 to 13.14)
- [[#Part E. Shafts, Chapter 14|Part E. Shafts, Ch. 14]] (Examples 14.1 to 14.19)
- [[#Part F. Formula sheet, errata and self-check|Part F. Formula sheet, errata and self-check]]

Total: about 6 hours 35 minutes including breaks, or about 6 hours 50 minutes with the three optional lecture exercises in Part E (Examples 14.6, 14.17 and 14.18). **For a night closer to 6 hours**, leave out those three exercises, skim the commercial-coupling table in D4 and the procedure in E10, and read only the discussion and **Solution** lines of the longer design examples (13.9 to 13.12 and 14.11). If you still fall behind, do the same for Examples 5.9 to 5.12 and 14.19, and come back to the arithmetic in the morning.

## Units, notation and conventions

Work in newtons and millimetres wherever you can. Then every stress comes out directly in MPa and every torque in N·mm.

$$
1\ \text{MPa} = 1\ \text{N/mm}^2, \qquad 1\ \text{GPa} = 1\ \text{kN/mm}^2 = 10^3\ \text{N/mm}^2
$$

Power, torque and speed, in the form the chapters use (power in W, torque in N·m, speed in rpm):

$$
P = \frac{2\pi N T}{60} = T\,\omega, \qquad \omega = \frac{2\pi N}{60}
$$

**Board supplement (not in these chapters).** English-unit items use $P_{\text{hp}} = \dfrac{2\pi N T}{33\,000}$ with $T$ in ft·lb, or $P_{\text{hp}} = \dfrac{T N}{63\,025}$ with $T$ in in·lb. Both take $N$ in rpm.

| Symbol | Meaning in these chapters |
|---|---|
| $E$ | Young's modulus |
| $C$ (also $G$ or $N$) | Modulus of rigidity. Khurmi writes $C$ in Ch. 4, 5 and 13 and $G$ in Ch. 14, where $C$ is reused for the Euler end-fixity coefficient |
| $\dfrac{1}{m}$ or $\mu$ | Poisson's ratio. Khurmi often writes $m$ for its reciprocal |
| $K$ | Bulk modulus in Ch. 4; radius of gyration in Ch. 14 |
| $k$ | Ratio $d_i/d_o$ for a hollow shaft; radius of gyration in Table 5.1 |
| $\text{F.S.}$ | Factor of safety |
| $\theta$ | Angle of twist, **always in radians** inside $T/J = C\theta/l$ |

**Status labels.** Some relations are exact results of elasticity within stated assumptions; others are empirical fits or design conventions. The pack marks the second kind as *empirical* or *rule*, because a board item can hinge on knowing which is which.

**Typical constants used in the examples.** Steel: $E = 200$ to $210$ GPa, $C = 80$ to $84$ GPa, $\mu \approx 0.25$ to $0.3$. These are the values the chapters use; the examples state the value they take each time.

---

## Part A. Simple stresses in machine parts, Chapter 4

*Block 1, about 55 minutes.*

Machine parts carry forces that come from the energy being transmitted, the weight of the machine, frictional resistance, the inertia of reciprocating parts, changes of temperature, and unbalance of moving parts. This chapter treats the simplest response to those forces: a uniform stress on a single section. Everything later in the night is built on these definitions, so read them for precision rather than speed.

### A1. Loads, stress and strain

The chapter recognises four kinds of load:

1. **Dead or steady load.** Constant in magnitude and direction.
2. **Live or variable load.** Changes continually.
3. **Suddenly applied or shock load.** Applied or removed suddenly.
4. **Impact load.** Applied with an initial velocity.

![[14.1-03-compressive-tensile-shear-forces.png|320]]
*Compressive force, tensile force and shear force on a member. Mallare L01, slide 7.*

A part resists a dead load more easily than a live load, and a live load more easily than a shock load. This ordering is the reason the factors of safety in Table 4.3 grow from left to right.

**Stress** is the internal resisting force per unit area of a section. **Strain** is the deformation per unit length.

$$
\sigma = \frac{P}{A}, \qquad \varepsilon = \frac{\delta l}{l} \quad\text{so}\quad \delta l = \varepsilon\, l
$$

For a tensile load these are the tensile stress $\sigma_t$ and tensile strain $\varepsilon_t$; for a compressive load they are $\sigma_c$ and $\varepsilon_c$. In both cases the area $A$ is the section **at right angles** to the load. A tensile load lengthens the bar and reduces its section; a compressive load does the reverse.

Units: $1\ \text{Pa} = 1\ \text{N/m}^2$, $1\ \text{MPa} = 10^6\ \text{N/m}^2 = 1\ \text{N/mm}^2$, and $1\ \text{GPa} = 10^9\ \text{N/m}^2 = 1\ \text{kN/mm}^2$.

> [!tip] Quick fact
> Four kinds of load: dead (steady), live (variable), suddenly applied (shock), and impact, which is applied with an initial velocity.

### A2. Hooke's law and Young's modulus

Within the elastic limit, stress is proportional to strain. The constant of proportionality is Young's modulus.

![[14.1-05-hookes-law-elastic-region.png|420]]
*Elastic region of the stress-strain curve: its slope is Young's modulus E. Mallare L01, slide 9.*

$$
\sigma = E\,\varepsilon, \qquad E = \frac{\sigma}{\varepsilon} = \frac{P\,l}{A\,\delta l} \quad\Longrightarrow\quad \delta l = \frac{P\,l}{A\,E}
$$

*Status:* Hooke's law is an experimental proportionality, valid up to the limit of proportionality. It holds equally in tension and compression.

**Table 4.1. Young's modulus of common materials**

| Material | $E$, GPa |
|---|---|
| Steel and nickel | 200 to 220 |
| Wrought iron | 190 to 200 |
| Cast iron | 100 to 160 |
| Copper | 90 to 110 |
| Brass | 80 to 90 |
| Aluminium | 60 to 80 |
| Timber | 10 |

> [!example] Example 4.1. Direct stress and elongation of a tie rod
> **Problem.** A round steel tie rod 25 mm in diameter and 2.0 m long carries an axial pull of 60 kN. Find the tensile stress, the strain and the elongation.
>
> **Given**
>
> - $d = 25\ \text{mm}$, $l = 2000\ \text{mm}$
> - $P = 60\ \text{kN} = 60\,000\ \text{N}$
> - $E = 200\ \text{GPa} = 200\times10^3\ \text{N/mm}^2$
>
> **Solution**
> $$
> \begin{aligned}
> A &= \frac{\pi}{4}(25)^2 = 490.9\ \text{mm}^2\\
> \sigma_t &= \frac{P}{A} = \frac{60\,000}{490.9} = 122.2\ \text{MPa}\\
> \varepsilon_t &= \frac{\sigma_t}{E} = \frac{122.2}{200\times10^3} = 6.11\times10^{-4}\\
> \delta l &= \varepsilon_t\, l = 6.11\times10^{-4}\times 2000 = 1.22\ \text{mm}
> \end{aligned}
> $$
>
> **Notes**
>
> - Check with the one-line form: $\delta l = Pl/(AE) = (60\,000)(2000)/[(490.9)(200\times10^3)] = 1.22$ mm.
> - Keep N and mm throughout; E must then be in N/mm², not GPa.

> [!example] Example 4.2. Sizing a piston rod in compression
> **Problem.** A pneumatic cylinder has a bore of 250 mm and a maximum air pressure of 0.8 MPa. The piston rod is 900 mm long and its allowable compressive stress is 45 MPa. Find the rod diameter and the shortening of the rod under full load.
>
> **Given**
>
> - $D = 250\ \text{mm}$, $p = 0.8\ \text{N/mm}^2$
> - $\sigma_c = 45\ \text{MPa}$, $l = 900\ \text{mm}$
> - $E = 210\ \text{GPa}$
>
> **Solution**
> $$
> \begin{aligned}
> P &= \frac{\pi}{4}D^2\,p = \frac{\pi}{4}(250)^2(0.8) = 39\,270\ \text{N}\\
> A_{\text{req}} &= \frac{P}{\sigma_c} = \frac{39\,270}{45} = 872.7\ \text{mm}^2 \;\Rightarrow\; d = \sqrt{\frac{4(872.7)}{\pi}} = 33.3\ \text{mm}
> \end{aligned}
> $$
> Take $d = 35$ mm. Then
> $$
> \begin{aligned}
> A &= \frac{\pi}{4}(35)^2 = 962.1\ \text{mm}^2, \qquad \sigma_c = \frac{39\,270}{962.1} = 40.8\ \text{MPa}\\
> \delta l &= \frac{P\,l}{A\,E} = \frac{(39\,270)(900)}{(962.1)(210\times10^3)} = 0.175\ \text{mm}
> \end{aligned}
> $$
>
> **Notes**
>
> - The load on the rod is pressure times the **piston** area, while the stress uses the **rod** area. Mixing the two is a common slip.
> - A slender rod must also be checked as a column. The chapter ignores buckling, so do the same unless a problem asks for it.

> [!tip] Quick fact
> Hooke's law holds up to the proportional limit: $\sigma = E\varepsilon$, $\delta l = Pl/(AE)$.

### A3. Shear stress, single and double shear, punching

When two equal and opposite forces act tangentially across a section and tend to slide one part over the other, the stress on that section is a shear stress. The resisting area is **parallel** to the force.

$$
\tau = \frac{\text{tangential force}}{\text{resisting area}}
$$

For a rivet or pin of diameter $d$:

$$
\begin{aligned}
&\text{single shear:} && A = \frac{\pi}{4}d^2, && \tau = \frac{4P}{\pi d^2}\\
&\text{double shear:} && A = 2\times\frac{\pi}{4}d^2, && \tau = \frac{2P}{\pi d^2}
\end{aligned}
$$

Lap joints and single-cover butt joints put the rivets in single shear. Double-cover butt joints, knuckle pins and clevis pins are in double shear.

**Punching.** A punch must shear the plate around the whole cylindrical surface of the hole, so the sheared area is the circumference times the plate thickness:

$$
A = \pi d\, t, \qquad P = A\,\tau_u = \pi d t\,\tau_u
$$

where $\tau_u$ is the ultimate shear strength of the plate.

> [!warning] Misprint in the chapter, the book's Example 4.6
> The book's punching example writes the sheared area as $A = \pi d\times\tau$. The second factor should be the plate thickness $t$; the number the book then computes, $\pi\times60\times5 \approx 942.6\ \text{mm}^2$, does use the thickness.
>
> > [!success] Correct formula
> > $A = \pi d\,t$ (circumference times plate thickness) and $P = \pi d\,t\,\tau_u$. A unit check catches the slip: $\pi d\times t$ is in mm², while $\pi d\times\tau$ would be in N/mm.

> [!example] Example 4.3. Rods and pin of a knuckle joint
> **Problem.** A knuckle joint transmits a pull of 50 kN. The permissible tensile stress in the rods is 80 MPa and the permissible shear stress in the pin is 60 MPa. Find the rod diameter and the pin diameter. What pin diameter would be needed if the pin were in single shear?
>
> **Given**
>
> - $P = 50\,000\ \text{N}$
> - $\sigma_t = 80\ \text{MPa}$ (rods), $\tau = 60\ \text{MPa}$ (pin)
>
> **Solution**
> Rods, in tension:
> $$
> A = \frac{P}{\sigma_t} = \frac{50\,000}{80} = 625\ \text{mm}^2 \;\Rightarrow\; d = \sqrt{\frac{4(625)}{\pi}} = 28.2\ \text{mm}, \text{ use } 30\ \text{mm}
> $$
> Pin, in double shear (it is cut at two sections, one on each side of the eye):
> $$
> P = 2\times\frac{\pi}{4}d_p^2\,\tau \;\Rightarrow\; d_p^2 = \frac{50\,000}{2(\pi/4)(60)} = 530.5 \;\Rightarrow\; d_p = 23.0\ \text{mm}, \text{ use } 24\ \text{mm}
> $$
> With $d_p = 24$ mm the shear stress is $50\,000/[2(\pi/4)(24)^2] = 55.3$ MPa. In single shear, $d_p^2 = 50\,000/[(\pi/4)(60)] = 1061$, so $d_p = 32.6$ mm, about 33 mm.
>
> **Notes**
>
> - Double shear doubles the resisting area, so the required diameter falls by the factor $\sqrt{2}$.
> - Count the sheared sections from the joint geometry, never from habit.

> [!example] Example 4.4. Punching force and the smallest hole a punch can make
> **Problem.** A 25 mm hole is punched in a 10 mm plate whose ultimate shear strength is 320 MPa. Find the punching force and the compressive stress in the punch. If the punch material may carry at most 1000 MPa in compression, what is the smallest hole that can be punched in this plate?
>
> **Given**
>
> - $d = 25\ \text{mm}$, $t = 10\ \text{mm}$, $\tau_u = 320\ \text{MPa}$
> - $\sigma_{c,\text{punch}} = 1000\ \text{MPa}$
>
> **Solution**
> $$
> \begin{aligned}
> P &= \pi d t\,\tau_u = \pi(25)(10)(320) = 251\,300\ \text{N} = 251.3\ \text{kN}\\
> \sigma_{c} &= \frac{P}{(\pi/4)d^2} = \frac{251\,300}{490.9} = 512\ \text{MPa}
> \end{aligned}
> $$
> For the smallest hole, set the punching force equal to the punch's compressive capacity:
> $$
> \pi d t\,\tau_u = \frac{\pi}{4}d^2\,\sigma_c \;\Rightarrow\; d_{\min} = \frac{4t\,\tau_u}{\sigma_c} = \frac{4(10)(320)}{1000} = 12.8\ \text{mm}
> $$
>
> **Notes**
>
> - The sheared area is a cylinder ($\pi d t$), while the punch stress uses its cross-section ($\pi d^2/4$). The ratio of the two is what limits small holes in thick plate.
> - Punching uses the **ultimate** shear strength because the plate must actually fail.

> [!tip] Quick fact
> Punching force $P = \pi d t\,\tau_u$: the sheared area is the circumference of the hole times the plate thickness.
> Pin shear stress: single shear $4P/(\pi d^2)$; double shear $2P/(\pi d^2)$.

### A4. Shear modulus or modulus of rigidity

Within the elastic limit, shear stress is proportional to shear strain $\phi$, which is the angular distortion in radians.

![[14.1-06-shear-modulus-block.png|380]]
*Shear deformation of a block: shear stress over shear strain gives the shear modulus, written G on the slide and C in this pack. Mallare L01, slide 9.*

$$
\tau \propto \phi, \qquad \tau = C\,\phi, \qquad \frac{\tau}{\phi} = C
$$

$C$ is the modulus of rigidity, also written $G$ or $N$.

**Table 4.2. Modulus of rigidity of common materials**

| Material | $C$, GPa |
|---|---|
| Steel | 80 to 100 |
| Wrought iron | 80 to 90 |
| Cast iron | 40 to 50 |
| Copper | 30 to 50 |
| Brass | 30 to 50 |
| Timber | 10 |

> [!example] Example 4.5. Shear strain in a bonded block
> **Problem.** A brass block with a 50 mm by 80 mm base and a height of 30 mm is bonded between two rigid plates. A horizontal force of 40 kN is applied to the top plate. Find the shear stress, the shear strain and the horizontal movement of the top plate. Take $C = 40$ GPa.
>
> **Given**
>
> - $F = 40\,000\ \text{N}$, sheared area $= 50\times 80\ \text{mm}^2$
> - $h = 30\ \text{mm}$, $C = 40\times10^3\ \text{N/mm}^2$
>
> **Solution**
> $$
> \begin{aligned}
> \tau &= \frac{F}{A} = \frac{40\,000}{50\times 80} = 10\ \text{MPa}\\
> \phi &= \frac{\tau}{C} = \frac{10}{40\times10^3} = 2.5\times10^{-4}\ \text{rad}\\
> \delta &= \phi\, h = (2.5\times10^{-4})(30) = 0.0075\ \text{mm}
> \end{aligned}
> $$
>
> **Notes**
>
> - The sheared area is the face parallel to the force, here the 50 by 80 base.
> - Shear strain is an angle; for small angles the sideways movement is simply $\phi$ times the height.

> [!tip] Quick fact
> $\tau = C\phi$, with the shear strain $\phi$ in radians. In this pack $C$ is the shear modulus.

### A5. Bearing stress and bearing pressure

**Bearing (crushing) stress** is the localised compressive stress at the contact surface of two members that are **at rest** relative to each other, as in riveted, cotter and knuckle joints. It is computed on the projected area $d\,t$ of each rivet:

![[14.1-07-bearing-stress-lap-joint.png|420]]
*Bearing stress in a pinned lap joint: the projected area A_b = d × t of the hole carries P_b. Mallare L01, slide 10.*

$$
\sigma_b \;(\text{or } \sigma_c) = \frac{P}{d\,t\,n}
$$

where $n$ is the number of rivets per pitch length in bearing.

**Bearing pressure** is the same idea for surfaces in **relative motion**: journals in bearings, lever pins, crank pins, clutch linings. The true pressure distribution is not uniform, so the design uses the average over the projected area:

$$
p_b = \frac{P}{l\,d}
$$

> [!example] Example 4.6. Crushing in a riveted lap joint, and sizing a journal
> **Problem.** (a) Two 12 mm plates are joined by a lap joint with three 20 mm rivets and carry 45 kN. Find the crushing stress between rivets and plate, and the shear stress in the rivets. (b) A journal carries a radial load of 12 kN with an allowable bearing pressure of 2 MPa and a length equal to 1.5 times the diameter. Find the journal size.
>
> **Given**
>
> - (a) $P = 45\,000\ \text{N}$, $t = 12\ \text{mm}$, $d = 20\ \text{mm}$, $n = 3$
> - (b) $W = 12\,000\ \text{N}$, $p_b = 2\ \text{MPa}$, $l = 1.5\,d$
>
> **Solution**
> $$
> \begin{aligned}
> \text{(a)}\quad \sigma_c &= \frac{P}{d\,t\,n} = \frac{45\,000}{(20)(12)(3)} = 62.5\ \text{MPa}\\
> \tau &= \frac{P}{n(\pi/4)d^2} = \frac{45\,000}{3(314.2)} = 47.7\ \text{MPa}\\
> \text{(b)}\quad W &= p_b\, l\, d = p_b(1.5d)d \;\Rightarrow\; d = \sqrt{\frac{12\,000}{2(1.5)}} = 63.2\ \text{mm}
> \end{aligned}
> $$
> Take $d = 65$ mm and $l = 1.5(65) = 97.5$ mm. The actual pressure is $12\,000/[(97.5)(65)] = 1.89$ MPa.
>
> **Notes**
>
> - In a lap joint the rivets are in single shear, so the shear area per rivet is one circle.
> - Bearing stress uses $d\,t$, a rectangle, not the circle. The board likes to offer the circle-area answer as a distractor.

> [!tip] Quick fact
> Bearing stress is for members at rest (riveted, cotter, knuckle joints); bearing pressure is for surfaces in relative motion (journals, crank pins). Both use the projected area.

### A6. The stress-strain diagram and tensile-test quantities

A standard specimen is loaded gradually and load and extension are recorded. Stress is load divided by the **original** area; strain is extension divided by the **gauge length**. For mild steel the curve shows these points:

![[14.1-01-stress-strain-diagram-mild-steel.png|520]]
*Stress-strain diagram for mild steel, schematic. The slide labels the points P, E, Y, U and R (proportional limit, elastic limit, yield point, ultimate strength, rupture), where the text here uses A to F. Mallare L01, slide 12.*

1. **Proportional limit (A).** End of the straight line; Hooke's law holds up to here.
2. **Elastic limit (B).** Highest stress with no permanent set. In practice A and B are taken as the same.
3. **Yield points (C and D).** Upper and lower yield points; strain grows with no rise in stress.
4. **Ultimate stress (E).** Maximum load divided by the original area. Necking starts here.
5. **Breaking stress (F).** Load at fracture divided by the original area. It is lower than the ultimate stress only because the original area is used; the **true** stress, based on the necked area, keeps rising along the dotted curve EG.

The two ductility measures are:

$$
\begin{aligned}
\text{percentage reduction in area} &= \frac{A-a}{A}\times100\\
\text{percentage elongation} &= \frac{L-l}{l}\times100
\end{aligned}
$$

where $A$ and $a$ are the original and neck areas, and $l$ and $L$ are the original gauge length and the length after fracture.

**Barba's law.** Geometrically similar specimens deform similarly. Two specimens are similar when they have the same value of

$$
\frac{l}{\sqrt{A}}
$$

and then the same material gives the same percentage elongation and reduction in area.

**Unwin's formula.** The general extension up to maximum load is proportional to gauge length, and the local extension of the neck is proportional to $\sqrt{A}$:

$$
\delta l = b\,l + C\sqrt{A}, \qquad \text{percentage elongation} = \frac{\delta l}{l}\times 100
$$

*Status:* empirical. The constants $b$ and $C$ depend on the material and are found from two tests on specimens of known $l$ and $A$. Dividing Unwin's formula by $l$ gives $b + C\sqrt{A}/l$, which is constant whenever $l/\sqrt{A}$ is constant. That is Barba's law, so the two statements agree.

> [!warning] Misprint in the chapter, the book's Example 4.10
> The book's tensile-test example computes percentage elongation as $(L-l)/L$, with the **final** length in the denominator, and reports 25 %. The definition divides by the **original** gauge length: $(80-60)/60 = 33.3\ \%$.
>
> > [!success] Correct method
> > Divide the extension by the **original** gauge length $l$, with $L$ the length after fracture: percentage elongation $= \dfrac{L-l}{l}\times100$. For the book's numbers this is $(80-60)/60\times100 = 33.3\ \%$, not 25 %. Reduction in area follows the same rule and divides by the **original** area $A$.

> [!example] Example 4.7. Reducing a tensile test
> **Problem.** A steel specimen 12.5 mm in diameter with a 50 mm gauge length gives these results: load at the limit of proportionality 30 kN with an extension of 0.061 mm; yield load 32 kN; maximum load 52 kN; load at fracture 42 kN; gauge length after fracture 64.5 mm; neck diameter 7.8 mm. Find $E$, the yield stress, the ultimate stress, the percentage elongation, the percentage reduction in area, and the nominal and true stresses at fracture.
>
> **Given**
>
> - $d_0 = 12.5\ \text{mm}$, $l = 50\ \text{mm}$, $L = 64.5\ \text{mm}$, $d_{\text{neck}} = 7.8\ \text{mm}$
> - $P_p = 30\ \text{kN}$ at $\delta l = 0.061\ \text{mm}$; $P_y = 32\ \text{kN}$; $P_{\max} = 52\ \text{kN}$; $P_f = 42\ \text{kN}$
>
> **Solution**
> $$
> \begin{aligned}
> A &= \frac{\pi}{4}(12.5)^2 = 122.7\ \text{mm}^2, \qquad a = \frac{\pi}{4}(7.8)^2 = 47.78\ \text{mm}^2\\
> E &= \frac{P_p/A}{\delta l/l} = \frac{30\,000/122.7}{0.061/50} = \frac{244.5}{0.00122} = 200.4\times10^3\ \text{MPa}\\
> \sigma_y &= \frac{32\,000}{122.7} = 260.8\ \text{MPa}, \qquad \sigma_u = \frac{52\,000}{122.7} = 423.7\ \text{MPa}\\
> \text{elongation} &= \frac{64.5-50}{50}\times100 = 29\ \%\\
> \text{reduction in area} &= \frac{122.7-47.78}{122.7}\times100 = 61.1\ \%\\
> \sigma_{\text{break, nominal}} &= \frac{42\,000}{122.7} = 342\ \text{MPa}, \qquad \sigma_{\text{break, true}} = \frac{42\,000}{47.78} = 879\ \text{MPa}
> \end{aligned}
> $$
>
> **Notes**
>
> - Only the modulus uses the proportional-limit data. Yield and ultimate use their own loads over the **original** area.
> - The true fracture stress is more than twice the nominal value. This is why the engineering curve appears to drop after E.

> [!example] Example 4.8. Unwin's constants and Barba's similarity
> **Problem.** Two specimens of the same steel give: specimen 1, $l = 50$ mm, $A = 80$ mm², $\delta l = 14.5$ mm; specimen 2, $l = 200$ mm, $A = 150$ mm², $\delta l = 44.0$ mm. Find Unwin's constants, predict the percentage elongation of a specimen with $l = 100$ mm and $A = 110$ mm², and find the gauge length a 150 mm² specimen needs in order to be similar to specimen 1.
>
> **Given**
>
> - $(l, A, \delta l) = (50, 80, 14.5)$ and $(200, 150, 44.0)$, lengths in mm, areas in mm²
>
> **Solution**
> Write Unwin's formula for both tests, with $\sqrt{80} = 8.944$ and $\sqrt{150} = 12.247$:
> $$
> \begin{aligned}
> 14.5 &= 50\,b + 8.944\,C\\
> 44.0 &= 200\,b + 12.247\,C
> \end{aligned}
> \qquad\Rightarrow\qquad b = 0.1836,\quad C = 0.5950
> $$
> For the third specimen:
> $$
> \delta l = 0.1836(100) + 0.5950\sqrt{110} = 18.36 + 6.24 = 24.6\ \text{mm} \;\Rightarrow\; 24.6\ \%
> $$
> Specimen 1 has $l/\sqrt{A} = 50/8.944 = 5.59$. A 150 mm² specimen is similar when $l = 5.59\times12.247 = 68.5$ mm. Its predicted extension is $0.1836(68.5) + 0.5950(12.247) = 19.85$ mm, which is $29.0\ \%$, the same as specimen 1.
>
> **Notes**
>
> - Specimens 1 and 2 are not similar ($l/\sqrt{A}$ of 5.59 against 16.33), which is why their elongations differ (29 % against 22 %).
> - Always quote the gauge length with a percentage elongation; the number means little without it.

> [!tip] Quick fact
> Breaking stress is lower than ultimate stress only because the original area is used; the true stress keeps rising to fracture.

### A7. Working stress and factor of safety

The **working stress** (design, safe or allowable stress) is kept below the stress at which the part fails. Failure here means loss of function, which for most machine parts is the onset of permanent deformation, not fracture.

$$
\text{F.S.} = \frac{\text{maximum stress}}{\text{working stress}}
$$

$$
\begin{aligned}
\text{ductile material:}\quad \text{F.S.} &= \frac{\text{yield point stress}}{\text{working stress}}\\
\text{brittle material:}\quad \text{F.S.} &= \frac{\text{ultimate stress}}{\text{working stress}}
\end{aligned}
$$

The ultimate-based form may also be used for ductile materials. These relations are for **static** loading; fatigue uses the endurance limit instead (Part C).

The choice of factor depends on: the reliability of material properties and their change in service; the reliability of test results and how well they apply to the actual part; the reliability of the applied load; how certain the mode of failure is; the extent of simplifying assumptions; localised stresses; initial stresses from manufacture; the consequence of failure in loss of life; and the consequence in loss of property.

**Table 4.3. Factors of safety based on ultimate strength** *(rule values)*

| Material | Steady load | Live load | Shock load |
|---|---|---|---|
| Cast iron | 5 to 6 | 8 to 12 | 16 to 20 |
| Wrought iron | 4 | 7 | 10 to 15 |
| Steel | 4 | 8 | 12 to 16 |
| Soft materials and alloys | 6 | 9 | 15 |
| Leather | 9 | 12 | 15 |
| Timber | 7 | 10 to 15 | 20 |

> [!warning] Misprint in the chapter, Art. 4.14
> The text says that a high factor of safety "results in unnecessary risk of failure". The intended statement is the reverse: a **low** factor of safety risks failure, while a needlessly **high** one makes the part heavy and costly.
>
> > [!success] Correct idea
> > A factor of safety that is too **low** risks failure; one that is too **high** is safe but wastes material, weight and cost. Choose the smallest value that covers the uncertainty in the load, the material and the analysis, starting from Table 4.3 for an ultimate-based factor or from the yield-based factor a problem states.

> [!example] Example 4.9. Working stress by two routes
> **Problem.** A round steel tie carries a live load of 18 kN. The steel has $\sigma_y = 250$ MPa and $\sigma_u = 420$ MPa. Find the diameter (a) with a factor of safety of 2.5 on yield, and (b) with the Table 4.3 value on ultimate strength. (c) What working stress does Table 4.3 give for a cast iron part under shock if $\sigma_u = 150$ MPa?
>
> **Given**
>
> - $P = 18\,000\ \text{N}$ (live load)
> - Steel: $\sigma_y = 250\ \text{MPa}$, $\sigma_u = 420\ \text{MPa}$; cast iron: $\sigma_u = 150\ \text{MPa}$
>
> **Solution**
> $$
> \begin{aligned}
> \text{(a)}\quad \sigma_w &= \frac{250}{2.5} = 100\ \text{MPa}, \qquad d = \sqrt{\frac{4(18\,000)}{\pi(100)}} = 15.1\ \text{mm} \;\to\; 16\ \text{mm}\\
> \text{(b)}\quad \sigma_w &= \frac{420}{8} = 52.5\ \text{MPa}, \qquad d = \sqrt{\frac{4(18\,000)}{\pi(52.5)}} = 20.9\ \text{mm} \;\to\; 22\ \text{mm}\\
> \text{(c)}\quad \sigma_w &= \frac{150}{20} \text{ to } \frac{150}{16} = 7.5 \text{ to } 9.4\ \text{MPa}
> \end{aligned}
> $$
>
> **Notes**
>
> - The table values are large because they are applied to **ultimate** strength and also absorb uncertainty about the load. A factor on yield is naturally smaller.
> - Identify the load type first (steady, live or shock); it picks the column of Table 4.3.

> [!tip] Quick fact
> Static load: factor of safety = yield stress / working stress for ductile materials, ultimate stress / working stress for brittle ones.

### A8. Stresses in composite bars

A composite bar is made of two or more materials joined so that they extend or contract together. Two conditions govern it: the **strains are equal**, and the **loads add up**.

$$
P = P_1 + P_2, \qquad \delta l_1 = \frac{P_1 l}{A_1E_1} = \delta l_2 = \frac{P_2 l}{A_2E_2}
$$

Solving the two conditions together:

$$
P_1 = P\,\frac{A_1E_1}{A_1E_1 + A_2E_2}, \qquad P_2 = P\,\frac{A_2E_2}{A_1E_1 + A_2E_2}, \qquad P_1 = P_2\,\frac{A_1E_1}{A_2E_2}
$$

Because the strains are equal,

$$
\frac{\sigma_1}{E_1} = \frac{\sigma_2}{E_2}, \qquad \sigma_1 = \frac{E_1}{E_2}\,\sigma_2, \qquad P = \sigma_1A_1 + \sigma_2A_2
$$

The ratio $E_1/E_2$ is the **modular ratio**. Each material takes load in proportion to its axial stiffness $AE$, not its area alone.

> [!example] Example 4.10. Steel bolt inside a brass sleeve under compression
> **Problem.** A steel rod 20 mm in diameter passes through a brass tube of 25 mm bore and 40 mm outside diameter. Both are 400 mm long and are compressed together between rigid end plates by 60 kN. Find the load and stress in each and the shortening. Take $E_s = 200$ GPa and $E_b = 100$ GPa.
>
> **Given**
>
> - $d_s = 20\ \text{mm}$; brass tube $25/40\ \text{mm}$; $l = 400\ \text{mm}$
> - $P = 60\,000\ \text{N}$, $E_s = 200\times10^3$, $E_b = 100\times10^3\ \text{N/mm}^2$
>
> **Solution**
> $$
> \begin{aligned}
> A_s &= \frac{\pi}{4}(20)^2 = 314.2\ \text{mm}^2, \qquad A_b = \frac{\pi}{4}(40^2-25^2) = 765.8\ \text{mm}^2\\
> A_sE_s &= 62.83\times10^6\ \text{N}, \qquad A_bE_b = 76.58\times10^6\ \text{N}\\
> P_s &= 60\,000\times\frac{62.83}{62.83+76.58} = 27\,040\ \text{N}, \qquad P_b = 32\,960\ \text{N}\\
> \sigma_s &= \frac{27\,040}{314.2} = 86.1\ \text{MPa}, \qquad \sigma_b = \frac{32\,960}{765.8} = 43.0\ \text{MPa}\\
> \delta l &= \frac{P\,l}{A_sE_s + A_bE_b} = \frac{(60\,000)(400)}{139.4\times10^6} = 0.172\ \text{mm}
> \end{aligned}
> $$
>
> **Notes**
>
> - Check: $\sigma_s/\sigma_b = 2.0 = E_s/E_b$, the modular ratio.
> - The brass carries more load than the steel here even though its stress is lower, because its area is much larger.

> [!tip] Quick fact
> In a composite bar the strains are equal, so $\sigma_1/E_1 = \sigma_2/E_2$.

### A9. Thermal stresses

A bar free to expand develops no stress when heated. If the expansion is prevented, the suppressed strain produces a stress.

![[14.1-37-bar-with-gap-between-walls.png|300]]
*Bar fixed to the left wall with a small gap to the right wall: only the expansion beyond the gap is blocked. Mallare L01, slide 49.*

$$
\delta l = l\,\alpha\,t, \qquad \varepsilon = \frac{\delta l}{l} = \alpha\,t, \qquad \sigma_{th} = \alpha\,t\,E
$$

If the supports yield by an amount $\Delta$, only the part of the free expansion that is actually prevented produces stress: $\sigma = E(l\alpha t - \Delta)/l$.

**Dissimilar materials.** When two materials with different coefficients are fastened together and heated, the one with the **higher** coefficient is put in **compression** and the one with the lower coefficient in **tension**. The compatibility statement is that the sum of the two elastic deformations equals the difference in free expansion.

**Shrink-fitted tyre.** A thin tyre of bore $d$ is heated until its circumference reaches that of a wheel of diameter $D > d$, slipped on, and allowed to cool. If the wheel is taken as rigid:

$$
\varepsilon = \frac{\pi D - \pi d}{\pi d} = \frac{D-d}{d}, \qquad \sigma = E\,\varepsilon = \frac{E(D-d)}{d}
$$

and the heating needed satisfies $\pi D = \pi d\,(1 + \alpha t)$, so $\alpha t = (D-d)/d$.

> [!example] Example 4.11. Bar between walls, rigid and yielding
> **Problem.** A steel bar 30 mm in diameter and 1.5 m long is fixed between two walls at 20 °C with no stress. Find the stress and the wall force when the temperature reaches 70 °C (a) if the walls are rigid, (b) if the walls give way by a total of 0.3 mm.
>
> **Given**
>
> - $l = 1500\ \text{mm}$, $d = 30\ \text{mm}$, $t = 50\ \text{°C}$
> - $\alpha = 12\times10^{-6}\ \text{per °C}$, $E = 200\times10^3\ \text{N/mm}^2$
>
> **Solution**
> $$
> \begin{aligned}
> \text{free expansion} &= l\,\alpha\,t = 1500(12\times10^{-6})(50) = 0.90\ \text{mm}\\
> \text{(a)}\quad \sigma &= \alpha\,t\,E = (12\times10^{-6})(50)(200\times10^3) = 120\ \text{MPa (C)}\\
> F &= \sigma A = 120\times\frac{\pi}{4}(30)^2 = 84\,820\ \text{N}\\
> \text{(b)}\quad \sigma &= E\,\frac{0.90-0.30}{1500} = 80\ \text{MPa}\\
> F &= 80(706.9) = 56\,550\ \text{N}
> \end{aligned}
> $$
>
> **Notes**
>
> - The rigid-wall stress does not depend on length or diameter; only the force does.
> - Heating a restrained bar gives compression, cooling gives tension.

> [!example] Example 4.12. Shrink-fitting a steel tyre
> **Problem.** A thin steel tyre is to be shrunk onto a wheel 900 mm in diameter so that the hoop stress after fitting is 120 MPa. Find the bore of the tyre and the least temperature rise needed to slip it on. Take $E = 200$ GPa and $\alpha = 11.5\times10^{-6}$ per °C.
>
> **Given**
>
> - $D = 900\ \text{mm}$, $\sigma = 120\ \text{MPa}$
> - $E = 200\times10^3\ \text{N/mm}^2$, $\alpha = 11.5\times10^{-6}\ \text{per °C}$
>
> **Solution**
> $$
> \begin{aligned}
> \frac{D-d}{d} &= \frac{\sigma}{E} = \frac{120}{200\times10^3} = 6\times10^{-4}\\
> d &= \frac{D}{1 + 6\times10^{-4}} = \frac{900}{1.0006} = 899.46\ \text{mm}\\
> \alpha\,t &= \frac{D-d}{d} = 6\times10^{-4} \;\Rightarrow\; t = \frac{6\times10^{-4}}{11.5\times10^{-6}} = 52.2\ \text{°C}
> \end{aligned}
> $$
>
> **Notes**
>
> - The interference is only 0.54 mm on 900 mm. Small diametral differences produce large hoop stresses.
> - In the shop the tyre is heated further than this minimum to give clearance for slipping it on.

> [!example] Example 4.13. Brass rod pinned inside a steel tube, then heated
> **Problem.** A brass rod 30 mm in diameter sits inside a steel tube of 32 mm bore and 44 mm outside diameter. They are the same length and are pinned together at each end by a 14 mm pin through both. The assembly is heated by 60 °C. Find the stresses in the rod, the tube and the pins. Take $E_s = 200$ GPa, $E_b = 100$ GPa, $\alpha_s = 12\times10^{-6}$ and $\alpha_b = 19\times10^{-6}$ per °C.
>
> **Given**
>
> - Brass: $d = 30\ \text{mm}$; steel tube: $32/44\ \text{mm}$; pins $d_p = 14\ \text{mm}$
> - $t = 60\ \text{°C}$; moduli and coefficients as stated
>
> **Solution**
> Brass expands more, so it goes into compression and the steel into tension, both carrying the same force $P$.
> $$
> \begin{aligned}
> A_b &= \frac{\pi}{4}(30)^2 = 706.9\ \text{mm}^2\\
> A_s &= \frac{\pi}{4}(44^2-32^2) = 716.3\ \text{mm}^2\\
> (\alpha_b-\alpha_s)\,t &= (19-12)\times10^{-6}\times60 = 4.2\times10^{-4}\\
> P\left(\frac{1}{A_bE_b} + \frac{1}{A_sE_s}\right) &= 4.2\times10^{-4}\\
> P\left(1.415\times10^{-8} + 0.698\times10^{-8}\right) &= 4.2\times10^{-4} \;\Rightarrow\; P = 19\,880\ \text{N}\\
> \sigma_b &= \frac{19\,880}{706.9} = 28.1\ \text{MPa (C)}\\
> \sigma_s &= \frac{19\,880}{716.3} = 27.8\ \text{MPa (T)}\\
> \tau_{\text{pin}} &= \frac{P}{2(\pi/4)d_p^2} = \frac{19\,880}{2(153.9)} = 64.6\ \text{MPa}
> \end{aligned}
> $$
>
> **Notes**
>
> - The length $l$ cancels because every term is a strain.
> - Each pin is in double shear: it is cut where it crosses the gap on each side of the rod.

> [!tip] Quick fact
> Fully restrained bar: $\sigma = \alpha t E$.
> Two materials fastened together and heated: the one with the higher coefficient goes into compression, the other into tension.

### A10. Poisson's ratio and volumetric strain

Every direct stress produces a **linear strain** in its own direction and a **lateral strain** of opposite sign in every direction at right angles to it. Within the elastic limit their ratio is constant:

![[14.1-11-poissons-ratio.png|320]]
*A bar stretched along its length gets thinner: Poisson's ratio is lateral strain over longitudinal strain. Mallare L01, slide 15.*

$$
\frac{\text{lateral strain}}{\text{linear strain}} = \text{constant} = \frac{1}{m} = \mu
$$

**Table 4.4. Poisson's ratio**

| Material | $1/m$ or $\mu$ |
|---|---|
| Steel | 0.25 to 0.33 |
| Cast iron | 0.23 to 0.27 |
| Copper | 0.31 to 0.34 |
| Brass | 0.32 to 0.42 |
| Aluminium | 0.32 to 0.36 |
| Concrete | 0.08 to 0.18 |
| Rubber | 0.45 to 0.50 |

**Volumetric strain** is the change in volume per unit volume.

$$
\varepsilon_v = \frac{\delta V}{V}
$$

For a rectangular bar under a single axial force, with $\varepsilon$ the linear strain:

$$
\varepsilon_v = \varepsilon\left(1-\frac{2}{m}\right)
$$

For three mutually perpendicular stresses:

$$
\varepsilon_v = \varepsilon_x + \varepsilon_y + \varepsilon_z
$$

The first form is the second with $\varepsilon_y = \varepsilon_z = -\varepsilon/m$.

> [!warning] Misprint in the chapter, the book's Example 4.17
> The book's volume-change example prints the volumetric strain as $1.4\times10^{3}$. The next line of the same example uses $1.4\times10^{-3}$, which is the right value, so its final answer stands.
>
> > [!success] Correct value
> > $\varepsilon_v = \varepsilon\,(1 - 2/m) = 2.8\times10^{-3}\,(1 - 2\times0.25) = 1.4\times10^{-3}$, and then $\delta V = \varepsilon_v V$. A strain is a small pure number; the elastic volumetric strain of a metal is at most of the order of $10^{-3}$, so a positive power of ten always signals a slip.

> [!example] Example 4.14. Dimensional and volume change of a flat bar
> **Problem.** A steel bar 40 mm by 20 mm in section and 1 m long carries an axial pull of 80 kN. Find the changes in length, width, thickness and volume. Take $E = 200$ GPa and $\mu = 0.3$.
>
> **Given**
>
> - $b = 40\ \text{mm}$, $t = 20\ \text{mm}$, $l = 1000\ \text{mm}$
> - $P = 80\,000\ \text{N}$, $E = 200\times10^3\ \text{N/mm}^2$, $\mu = 0.3$
>
> **Solution**
> $$
> \begin{aligned}
> \sigma &= \frac{80\,000}{40\times20} = 100\ \text{MPa}\\
> \varepsilon &= \frac{100}{200\times10^3} = 5\times10^{-4}\\
> \delta l &= \varepsilon\, l = 0.50\ \text{mm}\\
> \varepsilon_{\text{lat}} &= -\mu\,\varepsilon = -1.5\times10^{-4}\\
> \delta b &= -1.5\times10^{-4}(40) = -0.006\ \text{mm}\\
> \delta t &= -1.5\times10^{-4}(20) = -0.003\ \text{mm}\\
> \varepsilon_v &= \varepsilon(1-2\mu) = 5\times10^{-4}(0.4) = 2\times10^{-4}\\
> \delta V &= \varepsilon_v V = 2\times10^{-4}(40\times20\times1000) = 160\ \text{mm}^3 \text{ (increase)}
> \end{aligned}
> $$
>
> **Notes**
>
> - The sum form gives the same result: $5\times10^{-4} - 1.5\times10^{-4} - 1.5\times10^{-4} = 2\times10^{-4}$.
> - A tensile bar gains volume whenever $\mu < 0.5$.

> [!tip] Quick fact
> Volumetric strain is the sum of the three linear strains: $\varepsilon_v = \varepsilon_x + \varepsilon_y + \varepsilon_z$.

### A11. Bulk modulus and the relations among E, C and K

When a body carries three equal mutually perpendicular direct stresses $\sigma$, the ratio of that stress to the volumetric strain is the **bulk modulus**:

![[14.1-12-bulk-modulus-cube.png|300]]
*Cube under equal stress σ on all faces (hydrostatic): the bulk modulus links that stress to the volume change. Mallare L01, slide 16.*

![[14.1-13-four-elastic-constants.png|440]]
*Young's modulus, shear modulus, bulk modulus and Poisson's ratio: the deformation each one describes. Mallare L01, slide 17.*

$$
K = \frac{\sigma}{\delta V/V}
$$

For an isotropic material only two elastic constants are independent. The chapter states the relations:

$$
K = \frac{m\,E}{3(m-2)} = \frac{E}{3(1-2\mu)}, \qquad C = \frac{m\,E}{2(m+1)} = \frac{E}{2(1+\mu)}
$$

*Status:* exact for an isotropic linear-elastic material. Because $K$ must be positive, $\mu$ cannot exceed 0.5; rubber, near 0.5, is nearly incompressible.

> [!example] Example 4.15. Poisson's ratio and bulk modulus from tension and torsion tests
> **Problem.** Tension and torsion tests on a steel give $E = 205$ GPa and $C = 80$ GPa. Find Poisson's ratio and the bulk modulus. A solid sphere of this steel, 50 mm in diameter, is then subjected to a hydrostatic pressure of 150 MPa. Find the decrease in its volume.
>
> **Given**
>
> - $E = 205\ \text{GPa}$, $C = 80\ \text{GPa}$
> - Sphere $D = 50\ \text{mm}$, $p = 150\ \text{MPa}$
>
> **Solution**
> $$
> \begin{aligned}
> \mu &= \frac{E}{2C} - 1 = \frac{205}{160} - 1 = 0.281 \qquad (m = 3.56)\\
> K &= \frac{E}{3(1-2\mu)} = \frac{205}{3(1-0.5625)} = 156.2\ \text{GPa}\\
> V &= \frac{\pi}{6}(50)^3 = 65\,450\ \text{mm}^3, \qquad \varepsilon_v = \frac{p}{K} = \frac{150}{156.2\times10^3} = 9.60\times10^{-4}\\
> \delta V &= \varepsilon_v V = 62.9\ \text{mm}^3 \text{ (decrease)}
> \end{aligned}
> $$
>
> **Notes**
>
> - The $m$ forms give the same numbers: $K = (3.56)(205)/[3(1.56)] = 156.2$ GPa.
> - Poisson's ratio is very sensitive to $E/C$; a 1 % error in either modulus shifts $\mu$ by about 0.013.

> [!tip] Quick fact
> Only two elastic constants are independent: $C = E/[2(1+\mu)]$, $K = E/[3(1-2\mu)]$. Since $K > 0$, $\mu$ cannot exceed 0.5.

### A12. Impact stress

A load $W$ falls through a height $h$ onto a collar at the end of a bar of area $A$ and length $l$. Equate the strain energy stored to the potential energy lost, which includes the extra drop $\delta l$ while the bar stretches:

![[14.1-14-impact-on-collar.png|300]]
*Weight W dropped through h onto a collar at the end of a bar of length l, stretching it by δl. Mallare L01, slide 19.*

$$
\frac{1}{2}\,P\,\delta l = W(h + \delta l), \qquad P = \sigma_i A, \qquad \delta l = \frac{\sigma_i\, l}{E}
$$

This gives a quadratic in $\sigma_i$:

$$
\frac{A\,l}{2E}\,\sigma_i^2 - \frac{W\,l}{E}\,\sigma_i - W\,h = 0
$$

and, taking the positive root,

$$
\sigma_i = \frac{W}{A}\left(1+\sqrt{1+\frac{2hAE}{Wl}}\right)
$$

With $h = 0$, $\sigma_i = 2W/A$: a **suddenly applied** load produces **twice** the stress of the same load applied gradually.

*Status:* exact only under its assumptions, namely that the stress is uniform along the bar, that all the potential energy goes into the bar, and that the bar stays elastic. When $h$ is much larger than $\delta l$, the result tends to $\sigma_i \approx \sqrt{2WhE/(Al)}$.

> [!example] Example 4.16. Weight dropped on a collar
> **Problem.** A weight of 1 kN falls 20 mm onto a collar at the lower end of a vertical steel bar 2 m long with a 500 mm² section. Find the maximum instantaneous stress and extension. Compare with the stress for the same load applied gradually and applied suddenly. Take $E = 200$ GPa.
>
> **Given**
>
> - $W = 1000\ \text{N}$, $h = 20\ \text{mm}$
> - $A = 500\ \text{mm}^2$, $l = 2000\ \text{mm}$, $E = 200\times10^3\ \text{N/mm}^2$
>
> **Solution**
> $$
> \begin{aligned}
> \frac{2hAE}{Wl} &= \frac{2(20)(500)(200\times10^3)}{(1000)(2000)} = 2000\\
> \sigma_i &= \frac{1000}{500}\left(1+\sqrt{1+2000}\right) = 2(1 + 44.73) = 91.5\ \text{MPa}\\
> \delta l &= \frac{\sigma_i\, l}{E} = \frac{91.5(2000)}{200\times10^3} = 0.915\ \text{mm}\\
> \sigma_{\text{gradual}} &= \frac{W}{A} = 2\ \text{MPa}, \qquad \sigma_{\text{sudden}} = \frac{2W}{A} = 4\ \text{MPa}
> \end{aligned}
> $$
>
> **Notes**
>
> - A 20 mm drop multiplies the static stress by about 46. Energy, not force, governs impact.
> - Energy check with unrounded values: $\tfrac{1}{2}(91.47)(500)(0.9147) = 20\,915$ N·mm, and $W(h+\delta l) = 1000(20.9147) = 20\,915$ N·mm.
> - The approximation $\sqrt{2WhE/(Al)} = 89.4$ MPa is within 2.5 % here.

> [!tip] Quick fact
> A suddenly applied load ($h = 0$) gives $\sigma_i = 2W/A$, twice the stress of the same load applied gradually.

### A13. Resilience

The energy stored in a body strained within the elastic limit is **strain energy**. The strain energy stored by external loading within the elastic limit is **resilience**; the maximum that can be stored up to the elastic limit is **proof resilience**; and proof resilience per unit volume is the **modulus of resilience**, a measure of a material's capacity to absorb shock.

![[14.1-15-toughness-and-resilience.png|400]]
*Toughness is the whole area under the stress-strain curve; resilience is the area of the elastic part only. Mallare L01, slide 20.*

$$
U = \frac{\sigma^2\,V}{2E}, \qquad \text{modulus of resilience} = \frac{\sigma^2}{2E}
$$

where $\sigma$ is the tensile or compressive stress and $V$ the volume. For shear and for torsion of a solid circular shaft (with $\tau$ the maximum shear stress):

$$
\text{shear: } \frac{\tau^2}{2C}, \qquad \text{torsion: } \frac{\tau^2}{4C}
$$

The torsion value is half the pure-shear value because the shear stress in a shaft varies from zero at the axis to $\tau$ at the surface.

> [!example] Example 4.17. Strain energy, proof resilience and a shock load
> **Problem.** A steel bar 30 mm in diameter and 1.5 m long has an elastic limit of 240 MPa. Find (a) the strain energy when the stress is 150 MPa, (b) the proof resilience and the modulus of resilience, (c) the modulus of resilience in shear and in torsion at a shear stress of 100 MPa with $C = 80$ GPa, and (d) the maximum stress and extension if the bar suddenly absorbs 150 J. Take $E = 200$ GPa.
>
> **Given**
>
> - $d = 30\ \text{mm}$, $l = 1500\ \text{mm}$, $\sigma_{el} = 240\ \text{MPa}$
> - $E = 200\times10^3\ \text{N/mm}^2$, $C = 80\times10^3\ \text{N/mm}^2$
> - $U = 150\ \text{J} = 150\times10^3\ \text{N·mm}$
>
> **Solution**
> $$
> \begin{aligned}
> V &= \frac{\pi}{4}(30)^2(1500) = 1.060\times10^6\ \text{mm}^3\\
> \text{(a)}\quad U &= \frac{(150)^2(1.060\times10^6)}{2(200\times10^3)} = 59\,640\ \text{N·mm} = 59.6\ \text{J}\\
> \text{(b)}\quad U_{\text{proof}} &= \frac{(240)^2(1.060\times10^6)}{2(200\times10^3)} = 152.7\ \text{J}\\
> \frac{U_{\text{proof}}}{V} &= \frac{(240)^2}{2(200\times10^3)} = 0.144\ \text{N·mm/mm}^3\\
> \text{(c) shear:}\quad \frac{\tau^2}{2C} &= \frac{(100)^2}{2(80\times10^3)} = 0.0625\ \text{N·mm/mm}^3\\
> \text{torsion:}\quad \frac{\tau^2}{4C} &= 0.0313\ \text{N·mm/mm}^3\\
> \text{(d)}\quad \sigma &= \sqrt{\frac{2EU}{V}} = \sqrt{\frac{2(200\times10^3)(150\times10^3)}{1.060\times10^6}} = 237.9\ \text{MPa}\\
> \delta l &= \frac{\sigma\, l}{E} = \frac{237.9(1500)}{200\times10^3} = 1.78\ \text{mm}
> \end{aligned}
> $$
>
> **Notes**
>
> - In (d) the stress is just below the 240 MPa elastic limit, so the elastic formula is still valid. Had it come out higher, the result would be meaningless.
> - $1\ \text{N·mm/mm}^3 = 1\ \text{MPa} = 1\ \text{MJ/m}^3$, so the modulus of resilience in (b) is 144 kJ/m³.

> [!tip] Quick fact
> Strain energy per unit volume: $\sigma^2/(2E)$ in tension or compression, $\tau^2/(2C)$ in shear, $\tau^2/(4C)$ in torsion of a solid shaft.

---

## Part B. Torsional and bending stresses in machine parts, Chapter 5

*Block 2, about 85 minutes. Take the short break after B4 if you need it.*

Machine parts are often loaded in pure torsion, pure bending, or both at once, usually with a direct load added. This chapter builds the tools for each case and then combines them through principal stresses and the theories of failure.

### B1. Torsional shear stress

Two equal and opposite couples in parallel planes put a member in torsion. The shear stress is zero on the axis and greatest at the outer surface. The **torsion equation** is

![[14.1-17-twisted-shaft-stress.png|360]]
*Shear stress on a twisted shaft: zero at the centre, highest at the surface. Mallare L01, slide 21.*

$$
\frac{T}{J} = \frac{\tau}{r} = \frac{C\,\theta}{l}
$$

where $\tau$ is the shear stress at the outer radius $r$, $J$ the polar moment of inertia, $C$ the modulus of rigidity, and $\theta$ the angle of twist **in radians** over the length $l$.

It rests on five assumptions: the material is uniform; the twist is uniform along the length; plane circular sections stay plane and circular; diameters stay straight and unchanged in length; and the stress stays within the elastic limit.

**Where the torsion equation comes from** *(outlined in the shafts lecture)*. Consider a length $l$ of shaft twisted through an angle $\theta$. A fibre at radius $x$ moves through the arc $x\theta$, so its shear strain is $\gamma = x\theta/l$, which grows linearly from zero on the axis. Within the elastic limit $\tau_x = C\gamma = C\,x\,\theta/l$, so the shear stress is also linear in $x$: zero at the centre and greatest at the surface. The torque is the sum of the moments of these stresses about the axis:

$$
T = \int_A \tau_x\,x\,dA = \frac{C\,\theta}{l}\int_A x^2\,dA = \frac{C\,\theta}{l}\,J
$$

which is $T/J = C\theta/l$; with $\tau_x/x = \tau/r$ it gives the full torsion equation. Putting $J = \pi d^4/32$ and $r = d/2$ gives $\tau = 16T/(\pi d^3)$ for a solid shaft, and $J = \pi(d_o^4 - d_i^4)/32$ with $r = d_o/2$ gives, for a hollow shaft,

$$
\tau = \frac{16\,T\,d_o}{\pi\left(d_o^4 - d_i^4\right)}
$$

Because the stress grows linearly with radius, the stress at radius $x$ is

$$
\frac{\tau_x}{x} = \frac{\tau}{r}
$$

> [!warning] Error in the chapter's answer key, objective question 1
> The question asks how the torsional shear stress varies across a member. The key gives (b), "maximum at both the centroidal axis and outer surface", which contradicts the relation above.
>
> > [!success] Correct answer
> > (c): zero at the centroidal axis and maximum at the outer surface. From $\tau_x = \tau\,x/r$, the stress is zero at $x = 0$ and reaches its largest value $\tau$ at $x = r$.

For a **solid shaft**, the polar moment is the sum of the two diametral moments, $J = I_{XX} + I_{YY}$:

$$
J = \frac{\pi}{32}\,d^4, \qquad T = \tau\,\frac{J}{r} = \frac{\pi}{16}\,\tau\,d^3
$$

For a **hollow shaft** with $k = d_i/d_o$ and $r = d_o/2$:

$$
J = \frac{\pi}{32}\left(d_o^4 - d_i^4\right), \qquad T = \frac{\pi}{16}\,\tau\left(\frac{d_o^4 - d_i^4}{d_o}\right) = \frac{\pi}{16}\,\tau\,d_o^3\,(1-k^4)
$$

The product $C\,J$ is the **torsional rigidity** of the shaft, the torque needed per radian of twist per unit length. The **strength** of a shaft means the maximum torque it can carry. Power transmitted, in watts, with $T$ in N·m and $N$ in rpm:

$$
P = \frac{2\pi N T}{60} = T\,\omega
$$

*Status:* exact for circular sections within the stated assumptions. It does **not** apply to non-circular sections, which warp.

> [!example] Example 5.1. Solid shaft with a torque peak
> **Problem.** A solid shaft transmits 75 kW at 400 rpm. The maximum torque is 25 % above the mean and the allowable shear stress is 55 MPa. Find the diameter, and the shear stress one third of the way out from the axis in the chosen shaft.
>
> **Given**
>
> - $P = 75\times10^3\ \text{W}$, $N = 400\ \text{rpm}$
> - $T_{\max} = 1.25\,T_{\text{mean}}$, $\tau = 55\ \text{MPa}$
>
> **Solution**
> $$
> \begin{aligned}
> T_{\text{mean}} &= \frac{60P}{2\pi N} = \frac{60(75\times10^3)}{2\pi(400)} = 1790.5\ \text{N·m}\\
> T_{\max} &= 1.25(1790.5) = 2238.1\ \text{N·m} = 2.238\times10^6\ \text{N·mm}\\
> d &= \left(\frac{16\,T_{\max}}{\pi\,\tau}\right)^{1/3} = \left(\frac{16(2.238\times10^6)}{\pi(55)}\right)^{1/3} = 59.2\ \text{mm}, \text{ use } 60\ \text{mm}
> \end{aligned}
> $$
> In the 60 mm shaft the surface stress is $16(2.238\times10^6)/[\pi(60)^3] = 52.8$ MPa, so at $x = r/3$ it is $52.8/3 = 17.6$ MPa.
>
> **Notes**
>
> - Size a shaft on the **maximum** torque, never the mean.
> - The inner third of the radius carries very little stress. That observation is the case for hollow shafts.

> [!example] Example 5.2. Hand wheel on a fixed shaft, and the radian trap
> **Problem.** A steel shaft 40 mm in diameter and 1.5 m long is fixed at one end and carries a 400 mm hand wheel at the other. What tangential force at the rim produces a shear stress of 50 MPa, and through how many degrees does the wheel turn? Take $C = 80$ GPa.
>
> **Given**
>
> - $d = 40\ \text{mm}$, $l = 1500\ \text{mm}$, wheel radius $R = 200\ \text{mm}$
> - $\tau = 50\ \text{MPa}$, $C = 80\times10^3\ \text{N/mm}^2$
>
> **Solution**
> $$
> \begin{aligned}
> J &= \frac{\pi}{32}(40)^4 = 251\,300\ \text{mm}^4\\
> T &= \frac{\tau\,J}{r} = \frac{50(251\,300)}{20} = 628\,300\ \text{N·mm}\\
> W &= \frac{T}{R} = \frac{628\,300}{200} = 3142\ \text{N}\\
> \theta &= \frac{T\,l}{C\,J} = \frac{(628\,300)(1500)}{(80\times10^3)(251\,300)} = 0.0469\ \text{rad}\\
> &= 0.0469\times\frac{180}{\pi} = 2.69°
> \end{aligned}
> $$
>
> **Notes**
>
> - A shortcut: $\theta = \tau\,l/(C\,r) = 50(1500)/[80\,000(20)] = 0.0469$ rad, with no need to find $T$.
> - The torsion equation returns **radians**. Convert before you report degrees.

> [!warning] Misprint in the chapter, the book's Example 5.2
> The book's hand-wheel example reports the twist as 0.05°. Its own numbers give $\theta = 0.0514$ rad, which is about 2.95°. The value 0.05 is in radians.
>
> > [!success] Correct method
> > The torsion equation gives $\theta = \dfrac{T\,l}{C\,J}$ in **radians**. Multiply by $180/\pi$ before quoting degrees: here $0.0514\times180/\pi = 2.95°$. Keep radians inside any further formula, and convert only the final answer.

> [!example] Example 5.3. Hollow shaft designed for strength and stiffness
> **Problem.** A hollow shaft transmits 500 kW at 250 rpm with a maximum torque 20 % above the mean. The shear stress must not exceed 60 MPa and the twist must not exceed 1° in 2.5 m. The bore is 0.6 of the outside diameter. Find the outside diameter. Take $C = 80$ GPa.
>
> **Given**
>
> - $P = 500\times10^3\ \text{W}$, $N = 250\ \text{rpm}$, $T_{\max} = 1.2\,T_{\text{mean}}$
> - $\tau = 60\ \text{MPa}$, $\theta = 1° = 0.017\,45\ \text{rad}$, $l = 2500\ \text{mm}$
> - $k = 0.6$, so $1-k^4 = 0.8704$; $C = 80\times10^3\ \text{N/mm}^2$
>
> **Solution**
> $$
> \begin{aligned}
> T_{\text{mean}} &= \frac{60(500\times10^3)}{2\pi(250)} = 19\,099\ \text{N·m}\\
> T_{\max} &= 1.2\,T_{\text{mean}} = 22.92\times10^6\ \text{N·mm}\\
> &\text{strength:}\\
> d_o &= \left(\frac{16\,T_{\max}}{\pi\,\tau\,(1-k^4)}\right)^{1/3} = \left(\frac{16(22.92\times10^6)}{\pi(60)(0.8704)}\right)^{1/3} = 130.7\ \text{mm}\\
> &\text{stiffness:}\\
> J &= \frac{T_{\max}\,l}{C\,\theta} = \frac{(22.92\times10^6)(2500)}{(80\times10^3)(0.017\,45)} = 4.104\times10^7\ \text{mm}^4\\
> d_o &= \left(\frac{32\,J}{\pi(1-k^4)}\right)^{1/4} = \left(\frac{32(4.104\times10^7)}{\pi(0.8704)}\right)^{1/4} = 148.0\ \text{mm}
> \end{aligned}
> $$
> Stiffness governs. Take $d_o = 150$ mm and $d_i = 90$ mm. Check: $\tau = 39.7$ MPa and $\theta = 0.95°$.
>
> **Notes**
>
> - Always size by both criteria and take the larger diameter.
> - Stiffness scales with $d^4$ and strength with $d^3$, so long shafts are usually stiffness-limited.

> [!tip] Quick fact
> Torsion equation $T/J = \tau/r = C\theta/l$, with $\theta$ in radians. Solid shaft: $T = (\pi/16)\tau d^3$.

### B2. Shafts in series and in parallel

**Series.** Two shafts of different sizes joined end to end, driven at one end and resisted at the other, carry the **same torque**, and their twists add:

![[14.1-18-shafts-in-series.png|420]]
*Two shafts in series between a free end and a fixed end: the same torque passes through both, and the twists add. Mallare L01, slide 22.*

$$
\theta = \theta_1 + \theta_2 = \frac{T\,l_1}{C_1 J_1} + \frac{T\,l_2}{C_2 J_2}, \qquad \text{same material: } \theta = \frac{T}{C}\left(\frac{l_1}{J_1} + \frac{l_2}{J_2}\right)
$$

**Parallel.** When the torque is applied at the junction and resisted at both far ends, the two shafts have the **same twist**, and their torques add:

$$
\theta_1 = \theta_2 \;\Rightarrow\; \frac{T_1\,l_1}{C_1 J_1} = \frac{T_2\,l_2}{C_2 J_2}, \qquad \frac{T_1}{T_2} = \frac{l_2}{l_1}\times\frac{C_1}{C_2}\times\frac{J_1}{J_2}, \qquad T = T_1 + T_2
$$

For the same material, $T_1/T_2 = (l_2/l_1)(J_1/J_2)$. The stiffer branch, meaning shorter or thicker, takes the larger share.

> [!example] Example 5.4. Stepped shaft in series
> **Problem.** A steel shaft has a 60 mm section 800 mm long followed by a 45 mm section 600 mm long, and transmits 1.2 kN·m. Find the maximum shear stress in each section and the total twist. Take $C = 80$ GPa.
>
> **Given**
>
> - $d_1 = 60\ \text{mm}$, $l_1 = 800\ \text{mm}$; $d_2 = 45\ \text{mm}$, $l_2 = 600\ \text{mm}$
> - $T = 1.2\times10^6\ \text{N·mm}$, $C = 80\times10^3\ \text{N/mm}^2$
>
> **Solution**
> $$
> \begin{aligned}
> \tau_1 &= \frac{16T}{\pi d_1^3} = \frac{16(1.2\times10^6)}{\pi(60)^3} = 28.3\ \text{MPa}\\
> \tau_2 &= \frac{16(1.2\times10^6)}{\pi(45)^3} = 67.1\ \text{MPa}\\
> J_1 &= \frac{\pi}{32}(60)^4 = 1.272\times10^6\ \text{mm}^4\\
> J_2 &= \frac{\pi}{32}(45)^4 = 4.026\times10^5\ \text{mm}^4\\
> \theta &= \frac{T}{C}\left(\frac{l_1}{J_1}+\frac{l_2}{J_2}\right) = \frac{1.2\times10^6}{80\times10^3}\left(6.288\times10^{-4} + 1.490\times10^{-3}\right)\\
> &= 0.0318\ \text{rad} = 1.82°
> \end{aligned}
> $$
>
> **Notes**
>
> - The thin section is shorter but supplies 70 % of the twist, because $J$ varies as $d^4$.
> - The same torque flows through both sections; only the stress and twist differ.

> [!example] Example 5.5. Torque applied at the junction of two shafts
> **Problem.** A torque of 2 kN·m is applied at the junction of two coaxial steel shafts whose far ends are fixed. Shaft 1 is 50 mm in diameter and 1.0 m long; shaft 2 is 40 mm in diameter and 0.6 m long. Find the torque in each, the maximum stresses, and the rotation of the junction. Take $C = 80$ GPa.
>
> **Given**
>
> - $d_1 = 50\ \text{mm}$, $l_1 = 1000\ \text{mm}$; $d_2 = 40\ \text{mm}$, $l_2 = 600\ \text{mm}$
> - $T = 2\times10^6\ \text{N·mm}$, same material
>
> **Solution**
> $$
> \begin{aligned}
> J_1 &= \frac{\pi}{32}(50)^4 = 613\,600\ \text{mm}^4\\
> J_2 &= \frac{\pi}{32}(40)^4 = 251\,300\ \text{mm}^4\\
> \frac{T_1}{T_2} &= \frac{l_2}{l_1}\cdot\frac{J_1}{J_2} = 0.6\times2.441 = 1.465\\
> T_2 &= \frac{2000}{1+1.465} = 811.4\ \text{N·m}, \qquad T_1 = 1188.6\ \text{N·m}\\
> \tau_1 &= \frac{16(1.1886\times10^6)}{\pi(50)^3} = 48.4\ \text{MPa}\\
> \tau_2 &= \frac{16(0.8114\times10^6)}{\pi(40)^3} = 64.6\ \text{MPa}\\
> \theta &= \frac{T_1\,l_1}{C\,J_1} = \frac{(1.1886\times10^6)(1000)}{(80\times10^3)(613\,600)} = 0.0242\ \text{rad} = 1.39°
> \end{aligned}
> $$
>
> **Notes**
>
> - Check the twist from shaft 2: $(0.8114\times10^6)(600)/[(80\times10^3)(251\,300)] = 0.0242$ rad, as required.
> - The thinner shaft takes less torque but runs at the higher stress. Check every branch.

> [!tip] Quick fact
> Series: the same torque, and the twists add. Parallel: the same twist, and the torques add.

### B3. Bending stress in straight beams

The bending formula assumes a homogeneous, isotropic material obeying Hooke's law; plane sections remaining plane; layers free to extend or contract independently; the same $E$ in tension and compression; and loads in the plane of bending.

![[14.1-19-bending-stress-in-beam.png|420]]
*Bending stress in a beam: compression on one side, tension on the other, zero at the neutral axis. Mallare L01, slide 23.*

Under a bending moment the fibres on one side shorten and those on the other lengthen. The **neutral surface** between them does neither; its trace on a cross-section is the **neutral axis**. The **bending equation** is

$$
\frac{M}{I} = \frac{\sigma}{y} = \frac{E}{R}
$$

so that

$$
\sigma = y\,\frac{E}{R}, \qquad \sigma = \frac{M}{I}\,y = \frac{M}{I/y} = \frac{M}{Z}, \qquad Z = \frac{I}{y}
$$

Here $I$ is the second moment of area about the neutral axis, $y$ the distance to the fibre, $R$ the radius of curvature, and $Z$ the **section modulus**.

- The neutral axis always passes through the **centroid** of the section.
- For symmetric sections (circle, square, rectangle), $y = d/2$ at the extreme fibre.
- For unsymmetric sections (T, L, channel), locate the centroid first, find the distances to both extreme fibres, and use the larger one for the maximum stress.

Bending moments used repeatedly in these chapters: a simply supported span with a central load, $M = WL/4$; a cantilever with an end load, $M = WL$; a simply supported span with a total uniformly distributed load $W$, $M = WL/8$.

**Table 5.1. Properties of common sections**, with $Z = I/y$ and $k = \sqrt{I/A}$ (selected rows, corrected where noted)

| Section | $A$ | $I_{xx}$ | $y$ | $Z_{xx}$ | $k_{xx}$ |
|---|---|---|---|---|---|
| Rectangle $b\times h$ | $bh$ | $\dfrac{bh^3}{12}$ | $\dfrac{h}{2}$ | $\dfrac{bh^2}{6}$ | $0.289\,h$ |
| Square, side $b$ | $b^2$ | $\dfrac{b^4}{12}$ | $\dfrac{b}{2}$ | $\dfrac{b^3}{6}$ | $0.289\,b$ |
| Triangle, base $b$, height $h$ | $\dfrac{bh}{2}$ | $\dfrac{bh^3}{36}$ | $\dfrac{h}{3}$ | $\dfrac{bh^2}{12}$ | $0.2358\,h$ |
| Hollow rectangle, full width $b$, depths $h$ and $h_1$ | $b(h-h_1)$ | $\dfrac{b}{12}(h^3-h_1^3)$ | $\dfrac{h}{2}$ | $\dfrac{b(h^3-h_1^3)}{6h}$ | $0.289\sqrt{\dfrac{h^3-h_1^3}{h-h_1}}$ |
| Hollow square, sides $b$ and $h$ | $b^2-h^2$ | $\dfrac{b^4-h^4}{12}$ | $\dfrac{b}{2}$ | $\dfrac{b^4-h^4}{6b}$ | $0.289\sqrt{b^2+h^2}$ |
| Trapezoid, parallel sides $a$ (base) and $b$ | $\dfrac{(a+b)h}{2}$ | $\dfrac{h^3(a^2+4ab+b^2)}{36(a+b)}$ | $\dfrac{(a+2b)h}{3(a+b)}$ | $\dfrac{h^2(a^2+4ab+b^2)}{12(a+2b)}$ | $\dfrac{0.236\,h}{a+b}\sqrt{a^2+4ab+b^2}$ |
| Circle, diameter $d$ | $\dfrac{\pi}{4}d^2$ | $\dfrac{\pi}{64}d^4$ | $\dfrac{d}{2}$ | $\dfrac{\pi}{32}d^3$ | $\dfrac{d}{4}$ |
| Hollow circle, $d$ and $d_1$ | $\dfrac{\pi}{4}(d^2-d_1^2)$ | $\dfrac{\pi}{64}(d^4-d_1^4)$ | $\dfrac{d}{2}$ | $\dfrac{\pi}{32}\cdot\dfrac{d^4-d_1^4}{d}$ | $\dfrac{\sqrt{d^2+d_1^2}}{4}$ |
| Ellipse, semi-axes $a$ (in bending plane) and $b$ | $\pi ab$ | $\dfrac{\pi}{4}a^3b$ | $a$ | $\dfrac{\pi}{4}a^2b$ | $0.5\,a$ |
| Hollow ellipse, $a, b$ and $a_1, b_1$ | $\pi(ab-a_1b_1)$ | $\dfrac{\pi}{4}(ba^3-b_1a_1^3)$ | $a$ | $\dfrac{\pi}{4a}(ba^3-b_1a_1^3)$ | $\dfrac{1}{2}\sqrt{\dfrac{ba^3-b_1a_1^3}{ab-a_1b_1}}$ |
| I-section: overall $b\times h$ minus the two side cut-outs of total width $b_1$ and depth $h_1$ | $bh-b_1h_1$ | $\dfrac{bh^3-b_1h_1^3}{12}$ | $\dfrac{h}{2}$ | $\dfrac{bh^3-b_1h_1^3}{6h}$ | $0.289\sqrt{\dfrac{bh^3-b_1h_1^3}{bh-b_1h_1}}$ |
| H-section: two flanges of total width $B$ and height $H$, web $b$ wide and $h$ deep | $BH+bh$ | $\dfrac{BH^3+bh^3}{12}$ | $\dfrac{H}{2}$ | $\dfrac{BH^3+bh^3}{6H}$ | $0.289\sqrt{\dfrac{BH^3+bh^3}{BH+bh}}$ |
| Cross-section: upright bar $B$ wide and $H$ tall, arms of total width $b$ and depth $h$ | $BH+bh$ | $\dfrac{BH^3+bh^3}{12}$ | $\dfrac{H}{2}$ | $\dfrac{BH^3+bh^3}{6H}$ | $0.289\sqrt{\dfrac{BH^3+bh^3}{BH+bh}}$ |

For the **T-section and channel** (flange width $B$, flange thickness $t$, web thickness $a$, overall depth $H$, $b = B - a$), with $h$ measured from the flange face to the centroid and $h_1 = H - h$:

$$
A = Bt + (H-t)\,a, \qquad h = \frac{aH^2 + bt^2}{2(aH+bt)}, \qquad I_{xx} = \frac{Bh^3 - b(h-t)^3 + a\,h_1^3}{3}
$$

$$
Z_{xx} = \frac{I_{xx}}{h} = \frac{2I_{xx}(aH+bt)}{aH^2+bt^2}, \qquad k_{xx} = \sqrt{\frac{I_{xx}}{Bt+(H-t)\,a}}
$$

The table's $y$ is the distance to the **bottom** fibre (the base of the triangle, the long side of the trapezoid, the flange face of the T). For these unsymmetric shapes the other fibre is farther from the neutral axis and carries the larger stress.

> [!warning] Misprints in Table 5.1
> - Trapezoid: the book prints $I_{xx}$ with $h^2$, $Z_{xx}$ without any power of $h$, and $k_{xx}$ with $h$ under the root. All three are dimensionally wrong. The forms above reduce correctly to the triangle when $b = 0$.
> - Circle: the book prints $k = d/2$. Since $I/A = (\pi d^4/64)/(\pi d^2/4) = d^2/16$, the radius of gyration is $d/4$, which also agrees with the book's own hollow-circle entry when $d_1 = 0$.
> - Cross-section: the book prints $I_{xx} = (Bh^3 + bh^3)/12$ while its $Z$ and $k$ use $BH^3 + bh^3$. The latter is correct.
>
> > [!success] Correct entries
> > - Trapezoid: $I_{xx} = \dfrac{h^3(a^2+4ab+b^2)}{36(a+b)}$, $Z_{xx} = \dfrac{h^2(a^2+4ab+b^2)}{12(a+2b)}$, $k_{xx} = \dfrac{0.236\,h}{a+b}\sqrt{a^2+4ab+b^2}$.
> > - Circle: $k = d/4$.
> > - Cross-section: $I_{xx} = \dfrac{BH^3+bh^3}{12}$, the same numerator as its $Z$ and $k$.
> > - For any entry that looks doubtful: check the units ($I$ in mm⁴, $Z$ in mm³, $k$ in mm), check a limiting case ($b = 0$ turns the trapezoid into a triangle, $d_1 = 0$ turns the hollow circle into a solid one), and rebuild $Z = I/y$ and $k = \sqrt{I/A}$ from $I$.

> [!example] Example 5.6. Stress, section modulus and curvature of a beam
> **Problem.** A steel beam of rectangular section, 30 mm wide and 60 mm deep, spans 1.2 m on simple supports and carries a central load of 6 kN. Find the maximum bending stress, the stress 10 mm from the neutral axis, and the radius of curvature at mid-span. Take $E = 200$ GPa.
>
> **Given**
>
> - $b = 30\ \text{mm}$, $h = 60\ \text{mm}$, $L = 1200\ \text{mm}$, $W = 6000\ \text{N}$
> - $E = 200\times10^3\ \text{N/mm}^2$
>
> **Solution**
> $$
> \begin{aligned}
> M &= \frac{WL}{4} = \frac{6000(1200)}{4} = 1.8\times10^6\ \text{N·mm}\\
> I &= \frac{bh^3}{12} = \frac{30(60)^3}{12} = 540\,000\ \text{mm}^4, \qquad Z = \frac{bh^2}{6} = 18\,000\ \text{mm}^3\\
> \sigma_{\max} &= \frac{M}{Z} = \frac{1.8\times10^6}{18\,000} = 100\ \text{MPa}\\
> \sigma_{10} &= \frac{M\,y}{I} = \frac{1.8\times10^6(10)}{540\,000} = 33.3\ \text{MPa}\\
> R &= \frac{E\,I}{M} = \frac{(200\times10^3)(540\,000)}{1.8\times10^6} = 60\,000\ \text{mm} = 60\ \text{m}
> \end{aligned}
> $$
>
> **Notes**
>
> - Stress varies linearly from the neutral axis: 10 mm out of 30 mm gives one third of the maximum.
> - $R$ is huge compared with the depth, which is what justifies the small-deflection assumptions.

> [!example] Example 5.7. A cast iron T-section and the choice of orientation
> **Problem.** A cast iron beam has a T-section: flange 100 mm by 20 mm, web 20 mm thick, overall depth 100 mm. It carries a bending moment of 3 kN·m. Find the centroid, $I$, both section moduli, and the extreme stresses. Which way up should the section be placed?
>
> **Given**
>
> - $B = 100$, $t = 20$, $a = 20$, $H = 100$ (mm), so $b = B-a = 80\ \text{mm}$
> - $M = 3\times10^6\ \text{N·mm}$
>
> **Solution**
> Measure $h$ from the flange face and $h_1$ from the web tip to the neutral axis.
> $$
> \begin{aligned}
> A &= Bt + (H-t)a = 2000 + 1600 = 3600\ \text{mm}^2\\
> h &= \frac{aH^2+bt^2}{2(aH+bt)} = \frac{20(100)^2 + 80(20)^2}{2(2000+1600)} = 32.22\ \text{mm}\\
> h_1 &= H - h = 67.78\ \text{mm}\\
> I &= \frac{Bh^3 - b(h-t)^3 + a h_1^3}{3}\\
> &= \frac{3\,345\,500 - 146\,100 + 6\,227\,200}{3} = 3.142\times10^6\ \text{mm}^4\\
> Z_{\text{flange}} &= \frac{I}{h} = 97\,520\ \text{mm}^3\\
> Z_{\text{web tip}} &= \frac{I}{h_1} = 46\,360\ \text{mm}^3\\
> \sigma_{\text{flange}} &= \frac{3\times10^6}{97\,520} = 30.8\ \text{MPa}\\
> \sigma_{\text{web tip}} &= \frac{3\times10^6}{46\,360} = 64.7\ \text{MPa}
> \end{aligned}
> $$
> Cast iron is much stronger in compression than in tension, so place the section with the **flange on the tension side**. The flange face then sees 30.8 MPa tension and the web tip 64.7 MPa compression.
>
> **Notes**
>
> - Parallel-axis check: flange $66\,700 + 2000(22.22)^2 = 1\,054\,300$; web $853\,300 + 1600(27.78)^2 = 2\,087\,900$; total $3.142\times10^6$ mm⁴.
> - Using only the table's $Z$ (flange side) would understate the web-tip stress by more than half.

> [!example] Example 5.8. Elliptical arms of a pulley
> **Problem.** A cast iron pulley 800 mm in diameter transmits 15 kW at 300 rpm through six arms of elliptical section with the major axis twice the minor axis. The allowable bending stress is 12 MPa. Find the arm dimensions, treating each arm as a cantilever of length equal to the pulley radius.
>
> **Given**
>
> - $P = 15\times10^3\ \text{W}$, $N = 300\ \text{rpm}$, $R = 400\ \text{mm}$, 6 arms
> - Major axis $2a = 2\times$ minor axis $2b$, so $a = 2b$; $\sigma_b = 12\ \text{MPa}$
>
> **Solution**
> $$
> \begin{aligned}
> T &= \frac{60P}{2\pi N} = 477.5\ \text{N·m} = 477\,500\ \text{N·mm}\\
> F_t &= \frac{T}{R} = \frac{477\,500}{400} = 1194\ \text{N}, \qquad W_{\text{arm}} = \frac{1194}{6} = 198.9\ \text{N}\\
> M &= W_{\text{arm}}\,R = 198.9(400) = 79\,580\ \text{N·mm}\\
> Z &= \frac{\pi}{4}a^2 b = \frac{\pi}{4}(2b)^2 b = \pi b^3\\
> \pi b^3 &= \frac{M}{\sigma_b} = \frac{79\,580}{12} \;\Rightarrow\; b = 12.83\ \text{mm}
> \end{aligned}
> $$
> Minor axis $2b = 25.7$ mm, so take 26 mm, and major axis 52 mm. Check: $Z = (\pi/4)(26)^2(13) = 6902$ mm³ and $\sigma = 79\,580/6902 = 11.5$ MPa.
>
> **Notes**
>
> - The major axis lies in the plane of rotation, which is the plane of bending, so it is the $a$ that is cubed in $I$.
> - The tangential force is shared equally among the arms. That is an assumption, and a generous one for a cast pulley.

> [!tip] Quick fact
> Bending equation $M/I = \sigma/y = E/R$, or $\sigma = M/Z$, with $y$ measured from the centroidal (neutral) axis.

### B4. Bending stress in curved beams

In a curved beam (crane hooks, chain links, frames of presses and punches) the fibres on the inside are shorter than those on the outside. As a result the neutral axis shifts **toward the centre of curvature**, lying between the centroidal axis and that centre, and the stress distribution is **hyperbolic**, not linear.

$$
\sigma_b = \frac{M}{A\,e}\left(\frac{y}{R_n - y}\right)
$$

where $M$ is the moment about the centroidal axis, $A$ the area, $R$ the radius of the centroidal axis, $R_n$ the radius of the neutral axis, $e = R - R_n$, and $y$ the distance from the neutral axis, positive toward the centre of curvature.

At the inner and outer fibres:

$$
\sigma_{bi} = \frac{M\,y_i}{A\,e\,R_i}, \quad y_i = R_n - R_i \qquad\qquad \sigma_{bo} = \frac{M\,y_o}{A\,e\,R_o}, \quad y_o = R_o - R_n
$$

For the usual hook or frame loading, the inner fibre is in tension and the outer in compression.

- Bending stress is zero at the neutral axis, which is **not** the centroidal axis.
- For sections symmetric about their centroidal axis (circle, rectangle, I-section with equal flanges), the maximum stress is always at the **inner** fibre.
- For unsymmetric sections (T, trapezoid), check both fibres.
- If there is also a direct load, add the direct stress algebraically: $\sigma = \sigma_d \pm \sigma_b$.

**Table 5.2. Radius of the neutral axis $R_n$ and of the centroidal axis $R$**

All of these follow from one definition, which is not printed in the chapter but is the source of every row:

$$
R_n = \frac{A}{\displaystyle\int \frac{dA}{r}}
$$

Rectangle, depth $h$ in the plane of curvature:

$$
R_n = \frac{h}{\ln (R_o/R_i)}, \qquad R = R_i + \frac{h}{2}
$$

Circle, diameter $d$:

$$
R_n = \frac{\left(\sqrt{R_o}+\sqrt{R_i}\right)^2}{4}, \qquad R = R_i + \frac{d}{2}
$$

Trapezoid, inner width $b_i$, outer width $b_o$, depth $h$:

$$
R_n = \frac{\left(\dfrac{b_i+b_o}{2}\right)h}{\left(\dfrac{b_i R_o - b_o R_i}{h}\right)\ln\dfrac{R_o}{R_i} - (b_i-b_o)}, \qquad R = R_i + \frac{h\,(b_i+2b_o)}{3(b_i+b_o)}
$$

Triangle, base $b_i$ on the inside, apex outward:

$$
R_n = \frac{\tfrac{1}{2}b_i h}{\dfrac{b_i R_o}{h}\ln\dfrac{R_o}{R_i} - b_i}, \qquad R = R_i + \frac{h}{3}
$$

T-section, inner flange $b_i \times t_i$, web thickness $t$, overall depth $h$:

$$
R_n = \frac{t_i(b_i-t) + t\,h}{(b_i-t)\ln\dfrac{R_i+t_i}{R_i} + t\,\ln\dfrac{R_o}{R_i}}, \qquad R = R_i + \frac{\tfrac{1}{2}h^2 t + \tfrac{1}{2}t_i^2(b_i-t)}{h\,t + t_i(b_i-t)}
$$

Unequal I-section, inner flange $b_i \times t_i$, outer flange $b_o \times t_o$, web $t$:

$$
R_n = \frac{t_i(b_i-t) + t_o(b_o-t) + t\,h}{b_i\ln\dfrac{R_i+t_i}{R_i} + t\,\ln\dfrac{R_o-t_o}{R_i+t_i} + b_o\ln\dfrac{R_o}{R_o-t_o}}
$$

$$
R = R_i + \frac{\tfrac{1}{2}h^2 t + \tfrac{1}{2}t_i^2(b_i-t) + (b_o-t)\,t_o\left(h-\tfrac{1}{2}t_o\right)}{t_i(b_i-t) + t_o(b_o-t) + t\,h}
$$

Hollow rectangular (box) section, width $b$, total side-wall thickness $t$, inner and outer walls $t_i$ and $t_o$:

$$
R_n = \frac{(b-t)(t_i+t_o) + t\,h}{b\left[\ln\dfrac{R_i+t_i}{R_i} + \ln\dfrac{R_o}{R_o-t_o}\right] + t\,\ln\dfrac{R_o-t_o}{R_i+t_i}}
$$

$$
R = R_i + \frac{\tfrac{1}{2}h^2 t + \tfrac{1}{2}t_i^2(b-t) + (b-t)\,t_o\left(h-\tfrac{1}{2}t_o\right)}{h\,t + (b-t)(t_i+t_o)}
$$

*Status:* exact within the straight-beam assumptions applied to curved fibres (Winkler-Bach theory). The eccentricity $e$ is a small difference of two larger numbers, so carry at least four significant figures in $R$ and $R_n$.

> [!example] Example 5.9. Crane hook with a rectangular critical section
> **Problem.** The critical section of a crane hook is a rectangle 25 mm wide and 80 mm deep, with an inner radius of 40 mm. The load of 15 kN acts on a line through the centre of curvature. Find the resultant stresses at the inner and outer fibres, and compare with the straight-beam result.
>
> **Given**
>
> - $b = 25\ \text{mm}$, $h = 80\ \text{mm}$, $R_i = 40\ \text{mm}$, $R_o = 120\ \text{mm}$
> - $W = 15\,000\ \text{N}$; arm of the load about the centroidal axis $= R$
>
> **Solution**
> $$
> \begin{aligned}
> A &= 25(80) = 2000\ \text{mm}^2, \qquad R = R_i + \frac{h}{2} = 80\ \text{mm}\\
> R_n &= \frac{h}{\ln(R_o/R_i)} = \frac{80}{\ln 3} = \frac{80}{1.0986} = 72.82\ \text{mm}\\
> e &= 80 - 72.82 = 7.181\ \text{mm}\\
> M &= W\,R = 15\,000(80) = 1.2\times10^6\ \text{N·mm}, \qquad \sigma_d = \frac{W}{A} = 7.5\ \text{MPa}\\
> y_i &= 72.82 - 40 = 32.82\ \text{mm}, \qquad y_o = 120 - 72.82 = 47.18\ \text{mm}\\
> \sigma_{bi} &= \frac{(1.2\times10^6)(32.82)}{(2000)(7.181)(40)} = 68.6\ \text{MPa (T)}\\
> \sigma_{bo} &= \frac{(1.2\times10^6)(47.18)}{(2000)(7.181)(120)} = 32.9\ \text{MPa (C)}\\
> \sigma_{\text{inner}} &= 7.5 + 68.6 = 76.1\ \text{MPa (T)}\\
> \sigma_{\text{outer}} &= 32.9 - 7.5 = 25.4\ \text{MPa (C)}
> \end{aligned}
> $$
>
> **Notes**
>
> - A straight-beam calculation gives $\pm M/Z = \pm 1.2\times10^6/26\,667 = \pm 45$ MPa. It underestimates the critical inner stress by about a third.
> - The direct stress adds at the inner fibre and subtracts at the outer.

> [!example] Example 5.10. Hook bent from round bar
> **Problem.** A hook is bent from 40 mm round bar with an inner radius of 30 mm at the critical section. The load of 6 kN acts on a line through the centre of curvature. Find the maximum tensile and compressive stresses.
>
> **Given**
>
> - $d = 40\ \text{mm}$, $R_i = 30\ \text{mm}$, $R_o = 70\ \text{mm}$, $R = 50\ \text{mm}$
> - $W = 6000\ \text{N}$
>
> **Solution**
> $$
> \begin{aligned}
> R_n &= \frac{\left(\sqrt{70}+\sqrt{30}\right)^2}{4} = \frac{(8.3666 + 5.4772)^2}{4} = 47.913\ \text{mm}\\
> e &= 50 - 47.913 = 2.087\ \text{mm}\\
> A &= \frac{\pi}{4}(40)^2 = 1256.6\ \text{mm}^2, \qquad M = 6000(50) = 3\times10^5\ \text{N·mm}\\
> \sigma_d &= \frac{6000}{1256.6} = 4.77\ \text{MPa}\\
> y_i &= 17.913\ \text{mm}, \qquad y_o = 22.087\ \text{mm}\\
> \sigma_{bi} &= \frac{(3\times10^5)(17.913)}{(1256.6)(2.087)(30)} = 68.3\ \text{MPa}\\
> \sigma_{bo} &= \frac{(3\times10^5)(22.087)}{(1256.6)(2.087)(70)} = 36.1\ \text{MPa}\\
> \sigma_{\text{inner}} &= 68.3 + 4.8 = 73.1\ \text{MPa (T)}\\
> \sigma_{\text{outer}} &= 36.1 - 4.8 = 31.3\ \text{MPa (C)}
> \end{aligned}
> $$
>
> **Notes**
>
> - Here $e$ is only about 2 mm. Rounding $R_n$ to 48 mm would change $e$ by 4 % and every stress with it.
> - Straight-beam theory would give $\pm 47.7$ MPa for comparison.

> [!example] Example 5.11. Trapezoidal frame of a punch press
> **Problem.** The critical section of a press frame is a trapezoid with an inner width of 60 mm, an outer width of 30 mm and a depth of 90 mm. The inner radius is 60 mm. The punching force of 25 kN acts 200 mm from the inner face. Find the resultant stresses at the inner and outer faces.
>
> **Given**
>
> - $b_i = 60$, $b_o = 30$, $h = 90$, $R_i = 60$, $R_o = 150$ (mm)
> - $W = 25\,000\ \text{N}$, load line 200 mm from the inner face
>
> **Solution**
> $$
> \begin{aligned}
> A &= \frac{60+30}{2}(90) = 4050\ \text{mm}^2\\
> R &= 60 + \frac{90(60 + 60)}{3(90)} = 100\ \text{mm}\\
> R_n &= \frac{4050}{\left(\dfrac{60(150) - 30(60)}{90}\right)\ln 2.5 - 30} = \frac{4050}{80(0.9163) - 30}\\
> &= \frac{4050}{43.30} = 93.53\ \text{mm}\\
> e &= 100 - 93.53 = 6.474\ \text{mm}\\
> M &= W\,x = 25\,000\,(200 + 40) = 6\times10^6\ \text{N·mm}\\
> \sigma_d &= \frac{25\,000}{4050} = 6.17\ \text{MPa}\\
> \sigma_{bi} &= \frac{(6\times10^6)(33.53)}{(4050)(6.474)(60)} = 127.9\ \text{MPa (T)}\\
> \sigma_{bo} &= \frac{(6\times10^6)(56.47)}{(4050)(6.474)(150)} = 86.2\ \text{MPa (C)}\\
> \sigma_{\text{inner}} &= 134.0\ \text{MPa (T)}, \qquad \sigma_{\text{outer}} = 80.0\ \text{MPa (C)}
> \end{aligned}
> $$
>
> **Notes**
>
> - The moment arm is measured to the **centroidal** axis: 200 mm to the inner face plus $R - R_i = 40$ mm.
> - The wide side is placed inside, where the tensile bending stress is largest. Cast frames are shaped this way for that reason.

> [!example] Example 5.12. T-section C-clamp, where the outer fibre governs
> **Problem.** A steel C-clamp has a T-section at its critical point: inner flange 20 mm by 4 mm, web 4 mm thick, overall depth 24 mm, inner radius 20 mm. The screw force $W$ acts 45 mm from the inner face. If the stress must not exceed 120 MPa in tension or compression, find the allowable $W$.
>
> **Given**
>
> - $b_i = 20$, $t_i = 4$, $t = 4$, $h = 24$, $R_i = 20$, $R_o = 44$ (mm)
> - Load line 45 mm from the inner face; $\sigma_{\text{allow}} = 120\ \text{MPa}$
>
> **Solution**
> $$
> \begin{aligned}
> A &= t_i(b_i-t) + t\,h = 4(16) + 4(24) = 160\ \text{mm}^2\\
> R_n &= \frac{160}{16\ln(24/20) + 4\ln(44/20)} = \frac{160}{16(0.1823) + 4(0.7885)}\\
> &= \frac{160}{6.071} = 26.355\ \text{mm}\\
> R &= 20 + \frac{\tfrac{1}{2}(24)^2(4) + \tfrac{1}{2}(4)^2(16)}{24(4) + 4(16)} = 20 + \frac{1152 + 128}{160} = 28.00\ \text{mm}\\
> e &= 1.645\ \text{mm}, \qquad M = W(45 + 8) = 53\,W\\
> y_i &= 6.355\ \text{mm}, \qquad y_o = 17.645\ \text{mm}\\
> \sigma_{\text{inner}} &= \frac{53W(6.355)}{160(1.645)(20)} + \frac{W}{160} = 0.0640W + 0.00625W = 0.0702\,W\\
> \sigma_{\text{outer}} &= \frac{53W(17.645)}{160(1.645)(44)} - \frac{W}{160} = 0.0807W - 0.00625W = 0.0745\,W
> \end{aligned}
> $$
> Inner (tension): $W = 120/0.0702 = 1709$ N. Outer (compression): $W = 120/0.0745 = 1611$ N. The allowable load is **1610 N**.
>
> **Notes**
>
> - With an unsymmetric section the outer fibre, although it has the larger radius, can govern because it is so much farther from the neutral axis.
> - If only tension were limited, 1709 N would be quoted; at that load the outer fibre would carry 127 MPa in compression.

> [!tip] Quick fact
> In a curved beam the neutral axis shifts toward the centre of curvature; $e = R - R_n$ is the distance between the centroidal and neutral axes.

### B5. Principal stresses and principal planes

At any point in a loaded body there are three mutually perpendicular planes that carry only direct stress and no shear. These are the **principal planes**, and the stresses on them are the **principal stresses**; one is the maximum and one the minimum. The planes carrying the maximum shear stress are the **planes of maximum shear**.

![[14.3-19-principal-stresses.png|400]]
*Stresses on the given element, and the principal stresses σ1, σ2 on the element turned through θp. Mallare L03, slide 42.*

![[14.3-20-mohrs-circle.png|420]]
*Mohr's circle: centre at the average stress, radius τ_max, principal stresses σ1 and σ2 where it crosses the axis. Mallare L03, slide 42.*

For a two-dimensional element with direct stresses $\sigma_1$ and $\sigma_2$ and shear stress $\tau$, the stresses on an oblique plane whose normal makes an angle $\theta$ with the direction of $\sigma_1$ are:

$$
\sigma_n = \frac{\sigma_1+\sigma_2}{2} + \frac{\sigma_1-\sigma_2}{2}\cos 2\theta + \tau\sin 2\theta
$$

$$
\tau_\theta = \frac{\sigma_1-\sigma_2}{2}\sin 2\theta - \tau\cos 2\theta
$$

> [!warning] Misprint in the chapter, Art. 5.7, equation (i)
> The book prints the second term as $\dfrac{\sigma_1+\sigma_2}{2}\cos 2\theta$. It must be $\dfrac{\sigma_1-\sigma_2}{2}\cos 2\theta$. Test it: at $\theta = 0$ the plane is normal to $\sigma_1$, so $\sigma_n$ must equal $\sigma_1$, which only the corrected form gives.
>
> > [!success] Correct formula
> > With $\theta$ measured from the direction of $\sigma_1$ to the normal of the plane:
> > $$
> > \sigma_n = \frac{\sigma_1+\sigma_2}{2} + \frac{\sigma_1-\sigma_2}{2}\cos 2\theta + \tau\sin 2\theta
> > $$
> > Check any version you meet on two planes: $\theta = 0$ must return $\sigma_1$ and $\theta = 90°$ must return $\sigma_2$. The misprinted form returns $\sigma_1 + \sigma_2$ at $\theta = 0$.

Setting $\tau_\theta = 0$ locates the principal planes:

$$
\begin{aligned}
\tan 2\theta &= \frac{2\tau}{\sigma_1-\sigma_2}\\
\sin 2\theta &= \pm\frac{2\tau}{\sqrt{(\sigma_1-\sigma_2)^2+4\tau^2}}\\
\cos 2\theta &= \pm\frac{\sigma_1-\sigma_2}{\sqrt{(\sigma_1-\sigma_2)^2+4\tau^2}}
\end{aligned}
$$

The two roots $\theta_1$ and $\theta_2$ are 90° apart. Substituting back gives the principal stresses:

$$
\begin{aligned}
\sigma_{t1} &= \frac{\sigma_1+\sigma_2}{2} + \frac{1}{2}\sqrt{(\sigma_1-\sigma_2)^2+4\tau^2}\\
\sigma_{t2} &= \frac{\sigma_1+\sigma_2}{2} - \frac{1}{2}\sqrt{(\sigma_1-\sigma_2)^2+4\tau^2}
\end{aligned}
$$

The maximum shear stress is half the algebraic difference of the principal stresses, on planes at 45° to the principal planes:

$$
\tau_{\max} = \frac{\sigma_{t1}-\sigma_{t2}}{2} = \frac{1}{2}\sqrt{(\sigma_1-\sigma_2)^2+4\tau^2}
$$

With direct stress in one direction only ($\sigma_2 = 0$):

$$
\begin{aligned}
\sigma_{t1} &= \frac{\sigma_1}{2} + \frac{1}{2}\sqrt{\sigma_1^2+4\tau^2}\\
\sigma_{t2} &= \frac{\sigma_1}{2} - \frac{1}{2}\sqrt{\sigma_1^2+4\tau^2}\\
\tau_{\max} &= \frac{1}{2}\sqrt{\sigma_1^2+4\tau^2}
\end{aligned}
$$

Since the root always exceeds $\sigma_1/2$, $\sigma_{t2}$ has the opposite sign to $\sigma_{t1}$.

*Status:* exact (plane stress transformation).

> [!example] Example 5.13. Stresses on an inclined plane, and the principal stresses
> **Problem.** An element carries $\sigma_1 = 80$ MPa (tension), $\sigma_2 = 30$ MPa (compression) and $\tau = 25$ MPa. Find the normal and shear stresses on a plane whose normal is at 30° to $\sigma_1$, the principal stresses and their planes, and the maximum shear stress.
>
> **Given**
>
> - $\sigma_1 = +80\ \text{MPa}$, $\sigma_2 = -30\ \text{MPa}$, $\tau = 25\ \text{MPa}$, $\theta = 30°$
>
> **Solution**
> $$
> \begin{aligned}
> \frac{\sigma_1+\sigma_2}{2} &= 25\ \text{MPa}, \qquad \frac{\sigma_1-\sigma_2}{2} = 55\ \text{MPa}\\
> \sigma_n &= 25 + 55\cos 60° + 25\sin 60° = 25 + 27.5 + 21.65 = 74.2\ \text{MPa}\\
> \tau_\theta &= 55\sin 60° - 25\cos 60° = 47.63 - 12.5 = 35.1\ \text{MPa}\\
> \tau_{\max} &= \tfrac{1}{2}\sqrt{(\sigma_1-\sigma_2)^2+4\tau^2} = \tfrac{1}{2}\sqrt{110^2 + 4(25)^2} = 60.4\ \text{MPa}\\
> \sigma_{t1} &= 25 + 60.4 = 85.4\ \text{MPa}, \qquad \sigma_{t2} = 25 - 60.4 = -35.4\ \text{MPa}\\
> \tan 2\theta &= \frac{2(25)}{110} = 0.4545 \;\Rightarrow\; \theta_1 = 12.2°, \quad \theta_2 = 102.2°\\
> &\text{planes of } \tau_{\max} \text{ at } 57.2° \text{ and } 147.2°
> \end{aligned}
> $$
>
> **Notes**
>
> - Check: substituting $\theta = 12.2°$ into the $\sigma_n$ equation returns 85.4 MPa, and $\tau_\theta$ returns zero.
> - $\sigma_{t1} + \sigma_{t2} = \sigma_1 + \sigma_2 = 50$ MPa. The sum of normal stresses is invariant, a quick check on any answer.

> [!tip] Quick fact
> With one direct stress $\sigma$ and a shear stress $\tau$: $\tau_{\max} = \tfrac12\sqrt{\sigma^2 + 4\tau^2}$ and $\sigma_{\max} = \sigma/2 + \tau_{\max}$.

### B6. Principal stresses in the design of machine members

Propeller shafts, C-frames and crankshafts carry a direct or bending stress together with a torsional shear stress on the same fibre. With $\sigma_t$ or $\sigma_c$ the total direct stress (axial plus bending) and $\tau$ the torsional shear stress:

$$
\begin{aligned}
\sigma_{t(\max)} &= \frac{\sigma_t}{2} + \frac{1}{2}\sqrt{\sigma_t^2+4\tau^2}\\
\sigma_{c(\max)} &= \frac{\sigma_c}{2} + \frac{1}{2}\sqrt{\sigma_c^2+4\tau^2}\\
\tau_{\max} &= \frac{1}{2}\sqrt{\sigma_t^2+4\tau^2}
\end{aligned}
$$

When $\tau = 0$, as in a thin cylinder under pressure, $\sigma_{t(\max)} = \sigma_t$. When an axial load acts with bending and torsion (ship propeller shafts, worm-gear shafts), its stress is added to the bending stress on the fibre being checked, with the sign set by pull or push.

> [!example] Example 5.14. Hollow shaft with thrust, bending and torsion
> **Problem.** A hollow shaft, 60 mm outside and 40 mm inside diameter, carries a torque of 1.5 kN·m, a bending moment of 1.0 kN·m and an axial compressive thrust of 20 kN. Find the maximum compressive principal stress and the maximum shear stress.
>
> **Given**
>
> - $d_o = 60\ \text{mm}$, $d_i = 40\ \text{mm}$
> - $T = 1.5\times10^6\ \text{N·mm}$, $M = 1.0\times10^6\ \text{N·mm}$, $F = 20\,000\ \text{N}$ (compressive)
>
> **Solution**
> On the fibre where bending also compresses, the thrust stress and the bending stress add.
> $$
> \begin{aligned}
> A &= \frac{\pi}{4}(60^2-40^2) = 1570.8\ \text{mm}^2\\
> \sigma_o &= \frac{20\,000}{1570.8} = 12.732\ \text{MPa (C)}\\
> Z &= \frac{\pi}{32}\cdot\frac{60^4-40^4}{60} = 17\,017\ \text{mm}^3\\
> \sigma_b &= \frac{1\times10^6}{17\,017} = 58.765\ \text{MPa}\\
> \sigma_c &= 58.765 + 12.732 = 71.50\ \text{MPa (C)}\\
> \tau &= \frac{T}{2Z} = \frac{1.5\times10^6}{34\,034} = 44.07\ \text{MPa}\\
> \sqrt{\sigma_c^2 + 4\tau^2} &= \sqrt{71.50^2 + 4(44.07)^2} = 113.50\ \text{MPa}\\
> \sigma_{c(\max)} &= \frac{71.50}{2} + \frac{113.50}{2} = 35.75 + 56.75 = 92.5\ \text{MPa}\\
> \tau_{\max} &= \frac{113.50}{2} = 56.75\ \text{MPa}
> \end{aligned}
> $$
>
> **Notes**
>
> - For a circular section the polar section modulus is twice the bending one, $Z_p = J/r = 2Z$.
> - The other principal stress on that fibre is $35.75 - 56.75 = -21.0$, that is 21.0 MPa of the opposite sign (tension).

### B7. Theories of failure under static load

Material strengths come from uniaxial tests, but real parts see biaxial or triaxial stress. A theory of failure states which quantity, reaching its uniaxial limiting value, causes failure. Ductile materials fail by yielding, with the limit taken as the tensile yield stress $\sigma_{yt}$ (assumed equal in compression). Brittle materials fail by fracture, with the limit taken as the ultimate stress $\sigma_u$.

**1. Maximum principal (normal) stress theory, Rankine.** Failure occurs when the largest principal stress reaches the limiting strength.

$$
\sigma_{t1} = \frac{\sigma_{yt}}{\text{F.S.}} \;\;\text{(ductile)}, \qquad \sigma_{t1} = \frac{\sigma_u}{\text{F.S.}} \;\;\text{(brittle)}
$$

It ignores shear, so it is not used for ductile materials. It is used for **brittle** materials, which are relatively strong in shear.

**2. Maximum shear stress theory, Guest or Tresca.** Failure occurs when the maximum shear stress reaches the shear stress at yield in a tension test, which is half the tensile yield stress.

$$
\tau_{\max} = \frac{\tau_{yt}}{\text{F.S.}} = \frac{\sigma_{yt}}{2\,\text{F.S.}}
$$

It is widely used for **ductile** materials.

**3. Maximum principal strain theory, Saint Venant.** Failure occurs when the largest principal strain reaches the strain at yield in a tension test.

$$
\varepsilon_{\max} = \frac{\sigma_{t1}}{E} - \frac{\sigma_{t2}}{m\,E} = \frac{\sigma_{yt}}{E\,\text{F.S.}} \quad\Longrightarrow\quad \sigma_{t1} - \frac{\sigma_{t2}}{m} = \frac{\sigma_{yt}}{\text{F.S.}}
$$

It gives reliable results only in particular cases and is not generally used.

**4. Maximum strain energy theory, Haigh.** Failure occurs when the strain energy per unit volume reaches its value at yield in a tension test.

$$
U_1 = \frac{1}{2E}\left[\sigma_{t1}^2 + \sigma_{t2}^2 - \frac{2\,\sigma_{t1}\sigma_{t2}}{m}\right], \qquad U_2 = \frac{1}{2E}\left(\frac{\sigma_{yt}}{\text{F.S.}}\right)^2
$$

$$
U_1 = U_2 \quad\Longrightarrow\quad \sigma_{t1}^2 + \sigma_{t2}^2 - \frac{2\,\sigma_{t1}\sigma_{t2}}{m} = \left(\frac{\sigma_{yt}}{\text{F.S.}}\right)^2
$$

It may be used for ductile materials.

**5. Maximum distortion energy theory, Hencky and von Mises.** Failure occurs when the distortion (shear strain) energy per unit volume reaches its value at yield in a tension test. Distortion energy is the total strain energy minus the energy of the uniform (volume-changing) part of the stress.

$$
\sigma_{t1}^2 + \sigma_{t2}^2 - \sigma_{t1}\,\sigma_{t2} = \left(\frac{\sigma_{yt}}{\text{F.S.}}\right)^2
$$

It is the preferred theory for **ductile** materials, in place of the strain energy theory.

> [!warning] Misprint in the chapter, Art. 5.14 and the book's Example 5.16
> The book prints the distortion energy condition with $-2\,\sigma_{t1}\sigma_{t2}$. With that factor the left side becomes $(\sigma_{t1}-\sigma_{t2})^2$, which is just the maximum shear stress theory again. The correct coefficient is 1, as the book itself uses in its own Example 5.18. The book's Example 5.16 answer for this theory (13.4 mm, identical to its Tresca answer) comes from the misprint; the correct value is about 13.0 mm.
>
> > [!success] Correct formula
> > The distortion energy (von Mises) condition has a coefficient of **1** on the product term:
> > $$
> > \sigma_{t1}^2 + \sigma_{t2}^2 - \sigma_{t1}\,\sigma_{t2} = \left(\frac{\sigma_{yt}}{\text{F.S.}}\right)^2
> > $$
> > For a fibre with one direct stress $\sigma$ and a shear stress $\tau$ it reduces to $\sqrt{\sigma^2 + 3\tau^2} = \sigma_{yt}/\text{F.S.}$ If your working reduces to $\sqrt{\sigma^2 + 4\tau^2}$ instead, you have used the Tresca condition.

**Two useful shortcuts (derived here, not printed in the chapter).** For a fibre with one direct stress $\sigma$ and a shear stress $\tau$, substituting the $\sigma_2 = 0$ principal stresses gives:

$$
\text{Tresca: } \sqrt{\sigma^2 + 4\tau^2} = \frac{\sigma_{yt}}{\text{F.S.}}, \qquad \text{von Mises: } \sqrt{\sigma^2 + 3\tau^2} = \frac{\sigma_{yt}}{\text{F.S.}}
$$

> [!example] Example 5.15. One bolt, five theories
> **Problem.** A bolt carries an axial pull of 16 kN and a transverse shear force of 8 kN. The permissible tensile stress at the elastic limit is 120 MPa and Poisson's ratio is 0.3. Find the bolt diameter by each of the five theories, taking the shear stress as the shear force over the full area.
>
> **Given**
>
> - $P = 16\,000\ \text{N}$, $P_s = 8000\ \text{N}$
> - $\sigma_{yt}/\text{F.S.} = 120\ \text{MPa}$, $1/m = 0.3$
>
> **Solution**
> Let $s = P_s/A$. Then $\sigma_1 = 2s$ and $\tau = s$, so
> $$
> \begin{aligned}
> \sigma_{t1} &= s + \tfrac{1}{2}\sqrt{4s^2+4s^2} = (1+\sqrt{2})\,s = 2.414\,s\\
> \sigma_{t2} &= (1-\sqrt{2})\,s = -0.414\,s, \qquad \tau_{\max} = \sqrt{2}\,s = 1.414\,s
> \end{aligned}
> $$
> Each theory fixes $s$, then $A = 8000/s$ and $d = \sqrt{4A/\pi}$:
>
> | Theory | Condition | $s$ (MPa) | $d$ (mm) |
> | --- | --- | --- | --- |
> | Rankine | $2.414\,s = 120$ | 49.71 | 14.3 |
> | Tresca | $1.414\,s = 60$ | 42.43 | 15.5 |
> | Saint Venant | $(2.414 + 0.3\times0.414)\,s = 2.538\,s = 120$ | 47.27 | 14.7 |
> | Haigh | $s^2(5.828 + 0.172 + 0.6) = 6.6\,s^2 = 120^2$ | 46.71 | 14.8 |
> | von Mises | $s^2(5.828 + 0.172 + 1) = 7\,s^2 = 120^2$ | 45.36 | 15.0 |
>
> **Notes**
>
> - Here $\sigma_{t1}\sigma_{t2} = -s^2$. A negative product makes the last term of the energy theories **add**.
> - Tresca is the most conservative of the five for this stress state. For a ductile bolt, quote Tresca or von Mises (15.5 mm or 15.0 mm) and round up to a standard size.

> [!example] Example 5.16. Largest torque on a shaft already in bending
> **Problem.** A 40 mm steel shaft carries a bending moment of 600 N·m. The yield stress is 300 MPa and the factor of safety is 2. Find the largest torque it can also carry by the maximum normal stress, maximum shear stress, and distortion energy theories.
>
> **Given**
>
> - $d = 40\ \text{mm}$, $M = 600\times10^3\ \text{N·mm}$
> - $\sigma_{yt}/\text{F.S.} = 150\ \text{MPa}$
>
> **Solution**
> $$
> \sigma = \frac{32M}{\pi d^3} = \frac{600\times10^3}{6283} = 95.49\ \text{MPa}, \qquad \tau = \frac{16T}{\pi d^3} = \frac{T}{12\,566}
> $$
>
> | Theory | Condition | $\tau$ (MPa) | $T$ (N·m) |
> | --- | --- | --- | --- |
> | Rankine | $\tfrac{95.49}{2} + \tfrac{1}{2}\sqrt{95.49^2 + 4\tau^2} = 150$ | 90.42 | 1136 |
> | Tresca | $\sqrt{95.49^2 + 4\tau^2} = 150$ | 57.84 | 727 |
> | von Mises | $\sqrt{95.49^2 + 3\tau^2} = 150$ | 66.79 | 839 |
>
> **Notes**
>
> - For a ductile shaft the design answer is the Tresca value, 727 N·m, or von Mises, 839 N·m. The Rankine value is not safe for ductile steel.
> - Von Mises allows about 15 % more torque than Tresca in this combination. For a fibre carrying $\sigma$ and $\tau$, the two theories agree only when $\tau = 0$.

> [!tip] Quick fact
> Brittle materials: Rankine (maximum principal stress). Ductile materials: Tresca (maximum shear stress) or von Mises (distortion energy), von Mises preferred.

### B8. Eccentric loading, direct and bending stresses combined

A load whose line of action is parallel to the centroidal axis but offset from it by an **eccentricity** $e$ is an eccentric load (C-clamps, punch frames, brackets, offset links). Add two equal and opposite forces $P$ at the centroid. One of them with the original load forms a couple $P e$; the other produces a uniform direct stress. For a compressive load:

$$
\sigma_o = \frac{P}{A}, \qquad \sigma_b = \frac{P\,e\,y_c}{I} \;\;\text{(compressive edge)}, \qquad \sigma_b = \frac{P\,e\,y_t}{I} \;\;\text{(tensile edge)}
$$

By superposition,

$$
\sigma_c = \frac{P\,e\,y_c}{I} + \frac{P}{A} = \frac{M}{Z} + \frac{P}{A} = \sigma_b + \sigma_o, \qquad \sigma_t = \frac{P\,e\,y_t}{I} - \frac{P}{A} = \sigma_b - \sigma_o
$$

For a tensile load, interchange the subscripts $c$ and $t$.

- If $\sigma_o \ge \sigma_b$, the whole section is in compression.
- If $\sigma_o < \sigma_b$, one side is in tension and the other in compression.

**Load eccentric about both axes.** With the load offset from both centroidal axes, the stress at a corner fibre is

$$
\sigma = \frac{P}{A} \pm \frac{P\,e_x\,x}{I_{XX}} \pm \frac{P\,e_y\,y}{I_{YY}}
$$

In the chapter's notation, $e_x$ is the offset measured **perpendicular to** the X-axis, $x$ is the distance of the fibre from the X-axis, and likewise $e_y$ and $y$ are measured perpendicular to the Y-axis. Each term is simply (moment about an axis) times (distance from that axis) over ($I$ about that axis). Take the sign of each term from which side of the axis the fibre lies on relative to the load.

**The middle-third rule (a consequence, not printed in the chapter).** For a rectangle of width $b$ in the plane of the eccentricity, $\sigma_o = \sigma_b$ gives $e = Z/A = b/6$. A load inside the middle third causes no tension anywhere.

> [!example] Example 5.17. Short column with an offset load
> **Problem.** A short cast iron column of 120 mm by 80 mm section carries a compressive load of 150 kN applied 15 mm from the centroid along the 120 mm direction. Find the maximum and minimum stresses, and the largest eccentricity for which no tension occurs.
>
> **Given**
>
> - Section $120\times80\ \text{mm}$, bending in the plane of the 120 mm side
> - $P = 150\,000\ \text{N}$, $e = 15\ \text{mm}$
>
> **Solution**
> $$
> \begin{aligned}
> A &= 9600\ \text{mm}^2, \qquad Z = \frac{80(120)^2}{6} = 192\,000\ \text{mm}^3\\
> \sigma_o &= \frac{150\,000}{9600} = 15.625\ \text{MPa}\\
> \sigma_b &= \frac{150\,000(15)}{192\,000} = 11.719\ \text{MPa}\\
> \sigma_{\max} &= 15.625 + 11.719 = 27.34\ \text{MPa (C)}\\
> \sigma_{\min} &= 15.625 - 11.719 = 3.91\ \text{MPa (C)}\\
> e_{\text{no tension}} &= \frac{Z}{A} = \frac{192\,000}{9600} = 20\ \text{mm} = \frac{120}{6}
> \end{aligned}
> $$
>
> **Notes**
>
> - Since $\sigma_o > \sigma_b$, the whole section stays in compression, which suits cast iron.
> - The section modulus must be taken about the axis the eccentricity bends about: $d\,b^2/6$ with $b = 120$ here.

> [!example] Example 5.18. Base plate loaded off both axes
> **Problem.** A rectangular base 1.2 m by 0.8 m carries a vertical load of 60 kN at a point 0.20 m from the centroid along the long direction and 0.10 m along the short direction. Find the stress at each corner.
>
> **Given**
>
> - Long side $1.2\ \text{m}$, short side $0.8\ \text{m}$
> - $P = 60\ \text{kN}$; offsets $0.20\ \text{m}$ (long) and $0.10\ \text{m}$ (short)
>
> **Solution**
> $$
> \begin{aligned}
> A &= 0.96\ \text{m}^2, \qquad \frac{P}{A} = 62.5\ \text{kN/m}^2\\
> &\text{offset along the long side:}\\
> I_1 &= \frac{0.8(1.2)^3}{12} = 0.1152\ \text{m}^4, \qquad \frac{P(0.20)(0.6)}{I_1} = 62.5\ \text{kN/m}^2\\
> &\text{offset along the short side:}\\
> I_2 &= \frac{1.2(0.8)^3}{12} = 0.0512\ \text{m}^4, \qquad \frac{P(0.10)(0.4)}{I_2} = 46.9\ \text{kN/m}^2
> \end{aligned}
> $$
> Corner stresses (compression positive):
> $$
> \begin{aligned}
> \text{nearest corner:}\quad & 62.5 + 62.5 + 46.9 = 171.9\ \text{kN/m}^2\\
> & 62.5 + 62.5 - 46.9 = 78.1\ \text{kN/m}^2\\
> & 62.5 - 62.5 + 46.9 = 46.9\ \text{kN/m}^2\\
> \text{farthest corner:}\quad & 62.5 - 62.5 - 46.9 = -46.9\ \text{kN/m}^2 \;\;\text{(tension)}
> \end{aligned}
> $$
>
> **Notes**
>
> - The load lies outside the kern: $0.20/(1.2/6) + 0.10/(0.8/6) = 1.75 > 1$, so tension at the far corner was to be expected.
> - Pair each offset with the $I$ about the axis it bends about; this is where most errors in two-axis problems come from.

> [!example] Example 5.19. T-section bracket with an eccentric pull
> **Problem.** The cast iron T-section of Example 5.7 forms a wall bracket. A horizontal belt pull of 12 kN acts on a line 60 mm beyond the flange face, parallel to the section's axis. Find the maximum tensile and compressive stresses.
>
> **Given**
>
> - Section from Example 5.7: $A = 3600\ \text{mm}^2$, $I = 3.142\times10^6\ \text{mm}^4$, $h = 32.22\ \text{mm}$, $h_1 = 67.78\ \text{mm}$
> - $P = 12\,000\ \text{N}$ (tension), load line 60 mm outside the flange face
>
> **Solution**
> $$
> \begin{aligned}
> e &= 60 + 32.22 = 92.22\ \text{mm}\\
> M &= 12\,000(92.22) = 1.107\times10^6\ \text{N·mm}\\
> \sigma_o &= \frac{12\,000}{3600} = 3.33\ \text{MPa (T)}\\
> \sigma_{b,\text{flange}} &= \frac{M\,h}{I} = \frac{(1.107\times10^6)(32.22)}{3.142\times10^6} = 11.35\ \text{MPa (T)}\\
> \sigma_{b,\text{web}} &= \frac{M\,h_1}{I} = \frac{(1.107\times10^6)(67.78)}{3.142\times10^6} = 23.87\ \text{MPa (C)}\\
> \sigma_{t(\max)} &= 3.33 + 11.35 = 14.7\ \text{MPa at the flange}\\
> \sigma_{c(\max)} &= 23.87 - 3.33 = 20.5\ \text{MPa at the web tip}
> \end{aligned}
> $$
>
> **Notes**
>
> - A pull on the flange side bends the flange into tension, which is the favourable arrangement for cast iron.
> - The eccentricity is measured to the **centroid**, not to the flange face.

> [!tip] Quick fact
> Middle-third rule: a load on a rectangle causes no tension when $e \le b/6$.

### B9. Shear stresses in beams

A beam carrying a bending moment almost always carries a shear force too. The shear stress is not uniform: it is zero at the outer fibres and, for ordinary sections, greatest at the neutral axis.

![[14.3-14-transverse-and-longitudinal-shear.png|380]]
*Transverse shear in a beam comes with an equal longitudinal shear. Mallare L03, slide 33.*

$$
\tau = \frac{F}{I\,b}\,A\,\bar{y}
$$

where $F$ is the vertical shear force, $I$ the second moment about the neutral axis, $b$ the width at the level considered, $A$ the area beyond that level, and $\bar{y}$ the distance from the neutral axis to the centroid of $A$. At the neutral axis this is written $\tau_{\max} = \dfrac{F\,A\,\bar{y}}{I\,b}$ with $A$ the area above the neutral axis.

**Rectangle** $b \times h$, at distance $y$ from the neutral axis:

$$
\tau = \frac{F}{2I}\left(\frac{h^2}{4} - y^2\right) = \frac{3F}{2bh^3}\left(h^2 - 4y^2\right), \qquad \tau_{\max} = \frac{3F}{2bh} = 1.5\,\tau_{\text{avg}}
$$

**Circle** of diameter $d$:

$$
\tau = \frac{F}{3I}\left(\frac{d^2}{4} - y^2\right) = \frac{16F}{3\pi d^4}\left(d^2 - 4y^2\right), \qquad \tau_{\max} = \frac{4F}{3\left(\tfrac{\pi}{4}d^2\right)} = \frac{4}{3}\,\tau_{\text{avg}}
$$

**I-section** (overall depth $H$, flange width $B$, web depth $h$, web thickness $b$): the maximum is at the neutral axis,

$$
\tau_{\max} = \frac{F}{I\,b}\left[\frac{B}{8}\left(H^2-h^2\right) + \frac{b\,h^2}{8}\right]
$$

and at the web-flange junction the stress jumps because the width changes from $B$ to $b$:

$$
\tau_{\text{flange side}} = \frac{F}{8I}\left(H^2-h^2\right), \qquad \tau_{\text{web side}} = \frac{F}{8I}\cdot\frac{B}{b}\left(H^2-h^2\right)
$$

> [!warning] Misprint in the chapter, Art. 5.16
> For the rectangle and the circle, the book says the maximum is obtained by "substituting $y = h/2$" (or $d/2$). At $y = h/2$ the stress is **zero**. The maximum comes from $y = 0$, the neutral axis.
>
> > [!success] Correct method
> > Evaluate $\tau = \dfrac{F}{I\,b}\,A\bar{y}$ at the **neutral axis** ($y = 0$), where $A\bar{y}$ is largest. This gives $\tau_{\max} = 1.5\,\tau_{\text{avg}}$ for a rectangle and $\tfrac{4}{3}\,\tau_{\text{avg}}$ for a solid circle, with $\tau_{\text{avg}} = F/A$. The outer fibre, $y = h/2$ or $d/2$, is where the shear stress is zero.

> [!example] Example 5.20. Shear stress distribution in rectangular and circular beams
> **Problem.** A shear force of 30 kN acts on (a) a rectangular section 50 mm wide and 120 mm deep, and (b) a solid circular section 60 mm in diameter. Find the average and maximum shear stresses, and for (a) the stress 30 mm from the neutral axis.
>
> **Given**
>
> - $F = 30\,000\ \text{N}$
> - (a) $b = 50\ \text{mm}$, $h = 120\ \text{mm}$; (b) $d = 60\ \text{mm}$
>
> **Solution**
> $$
> \begin{aligned}
> \text{(a)}\quad \tau_{\text{avg}} &= \frac{30\,000}{50(120)} = 5.0\ \text{MPa}, \qquad \tau_{\max} = 1.5(5.0) = 7.5\ \text{MPa}\\
> \tau_{30} &= \frac{3F}{2bh^3}\left(h^2-4y^2\right) = \frac{3(30\,000)}{2(50)(120)^3}\left(14\,400 - 3600\right) = 5.63\ \text{MPa}\\
> \text{(b)}\quad \tau_{\text{avg}} &= \frac{30\,000}{\tfrac{\pi}{4}(60)^2} = 10.6\ \text{MPa}, \qquad \tau_{\max} = \frac{4}{3}(10.6) = 14.1\ \text{MPa}
> \end{aligned}
> $$
>
> **Notes**
>
> - General-formula check for (a) at the neutral axis: $A = 50(60) = 3000$ mm², $\bar{y} = 30$ mm, $I = 7.2\times10^6$ mm⁴, so $\tau = 30\,000(3000)(30)/[7.2\times10^6(50)] = 7.5$ MPa.
> - The factors 1.5 and 4/3 are worth memorising; the board asks for them directly.

> [!example] Example 5.21. Shear stress in an I-beam web and flange
> **Problem.** An I-section is 300 mm deep and 150 mm wide, with 15 mm flanges and a 9 mm web. It carries a shear force of 120 kN. Find $I$, the maximum shear stress, and the shear stress on both sides of the web-flange junction.
>
> **Given**
>
> - $H = 300$, $B = 150$, flange thickness $15$, so $h = 270$; web $b = 9$ (mm)
> - $F = 120\,000\ \text{N}$
>
> **Solution**
> Using the I-section row of Table 5.1 with the cut-out width $b_1 = 150 - 9 = 141$ mm and depth $h_1 = 270$ mm:
> $$
> \begin{aligned}
> I &= \frac{150(300)^3 - 141(270)^3}{12} = 1.062\times10^8\ \text{mm}^4\\
> \tau_{\max} &= \frac{120\,000}{(1.062\times10^8)(9)}\left[\frac{150}{8}(300^2-270^2) + \frac{9(270)^2}{8}\right] = 50.5\ \text{MPa}\\
> \tau_{\text{flange side}} &= \frac{120\,000}{8(1.062\times10^8)}(300^2-270^2) = 2.41\ \text{MPa}\\
> \tau_{\text{web side}} &= 2.41\times\frac{150}{9} = 40.2\ \text{MPa}
> \end{aligned}
> $$
>
> **Notes**
>
> - The web carries almost all of the shear. The common approximation $F/(H\,b) = 120\,000/(300\times9) = 44.4$ MPa lies between the web's junction and peak values.
> - Check by $A\bar{y}$: area above the neutral axis $3465$ mm², centroid $116.2$ mm from it, giving the same 50.5 MPa.

> [!tip] Quick fact
> Beam shear stress is largest at the neutral axis: $1.5\,\tau_{\text{avg}}$ for a rectangle, $\tfrac43\tau_{\text{avg}}$ for a circle.

---

## Part C. Variable stresses in machine parts, Chapter 6

*Block 3, about 65 minutes.*

Few machine parts see only static load. Axles, shafts, crankshafts, connecting rods, springs and gear teeth carry loads that vary with time, and they fail by fatigue at stresses well below the static strength. Much of this chapter is empirical: the factors and failure lines are fits to test data and design conventions. Learn the structure of the equations, and read every factor as a correction to the ideal test result.

### C1. Kinds of variable stress

Consider a loaded beam rotating about its axis. A fibre at the top is in compression; half a revolution later it is at the bottom and in tension. Stresses that swing from a value in compression to the same value in tension are **completely reversed** or **cyclic** stresses. The chapter names three other patterns:

![[14.1-21-fluctuating-stress-types.png|480]]
*Kinds of cyclic stress against time: reversed, repeated and fluctuating, with mean and alternating parts. Mallare L01, slide 25.*

- **Fluctuating stress:** varies between a minimum and a maximum of the **same** sign.
- **Repeated stress:** varies from **zero** to a maximum.
- **Alternating stress:** varies between a minimum and a maximum of **opposite** sign.

> [!tip] Quick fact
> Fluctuating: between two values of the same sign. Repeated: from zero to a maximum. Alternating: between values of opposite sign.

### C2. Fatigue and the endurance limit

A material under repeated stress can fail below its yield stress. This is **fatigue**. It proceeds by the growth of fine, initially microscopic cracks and may give no warning. It depends on the size of the part, on the relative magnitudes of the static and fluctuating loads, and on the number of load reversals.

![[14.3-31-rotating-beam-fatigue-test.png|440]]
*Rotating-beam fatigue test: as the loaded specimen turns, each fibre passes from maximum tension to maximum compression once per turn. Mallare L03, slide 64.*

In the **rotating beam test**, a mirror-polished standard specimen is rotated while loaded in bending, so every surface fibre sees a completely reversed stress. The number of cycles to failure is recorded for several stress levels and plotted as the stress-cycle curve. Below a certain stress the specimen does not fail however many cycles are applied. That stress is the **endurance limit** or fatigue limit $\sigma_e$: the maximum completely reversed bending stress a polished standard specimen withstands for an infinite number of cycles, usually taken as $10^7$. For other kinds of loading the term **endurance strength** is used.

A general fluctuating stress between $\sigma_{\min}$ and $\sigma_{\max}$ is treated as a steady (mean) stress plus a completely reversed (variable) component:

$$
\sigma_m = \frac{\sigma_{\max}+\sigma_{\min}}{2}, \qquad \sigma_v = \frac{\sigma_{\max}-\sigma_{\min}}{2}
$$

For repeated loading, $\sigma_{\min} = 0$, so $\sigma_m = \sigma_v = \sigma_{\max}/2$.

The **stress ratio** and the chapter's relation between endurance limit and stress ratio are

$$
R = \frac{\sigma_{\min}}{\sigma_{\max}}, \qquad \sigma'_e = \frac{3\sigma_e}{2-R}
$$

with $R = -1$ for completely reversed stress and $R = 0$ for repeated stress. Here $\sigma'_e$ is the endurance limit for the stress range described by $R$, and $\sigma_e$ is the completely reversed value.

*Status:* empirical. The relation is best read as giving the largest cycle stress $\sigma_{\max}$ that can be sustained at that $R$: it returns $\sigma_e$ at $R = -1$ and $1.5\,\sigma_e$ at $R = 0$. It should not be trusted near $R = 1$, the static case.

> [!warning] Misprint in the chapter, Art. 6.3
> The book defines the stress ratio as $\sigma_{\max}/\sigma_{\min}$. With that definition repeated loading would give an infinite ratio, not the $R = 0$ the book states, and "R cannot be greater than unity" would be false. The definition consistent with every statement in the article is $R = \sigma_{\min}/\sigma_{\max}$.
>
> > [!success] Correct definition
> > $R = \sigma_{\min}/\sigma_{\max}$, with signs kept (tension positive). For the tension-dominated cycles the chapter deals with, $R$ runs from $-1$ (completely reversed) through $0$ (repeated) to $+1$ (steady). Use this $R$ in $\sigma'_e = 3\sigma_e/(2-R)$.

> [!example] Example 6.1. Mean stress, variable stress and stress ratio
> **Problem.** A fibre in a machine part sees a stress varying from +180 MPa to −60 MPa. Find the mean and variable stresses and the stress ratio, and name the type of cycle. If the completely reversed endurance limit is 250 MPa, estimate the endurance limit for this stress ratio and for a repeated cycle.
>
> **Given**
>
> - $\sigma_{\max} = +180\ \text{MPa}$, $\sigma_{\min} = -60\ \text{MPa}$
> - $\sigma_e = 250\ \text{MPa}$
>
> **Solution**
> $$
> \begin{aligned}
> \sigma_m &= \frac{180 + (-60)}{2} = 60\ \text{MPa}\\
> \sigma_v &= \frac{180 - (-60)}{2} = 120\ \text{MPa}\\
> R &= \frac{\sigma_{\min}}{\sigma_{\max}} = \frac{-60}{180} = -0.333\\
> \sigma'_e &= \frac{3(250)}{2-(-0.333)} = \frac{750}{2.333} = 321\ \text{MPa}\\
> \text{repeated } (R = 0):\quad \sigma'_e &= \frac{3(250)}{2} = 375\ \text{MPa}
> \end{aligned}
> $$
> The limits have opposite signs, so this is an **alternating** stress.
>
> **Notes**
>
> - The peak stress, 180 MPa, is below 321 MPa, so on this rule the fibre would survive indefinitely.
> - Keep the signs. With $\sigma_{\min}$ negative, the variable part (120 MPa) is twice the mean (60 MPa), so this cycle is dominated by its alternating component.

### C3. Factors that modify the endurance limit

The rotating beam value applies to a small, polished specimen in reversed bending. A real part differs in loading, finish, size and environment, and each difference is represented by a multiplying factor.

**Load factor.** $K_b$ for reversed bending, usually 1; $K_a$ for reversed axial load, about 0.8; $K_s$ for reversed torsion or shear, about 0.55 for ductile and 0.8 for brittle materials.

$$
\sigma_{eb} = \sigma_e K_b = \sigma_e, \qquad \sigma_{ea} = \sigma_e K_a, \qquad \tau_e = \sigma_e K_s
$$

**Surface finish factor** $K_{sur}$ (Fig. 6.3). It is 1 for a mirror-polished surface and falls for rougher or corroding surfaces, and it falls further the stronger the steel. For non-ferrous metals it may be taken as 1.

$$
\begin{aligned}
\sigma_{e1} &= \sigma_{eb}K_{sur} = \sigma_e K_{sur} && \text{(reversed bending)}\\
\sigma_{e1} &= \sigma_{ea}K_{sur} = \sigma_e K_a K_{sur} && \text{(reversed axial load)}\\
\sigma_{e1} &= \tau_e K_{sur} = \sigma_e K_s K_{sur} && \text{(reversed torsion or shear)}
\end{aligned}
$$

Approximate readings of Fig. 6.3 (read by eye from the chart, so treat the second decimal as uncertain):

| Surface condition | $K_{sur}$ at $\sigma_u = 560$ MPa | $K_{sur}$ at $\sigma_u = 700$ MPa |
|---|---|---|
| Mirror polished | 1.00 | 1.00 |
| Polished | 0.93 | 0.92 |
| Machined | 0.86 | 0.84 |
| With sharp circular notch | 0.75 | 0.70 |
| With mill scale | 0.60 | 0.51 |
| Under ordinary water | 0.48 | 0.40 |
| Under salt water | 0.30 | 0.24 |

**Size factor** $K_{sz}$. A larger part contains more defects, so its endurance limit is lower.

$$
\begin{aligned}
\sigma_{e2} &= \sigma_{e1}K_{sz} = \sigma_e K_{sur} K_{sz} && \text{(reversed bending)}\\
\sigma_{e2} &= \sigma_e K_a K_{sur} K_{sz} && \text{(reversed axial load)}\\
\sigma_{e2} &= \sigma_e K_s K_{sur} K_{sz} && \text{(reversed torsion or shear)}
\end{aligned}
$$

| Nominal diameter | $K_{sz}$ |
|---|---|
| 7.657 mm (standard specimen) | 1.0 |
| Above 7.657 mm, up to 50 mm | 0.85 |
| Above 50 mm | 0.75 |

**Other factors.** Reliability $K_r$, temperature $K_t$, impact $K_i$ and others. With all of them:

$$
\begin{aligned}
\sigma'_e &= \sigma_{eb}\,K_{sur}K_{sz}K_rK_tK_i && \text{(reversed bending)}\\
\sigma'_e &= \sigma_{ea}\,K_{sur}K_{sz}K_rK_tK_i && \text{(reversed axial load)}\\
\sigma'_e &= \tau_e\,K_{sur}K_{sz}K_rK_tK_i && \text{(reversed torsion or shear)}
\end{aligned}
$$

Any factor not given in a problem is taken as 1. Note the clash of symbols: $K_t$ here is a temperature factor, while in C4 it is the theoretical stress concentration factor.

**Endurance limit and ultimate strength** *(empirical)*:

$$
\begin{aligned}
&\text{steel:} && \sigma_e = 0.5\,\sigma_u\\
&\text{cast steel:} && \sigma_e = 0.4\,\sigma_u\\
&\text{cast iron:} && \sigma_e = 0.35\,\sigma_u\\
&\text{non-ferrous metals and alloys:} && \sigma_e = 0.3\,\sigma_u
\end{aligned}
$$

**Factor of safety for fatigue.** Under fatigue loading the endurance limit is the failure criterion:

$$
\text{F.S.} = \frac{\text{endurance limit stress}}{\text{design or working stress}} = \frac{\sigma_e}{\sigma_d}
$$

For steel, $\sigma_e$ is about 0.8 to 0.9 of the yield stress $\sigma_y$.

> [!example] Example 6.2. Corrected endurance limit and design stress for an axially loaded rod
> **Problem.** A machined steel rod 30 mm in diameter, with $\sigma_u = 560$ MPa, carries a completely reversed axial load. Take a reliability factor of 0.9 and a factor of safety of 2. Estimate the corrected endurance limit, the design stress and the allowable load amplitude. Also give the endurance limit in reversed torsion for the same steel.
>
> **Given**
>
> - $\sigma_u = 560\ \text{MPa}$, $d = 30\ \text{mm}$, machined surface
> - $K_a = 0.8$; $K_{sur} = 0.86$ (Fig. 6.3); $K_{sz} = 0.85$ (between 7.657 and 50 mm); $K_r = 0.9$; F.S. $= 2$
>
> **Solution**
> $$
> \begin{aligned}
> \sigma_e &= 0.5\,\sigma_u = 280\ \text{MPa}\\
> \sigma'_e &= \sigma_e K_a K_{sur} K_{sz} K_r = 280(0.8)(0.86)(0.85)(0.9) = 147.4\ \text{MPa}\\
> \sigma_d &= \frac{\sigma'_e}{\text{F.S.}} = \frac{147.4}{2} = 73.7\ \text{MPa}\\
> P_{\text{allow}} &= \sigma_d\,A = 73.7\times\frac{\pi}{4}(30)^2 = 52\,100\ \text{N}\\
> \tau_e &= \sigma_e K_s = 280(0.55) = 154\ \text{MPa}
> \end{aligned}
> $$
>
> **Notes**
>
> - The corrections together cut the endurance limit to about half of the laboratory value.
> - The surface factor must be read at the **ultimate** strength of the material, not at the endurance limit.

> [!tip] Quick fact
> Empirical endurance limit: $\sigma_e \approx 0.5\,\sigma_u$ for steel, 0.4 for cast steel, 0.35 for cast iron, 0.3 for non-ferrous metals.
> Load factors: 1 for reversed bending, about 0.8 for reversed axial load, about 0.55 for reversed torsion (ductile).

### C4. Stress concentration

Where a part changes shape abruptly (fillets, notches, holes, keyways, splines, scratches), the simple stress distribution no longer holds and the stress near the discontinuity rises well above the average. This is **stress concentration**. The maximum occurs at the boundary of the discontinuity and acts parallel to it.

![[14.3-32-stress-flow-at-shoulder.png|400]]
*Stress flow lines crowd together at a change of section: stress concentration. Mallare L03, slide 66.*

The **theoretical or form stress concentration factor** is

$$
K_t = \frac{\text{maximum stress}}{\text{nominal stress}}
$$

with the nominal stress based on the **net** area at the same section. $K_t$ is a factor of geometry; the material enters later, through the notch sensitivity.

- Under **static** load, stress concentration matters less in **ductile** materials, because local yielding redistributes the stress, and a great deal in **brittle** materials such as castings, where cracks start at the peak. Fillets should be provided at changes of section.
- Under **cyclic** load, stress concentration is serious in ductile materials as well, since local yielding no longer protects them. A local stress above the endurance limit starts a crack that grows to failure.

**Holes and notches.** For a transverse elliptical hole in a wide plate in tension, with $a$ the semi-axis across the load and $b$ the semi-axis along it:

$$
\sigma_{\max} = \sigma\left(1 + \frac{2a}{b}\right), \qquad K_t = 1 + \frac{2a}{b}
$$

A large $a/b$ approaches a crack across the load and $K_t$ becomes very large. A small $a/b$ approaches a slit along the load and the increase is small. A circular hole ($a/b = 1$) gives three times the nominal stress.

For a notch of depth $a$ and root radius $r$, small compared with the plate width:

$$
\sigma_{\max} = \sigma\left(1 + 2\sqrt{\frac{a}{r}}\right)
$$

> [!warning] Misprint in the chapter, Art. 6.12
> The book prints the notch result as $\sigma(1 + 2a/r)$, without the square root. The ellipse result above, with the root radius of an ellipse $r = b^2/a$, gives $b = \sqrt{ar}$ and hence $1 + 2\sqrt{a/r}$. The square-root form is the standard one (Inglis). Be ready to recognise either on a board item.
>
> > [!success] Correct formula
> > For a notch of depth $a$ and root radius $r$, calculate with $K_t = 1 + 2\sqrt{a/r}$, so $\sigma_{\max} = \sigma\left(1 + 2\sqrt{a/r}\right)$. The form without the root is right only when it is written with the semi-axis $b$ of an elliptical hole, $K_t = 1 + 2a/b$, because $a/b = \sqrt{a/r}$ for an ellipse. If a board item's choices match only $1 + 2a/r$, they were built on the book's printing; recognise it, but do not compute with it.

*Status of $K_t$ values:* the ellipse formula is an elasticity result for an infinite plate; the tables below are from experiments and analysis on specific geometries.

**Reducing stress concentration.** It cannot be removed, but it can be reduced. The useful picture is of **stress flow lines**, which bunch together at a sharp re-entrant corner; the aim is to keep their spacing as even as possible. Practical measures are generous fillets at shoulders; where a bearing seat does not allow a large fillet, an undercut or relief groove cut into the shoulder or a notch cut in the larger diameter; relief grooves at the end of threads and reduced shank diameters for bolts; and, for press fits, a gradual transition from the stiff hub to the shaft, for example a raised seat with fillets or relief grooves.

**Designing against fatigue failure.** Make changes of section gradual; avoid holes, notches and other stress raisers; provide stress-relieving fillets and grooves where needed; protect the part from corrosion; give it a smooth surface finish; choose a material of high fatigue strength; and induce residual compressive stress in the surface (for example by shot peening or surface rolling).

**Tables 6.1 to 6.8. Theoretical stress concentration factors** (abridged; the full tables are in the chapter)

Table 6.1. Plate of width $b$ with a central hole of diameter $d$, in tension:

| $d/b$ | 0.05 | 0.10 | 0.15 | 0.20 | 0.25 | 0.30 | 0.35 | 0.40 | 0.45 | 0.50 | 0.55 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| $K_t$ | 2.83 | 2.69 | 2.59 | 2.50 | 2.43 | 2.37 | 2.32 | 2.26 | 2.22 | 2.17 | 2.13 |

Table 6.2. Shaft of diameter $D$ with a transverse hole of diameter $d$, in bending:

| $d/D$ | 0.02 | 0.04 | 0.08 | 0.10 | 0.12 | 0.16 | 0.20 | 0.24 | 0.28 | 0.30 |
|---|---|---|---|---|---|---|---|---|---|---|
| $K_t$ | 2.70 | 2.52 | 2.33 | 2.26 | 2.20 | 2.11 | 2.03 | 1.96 | 1.92 | 1.90 |

Table 6.3. Stepped shaft with shoulder fillet $r$, in **tension**:

| $D/d$ | $r/d$ = 0.08 | 0.10 | 0.12 | 0.16 | 0.20 | 0.24 | 0.30 |
|---|---|---|---|---|---|---|---|
| 1.01 | 1.27 | 1.24 | 1.21 | 1.17 | 1.15 | 1.14 | 1.13 |
| 1.05 | 1.53 | 1.46 | 1.42 | 1.36 | 1.32 | 1.28 | 1.25 |
| 1.10 | 1.65 | 1.56 | 1.50 | 1.43 | 1.37 | 1.33 | 1.28 |
| 1.20 | 1.82 | 1.68 | 1.62 | 1.51 | 1.44 | 1.38 | 1.34 |
| 1.50 | 2.03 | 1.84 | 1.80 | 1.66 | 1.56 | 1.50 | 1.44 |
| 2.00 | 2.14 | 1.94 | 1.89 | 1.74 | 1.64 | 1.56 | 1.47 |

Table 6.4. Stepped shaft with shoulder fillet $r$, in **bending**:

| $D/d$ | $r/d$ = 0.02 | 0.04 | 0.08 | 0.10 | 0.16 | 0.20 | 0.30 |
|---|---|---|---|---|---|---|---|
| 1.01 | 1.85 | 1.61 | 1.42 | 1.36 | 1.24 | 1.20 | 1.14 |
| 1.05 | 2.20 | 1.88 | 1.60 | 1.53 | 1.40 | 1.34 | 1.25 |
| 1.10 | 2.36 | 1.99 | 1.66 | 1.58 | 1.44 | 1.38 | 1.27 |
| 1.20 | 2.52 | 2.10 | 1.72 | 1.62 | 1.46 | 1.39 | 1.28 |
| 1.50 | 2.75 | 2.20 | 1.78 | 1.68 | 1.50 | 1.42 | 1.29 |
| 2.00 | 2.86 | 2.32 | 1.87 | 1.74 | 1.53 | 1.43 | 1.30 |
| 3.00 | 3.00 | 2.45 | 1.95 | 1.80 | 1.56 | 1.46 | 1.32 |

Table 6.5. Stepped shaft with shoulder fillet $r$, in **torsion**:

| $D/d$ | $r/d$ = 0.02 | 0.04 | 0.08 | 0.10 | 0.16 | 0.20 | 0.30 |
|---|---|---|---|---|---|---|---|
| 1.09 | 1.54 | 1.32 | 1.19 | 1.16 | 1.12 | 1.11 | 1.09 |
| 1.20 | 1.98 | 1.67 | 1.40 | 1.33 | 1.22 | 1.18 | 1.13 |
| 1.33 | 2.14 | 1.79 | 1.48 | 1.41 | 1.28 | 1.22 | 1.16 |
| 2.00 | 2.27 | 1.84 | 1.53 | 1.46 | 1.32 | 1.26 | 1.18 |

Table 6.6. Grooved shaft in **tension** (.. means no value is given in the book):

| $D/d$ | $r/d$ = 0.02 | 0.04 | 0.08 | 0.10 | 0.16 | 0.20 | 0.30 |
|---|---|---|---|---|---|---|---|
| 1.01 | 1.98 | 1.71 | 1.47 | 1.42 | 1.33 | 1.28 | 1.22 |
| 1.05 | 2.85 | 2.36 | 1.94 | 1.81 | 1.61 | 1.54 | 1.41 |
| 1.10 | .. | 2.70 | 2.16 | 2.01 | 1.75 | 1.70 | 1.47 |
| 1.20 | .. | 2.90 | 2.36 | 2.17 | 1.86 | 1.74 | 1.54 |
| 1.50 | .. | .. | 2.54 | 2.33 | 1.94 | 1.79 | 1.57 |
| 2.00 | .. | .. | 2.61 | 2.38 | 1.98 | 1.83 | 1.59 |
| ∞ | .. | .. | 2.69 | 2.44 | 2.03 | 1.86 | 1.61 |

Table 6.7. Grooved shaft in **bending**:

| $D/d$ | $r/d$ = 0.02 | 0.04 | 0.08 | 0.10 | 0.16 | 0.20 | 0.30 |
|---|---|---|---|---|---|---|---|
| 1.01 | 1.74 | 1.68 | 1.47 | 1.41 | 1.32 | 1.27 | 1.20 |
| 1.05 | 2.75 | 2.22 | 1.80 | 1.70 | 1.53 | 1.46 | 1.33 |
| 1.12 | 3.20 | 2.50 | 1.97 | 1.83 | 1.62 | 1.52 | 1.34 |
| 1.30 | 3.40 | 2.70 | 2.04 | 1.91 | 1.67 | 1.57 | 1.38 |
| 2.00 | 3.55 | 2.78 | 2.14 | 1.97 | 1.71 | 1.59 | 1.41 |
| ∞ | 3.60 | 2.85 | 2.17 | 1.98 | 1.71 | 1.60 | 1.42 |

Table 6.8. Grooved shaft in **torsion** ($K_{ts}$):

| $D/d$ | $r/d$ = 0.02 | 0.04 | 0.08 | 0.10 | 0.16 | 0.20 | 0.30 |
|---|---|---|---|---|---|---|---|
| 1.01 | 1.50 | 1.03 (suspect) | 1.22 | 1.20 | 1.16 | 1.13 | 1.12 |
| 1.05 | 1.88 | 1.61 | 1.40 | 1.35 | 1.26 | 1.22 | 1.17 |
| 1.10 | 2.05 | 1.73 | 1.47 | 1.41 | 1.31 | 1.26 | 1.20 |
| 1.20 | 2.26 | 1.83 | 1.53 | 1.46 | 1.34 | 1.27 | 1.21 |
| 2.00 | 2.40 | 1.93 | 1.58 | 1.50 | 1.36 | 1.31 | .. |
| ∞ | 2.50 | 1.96 | 1.60 | 1.51 | 1.38 | 1.32 | 1.23 |

> [!warning] Suspect entry in Table 6.8
> The entry 1.03 at $D/d = 1.01$, $r/d = 0.04$ is printed that way in the book but breaks the trend of its row: $K_{ts}$ should fall steadily as $r/d$ grows, from 1.50 at 0.02 to 1.22 at 0.08. It is very likely a misprint.
>
> > [!success] Correct method
> > Do not use 1.03. Estimate the value from its neighbours: in the other rows the $r/d = 0.04$ entry sits about 0.4 of the way from the 0.08 value up to the 0.02 value, which here gives $1.22 + 0.43\,(1.50 - 1.22) \approx 1.34$. If the problem supplies $K_{ts}$, use that, and in either case state the value you used.

Reading the tables: $K_t$ **rises** as the fillet gets sharper (smaller $r/d$) and as the step gets larger (larger $D/d$). Grooves concentrate stress more than shoulders of the same proportions, and bending and tension are more severe than torsion.

> [!example] Example 6.3. Plate with a hole, and the effect of hole shape
> **Problem.** (a) A plate 80 mm wide and 12 mm thick has a central hole 20 mm in diameter and carries an axial load of 40 kN. Find the maximum stress. (b) A wide plate under a nominal stress of 50 MPa has a small elliptical hole with semi-axes 6 mm and 2 mm. Find the peak stress when the long axis is across the load, when it is along the load, and for a circular hole.
>
> **Given**
>
> - (a) $b = 80\ \text{mm}$, $t = 12\ \text{mm}$, $d = 20\ \text{mm}$, $P = 40\,000\ \text{N}$
> - (b) $\sigma = 50\ \text{MPa}$; semi-axes 6 mm and 2 mm
>
> **Solution**
> $$
> \begin{aligned}
> \text{(a)}\quad A_{\text{net}} &= (80-20)(12) = 720\ \text{mm}^2\\
> \sigma_{\text{nom}} &= \frac{40\,000}{720} = 55.6\ \text{MPa}\\
> \frac{d}{b} &= 0.25 \;\Rightarrow\; K_t = 2.43\\
> \sigma_{\max} &= 2.43(55.6) = 135\ \text{MPa}\\
> \text{(b)}\quad a = 6,\; b = 2:\quad K_t &= 1 + \frac{2(6)}{2} = 7, \qquad \sigma_{\max} = 350\ \text{MPa}\\
> a = 2,\; b = 6:\quad K_t &= 1 + \frac{2(2)}{6} = 1.67, \qquad \sigma_{\max} = 83\ \text{MPa}\\
> \text{circle}:\quad K_t &= 3, \qquad \sigma_{\max} = 150\ \text{MPa}
> \end{aligned}
> $$
>
> **Notes**
>
> - Table 6.1 is based on the **net** section. Using the gross area would understate the peak.
> - A crack is an ellipse with $a/b$ very large. That is why a fatigue crack, once started, concentrates stress at its tip and keeps growing.

> [!example] Example 6.4. Stepped shaft under tension, bending and torsion
> **Problem.** A stepped shaft has $D = 60$ mm, $d = 50$ mm and a fillet radius of 5 mm. Find the peak stress at the fillet for each of these loads acting alone: an axial load of 30 kN, a bending moment of 400 N·m, and a torque of 600 N·m.
>
> **Given**
>
> - $D/d = 1.20$, $r/d = 5/50 = 0.10$
> - $P = 30\,000\ \text{N}$, $M = 400\times10^3\ \text{N·mm}$, $T = 600\times10^3\ \text{N·mm}$
>
> **Solution**
> From Tables 6.3, 6.4 and 6.5 at $D/d = 1.20$ and $r/d = 0.10$: $K_t = 1.68$ (tension), $1.62$ (bending), $1.33$ (torsion).
> $$
> \begin{aligned}
> \text{axial:}\quad \sigma_{\text{nom}} &= \frac{30\,000}{\tfrac{\pi}{4}(50)^2} = 15.28\ \text{MPa}\\
> \sigma_{\max} &= 1.68(15.28) = 25.7\ \text{MPa}\\
> \text{bending:}\quad \sigma_{\text{nom}} &= \frac{32(400\times10^3)}{\pi(50)^3} = 32.59\ \text{MPa}\\
> \sigma_{\max} &= 1.62(32.59) = 52.8\ \text{MPa}\\
> \text{torsion:}\quad \tau_{\text{nom}} &= \frac{16(600\times10^3)}{\pi(50)^3} = 24.45\ \text{MPa}\\
> \tau_{\max} &= 1.33(24.45) = 32.5\ \text{MPa}
> \end{aligned}
> $$
>
> **Notes**
>
> - Nominal stresses are always computed on the **smaller** diameter $d$.
> - Pick the table that matches the type of load; the same geometry gives three different factors.

> [!example] Example 6.5. Notch factor, fatigue factor and notch sensitivity
> **Problem.** (a) A plate has a U-notch 4 mm deep with a 1 mm root radius. Find $K_t$. (b) Fatigue tests give an endurance limit of 300 MPa for plain specimens and 200 MPa for notched specimens whose $K_t$ is 1.8. Find $K_f$ and the notch sensitivity. (c) A fillet has $K_t = 1.62$ with $q = 0.9$, and in torsion $K_{ts} = 1.33$ with $q = 0.95$. Find $K_f$ and $K_{fs}$, and the endurance limit of the filleted part in bending if the plain value is 300 MPa.
>
> **Given**
>
> - (a) $a = 4\ \text{mm}$, $r = 1\ \text{mm}$
> - (b) 300 MPa plain, 200 MPa notched, $K_t = 1.8$
> - (c) $K_t = 1.62$, $q = 0.9$; $K_{ts} = 1.33$, $q = 0.95$
>
> **Solution**
> $$
> \begin{aligned}
> \text{(a)}\quad K_t &= 1 + 2\sqrt{\frac{4}{1}} = 5 \qquad \text{(the printed form } 1 + 2a/r \text{ would give 9)}\\
> \text{(b)}\quad K_f &= \frac{300}{200} = 1.5, \qquad q = \frac{K_f-1}{K_t-1} = \frac{0.5}{0.8} = 0.625\\
> \text{(c)}\quad K_f &= 1 + 0.9(1.62-1) = 1.558, \qquad K_{fs} = 1 + 0.95(1.33-1) = 1.31\\
> \sigma_{e,\text{fillet}} &= \frac{300}{1.558} = 193\ \text{MPa}
> \end{aligned}
> $$
>
> **Notes**
>
> - $q = 0$ means the notch has no fatigue effect ($K_f = 1$); $q = 1$ means the full theoretical effect ($K_f = K_t$).
> - Divide the endurance limit by $K_f$, or equivalently multiply the variable stress by $K_f$. Never do both.

> [!tip] Quick fact
> Elliptical hole in a wide plate: $K_t = 1 + 2a/b$, with $a$ the semi-axis across the load.
> Stress concentration cannot be removed, only reduced: gradual changes of section, fillets, no needless holes or notches.

### C5. Fatigue stress concentration factor and notch sensitivity

Under cyclic loading the effect of a notch is usually **less** than $K_t$ predicts. The effective factor is defined from tests:

$$
K_f = \frac{\text{endurance limit without stress concentration}}{\text{endurance limit with stress concentration}}
$$

**Notch sensitivity** $q$ is the degree to which the theoretical effect is actually reached. It depends on the stress gradient at the notch (and so on the notch radius) and on the grain size and hardness of the material.

$$
\begin{aligned}
q &= \frac{K_f-1}{K_t-1}\\
K_f &= 1 + q\,(K_t-1) && \text{(tension or bending)}\\
K_{fs} &= 1 + q\,(K_{ts}-1) && \text{(shear)}
\end{aligned}
$$

Fig. 6.14 gives $q$ against notch radius for two steels and an aluminium alloy (based on data with $h/r < 3$). In words: $q$ rises steeply with notch radius and levels off near 1. Quenched and tempered steel reaches values close to 1 at radii of about 1 mm; normalized or annealed steel rises more slowly (roughly 0.9 or more at 3 to 4 mm); wrought aluminium alloys are the least notch sensitive of the three. Harder, finer-grained materials are more notch sensitive.

*Status:* empirical; the curves do not apply to keyways.

> [!tip] Quick fact
> $K_f = 1 + q(K_t - 1)$, with $q$ the notch sensitivity.

### C6. Combined steady and variable stress by Gerber, Goodman and Soderberg

Fatigue test results plotted as variable stress against mean stress show that a **compressive** mean stress has little effect on failure, while a **tensile** mean stress lowers the variable stress a part can carry. Design therefore concentrates on a variable stress combined with a tensile mean stress. Three lines are used to bound the safe region on the $\sigma_m$ versus $\sigma_v$ diagram.

**Gerber parabola (1874)** passes through $\sigma_e$ on the $\sigma_v$ axis and $\sigma_u$ on the $\sigma_m$ axis. Test data for ductile materials lie close to it.

$$
\sigma_v = \sigma_e\left[\frac{1}{\text{F.S.}} - \left(\frac{\sigma_m}{\sigma_u}\right)^2\text{F.S.}\right] \quad\text{or}\quad \frac{1}{\text{F.S.}} = \left(\frac{\sigma_m}{\sigma_u}\right)^2\text{F.S.} + \frac{\sigma_v}{\sigma_e}
$$

With a fatigue stress concentration factor:

$$
\frac{1}{\text{F.S.}} = \left(\frac{\sigma_m}{\sigma_u}\right)^2\text{F.S.} + \frac{\sigma_v K_f}{\sigma_e}
$$

**Goodman line** joins $\sigma_e$ and $\sigma_u$ with a straight line. It is used when design is based on ultimate strength, for ductile or brittle materials. Applying the factor of safety to both intercepts gives a parallel safe-stress line; similar triangles then give

$$
\frac{\sigma_v}{\sigma_e/\text{F.S.}} = 1 - \frac{\sigma_m}{\sigma_u/\text{F.S.}} \quad\Longrightarrow\quad \frac{1}{\text{F.S.}} = \frac{\sigma_m}{\sigma_u} + \frac{\sigma_v}{\sigma_e}
$$

With separate factors of safety on the two strengths:

$$
\frac{\sigma_v}{\sigma_e/(\text{F.S.})_e} = 1 - \frac{\sigma_m}{\sigma_u/(\text{F.S.})_u}
$$

For ductile materials, stress concentration is ignored under the steady component, so $K_f$ multiplies only the variable stress. Including load, surface and size factors:

$$
\frac{1}{\text{F.S.}} = \frac{\sigma_m}{\sigma_u} + \frac{\sigma_v K_f}{\sigma_e} = \frac{\sigma_m}{\sigma_u} + \frac{\sigma_v K_f}{\sigma_{eb}K_{sur}K_{sz}} = \frac{\sigma_m}{\sigma_u} + \frac{\sigma_v K_f}{\sigma_e K_b K_{sur}K_{sz}}
$$

For **brittle** materials, $K_t$ is applied to the mean stress and $K_f$ to the variable stress:

$$
\frac{1}{\text{F.S.}} = \frac{\sigma_m K_t}{\sigma_u} + \frac{\sigma_v K_f}{\sigma_{eb}K_{sur}K_{sz}}
$$

For reversed **axial** load, replace $\sigma_{eb}$ by $\sigma_{ea}$ in both forms. For reversed **torsion or shear**:

$$
\frac{1}{\text{F.S.}} = \frac{\tau_m}{\tau_u} + \frac{\tau_v K_{fs}}{\tau_e K_{sur}K_{sz}} \;\;\text{(ductile)}, \qquad \frac{1}{\text{F.S.}} = \frac{\tau_m K_{ts}}{\tau_u} + \frac{\tau_v K_{fs}}{\tau_e K_{sur}K_{sz}} \;\;\text{(brittle)}
$$

with the chapter's suggestion $\tau_u = 0.8\,\sigma_u$ and $\tau_e = 0.8\,\sigma_e$ for this purpose.

**Soderberg line** joins $\sigma_e$ and the **yield** strength $\sigma_y$, and is used when design is based on yield. By the same construction:

$$
\frac{1}{\text{F.S.}} = \frac{\sigma_m}{\sigma_y} + \frac{\sigma_v}{\sigma_e}, \qquad \frac{1}{\text{F.S.}} = \frac{\sigma_m}{\sigma_y} + \frac{\sigma_v K_f}{\sigma_e}, \qquad \frac{1}{\text{F.S.}} = \frac{\sigma_m}{\sigma_y} + \frac{\sigma_v K_f}{\sigma_{eb}K_{sur}K_{sz}}
$$

It is used mainly for ductile materials. For reversed axial load use $\sigma_{ea}$; for reversed shear,

$$
\frac{1}{\text{F.S.}} = \frac{\tau_m}{\tau_y} + \frac{\tau_v K_{fs}}{\tau_e K_{sur}K_{sz}}, \qquad \tau_y = 0.5\,\sigma_y
$$

*Status:* all three lines are empirical failure criteria. Since $\sigma_y < \sigma_u$ and the Gerber curve bows outward, for the same data **Gerber is the least conservative, Soderberg the most, and Goodman lies between**.

> [!warning] Inconsistencies in the chapter's use of these equations
> - **$K_f$ placement.** Art. 6.20 applies $K_f$ to the variable stress, but Example 6.4 of the book multiplies the **mean** stress by $K_f$ (its 62.9 mm answer). Applying $K_f$ to the variable stress, as the article instructs, gives about 59.5 mm for that example.
> - **Shear endurance limit.** Art. 6.4 gives $\tau_e = 0.55\,\sigma_e$ for ductile materials, Art. 6.20 suggests $0.8\,\sigma_e$, and Art. 6.23 uses $0.5\,\sigma_e$. The worked examples mostly use $0.55\,\sigma_e$. Use whatever the problem states, and say which you assumed.
> - **Which answer to keep.** In its Examples 6.10 and 6.11 the book computes the allowable load by Goodman and by Soderberg and keeps the **larger** value. A design that must satisfy both criteria should keep the **smaller** one.
>
> > [!success] Correct method
> > - **$K_f$ placement.** For ductile materials multiply only the variable stress by $K_f$: $\dfrac{1}{\text{F.S.}} = \dfrac{\sigma_m}{\sigma_u} + \dfrac{\sigma_v K_f}{\sigma_{eb}K_{sur}K_{sz}}$ for Goodman, with $\sigma_y$ in place of $\sigma_u$ for Soderberg. For brittle materials, also multiply $\sigma_m$ by $K_t$.
> > - **Shear endurance limit.** Take $\tau_e$ from the problem. If it is not given, use $\tau_e = 0.55\,\sigma_e$ (Art. 6.4, the value most of the chapter's examples use) and state the assumption in your solution.
> > - **Which answer to keep.** When a design must satisfy two criteria, keep the more restrictive result: the **smaller** allowable load, or the **larger** required size.

> [!example] Example 6.6. Required ultimate strength by the three criteria
> **Problem.** A bending stress in a machine part fluctuates between +250 MPa and −100 MPa. The material has $\sigma_y = 0.6\,\sigma_u$ and $\sigma_e = 0.5\,\sigma_u$, and the factor of safety is 1.8. Find the minimum ultimate strength required by the Gerber, Goodman and Soderberg criteria.
>
> **Given**
>
> - $\sigma_{\max} = +250\ \text{MPa}$, $\sigma_{\min} = -100\ \text{MPa}$
> - $\sigma_y = 0.6\,\sigma_u$, $\sigma_e = 0.5\,\sigma_u$, F.S. $= 1.8$
>
> **Solution**
> $$
> \sigma_m = \frac{250-100}{2} = 75\ \text{MPa}, \qquad \sigma_v = \frac{250+100}{2} = 175\ \text{MPa}
> $$
> $$
> \begin{aligned}
> \text{Gerber:}\quad \frac{1}{1.8} &= 1.8\left(\frac{75}{\sigma_u}\right)^2 + \frac{175}{0.5\,\sigma_u} \;\Rightarrow\; \sigma_u^2 - 630\,\sigma_u - 18\,225 = 0\\
> \sigma_u &= \frac{630 + \sqrt{630^2 + 4(18\,225)}}{2} = \frac{630 + 685.4}{2} = 657.7\ \text{MPa}\\
> \text{Goodman:}\quad \frac{1}{1.8} &= \frac{75}{\sigma_u} + \frac{175}{0.5\,\sigma_u} = \frac{425}{\sigma_u} \;\Rightarrow\; \sigma_u = 765\ \text{MPa}\\
> \text{Soderberg:}\quad \frac{1}{1.8} &= \frac{75}{0.6\,\sigma_u} + \frac{175}{0.5\,\sigma_u} = \frac{475}{\sigma_u} \;\Rightarrow\; \sigma_u = 855\ \text{MPa}
> \end{aligned}
> $$
>
> **Notes**
>
> - The ordering 658 < 765 < 855 MPa confirms that Gerber is the least conservative and Soderberg the most.
> - In the Gerber quadratic, multiply through by $\sigma_u^2$ before solving and keep the positive root.

> [!example] Example 6.7. Goodman design with separate factors of safety
> **Problem.** A round bar carries an axial load fluctuating from 50 kN to 150 kN (tension). $\sigma_u = 700$ MPa and the corrected endurance limit is 330 MPa. Use factors of safety of 3 on ultimate strength and 3.5 on endurance, and a fatigue stress concentration factor of 1.5. Find the diameter by the Goodman criterion.
>
> **Given**
>
> - $W_{\max} = 150\ \text{kN}$, $W_{\min} = 50\ \text{kN}$
> - $\sigma_u = 700\ \text{MPa}$, $\sigma_e = 330\ \text{MPa}$, $(\text{F.S.})_u = 3$, $(\text{F.S.})_e = 3.5$, $K_f = 1.5$
>
> **Solution**
> $$
> W_m = 100\ \text{kN}, \qquad W_v = 50\ \text{kN}, \qquad \sigma_m = \frac{100\,000}{A}, \qquad \sigma_v = \frac{50\,000}{A}
> $$
> $$
> \begin{aligned}
> \frac{\sigma_v K_f}{\sigma_e/(\text{F.S.})_e} + \frac{\sigma_m}{\sigma_u/(\text{F.S.})_u} &= 1\\
> \frac{(50\,000)(1.5)}{94.29\,A} + \frac{100\,000}{233.3\,A} &= 1\\
> \frac{795.5 + 428.6}{A} &= 1 \;\Rightarrow\; A = 1224\ \text{mm}^2\\
> d &= \sqrt{\frac{4(1224)}{\pi}} = 39.5\ \text{mm, use } 40\ \text{mm}
> \end{aligned}
> $$
>
> **Notes**
>
> - $K_f$ goes on the variable stress for a ductile bar, as Art. 6.20 states.
> - The variable term dominates: fatigue, not the steady load, sizes this bar.

> [!example] Example 6.8. Soderberg design of a rod with load reversal
> **Problem.** A ductile steel rod carries an axial load varying from −40 kN (compression) to +120 kN (tension). $\sigma_y = 380$ MPa, the corrected endurance limit in reversed axial loading is 260 MPa, $K_f = 1.6$, and F.S. $= 2$. Find the diameter by Soderberg.
>
> **Given**
>
> - $W_{\max} = +120\ \text{kN}$, $W_{\min} = -40\ \text{kN}$
> - $\sigma_y = 380\ \text{MPa}$, $\sigma_{ea} = 260\ \text{MPa}$, $K_f = 1.6$, F.S. $= 2$
>
> **Solution**
> $$
> W_m = \frac{120 + (-40)}{2} = 40\ \text{kN}, \qquad W_v = \frac{120 - (-40)}{2} = 80\ \text{kN}
> $$
> $$
> \begin{aligned}
> \frac{1}{2} &= \frac{40\,000}{380\,A} + \frac{1.6(80\,000)}{260\,A} = \frac{105.3 + 492.3}{A}\\
> A &= 1195\ \text{mm}^2, \qquad d = 39.0\ \text{mm}, \text{ use } 40\ \text{mm}
> \end{aligned}
> $$
>
> **Notes**
>
> - Although the load reaches 120 kN, the mean load is only 40 kN; the 80 kN variable part governs.
> - Check with the Art. 6.23 form (see C8): at $d = 40$ mm, $\text{F.S.} = \sigma_y A/[W_m + (\sigma_y/\sigma_e)K_f W_v] = 2.10$.

> [!example] Example 6.9. Goodman design of a cast iron link
> **Problem.** A cast iron link of rectangular section, width twice the thickness, carries an axial tensile load varying from 5 kN to 25 kN. $\sigma_u = 250$ MPa; take $\sigma_e = 0.35\,\sigma_u$ and $K_a = 0.8$. The notch has $K_t = 1.5$ and $K_f = 1.3$; $K_{sur} = 0.8$, $K_{sz} = 0.85$, F.S. $= 3$. Find the section.
>
> **Given**
>
> - $W_m = 15\ \text{kN}$, $W_v = 10\ \text{kN}$; $A = 2t^2$
> - $\sigma_u = 250\ \text{MPa}$, $\sigma_{ea} = 0.35(250)(0.8) = 70\ \text{MPa}$
> - $K_t = 1.5$, $K_f = 1.3$, $K_{sur} = 0.8$, $K_{sz} = 0.85$, F.S. $= 3$
>
> **Solution**
> $$
> \begin{aligned}
> \frac{1}{3} &= \frac{\sigma_m K_t}{\sigma_u} + \frac{\sigma_v K_f}{\sigma_{ea}K_{sur}K_{sz}} = \frac{15\,000(1.5)}{250\,A} + \frac{10\,000(1.3)}{70(0.8)(0.85)\,A}\\
> \frac{1}{3} &= \frac{90 + 273.1}{A} \;\Rightarrow\; A = 1089\ \text{mm}^2\\
> t &= \sqrt{\frac{1089}{2}} = 23.3\ \text{mm}, \text{ use } t = 24\ \text{mm}, \; b = 48\ \text{mm}
> \end{aligned}
> $$
>
> **Notes**
>
> - Brittle material: the stress concentration acts on the **mean** stress too ($K_t$), because a brittle part cannot yield to relieve it.
> - With the chosen section the factor of safety is 3.17.

> [!example] Example 6.10. Factor of safety of a shaft under fluctuating torque
> **Problem.** A 40 mm shaft carries a torque varying from 300 N·m to 900 N·m. $\sigma_u = 600$ MPa and $\sigma_y = 420$ MPa. Take $\sigma_e = 0.5\,\sigma_u$, $\tau_e = 0.55\,\sigma_e$, $\tau_y = 0.5\,\sigma_y$, $K_{sur} = 0.85$, $K_{sz} = 0.85$ and $K_{fs} = 1.2$. Find the factor of safety by Soderberg.
>
> **Given**
>
> - $d = 40\ \text{mm}$, $T_{\max} = 900\ \text{N·m}$, $T_{\min} = 300\ \text{N·m}$
> - $\tau_e = 0.55(300) = 165\ \text{MPa}$, $\tau_y = 0.5(420) = 210\ \text{MPa}$
>
> **Solution**
> $$
> \begin{aligned}
> T_m &= 600\ \text{N·m}, \qquad T_v = 300\ \text{N·m}\\
> \tau_m &= \frac{16(600\times10^3)}{\pi(40)^3} = 47.75\ \text{MPa}, \qquad \tau_v = \frac{16(300\times10^3)}{\pi(40)^3} = 23.87\ \text{MPa}\\
> \frac{1}{\text{F.S.}} &= \frac{47.75}{210} + \frac{23.87(1.2)}{165(0.85)(0.85)} = 0.2274 + 0.2403 = 0.4677\\
> \text{F.S.} &= 2.14
> \end{aligned}
> $$
>
> **Notes**
>
> - A torque that never reverses still has a variable component; only its mean is non-zero.
> - Had the problem used $\tau_e = 0.8\,\sigma_e$, the factor of safety would rise. State the convention you use.

> [!example] Example 6.11. Largest fluctuating load on a simply supported bar
> **Problem.** A non-rotating 50 mm bar spans 600 mm between simple supports and carries a central load that fluctuates between $W$ and $3W$. $\sigma_u = 620$ MPa, $\sigma_y = 460$ MPa, $\sigma_e = 310$ MPa, $K_{sz} = 0.85$, $K_{sur} = 0.88$, $K_f = 1$ and F.S. $= 1.5$. Find the largest $W$ by Goodman and by Soderberg, and state the design value.
>
> **Given**
>
> - $d = 50\ \text{mm}$, $L = 600\ \text{mm}$, load from $W$ to $3W$
> - Strengths and factors as stated
>
> **Solution**
> $$
> \begin{aligned}
> M_{\max} &= \frac{3W(600)}{4} = 450\,W, \qquad M_{\min} = 150\,W\\
> M_m &= 300\,W, \qquad M_v = 150\,W\\
> Z &= \frac{\pi}{32}(50)^3 = 12\,272\ \text{mm}^3\\
> \sigma_m &= 0.02445\,W, \qquad \sigma_v = 0.01222\,W\\
> \text{Goodman:}\quad \frac{1}{1.5} &= W\left[\frac{0.02445}{620} + \frac{0.01222}{310(0.88)(0.85)}\right] = 9.214\times10^{-5}\,W\\
> W &= 7235\ \text{N}\\
> \text{Soderberg:}\quad \frac{1}{1.5} &= W\left[\frac{0.02445}{460} + \frac{0.01222}{231.9}\right] = 1.0586\times10^{-4}\,W\\
> W &= 6298\ \text{N}
> \end{aligned}
> $$
> A load that satisfies both criteria is $W = 6.3$ kN.
>
> **Notes**
>
> - This is the case flagged in the warning above: the book would report the larger (Goodman) value.
> - Mean and variable **moments** divided by the same $Z$ give the mean and variable stresses.

> [!tip] Quick fact
> For the same data Gerber is the least conservative and Soderberg (based on yield) the most. Goodman is based on ultimate strength.

### C7. Combined variable normal stress and variable shear stress

When a part carries both a variable normal stress and a variable shear stress, each is first converted into an **equivalent steady stress** using the Soderberg relation, and the two are then combined by a static theory of failure.

Multiplying the Soderberg equation for reversed bending through by $\sigma_y$:

$$
\frac{\sigma_y}{\text{F.S.}} = \sigma_m + \frac{\sigma_v\,\sigma_y\,K_{fb}}{\sigma_{eb}K_{sur}K_{sz}}
$$

The right-hand side is the **equivalent normal stress**. For bending and for axial loading respectively:

$$
\sigma_{neb} = \sigma_m + \frac{\sigma_v\,\sigma_y\,K_{fb}}{\sigma_{eb}K_{sur}K_{sz}}, \qquad \sigma_{nea} = \sigma_m + \frac{\sigma_v\,\sigma_y\,K_{fa}}{\sigma_{ea}K_{sur}K_{sz}}
$$

$$
\sigma_{ne} = \sigma_{neb} + \sigma_{nea} \qquad \left(= \frac{\sigma_y}{\text{F.S.}} \text{ when there is no shear}\right)
$$

In the same way, the **equivalent shear stress** is

$$
\tau_{es} = \tau_m + \frac{\tau_v\,\tau_y\,K_{fs}}{\tau_e K_{sur}K_{sz}}
$$

For **ductile** materials, the maximum shear stress theory gives

$$
\tau_{es(\max)} = \frac{1}{2}\sqrt{\sigma_{ne}^2 + 4\tau_{es}^2} = \frac{\tau_y}{\text{F.S.}}
$$

For **brittle** materials, the maximum normal stress theory gives

$$
\sigma_{ne(\max)} = \frac{\sigma_{ne}}{2} + \frac{1}{2}\sqrt{\sigma_{ne}^2 + 4\tau_{es}^2} = \frac{\sigma_y}{\text{F.S.}}
$$

> [!example] Example 6.12. Shaft with fluctuating bending, axial load and torque
> **Problem.** A steel shaft carries a bending moment varying from −200 N·m to +500 N·m, an axial load varying from −2 kN to +6 kN, and a torque varying from 100 N·m to 300 N·m, all in phase at the critical section. $\sigma_u = 600$ MPa and $\sigma_y = 450$ MPa; take $\sigma_e = 0.5\,\sigma_u$, $K_a = 0.7$, $\tau_e = 0.55\,\sigma_e$, $\tau_y = 0.5\,\sigma_y$, $K_{fb} = 1.5$, $K_{fa} = 1.6$, $K_{fs} = 1.25$, $K_{sur} = K_{sz} = 0.85$ and F.S. $= 1.8$. Find the diameter by the maximum shear stress theory.
>
> **Given**
>
> - $M_m = 150$, $M_v = 350$ (N·m); $F_m = 2$, $F_v = 4$ (kN); $T_m = 200$, $T_v = 100$ (N·m)
> - $\sigma_{eb} = 300$, $\sigma_{ea} = 210$, $\tau_e = 165$, $\tau_y = 225$ (MPa)
>
> **Solution**
> Bending, with $\sigma = 32M/(\pi d^3)$ and the factor $\dfrac{\sigma_y K_{fb}}{\sigma_{eb}K_{sur}K_{sz}} = \dfrac{450(1.5)}{300(0.7225)} = 3.114$:
> $$
> \sigma_{neb} = \frac{1.528\times10^6}{d^3} + 3.114\times\frac{3.565\times10^6}{d^3} = \frac{1.263\times10^7}{d^3}
> $$
> Axial, with $\sigma = 4F/(\pi d^2)$ and the factor $\dfrac{450(1.6)}{210(0.7225)} = 4.745$:
> $$
> \sigma_{nea} = \frac{2546}{d^2} + 4.745\times\frac{5093}{d^2} = \frac{26\,715}{d^2}
> $$
> Torsion, with $\tau = 16T/(\pi d^3)$ and the factor $\dfrac{225(1.25)}{165(0.7225)} = 2.359$:
> $$
> \tau_{es} = \frac{1.019\times10^6}{d^3} + 2.359\times\frac{0.509\times10^6}{d^3} = \frac{2.220\times10^6}{d^3}
> $$
> Maximum shear stress condition:
> $$
> \frac{1}{2}\sqrt{\left(\frac{1.263\times10^7}{d^3} + \frac{26\,715}{d^2}\right)^2 + 4\left(\frac{2.220\times10^6}{d^3}\right)^2} = \frac{225}{1.8} = 125\ \text{MPa}
> $$
> Without the axial term this gives $d = 37.7$ mm; by trial with it, $d = 38.6$ mm. Use $d = 40$ mm. Check at 40 mm: $\sigma_{ne} = 197.3 + 16.7 = 214.0$ MPa, $\tau_{es} = 34.7$ MPa, $\tau_{es(\max)} = 112.5$ MPa, so F.S. $= 225/112.5 = 2.0$.
>
> **Notes**
>
> - Solve first without the smaller term to get a starting diameter, then iterate. The book uses the same trial approach.
> - The axial and bending equivalent stresses add because they act on the same fibre in phase.

### C8. Application of Soderberg's equation

The Soderberg equation can be rearranged to give the factor of safety directly:

$$
\frac{1}{\text{F.S.}} = \frac{\sigma_m\,\sigma_e + \sigma_v\,\sigma_y\,K_f}{\sigma_y\,\sigma_e} \quad\Longrightarrow\quad \text{F.S.} = \frac{\sigma_y}{\sigma_m + \left(\dfrac{\sigma_y}{\sigma_e}\right)K_f\,\sigma_v}
$$

so the **equivalent working stress** is $\sigma_m + (\sigma_y/\sigma_e)\,K_f\,\sigma_v$. Applied to the basic loadings:

**Axial loading** ($\sigma_m = W_m/A$, $\sigma_v = W_v/A$):

$$
\text{F.S.} = \frac{\sigma_y\,A}{W_m + \left(\dfrac{\sigma_y}{\sigma_e}\right)K_f\,W_v}
$$

**Simple bending** of a circular shaft ($\sigma = 32M/(\pi d^3)$):

$$
\text{F.S.} = \frac{\sigma_y}{\dfrac{32}{\pi d^3}\left[M_m + \left(\dfrac{\sigma_y}{\sigma_e}\right)K_f\,M_v\right]}
$$

**Simple torsion** of a circular shaft ($\tau = 16T/(\pi d^3)$):

$$
\text{F.S.} = \frac{\tau_y}{\dfrac{16}{\pi d^3}\left[T_m + \left(\dfrac{\tau_y}{\tau_e}\right)K_{fs}\,T_v\right]}
$$

with $\tau_y = 0.5\,\sigma_y$ and, in this article, $\tau_e = 0.5\,\sigma_e$ for ductile shafts.

**Combined bending and torsion** of a circular shaft, by the maximum shear stress theory:

$$
\frac{\tau_y}{\text{F.S.}} = \frac{16}{\pi d^3}\sqrt{\left[M_m + \left(\frac{\sigma_y}{\sigma_e}\right)K_f M_v\right]^2 + \left[T_m + \left(\frac{\tau_y}{\tau_e}\right)K_{fs} T_v\right]^2}
$$

Most rotating shafts carry a steady torque and a bending load fixed in direction, so each surface fibre sees a completely reversed bending stress: $M_m = 0$, $M_v = M$, $T_m = T$, $T_v = 0$. Then

$$
\frac{\tau_y}{\text{F.S.}} = \frac{16}{\pi d^3}\sqrt{\left[\left(\frac{\sigma_y}{\sigma_e}\right)K_f\,M\right]^2 + T^2}
$$

For a **hollow** shaft, multiply the left-hand side of these equations by $(1-k^4)$ and use $d_o$ for $d$.

**Choosing the critical section.** A shaft may have several stress raisers, such as a keyway and a shoulder fillet. When the notch sensitivity cannot be found (the curves of Fig. 6.14 do not apply to keyways), the chapter compares the products $K_t \times M$ at the candidate sections and designs at the larger one, taking $K_t$ for a keyway as about 1.6 in bending and 1.3 in torsion *(rule values used in its examples)*.

> [!example] Example 6.13. Rotating shaft with steady torque and fixed bending load
> **Problem.** A rotating steel shaft carries a bending moment of 600 N·m fixed in direction and a steady torque of 900 N·m. $\sigma_y = 400$ MPa, the corrected endurance limit is 280 MPa, $K_f = 1.6$ at a keyway, and F.S. $= 2$. Find the solid shaft diameter, and the outside diameter of a hollow shaft with $k = 0.6$.
>
> **Given**
>
> - $M = 600\ \text{N·m}$ (completely reversed on each fibre), $T = 900\ \text{N·m}$ (steady)
> - $\sigma_y = 400\ \text{MPa}$, $\sigma_e = 280\ \text{MPa}$, $K_f = 1.6$, F.S. $= 2$, $\tau_y = 0.5\,\sigma_y = 200\ \text{MPa}$
>
> **Solution**
> $$
> \begin{aligned}
> \left(\frac{\sigma_y}{\sigma_e}\right)K_f M &= \frac{400}{280}(1.6)(600) = 1371\ \text{N·m}\\
> \sqrt{1371^2 + 900^2} &= 1640\ \text{N·m}\\
> \frac{200}{2} &= \frac{16(1640\times10^3)}{\pi d^3} \;\Rightarrow\; d^3 = 83\,540\\
> d &= 43.7\ \text{mm, use } 45\ \text{mm}\\
> \text{hollow:}\quad d_o^3 &= \frac{83\,540}{1-0.6^4} = \frac{83\,540}{0.8704} = 95\,980\\
> d_o &= 45.8\ \text{mm, use } 50\ \text{mm}
> \end{aligned}
> $$
>
> **Notes**
>
> - Only the bending moment is amplified by $(\sigma_y/\sigma_e)K_f$, because only bending is reversed. The steady torque enters at face value.
> - With $d = 45$ mm the factor of safety is 2.18.

### C9. Designing against fatigue in practice

> [!example] Example 6.14. Reducing stress concentration at a bearing shoulder
> **Problem.** A rotating shaft steps from 60 mm to 50 mm at a shoulder that locates a ball bearing. The bearing's corner radius is 1 mm, so the shaft fillet cannot exceed about 1 mm, and the shaft keeps failing by fatigue at the shoulder. Suggest remedies and explain each.
>
> **Given**
>
> - $D/d = 1.2$; fillet limited to $r \approx 1\ \text{mm}$, so $r/d \approx 0.02$
> - Rotating bending (completely reversed)
>
> **Solution**
>
> 1. From Table 6.4, $r/d = 0.02$ at $D/d = 1.2$ gives $K_t = 2.52$, against 1.62 at $r/d = 0.10$. The small fillet is the cause.
> 2. Cut an **undercut (relief groove)** into the shoulder face so that a larger radius can be used while the bearing still seats on a flat face.
> 3. Alternatively, cut a **stress-relieving notch** in the larger diameter just behind the shoulder, which lets the stress flow lines turn more gradually.
> 4. Use a separate **spacer ring** with a large-radius bore chamfer, so the shaft fillet can be made large.
> 5. **Polish** the fillet and **shot peen** or **roll** it to introduce residual compressive stress.
> 6. Keep the keyway and any press fit away from the shoulder so that stress raisers do not overlap.
>
> **Notes**
>
> - Each remedy works either by lowering $K_t$ (geometry) or by raising the effective endurance limit (surface and residual stress).
> - Stress raisers that overlap multiply their effects. Separate them along the shaft.

---

## Part D. Keys and couplings, Chapter 13

*Block 4, about 65 minutes.*

A **key** is a piece of mild steel inserted between a shaft and the hub or boss of a pulley, gear or coupling to prevent relative rotation. It is always placed parallel to the shaft axis, is treated as a temporary fastening, and carries considerable shearing and crushing stress. The **keyway** is the slot cut in the shaft and hub to receive it. Many references, including the keys and couplings report, name the two slots separately: the **keyseat** is the groove in the shaft and the **keyway** the groove in the hub. Khurmi says keyway for both, and some standards say keyseat for either, so go by the definition an exam item gives. A **coupling** joins two shafts end to end. Most of the design work in this chapter is checking every element of the torque path in shear or crushing.

### D1. Types of keys and their proportions

**Sunk keys** sit half in the shaft keyway and half in the hub keyway.

1. **Rectangular sunk key.** Width $w = d/4$, thickness $t = 2w/3 = d/6$, with a taper of 1 in 100 on the top face only.
2. **Square sunk key.** $w = t = d/4$.
3. **Parallel sunk key.** Rectangular or square with no taper; used where the hub must **slide** along the shaft.
4. **Gib-head key.** A rectangular sunk key with a head for easy removal; $w = d/4$, thickness at the large end $t = 2w/3 = d/6$.
5. **Feather key.** A parallel key fixed to one member (screwed to the shaft, or with double gib heads) that transmits torque while allowing axial movement. Its proportions are those of the rectangular sunk key.
6. **Woodruff key.** A segment of a disc sitting in a curved recess milled in the shaft, used widely in machine tools and automobiles. It adjusts itself to any taper in the hub, suits tapered shaft ends, and its depth prevents it from rolling over. Against it: the deep seat weakens the shaft, and it cannot be used as a feather.

![[14.4-04-square-and-rectangular-sunk-key.png|380]]
*Square sunk key (width equal to thickness) and rectangular sunk key (wider than it is thick): half in the shaft, half in the hub. Mallare L04, slide 9.*

![[14.4-05-taper-sunk-key.png|480]]
*Taper sunk key: width w, thickness t, top tapered 1 in 100. Mallare L04, slide 9.*

![[14.4-06-gib-head-key.png|440]]
*Gib-head key: taper 1:100 on top, head at 38° for the drift used to withdraw it. Mallare L04, slide 10.*

![[14.4-07-woodruff-key.png|440]]
*Woodruff key: a semicircular disc sitting in a semicircular seat in the shaft, so it can tilt to suit a tapered hub. Mallare L04, slide 11.*

![[14.4-09-feather-keys.png|480]]
*Feather keys: parallel keys fixed to the shaft (a) or to the hub (b), so the hub can slide along the shaft. Mallare L04, slide 12.*

$$
\text{rectangular sunk key: } w = \frac{d}{4}, \quad t = \frac{2w}{3} = \frac{d}{6}; \qquad \text{square key: } w = t = \frac{d}{4}
$$

*Status:* rule-of-thumb proportions. Standard sizes (Table 13.1) are used in practice.

**Saddle keys** fit a keyway in the hub only. A **flat saddle key** sits on a flat on the shaft and can slip round under load, so it is used for light loads. A **hollow saddle key** is curved to fit the shaft and holds by friction; it suits light loads and temporary fastening, such as setting eccentrics and cams.

![[14.4-08-saddle-and-tangent-keys.png|480]]
*Flat and hollow saddle keys (keyway in the hub only), and tangent keys. Mallare L04, slide 12.*

> [!warning] Error in the chapter's answer key, objective question 4
> The question asks for the key made from a cylindrical disc with a segmental cross-section. The key gives (d), flat saddle key.
>
> > [!success] Correct answer
> > (c), Woodruff key. The disc-segment shape is what defines a Woodruff key. A flat saddle key is a plain rectangular key resting on a flat on the shaft, with a keyway in the hub only.

**Tangent keys** are fitted in pairs at right angles; each resists torque in one direction only. They are used on large, heavy-duty shafts.

**Round keys** are circular pins fitted in holes drilled partly in the shaft and partly in the hub. The holes can be drilled and reamed after assembly. They suit low-power drives; a tapered pin held by friction in a reamed taper hole is a variant.

**Other keys named in the keys and couplings report.** A **pin key** is a straight or tapered pin, usually a tight (drive) fit; it can transmit power, and it can be sized to act as a **shear pin** that fails first and protects the drive from overload. A **roll pin** is a split, hollow spring-steel pin that grips its drilled hole by its own spring force. **Kennedy keys** are a pair of square, tapered keys fitted 90° apart, used for heavy duty; they also help to center the hub. A common rule *(rule)*: where a single key would have to be longer than about twice the shaft diameter, use two keys 180° apart or a pair of Kennedy keys.

> [!warning] Kennedy keys in the keys and couplings report
> The report says a Kennedy key "usually uses two keys" placed "approximately 180° apart". Two keys at 180° are the ordinary remedy for a key that would be too long; Kennedy keys are a different arrangement.
>
> > [!success] Correct description
> > Kennedy keys are two **square, tapered** keys fitted **90°** apart (compare the tangent keys above, also used in pairs at right angles). Two plain keys at **180°** are used when one key would need to be longer than about $2D$.

**Splines** are keys made integral with the shaft, fitting keyways broached in the hub, usually 4, 6, 10 or 16 in number. A splined shaft is stronger than a shaft with a single keyway, and gives axial movement with a positive drive, as in automobile and sliding-gear transmissions.

**Table 13.1. Standard parallel, tapered and gib-head keys** (IS 2292 and 2293)

| Shaft diameter up to, mm | Width × thickness, mm | Shaft diameter up to, mm | Width × thickness, mm |
|---|---|---|---|
| 6 | 2 × 2 | 85 | 25 × 14 |
| 8 | 3 × 3 | 95 | 28 × 16 |
| 10 | 4 × 4 | 110 | 32 × 18 |
| 12 | 5 × 5 | 130 | 36 × 20 |
| 17 | 6 × 6 | 150 | 40 × 22 |
| 22 | 8 × 7 | 170 | 45 × 25 |
| 30 | 10 × 8 | 200 | 50 × 28 |
| 38 | 12 × 8 | 230 | 56 × 32 |
| 44 | 14 × 9 | 260 | 63 × 32 |
| 50 | 16 × 10 | 290 | 70 × 36 |
| 58 | 18 × 11 | 330 | 80 × 40 |
| 65 | 20 × 12 | 380 | 90 × 45 |
| 75 | 22 × 14 | 440 | 100 × 50 |

> [!example] Example 13.1. Choosing a key
> **Problem.** Choose a key for each case and give its size where asked. (a) A gear must slide along its shaft while driving. (b) A pulley goes on the tapered end of a lathe spindle. (c) A large flywheel shaft carries heavy torque that reverses. (d) An eccentric must be set temporarily on a shaft without cutting a shaft keyway. (e) Sliding change gears in a gearbox transmit large torque. (f) Size a rectangular sunk key for a 60 mm shaft by the proportions and from Table 13.1.
>
> **Given**
>
> - Duty descriptions (a) to (e); $d = 60\ \text{mm}$ for (f)
>
> **Solution**
>
> 1. (a) **Feather key** (a parallel key fixed to one member) allows axial sliding while driving.
> 2. (b) **Woodruff key**, which accommodates the taper of the hub.
> 3. (c) **Tangent keys** in a pair at 90°, one for each direction of torque.
> 4. (d) **Hollow saddle key**, which grips by friction and needs a keyway in the hub only.
> 5. (e) **Splined shaft**, stronger than a single keyway and giving axial movement.
> 6. (f) Proportions: $w = 60/4 = 15$ mm, $t = 60/6 = 10$ mm. Table 13.1: 60 mm lies above 58 and up to 65 mm, so $20 \times 12$ mm.
>
> **Notes**
>
> - The standard key is larger than the thumb-rule key here. In design problems, use the table when it is given.
> - The taper of 1 in 100 on a rectangular sunk key is on the **top** face only.

> [!tip] Quick fact
> Rectangular sunk key: $w = d/4$, $t = 2w/3 = d/6$, taper 1 in 100 on the top face only. Square sunk key: $w = t = d/4$.

### D2. Forces on a sunk key and its strength

Two kinds of force act on a key: forces $F_1$ from the tight fit of the key in its seat, which cause compressive stresses of uncertain size, and forces $F$ from the transmitted torque, which cause shearing and crushing. The torque forces are concentrated near the input end because the shaft twists inside the hub. In design, the fitting forces are **neglected** and the torque forces are taken as **uniform** along the key.

![[14.4-12-key-shear-and-crushing-areas.png|450]]
*Shearing area w × L and crushing area (h/2) × L of a key, with the two stress formulas; the slide writes the crushing stress as S_s, where it means the crushing stress. Mallare L04, slide 16.*

With key length $l$, width $w$, thickness $t$, shaft diameter $d$, and allowable shear and crushing stresses $\tau$ and $\sigma_c$ for the key:

**Shearing** across the width (area $l\,w$), with the force acting at radius $d/2$:

$$
F = l\,w\,\tau, \qquad T = F\,\frac{d}{2} = l\,w\,\tau\,\frac{d}{2}
$$

**Crushing** on the half-depth in the shaft or hub (area $l\,t/2$):

$$
F = l\,\frac{t}{2}\,\sigma_c, \qquad T = l\,\frac{t}{2}\,\sigma_c\,\frac{d}{2}
$$

The key is **equally strong** in shearing and crushing when

$$
l\,w\,\tau\,\frac{d}{2} = l\,\frac{t}{2}\,\sigma_c\,\frac{d}{2} \quad\Longrightarrow\quad \frac{w}{t} = \frac{\sigma_c}{2\tau}
$$

For usual key steels the allowable crushing stress is at least twice the shear stress, so $w = t$: a **square key** is equally strong in shearing and crushing.

**Key length for the full strength of the shaft.** Equate the shearing strength of the key to the torsional strength of the shaft (shaft shear stress $\tau_1$):

$$
l\,w\,\tau\,\frac{d}{2} = \frac{\pi}{16}\,\tau_1\,d^3 \quad\Longrightarrow\quad l = \frac{\pi d^2}{8w}\cdot\frac{\tau_1}{\tau} = \frac{\pi d}{2}\cdot\frac{\tau_1}{\tau} = 1.571\,d\,\frac{\tau_1}{\tau} \quad \left(w = \frac{d}{4}\right)
$$

When the key and shaft are of the same material, $l = 1.571\,d$.

Board solutions often take the key width from the computed, unrounded shaft diameter, as the report's second key problem does ($D = 55.27$ mm, $b = D/4$). In design, round the shaft up to a standard size first and take the key from Table 13.1.

**The same equations in the report's notation.** The keys and couplings report, like Faires, writes $b$ for the key width, $t$ for its thickness, $L$ for its length, $D$ for the shaft diameter, and $S_s$, $S_c$ for the allowable shear and compressive stresses. With the force on the key $F = 2T/D$:

$$
\begin{aligned}
S_s &= \frac{F}{b\,L} \;\Rightarrow\; T = \frac{S_s\,b\,L\,D}{2} && \text{(shear)}\\
S_c &= \frac{F}{(t/2)\,L} \;\Rightarrow\; T = \frac{S_c\,t\,L\,D}{4} && \text{(crushing)}
\end{aligned}
$$

These are the results above in other symbols. Size a key by both and adopt the **larger** length; rate an existing key by both and adopt the **smaller** torque.

**Design factor** *(rule values, as given in the report)*. The allowable stresses are the yield strengths of the key material divided by a design factor $N$: about 1.5 for a smooth load, 2 to 2.25 for minor shock, and up to 4.5 for severe shock.

> [!warning] Wording in the keys and couplings report, key design sample problem 1
> The problem gives "permissible stresses ... 60 MPa for shear and 90 MPa for tension". A key under torque is not in tension; the solution uses the 90 MPa, correctly, as the **compressive (crushing)** stress. It then lists two lengths, 43.31 mm and 40.44 mm, without saying which one to use.
>
> > [!success] Correct method
> > Read the 90 MPa as the allowable crushing stress. Size the key for shear and for crushing and adopt the **larger** length, here $L = 43.3$ mm (shear governs), rounded up to a practical length. Check the data too: the stated thickness (15.85 mm) exceeds the width (11.1 mm), which is unusual for a flat key.

**Splines** *(from the keys and couplings report)*. A splined joint acts as $n$ short keys machined on the shaft. With major diameter $D$, minor diameter $d$ and engaged length $L$, the teeth bear on their radial height $h$ at the mean diameter $D_m$:

$$
h = \frac{D-d}{2}, \qquad D_m = \frac{D+d}{2}, \qquad F = \frac{2T}{D_m}, \qquad S_c = \frac{F}{h\,L\,n}
$$

so the torque capacity is $T = S_c\,h\,L\,n\,D_m/2$.

> [!warning] Symbol description in the keys and couplings report, splines
> The report's legend calls $t$ the "thickness of spline tooth", but its figure and its formula $t = (D-d)/2$ define the radial **height** of the tooth.
>
> > [!success] Correct formula
> > The bearing area of $n$ splines over the length $L$ is $h\,L\,n$, with the tooth height $h = (D-d)/2$, and the force acts at the mean radius $D_m/2$. The tooth width does not enter this crushing check.

> [!example] Example 13.2. Length of a standard key
> **Problem.** A 70 mm shaft transmits 45 kW at 500 rpm through a standard key. The key material has allowable stresses of 50 MPa in shear and 100 MPa in crushing. Find the key length.
>
> **Given**
>
> - $d = 70\ \text{mm}$, $P = 45\times10^3\ \text{W}$, $N = 500\ \text{rpm}$
> - Table 13.1 for 70 mm: $w = 22\ \text{mm}$, $t = 14\ \text{mm}$
> - $\tau = 50\ \text{MPa}$, $\sigma_c = 100\ \text{MPa}$
>
> **Solution**
> $$
> \begin{aligned}
> T &= \frac{60P}{2\pi N} = \frac{60(45\times10^3)}{2\pi(500)} = 859.4\ \text{N·m} = 859\,400\ \text{N·mm}\\
> \text{shear:}\quad l &= \frac{2T}{w\,\tau\,d} = \frac{2(859\,400)}{22(50)(70)} = 22.3\ \text{mm}\\
> \text{crushing:}\quad l &= \frac{4T}{t\,\sigma_c\,d} = \frac{4(859\,400)}{14(100)(70)} = 35.1\ \text{mm}
> \end{aligned}
> $$
> Crushing governs; take $l = 40$ mm. Check: $\tau = 27.9$ MPa and $\sigma_c = 87.7$ MPa.
>
> **Notes**
>
> - Since $\sigma_c = 2\tau$, a square key would be equally strong in both modes. The standard key is thinner than square, so crushing governs.
> - In practice the key is usually made as long as the hub, which is well above this minimum.

> [!example] Example 13.3. Key to match the full torque of the shaft
> **Problem.** A 50 mm shaft of steel with yield strength 380 MPa carries a 16 mm by 10 mm parallel key of steel with yield strength 320 MPa. Using the maximum shear stress theory and a factor of safety of 2.5, find the key length needed for the shaft to transmit its full permissible torque.
>
> **Given**
>
> - $d = 50\ \text{mm}$, $\sigma_{yt,\text{shaft}} = 380\ \text{MPa}$, $\sigma_{yt,\text{key}} = 320\ \text{MPa}$, F.S. $= 2.5$
> - $w = 16\ \text{mm}$, $t = 10\ \text{mm}$
>
> **Solution**
> $$
> \begin{aligned}
> \tau_{\text{shaft}} &= \frac{380}{2(2.5)} = 76\ \text{MPa}, \qquad \tau_{\text{key}} = \frac{320}{2(2.5)} = 64\ \text{MPa}\\
> \sigma_{c,\text{key}} &= \frac{320}{2.5} = 128\ \text{MPa}\\
> T &= \frac{\pi}{16}(76)(50)^3 = 1.865\times10^6\ \text{N·mm}\\
> \text{shear:}\quad l &= \frac{2T}{w\,\tau_k\,d} = \frac{2(1.865\times10^6)}{16(64)(50)} = 72.9\ \text{mm}\\
> \text{crushing:}\quad l &= \frac{4T}{t\,\sigma_{ck}\,d} = \frac{4(1.865\times10^6)}{10(128)(50)} = 116.6\ \text{mm}
> \end{aligned}
> $$
> Take $l = 120$ mm.
>
> **Notes**
>
> - The allowable crushing stress is taken as $\sigma_{yt}/\text{F.S.}$ (compressive yield), not twice the shear value.
> - For a key of the thumb-rule width $d/4$ in the same material as the shaft, the shear criterion alone gives $l = 1.571d = 78.6$ mm for this shaft.

> [!example] Example 13.4. Safe torque of a key with a design factor
> **Problem.** A sprocket is keyed to a 45 mm shaft with a 14 mm × 9 mm key that runs the full 70 mm length of the hub. The key steel has a yield strength of 350 MPa in compression and 200 MPa in shear. Find the safe torque for a smooth load ($N = 1.5$) and for severe shock ($N = 4.5$).
>
> **Given**
>
> - $D = 45\ \text{mm}$, $b = 14\ \text{mm}$, $t = 9\ \text{mm}$, $L = 70\ \text{mm}$
> - $S_{yc} = 350\ \text{MPa}$, $S_{ys} = 200\ \text{MPa}$; $N = 1.5$ and $4.5$
>
> **Solution**
> Smooth load, $S_s = 200/1.5 = 133.3$ MPa and $S_c = 350/1.5 = 233.3$ MPa:
> $$
> \begin{aligned}
> \text{shear:}\quad T &= \frac{S_s\,b\,L\,D}{2} = \frac{133.3(14)(70)(45)}{2} = 2.940\times10^6\ \text{N·mm}\\
> \text{crushing:}\quad T &= \frac{S_c\,t\,L\,D}{4} = \frac{233.3(9)(70)(45)}{4} = 1.654\times10^6\ \text{N·mm}
> \end{aligned}
> $$
> The safe torque is the smaller, **1.654 kN·m** (crushing governs). Severe shock divides both stresses by 4.5 instead of 1.5, so every capacity falls to one third: **0.551 kN·m**.
>
> **Notes**
>
> - Crushing governs because $b/t = 1.56$ exceeds $S_c/(2S_s) = 0.875$, the equal-strength ratio of D2.
> - The design factor changes the answer threefold, so state which loading you assumed.

> [!example] Example 13.5. Torque capacity of a splined joint
> **Problem.** A six-spline shaft has a major diameter of 50 mm and a minor diameter of 44 mm, and the hub engages the splines over 60 mm. The allowable compressive stress on the spline sides is 25 MPa. Find the torque capacity, and compare it with the torsional strength of the shaft at its minor diameter for an allowable shear stress of 40 MPa.
>
> **Given**
>
> - $n = 6$, $D = 50\ \text{mm}$, $d = 44\ \text{mm}$, $L = 60\ \text{mm}$
> - $S_c = 25\ \text{MPa}$; shaft $\tau = 40\ \text{MPa}$
>
> **Solution**
> $$
> \begin{aligned}
> h &= \frac{50-44}{2} = 3\ \text{mm}, \qquad D_m = \frac{50+44}{2} = 47\ \text{mm}\\
> F &= S_c\,h\,L\,n = 25(3)(60)(6) = 27\,000\ \text{N}\\
> T &= F\,\frac{D_m}{2} = 27\,000(23.5) = 634\,500\ \text{N·mm}\\
> T_{\text{shaft}} &= \frac{\pi}{16}(40)(44)^3 = 6.690\times10^5\ \text{N·mm}
> \end{aligned}
> $$
> The splines limit the joint to **0.635 kN·m**, slightly below the shaft's 0.669 kN·m. To match the shaft, the engaged length must be $60(6.690/6.345) = 63.3$ mm, say 64 mm.
>
> **Notes**
>
> - The splines are checked at the mean diameter, the shaft at the minor diameter, where its section is smallest.
> - Doubling the number of splines doubles the bearing area; so does doubling the engaged length.

> [!tip] Quick fact
> Shearing area $l\,w$, crushing area $l\,t/2$, both with the force at radius $d/2$. A key with $w = d/4$ has the full strength of the shaft when $l = 1.571\,d\,\tau_1/\tau$.

### D3. Effect of keyways

A keyway weakens a shaft in two ways: it removes material and it concentrates stress at its corners. H. F. Moore's experimental relation gives the **shaft strength factor** $e$, the ratio of the strength with the keyway to the strength without it:

![[14.4-14-keyway-in-shaft-proportions.png|300]]
*Keyway in a shaft of diameter D: width b ≈ D/4, depth h ≈ D/8. Mallare L04, slide 18.*

$$
e = 1 - 0.2\left(\frac{w}{d}\right) - 1.1\left(\frac{h}{d}\right), \qquad h = \frac{t}{2}
$$

where $w$ is the keyway width and $h$ its depth. It is common to assume that a keyed shaft has **75 %** of the strength of a plain shaft, which is somewhat higher than this relation gives.

Sharp corners at the bottom of a keyway start fatigue cracks; rounded (filleted) corners reduce the stress concentration (see C4).

For a long keyway with a sliding key, the angle of twist increases by the factor

$$
k_\theta = 1 + 0.4\left(\frac{w}{d}\right) + 0.7\left(\frac{h}{d}\right)
$$

*Status:* empirical (Moore).

> [!example] Example 13.6. Strength and stiffness lost to a keyway
> **Problem.** A 50 mm shaft has a keyway for a 16 mm by 10 mm key. Find the shaft strength factor and the torque it can carry at a shear stress of 60 MPa, compared with the 75 % rule. Find also the increase in twist if the keyway is long and the key slides.
>
> **Given**
>
> - $d = 50\ \text{mm}$, $w = 16\ \text{mm}$, $h = t/2 = 5\ \text{mm}$, $\tau = 60\ \text{MPa}$
>
> **Solution**
> $$
> \begin{aligned}
> e &= 1 - 0.2\left(\frac{16}{50}\right) - 1.1\left(\frac{5}{50}\right) = 1 - 0.064 - 0.110 = 0.826\\
> T_{\text{plain}} &= \frac{\pi}{16}(60)(50)^3 = 1.473\times10^6\ \text{N·mm}\\
> T_{\text{keyed}} &= 0.826\,(1.473\times10^6) = 1.216\times10^6\ \text{N·mm}\\
> &\text{(the 75}\,\%\text{ rule would give } 0.75\,T_{\text{plain}} = 1.104\times10^6\ \text{N·mm)}\\
> k_\theta &= 1 + 0.4(0.32) + 0.7(0.10) = 1.198
> \end{aligned}
> $$
>
> **Notes**
>
> - The depth term dominates: the coefficient on $h/d$ is five and a half times that on $w/d$.
> - A sliding key in a long keyway increases the angle of twist by about 20 %.

> [!tip] Quick fact
> Moore's shaft strength factor: $e = 1 - 0.2(w/d) - 1.1(h/d)$, with $h = t/2$ the keyway depth.

### D4. Shaft couplings, their purpose, requirements and types

Shafts are usually available only up to about 7 m long, so longer lines must be joined by couplings. Couplings are used to connect separately made units (a motor and a generator) and allow their disconnection; to allow for misalignment or introduce flexibility; to reduce the transmission of shock; and to protect against overload. A **coupling** makes a permanent or semi-permanent connection; a **clutch** connects and disconnects at will.

![[14.4-03-types-of-couplings-chart.png|380]]
*Types of couplings: rigid, sleeve, flange, clamp, bushed, universal, gear, Oldham, jaw, bellows, diaphragm, fluid. Mallare L04, slide 6.*

A good coupling should be easy to connect and disconnect, transmit full power without loss, hold the shafts in alignment, reduce shock transmission, and have no projecting parts.

- **Rigid couplings** join shafts that are perfectly aligned: sleeve or muff coupling; clamp, split-muff or compression coupling; flange coupling.
- **Flexible couplings** join shafts with lateral or angular misalignment: bushed-pin coupling; universal (Hooke's) coupling; Oldham coupling.

**Commercial couplings named in the keys and couplings report** (descriptive; the report gives no design formulas for them):

| Coupling | How the torque passes | What it tolerates | Typical use |
|---|---|---|---|
| Ribbed compression | Split, ribbed body clamped on both shafts (a clamp coupling, D6) | No misalignment | Conveyors, general drives |
| Flexible, elastic element | Rubber or plastic insert | Slight misalignment; damps vibration | Motor-driven machines |
| Flexpin | Pins in rubber bushes (the bushed-pin type, D8) | Slight misalignment; cushions shock | Compressors, pumps, fans |
| American flexible (tyre type) | Rubber tyre or ring between the hubs | Misalignment; cuts noise and shock | Motors, blowers, HVAC |
| Roller chain | Roller chain wrapped round two side-by-side sprockets | Moderate misalignment | Conveyors, mixers, farm machines |
| Gear type | Internal and external teeth in mesh | Slight angular movement; high torque | Rolling mills, cranes |
| Flexible disc | Thin metal discs that flex | Small misalignment, no backlash | Turbines, generators, servo drives |
| Flexsteel (grid) | Steel spring grid in slotted hubs | Misalignment; absorbs shock | Crushers, mining machinery |
| Double universal joint | Two Hooke's joints (D10) | Larger angles, smoother speed | Vehicle drive shafts |
| Constant-velocity (CV) joint | Balls running in grooves (D10) | Changing angle at constant speed | Front and all-wheel-drive axles |

> [!tip] Quick fact
> Rigid couplings (muff, clamp, flange) need perfectly aligned shafts. Flexible couplings (bushed-pin, universal, Oldham) take lateral or angular misalignment.

### D5. Sleeve or muff coupling

A cast iron hollow cylinder, bored to the shaft diameter, is fitted over both shaft ends and held by a gib-head key. The torque passes from shaft to key to sleeve to key to shaft, so each element must be strong enough. The usual proportions *(rule)* are:

![[14.4-16-sleeve-muff-coupling.png|340]]
*Sleeve or muff coupling: one hollow cylinder over both shaft ends. Mallare L04, slide 29.*

$$
D = 2d + 13\ \text{mm}, \qquad L = 3.5\,d
$$

**Sleeve.** Treated as a hollow shaft with $k = d/D$; the safe shear stress for cast iron may be taken as about 14 MPa:

$$
T = \frac{\pi}{16}\,\tau_c\left(\frac{D^4 - d^4}{D}\right) = \frac{\pi}{16}\,\tau_c\,D^3(1-k^4)
$$

**Key.** Width and thickness from the proportions or Table 13.1. The key is at least as long as the sleeve and is usually made in two parts, so the length in each shaft is

$$
l = \frac{L}{2} = \frac{3.5\,d}{2}
$$

and it is checked with the shear and crushing equations of D2. The key is made in two parts because the keyway depths in the two shafts may not match exactly; a one-piece key would bed on one shaft and be loose in the other.

> [!example] Example 13.7. Muff coupling
> **Problem.** Design a muff coupling for two steel shafts transmitting 25 kW at 300 rpm. For the shaft and key, the allowable shear and crushing stresses are 45 MPa and 90 MPa; for the cast iron muff, the allowable shear stress is 15 MPa.
>
> **Given**
>
> - $P = 25\times10^3\ \text{W}$, $N = 300\ \text{rpm}$
> - $\tau_s = 45\ \text{MPa}$, $\sigma_{cs} = 90\ \text{MPa}$, $\tau_c = 15\ \text{MPa}$
>
> **Solution**
> Shaft:
> $$
> T = \frac{60P}{2\pi N} = 795.8\ \text{N·m}, \qquad d = \left(\frac{16(795\,800)}{\pi(45)}\right)^{1/3} = 44.8\ \text{mm}, \text{ use } 45\ \text{mm}
> $$
> Muff: $D = 2(45) + 13 = 103$, use 105 mm; $L = 3.5(45) = 157.5$, use 160 mm.
> $$
> \tau_c = \frac{16\,T\,D}{\pi(D^4-d^4)} = \frac{16(795\,800)(105)}{\pi(105^4 - 45^4)} = 3.6\ \text{MPa} < 15\ \text{MPa}
> $$
> Key: for 45 mm, Table 13.1 gives 16 mm wide. Since $\sigma_c = 2\tau$, use a square key $16\times16$ mm, $l = L/2 = 80$ mm in each shaft.
> $$
> \begin{aligned}
> \tau &= \frac{2T}{l\,w\,d} = \frac{2(795\,800)}{80(16)(45)} = 27.6\ \text{MPa}\\
> \sigma_c &= \frac{4T}{l\,t\,d} = \frac{4(795\,800)}{80(16)(45)} = 55.3\ \text{MPa}
> \end{aligned}
> $$
> Both are within the allowable values.
>
> **Notes**
>
> - The cast iron muff is lightly stressed because its polar modulus is large; the sleeve dimensions are set by the proportions, not by strength.
> - Check order: shaft, sleeve, key in shear, key in crushing.

> [!tip] Quick fact
> Muff coupling: $D = 2d + 13$ mm, $L = 3.5d$; each shaft has a key of length $L/2$. The sleeve is checked as a hollow shaft.

### D6. Clamp or compression coupling

The muff is split into two cast iron halves, bolted together round the shaft ends with 2, 4 or 6 studs or bolts, whose nuts are recessed into the castings. A single key fits both shaft keyways. It suits heavy duty at moderate speed, and the shafts need not be moved axially to assemble or dismantle it. The proportions are the same as for the muff coupling, $D = 2d + 13$ mm and $L = 3.5d$. The muff and key are designed as in D5.

![[14.4-17-split-muff-clamp-coupling.png|380]]
*Clamp or split-muff coupling: the sleeve in two halves, bolted together. Mallare L04, slide 29.*

**Clamping bolts.** Torque is transmitted by the key and by **friction** between muff and shaft. With $n$ bolts of root diameter $d_b$ and allowable tensile stress $\sigma_t$, and friction coefficient $\mu$:

$$
\text{force per bolt} = \frac{\pi}{4}d_b^2\,\sigma_t, \qquad \text{force on each side of the shaft} = \frac{\pi}{4}d_b^2\,\sigma_t\times\frac{n}{2}
$$

Taking the pressure as uniform over the projected area of each half-length of muff, $\tfrac{1}{2}L\times d$:

$$
p = \frac{\tfrac{\pi}{4}d_b^2\,\sigma_t\,\tfrac{n}{2}}{\tfrac{1}{2}L\,d}
$$

The friction force on each shaft acts over half the muff's contact surface, $\tfrac{1}{2}\pi d L$:

$$
F = \mu\,p\,\frac{\pi d L}{2} = \mu\,\frac{\pi^2}{8}\,d_b^2\,\sigma_t\,n
$$

and the torque capacity is

$$
T = F\,\frac{d}{2} = \frac{\pi^2}{16}\,\mu\,d_b^2\,\sigma_t\,n\,d
$$

with $\mu$ about 0.3.

> [!example] Example 13.8. Clamp coupling bolts
> **Problem.** Design a clamp coupling for 40 kW at 250 rpm. The allowable shear stress for shaft and key is 42 MPa; six bolts of allowable tensile stress 60 MPa join the halves; $\mu = 0.3$. Find the shaft, muff and key sizes and the bolt size.
>
> **Given**
>
> - $P = 40\times10^3\ \text{W}$, $N = 250\ \text{rpm}$, $\tau = 42\ \text{MPa}$
> - $n = 6$, $\sigma_t = 60\ \text{MPa}$, $\mu = 0.3$
>
> **Solution**
> $$
> \begin{aligned}
> T &= \frac{60P}{2\pi N} = 1528\ \text{N·m}\\
> d &= \left(\frac{16(1.528\times10^6)}{\pi(42)}\right)^{1/3} = 57.0\ \text{mm, use } 60\ \text{mm}
> \end{aligned}
> $$
> Muff: $D = 2(60) + 13 = 133$, use 135 mm; $L = 3.5(60) = 210$ mm. Key: Table 13.1 for 60 mm gives $20\times12$ mm, length equal to the whole muff, 210 mm.
> $$
> \begin{aligned}
> 1.528\times10^6 &= \frac{\pi^2}{16}(0.3)\,d_b^2(60)(6)(60) = 3997\,d_b^2\\
> d_b &= \sqrt{\frac{1.528\times10^6}{3997}} = 19.55\ \text{mm (root diameter)}
> \end{aligned}
> $$
> A standard coarse-thread bolt with root diameter above 19.55 mm is **M24** (core diameter 20.32 mm; M22 has only 18.93 mm).
>
> **Notes**
>
> - The formula gives the **root (core)** diameter. Convert to a nominal size with a thread table. The core diameters above follow from $d - 1.227p$ for the standard pitches (a thread-table value, outside this chapter).
> - Unlike the muff coupling, the clamp coupling uses one key running the full length of the muff.

### D7. Flange couplings

Two cast iron flanges are keyed to the shaft ends, with faces machined square to the axis, and bolted together. A spigot on one flange enters a recess in the other to align the shafts. Flange couplings suit heavy loads and large shafting.

![[14.4-24-unprotected-flange-coupling-proportions.png|500]]
*Unprotected flange coupling with its proportions: hub D = 2d, hub length L = 1.5d, bolt circle D1 = 3d, flange D2 = 4d, flange thickness tf. Mallare L04, slide 39.*

![[14.4-21-protective-flange-coupling-section.png|340]]
*Half section through a flange coupling: recessed bolt heads, spacer plate, large fillet radius at the hub. Mallare L04, slide 37.*

**1. Unprotected type.** Each shaft is keyed to its flange boss with a countersunk key, and the flanges are bolted with 3, 4 or 6 bolts. The two keys are staggered at 90° to spread the weakening effect of the keyways. Usual proportions *(rule)*:

$$
\begin{aligned}
D &= 2d, \qquad L = 1.5\,d, \qquad D_1 = 3d, \qquad t_f = 0.5\,d\\
D_2 &= D_1 + (D_1 - D) = 2D_1 - D = 4d
\end{aligned}
$$

where $D$ is the hub outside diameter, $L$ the hub length, $D_1$ the bolt circle, $D_2$ the flange outside diameter and $t_f$ the flange thickness. Number of bolts: **3** for $d$ up to 40 mm, **4** up to 100 mm, **6** up to 180 mm.

**2. Protected type.** A circumferential flange on each half shrouds the bolt heads and nuts for safety, with thickness $t_p = 0.25\,d$. Other proportions as above.

**3. Marine type.** The flanges are forged integral with the shafts and joined by tapered headless bolts, 4 to 12 in number *(rule)*:

$$
t_f = \frac{d}{3}, \qquad \text{bolt taper} = 1 \text{ in } 20 \text{ to } 1 \text{ in } 40, \qquad D_1 = 1.6\,d, \qquad D_2 = 2.2\,d
$$

**Table 13.2. Number of bolts, marine flange couplings** (IS 3653)

| Shaft diameter, mm | 35 to 55 | 56 to 150 | 151 to 230 | 231 to 390 | Above 390 |
|---|---|---|---|---|---|
| Number of bolts | 4 | 6 | 8 | 10 | 12 |

**Design of a flange coupling.** With $\tau_s$, $\tau_b$, $\tau_k$ the allowable shear stresses of shaft, bolt and key, $\tau_c$ that of the cast iron flange, and $\sigma_{cb}$, $\sigma_{ck}$ the crushing stresses of bolt and key:

1. **Hub**, as a hollow shaft with $D = 2d$ and $L = 1.5d$:

$$
T = \frac{\pi}{16}\,\tau_c\left(\frac{D^4 - d^4}{D}\right)
$$

2. **Key**, from the usual proportions, with length equal to the hub length, checked in shear and crushing (D2).

3. **Flange**, which is in shear at its junction with the hub, over the area $\pi D\times t_f$ at radius $D/2$:

$$
T = \pi D\,t_f\,\tau_c\,\frac{D}{2} = \frac{\pi D^2}{2}\,\tau_c\,t_f
$$

4. **Bolts**, in shear at the bolt circle, with nominal diameter $d_1$:

$$
T = \frac{\pi}{4}d_1^2\,\tau_b\,n\,\frac{D_1}{2}
$$

and checked in crushing against the flange thickness:

$$
T = \left(n\,d_1\,t_f\,\sigma_{cb}\right)\frac{D_1}{2}
$$

For the marine coupling the flange is the same steel as the shaft, and the flange shear check uses the shaft diameter: $T = \dfrac{\pi d^2}{2}\,\tau_s\,t_f$.

**Safe torque of a keyed flange coupling** *(from the keys and couplings report)*. Each element in the torque path has its own capacity, and the coupling can carry only the **smallest** of them. In the report's notation (key width $b$, thickness $t$, length $L$; bolt diameter $D_b$, bolt circle $D_{bc}$, number of bolts $N_b$, flange thickness $g$):

$$
\begin{aligned}
&\text{key in shear:} && T = \frac{S_s\,b\,L\,D}{2}\\
&\text{key in crushing:} && T = \frac{S_c\,t\,L\,D}{4}\\
&\text{bolts in shear:} && T = \frac{F_s\,D_{bc}}{2} = \frac{S_s\,\pi D_b^2\,D_{bc}\,N_b}{8}\\
&\text{bolts in crushing:} && T = \frac{F_c\,D_{bc}}{2} = \frac{S_c\,D_b\,g\,D_{bc}\,N_b}{2}
\end{aligned}
$$

These are the key and bolt checks above in other symbols ($D_b = d_1$, $D_{bc} = D_1$, $N_b = n$, $g = t_f$), with $F_s$ and $F_c$ the total bolt forces. The bolt equation is also written $T = n\,F\,R$, with $F$ the force on one bolt and $R = D_{bc}/2$. Add the shaft itself, $T = \pi\tau d^3/16$, and the hub and flange checks, and take the smallest value, all computed with the data of **one** coupling.

> [!warning] Minimum taken across unrelated problems in the keys and couplings report
> The report's summary slide works four separate problems (a 50 mm shaft with a 14 mm × 80 mm key, a 40 mm shaft with a 12 × 8 × 70 mm key, four 12 mm bolts on a 100 mm circle, and six 14 mm bolts on a 120 mm circle) and then gives the safe torque of "the coupling" as the minimum of the four answers, 0.448 kN·m. The four answers describe four different couplings, so their minimum does not describe any one coupling.
>
> > [!success] Correct method
> > Evaluate every condition with the dimensions and stresses of the **same** coupling, including the shaft, and take the smallest. Each of the report's four answers is right for its own problem: 1.68, 0.448, 1.131 and 10.08 kN·m.

> [!example] Example 13.9. Protected cast iron flange coupling
> **Problem.** Design a protected flange coupling for 30 kW at 400 rpm with a service factor of 1.25. Allowable stresses: shear 40 MPa for shaft, bolts and key; crushing 80 MPa for bolts and key; shear 10 MPa for the cast iron.
>
> **Given**
>
> - $P = 30\times10^3\ \text{W}$, $N = 400\ \text{rpm}$, service factor $1.25$
> - $\tau_s = \tau_b = \tau_k = 40\ \text{MPa}$, $\sigma_{cb} = \sigma_{ck} = 80\ \text{MPa}$, $\tau_c = 10\ \text{MPa}$
>
> **Solution**
> $$
> \begin{aligned}
> T &= \frac{60P}{2\pi N} = 716.2\ \text{N·m}\\
> T_{\max} &= 1.25(716.2) = 895.2\ \text{N·m} = 895\,200\ \text{N·mm}\\
> d &= \left(\frac{16(895\,200)}{\pi(40)}\right)^{1/3} = 48.5\ \text{mm, use } 50\ \text{mm}
> \end{aligned}
> $$
> Hub: $D = 100$ mm, $L = 75$ mm.
> $$
> \tau_c = \frac{16\,T_{\max}\,D}{\pi(D^4-d^4)} = \frac{16(895\,200)(100)}{\pi(100^4-50^4)} = 4.86\ \text{MPa} < 10
> $$
> Key: square $16\times16$ mm (since $\sigma_c = 2\tau$), $l = 75$ mm.
> $$
> \tau_k = \frac{2T_{\max}}{l\,w\,d} = \frac{2(895\,200)}{75(16)(50)} = 29.8\ \text{MPa}, \qquad \sigma_{ck} = \frac{4T_{\max}}{l\,t\,d} = 59.7\ \text{MPa}
> $$
> Flange: $t_f = 0.5d = 25$ mm.
> $$
> \tau_c = \frac{2T_{\max}}{\pi D^2 t_f} = \frac{2(895\,200)}{\pi(100)^2(25)} = 2.28\ \text{MPa}
> $$
> Bolts: $n = 4$ (shaft up to 100 mm), $D_1 = 3d = 150$ mm.
> $$
> d_1^2 = \frac{8\,T_{\max}}{\pi\,\tau_b\,n\,D_1} = \frac{8(895\,200)}{\pi(40)(4)(150)} = 95.0 \;\Rightarrow\; d_1 = 9.75\ \text{mm}, \text{ use M10}
> $$
> $$
> \sigma_{cb} = \frac{2T_{\max}}{n\,d_1\,t_f\,D_1} = \frac{2(895\,200)}{4(10)(25)(150)} = 11.9\ \text{MPa}
> $$
> Other sizes: $D_2 = 4d = 200$ mm, $t_p = 0.25d = 12.5$ mm.
>
> **Notes**
>
> - Design every element for the **maximum** torque, including the service factor.
> - The cast iron parts are lightly stressed; their sizes come from proportions and castability. The bolts and key are where the arithmetic matters.

> [!example] Example 13.10. Marine flange coupling
> **Problem.** A marine engine delivers 2.5 MW at 120 rpm through a forged-flange coupling. The allowable shear stress in shaft and bolts is 55 MPa. Using standard proportions and Table 13.2, find the shaft diameter, the number and size of bolts, and the flange thickness and diameter.
>
> **Given**
>
> - $P = 2.5\times10^6\ \text{W}$, $N = 120\ \text{rpm}$, $\tau_s = \tau_b = 55\ \text{MPa}$
> - $D_1 = 1.6d$, $D_2 = 2.2d$, $t_f = d/3$
>
> **Solution**
> $$
> \begin{aligned}
> T &= \frac{60P}{2\pi N} = 198\,900\ \text{N·m} = 1.989\times10^8\ \text{N·mm}\\
> d &= \left(\frac{16(1.989\times10^8)}{\pi(55)}\right)^{1/3} = 264.1\ \text{mm}, \text{ use } 280\ \text{mm (standard size)}
> \end{aligned}
> $$
> Table 13.2: 231 to 390 mm, so $n = 10$. $D_1 = 1.6(280) = 448$ mm.
> $$
> d_1^2 = \frac{8T}{\pi\,\tau_b\,n\,D_1} = \frac{8(1.989\times10^8)}{\pi(55)(10)(448)} = 2056 \;\Rightarrow\; d_1 = 45.3\ \text{mm}, \text{ use M48}
> $$
> Flange: $t_f = 280/3 = 93.3$, use 95 mm. Check: $\tau = 2T/(\pi d^2 t_f) = 2(1.989\times10^8)/[\pi(280)^2(95)] = 17.0$ MPa. $D_2 = 2.2(280) = 616$ mm. Bolt taper 1 in 20 to 1 in 40.
>
> **Notes**
>
> - Standard shaft sizes above 140 mm go in 20 mm steps (Part E), which is why 264 mm becomes 280 mm.
> - The flange is forged with the shaft, so its shear check uses the shaft's own allowable stress and the shaft diameter.

> [!example] Example 13.11. Safe torque of a flange coupling from every condition
> **Problem.** A flange coupling joins two 50 mm shafts. Each hub is keyed with a 14 mm × 9 mm key 75 mm long. Six 12 mm bolts lie on a 150 mm bolt circle, and the flanges are 18 mm thick at the bolts. Allowable stresses: shaft shear 40 MPa; key shear 60 MPa and crushing 120 MPa; bolt shear 50 MPa and crushing 100 MPa. Find the safe torque and the power it allows at 720 rpm. Take the hubs and flanges as strong enough.
>
> **Given**
>
> - $D = 50\ \text{mm}$; key $b = 14\ \text{mm}$, $t = 9\ \text{mm}$, $L = 75\ \text{mm}$
> - $N_b = 6$, $D_b = 12\ \text{mm}$, $D_{bc} = 150\ \text{mm}$, $g = 18\ \text{mm}$
> - Shaft $\tau = 40$; key $S_s = 60$, $S_c = 120$; bolts $S_s = 50$, $S_c = 100$ (all MPa); $n = 720\ \text{rpm}$
>
> **Solution**
> $$
> \begin{aligned}
> \text{shaft:}\quad T &= \frac{\pi}{16}(40)(50)^3 = 0.982\times10^6\ \text{N·mm}\\
> \text{key, shear:}\quad T &= \frac{60(14)(75)(50)}{2} = 1.575\times10^6\ \text{N·mm}\\
> \text{key, crushing:}\quad T &= \frac{120(9)(75)(50)}{4} = 1.013\times10^6\ \text{N·mm}\\
> \text{bolts, shear:}\quad T &= \frac{50\,\pi(12)^2(150)(6)}{8} = 2.545\times10^6\ \text{N·mm}\\
> \text{bolts, crushing:}\quad T &= \frac{100(12)(18)(150)(6)}{2} = 9.720\times10^6\ \text{N·mm}
> \end{aligned}
> $$
> The safe torque is the smallest, **0.982 kN·m**, set by the shaft. The power is $P = (0.982\times10^6)(720)/(9.549\times10^6) = 74.0$ kW.
>
> **Notes**
>
> - A well-proportioned coupling is at least as strong as its shaft, as here; its weakest element, the key in crushing, is only 3 % above the shaft.
> - At the safe torque each bolt carries $F = T/(nR) = 0.982\times10^6/(6\times75) = 2182$ N, a shear stress of 19.3 MPa.

> [!tip] Quick fact
> Flange proportions: $D = 2d$, $L = 1.5d$, $D_1 = 3d$, $D_2 = 4d$, $t_f = 0.5d$, protecting flange $t_p = 0.25d$; 3, 4 or 6 bolts.
> The safe torque of a keyed flange coupling is the smallest capacity in its torque path.

### D8. Flexible couplings, the bushed-pin type

Flexible couplings join shafts that are not exactly aligned, as in direct drives from a prime mover to a generator or from a motor to a machine tool, allowing some misalignment without absorbing much power. The three types in the chapter are the bushed-pin, Oldham and universal couplings.

![[14.4-20-bushed-pin-flexible-coupling.png|480]]
*Bushed-pin flexible coupling, exploded: flanges, pins with rubber and brass bushes, keys, driving and driven shafts. Mallare L04, slide 35.*

The **bushed-pin flexible coupling** is a modified flange coupling. The bolts become **pins** carrying rubber or leather bushes, the two halves are dissimilar, and a clearance of about 5 mm is left between the faces. The drive passes through the compressible bushes. To keep the bearing pressure on the bushes low, **not more than about 0.5 N/mm²**, the bolt circle and pin size are increased.

With bush length $l$, bush outside diameter $d_2$, bearing pressure $p_b$, $n$ pins, and pin circle $D_1$:

$$
W = p_b\,d_2\,l, \qquad \text{total} = W n = p_b\,d_2\,l\,n, \qquad T = W\,n\,\frac{D_1}{2} = p_b\,d_2\,l\,n\,\frac{D_1}{2}
$$

> [!warning] Inconsistency in the chapter, Art. 13.19 and the book's Example 13.12
> The article limits the bearing pressure on the bushes to 0.5 N/mm², but the book's worked example designs with 0.8 N/mm². The higher pressure gives shorter bushes for the same torque.
>
> > [!success] Correct method
> > Use the bearing pressure the problem states. If none is given, use the article's limit of 0.5 N/mm² and say so. Size the bush from $l = W/(p_b\,d_2)$, round $l$ up, and confirm that the actual pressure $W/(l\,d_2)$ does not exceed the limit.

The threaded end of the pin is a tapping fit in the right-hand half, so it carries **direct shear** on the pin diameter $d_1$:

$$
\tau = \frac{W}{\tfrac{\pi}{4}d_1^2}
$$

The bushed end is not rigidly held, so the pin acts as a cantilever. With the load uniformly spread along the bush and the 5 mm gap added to the lever arm:

$$
M = W\left(\frac{l}{2} + 5\ \text{mm}\right), \qquad \sigma = \frac{M}{\tfrac{\pi}{32}d_1^3}
$$

The pin is then checked for combined stress:

$$
\sigma_{\max} = \frac{1}{2}\left[\sigma + \sqrt{\sigma^2 + 4\tau^2}\right], \qquad \tau_{\max} = \frac{1}{2}\sqrt{\sigma^2 + 4\tau^2}
$$

with the maximum principal stress usually in the range **28 to 42 MPa**. The hub, key and flange are then designed as for a flange coupling.

The chapter's worked example also uses two sizing rules *(rule)*: a first estimate of pin diameter, and a pin circle that leaves room for the bushes,

$$
d_1 = \frac{0.5\,d}{\sqrt{n}}, \qquad D_1 = 2d + d_2 + 2\times6\ \text{mm}
$$

The first estimate is then increased to allow for bending.

> [!example] Example 13.12. Bushed-pin flexible coupling
> **Problem.** Design the pins and bushes of a bushed-pin coupling joining a motor to a pump, for 20 kW at 1440 rpm with a maximum torque 25 % above the mean. The shaft's allowable shear stress is 40 MPa and the bush bearing pressure is limited to 0.5 N/mm². Use four pins. Each pin has an enlarged portion 4 mm larger than the threaded diameter, carrying a 2 mm brass sleeve and a 6 mm rubber bush.
>
> **Given**
>
> - $P = 20\times10^3\ \text{W}$, $N = 1440\ \text{rpm}$, $T_{\max} = 1.25\,T_{\text{mean}}$
> - $\tau_s = 40\ \text{MPa}$, $p_b = 0.5\ \text{N/mm}^2$, $n = 4$
> - Target maximum principal stress in the pin: 28 to 42 MPa
>
> **Solution**
> $$
> \begin{aligned}
> T_{\text{mean}} &= \frac{60P}{2\pi N} = 132.6\ \text{N·m}, \qquad T_{\max} = 165.8\ \text{N·m} = 165\,800\ \text{N·mm}\\
> d &= \left(\frac{16(165\,800)}{\pi(40)}\right)^{1/3} = 27.6\ \text{mm}, \text{ use } 30\ \text{mm}\\
> d_1 &\approx \frac{0.5(30)}{\sqrt{4}} = 7.5\ \text{mm (first estimate)}
> \end{aligned}
> $$
> A first trial at $d_1 = 14$ mm gives a bending stress of about 84 MPa, far above the 28 to 42 MPa band, so take $d_1 = 18$ mm. The enlarged portion is 22 mm, so
> $$
> \begin{aligned}
> d_2 &= 22 + 2(2) + 2(6) = 38\ \text{mm}, \qquad D_1 = 2(30) + 38 + 12 = 110\ \text{mm}\\
> W &= \frac{2T_{\max}}{n\,D_1} = \frac{2(165\,800)}{4(110)} = 753.6\ \text{N}\\
> l &= \frac{W}{p_b\,d_2} = \frac{753.6}{0.5(38)} = 39.7\ \text{mm}, \text{ use } 40\ \text{mm} \quad (p_b = 0.496\ \text{N/mm}^2)\\
> \tau &= \frac{753.6}{\tfrac{\pi}{4}(18)^2} = 2.96\ \text{MPa}\\
> M &= 753.6\left(\frac{40}{2} + 5\right) = 18\,840\ \text{N·mm}, \qquad \sigma = \frac{18\,840}{\tfrac{\pi}{32}(18)^3} = 32.9\ \text{MPa}\\
> \sigma_{\max} &= \frac{1}{2}\left[32.9 + \sqrt{32.9^2 + 4(2.96)^2}\right] = 33.2\ \text{MPa}, \qquad \tau_{\max} = 16.7\ \text{MPa}
> \end{aligned}
> $$
> The principal stress lies in the recommended band. Pins: 4 × 18 mm; bush 38 mm diameter by 40 mm long; pin circle 110 mm.
>
> **Notes**
>
> - Bending, not shear, sizes the pin; the thumb-rule diameter is only a starting point.
> - The book's text limits the bush pressure to 0.5 N/mm², while its worked example uses 0.8 N/mm². Use the value a problem gives.

### D9. Oldham coupling

The Oldham coupling joins two **parallel shafts with lateral misalignment**. Each shaft carries a flange with a diametral slot, and a central floating disc carries two tongues at right angles on its opposite faces, one engaging each slot. A pin through the flanges and the floating piece holds the assembly. One tongue permits sliding in one direction and the other in the perpendicular direction; together they take up the lateral offset as the shafts rotate. The chapter gives no design formula for it.

![[14.4-18-oldham-coupling.png|380]]
*Oldham coupling: the central disc slides in the slots of both halves and takes up parallel offset. Mallare L04, slide 34.*

### D10. Universal or Hooke's coupling

A universal coupling joins two shafts whose axes **intersect at a small angle**, which may vary in service. Uses: the propeller shaft between gearbox and differential (with one joint at each end), the drives to the several spindles of a multiple drilling machine, and the knee joint of a milling machine. The shaft and pin sizes come from:

![[14.4-19-universal-joint.png|370]]
*Universal (Hooke's) joint: a cross-piece between two yokes takes up angular misalignment. Mallare L04, slide 34.*

$$
T = \frac{\pi}{16}\,\tau\,d^3 \;\;\text{(shaft)}, \qquad T = 2\times\frac{\pi}{4}\,d_p^2\,\tau_1\times d \;\;\text{(pin, in double shear)}
$$

where $\tau$ and $\tau_1$ are the allowable shear stresses of shaft and pin. The other dimensions of the forks are fixed as multiples of $d$.

**Speed variation (from the theory of machines).** With one Hooke's joint, driving speed $N$, driven speed $N_1$, shaft angle $\alpha$, and $\theta$ the angle of the driving shaft measured from the position where the driving fork pins lie in the plane of the two shafts:

$$
\frac{N}{N_1} = \frac{1-\cos^2\theta\,\sin^2\alpha}{\cos\alpha}, \qquad N_1 = \frac{N\cos\alpha}{1-\cos^2\theta\,\sin^2\alpha}
$$

$$
N_{1(\max)} = \frac{N}{\cos\alpha}, \qquad N_{1(\min)} = N\cos\alpha
$$

A single joint therefore gives a fluctuating output speed. A **double Hooke's joint** (an intermediate shaft with a joint at each end, suitably arranged) restores a constant velocity ratio.

For that, the two joints must work at **equal angles**, with the two forks on the intermediate shaft lying in the **same plane**. A **constant-velocity (CV) joint** *(named in the keys and couplings report)* gives a constant ratio in a single joint: balls running in grooves keep the driving contacts in the plane that bisects the angle between the shafts. CV joints drive the steered wheels of front-wheel and all-wheel-drive cars.

> [!example] Example 13.13. Universal coupling sizes and speed fluctuation
> **Problem.** A universal coupling transmits 1.2 kN·m between shafts inclined at 20°. The allowable shear stresses are 50 MPa for the shaft and 30 MPa for the pin. Find the shaft and pin diameters. If the driving shaft turns at 600 rpm, find the maximum and minimum speeds of the driven shaft and its speed when the driving shaft is at 45°.
>
> **Given**
>
> - $T = 1.2\times10^6\ \text{N·mm}$, $\alpha = 20°$, $N = 600\ \text{rpm}$
> - $\tau = 50\ \text{MPa}$, $\tau_1 = 30\ \text{MPa}$
>
> **Solution**
> $$
> \begin{aligned}
> d &= \left(\frac{16(1.2\times10^6)}{\pi(50)}\right)^{1/3} = 49.6\ \text{mm}, \text{ use } 50\ \text{mm}\\
> d_p^2 &= \frac{T}{2(\pi/4)\,\tau_1\,d} = \frac{1.2\times10^6}{2(0.7854)(30)(50)} = 509.3\\
> d_p &= 22.6\ \text{mm, use } 24\ \text{mm}\\
> N_{1(\max)} &= \frac{600}{\cos 20°} = 638.5\ \text{rpm}\\
> N_{1(\min)} &= 600\cos 20° = 563.8\ \text{rpm}\\
> N_1(45°) &= \frac{600(0.9397)}{1 - (0.5)(0.1170)} = \frac{563.8}{0.9415} = 598.8\ \text{rpm}
> \end{aligned}
> $$
>
> **Notes**
>
> - The driven speed swings by $(638.5-563.8)/600 = 12.4\ \%$ of the input speed, twice per revolution. That is why vehicle propeller shafts use a joint at each end.
> - The maximum occurs at $\theta = 0°$ and $180°$, the minimum at $90°$ and $270°$.

> [!example] Example 13.14. Choosing a coupling
> **Problem.** Choose a coupling for each drive and give the reason. (a) A motor and a centrifugal pump on a common bedplate, with slight misalignment and occasional shock. (b) Two parallel shafts offset sideways by about 3 mm. (c) A gearbox output joined to a rear axle, with the angle between them changing as the suspension moves. (d) Two perfectly aligned line shafts that must be separated without moving either shaft axially. (e) A ship's propeller shafting transmitting several megawatts. (f) A steel-mill drive carrying very high torque with slight angular misalignment. (g) The drive to a front wheel that is steered while it is driven.
>
> **Given**
>
> - Duty descriptions (a) to (g)
>
> **Solution**
>
> 1. (a) **Bushed-pin flexible coupling**: the rubber bushes tolerate small misalignment and damp shock.
> 2. (b) **Oldham coupling**: designed for lateral offset between parallel shafts.
> 3. (c) **Universal (Hooke's) couplings**, one at each end of the propeller shaft, for intersecting axes at a varying angle and a steady output speed.
> 4. (d) **Clamp (split-muff) coupling**: the halves are removed radially, so the shafts need not be moved axially.
> 5. (e) **Marine flange coupling**: flanges forged integral with the shaft and tapered fitted bolts for very large torque.
> 6. (f) **Gear-type coupling**: meshing internal and external teeth carry high torque and allow slight angular movement.
> 7. (g) **Constant-velocity (CV) joint**: a constant speed ratio while the angle changes with steering.
>
> **Notes**
>
> - Rigid couplings (muff, clamp, flange) require accurate alignment; flexible couplings (bushed-pin, Oldham, universal) do not.
> - A coupling joins shafts more or less permanently; a clutch is for engaging and disengaging at will.
> - The report's commercial types (gear, grid, disc, chain, tyre) are all flexible couplings; the chapter gives design formulas only for the bushed-pin, Oldham and universal types.

---

## Part E. Shafts, Chapter 14

*Block 5, about 70 minutes, plus about 15 minutes for the three optional lecture exercises.*

A **shaft** is a rotating element that transmits power. Power enters through a tangential force, and the resulting torque carries it along to pulleys, gears and other members mounted on the shaft by keys or splines. Those members also load the shaft laterally, so a shaft carries **torque and bending together**. Shafts are usually solid and circular, though hollow, square or cross-shaped sections are also used.

### E1. Shafts, axles and spindles; materials, manufacture and types

- An **axle** looks like a shaft but is **stationary** and carries **bending only**; it supports a rotating body such as a hoisting drum, car wheel or rope sheave.
- A **spindle** is a **short** shaft that drives a cutting tool (drill press spindle) or a workpiece (lathe spindle).

![[14.3-03-types-of-shafts.png|480]]
*Kinds of shaft: transmission, input, line, machine, spindle, crank, counter and output shafts. Mallare L03, slide 3.*

**Materials.** A shaft material should have high strength, good machinability, low notch sensitivity, good response to heat treatment, and high wear resistance. Ordinary shafts are made of carbon steels 40C8, 45C8, 50C4 and 50C12; where higher strength is needed, alloy steels such as nickel, nickel-chromium or chrome-vanadium steels are used.

**Table 14.1. Steels for shafts**

| Designation | Ultimate tensile strength, MPa | Yield strength, MPa |
|---|---|---|
| 40C8 | 560 to 670 | 320 |
| 45C8 | 610 to 700 | 350 |
| 50C4 | 640 to 760 | 370 |
| 50C12 | 700 minimum | 390 |

**Manufacture.** Shafts are generally hot rolled and finished to size by cold drawing, or by turning and grinding. Cold-rolled shafts are stronger than hot-rolled ones but carry higher residual stresses, which can distort the shaft when it is machined, especially when keyways or slots are cut. Large shafts are usually forged and turned to size.

**Types.**

1. **Transmission shafts** carry power between the source and the machines: counter shafts, line shafts, overhead shafts. Because they carry pulleys and gears, they are in bending as well as torsion.
2. **Machine shafts** are integral parts of a machine, the crankshaft being the usual example.

Board reviewers and the shafts lecture use a few more names:

- **Line shaft** or **main shaft**: a transmission shaft driven directly by the prime mover.
- **Countershaft** (also jackshaft or headshaft): an intermediate transmission shaft between the line shaft and the driven machine.
- **Spindle**, in reviewer wording: a short shaft or axle on a machine.

Typical services are line shafting in workshops, turbine and generator shafts in power plants, hollow propeller shafts in ships, and countershafts driving conveyors, pumps and compressors.

> [!warning] Definition mix-up in the shafts lecture, terms slide
> The lecture defines a machine shaft as one that "transmits power between the source and the machine absorbing it". That is the definition of a **transmission shaft**.
>
> > [!success] Correct definition
> > A **transmission shaft** carries power from the source to the machines that absorb it; line shafts and countershafts are transmission shafts. A **machine shaft** is an integral part of a machine itself, such as an engine crankshaft.

**Standard sizes of transmission shafts** *(rule)*: 25 to 60 mm in 5 mm steps; 60 to 110 mm in 10 mm steps; 110 to 140 mm in 15 mm steps; 140 to 500 mm in 20 mm steps. Standard lengths are 5 m, 6 m and 7 m.

**Stresses in shafts:** shear stress from torque; bending stress (tension or compression) from the loads of gears and pulleys and the shaft's own weight; and the combination of the two.

> [!example] Example 14.1. Classifying rotating and stationary members
> **Problem.** Classify each member and state what it mainly carries: (a) the member supporting a stationary rope sheave that turns on bearings, (b) the member holding the chuck of a lathe, (c) the long shaft in a workshop driving several machines through belts, (d) an engine crankshaft, (e) a short shaft that takes a belt drive from the line shaft and passes it on to one machine. For (c), say which Table 14.1 steel you would start with, and why the stock might be cold drawn rather than hot rolled.
>
> **Given**
>
> - Duty descriptions (a) to (e)
>
> **Solution**
>
> 1. (a) An **axle**: stationary, carries bending only.
> 2. (b) A **spindle**: a short rotating shaft carrying the workpiece.
> 3. (c) A **transmission (line) shaft**: torque plus bending from belt pulls. A plain carbon steel such as 40C8 or 45C8 is the usual starting point. Cold drawing gives better strength, finish and size accuracy, at the cost of residual stress that may distort the shaft when keyways are cut.
> 4. (d) A **machine shaft**: integral to the engine, with torsion and bending.
> 5. (e) A **countershaft** (jackshaft): an intermediate transmission shaft between the line shaft and the driven machine.
>
> **Notes**
>
> - "Carries bending only" is the distinguishing mark of an axle; the board tests this directly.
> - Standard lengths of 5, 6 and 7 m are why line shafts need couplings (Part D).

> [!tip] Quick fact
> Standard shaft sizes: 25 to 60 mm in 5 mm steps, 60 to 110 mm in 10 mm steps, 110 to 140 mm in 15 mm steps, 140 to 500 mm in 20 mm steps. Standard lengths: 5, 6 and 7 m.

### E2. Permissible working stresses for transmission shafts

By the ASME code *(code values)*:

| Stress | Without keyway allowance | With keyway allowance |
|---|---|---|
| Tension or compression | 112 MPa | 84 MPa |
| Shear | 56 MPa | 42 MPa |

For shafts bought to definite physical specifications:

$$
\begin{aligned}
\sigma_t &= 0.6\,\sigma_{el} \;\text{ or }\; 0.36\,\sigma_u, \text{ whichever is less}\\
\tau &= 0.3\,\sigma_{el} \;\text{ or }\; 0.18\,\sigma_u, \text{ whichever is less}
\end{aligned}
$$

where $\sigma_{el}$ is the elastic limit in tension and $\sigma_u$ the ultimate tensile strength. Shafts are designed on the basis of **strength** and of **rigidity (stiffness)**.

**PSME Code rules for transmission shafting** *(named in the shafts lecture; code values)*. The Philippine Mechanical Engineering Code gives quick sizing rules in English units, with $P$ in hp, $D$ in inches and $N$ in rpm:

$$
\begin{aligned}
&\text{main power-transmitting shafts:} && P = \frac{D^3 N}{80}\\
&\text{line shafts carrying pulleys:} && P = \frac{D^3 N}{53.5}\\
&\text{small, short shafts:} && P = \frac{D^3 N}{38}
\end{aligned}
$$

Each is the solid-shaft torsion formula with a fixed allowable shear stress. With $T = 63\,025\,P/N$ in in·lb,

$$
\begin{aligned}
\tau &= \frac{16T}{\pi D^3} = \frac{16(63\,025)}{\pi}\cdot\frac{P}{D^3 N} = 320\,984\,\frac{P}{D^3 N}\\
&= \frac{320\,984}{80} \approx 4000\ \text{psi}, \qquad \frac{320\,984}{53.5} \approx 6000\ \text{psi}, \qquad \frac{320\,984}{38} \approx 8450\ \text{psi}
\end{aligned}
$$

that is about 27.7, 41.4 and 58.2 MPa. The last is usually quoted as 8500 psi, or 59 MPa, the "stress allowed for a short shaft" in the lecture's board problem. With $P$ in kW, $D$ in mm and $N$ in rpm, the same rules become *(converted here)*

$$
\begin{aligned}
&\text{main shafts:} && P = \frac{D^3 N}{1.758\times10^6}\\
&\text{line shafts:} && P = \frac{D^3 N}{1.176\times10^6}\\
&\text{short shafts:} && P = \frac{D^3 N}{8.35\times10^5}
\end{aligned}
$$

> [!example] Example 14.2. Permissible stresses and standard sizes
> **Problem.** (a) A shaft steel has an elastic limit of 300 MPa and an ultimate strength of 580 MPa. Find the permissible tensile and shear stresses by the ASME rule. (b) Round these calculated diameters to standard transmission-shaft sizes: 47.3 mm, 63 mm, 118 mm, 152 mm.
>
> **Given**
>
> - $\sigma_{el} = 300\ \text{MPa}$, $\sigma_u = 580\ \text{MPa}$
>
> **Solution**
> $$
> \begin{aligned}
> \sigma_t &= \min\left(0.6\times300,\; 0.36\times580\right) = \min(180,\;208.8) = 180\ \text{MPa}\\
> \tau &= \min\left(0.3\times300,\; 0.18\times580\right) = \min(90,\;104.4) = 90\ \text{MPa}
> \end{aligned}
> $$
> (b) 47.3 → 50 mm (5 mm steps); 63 → 70 mm (10 mm steps); 118 → 125 mm (15 mm steps: 110, 125, 140); 152 → 160 mm (20 mm steps from 140).
>
> **Notes**
>
> - Always round **up** to the next standard size, never to the nearest.
> - The "with keyway" values (84 and 42 MPa) are 75 % of the plain values, the same allowance as in D3.

> [!example] Example 14.3. Shaft sizes by the PSME Code
> **Problem.** A motor delivers 30 hp at 450 rpm. By the PSME Code, find the shaft diameter if the shaft is (a) a main power-transmitting shaft, (b) a line shaft carrying pulleys, (c) a small, short shaft. (d) By the same short-shaft rule, what power can a 55 mm shaft transmit at 480 rpm?
>
> **Given**
>
> - $P = 30\ \text{hp}$, $N = 450\ \text{rpm}$ for (a) to (c)
> - $D = 55\ \text{mm}$, $N = 480\ \text{rpm}$ for (d)
>
> **Solution**
> $$
> \begin{aligned}
> \text{(a)}\quad D^3 &= \frac{80\,P}{N} = \frac{80(30)}{450} = 5.333 \;\Rightarrow\; D = 1.747\ \text{in}\\
> \text{(b)}\quad D^3 &= \frac{53.5(30)}{450} = 3.567 \;\Rightarrow\; D = 1.528\ \text{in}\\
> \text{(c)}\quad D^3 &= \frac{38(30)}{450} = 2.533 \;\Rightarrow\; D = 1.363\ \text{in}\\
> \text{(d)}\quad P &= \frac{D^3 N}{8.35\times10^5} = \frac{(55)^3(480)}{8.35\times10^5} = 95.6\ \text{kW}
> \end{aligned}
> $$
> Rounding up to the next sixteenth of an inch gives $1\tfrac{3}{4}$, $1\tfrac{9}{16}$ and $1\tfrac{3}{8}$ in.
>
> **Notes**
>
> - The three services differ only in the allowable stress (about 4000, 6000 and 8450 psi), so the diameters scale as the cube root of 80 : 53.5 : 38.
> - The lecture's board problem gives the same 55 mm shaft at 480 rpm an allowable stress of 59 MPa: $T = 59\pi(55)^3/16 = 1.927\times10^6$ N·mm and $P = 96.9$ kW. The code's own constant, 58.2 MPa, gives 95.6 kW. Expect answer choices built on either value.

> [!tip] Quick fact
> ASME allowable stresses: 112 MPa in tension and 56 MPa in shear without a keyway; 84 and 42 MPa with one.
> PSME Code: $P = D^3N/80$ main shaft, $D^3N/53.5$ line shaft, $D^3N/38$ short shaft (hp, in, rpm).

### E3. Shafts under twisting moment only

![[14.3-11-torsion-stress-solid-hollow.png|350]]
*Torsional shear stress grows linearly from the centre: solid shaft and hollow shaft. Mallare L03, slide 23.*

From the torsion equation with $r = d/2$:

$$
\frac{T}{J} = \frac{\tau}{r}, \qquad J = \frac{\pi}{32}d^4, \qquad T = \frac{\pi}{16}\,\tau\,d^3
$$

For a hollow shaft with $k = d_i/d_o$ and $r = d_o/2$:

$$
T = \frac{\pi}{16}\,\tau\left[\frac{d_o^4 - d_i^4}{d_o}\right] = \frac{\pi}{16}\,\tau\,d_o^3\left(1-k^4\right)
$$

Hollow shafts are used mainly in marine work. They are stronger per kilogram, and forging on a mandrel makes the material more homogeneous. A hollow shaft of the **same strength** as a solid shaft of the same material satisfies

$$
\frac{d_o^4 - d_i^4}{d_o} = d^3 \quad\text{or}\quad d_o^3(1-k^4) = d^3
$$

The torque comes from the power, or, for a belt drive, from the belt tensions:

$$
P = \frac{2\pi N T}{60} \;\Rightarrow\; T = \frac{60P}{2\pi N}, \qquad T = (T_1 - T_2)\,R
$$

with $T_1$ and $T_2$ the tight- and slack-side tensions and $R$ the pulley radius.

**Unit forms of the power equation** *(from both lecture decks)*. The same relation appears in three forms:

$$
\begin{aligned}
P &= 2\pi T N && P\ \text{in W},\ T\ \text{in N·m},\ N\ \text{in rev/s}\\
P &= \frac{T\,n}{9.549\times10^6} && P\ \text{in kW},\ T\ \text{in N·mm},\ n\ \text{in rpm}\\
P &= \frac{T\,n}{63\,025} && P\ \text{in hp},\ T\ \text{in in·lb},\ n\ \text{in rpm}
\end{aligned}
$$

The constant $9.549\times10^6 = 60\times10^6/(2\pi)$ carries the factor $60/(2\pi)$ that turns rpm into rad/s and the factor $10^6$ that turns N·mm·rad/s into kW. The force at a radius $r$, whether on a key at the shaft surface or at a gear's pitch circle, is $F = T/r = 2T/D$.

> [!warning] Title reversed in the shafts lecture, common errors slide
> One card on the slide is titled "N in rev/min, not rev/sec", but its text says the opposite, and the text is the correct version.
>
> > [!success] Correct method
> > In $P = 2\pi TN$, $N$ must be in **rev/s**: divide rpm by 60. Use rpm directly only in the forms that carry a constant, $Tn/(9.549\times10^6)$ and $Tn/63\,025$.

> [!example] Example 14.4. Line shaft sized in English and SI units
> **Problem.** A line shaft transmits 40 hp at 300 rpm with an allowable shear stress of 6000 psi. Find the diameter in inches. Then repeat in SI with 42 MPa (the ASME value with keyway).
>
> **Given**
>
> - $P = 40\ \text{hp}$, $N = 300\ \text{rpm}$, $\tau = 6000\ \text{psi}$ (about 41.4 MPa)
> - $1\ \text{hp} = 0.7457\ \text{kW}$
>
> **Solution**
> English units (board supplement):
> $$
> \begin{aligned}
> T &= \frac{63\,025\,P_{\text{hp}}}{N} = \frac{63\,025(40)}{300} = 8403\ \text{in·lb}\\
> &= \frac{33\,000(40)}{2\pi(300)} = 700.3\ \text{ft·lb}\\
> d &= \left(\frac{16T}{\pi\tau}\right)^{1/3} = \left(\frac{16(8403)}{\pi(6000)}\right)^{1/3} = 1.925\ \text{in, use } 2\ \text{in}
> \end{aligned}
> $$
> SI units:
> $$
> \begin{aligned}
> P &= 40(0.7457) = 29.83\ \text{kW}, \qquad T = \frac{60(29\,830)}{2\pi(300)} = 949.5\ \text{N·m}\\
> d &= \left(\frac{16(949\,500)}{\pi(42)}\right)^{1/3} = 48.6\ \text{mm}, \text{ use } 50\ \text{mm}
> \end{aligned}
> $$
>
> **Notes**
>
> - 63 025 goes with **in·lb** and 33 000 with **ft·lb** (and a $2\pi$). Confusing the two is the classic board trap.
> - The two answers agree: 1.925 in is 48.9 mm.

> [!example] Example 14.5. Hollow shaft of equal strength and the weight saved
> **Problem.** A solid shaft 80 mm in diameter is to be replaced by a hollow shaft of the same material and strength with $d_i/d_o = 0.6$. Find the hollow shaft dimensions and the ratio of its weight to the solid shaft's.
>
> **Given**
>
> - $d = 80\ \text{mm}$, $k = 0.6$, same material and length
>
> **Solution**
> $$
> \begin{aligned}
> d_o &= \frac{d}{(1-k^4)^{1/3}} = \frac{80}{(0.8704)^{1/3}} = \frac{80}{0.9548} = 83.8\ \text{mm}\\
> d_i &= 0.6(83.8) = 50.3\ \text{mm}\\
> \frac{W_H}{W_S} &= \frac{d_o^2 - d_i^2}{d^2} = \frac{(83.8)^2(1-0.36)}{80^2} = 0.702
> \end{aligned}
> $$
> The hollow shaft saves about 30 % of the weight for only a 5 % larger outside diameter.
>
> **Notes**
>
> - The material removed from the core carried little stress (Example 5.1), so strength falls much less than weight.
> - For the same strength, $d_o/d = (1-k^4)^{-1/3}$; memorise the form, not the number.

> [!example] Example 14.6. Torque and power of solid and hollow shafts (lecture exercises 1 and 2)
> **Problem.** (a) A 60 mm solid steel shaft has an allowable shear stress of 45 MPa. Find the maximum torque and the power it transmits at 400 rpm. (b) A hollow shaft of 100 mm outside and 60 mm inside diameter rotates at 300 rpm with an allowable shear stress of 55 MPa. Find the maximum power. *(Optional: these are exercises 1 and 2 of the shafts lecture.)*
>
> **Given**
>
> - (a) $D = 60\ \text{mm}$, $\tau = 45\ \text{MPa}$, $n = 400\ \text{rpm}$
> - (b) $D_o = 100\ \text{mm}$, $D_i = 60\ \text{mm}$, $\tau = 55\ \text{MPa}$, $n = 300\ \text{rpm}$
>
> **Solution**
> $$
> \begin{aligned}
> \text{(a)}\quad T &= \frac{\pi}{16}\,\tau D^3 = \frac{\pi}{16}(45)(60)^3 = 1.9085\times10^6\ \text{N·mm}\\
> P &= 2\pi T N = 2\pi(1.9085\ \text{kN·m})\left(\frac{400}{60}\ \text{rev/s}\right) = 79.9\ \text{kW}\\
> \text{(b)}\quad T &= \frac{\pi\,\tau\left(D_o^4 - D_i^4\right)}{16\,D_o} = \frac{\pi(55)\left(100^4 - 60^4\right)}{16(100)}\\
> &= 9.3996\times10^6\ \text{N·mm}\\
> P &= \frac{T\,n}{9.549\times10^6} = \frac{(9.3996\times10^6)(300)}{9.549\times10^6} = 295.3\ \text{kW}
> \end{aligned}
> $$
>
> **Notes**
>
> - Check (a) with the kW form: $(1.9085\times10^6)(400)/(9.549\times10^6) = 79.9$ kW. The two forms must agree.
> - The hollow shaft carries $1 - k^4 = 0.8704$ of the torque of a solid 100 mm shaft with $1 - k^2 = 0.64$ of its material.

> [!tip] Quick fact
> Hollow shaft of equal strength to a solid one: $d_o^3(1-k^4) = d^3$, with $k = d_i/d_o$.

### E4. Shafts under bending moment only

![[14.3-12-sfd-bmd-simply-supported.png|380]]
*Simply supported span with a central load P: shear force diagram (±P/2) and bending moment diagram (peak PL/4). Mallare L03, slide 29.*

From the bending equation with $I = \pi d^4/64$ and $y = d/2$:

$$
\frac{M}{I} = \frac{\sigma_b}{y} \;\Rightarrow\; M = \frac{\pi}{32}\,\sigma_b\,d^3
$$

and for a hollow shaft, with $I = \dfrac{\pi}{64}\left(d_o^4 - d_i^4\right) = \dfrac{\pi}{64}\,d_o^4(1-k^4)$ and $y = d_o/2$,

$$
M = \frac{\pi}{32}\,\sigma_b\,d_o^3\left(1-k^4\right)
$$

Axles are designed in this way, on bending alone.

> [!warning] Mislabelled formula in the shafts lecture, governing equations slide
> The lecture lists "Solid shaft, pure bending: $S_s = 32M/(\pi D^3)$". The expression is right, but $S_s$ is the symbol for shear stress, and pure bending produces a **normal** stress.
>
> > [!success] Correct formula
> > $\sigma_b = \dfrac{32M}{\pi D^3}$, a tensile or compressive stress, compared with an allowable **normal** stress. Shear enters only when a torque acts as well, through $\tau_{\max} = \dfrac{16}{\pi D^3}\sqrt{M^2 + T^2}$ (E5).

> [!example] Example 14.7. Railway wagon axle
> **Problem.** Each axle box of a wagon applies 40 kN to the axle at 120 mm outside the wheel centre lines. The wheels rest on the rails. Find the axle diameter between the wheels if the bending stress is not to exceed 90 MPa. What outside diameter would a hollow axle with $k = 0.5$ need?
>
> **Given**
>
> - $W = 40\,000\ \text{N}$ at each end, overhang $a = 120\ \text{mm}$
> - $\sigma_b = 90\ \text{MPa}$; hollow option $k = 0.5$
>
> **Solution**
> The rail reactions equal the axle-box loads, so between the wheels the axle is in **pure bending** with a constant moment:
> $$
> \begin{aligned}
> M &= W\,a = 40\,000(120) = 4.8\times10^6\ \text{N·mm}\\
> d &= \left(\frac{32M}{\pi\sigma_b}\right)^{1/3} = \left(\frac{32(4.8\times10^6)}{\pi(90)}\right)^{1/3} = 81.6\ \text{mm}, \text{ use } 90\ \text{mm}\\
> d_o &= \frac{81.6}{(1-0.5^4)^{1/3}} = \frac{81.6}{0.9787} = 83.4\ \text{mm}, \text{ use } 90\ \text{mm}
> \end{aligned}
> $$
>
> **Notes**
>
> - The moment is the same at every section between the wheels. Sketch the bending moment diagram before you trust any formula.
> - With the standard size of 90 mm, the actual stress is 67.1 MPa.

### E5. Shafts under combined twisting and bending

Two theories are used: the **maximum shear stress theory** (Guest) for ductile materials such as mild steel, and the **maximum normal stress theory** (Rankine) for brittle materials such as cast iron.

![[14.3-06-belt-drive-tensions.png|400]]
*Belt drive: the tight and slack side tensions T1 and T2 load the shaft sideways as well as turning it. Mallare L03, slide 8.*

![[14.3-07-gear-tooth-force-components.png|320]]
*Force between meshing gears: a tangential component (torque) and a radial component (bending). Mallare L03, slide 8.*

With $\tau = 16T/(\pi d^3)$ and $\sigma_b = 32M/(\pi d^3)$, the maximum shear stress is

$$
\tau_{\max} = \frac{1}{2}\sqrt{\sigma_b^2 + 4\tau^2} = \frac{1}{2}\sqrt{\left(\frac{32M}{\pi d^3}\right)^2 + 4\left(\frac{16T}{\pi d^3}\right)^2} = \frac{16}{\pi d^3}\sqrt{M^2+T^2}
$$

The shafts lecture writes this result as $S_{s\max} = 16\sqrt{M^2+T^2}/(\pi D^3)$. The quantity $\sqrt{M^2+T^2}$ is the **equivalent twisting moment**, the torque that alone would produce the same maximum shear stress:

$$
T_e = \sqrt{M^2+T^2} = \frac{\pi}{16}\,\tau\,d^3
$$

The maximum normal stress is

$$
\sigma_{b(\max)} = \frac{1}{2}\sigma_b + \frac{1}{2}\sqrt{\sigma_b^2 + 4\tau^2} = \frac{32}{\pi d^3}\left[\frac{1}{2}\left(M + \sqrt{M^2+T^2}\right)\right]
$$

and the bracket is the **equivalent bending moment**, the moment that alone would produce the same maximum normal stress:

$$
M_e = \frac{1}{2}\left(M + \sqrt{M^2+T^2}\right) = \frac{1}{2}\left(M + T_e\right) = \frac{\pi}{32}\,\sigma_b\,d^3
$$

For a hollow shaft:

$$
\begin{aligned}
T_e &= \sqrt{M^2+T^2} = \frac{\pi}{16}\,\tau\,d_o^3\left(1-k^4\right)\\
M_e &= \frac{1}{2}\left(M + \sqrt{M^2+T^2}\right) = \frac{\pi}{32}\,\sigma_b\,d_o^3\left(1-k^4\right)
\end{aligned}
$$

The chapter recommends finding the diameter by **both** theories and adopting the **larger**.

*Status:* exact consequences of the two theories for a circular shaft with a bending moment and torque at the same section.

**Loads that appear in shaft problems** (used in the chapter's examples):

$$
F_t = \frac{2T}{D}, \qquad W = \frac{F_t}{\cos\alpha}, \qquad W\cos\alpha = F_t, \qquad W\sin\alpha = F_t\tan\alpha
$$

for a spur gear of pitch diameter $D$ (with $D = z\,m$, teeth times module) and pressure angle $\alpha$; the belt tension ratio

$$
2.3\log\left(\frac{T_1}{T_2}\right) = \mu\,\theta \qquad \left(\text{that is, } \frac{T_1}{T_2} = e^{\mu\theta}\right)
$$

with the angle of lap $\theta$ in radians; the total pull on the shaft from a belt, $T_1 + T_2$ (plus the pulley weight where it acts in the same direction); and, when loads act in two planes, the resultant bending moment at each section

$$
M = \sqrt{M_V^2 + M_H^2}
$$

> [!example] Example 14.8. Diameter by both theories
> **Problem.** A solid shaft carries a bending moment of 2.5 kN·m and a torque of 4 kN·m. The material has an ultimate tensile strength of 650 MPa and an ultimate shear strength of 480 MPa; use a factor of safety of 6. Find the diameter.
>
> **Given**
>
> - $M = 2.5\times10^6\ \text{N·mm}$, $T = 4\times10^6\ \text{N·mm}$
> - $\sigma_b = 650/6 = 108.3\ \text{MPa}$, $\tau = 480/6 = 80\ \text{MPa}$
>
> **Solution**
> $$
> \begin{aligned}
> T_e &= \sqrt{2.5^2 + 4^2} = 4.717\ \text{kN·m}\\
> d &= \left(\frac{16(4.717\times10^6)}{\pi(80)}\right)^{1/3} = 67.0\ \text{mm}\\
> M_e &= \tfrac{1}{2}(2.5 + 4.717) = 3.608\ \text{kN·m}\\
> d &= \left(\frac{32(3.608\times10^6)}{\pi(108.3)}\right)^{1/3} = 69.7\ \text{mm}
> \end{aligned}
> $$
> Take the larger: $d = 70$ mm.
>
> **Notes**
>
> - Use each equivalent moment with its **own** allowable stress: $T_e$ with $\tau$, $M_e$ with $\sigma_b$.
> - $M_e$ is always at least $T_e/2$ and at least $M$; if $M = 0$, $M_e = T/2$.

> [!example] Example 14.9. Shaft carrying a spur gear at mid-span
> **Problem.** A shaft transmits 12 kW at 480 rpm through a 20° spur gear of 200 mm pitch diameter mounted midway between bearings 300 mm apart. The allowable shear stress is 50 MPa. Find the shaft diameter.
>
> **Given**
>
> - $P = 12\times10^3\ \text{W}$, $N = 480\ \text{rpm}$, $D = 200\ \text{mm}$, $\alpha = 20°$
> - Span $L = 300\ \text{mm}$, gear at mid-span; $\tau = 50\ \text{MPa}$
>
> **Solution**
> $$
> \begin{aligned}
> T &= \frac{60P}{2\pi N} = 238.7\ \text{N·m}, \qquad F_t = \frac{2T}{D} = \frac{2(238.7)}{0.2} = 2387\ \text{N}\\
> W &= \frac{F_t}{\cos 20°} = \frac{2387}{0.9397} = 2541\ \text{N}\\
> M &= \frac{W\,L}{4} = \frac{2541(0.3)}{4} = 190.5\ \text{N·m}\\
> T_e &= \sqrt{190.5^2 + 238.7^2} = 305.4\ \text{N·m}\\
> d &= \left(\frac{16(305\,400)}{\pi(50)}\right)^{1/3} = 31.4\ \text{mm}, \text{ use } 35\ \text{mm}
> \end{aligned}
> $$
>
> **Notes**
>
> - The bending load is the full tooth load $W$, not just the tangential component; the radial component $F_t\tan\alpha = 869$ N also bends the shaft.
> - Always work out the torque first; the gear and belt forces follow from it.

> [!example] Example 14.10. Overhung pulley with a vertical belt
> **Problem.** A 500 mm pulley weighing 400 N overhangs its bearing by 200 mm. It is driven by a belt from a motor directly below, with an angle of lap of 180° and $\mu = 0.3$, and transmits 7.5 kW at 360 rpm. The allowable shear stress is 42 MPa. Find the shaft diameter.
>
> **Given**
>
> - $D = 500\ \text{mm}$ ($R = 0.25\ \text{m}$), $W_p = 400\ \text{N}$, overhang $0.2\ \text{m}$
> - $\theta = \pi$, $\mu = 0.3$, $P = 7.5\ \text{kW}$, $N = 360\ \text{rpm}$, $\tau = 42\ \text{MPa}$
>
> **Solution**
> $$
> \begin{aligned}
> T &= \frac{60P}{2\pi N} = 198.9\ \text{N·m}, \qquad T_1 - T_2 = \frac{T}{R} = \frac{198.9}{0.25} = 795.8\ \text{N}\\
> \frac{T_1}{T_2} &= e^{\mu\theta} = e^{0.3\pi} = 2.566\\
> T_2 &= \frac{795.8}{2.566-1} = 508.1\ \text{N}, \qquad T_1 = 1303.8\ \text{N}\\
> W_{\text{total}} &= T_1 + T_2 + W_p = 1303.8 + 508.1 + 400 = 2211.9\ \text{N}\\
> M &= 2211.9(0.2) = 442.4\ \text{N·m}\\
> T_e &= \sqrt{442.4^2 + 198.9^2} = 485.1\ \text{N·m}\\
> d &= \left(\frac{16(485\,100)}{\pi(42)}\right)^{1/3} = 38.9\ \text{mm}, \text{ use } 40\ \text{mm}
> \end{aligned}
> $$
>
> **Notes**
>
> - The book writes the belt law as $2.3\log(T_1/T_2) = \mu\theta$; with 2.3 in place of 2.3026 it gives 2.569 instead of 2.566, a negligible difference.
> - The belt pulls **both** tensions downward, and the weight adds to them because the drive is vertical.

> [!example] Example 14.11. Gear and pulley loading the shaft in two planes
> **Problem.** A shaft runs in bearings A and B, 900 mm apart, and transmits 15 kW at 400 rpm. A 20° spur gear C of 300 mm pitch diameter, 250 mm from A, receives the power; the tangential force on it acts vertically downward. A pulley D of 450 mm diameter and weight 800 N, 200 mm from B, delivers the power through a horizontal belt with $T_1/T_2 = 2.5$. The radial force on the gear and the belt pull act horizontally in the same direction. Allowable stresses: 45 MPa in shear and 80 MPa in bending. Find the maximum bending moment and the diameter.
>
> **Given**
>
> - $AB = 0.9\ \text{m}$, $AC = 0.25\ \text{m}$, $AD = 0.70\ \text{m}$
> - $R_C = 0.15\ \text{m}$, $R_D = 0.225\ \text{m}$, $W_D = 800\ \text{N}$, $T_1/T_2 = 2.5$
> - $P = 15\ \text{kW}$, $N = 400\ \text{rpm}$, $\tau = 45\ \text{MPa}$, $\sigma_b = 80\ \text{MPa}$
>
> **Solution**
> Forces:
> $$
> \begin{aligned}
> T &= \frac{60P}{2\pi N} = 358.1\ \text{N·m}\\
> \text{gear C:}\quad F_t &= \frac{358.1}{0.15} = 2387.3\ \text{N (vertical)}\\
> F_r &= 2387.3\tan 20° = 868.9\ \text{N (horizontal)}\\
> \text{pulley D:}\quad T_1 - T_2 &= \frac{358.1}{0.225} = 1591.5\ \text{N}\\
> T_2 &= \frac{1591.5}{1.5} = 1061.0\ \text{N}, \qquad T_1 = 2652.6\ \text{N}\\
> \text{horizontal at D} &= 3713.6\ \text{N}, \qquad \text{vertical at D} = 800\ \text{N}
> \end{aligned}
> $$
> Vertical plane:
> $$
> \begin{aligned}
> R_{BV} &= \frac{2387.3(0.25) + 800(0.70)}{0.9} = 1285.4\ \text{N}\\
> R_{AV} &= 3187.32 - 1285.37 = 1902.0\ \text{N}\\
> M_{CV} &= 1902.0(0.25) = 475.5\ \text{N·m}, \qquad M_{DV} = 1285.4(0.20) = 257.1\ \text{N·m}
> \end{aligned}
> $$
> Horizontal plane:
> $$
> \begin{aligned}
> R_{BH} &= \frac{868.9(0.25) + 3713.6(0.70)}{0.9} = 3129.7\ \text{N}\\
> R_{AH} &= 4582.5 - 3129.7 = 1452.8\ \text{N}\\
> M_{CH} &= 1452.8(0.25) = 363.2\ \text{N·m}, \qquad M_{DH} = 3129.7(0.20) = 625.9\ \text{N·m}
> \end{aligned}
> $$
> Resultants:
> $$
> \begin{aligned}
> M_C &= \sqrt{475.5^2 + 363.2^2} = 598.3\ \text{N·m}\\
> M_D &= \sqrt{257.1^2 + 625.9^2} = 676.7\ \text{N·m}
> \end{aligned}
> $$
> The maximum is at D: $M = 676.7$ N·m.
> $$
> \begin{aligned}
> T_e &= \sqrt{676.7^2 + 358.1^2} = 765.6\ \text{N·m}\\
> d &= \left(\frac{16(765\,600)}{\pi(45)}\right)^{1/3} = 44.3\ \text{mm}\\
> M_e &= \tfrac{1}{2}(676.7 + 765.6) = 721.1\ \text{N·m}\\
> d &= \left(\frac{32(721\,100)}{\pi(80)}\right)^{1/3} = 45.1\ \text{mm}
> \end{aligned}
> $$
> Take $d = 50$ mm (next standard size).
>
> **Notes**
>
> - Never add the vertical and horizontal moments arithmetically; combine them as vectors at each section, then pick the largest.
> - The torque acts only between C and D. Here both candidate sections lie at the ends of that span, so both see the full torque.

> [!tip] Quick fact
> $T_e = \sqrt{M^2 + T^2}$ and $M_e = \tfrac12(M + T_e)$. Compute the diameter from each and use the larger.

### E6. Shafts under fluctuating loads

Line shafts and counter shafts carry fluctuating torque and bending, so the computed moments are multiplied by **combined shock and fatigue factors**:

$$
T_e = \sqrt{\left(K_m M\right)^2 + \left(K_t T\right)^2}, \qquad M_e = \frac{1}{2}\left[K_m M + \sqrt{\left(K_m M\right)^2 + \left(K_t T\right)^2}\right]
$$

where $K_m$ is the factor for bending and $K_t$ the factor for torsion.

**Table 14.2. Recommended $K_m$ and $K_t$** *(rule values)*

| Nature of load | $K_m$ | $K_t$ |
|---|---|---|
| Stationary shaft, gradually applied load | 1.0 | 1.0 |
| Stationary shaft, suddenly applied load | 1.5 to 2.0 | 1.5 to 2.0 |
| Rotating shaft, gradually applied or steady load | 1.5 | 1.0 |
| Rotating shaft, suddenly applied load, minor shocks only | 1.5 to 2.0 | 1.5 to 2.0 |
| Rotating shaft, suddenly applied load, heavy shocks | 2.0 to 3.0 | 1.5 to 3.0 |

> [!warning] Misprint in the chapter, Art. 14.12
> The first printing of the equivalent twisting moment reads $(K_t + T)$. It is $(K_t \times T)$, as every worked example uses.
>
> > [!success] Correct formula
> > Each factor multiplies its own moment, $K_m$ the bending moment and $K_t$ the torque:
> > $$
> > \begin{aligned}
> > T_e &= \sqrt{\left(K_m M\right)^2 + \left(K_t T\right)^2}\\
> > M_e &= \frac{1}{2}\left[K_m M + \sqrt{\left(K_m M\right)^2 + \left(K_t T\right)^2}\right]
> > \end{aligned}
> > $$
> > Take $K_m$ and $K_t$ from Table 14.2 for the nature of the load.

Note that even a steady load on a **rotating** shaft takes $K_m = 1.5$: every fibre sees reversed bending as the shaft turns.

> [!example] Example 14.12. The shaft of Example 14.11 with shock loading
> **Problem.** The shaft of Example 14.11 is subjected to suddenly applied loads with minor shocks. Taking $K_m = 1.75$ and $K_t = 1.25$, find the new diameter.
>
> **Given**
>
> - $M = 676.7\ \text{N·m}$, $T = 358.1\ \text{N·m}$ (from Example 14.11)
> - $K_m = 1.75$, $K_t = 1.25$; $\tau = 45\ \text{MPa}$, $\sigma_b = 80\ \text{MPa}$
>
> **Solution**
> $$
> \begin{aligned}
> K_m M &= 1184.2\ \text{N·m}, \qquad K_t T = 447.6\ \text{N·m}\\
> T_e &= \sqrt{1184.2^2 + 447.6^2} = 1266.0\ \text{N·m}\\
> d &= \left(\frac{16(1\,266\,000)}{\pi(45)}\right)^{1/3} = 52.3\ \text{mm}\\
> M_e &= \tfrac{1}{2}(1184.2 + 1266.0) = 1225.1\ \text{N·m}\\
> d &= \left(\frac{32(1\,225\,100)}{\pi(80)}\right)^{1/3} = 53.8\ \text{mm}
> \end{aligned}
> $$
> Take $d = 55$ mm.
>
> **Notes**
>
> - Choose the factors from Table 14.2 by asking two questions: is the shaft rotating, and how is the load applied?
> - The factors multiply the moments, not the stresses, and they go **inside** the square root.

> [!tip] Quick fact
> Fluctuating loads: $T_e = \sqrt{(K_mM)^2 + (K_tT)^2}$, $M_e = \tfrac12[K_mM + T_e]$, with $K_m$ and $K_t$ from Table 14.2.

### E7. Shafts under axial load with torsion and bending

Propeller shafts of ships and worm-gear shafts carry an axial load $F$ as well. Its stress adds to the bending stress:

![[14.3-17-axial-and-torsional-stress.png|420]]
*Axial load gives σ = P/A; torque gives τ = Tρ/J, growing towards the surface. Mallare L03, slide 37.*

$$
\begin{aligned}
\sigma_b &= \frac{M\,y}{I} = \frac{32M}{\pi d^3}\\
\sigma_{\text{axial}} &= \frac{4F}{\pi d^2} && \text{(solid)}\\
\sigma_{\text{axial}} &= \frac{F}{\tfrac{\pi}{4}\left(d_o^2-d_i^2\right)} = \frac{4F}{\pi d_o^2\left(1-k^2\right)} && \text{(hollow)}
\end{aligned}
$$

For a solid shaft the resultant normal stress can be written with an **equivalent bending moment** $M_1$:

$$
\sigma_1 = \frac{32M}{\pi d^3} + \frac{4F}{\pi d^2} = \frac{32}{\pi d^3}\left(M + \frac{F\,d}{8}\right) = \frac{32M_1}{\pi d^3}, \qquad M_1 = M + \frac{F\,d}{8}
$$

and for a hollow shaft,

$$
\begin{aligned}
\sigma_1 &= \frac{32}{\pi d_o^3\left(1-k^4\right)}\left[M + \frac{F\,d_o\left(1+k^2\right)}{8}\right] = \frac{32M_1}{\pi d_o^3\left(1-k^4\right)}\\
M_1 &= M + \frac{F\,d_o\left(1+k^2\right)}{8}
\end{aligned}
$$

**Column factor.** For long, slender shafts in **compression**, the axial stress is multiplied by a column factor $\alpha$:

$$
\sigma_c = \frac{\alpha\,4F}{\pi d^2} \;\;\text{(solid)}, \qquad \sigma_c = \frac{\alpha\,4F}{\pi d_o^2\left(1-k^2\right)} \;\;\text{(hollow)}
$$

$$
\alpha = \frac{1}{1 - 0.0044\,(L/K)} \quad\text{for } L/K < 115, \qquad \alpha = \frac{\sigma_y\,(L/K)^2}{C\,\pi^2\,E} \quad\text{for } L/K > 115
$$

where $L$ is the length between bearings, $K$ the least radius of gyration, $\sigma_y$ the compressive yield stress, and $C$ the Euler end-fixity coefficient: $C = 1$ for hinged ends, $2.25$ for fixed ends, $1.6$ for ends partly restrained as in bearings. For a **tensile** axial load, $\alpha = 1$. The second expression is Euler's formula for long columns.

For a hollow circular shaft, the radius of gyration simplifies neatly:

$$
K = \sqrt{\frac{I}{A}} = \sqrt{\frac{\tfrac{\pi}{64}\left(d_o^4-d_i^4\right)}{\tfrac{\pi}{4}\left(d_o^2-d_i^2\right)}} = \frac{\sqrt{d_o^2 + d_i^2}}{4}
$$

**General design equations** for a hollow shaft with fluctuating torsion and bending and an axial load (for a solid shaft put $k = 0$ and $d_o = d$; with no axial load put $F = 0$):

$$
\begin{aligned}
T_e &= \sqrt{\left[K_m M + \frac{\alpha F d_o\left(1+k^2\right)}{8}\right]^2 + \left(K_t T\right)^2}\\
&= \frac{\pi}{16}\,\tau\,d_o^3\left(1-k^4\right)
\end{aligned}
$$

$$
\begin{aligned}
M_e &= \frac{1}{2}\left[K_m M + \frac{\alpha F d_o\left(1+k^2\right)}{8} + \sqrt{\left\{K_m M + \frac{\alpha F d_o\left(1+k^2\right)}{8}\right\}^2 + \left(K_t T\right)^2}\right]\\
&= \frac{\pi}{32}\,\sigma_b\,d_o^3\left(1-k^4\right)
\end{aligned}
$$

*Status:* the stress combination is exact; the column factor for $L/K < 115$ and the $K_m$, $K_t$ values are empirical.

> [!warning] Thrust left out in the shafts lecture, advanced problem
> The lecture's marine shaft (15 000 hp at 300 rpm, 150 000 lb propeller thrust, 14 in hollow shaft, 7500 psi) finds the bore from torsion alone, $D_i = 9.59$ in, and never uses the thrust. Its other answers also come from torsion: $T = 262\,606$ ft·lb, an equivalent solid shaft of 12.89 in, and 37.3 % of the weight saved.
>
> > [!success] Correct method
> > A thrust adds an axial stress, which must be combined with the torsional stress. With the lecture's bore, $A = \tfrac{\pi}{4}(14^2 - 9.59^2) = 81.7\ \text{in}^2$ and $\sigma = 150\,000/81.7 = 1836$ psi, so
> > $$
> > \tau_{\max} = \sqrt{\left(\frac{\sigma}{2}\right)^2 + \tau^2} = \sqrt{918^2 + 7500^2} = 7556\ \text{psi}
> > $$
> > which is slightly above the limit. Keeping $\tau_{\max}$ at 7500 psi calls for a bore of about 9.53 in. If a board item clearly asks for torsion only, give 9.59 in, and remember that a design check includes the thrust (and, for a long shaft in compression, the column factor).

> [!example] Example 14.13. Worm shaft with axial thrust
> **Problem.** A solid worm shaft carries a bending moment of 400 N·m, a steady torque of 250 N·m and a tensile axial thrust of 8 kN. The shaft rotates with gradually applied loads, and the allowable shear stress is 50 MPa. Find the diameter.
>
> **Given**
>
> - $M = 400\ \text{N·m}$, $T = 250\ \text{N·m}$, $F = 8000\ \text{N}$ (tension, so $\alpha = 1$)
> - Rotating, gradual load: $K_m = 1.5$, $K_t = 1.0$; $\tau = 50\ \text{MPa}$; solid, $k = 0$
>
> **Solution**
> The axial term depends on $d$, so iterate. Without it:
> $$
> \begin{aligned}
> T_e &= \sqrt{(1.5\times400)^2 + 250^2} = 650\ \text{N·m}\\
> d &= \left(\frac{16(650\,000)}{\pi(50)}\right)^{1/3} = 40.5\ \text{mm}
> \end{aligned}
> $$
> With it, at $d = 41.2$ mm: $F d/8 = 8000(0.0412)/8 = 41.2$ N·m, so
> $$
> \begin{aligned}
> T_e &= \sqrt{(600 + 41.2)^2 + 250^2} = 688.2\ \text{N·m}\\
> d &= \left(\frac{16(688\,200)}{\pi(50)}\right)^{1/3} = 41.2\ \text{mm}
> \end{aligned}
> $$
> which is self-consistent. Take $d = 45$ mm. Check: $T_e = \sqrt{(600+45)^2+250^2} = 691.8$ N·m and $\tau = 16(691\,800)/[\pi(45)^3] = 38.7$ MPa.
>
> **Notes**
>
> - Start the iteration from the diameter found without the axial load; it converges in one or two steps.
> - Check of the $M_1$ form: at $d = 45$ mm, $32(445\,000)/[\pi(45)^3] = 49.7$ MPa equals $32(400\,000)/[\pi(45)^3] + 4(8000)/[\pi(45)^2]$.

> [!example] Example 14.14. Hollow propeller shaft with compressive thrust
> **Problem.** A hollow propeller shaft, 400 mm outside and 240 mm inside diameter, runs in bearings 5 m apart. It transmits 4000 kW at 200 rpm against a propeller thrust of 400 kN, and its own weight is 50 kN. Assuming gradually applied loads, find the maximum shear stress, the corresponding maximum normal stress, and the angle of twist between bearings. Take $G = 84$ GPa.
>
> **Given**
>
> - $d_o = 0.4\ \text{m}$, $d_i = 0.24\ \text{m}$, $k = 0.6$, $L = 5\ \text{m}$
> - $P = 4\times10^6\ \text{W}$, $N = 200\ \text{rpm}$, $F = 400\ \text{kN}$ (compression), $W = 50\ \text{kN}$ (uniformly distributed)
> - $K_m = 1.5$, $K_t = 1.0$, $G = 84\times10^9\ \text{N/m}^2$
>
> **Solution**
> $$
> \begin{aligned}
> T &= \frac{60P}{2\pi N} = 190\,990\ \text{N·m}\\
> M &= \frac{W L}{8} = \frac{50\,000(5)}{8} = 31\,250\ \text{N·m}\\
> K &= \frac{\sqrt{0.4^2 + 0.24^2}}{4} = 0.1166\ \text{m}, \qquad \frac{L}{K} = 42.9 < 115\\
> \alpha &= \frac{1}{1 - 0.0044(42.9)} = 1.233\\
> \frac{\alpha F d_o(1+k^2)}{8} &= \frac{1.233(400\,000)(0.4)(1.36)}{8} = 33\,520\ \text{N·m}\\
> K_m M + 33\,520 &= 46\,880 + 33\,520 = 80\,400\ \text{N·m}\\
> T_e &= \sqrt{80\,400^2 + 190\,990^2} = 207\,220\ \text{N·m}\\
> \tau &= \frac{16\,T_e}{\pi d_o^3(1-k^4)} = \frac{16(207\,220)}{\pi(0.064)(0.8704)}\\
> &= 18.9\times10^6\ \text{N/m}^2 = 18.9\ \text{MPa}\\
> M_e &= \tfrac{1}{2}(80\,400 + 207\,220) = 143\,810\ \text{N·m}\\
> \sigma &= \frac{32\,M_e}{\pi d_o^3(1-k^4)} = 26.3\ \text{MPa}\\
> J &= \frac{\pi}{32}(0.4^4 - 0.24^4) = 2.188\times10^{-3}\ \text{m}^4\\
> \theta &= \frac{T L}{G J} = \frac{190\,990(5)}{84\times10^9(2.188\times10^{-3})}\\
> &= 0.00520\ \text{rad} = 0.30°
> \end{aligned}
> $$
>
> **Notes**
>
> - The shaft's own weight is a uniformly distributed load, so $M = WL/8$, not $WL/4$.
> - The twist uses the actual torque $T$, not $T_e$ or $K_t T$: $T_e$ is a strength device, not a load.

> [!tip] Quick fact
> Axial load on a solid shaft: $M_1 = M + Fd/8$. The column factor $\alpha$ applies only to a compressive $F$.

### E8. Design of shafts on the basis of rigidity

**Torsional rigidity** matters where timing or accuracy depends on the twist, as in the camshaft of an I.C. engine.

![[14.3-39-angle-of-twist-on-shaft-length.png|520]]
*Angle of twist: with one end fixed, the torque $T$ turns the line A-B drawn along the surface of a length $L$ to A-B', and the free end rotates through $\theta = TL/(JG)$, in radians. Mallare L03, slide 88.*

$$
\frac{T}{J} = \frac{G\,\theta}{L}, \qquad \theta = \frac{T\,L}{J\,G}, \qquad J = \frac{\pi}{32}d^4 \;\text{(solid)}, \qquad J = \frac{\pi}{32}\left(d_o^4 - d_i^4\right) \;\text{(hollow)}
$$

with $\theta$ in radians. Limits used in practice *(rule values)*:

- camshafts: not more than **0.25° per metre**;
- line or transmission shafts: **2.5° to 3° per metre** may be used as a limiting value;
- the most widely used limit: **1° in a length of 20 diameters**;
- line shafting in English units *(from the shafts lecture; also quoted in Machinery's Handbook)*: **0.08° per foot** of length, about 0.26° per metre.

**Lateral rigidity** matters for transmission shafting and high-speed shafts, where small deflections create large out-of-balance forces, and for keeping bearing clearances and gear-tooth alignment. For a uniform shaft, use the standard beam deflection formulae; for a stepped shaft, integrate the elastic curve:

$$
\frac{d^2y}{dx^2} = \frac{M}{E\,I}
$$

**Modulus of rigidity.** Sources differ. This chapter's examples use $G = 80$ to 84 GPa; Philippine reviewers often take $12\times10^6$ psi, about 83 GPa, which is the value the shafts lecture uses. Use the value the problem gives.

> [!warning] Arithmetic slip in the shafts lecture, intermediate problem
> For the 500 hp, 250 rpm shaft (10 000 psi, 1° in 20 diameters, $G = 13\times10^6$ psi), the lecture reports $D = 4.85$ in from the twist condition. The condition gives 4.84 in.
>
> > [!success] Correct value
> > With $L = 20D$, $\theta = \pi/180$ and $T = 126\,050$ in·lb:
> > $$
> > \begin{aligned}
> > D^3 &= \frac{T(20)(32)(180)}{\pi^2 G} = \frac{126\,050(640)(180)}{\pi^2\left(13\times10^6\right)}\\
> > &= 113.2\ \text{in}^3 \;\Rightarrow\; D = 4.84\ \text{in}
> > \end{aligned}
> > $$
> > The conclusion stands: the twist condition governs over the 4.00 in strength size, and the lecture's choice of $4\tfrac{7}{8}$ in is still the next size up.

> [!example] Example 14.15. Torsional and lateral rigidity
> **Problem.** (a) A steel spindle transmits 3 kW at 600 rpm with twist limited to 0.25° per metre. Find the diameter and the resulting shear stress. (b) A steel line shaft carries 1.4 kN·m with twist limited to 1° in 20 diameters. Find the diameter. (c) A 50 mm steel shaft is simply supported over 800 mm and carries a central load of 3 kN. Find the mid-span deflection from the elastic curve. Take $G = 80$ GPa and $E = 200$ GPa.
>
> **Given**
>
> - (a) $P = 3\ \text{kW}$, $N = 600\ \text{rpm}$, $\theta/L = 0.25°/\text{m}$
> - (b) $T = 1.4\times10^6\ \text{N·mm}$, $\theta = 1°$ over $L = 20d$
> - (c) $d = 50\ \text{mm}$, $L = 800\ \text{mm}$, $W = 3000\ \text{N}$
>
> **Solution**
> (a)
> $$
> \begin{aligned}
> T &= \frac{60(3000)}{2\pi(600)} = 47.75\ \text{N·m} = 47\,750\ \text{N·mm}\\
> \frac{\theta}{L} &= \frac{0.25\pi/180}{1000} = 4.363\times10^{-6}\ \text{rad/mm}\\
> J &= \frac{T}{G\,(\theta/L)} = \frac{47\,750}{80\,000(4.363\times10^{-6})} = 136\,800\ \text{mm}^4\\
> d &= \left(\frac{32J}{\pi}\right)^{1/4} = 34.4\ \text{mm}, \text{ use } 35\ \text{mm}; \qquad \tau = \frac{16(47\,750)}{\pi(35)^3} = 5.7\ \text{MPa}
> \end{aligned}
> $$
> (b) With $L = 20d$ and $J = \pi d^4/32$:
> $$
> \begin{aligned}
> \frac{\pi}{180} &= \frac{T(20d)(32)}{G\,\pi d^4} \;\Rightarrow\; d^3 = \frac{640\,T(180)}{G\,\pi^2}\\
> d^3 &= \frac{640(1.4\times10^6)(180)}{80\,000\,\pi^2} = 204\,300 \;\Rightarrow\; d = 58.9\ \text{mm, use } 60\ \text{mm}
> \end{aligned}
> $$
> (c) Take $y$ upward and $M$ positive when sagging. For $0 \le x \le L/2$, $M = Wx/2$:
> $$
> \begin{aligned}
> EI\,y'' &= \frac{Wx}{2}\\
> EI\,y' &= \frac{Wx^2}{4} - \frac{WL^2}{16} \qquad (y' = 0 \text{ at } x = L/2)\\
> EI\,y &= \frac{Wx^3}{12} - \frac{WL^2 x}{16} \qquad (y = 0 \text{ at } x = 0)\\
> y\left(\tfrac{L}{2}\right) &= -\frac{WL^3}{48\,EI}\\
> I &= \frac{\pi}{64}(50)^4 = 306\,800\ \text{mm}^4\\
> \delta &= \frac{3000(800)^3}{48(200\,000)(306\,800)} = 0.52\ \text{mm (downward)}
> \end{aligned}
> $$
>
> **Notes**
>
> - In (a) the stress is tiny: rigidity, not strength, sizes a camshaft or spindle.
> - Rule (b) is a stress limit. Since $\theta/L = 2\tau/(G d)$, "1° in 20d" means $\tau = G(\pi/180)/40 = 34.9$ MPa for $G = 80$ GPa, whatever the diameter.

> [!example] Example 14.16. Hollow versus solid shafts
> **Problem.** (a) Compare the weight, strength and torsional stiffness of a hollow shaft with those of a solid shaft of the **same outside diameter**, when $d_i = d_o/2$. (b) Compare the strength and stiffness when the two shafts have the **same weight** instead.
>
> **Given**
>
> - $k = 0.5$; same material and length
>
> **Solution**
> (a) With $d_o = d$:
> $$
> \begin{aligned}
> \frac{W_H}{W_S} &= \frac{d_o^2 - d_i^2}{d^2} = 1-k^2 = 0.75\\
> \frac{T_H}{T_S} &= \frac{d_o^3(1-k^4)}{d^3} = 1-k^4 = 0.9375\\
> \frac{S_H}{S_S} &= \frac{GJ_H/L}{GJ_S/L} = 1-k^4 = 0.9375
> \end{aligned}
> $$
> (b) Equal weight means $d^2 = d_o^2(1-k^2)$, so $d_o/d = 1/\sqrt{0.75} = 1.155$:
> $$
> \begin{aligned}
> \frac{T_H}{T_S} &= \frac{1-k^4}{(1-k^2)^{3/2}} = \frac{1+k^2}{\sqrt{1-k^2}} = 1.443\\
> \frac{S_H}{S_S} &= \frac{1-k^4}{(1-k^2)^2} = \frac{1+k^2}{1-k^2} = 1.667
> \end{aligned}
> $$
>
> **Notes**
>
> - Removing the core costs 25 % of the weight but only 6 % of the strength and stiffness.
> - For equal weight the hollow shaft is 44 % stronger and 67 % stiffer. That is the answer to "why are hollow shafts preferred" in marine and aircraft work.

> [!example] Example 14.17. Strength first, then twist (lecture exercise 3)
> **Problem.** A solid shaft transmits 250 kW at 200 rpm and carries a pulley that produces a bending moment of 1.8 kN·m at the same section. With an allowable maximum shear stress of 60 MPa, find the diameter, round it to a standard size, and check the twist over a 2 m length against a 0.25° limit, with $G = 83$ GPa. *(Optional: exercise 3 of the shafts lecture.)*
>
> **Given**
>
> - $P = 250\times10^3\ \text{W}$, $N = 200\ \text{rpm}$, $M = 1.8\times10^6\ \text{N·mm}$
> - $\tau = 60\ \text{MPa}$, the lecture's "allowable combined stress", read as the maximum shear stress
> - $L = 2000\ \text{mm}$, $\theta_{\text{allow}} = 0.25°$, $G = 83\,000\ \text{MPa}$
>
> **Solution**
> Strength:
> $$
> \begin{aligned}
> T &= \frac{60P}{2\pi N} = 11\,937\ \text{N·m}\\
> T_e &= \sqrt{1.8^2 + 11.937^2} = 12.072\ \text{kN·m}\\
> D &= \left(\frac{16(12.072\times10^6)}{\pi(60)}\right)^{1/3} = 100.8\ \text{mm, use } 110\ \text{mm}
> \end{aligned}
> $$
> Twist of the 110 mm shaft:
> $$
> \begin{aligned}
> J &= \frac{\pi}{32}(110)^4 = 1.4374\times10^7\ \text{mm}^4\\
> \theta &= \frac{T\,L}{J\,G} = \frac{(11.937\times10^6)(2000)}{(1.4374\times10^7)(83\,000)}\\
> &= 0.0200\ \text{rad} = 1.15°
> \end{aligned}
> $$
> That is far above 0.25°, so rigidity governs:
> $$
> \begin{aligned}
> J &= \frac{T\,L}{G\,\theta} = \frac{(11.937\times10^6)(2000)}{83\,000\,(0.25\pi/180)}\\
> &= 6.592\times10^7\ \text{mm}^4\\
> D &= \left(\frac{32\,J}{\pi}\right)^{1/4} = 161.0\ \text{mm, use } 180\ \text{mm}
> \end{aligned}
> $$
> With $D = 180$ mm the twist is 0.16° and the shear stress 10.5 MPa.
>
> **Notes**
>
> - If the limit is read as 0.25° **per metre** (0.5° over 2 m), the twist condition gives 135.4 mm, and 140 mm is used. Rigidity governs either way.
> - If "combined stress" is read as a normal stress, $M_e = \tfrac{1}{2}(1.8 + 12.072) = 6.94$ kN·m gives 105.6 mm; the standard size is again 110 mm.

> [!example] Example 14.18. Line shaft by stress and by 0.08° per foot (lecture group activity)
> **Problem.** Design a workshop line shaft for 60 kW at 250 rpm. The allowable shear stress is 40 MPa and the allowable twist 0.08° per foot. Take $G = 83$ GPa, find the diameter, and round it to a standard size. *(Optional: the group activity of the shafts lecture.)*
>
> **Given**
>
> - $P = 60\times10^3\ \text{W}$, $N = 250\ \text{rpm}$, $\tau = 40\ \text{MPa}$, $G = 83\,000\ \text{MPa}$
> - Twist limit 0.08° per foot, with 1 ft = 304.8 mm
>
> **Solution**
> $$
> \begin{aligned}
> T &= \frac{60P}{2\pi N} = 2291.8\ \text{N·m}\\
> \text{strength:}\quad D &= \left(\frac{16(2.2918\times10^6)}{\pi(40)}\right)^{1/3} = 66.3\ \text{mm}\\
> \frac{\theta}{L} &= \frac{0.08}{304.8}\cdot\frac{\pi}{180} = 4.581\times10^{-6}\ \text{rad/mm}\\
> \text{rigidity:}\quad J &= \frac{T}{G\,(\theta/L)} = \frac{2.2918\times10^6}{83\,000\,(4.581\times10^{-6})}\\
> &= 6.028\times10^6\ \text{mm}^4\\
> D &= \left(\frac{32\,J}{\pi}\right)^{1/4} = 88.5\ \text{mm}
> \end{aligned}
> $$
> Rigidity governs. Use $D = 90$ mm. Check: its twist is 0.075° per foot and its shear stress 16.0 MPa.
>
> **Notes**
>
> - Convert the limit before using it: 0.08° per foot is 0.262° per metre, or $4.58\times10^{-6}$ rad per mm. In inches the twist condition gives 3.49 in.
> - With $G = 80$ GPa the twist condition gives 89.3 mm; the standard size is still 90 mm.

> [!tip] Quick fact
> Twist limits: 0.25° per metre for camshafts; 1° in a length of 20 diameters, the most widely used; 0.08° per foot for line shafting.
> Use the shear modulus the problem gives: this chapter uses 80 to 84 GPa, Philippine reviewers often $12\times10^6$ psi.

### E9. A complete drive, the hoisting drum and its shaft

The chapter's last worked example chains the basic drive relations together. For a load $W$ hoisted at speed $v$ by a drum of radius $R$, driven through a reduction ratio $i$ with drive efficiency $\eta$:

$$
\begin{aligned}
P_{\text{drum}} &= W\,v, \qquad P_{\text{motor}} = \frac{P_{\text{drum}}}{\eta}, \qquad T_{\text{drum}} = W\,R\\
\omega_{\text{drum}} &= \frac{v}{R}, \qquad N_{\text{motor}} = i\,\frac{60\,\omega_{\text{drum}}}{2\pi}
\end{aligned}
$$

with $P$ in W, $v$ in m/s and $\omega$ in rad/s. The drum-shaft torque is then carried to a gear, and the gear load bends the shaft as in E5 and E6.

> [!example] Example 14.19. Hoisting drum drive and the drum shaft
> **Problem.** A hoisting drum 0.6 m in diameter lifts 10 kN at 30 m/min through a 15 : 1 reduction with a drive efficiency of 85 %. Find the motor power, the torque on the drum shaft and the motor speed. The drum shaft is driven by a 20° gear of 400 mm pitch diameter overhanging its nearest bearing by 120 mm. With $K_m = 2$, $K_t = 1.5$, and allowable stresses of 50 MPa in shear and 110 MPa in tension, find the shaft diameter, considering only the overhung gear load.
>
> **Given**
>
> - $W = 10\,000\ \text{N}$, $v = 30\ \text{m/min} = 0.5\ \text{m/s}$, $R = 0.3\ \text{m}$, $i = 15$, $\eta = 0.85$
> - Gear: $R_1 = 0.2\ \text{m}$, $\alpha = 20°$, overhang $0.12\ \text{m}$
> - $K_m = 2$, $K_t = 1.5$, $\tau = 50\ \text{MPa}$, $\sigma_b = 110\ \text{MPa}$
>
> **Solution**
> $$
> \begin{aligned}
> P_{\text{drum}} &= W\,v = 10\,000(0.5) = 5000\ \text{W}\\
> P_{\text{motor}} &= \frac{5000}{0.85} = 5882\ \text{W} = 5.88\ \text{kW}\\
> T &= W\,R = 10\,000(0.3) = 3000\ \text{N·m}\\
> \omega_{\text{drum}} &= \frac{v}{R} = \frac{0.5}{0.3} = 1.667\ \text{rad/s} = 100\ \text{rad/min}\\
> N_{\text{drum}} &= \frac{60(1.667)}{2\pi} = 15.92\ \text{rpm}\\
> N_{\text{motor}} &= 15(15.92) = 238.7\ \text{rpm}\\
> F_t &= \frac{T}{R_1} = \frac{3000}{0.2} = 15\,000\ \text{N}\\
> W_n &= \frac{15\,000}{\cos 20°} = 15\,963\ \text{N}\\
> M &= 15\,963(0.12) = 1915.5\ \text{N·m}\\
> T_e &= \sqrt{(2\times1915.5)^2 + (1.5\times3000)^2}\\
> &= \sqrt{3831^2 + 4500^2} = 5909.9 \approx 5910\ \text{N·m}\\
> d &= \left(\frac{16(5.910\times10^6)}{\pi(50)}\right)^{1/3} = 84.4\ \text{mm}\\
> M_e &= \tfrac{1}{2}(3831.0 + 5909.9) = 4870\ \text{N·m}\\
> d &= \left(\frac{32(4.870\times10^6)}{\pi(110)}\right)^{1/3} = 76.7\ \text{mm}
> \end{aligned}
> $$
> Take $d = 90$ mm (next standard size above 84.4 mm).
>
> **Notes**
>
> - The drum torque is fixed by the load and the drum radius alone; the reduction ratio and efficiency affect only the motor side.
> - Like the chapter, this example ignores the bending caused by the rope pull on the drum between the bearings. A full design would add that moment at the drum and check both sections.

### E10. A procedure for shaft problems, and the usual errors

*From the shafts lecture.* A five-step routine suits every problem in this Part:

1. **List the data** and convert it to one consistent system, newtons and millimetres or pounds and inches.
2. **Decide what governs**: strength (stress), rigidity (twist or deflection), or a code rule (the PSME or ASME allowable stresses). When more than one applies, compute each.
3. **Select the equation**: the power equation in the right unit form, the torsion or bending formula, $T_e$ and $M_e$ for combined loads, or $\theta = TL/(JG)$.
4. **Solve** for $T$, $D$, $N$ or $\theta$, keeping the units consistent.
5. **Check and round**: take the larger diameter from the strength and rigidity checks, round **up** to a standard size, and confirm that the chosen size satisfies both.

![[14.3-40-shaft-design-procedure-flow-chart.png|380]]
*The design procedure of the Lesson 03 slides as a flow chart, for shafts carrying pulleys or gears; step 4 (red) is where the shaft is sized. Mallare L03, slide 95.*

The lecture's list of common errors, with the fix for each:

| Error | Fix |
|---|---|
| Mixing psi with MPa, or inches with mm, in one formula | Convert all data to one system before substituting |
| Using rpm in $P = 2\pi TN$ | Divide by 60, or use the forms with $9.549\times10^6$ or $63\,025$ |
| Using $D$ where $D/2$ belongs in $F = T/r$ | $F = T/r = 2T/D$ |
| Using the solid-shaft formula for a hollow shaft | $\tau = 16TD_o/[\pi(D_o^4 - D_i^4)]$ |
| Checking torsion alone when a pulley or gear adds bending | Combine them through $\sqrt{M^2 + T^2}$ (E5) |
| Comparing $\theta$ in radians with a limit in degrees | Multiply radians by $180/\pi$ |

> [!warning] Unrealistic data in the shafts lecture, quiz item 3
> Quiz item 3 asks for the shear stress in a 50 mm shaft carrying 30 kN·m. The formula gives $\tau = 16(30\times10^6)/[\pi(50)^3] = 1222$ MPa, far above the shear strength of ordinary shaft steels (the Table 14.1 steels have tensile strengths of 560 to 760 MPa).
>
> > [!success] Correct approach
> > Work the item as printed if it is asked, but recognise that no ordinary 50 mm steel shaft can carry 30 kN·m. A torque of 3.0 kN·m, giving 122 MPa, would be a realistic item. Compare every computed stress with the strength of the material before accepting it.

> [!tip] Quick fact
> Take the larger diameter from the strength and rigidity checks and round up to a standard size. Multiply $\theta$ in radians by $180/\pi$ before comparing it with a limit in degrees.

---

## Part F. Formula sheet, errata and self-check

*Block 6, about 20 minutes. Read the sheet once, slowly, saying what each symbol is.*

### F1. Formula sheet

**Chapter 4. Simple stresses**

| Quantity                 | Formula                                                                                       | Remark                       |
| ------------------------ | --------------------------------------------------------------------------------------------- | ---------------------------- |
| Direct stress, strain    | $\sigma = P/A$, $\varepsilon = \delta l/l$                                                    | Area normal to the load      |
| Hooke's law              | $\sigma = E\varepsilon$, $\delta l = Pl/(AE)$                                                 | Up to the proportional limit |
| Shear stress             | $\tau = P/A$; single $4P/(\pi d^2)$; double $2P/(\pi d^2)$                                    | Area parallel to the load    |
| Punching force           | $P = \pi d t\,\tau_u$                                                                         | Ultimate shear strength      |
| Shear modulus            | $\tau = C\phi$                                                                                | $\phi$ in radians            |
| Bearing stress, pressure | $\sigma_b = P/(d t n)$, $p_b = P/(l d)$                                                       | Projected area               |
| Ductility                | $(A-a)/A$, $(L-l)/l$, both ×100                                                               | Divide by original values    |
| Barba, Unwin             | $l/\sqrt{A}$ constant; $\delta l = bl + C\sqrt{A}$                                            | Empirical                    |
| Factor of safety         | yield/working (ductile); ultimate/working (brittle)                                           | Static load                  |
| Composite bar            | $P_1 = P\,A_1E_1/(A_1E_1+A_2E_2)$; $\sigma_1/E_1 = \sigma_2/E_2$                              | Equal strains                |
| Thermal                  | $\delta l = l\alpha t$; $\sigma = \alpha t E$                                                 | Fully restrained             |
| Shrink fit               | $\sigma = E(D-d)/d$; $\alpha t = (D-d)/d$                                                     | Rigid wheel                  |
| Poisson, volume          | $\mu = 1/m$; $\varepsilon_v = \varepsilon(1-2/m) = \varepsilon_x+\varepsilon_y+\varepsilon_z$ |                              |
| Elastic constants        | $K = E/[3(1-2\mu)]$; $C = E/[2(1+\mu)]$                                                       | Two independent              |
| Impact                   | $\sigma_i = (W/A)\left[1+\sqrt{1+2hAE/(Wl)}\right]$; $h = 0$ gives $2W/A$                     | Energy balance               |
| Resilience               | $U = \sigma^2V/(2E)$; shear $\tau^2/(2C)$; torsion $\tau^2/(4C)$                              | Per unit volume without $V$  |

**Chapter 5. Torsion, bending, combined stress**

| Quantity | Formula | Remark |
|---|---|---|
| Torsion equation | $T/J = \tau/r = C\theta/l$ | $\theta$ in radians |
| Solid, hollow shaft | $T = (\pi/16)\tau d^3$; $T = (\pi/16)\tau d_o^3(1-k^4)$ | $k = d_i/d_o$ |
| Power | $P = 2\pi N T/60$ | W, N·m, rpm |
| Series, parallel shafts | $\theta = \sum T l/(CJ)$; $T_1/T_2 = (l_2/l_1)(C_1/C_2)(J_1/J_2)$ | Same $T$; same $\theta$ |
| Bending equation | $M/I = \sigma/y = E/R$; $\sigma = M/Z$ | $y$ from centroid |
| Curved beam | $\sigma_{bi} = My_i/(AeR_i)$; $\sigma_{bo} = My_o/(AeR_o)$ | $e = R - R_n$ |
| $R_n$ rectangle, circle | $h/\ln(R_o/R_i)$; $(\sqrt{R_o}+\sqrt{R_i})^2/4$ | Table 5.2 |
| Oblique plane | $\sigma_n = \tfrac{\sigma_1+\sigma_2}{2} + \tfrac{\sigma_1-\sigma_2}{2}\cos 2\theta + \tau\sin 2\theta$ | Corrected sign |
| Principal stresses | $\tfrac{\sigma_1+\sigma_2}{2} \pm \tfrac{1}{2}\sqrt{(\sigma_1-\sigma_2)^2+4\tau^2}$; $\tan 2\theta = 2\tau/(\sigma_1-\sigma_2)$ | |
| With $\sigma_2 = 0$ | $\sigma_{\max} = \sigma/2 + \tfrac12\sqrt{\sigma^2+4\tau^2}$; $\tau_{\max} = \tfrac12\sqrt{\sigma^2+4\tau^2}$ | |
| Rankine | $\sigma_{t1} = \sigma_u/\text{F.S.}$ | Brittle |
| Tresca | $\tau_{\max} = \sigma_{yt}/(2\,\text{F.S.})$ | Ductile |
| Saint Venant | $\sigma_{t1} - \sigma_{t2}/m = \sigma_{yt}/\text{F.S.}$ | Rarely used |
| Haigh | $\sigma_{t1}^2+\sigma_{t2}^2-2\sigma_{t1}\sigma_{t2}/m = (\sigma_{yt}/\text{F.S.})^2$ | |
| von Mises | $\sigma_{t1}^2+\sigma_{t2}^2-\sigma_{t1}\sigma_{t2} = (\sigma_{yt}/\text{F.S.})^2$ | Ductile, preferred |
| Eccentric load | $\sigma = P/A \pm M/Z$; two axes add a second $\pm$ term | No tension if $e \le b/6$ |
| Beam shear | $\tau = FA\bar{y}/(Ib)$; rectangle $1.5\,\tau_{\text{avg}}$; circle $\tfrac43\tau_{\text{avg}}$ | Maximum at neutral axis |
| I-section shear | $\tau_{\max} = \tfrac{F}{Ib}\left[\tfrac{B}{8}(H^2-h^2) + \tfrac{bh^2}{8}\right]$ | Jump at web-flange junction |

**Chapter 6. Variable stresses**

| Quantity | Formula | Remark |
|---|---|---|
| Cycle | $\sigma_m = (\sigma_{\max}+\sigma_{\min})/2$; $\sigma_v = (\sigma_{\max}-\sigma_{\min})/2$ | |
| Stress ratio | $R = \sigma_{\min}/\sigma_{\max}$; $\sigma'_e = 3\sigma_e/(2-R)$ | Empirical |
| Endurance limit | $\sigma_e \approx 0.5\sigma_u$ steel, $0.4$ cast steel, $0.35$ cast iron, $0.3$ non-ferrous | Empirical |
| Corrections | $\sigma'_e = \sigma_e \times K_{\text{load}}K_{sur}K_{sz}K_rK_tK_i$ | $K_a = 0.8$, $K_s = 0.55$ |
| Size factor | 1.0 at 7.657 mm; 0.85 up to 50 mm; 0.75 above | |
| Stress concentration | $K_t = \sigma_{\max}/\sigma_{\text{nom}}$; ellipse $1 + 2a/b$; notch $1 + 2\sqrt{a/r}$ | Net area |
| Fatigue factor | $K_f = 1 + q(K_t-1)$; $q = (K_f-1)/(K_t-1)$ | |
| Gerber | $1/\text{F.S.} = (\sigma_m/\sigma_u)^2\,\text{F.S.} + \sigma_v K_f/\sigma_e$ | Least conservative |
| Goodman | $1/\text{F.S.} = \sigma_m/\sigma_u + \sigma_v K_f/(\sigma_e K_{sur}K_{sz})$ | Brittle: $\sigma_m K_t$ |
| Soderberg | $1/\text{F.S.} = \sigma_m/\sigma_y + \sigma_v K_f/(\sigma_e K_{sur}K_{sz})$ | Most conservative |
| Equivalent stresses | $\sigma_{ne} = \sigma_m + \sigma_v\sigma_y K_f/(\sigma_e K_{sur}K_{sz})$; $\tau_{es}$ likewise | Then Tresca or Rankine |
| Rotating shaft (Soderberg) | $\tau_y/\text{F.S.} = \tfrac{16}{\pi d^3}\sqrt{[(\sigma_y/\sigma_e)K_f M]^2 + T^2}$ | Hollow: LHS $\times(1-k^4)$ |

**Chapter 13. Keys and couplings**

| Quantity | Formula | Remark |
|---|---|---|
| Key proportions | $w = d/4$, $t = d/6$ (rectangular); $w = t = d/4$ (square) | Taper 1 in 100 |
| Key shear, crushing | $T = lw\tau\,d/2$; $T = l(t/2)\sigma_c\,d/2$ | |
| Key, report notation | $F = 2T/D$; $T = S_s bLD/2$; $T = S_c tLD/4$ | Size by the larger length |
| Key design factor | $N \approx 1.5$ smooth; 2 to 2.25 minor shock; up to 4.5 severe shock | Rule, on yield |
| Splines | $h = (D-d)/2$; $D_m = (D+d)/2$; $T = S_c\,hLn\,D_m/2$ | Report |
| Equal strength | $w/t = \sigma_c/(2\tau)$ | Square key if $\sigma_c = 2\tau$ |
| Key for full shaft torque | $l = 1.571\,d\,\tau_1/\tau$ | $w = d/4$ |
| Keyway effect (Moore) | $e = 1 - 0.2(w/d) - 1.1(h/d)$; $k_\theta = 1 + 0.4(w/d) + 0.7(h/d)$ | $h = t/2$ |
| Muff coupling | $D = 2d + 13$ mm; $L = 3.5d$; key $l = L/2$ each shaft | Sleeve as hollow shaft |
| Clamp coupling | $T = (\pi^2/16)\,\mu\,d_b^2\sigma_t\,n\,d$ | $d_b$ = root diameter |
| Flange proportions | $D = 2d$, $L = 1.5d$, $D_1 = 3d$, $D_2 = 4d$, $t_f = 0.5d$, $t_p = 0.25d$ | Bolts 3, 4, 6 |
| Flange checks | hub $T = (\pi/16)\tau_c(D^4-d^4)/D$; flange $T = (\pi D^2/2)\tau_c t_f$ | |
| Bolts | $T = (\pi/4)d_1^2\tau_b\,n\,D_1/2$; crushing $T = n d_1 t_f\sigma_{cb}\,D_1/2$ | |
| Bolts, report notation | $T = S_s\pi D_b^2 D_{bc}N_b/8$; $T = S_c D_b g D_{bc} N_b/2$ | $T = nFR$ |
| Coupling safe torque | Smallest of shaft, key (shear, crushing), bolts (shear, crushing), hub, flange | One coupling's data |
| Marine coupling | $t_f = d/3$, $D_1 = 1.6d$, $D_2 = 2.2d$ | Table 13.2 |
| Bushed pin | $T = p_b d_2 l\,n\,D_1/2$; $M = W(l/2 + 5)$; $p_b \le 0.5$ N/mm² | Principal stress 28 to 42 MPa |
| Universal joint | $T = 2(\pi/4)d_p^2\tau_1 d$; $N_1 = N\cos\alpha/(1-\cos^2\theta\sin^2\alpha)$ | $N/\cos\alpha$ to $N\cos\alpha$ |

**Chapter 14. Shafts**

| Quantity | Formula | Remark |
|---|---|---|
| ASME stresses | 112/84 MPa tension; 56/42 MPa shear | Without/with keyway |
| Specified material | $\sigma_t = \min(0.6\sigma_{el}, 0.36\sigma_u)$; $\tau = \min(0.3\sigma_{el}, 0.18\sigma_u)$ | |
| PSME Code | $P = D^3N/80$ main; $D^3N/53.5$ line; $D^3N/38$ short (hp, in, rpm) | About 4000, 6000, 8450 psi |
| PSME Code, SI | $D^3N/(1.758\times10^6)$; $D^3N/(1.176\times10^6)$; $D^3N/(8.35\times10^5)$ (kW, mm, rpm) | Converted |
| Power, unit forms | $2\pi TN$ (W, N·m, rev/s); $Tn/(9.549\times10^6)$ (kW, N·mm, rpm); $Tn/63\,025$ (hp, in·lb, rpm) | |
| Torsion only | $T = (\pi/16)\tau d^3$; hollow $\times(1-k^4)$ | Equal strength $d_o^3(1-k^4) = d^3$ |
| Hollow shaft stress | $\tau = 16TD_o/[\pi(D_o^4 - D_i^4)]$ | Lecture form |
| Bending only | $M = (\pi/32)\sigma_b d^3$; hollow $\times(1-k^4)$ | Axles |
| Combined | $T_e = \sqrt{M^2+T^2}$; $M_e = \tfrac12(M + T_e)$ | Use the larger $d$ |
| Fluctuating | $T_e = \sqrt{(K_mM)^2+(K_tT)^2}$; $M_e = \tfrac12[K_mM + T_e]$ | Table 14.2 |
| Axial load | $M_1 = M + Fd/8$; hollow $M + Fd_o(1+k^2)/8$ | $\alpha$ on compressive $F$ |
| Column factor | $\alpha = 1/[1 - 0.0044(L/K)]$ for $L/K < 115$; $\sigma_y(L/K)^2/(C\pi^2E)$ above | $C$ = 1, 2.25, 1.6 |
| Hollow radius of gyration | $K = \sqrt{d_o^2+d_i^2}/4$ | |
| Rigidity | $\theta = TL/(JG)$; $d^2y/dx^2 = M/(EI)$ | 0.25°/m; 1° in $20d$; 0.08°/ft |
| Hollow vs solid (same $d_o$) | weight $1-k^2$; strength and stiffness $1-k^4$ | |
| Gear and belt loads | $F_t = 2T/D$; $W = F_t/\cos\alpha$; $T_1/T_2 = e^{\mu\theta}$ | $M = \sqrt{M_V^2+M_H^2}$ |

### F2. Errata in the five chapters and the two lecture decks

Each row gives the version to use in its place. The last column is the section of this pack where the item appears in a warning box, together with its **Correct** box.

| Where in the source | As printed | Correct version and method | Consequence | Pack |
|---|---|---|---|---|
| Book Ex. 4.6 | Sheared area $\pi d\times\tau$ | $A = \pi d\,t$, circumference times thickness; $P = \pi d\,t\,\tau_u$ | Typo; number is right | A3 |
| Book Ex. 4.10 | % elongation $= (L-l)/L$, 25 % | Divide by the original gauge length: $(L-l)/l\times100 = 33.3\ \%$ | Wrong answer | A6 |
| Art. 4.14 | High F.S. "results in unnecessary risk of failure" | A low F.S. risks failure and a high one wastes material; use the smallest F.S. that covers the uncertainty | Wording only | A7 |
| Book Ex. 4.17 | Volumetric strain $1.4\times10^{3}$ | $\varepsilon_v = \varepsilon(1-2/m) = 1.4\times10^{-3}$; strains are small pure numbers | Typo; number is right | A10 |
| Ch. 5 objective key, Q1 | (b) | (c): zero at the axis, maximum at the surface, since $\tau_x = \tau x/r$ | Answer key | B1 |
| Book Ex. 5.2 | Twist 0.05° | $\theta = Tl/(CJ)$ is in radians; $0.0514\times180/\pi = 2.95°$ | Wrong answer | B1 |
| Table 5.1, trapezoid | $I$ with $h^2$; $Z$ and $k$ with wrong powers of $h$ | $I = h^3(a^2+4ab+b^2)/[36(a+b)]$ and $Z = h^2(a^2+4ab+b^2)/[12(a+2b)]$; check units and the $b = 0$ triangle | Dimensionally wrong | B3 |
| Table 5.1, circle | $k = d/2$ | $k = \sqrt{I/A} = d/4$ | Wrong value | B3 |
| Table 5.1, cross-section | $I = (Bh^3+bh^3)/12$ | $I = (BH^3+bh^3)/12$, matching its $Z$ and $k$ | Typo | B3 |
| Art. 5.7 (i) | $\tfrac{\sigma_1+\sigma_2}{2}\cos 2\theta$ | $\tfrac{\sigma_1-\sigma_2}{2}\cos 2\theta$; check that $\theta = 0$ returns $\sigma_1$ | Wrong formula | B5 |
| Art. 5.14, Book Ex. 5.16 | $\sigma_{t1}^2+\sigma_{t2}^2-2\sigma_{t1}\sigma_{t2}$ | Coefficient 1: $\sigma_{t1}^2+\sigma_{t2}^2-\sigma_{t1}\sigma_{t2}$, or $\sqrt{\sigma^2+3\tau^2}$ for a shaft fibre | Reduces to Tresca; 13.4 mm should be about 13.0 mm | B7 |
| Art. 5.16 | $\tau_{\max}$ "substituting $y = h/2$" | Evaluate at the neutral axis, $y = 0$: $1.5\,\tau_{\text{avg}}$ (rectangle), $\tfrac{4}{3}\,\tau_{\text{avg}}$ (circle) | Stress is zero at $h/2$ | B9 |
| Art. 6.3 | $R = \sigma_{\max}/\sigma_{\min}$ | $R = \sigma_{\min}/\sigma_{\max}$: $-1$ reversed, $0$ repeated | Inconsistent with $R = 0$ | C2 |
| Art. 6.12 | $\sigma(1 + 2a/r)$ | $\sigma(1 + 2\sqrt{a/r})$, which equals $\sigma(1 + 2a/b)$ for an ellipse | Overstates $K_t$ | C4 |
| Table 6.8 | $K_{ts} = 1.03$ at $D/d = 1.01$, $r/d = 0.04$ | Do not use; estimate from the neighbours (about 1.34) or use a given value | Suspect entry | C4 |
| Book Ex. 6.4 | $K_f$ applied to $\sigma_m$ | For ductile materials $K_f$ multiplies $\sigma_v$ only (Art. 6.20) | 62.9 mm becomes about 59.5 mm | C6 |
| Art. 6.4, 6.20, 6.23 | $\tau_e = 0.55$, $0.8$ and $0.5\,\sigma_e$ | Use the value in the problem; otherwise $0.55\,\sigma_e$, stated as an assumption | Convention differs | C6 |
| Book Ex. 6.10, 6.11 | Larger of the Goodman and Soderberg loads kept | Keep the more restrictive result, the smaller load | Unconservative | C6 |
| Ch. 13 objective key, Q4 | (d) flat saddle key | (c) Woodruff key, the disc-segment key | Answer key | D1 |
| Art. 13.19, Book Ex. 13.12 | $p_b \le 0.5$ N/mm² in text; 0.8 N/mm² in example | Use the stated value; otherwise 0.5 N/mm², then check $W/(l\,d_2)$ against it | Inconsistent | D8 |
| Art. 14.12 | $T_e = \sqrt{(K_mM)^2 + (K_t + T)^2}$ | $(K_t\times T)^2$: each factor multiplies its own moment | Typo | E6 |
| Keys report, types of key | Kennedy keys "approximately 180° apart" | Two square, tapered keys at 90°; plain keys go at 180° | Wrong description | D1 |
| Keys report, key sample problem 1 | "90 MPa for tension"; two lengths, no choice | 90 MPa is the crushing stress; adopt the larger length, 43.3 mm | Wording | D2 |
| Keys report, splines | $t$ called the tooth thickness | $t = (D-d)/2$ is the tooth height | Legend | D2 |
| Keys report, safe-torque summary | Minimum of four unrelated problems, 0.448 kN·m | Take the minimum over one coupling's conditions | Concept | D7 |
| Shafts lecture, terms slide | Machine shaft "transmits power between the source and the machine" | That is a transmission shaft; a machine shaft is part of the machine itself | Definition | E1 |
| Shafts lecture, common errors slide | Card titled "N in rev/min, not rev/sec" | $N$ in rev/s in $P = 2\pi TN$, as the card's text says | Title reversed | E3 |
| Shafts lecture, equations slide | Pure bending written $S_s = 32M/(\pi D^3)$ | $\sigma_b = 32M/(\pi D^3)$, a normal stress | Mislabelled | E4 |
| Shafts lecture, advanced problem | Hollow bore from torsion alone, 9.59 in | Combine the thrust stress: $\tau_{\max} = 7556$ psi; a bore of about 9.53 in keeps 7500 psi | Thrust ignored | E7 |
| Shafts lecture, intermediate problem | $D = 4.85$ in from the twist condition | $D = 4.84$ in; $4\tfrac{7}{8}$ in still adopted | Arithmetic | E8 |
| Shafts lecture, quiz item 3 | 30 kN·m on a 50 mm shaft | Gives 1222 MPa; compare every stress with the strength | Unrealistic data | E10 |

### F3. Ten-minute self-check

1. A 20 mm pin in double shear carries 30 kN. What is the shear stress?
2. A bar is fixed between rigid walls and heated by 40 °C. With $\alpha = 12\times10^{-6}$ per °C and $E = 200$ GPa, what is the stress?
3. What is the stress from a suddenly applied load compared with the same load applied gradually?
4. Which theory of failure is used for a cast iron part, and which for a mild steel shaft?
5. For a rectangular beam, what is the ratio of maximum to average shear stress? For a circular beam?
6. A fluctuating stress varies from 40 MPa to 200 MPa. Give $\sigma_m$, $\sigma_v$ and $R$.
7. Arrange Gerber, Goodman and Soderberg from least to most conservative.
8. A shaft has $M = 3$ kN·m and $T = 4$ kN·m. Find $T_e$ and $M_e$.
9. What are the flange coupling proportions for $D$, $D_1$, $D_2$ and $t_f$ in terms of $d$?
10. What is the most widely used twist limit for shafts, and what shear stress does it imply for steel with $G = 80$ GPa?

> [!check]- Answers
> 1. $\tau = 2P/(\pi d^2) = 2(30\,000)/[\pi(20)^2] = 47.7$ MPa.
> 2. $\sigma = \alpha t E = 12\times10^{-6}(40)(200\times10^3) = 96$ MPa, compressive.
> 3. Twice ($2W/A$ against $W/A$).
> 4. Maximum normal stress (Rankine) for cast iron; maximum shear stress (Tresca) or distortion energy (von Mises) for mild steel.
> 5. 1.5 for a rectangle; 4/3 for a circle.
> 6. $\sigma_m = 120$ MPa, $\sigma_v = 80$ MPa, $R = 40/200 = 0.2$.
> 7. Gerber, then Goodman, then Soderberg.
> 8. $T_e = \sqrt{3^2+4^2} = 5$ kN·m; $M_e = \tfrac12(3+5) = 4$ kN·m.
> 9. $D = 2d$, $D_1 = 3d$, $D_2 = 4d$, $t_f = 0.5d$ (with $L = 1.5d$ and $t_p = 0.25d$).
> 10. 1° in a length of $20d$; with $\theta/L = 2\tau/(Gd)$ this means $\tau = 80\,000(\pi/180)/40 = 34.9$ MPa.

*End of pack.*
