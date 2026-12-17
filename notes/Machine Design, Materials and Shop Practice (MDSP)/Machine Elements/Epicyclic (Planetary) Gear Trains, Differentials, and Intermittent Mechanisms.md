---
type: reading-pack
area: "Machine Design, Materials and Shop Practice"
subject: Machine Elements
topic: "Mechanisms & kinematics of machinery"
subtopic:
  - "Gears & motion analysis"
  - "Intermittent & special mechanisms"
  - "Kinematic fundamentals"
board-subject: MD
semester: 3rd Year - 2nd Semester
status: unread
needs:
  - "[[Gears and Gear Trains]]"
---

# Epicyclic (Planetary) Gear Trains, Differentials, and Intermittent Mechanisms

> [!abstract] Overview
> Fixed-axis gear trains transmit steady rotation along stationary shafts, so each gear has only one degree of freedom relative to the frame. Releasing a gear center to orbit on a rotating carrier produces an epicyclic (planetary) train: a two-degree-of-freedom device that packs coaxial high-ratio reduction, multiple selectable ratios, load sharing across parallel planets, or two-output differential action into one compact housing. When a machine instead needs a continuous motor to produce stop-and-go indexing, the problem shifts from steady velocity ratios to controlled dwell and bounded entry acceleration, solved by Geneva drives, ratchets, escapements, star wheels, and cam indexers. This pack develops the geometry, kinematics, torque equilibrium, circulating-power efficiency, differential mechanics, and intermittent-motion kinematics tested in Machine Elements and the MDSP board exam.

**Sources.** Core kinematic derivations, tabular epicyclic methods, and differential mechanics follow Norton (*Design of Machinery*, 5th ed., Ch. 9, pp. 475–496), Uicker, Pennock, and Shigley (*Theory of Machines and Mechanisms*, 4th ed., Ch. 9, pp. 342–360), Myszka (*Machines and Mechanisms*, 4th ed., Ch. 10, pp. 310–332), and Khurmi and Gupta (*Theory of Machines*, 14th ed., Ch. 13, pp. 424–466). Notation and train-value sign conventions extend [[Gears and Gear Trains]], and Section 5 builds directly on the introductory intermittent-motion overview in [[Mechanisms, Linkages and Mobility]].

**How to read this pack.** Sections 1 through 3 treat epicyclic trains as a single structure: first the geometric conditions that determine whether a planetary set can be assembled, then the Willis equation and tabular method for speeds, and finally torque equilibrium and circulating-power efficiency. Section 4 treats automotive bevel and planetary differentials as two-degree-of-freedom epicyclic trains where neither output shaft is grounded. Sections 5 and 6 cover intermittent-motion mechanisms, moving from the exact closed-form kinematics of external and internal Geneva drives to ratchets, escapements, star wheels, and cam indexers. Use Section 7 and the Board-Exam Solving Guide to drill rapid exam execution.

**Assumed background.** Familiarity with involute gear geometry ($d = mN$, center distance $C = m(N_1 \pm N_2)/2$), ordinary simple and compound gear train values $e$, and sign rules for external versus internal meshes from [[Gears and Gear Trains]], plus basic mechanism mobility and the four-slot Geneva layout from [[Mechanisms, Linkages and Mobility]].

**Notation.**
- $N_S, N_P, N_R$: tooth counts of the sun gear, planet gear, and internal ring (annulus) gear.
- $k$: number of equally spaced planets carried by the arm (carrier) $A$.
- $m$: metric module (mm); $d = mN$ and $r = mN/2$ are pitch diameter and pitch radius.
- $n$: rotational speed (rpm) in gear-train sections; $\omega = 2\pi n/60$ (rad/s). In Section 5, $n$ denotes the number of radial slots on a Geneva wheel to stay consistent with [[Mechanisms, Linkages and Mobility]].
- $e = e_{\text{arm locked}}$: arm-locked train value from first gear $F$ to last gear $L$ in the carrier frame.
- $T_S, T_A, T_R$: external torques ($\text{N}\cdot\text{m}$) acting on the sun, carrier, and ring; $P = T\omega$ (W).
- $\eta_0$: arm-locked mesh efficiency; $\eta$: overall mechanical efficiency of the epicyclic train.
- $C, a, b, \lambda$: Geneva center distance, crank radius, wheel radius, and dimensionless ratio $\lambda = a/C = \sin(\pi/n)$.
- $\varphi, \beta$: Geneva crank angle and wheel angle measured from the line of centers.

> [!tip] Quick fact
> An epicyclic gear train has two degrees of freedom ($F = 2$) until one of its three coaxial members (sun, carrier, or ring) is grounded or driven independently. Grounding one member gives a fixed-ratio gearbox; leaving both outputs free gives a differential.

## 1. Epicyclic gear trains: architecture, mobility and geometric constraints

In an ordinary gear train, every gear center is pinned to the stationary frame, so the pitch-circle velocity of any mesh is determined solely by shaft rotation. If the shaft carrying an intermediate gear is instead mounted on a rotating link called the **arm** or **carrier** $A$, that gear both spins about its own pin and orbits the central axis. Because the orbiting gear traces an epicycloid or hypocycloid relative to the fixed pitch circle, the mechanism is called an **epicyclic** or **planetary gear train**.

A standard single-stage planetary set consists of four components: a central external **sun gear** $S$, one or more external **planet gears** $P$ meshing with the sun, an internal **ring (annulus) gear** $R$ meshing with the planets, and the **carrier (arm)** $A$ that holds the planet pins at radius $r_A = r_S + r_P$. Three members share the central axis ($S$, $A$, and $R$), so input and output shafts remain coaxial.

Before computing speeds or torques, a designer must verify that the chosen tooth counts and planet count $k$ can actually be assembled without interference. Three independent geometric conditions govern every equal-spaced simple planetary set with standard full-depth involute teeth (addendum $a_g = 1.0\,m$).

> [!info] Three geometric constraints of a simple planetary gear set
> 1. **Coaxial (concentricity) condition.** The sun pitch radius plus the planet pitch diameter must equal the internal ring pitch radius. When all gears share the same module $m$, pitch radii are proportional to tooth counts:
> $$r_S + 2 r_P = r_R \iff N_R = N_S + 2 N_P$$
> 2. **Assembly condition (equal planet spacing).** For $k$ equally spaced planets to mesh simultaneously with both the sun and the ring at angular spacing $2\pi/k$, the sum of sun and ring teeth must be an integer multiple of $k$:
> $$\frac{N_S + N_R}{k} = \text{integer}$$
> 3. **Adjacency condition (planet tip clearance).** The chord distance between adjacent planet centers on the carrier circle of radius $r_A = r_S + r_P$ must exceed the planet outside (addendum) diameter $d_{a,P} = m(N_P + 2)$:
> $$2 r_A \sin\!\left(\frac{\pi}{k}\right) > d_{a,P} \iff (N_S + N_P)\sin\!\left(\frac{\pi}{k}\right) > N_P + 2$$

The assembly condition comes directly from rotational symmetry. Suppose planet 1 is in simultaneous mesh with sun $S$ and ring $R$. Rotating the carrier by $2\pi/k$ while holding the ring fixed advances the sun by $(1 + N_R/N_S)(2\pi/k)$ radians, which corresponds to $(N_S + N_R)/k$ sun tooth pitches. Only when $(N_S + N_R)/k$ is an integer does a sun tooth land in the exact same phase relative to the ring tooth space at every planet station $2\pi/k$ around the circle.

Adding more planets $k$ splits the transmitted tangential tooth load into $k$ parallel paths. That load sharing lowers the required face width and housing diameter for a given torque rating. That load sharing comes with a hard ceiling set by the adjacency inequality: as $k$ grows, $\sin(\pi/k)$ shrinks until neighboring planet addendum circles collide. Even when the assembly condition passes, a set that fails adjacency cannot be built. Conversely, if unequal planet spacing is accepted, the assembly rule relaxes to integer multiples of a smaller angle, though unbalanced centrifugal forces then appear at high speed.

![[epicyclic-geometry-constraints.webp|680]]
*Figure 1. Left: 4-planet simple planetary set ($N_S = 24$, $N_P = 18$, $N_R = 60$) showing concentric pitch circles, carrier radius $r_A = r_S + r_P$, and planet addendum circles. Right: isosceles triangle formed by the central axis $O$ and two neighboring planet centers $P_1, P_2$ that sets the adjacency inequality $(N_S + N_P)\sin(\pi/k) > N_P + 2$.*

> [!tip] Quick fact
> In the coaxial condition $N_R = N_S + 2N_P$, $N_S$ and $N_R$ always have the same parity (both even or both odd), so $N_S + N_R$ is always even and $k = 2$ always satisfies the assembly condition.

> [!example] Worked Example 1. Geometric feasibility of a 4-planet set (and testing $k = 5$ and $k = 6$)
> A simple planetary reducer uses standard full-depth metric involute gears with $N_S = 24$, $N_P = 18$, and $N_R = 60$.
> (a) Verify whether the set can be built with $k = 4$ equally spaced planets.
> (b) Check whether $k = 5$ or $k = 6$ equally spaced planets are feasible with the same tooth counts.
>
> **Solution.**
> (a) Test all three constraints for $k = 4$:
> - Coaxial condition:
> $$N_S + 2N_P = 24 + 2(18) = 60 = N_R \quad (\text{pass})$$
> - Assembly condition:
> $$\frac{N_S + N_R}{k} = \frac{24 + 60}{4} = \frac{84}{4} = 21 \quad (\text{integer, pass})$$
> - Adjacency condition:
> $$(N_S + N_P)\sin\!\left(\frac{\pi}{4}\right) = (24 + 18)(0.7071) = 29.70$$
> $$N_P + 2 = 18 + 2 = 20$$
> Since $29.70 > 20$, neighboring planet tips clear each other by $9.70\,m$ (pass).
>
> (b) Test $k = 5$:
> $$\frac{N_S + N_R}{5} = \frac{84}{5} = 16.80 \notin \mathbb{Z} \quad (\text{fails assembly})$$
> Test $k = 6$:
> $$\frac{N_S + N_R}{6} = \frac{84}{6} = 14 \quad (\text{integer, pass})$$
> $$(N_S + N_P)\sin\!\left(\frac{\pi}{6}\right) = (42)(0.5000) = 21.00 > 20 \quad (\text{pass})$$
>
> > [!success] Answer
> > (a) $k = 4$ passes all three conditions (assembly $= 21$; adjacency $29.70 > 20$).
> > (b) $k = 5$ fails assembly ($16.80$ is not an integer). $k = 6$ passes both assembly ($14$) and adjacency ($21.00 > 20$, leaving $1.0\,m$ tip clearance).

## 2. Kinematic analysis of simple, compound and multi-stage epicyclic trains

Because the carrier rotates at angular velocity $\omega_A$ (or speed $n_A$), an observer standing on the stationary frame sees each planet both spinning and orbiting. Trying to write velocity ratios directly in the ground frame invites sign errors. The clean way to remove the orbiting motion is to step onto the carrier: in a reference frame fixed to the carrier $A$, all gear shafts appear stationary, and the epicyclic train reduces to an ordinary fixed-axis gear train.

Let $F$ be the first coaxial gear and $L$ be the last coaxial gear in the train. Their angular velocities relative to the carrier are $\omega_F - \omega_A$ and $\omega_L - \omega_A$. Their ratio is the ordinary **arm-locked train value** $e$:

> [!info] Willis equation (formula method) for epicyclic trains
> $$e = e_{\text{arm locked}} = \frac{\omega_L - \omega_A}{\omega_F - \omega_A} = \frac{n_L - n_A}{n_F - n_A} = (-1)^q \frac{\prod N_{\text{drivers}}}{\prod N_{\text{driven}}}$$
> where $q$ is the number of **external** gear meshes along the path from $F$ to $L$ (internal meshes do not reverse rotation and add $0$ to $q$).
>
> For a **simple planetary train** ($F = S$, intermediate $P$, $L = R$), there is one external mesh ($S\text{--}P$) and one internal mesh ($P\text{--}R$), so $q = 1$:
> $$e_0 = \frac{n_R - n_A}{n_S - n_A} = -\frac{N_S}{N_P}\cdot\frac{N_P}{N_R} = -\frac{N_S}{N_R}$$
> Rearranging gives the **fundamental planetary speed equation**:
> $$N_S n_S + N_R n_R = (N_S + N_R) n_A$$

The **tabular (superposition) method** is algebraically identical to the Willis equation and is often safer when a problem asks for the absolute speed of a planet or when multiple gears share a compound shaft. It splits any epicyclic motion into two elementary rigid-body steps:
1. **Arm locked ($n_A = 0$):** turn the first gear $F$ by $+x$ revolutions and record the resulting revolutions of every gear using ordinary train ratios.
2. **Whole train locked together:** rotate the entire assembly (including the arm) by $+y$ revolutions.
3. **Total motion:** add the two rows column by column. Applying the two known boundary speeds (for example, $n_R = 0$ and $n_S = n_{\text{in}}$) solves immediately for $x$ and $y$.

### Six operating modes of a simple planetary set

A simple planetary set has three coaxial ports ($S$, $R$, $A$). Fixing any one port leaves two ports to act as input and output, giving $3 \times 2 = 6$ distinct kinematic modes (including direct lockup when any two members are clutched together).

| Mode | Fixed member | Input | Output | Speed ratio $n_{\text{out}}/n_{\text{in}}$ | Character |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | Ring $R$ | Sun $S$ | Carrier $A$ | $\dfrac{N_S}{N_S + N_R}$ | Large forward reduction ($< 0.5$) |
| 2 | Sun $S$ | Ring $R$ | Carrier $A$ | $\dfrac{N_R}{N_S + N_R}$ | Moderate forward reduction ($0.5$ to $1$) |
| 3 | Ring $R$ | Carrier $A$ | Sun $S$ | $\dfrac{N_S + N_R}{N_S}$ | Large forward overdrive ($> 2$) |
| 4 | Sun $S$ | Carrier $A$ | Ring $R$ | $\dfrac{N_S + N_R}{N_R}$ | Mild forward overdrive ($1$ to $2$) |
| 5 | Carrier $A$ | Sun $S$ | Ring $R$ | $-\dfrac{N_S}{N_R}$ | Reverse reduction (ordinary train) |
| 6 | Any two locked | Any | Any | $+1$ | Direct drive ($1:1$, zero mesh loss) |

Automatic transmissions exploit this table directly: clutching and braking different combinations of sun, ring, and carrier switches between reduction, overdrive, direct drive, and reverse without shifting gear teeth out of mesh.

One subtle quantity often missed in design is the **pitch-line velocity for tooth bending and contact stress**. A planet tooth sees sliding and rolling only at the relative velocity in the carrier frame, $v_{\text{rel}} = r_S |\omega_S - \omega_A|$, not at the absolute ground-frame velocity $v_{\text{abs}} = r_S |\omega_S|$. In Mode 1 (ring fixed, sun driving carrier), $\omega_A$ shares the same sign as $\omega_S$, so $v_{\text{rel}} < v_{\text{abs}}$: the teeth mesh more slowly than the sun's ground-frame speed suggests.

> [!example] Worked Example 2. All six operating modes, planet speed, and pitch-line velocity
> A simple planetary set has $N_S = 30$, $N_P = 20$, $N_R = 70$, and module $m = 3\text{ mm}$ ($d_S = 90\text{ mm}$). The input shaft rotates at $+1200\text{ rpm}$.
> (a) Find the output speed for all six operating modes.
> (b) For Mode 1 ($R$ fixed, $S \to A$), find the absolute speed of the planet $n_P$ and compare the true relative pitch-line velocity $v_{\text{rel}}$ with the ground-frame sun pitch-line velocity $v_{\text{abs}}$.
>
> **Solution.**
> Check coaxial condition: $N_S + 2N_P = 30 + 2(20) = 70 = N_R$.
> Arm-locked train value:
> $$e_0 = -\frac{N_S}{N_R} = -\frac{30}{70} = -0.4286$$
> Fundamental speed law: $30\,n_S + 70\,n_R = 100\,n_A$.
>
> (a) Evaluate each mode with $n_{\text{in}} = +1200\text{ rpm}$:
> - Mode 1 ($n_R = 0$, $n_S = 1200$):
> $$n_A = \frac{30}{100}(1200) = +360.0\text{ rpm} \quad \left(\frac{n_A}{n_S} = +0.300\right)$$
> - Mode 2 ($n_S = 0$, $n_R = 1200$):
> $$n_A = \frac{70}{100}(1200) = +840.0\text{ rpm} \quad \left(\frac{n_A}{n_R} = +0.700\right)$$
> - Mode 3 ($n_R = 0$, $n_A = 1200$):
> $$n_S = \frac{100}{30}(1200) = +4000.0\text{ rpm} \quad \left(\frac{n_S}{n_A} = +3.333\right)$$
> - Mode 4 ($n_S = 0$, $n_A = 1200$):
> $$n_R = \frac{100}{70}(1200) = +1714.3\text{ rpm} \quad \left(\frac{n_R}{n_A} = +1.429\right)$$
> - Mode 5 ($n_A = 0$, $n_S = 1200$):
> $$n_R = -\frac{30}{70}(1200) = -514.3\text{ rpm} \quad \left(\frac{n_R}{n_S} = -0.429\right)$$
> - Mode 6 (two members locked):
> $$n_{\text{out}} = +1200.0\text{ rpm} \quad (\text{ratio } +1.000)$$
>
> (b) For Mode 1 ($n_S = 1200\text{ rpm}$, $n_A = 360\text{ rpm}$), apply Willis from sun $S$ to planet $P$ (one external mesh, $e_{S\to P} = -N_S/N_P$):
> $$\frac{n_P - n_A}{n_S - n_A} = -\frac{N_S}{N_P} = -\frac{30}{20} = -1.5$$
> $$n_P = 360 - 1.5(1200 - 360) = 360 - 1260 = -900.0\text{ rpm}$$
> Notice the planet spins at $-900\text{ rpm}$ in the ground frame, and at $n_P - n_A = -1260\text{ rpm}$ relative to its own pin bearing on the carrier.
>
> Pitch-line velocities at the sun mesh ($r_S = d_S/2 = 0.045\text{ m}$):
> $$v_{\text{rel}} = r_S \cdot \frac{2\pi |n_S - n_A|}{60} = 0.045 \cdot \frac{2\pi (840)}{60} = 3.958\text{ m/s}$$
> $$v_{\text{abs}} = r_S \cdot \frac{2\pi |n_S|}{60} = 0.045 \cdot \frac{2\pi (1200)}{60} = 5.655\text{ m/s}$$
>
> > [!success] Answer
> > (a) Output speeds: Mode 1 $= +360.0\text{ rpm}$; Mode 2 $= +840.0\text{ rpm}$; Mode 3 $= +4000.0\text{ rpm}$; Mode 4 $= +1714.3\text{ rpm}$; Mode 5 $= -514.3\text{ rpm}$; Mode 6 $= +1200.0\text{ rpm}$.
> > (b) Planet absolute speed $n_P = -900.0\text{ rpm}$; true meshing pitch-line velocity $v_{\text{rel}} = 3.96\text{ m/s}$ (30% lower than the ground-frame value $v_{\text{abs}} = 5.65\text{ m/s}$).

### Compound epicyclic trains (Fergusson's paradox) and multi-stage planetary sets

A simple planetary set has a practical reduction ceiling of about $10:1$ because $N_R/N_S$ cannot grow arbitrarily large without making the sun too small or the ring too big. Two architectures break past that limit.

The first is a **compound epicyclic train**, where two rigidly connected planet gears $B$ and $C$ sit on the same carrier pin and mesh with two coaxial gears $A$ (fixed) and $D$ (output). Because $A\text{--}B$ and $C\text{--}D$ are both external meshes ($q = 2$), the arm-locked train value is **positive**:
$$e = +\frac{N_A N_C}{N_B N_D}$$
When $A$ is fixed ($n_A = 0$) and the arm $a$ is driven, Willis gives:
$$\frac{n_D - n_a}{0 - n_a} = e \implies n_D = n_a(1 - e)$$
When $e$ is close to $1$, the factor $(1 - e)$ becomes tiny and produces a large speed reduction in a single stage. Choosing $e > 1$ makes $D$ rotate opposite to the arm; choosing $e < 1$ makes $D$ rotate in the same sense as the arm. This sensitivity of sign to a one-tooth change is **Fergusson's paradox**: if a single planet meshes with three coaxial gears of $100$ (fixed), $99$, and $101$ teeth on a unit-speed carrier ($n_a = +1$), the $99$-tooth gear creeps backward at $-1/99\text{ rev}$ per arm turn while the $101$-tooth gear creeps forward at $+1/101\text{ rev}$.

![[epicyclic-modes-and-fergusson.webp|680]]
*Figure 2. Left: output-to-input speed ratios across all six modes of the simple planetary set in Worked Example 2. Right: axial section of the compound Fergusson epicyclic train in Worked Example 3 ($N_A = 100$ fixed, $N_B = 20$, $N_C = 21$, $N_D = 99$ output).*

> [!example] Worked Example 3. Compound epicyclic train (Fergusson form) by both Willis and table
> In the compound epicyclic train of Figure 2 (right), gear $A$ ($N_A = 100$) is fixed to the frame. Compound planets $B$ ($N_B = 20$) and $C$ ($N_C = 21$) are keyed together on the carrier pin and mesh with $A$ and output gear $D$ ($N_D = 99$), respectively. All gears share the same module. The carrier arm $a$ rotates at $n_a = +1000\text{ rpm}$.
> Find the coaxial check, the output speed $n_D$, the overall velocity ratio, and the absolute speed of the compound planet $n_B = n_C$.
>
> **Solution.**
> Check coaxial center distances:
> $$N_A + N_B = 100 + 20 = 120, \qquad N_D + N_C = 99 + 21 = 120 \quad (\text{coaxial})$$
>
> **Method 1 (Willis equation).** From $F = A$ to $L = D$, there are two external meshes ($A\text{--}B$ and $C\text{--}D$), so $q = 2$ and $e$ is positive:
> $$e = +\frac{N_A N_C}{N_B N_D} = +\frac{100 \times 21}{20 \times 99} = +\frac{35}{33} = +1.06061$$
> With $n_A = 0$ and $n_a = +1000\text{ rpm}$:
> $$\frac{n_D - 1000}{0 - 1000} = \frac{35}{33} \implies n_D = 1000\left(1 - \frac{35}{33}\right) = 1000\left(-\frac{2}{33}\right) = -60.61\text{ rpm}$$
> Overall velocity ratio:
> $$VR = \frac{n_a}{n_D} = \frac{1000}{-60.606} = -16.50$$
>
> **Method 2 (Tabular check + planet speed).**
>
> | Step | Arm $a$ | Gear $A$ (100T) | Compound $B/C$ (20T/21T) | Gear $D$ (99T) |
> | :--- | :--- | :--- | :--- | :--- |
> | 1. Arm fixed, $A$ turns $+x$ | $0$ | $+x$ | $-\dfrac{100}{20}x = -5x$ | $+\dfrac{35}{33}x$ |
> | 2. All locked, $+y$ | $+y$ | $+y$ | $+y$ | $+y$ |
> | Total | $y$ | $x + y$ | $-5x + y$ | $\dfrac{35}{33}x + y$ |
>
> From $n_a = y = +1000\text{ rpm}$ and $n_A = x + y = 0 \implies x = -1000\text{ rpm}$:
> $$n_D = \frac{35}{33}(-1000) + 1000 = -60.61\text{ rpm}$$
> $$n_B = n_C = -5(-1000) + 1000 = +6000.0\text{ rpm}$$
>
> > [!success] Answer
> > Coaxial check passes ($120 = 120$). Output speed $n_D = -60.61\text{ rpm}$ (opposite to the arm, $VR = -16.50$). Compound planet speed $n_B = n_C = +6000.0\text{ rpm}$.

A second way to reach high ratios without the efficiency penalty of Fergusson's paradox (Section 3) is to cascade two or more simple planetary stages in series by splining the carrier of Stage 1 directly to the sun of Stage 2.

> [!example] Worked Example 4. Two-stage coupled planetary reducer
> A two-stage coaxial planetary gearbox drives an industrial winch. Both rings are fixed to the housing ($n_{R1} = n_{R2} = 0$).
> - Stage 1: $N_{S1} = 20$, $N_{P1} = 20$, $N_{R1} = 60$. Input drives $S_1$ at $n_{S1} = 1800\text{ rpm}$.
> - Stage 2: $N_{S2} = 24$, $N_{P2} = 18$, $N_{R2} = 60$. Carrier $A_1$ is splined directly to sun $S_2$ ($n_{S2} = n_{A1}$).
> Find the intermediate speed $n_{A1}$, the final output speed $n_{A2}$, and the overall velocity ratio.
>
> **Solution.**
> Stage 1 (Mode 1, $R_1$ fixed):
> $$n_{A1} = \frac{N_{S1}}{N_{S1} + N_{R1}} n_{S1} = \frac{20}{20 + 60}(1800) = 0.25(1800) = 450.0\text{ rpm}$$
> Stage 2 (Mode 1, $R_2$ fixed, $n_{S2} = n_{A1} = 450.0\text{ rpm}$):
> $$n_{A2} = \frac{N_{S2}}{N_{S2} + N_{R2}} n_{S2} = \frac{24}{24 + 60}(450.0) = \frac{2}{7}(450.0) = 128.57\text{ rpm}$$
> Overall velocity ratio:
> $$VR = \frac{n_{S1}}{n_{A2}} = \frac{1800}{128.571} = 4 \times 3.5 = 14.00$$
>
> > [!success] Answer
> > Intermediate carrier speed $n_{A1} = 450.0\text{ rpm}$; final output speed $n_{A2} = 128.57\text{ rpm}$; overall reduction ratio $VR = 14.00:1$ (same direction as input).

> [!tip] Quick fact
> For coupled multi-stage epicyclic trains with stationary rings, solve each stage sequentially with Willis and multiply the stage ratios; when two stages are cross-coupled (for example, a shared ring or shared carrier), write one Willis equation per stage plus the coupling equalities and solve simultaneously.

## 3. Torque equilibrium, holding torque, circulating power and efficiency

A planetary gearbox has three external coaxial shafts (sun, carrier, ring) that cross the boundary of the housing. At steady speed (zero angular acceleration), Newton's rotational law applied to the entire gearbox as a single control volume requires the sum of all external torques acting **on** the gearbox to vanish. Simultaneously, conservation of energy requires the sum of shaft powers entering the gearbox to equal the power lost to mesh and bearing friction.

> [!info] Global torque equilibrium and power balance
> With all external torques $T_S, T_A, T_R$ defined positive in the same rotational sense (acting **on** the gearbox from outside):
> $$\sum T = T_S + T_A + T_R = 0$$
> $$P_{\text{in}} + P_{\text{out}} + P_{\text{hold}} = T_S \omega_S + T_A \omega_A + T_R \omega_R = P_{\text{loss}} \ge 0$$
> Since a stationary (fixed) member has $\omega = 0$, it transmits zero mechanical power ($P_{\text{hold}} = 0$), yet it **must** supply a nonzero **holding torque** from the mounting bolts or brake band whenever $T_{\text{out}} \neq T_{\text{in}}$.
>
> For a **frictionless** simple planetary set ($\eta = 1$), substituting $\omega_A = (N_S \omega_S + N_R \omega_R)/(N_S + N_R)$ forces the fixed torque proportions:
> $$T_S : T_R : T_A = N_S : N_R : -(N_S + N_R)$$

The torque proportion $T_S : T_R : T_A = N_S : N_R : -(N_S + N_R)$ holds in **every** frictionless operating mode of a simple planetary set, regardless of which member is fixed or whether the unit is acting as a reducer, overdrive, or differential. The carrier always carries the largest torque magnitude ($|T_A| = |T_S| + |T_R|$), while the sun always carries the smallest.

When mechanical efficiency $\eta < 1$ is specified for a reducer (say $R$ fixed, $S \to A$), the output load torque drops by the factor $\eta$:
$$T_{A,\text{load}} = \eta\,T_S\,\frac{\omega_S}{\omega_A}$$
Because the external torque balance $T_S + T_A + T_R = 0$ still holds exactly (with $T_A = -T_{A,\text{load}}$ acting against the output motion), the holding torque supplied by the frame on the fixed ring becomes:
$$T_{R,\text{hold}} = T_{A,\text{load}} - T_S$$
Notice that friction **reduces** the required holding torque compared to the ideal lossless case, because friction inside the housing helps resist the output load.

At the gear tooth level, the sun torque $T_S$ splits across $k$ planets at pitch radius $r_S = m N_S/2$. Because manufacturing tolerances in carrier pin spacing and tooth thickness prevent perfectly identical sharing, design standards (such as AGMA 6123) apply a **mesh load-sharing factor** $K_\gamma$ (typically $1.10$ to $1.25$ for a floating sun with $k = 3$ or $4$ planets):
$$W_{t,\text{avg}} = \frac{T_S}{k\,r_S}, \qquad W_{t,\text{design}} = K_\gamma W_{t,\text{avg}}$$

> [!example] Worked Example 5. Holding torque, efficiency effect, and planet tooth load
> The 4-planet reducer from Worked Example 1 ($N_S = 24$, $N_P = 18$, $N_R = 60$, $k = 4$, $m = 3\text{ mm}$) runs in Mode 1 (ring $R$ fixed, sun $S$ input, carrier $A$ output). Input power is $P_{\text{in}} = 15\text{ kW}$ at $n_S = 1500\text{ rpm}$.
> (a) Find the input torque $T_S$, output speed $n_A$, ideal output torque, and ideal ring holding torque.
> (b) Repeat for an overall efficiency of $\eta = 97\%$.
> (c) Find the average tangential tooth load per planet and the design tooth load using a load-sharing factor $K_\gamma = 1.15$.
>
> **Solution.**
> (a) Sun angular velocity and input torque:
> $$\omega_S = \frac{2\pi(1500)}{60} = 157.08\text{ rad/s}$$
> $$T_S = \frac{P_{\text{in}}}{\omega_S} = \frac{15\,000\text{ W}}{157.08\text{ rad/s}} = 95.49\text{ N}\cdot\text{m}$$
> Velocity ratio and carrier speed:
> $$VR = \frac{N_S + N_R}{N_S} = \frac{24 + 60}{24} = 3.50$$
> $$n_A = \frac{1500}{3.50} = 428.57\text{ rpm}, \qquad \omega_A = \frac{2\pi(428.57)}{60} = 44.88\text{ rad/s}$$
> Ideal ($\eta = 100\%$) output load torque and ring holding torque:
> $$T_{A,\text{load,ideal}} = 3.50 \times 95.49 = 334.23\text{ N}\cdot\text{m}$$
> $$T_{R,\text{hold,ideal}} = T_{A,\text{load,ideal}} - T_S = 334.23 - 95.49 = 238.73\text{ N}\cdot\text{m}$$
> (Check via $N_R/N_S$: $95.49 \times 60/24 = 238.73\text{ N}\cdot\text{m}$.)
>
> (b) With $\eta = 0.97$:
> $$P_{\text{out}} = 0.97(15\text{ kW}) = 14.55\text{ kW}$$
> $$T_{A,\text{load}} = \frac{14\,550\text{ W}}{44.88\text{ rad/s}} = 324.20\text{ N}\cdot\text{m}$$
> $$T_{R,\text{hold}} = T_{A,\text{load}} - T_S = 324.20 - 95.49 = 228.71\text{ N}\cdot\text{m}$$
> Both $T_S$ and $T_R$ act in the positive input direction on the gearbox, balancing the resisting load torque $T_A = -324.20\text{ N}\cdot\text{m}$: $95.49 + 228.71 - 324.20 = 0$.
>
> (c) Sun pitch radius $r_S = m N_S / 2 = 3(24)/2 = 36\text{ mm} = 0.036\text{ m}$:
> $$W_{t,\text{avg}} = \frac{T_S}{k\,r_S} = \frac{95.49\text{ N}\cdot\text{m}}{4(0.036\text{ m})} = 663.15\text{ N}$$
> $$W_{t,\text{design}} = 1.15 \times 663.15\text{ N} = 762.62\text{ N}$$
>
> > [!success] Answer
> > (a) $T_S = 95.49\text{ N}\cdot\text{m}$, $n_A = 428.57\text{ rpm}$, ideal $T_{A,\text{load}} = 334.23\text{ N}\cdot\text{m}$, ideal $T_{R,\text{hold}} = 238.73\text{ N}\cdot\text{m}$.
> > (b) At $\eta = 97\%$: $T_{A,\text{load}} = 324.20\text{ N}\cdot\text{m}$, $T_{R,\text{hold}} = 228.71\text{ N}\cdot\text{m}$ (same sense as $T_S$).
> > (c) $W_{t,\text{avg}} = 663.2\text{ N}$ per planet; $W_{t,\text{design}} = 762.6\text{ N}$.

### Rolling power and circulating-power efficiency

A common misconception is that an epicyclic gear train must have the same efficiency as its arm-locked gear train $\eta_0$. In fact, an epicyclic train can be **more efficient** than $\eta_0$ or **far less efficient** than $\eta_0$. The outcome depends on how much power actually crosses the gear teeth.

Step back into the carrier frame. The only power that suffers gear-mesh friction is the **rolling (relative) power** transmitted across the teeth in the carrier frame:
$$P_{\text{roll}} = T_i (\omega_i - \omega_A)$$
The remaining power, called **coupling (or carried) power** $T_i \omega_A$, rides straight through as rigid-body rotation of the carrier with zero tooth sliding and therefore zero mesh loss.

- **Simple planetary reducer (Mode 1, $R$ fixed, $S \to A$):** only a fraction $(1 - \omega_A/\omega_S) = N_R/(N_S + N_R)$ of the input power passes through the meshes; the rest rides with the carrier. With two meshes of efficiency $\eta_{\text{pair}}$, the arm-locked efficiency is $\eta_0 = \eta_{\text{pair}}^2$, and the overall efficiency is higher than $\eta_0$:
$$\eta = \frac{1 + |e_0|\,\eta_0}{1 + |e_0|} \quad \text{with } |e_0| = \frac{N_S}{N_R} \implies \eta = \frac{N_R + N_S \eta_0}{N_R + N_S} \quad (\text{exact torque-ratio form: } \eta = \frac{1 + \frac{N_R}{N_S}\eta_0}{1 + \frac{N_R}{N_S}})$$
Check the limiting direction carefully: the mesh loss is $(1 - \eta_0) P_{\text{roll}}$, so:
$$\eta = \frac{P_{\text{out}}}{P_{\text{in}}} = 1 - (1 - \eta_0)\frac{P_{\text{roll}}}{P_{\text{in}}} = 1 - (1 - \eta_0)\frac{N_R}{N_S + N_R} = \frac{N_S + N_R \eta_0}{N_S + N_R}$$
Notice that when $N_R \to 0$ (direct coupling), $\eta \to 1$; when $N_R \gg N_S$, $\eta \to \eta_0$. In every case, $\eta > \eta_0$.

- **Compound Fergusson train ($A$ fixed, arm $a$ input, $D$ output, $e_0 > 1$):** here $n_D = n_a(1 - e_0)$ is tiny, so output torque $T_D$ is huge. In the carrier frame, gear $D$ rotates at $\omega_D - \omega_a = -e_0 \omega_a$, which is **much faster** than its ground speed $\omega_D$. Consequently, the rolling power circulating inside the gear loop exceeds the actual output power by a large factor:
$$\frac{|P_{\text{roll},D}|}{P_{\text{out}}} = \frac{e_0}{e_0 - 1} = |VR| + 1$$
Every mesh loss multiplies by that circulating-power ratio. Applying the exact power-flow condition in the carrier frame (where power flows from $D$ toward $A$ relative to the carrier when $e_0 > 1$) yields:
$$\eta = \frac{e_0 - 1}{e_0/\eta_0 - 1} = \frac{\eta_0(e_0 - 1)}{e_0 - \eta_0} \qquad (e_0 > 1)$$
As $e_0 \to 1$ at high ratios, $\eta$ drops toward zero. If $e_0 < 1/\eta_0$ in reverse drive, the train even becomes **self-locking** ($\eta \le 0$).

![[epicyclic-torque-and-efficiency.webp|680]]
*Figure 3. Left: global control-volume torque equilibrium for Worked Example 5 at $\eta = 97\%$. Right: overall mechanical efficiency versus speed reduction ratio $i = |\omega_{\text{in}}/\omega_{\text{out}}|$ at $\eta_{\text{pair}} = 98.5\%$ ($\eta_0 = 97.0\%$), contrasting a simple planetary set ($\eta > \eta_0$) against a compound Fergusson train whose circulating power lowers $\eta$ to $24.6\%$ at $i = 99$.*

> [!example] Worked Example 6. Simple planetary efficiency versus Fergusson efficiency loss
> Each gear mesh has a meshing efficiency of $\eta_{\text{pair}} = 98.5\%$, so a two-mesh arm-locked train has $\eta_0 = 0.985^2 = 0.970225$ ($97.02\%$).
> (a) Compute the rolling-power fraction and overall efficiency of the simple planetary reducer in Worked Example 5 ($N_S = 24$, $N_R = 60$, $VR = 3.5$).
> (b) Compute the circulating-power ratio and overall efficiency of the Fergusson compound train in Worked Example 3 ($e_0 = 35/33$, $|VR| = 16.5$), and repeat if the ratio is pushed to $|VR| = 99$ ($e_0 = 100/99$).
>
> **Solution.**
> (a) Simple planetary reducer ($R$ fixed, $S \to A$):
> $$\frac{P_{\text{roll}}}{P_{\text{in}}} = \frac{\omega_S - \omega_A}{\omega_S} = \frac{N_R}{N_S + N_R} = \frac{60}{84} = 0.7143 \quad (71.43\%)$$
> $$\eta = 1 - (1 - 0.970225)(0.7143) = 1 - 0.02127 = 0.9787 \quad (97.87\%)$$
> Because $28.57\%$ of the input power rides directly through the carrier without tooth sliding, $\eta = 97.87\%$ exceeds the arm-locked efficiency $\eta_0 = 97.02\%$.
>
> (b) Fergusson compound train ($e_0 = 35/33 = 1.06061$, $|VR| = 16.5$):
> $$\frac{|P_{\text{roll},D}|}{P_{\text{out}}} = \frac{e_0}{e_0 - 1} = \frac{35/33}{2/33} = 17.50$$
> The gear teeth transmit $17.5\times$ the useful output power internally. Overall efficiency:
> $$\eta = \frac{\eta_0(e_0 - 1)}{e_0 - \eta_0} = \frac{0.970225(0.060606)}{1.060606 - 0.970225} = \frac{0.058802}{0.090381} = 0.6506 \quad (65.06\%)$$
> Pushing the same architecture to $|VR| = 99$ ($e_0 = 100/99 = 1.01010$):
> $$\eta = \frac{0.970225(0.010101)}{1.010101 - 0.970225} = \frac{0.009800}{0.039876} = 0.2458 \quad (24.58\%)$$
>
> > [!success] Answer
> > (a) Simple planetary ($VR = 3.5$): rolling power is $71.43\%$ of input power and $\eta = 97.87\%$ (exceeds $\eta_0 = 97.02\%$).
> > (b) Fergusson compound: at $|VR| = 16.5$, internal rolling power is $17.50\times$ output power and $\eta = 65.06\%$; at $|VR| = 99$, efficiency drops to $24.58\%$.

> [!tip] Quick fact
> Avoid a single-stage Fergusson compound train for continuous power transmission at high reduction ratios: its circulating power grows as $|VR| + 1$, which turns input power into heat and overloads the teeth. Use two-stage simple planetary reducers instead.

## 4. Differentials: bevel, planetary, limited-slip and torque-biasing drives

When a vehicle rounds a curve of centerline radius $R$ with axle track width $T$, the outer tire travels along radius $R + T/2$ while the inner tire travels along radius $R - T/2$. If both wheels were locked to a single solid axle, at least one tire would scrub against the pavement and increase drivetrain torque and tire wear. A **differential** solves this by leaving all three coaxial ports of an epicyclic gear train free to rotate ($F = 2$): the engine drives the carrier (cage), and the left and right half-shafts form the two outputs.

### Open bevel differential

An automotive open differential is a **symmetric bevel epicyclic train**. The driveshaft pinion drives the ring (crown) gear bolted to the differential **cage** (carrier) at speed $n_c$. Inside the cage sit two identical **side gears** (left $L$ and right $R$, $N_L = N_R$) meshing with spider (planet) bevel pinions mounted on cross-pins carried by the cage.

Locking the cage ($n_c = 0$) makes the two side gears rotate in opposite directions at equal speed, so $e = -N_L/N_R = -1$. Substituting $e = -1$ into the Willis equation gives the differential speed law:

> [!info] Open bevel differential kinematics and torque split
> **Speed law:**
> $$\frac{n_R - n_c}{n_L - n_c} = -1 \implies n_c = \frac{n_L + n_R}{2}$$
> The cage speed is always the arithmetic mean of the two axle speeds. On a turn of centerline radius $R$ and track width $T$ with no tire slip:
> $$n_{\text{outer}} = n_c\left(1 + \frac{T}{2R}\right), \qquad n_{\text{inner}} = n_c\left(1 - \frac{T}{2R}\right)$$
> **Ideal torque split:** because the spider pinions act as symmetric balance levers between identical pitch radii, frictionless equilibrium enforces equal torque on both half-shafts regardless of speed difference:
> $$T_L = T_R = \frac{T_c}{2}$$

Equal torque is both the virtue and the fatal weakness of an open differential. On a **split-$\mu$ surface** (one tire on ice, one on dry asphalt), the tire on ice caps the torque it can react against the road at $T_{\min}$. Because the spider gears balance the two sides equally, the tire on dry asphalt can receive at most $T_{\min}$ as well. Total vehicle propulsion torque is therefore capped at $T_{\text{tot}} = 2 T_{\min}$. If one wheel lifts off the ground ($T_{\min} = 0$), the other wheel receives zero torque and the vehicle cannot move.

### Limited-slip differentials (LSD) and Torque Bias Ratio (TBR)

A **limited-slip differential** intentionally introduces controlled internal friction between the side gears and the cage so that the high-traction wheel can carry more torque than the low-traction wheel. Two mechanical families dominate automotive and off-road applications:
1. **Clutch-pack (preload + ramp) LSD:** friction plates press the side gears against the cage, creating an internal locking torque $T_f$ that transfers torque from the faster-spinning wheel to the slower wheel ($T_{\text{high}} = T_{\text{low}} + 2T_f$).
2. **Helical / worm-gear torque-sensing LSD (Torsen):** helical or worm-wheel planet gears generate axial and radial separating forces proportional to the transmitted torque itself. Those separating forces create internal friction without wear clutches.

A torque-sensing LSD is rated by its **Torque Bias Ratio (TBR)**, the maximum ratio of torque delivered to the high-traction wheel divided by the torque supported by the low-traction wheel:
$$\text{TBR} = \frac{T_{\text{high}}}{T_{\text{low}}} \implies T_{\text{tot}} = T_{\text{low}} + T_{\text{high}} = (1 + \text{TBR})\,T_{\text{low}}$$
Typical helical LSDs have $\text{TBR} = 2.5:1$ to $4:1$. Because the bias is multiplicative, a pure Torsen still requires a nonzero $T_{\text{low}}$ to multiply; if one tire is completely airborne ($T_{\text{low}} = 0$), lightly applying the service brake creates artificial resistance torque on the airborne wheel so the TBR can multiply it to the grounded wheel.

> [!example] Worked Example 7. Open bevel differential vs. 3:1 Torsen LSD on a turn and on split-$\mu$ ice
> A rear-wheel-drive vehicle has a final-drive bevel ratio of $3.90:1$ ($\eta_{\text{fd}} = 96\%$) and track width $T = 1.56\text{ m}$. The propeller shaft delivers $T_{\text{prop}} = 320\text{ N}\cdot\text{m}$ at $n_{\text{prop}} = 2400\text{ rpm}$.
> (a) Find the cage speed $n_c$, cage torque $T_c$, and the outer and inner wheel speeds during a steady turn of radius $R = 12\text{ m}$.
> (b) On a split-$\mu$ road where the left wheel on ice can support at most $T_{L,\max} = 120\text{ N}\cdot\text{m}$ while the right wheel on dry asphalt can support up to $600\text{ N}\cdot\text{m}$, compare the total tractive axle torque produced by an open differential and by a Torsen LSD with $\text{TBR} = 3:1$.
>
> **Solution.**
> (a) Cage speed and cage torque:
> $$n_c = \frac{n_{\text{prop}}}{3.90} = \frac{2400}{3.90} = 615.38\text{ rpm}$$
> $$T_c = \eta_{\text{fd}} \times 3.90 \times T_{\text{prop}} = 0.96 \times 3.90 \times 320\text{ N}\cdot\text{m} = 1198.08\text{ N}\cdot\text{m}$$
> On dry uniform pavement, each axle carries $T_c/2 = 599.04\text{ N}\cdot\text{m}$.
> On a turn of radius $R = 12\text{ m}$ with $T/(2R) = 1.56 / 24 = 0.065$:
> $$n_{\text{outer}} = 615.38(1 + 0.065) = 655.38\text{ rpm}$$
> $$n_{\text{inner}} = 615.38(1 - 0.065) = 575.38\text{ rpm}$$
> Check mean: $(655.38 + 575.38)/2 = 615.38\text{ rpm} = n_c$.
>
> (b) Split-$\mu$ traction capacity ($T_{L,\max} = 120\text{ N}\cdot\text{m}$):
> - **Open differential:** $T_R = T_L = 120.0\text{ N}\cdot\text{m}$, so
> $$T_{\text{tot,open}} = 2(120.0) = 240.0\text{ N}\cdot\text{m}$$
> - **Torsen LSD ($\text{TBR} = 3:1$):** the right wheel can carry up to $3 T_{L,\max} = 360.0\text{ N}\cdot\text{m}$ (well below its $600\text{ N}\cdot\text{m}$ road limit), so
> $$T_{\text{tot,LSD}} = (1 + 3)(120.0) = 480.0\text{ N}\cdot\text{m}$$
> The LSD doubles usable tractive torque on the same icy patch.
>
> > [!success] Answer
> > (a) $n_c = 615.4\text{ rpm}$, $T_c = 1198.1\text{ N}\cdot\text{m}$, $n_{\text{outer}} = 655.4\text{ rpm}$, $n_{\text{inner}} = 575.4\text{ rpm}$.
> > (b) Split-$\mu$ total tractive torque: $240.0\text{ N}\cdot\text{m}$ (open differential) vs. $480.0\text{ N}\cdot\text{m}$ (Torsen $3:1$ LSD, with $360.0\text{ N}\cdot\text{m}$ on the dry wheel).

### Planetary AWD center differentials (asymmetric torque split)

In an all-wheel-drive (AWD) vehicle, a center differential allows the front and rear axles to turn at different speeds while cornering, yet designers often want more torque sent to the rear axle than the front (for example, $33/67$ or $40/60$ front/rear) to improve handling under acceleration. A symmetric bevel differential can only split torque $50/50$. A **simple planetary set** used as a center differential delivers an exact asymmetric split automatically: the transmission drives the carrier $A$, the sun $S$ drives the front axle, and the ring $R$ drives the rear axle.

From Section 3's torque proportion $T_S : T_R : T_A = N_S : N_R : -(N_S + N_R)$, the frictionless front/rear torque fractions are fixed purely by the tooth counts:
$$\frac{T_{\text{front}}}{T_c} = \frac{N_S}{N_S + N_R}, \qquad \frac{T_{\text{rear}}}{T_c} = \frac{N_R}{N_S + N_R}$$
Meanwhile, the axle speeds obey the fundamental planetary speed law $N_S n_S + N_R n_R = (N_S + N_R) n_c$.

![[differential-types-and-torque.webp|680]]
*Figure 4. Left: asymmetric planetary AWD center differential ($N_S = 36$, $N_R = 72$) splitting carrier torque $33.3\%$ front and $66.7\%$ rear. Right: total axle tractive torque $T_L + T_R$ on a split-$\mu$ surface as a function of the traction-limited wheel torque $T_{\min}$ for an open differential, a $3:1$ Torsen LSD, and a fully locked differential.*

> [!example] Worked Example 8. Planetary AWD center differential torque split and slip speed
> An AWD center differential uses a simple planetary set with $N_S = 36$ (front output), $N_P = 18$, and $N_R = 72$ (rear output). The transmission drives the carrier at $T_c = 600\text{ N}\cdot\text{m}$ and $n_c = 1000\text{ rpm}$.
> (a) Find the front and rear torque split (percentage and $\text{N}\cdot\text{m}$).
> (b) If the front tires hit gravel and spin up to $n_S = 1300\text{ rpm}$ while the carrier stays at $n_c = 1000\text{ rpm}$, find the rear axle speed $n_R$.
>
> **Solution.**
> (a) Check coaxial condition: $36 + 2(18) = 72 = N_R$.
> Torque split:
> $$T_{\text{front}} = \frac{N_S}{N_S + N_R} T_c = \frac{36}{36 + 72}(600) = \frac{1}{3}(600) = 200.0\text{ N}\cdot\text{m} \quad (33.33\%)$$
> $$T_{\text{rear}} = \frac{N_R}{N_S + N_R} T_c = \frac{72}{108}(600) = \frac{2}{3}(600) = 400.0\text{ N}\cdot\text{m} \quad (66.7\%)$$
>
> (b) Apply the fundamental planetary speed law $N_S n_S + N_R n_R = (N_S + N_R) n_c$:
> $$36(1300) + 72\,n_R = 108(1000)$$
> $$72\,n_R = 108\,000 - 46\,800 = 61\,200 \implies n_R = 850.0\text{ rpm}$$
>
> > [!success] Answer
> > (a) Front axle (sun): $33.3\%$ ($200.0\text{ N}\cdot\text{m}$); rear axle (ring): $66.7\%$ ($400.0\text{ N}\cdot\text{m}$).
> > (b) When $n_S = 1300\text{ rpm}$, the rear axle slows to $n_R = 850.0\text{ rpm}$.

> [!tip] Quick fact
> In an open bevel differential, if one wheel is held stationary ($n_L = 0$), the opposite wheel spins at **twice** the cage speed ($n_R = 2n_c$); in a planetary center differential, the speed change is weighted inversely by tooth count ($\Delta n_R / \Delta n_S = -N_S/N_R$).

## 5. Intermittent-motion mechanisms: external and internal Geneva drives

Packaging lines, rotary indexing tables, film projectors, and turret tool changers must convert continuous rotation from an electric motor into an exact cycle of **index** (advance by $2\pi/n$ radians) followed by **dwell** (hold dead still while a cutting, filling, or inspection operation occurs). The classic mechanical solution introduced in [[Mechanisms, Linkages and Mobility]] is the **Geneva drive** (Maltese cross mechanism).

A Geneva drive has two moving links: a continuously rotating **driver crank** (link 1, speed $\omega_1$) carrying a roller pin at radius $a$ and a circular locking disk, and a slotted **Geneva wheel** (link 2, with $n \ge 3$ equally spaced radial slots) separated by center distance $C$.

To prevent impact velocity shock at the instant the pin enters or leaves a slot, the slot centerline must be **tangent** to the pin's circular path at entry and exit. That tangency requirement forms a right triangle between the two centers and the pin at entry, locking the geometry to a single dimensionless ratio $\lambda$:

> [!info] Exact geometry and kinematics of an external Geneva drive ($n \ge 3$ slots)
> Let $\varphi$ be the driver crank angle measured from the line of centers ($\varphi = 0$ at mid-index), and $\beta$ be the wheel angle measured from the line of centers.
> - **Geometry (right triangle at entry):**
> $$\lambda = \frac{a}{C} = \sin\!\left(\frac{\pi}{n}\right), \qquad a = C\sin\!\left(\frac{\pi}{n}\right), \qquad b = \sqrt{C^2 - a^2} = C\cos\!\left(\frac{\pi}{n}\right)$$
> - **Motion and dwell angles (one full crank turn $= 2\pi$):**
> $$\theta_{\text{index}} = \pi - \frac{2\pi}{n}, \qquad \theta_{\text{dwell}} = \pi + \frac{2\pi}{n}, \qquad \text{Motion-to-cycle ratio} = \frac{1}{2} - \frac{1}{n}$$
> - **Wheel position, angular velocity, and angular acceleration** (valid for $|\varphi| \le \frac{\pi}{2} - \frac{\pi}{n}$):
> $$\tan\beta = \frac{\lambda\sin\varphi}{1 - \lambda\cos\varphi}$$
> $$\frac{\omega_2}{\omega_1} = \frac{\lambda(\cos\varphi - \lambda)}{1 - 2\lambda\cos\varphi + \lambda^2}$$
> $$\frac{\alpha_2}{\omega_1^2} = -\frac{\lambda(1 - \lambda^2)\sin\varphi}{(1 - 2\lambda\cos\varphi + \lambda^2)^2}$$
> - **Peak angular velocity** (occurs at mid-index $\varphi = 0$):
> $$\left(\frac{\omega_2}{\omega_1}\right)_{\max} = \frac{\lambda}{1 - \lambda}$$
> - **Nonzero entry/exit acceleration (infinite jerk shock)** at $\varphi = \mp\left(\frac{\pi}{2} - \frac{\pi}{n}\right)$:
> $$\left|\frac{\alpha_2}{\omega_1^2}\right|_{\text{entry}} = \frac{\lambda}{\sqrt{1 - \lambda^2}} = \tan\!\left(\frac{\pi}{n}\right)$$
> - **Peak acceleration angle** (found by setting $d\alpha_2/d\varphi = 0$):
> $$\cos\varphi_{\max} = \sqrt{\left(\frac{1 + \lambda^2}{4\lambda}\right)^2 + 2} - \frac{1 + \lambda^2}{4\lambda}$$

Look closely at the entry acceleration formula $\alpha_{\text{entry}}/\omega_1^2 = \tan(\pi/n)$. Even though the tangency condition forces the wheel angular velocity to start cleanly at zero ($\omega_2 = 0$), the wheel angular acceleration jumps **instantaneously** from $0$ to $\omega_1^2 \tan(\pi/n)$. An instantaneous step in acceleration means **infinite jerk** ($d\alpha_2/dt = \infty$) at both entry and exit, producing an audible click, contact stress spikes on the pin and slot walls, and structural vibration at high speed.

### Internal Geneva drive

Placing the driver crank **inside** the pitch circle of the slotted wheel yields an **internal Geneva drive**. The tangency triangle at entry is identical ($\lambda = \sin(\pi/n)$), so $a$ and $b$ are unchanged, but the crank now sweeps the **major** arc during engagement instead of the minor arc:
Motion and dwell angles reverse relative to the external layout: $\theta_{\text{index}} = \pi + \frac{2\pi}{n}$ (always $> 180^\circ$) and $\theta_{\text{dwell}} = \pi - \frac{2\pi}{n}$ (always $< 180^\circ$). The internal wheel also rotates in the **same** direction as the driver crank, whereas an external wheel reverses rotation. Replacing $\lambda$ by $-\lambda$ (or shifting $\varphi$ by $\pi$) yields the exact internal formulas for $|\varphi| \le \frac{\pi}{2} + \frac{\pi}{n}$:
$$\frac{\omega_2}{\omega_1} = \frac{\lambda(\lambda + \cos\varphi)}{1 + 2\lambda\cos\varphi + \lambda^2}, \qquad \left(\frac{\omega_2}{\omega_1}\right)_{\max} = \frac{\lambda}{1 + \lambda}$$
$$\left|\frac{\alpha_2}{\omega_1^2}\right|_{\max} = \left|\frac{\alpha_2}{\omega_1^2}\right|_{\text{entry}} = \tan\!\left(\frac{\pi}{n}\right)$$
Notice two major dynamic advantages of the internal Geneva: its peak velocity $\lambda/(1+\lambda)$ is far lower than the external value $\lambda/(1-\lambda)$, and its acceleration decreases monotonically away from entry so the **maximum acceleration is simply the entry value** $\tan(\pi/n)$ with no higher interior peak. The tradeoff is a short dwell fraction and a cantilevered wheel shaft (since the crank occupies the wheel's interior).

### Geneva parameters by slot count

| Slots $n$ | $\lambda = \sin(\pi/n)$ | Ext. motion fraction | Ext. $\omega_{\max}/\omega_1$ | Entry $\alpha/\omega_1^2 = \tan(\pi/n)$ | Ext. $\alpha_{\max}/\omega_1^2$ | Int. $\omega_{\max}/\omega_1$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 3 | 0.8660 | 1/6 (16.7%) | 6.464 | 1.732 | 31.392 | 0.464 |
| 4 | 0.7071 | 1/4 (25.0%) | 2.414 | 1.000 | 5.407 | 0.414 |
| 5 | 0.5878 | 3/10 (30.0%) | 1.426 | 0.727 | 2.299 | 0.370 |
| 6 | 0.5000 | 1/3 (33.3%) | 1.000 | 0.577 | 1.350 | 0.333 |
| 8 | 0.3827 | 3/8 (37.5%) | 0.620 | 0.414 | 0.700 | 0.277 |
| 10 | 0.3090 | 2/5 (40.0%) | 0.447 | 0.325 | 0.465 | 0.236 |

The table explains why a 3-slot external Geneva is almost never used in industrial machinery: its peak acceleration reaches $31.39\,\omega_1^2$, nearly six times worse than a 4-slot unit ($5.41\,\omega_1^2$) and twenty-three times worse than a 6-slot unit ($1.35\,\omega_1^2$).

![[geneva-external-vs-internal.webp|680]]
*Figure 5. Dimensionless angular velocity ratio $\omega_2/\omega_1$ (left) and angular acceleration ratio $\alpha_2/\omega_1^2$ (right) versus crank angle $\varphi$ for 4-slot external, 6-slot external, and 4-slot internal Geneva drives. Vertical dotted segments mark the discontinuous entry and exit acceleration jumps (infinite jerk).*

> [!example] Worked Example 9. External vs. internal 4-slot Geneva drive kinematics
> A rotary indexing station uses a 4-slot Geneva drive with center distance $C = 120\text{ mm}$ driven continuously at $N_1 = 90\text{ rpm}$.
> Compare the **external** and **internal** 4-slot configurations for: (a) crank radius $a$ and wheel radius $b$; (b) index time and dwell time per cycle; (c) maximum wheel angular velocity $\omega_{2,\max}$; and (d) entry acceleration $\alpha_{\text{entry}}$ and maximum wheel angular acceleration $\alpha_{\max}$.
>
> **Solution.**
> Driver angular velocity and cycle period:
> $$\omega_1 = \frac{2\pi(90)}{60} = 9.4248\text{ rad/s}, \qquad T_{\text{cyc}} = \frac{60}{90} = 0.6667\text{ s}$$
> (a) Geometry for $n = 4$ ($\pi/4 = 45^\circ$, $\lambda = \sin 45^\circ = 0.7071$):
> $$a = C\sin 45^\circ = 120(0.7071) = 84.85\text{ mm}$$
> $$b = C\cos 45^\circ = 120(0.7071) = 84.85\text{ mm}$$
>
> (b) Index and dwell durations:
> - **External:** motion fraction $= \frac{1}{2} - \frac{1}{4} = 0.25$, dwell fraction $= 0.75$:
> $$t_{\text{idx,ext}} = 0.25(0.6667\text{ s}) = 0.1667\text{ s}, \qquad t_{\text{dwl,ext}} = 0.75(0.6667\text{ s}) = 0.5000\text{ s}$$
> - **Internal:** motion fraction $= \frac{1}{2} + \frac{1}{4} = 0.75$, dwell fraction $= 0.25$:
> $$t_{\text{idx,int}} = 0.75(0.6667\text{ s}) = 0.5000\text{ s}, \qquad t_{\text{dwl,int}} = 0.25(0.6667\text{ s}) = 0.1667\text{ s}$$
>
> (c) Maximum angular velocity:
> - **External:**
> $$\omega_{2,\max,\text{ext}} = \omega_1 \frac{\lambda}{1 - \lambda} = 9.4248\left(\frac{0.7071}{1 - 0.7071}\right) = 9.4248(2.4142) = 22.75\text{ rad/s}$$
> - **Internal:**
> $$\omega_{2,\max,\text{int}} = \omega_1 \frac{\lambda}{1 + \lambda} = 9.4248\left(\frac{0.7071}{1 + 0.7071}\right) = 9.4248(0.4142) = 3.904\text{ rad/s}$$
>
> (d) Entry and maximum angular acceleration ($\omega_1^2 = 88.826\text{ rad/s}^2$, $\tan 45^\circ = 1.000$):
> - **Entry/exit jump (both configurations):**
> $$\alpha_{\text{entry}} = \omega_1^2 \tan 45^\circ = 88.83\text{ rad/s}^2$$
> - **External peak acceleration:** from the peak-angle formula, $\varphi_{\max} = 11.46^\circ$, giving $\alpha_{\max}/\omega_1^2 = 5.407$:
> $$\alpha_{\max,\text{ext}} = 5.407(88.826\text{ rad/s}^2) = 480.28\text{ rad/s}^2$$
> - **Internal peak acceleration:** occurs right at entry/exit ($\varphi = \pm 135^\circ$):
> $$\alpha_{\max,\text{int}} = \alpha_{\text{entry}} = 88.83\text{ rad/s}^2$$
>
> > [!success] Answer
> > (a) $a = b = 84.85\text{ mm}$ for both.
> > (b) External: $t_{\text{idx}} = 0.167\text{ s}$, $t_{\text{dwl}} = 0.500\text{ s}$. Internal: $t_{\text{idx}} = 0.500\text{ s}$, $t_{\text{dwl}} = 0.167\text{ s}$.
> > (c) External $\omega_{2,\max} = 22.75\text{ rad/s}$; internal $\omega_{2,\max} = 3.90\text{ rad/s}$ ($5.8\times$ slower).
> > (d) Entry shock $\alpha_{\text{entry}} = 88.8\text{ rad/s}^2$ for both; peak acceleration is $480.3\text{ rad/s}^2$ (external) vs. $88.8\text{ rad/s}^2$ (internal, $5.4\times$ lower).

> [!tip] Quick fact
> An external Geneva drive always has a dwell longer than $180^\circ$ ($\theta_{\text{dwell}} > \pi$) and reverses rotation; an internal Geneva drive always has a dwell shorter than $180^\circ$ ($\theta_{\text{dwell}} < \pi$) and rotates in the same sense as the crank.

## 6. Ratchets, escapements, star wheels and cam indexers

A Geneva drive is locked to a single rigid relationship between slot count $n$ and dwell fraction, and it cannot eliminate entry jerk. When an application requires unidirectional holding, precise timekeeping, independent dwell-to-index ratios, or smooth high-speed indexing of heavy rotary tables, engineers turn to four other intermittent mechanisms.

### Ratchet and pawl mechanisms

A **ratchet and pawl** converts reciprocating oscillation into unidirectional intermittent rotation (as in socket wrenches, cable hoists, and mechanical feeds) or serves to block reverse rotation as a one-way backstop. The ratchet wheel carries asymmetric saw-like teeth; a spring- or gravity-loaded **pawl** pivoted at $O_p$ drops into each tooth space and blocks reverse rotation.

The decisive design check for a holding pawl is **self-locking geometry**. At the contact point between the pawl tip and the ratchet tooth face, let $n$ be the tooth-face normal and $\mu$ be the static friction coefficient; the friction angle is $\rho = \arctan\mu$. If the line of action of the pawl (from contact point to pivot $O_p$) points outward past the friction cone, the radial component of the tooth load pushes the pawl out of engagement and the ratchet slips under load.

> [!info] Ratchet-and-pawl self-locking condition
> Place the pawl pivot $O_p$ so that the line of action from the contact point to $O_p$ lies **inside** the tooth-face normal toward the wheel center (an inward seating angle $\theta_{\text{in}} > 0$ from the tangent), or at worst no further outward than the friction angle $\rho = \arctan\mu$:
> - **Positive self-seating (preferred):** $\theta_{\text{in}} > 0$ produces an inward radial force $F_r = F_p \sin\theta_{\text{in}}$ that pulls the pawl deeper into the tooth root as load rises.
> - **Ejection boundary:** if the pawl line of action tilts outward by more than $\rho = \arctan\mu$ outside the tooth-face normal, the pawl slips out under load.
> - **Holding torque** at contact radius $R_r$: $T_{\text{hold}} = F_t R_r = (F_p \cos\theta_{\text{in}}) R_r$.

> [!example] Worked Example 10. Ratchet-and-pawl self-locking check and holding torque
> A winch backstop ratchet has $24$ teeth with contact pitch radius $R_r = 80\text{ mm}$ and steel-on-steel static friction $\mu = 0.15$. Under full hoist load, the pawl carries an axial compression force $F_p = 1200\text{ N}$ directed at an inward seating angle $\theta_{\text{in}} = 12^\circ$ inside the tangent (toward the wheel center).
> (a) Find the angular step per tooth and the friction angle $\rho$.
> (b) Verify that the pawl is self-seating and compute the tangential load $F_t$, inward radial seating force $F_r$, and maximum holding torque $T_{\text{hold}}$.
>
> **Solution.**
> (a) Angular step and friction angle:
> $$\Delta\theta = \frac{360^\circ}{24} = 15.0^\circ, \qquad \rho = \arctan(0.15) = 8.53^\circ$$
> (b) Because the pawl line of action tilts $12^\circ$ **inward** toward the wheel center, it stays well on the seating side of the ejection boundary (which lies $8.53^\circ$ outward on the opposite side of the tooth-face normal). Resolve $F_p = 1200\text{ N}$:
> $$F_t = F_p \cos 12^\circ = 1200(0.97815) = 1173.78\text{ N}$$
> $$F_r = F_p \sin 12^\circ = 1200(0.20791) = 249.49\text{ N} \quad (\text{inward, seating})$$
> $$T_{\text{hold}} = F_t R_r = (1173.78\text{ N})(0.080\text{ m}) = 93.90\text{ N}\cdot\text{m}$$
>
> > [!success] Answer
> > (a) Step $= 15.0^\circ$/tooth; friction angle $\rho = 8.53^\circ$.
> > (b) Self-seating is satisfied with an inward seating force $F_r = 249.5\text{ N}$; tangential load $F_t = 1173.8\text{ N}$; holding torque $T_{\text{hold}} = 93.90\text{ N}\cdot\text{m}$.

### Escapements, star wheels and cam indexers

- **Escapements** (anchor, deadbeat, and lever escapements) perform the inverse task of a ratchet: instead of driving a wheel forward, an oscillating pallet fork releases a spring- or weight-driven escape wheel one tooth at a time at a regulated frequency while delivering a small impulse back to the pendulum or balance wheel to replace friction losses.
- **Star wheels** (external and internal) combine a Geneva-like entry/exit acceleration slot with partial gear teeth in the middle of the index. Unlike a Geneva drive, the designer can choose the number of stations and the index-to-dwell ratio independently, though entry acceleration still jumps discontinuously unless modified epicycloidal entry curves are machined.
- **Cam indexers** (roller-gear / globoidal cam drives and barrel cam drives) replace straight radial slots with a precision-ground three-dimensional cam track engaging preloaded cam followers on the output turret. Because the cam profile is machined to any desired displacement law, the designer can specify **zero acceleration at both entry and exit** ($\alpha(0) = \alpha(t_{\text{idx}}) = 0$, finite jerk everywhere) and choose the dwell angle freely. Two standard laws dominate industrial indexing:
  - Cycloidal motion gives $\alpha_{\max} = \dfrac{2\pi \Delta\theta}{t_{\text{idx}}^2}$ with a smooth sine-wave acceleration curve and zero jerk spikes.
  - Modified-trapezoidal motion gives $\alpha_{\max} = \dfrac{4.8881\,\Delta\theta}{t_{\text{idx}}^2}$ with zero entry/exit acceleration and $22.2\%$ lower peak torque than cycloidal motion.

![[intermittent-mechanisms-comparison.webp|680]]
*Figure 6. Left: ratchet-and-pawl geometry showing the tooth-face normal, friction cone $\pm\rho = \pm\arctan\mu$, ejection zone, and safe inward pawl pivot $O_p$ ($\theta_{\text{in}} = 12^\circ$). Right: table angular acceleration during a $90^\circ$ index in $0.25\text{ s}$ (Worked Example 11), comparing a 4-slot external Geneva drive against cycloidal and modified-trapezoidal cam indexers.*

> [!example] Worked Example 11. Peak inertial torque: 4-slot Geneva vs. cycloidal and modified-trapezoidal cam indexers
> A rotary assembly table with mass moment of inertia $I = 0.085\text{ kg}\cdot\text{m}^2$ must index $\Delta\theta = 90^\circ$ ($\pi/2\text{ rad}$) at $60\text{ cycles/min}$ ($T_{\text{cyc}} = 1.00\text{ s}$, $\omega_1 = 2\pi\text{ rad/s}$) with an index duration of $t_{\text{idx}} = 0.25\text{ s}$ (and $0.75\text{ s}$ dwell).
> Compare the entry acceleration, peak angular acceleration $\alpha_{\max}$, and peak inertial torque $T_{\max} = I\alpha_{\max}$ for: (a) a 4-slot external Geneva drive, (b) a cycloidal cam indexer, and (c) a modified-trapezoidal cam indexer.
>
> **Solution.**
> (a) **4-slot external Geneva** ($\omega_1 = 2\pi = 6.2832\text{ rad/s}$, $\omega_1^2 = 39.478\text{ rad/s}^2$, $t_{\text{idx}} = 0.25\,T_{\text{cyc}} = 0.25\text{ s}$):
> $$\alpha_{\text{entry}} = 1.000\,\omega_1^2 = 39.48\text{ rad/s}^2 \implies T_{\text{entry}} = (0.085)(39.48) = 3.36\text{ N}\cdot\text{m}$$
> $$\alpha_{\max} = 5.407\,\omega_1^2 = 213.46\text{ rad/s}^2 \implies T_{\max} = (0.085)(213.46) = 18.14\text{ N}\cdot\text{m}$$
>
> (b) **Cycloidal cam indexer** ($\Delta\theta = \pi/2 = 1.5708\text{ rad}$, $t_{\text{idx}} = 0.25\text{ s}$):
> $$\alpha_{\text{entry}} = 0$$
> $$\alpha_{\max} = \frac{2\pi(\pi/2)}{(0.25)^2} = \frac{\pi^2}{0.0625} = 157.91\text{ rad/s}^2 \implies T_{\max} = (0.085)(157.91) = 13.42\text{ N}\cdot\text{m}$$
> Peak torque drops by $(18.14 - 13.42)/18.14 = 26.0\%$ relative to the Geneva drive, with zero entry shock.
>
> (c) **Modified-trapezoidal cam indexer** ($C_a = 4.8881$):
> $$\alpha_{\text{entry}} = 0$$
> $$\alpha_{\max} = \frac{4.8881(\pi/2)}{(0.25)^2} = 122.85\text{ rad/s}^2 \implies T_{\max} = (0.085)(122.85) = 10.44\text{ N}\cdot\text{m}$$
> Peak torque drops by $(18.14 - 10.44)/18.14 = 42.4\%$ relative to the Geneva drive.
>
> > [!success] Answer
> > (a) 4-slot Geneva: $\alpha_{\text{entry}} = 39.5\text{ rad/s}^2$ ($T_{\text{entry}} = 3.36\text{ N}\cdot\text{m}$), $\alpha_{\max} = 213.5\text{ rad/s}^2$, $T_{\max} = 18.14\text{ N}\cdot\text{m}$.
> > (b) Cycloidal cam: $\alpha_{\text{entry}} = 0$, $\alpha_{\max} = 157.9\text{ rad/s}^2$, $T_{\max} = 13.42\text{ N}\cdot\text{m}$ ($26.0\%$ reduction).
> > (c) Modified-trapezoidal cam: $\alpha_{\text{entry}} = 0$, $\alpha_{\max} = 122.9\text{ rad/s}^2$, $T_{\max} = 10.44\text{ N}\cdot\text{m}$ ($42.4\%$ reduction).

### Selection guide for intermittent-motion mechanisms

| Mechanism | Dwell-to-index freedom | Entry jerk | Speed & load capacity | Typical application |
| :--- | :--- | :--- | :--- | :--- |
| External Geneva | Fixed by $n$ ($\text{dwell} > 50\%$) | Infinite ($\alpha_{\text{entry}} \neq 0$) | Low to moderate | Light packaging, film transport, low-speed tables |
| Internal Geneva | Fixed by $n$ ($\text{dwell} < 50\%$) | Infinite (no interior peak) | Moderate | Compact long-index drives with light dwell |
| Ratchet & pawl | Stroke-controlled | Impact on drop | Low speed, high static hold | Winch backstops, wrenches, manual feeds |
| Escapement | Regulated by oscillator | Impulse per tooth | Very low load | Mechanical clocks, timers, governors |
| Star wheel | Independent of station count | Infinite unless modified | Moderate | Bottling, medium-speed conveyors |
| Cam indexer | Fully programmable | Finite ($\alpha_{\text{entry}} = 0$) | High speed, heavy inertia | CNC tool changers, automated assembly dials |

> [!tip] Quick fact
> Switch from a Geneva drive to a roller-gear cam indexer whenever cycling speed exceeds roughly $60\text{ to }120\text{ cycles/min}$ with high table inertia or whenever the required dwell fraction does not match $\frac{1}{2} + \frac{1}{n}$.

## 7. Self-checks

> [!question]- Check 1. Why can a simple planetary set with $N_S = 20$, $N_P = 15$, and $N_R = 50$ take $k = 5$ equally spaced planets, whereas $k = 4$ fails?
> > [!success]- Answer
> > Coaxial check passes: $20 + 2(15) = 50$. For $k = 5$, assembly gives $(20 + 50)/5 = 14$ (integer) and adjacency gives $(20 + 15)\sin 36^\circ = 20.57 > 15 + 2 = 17$ (pass). For $k = 4$, assembly gives $(20 + 50)/4 = 17.5$, which is not an integer, so four equally spaced planets cannot mesh simultaneously.

> [!question]- Check 2. In a simple planetary set ($N_S = 24$, $N_R = 72$), the ring is held stationary and the carrier is driven at $+200\text{ rpm}$. What is the sun speed and direction?
> > [!success]- Answer
> > Mode 3 ($R$ fixed, $A \to S$): $n_S = \dfrac{N_S + N_R}{N_S} n_A = \dfrac{24 + 72}{24}(200) = +800\text{ rpm}$ (same direction as the carrier, $4:1$ overdrive).

> [!question]- Check 3. Does friction inside a planetary reducer increase or decrease the holding torque required from the housing bolts on the fixed ring?
> > [!success]- Answer
> > Friction **decreases** the holding torque. Since $T_S + T_R - T_{A,\text{load}} = 0$ and efficiency $\eta < 1$ reduces $T_{A,\text{load}}$ for a given input torque $T_S$, the holding torque $T_R = T_{A,\text{load}} - T_S$ is smaller than its ideal frictionless value.

> [!question]- Check 4. A compound epicyclic train has $e_0 = +1.02$ with the first gear fixed and the arm driving. Why is its overall efficiency far lower than its arm-locked efficiency $\eta_0 = 0.97$?
> > [!success]- Answer
> > Because $n_{\text{out}} = n_a(1 - 1.02) = -0.02\,n_a$ ($|VR| = 50$), internal rolling power circulating across the gear teeth is $e_0/(e_0 - 1) = 51$ times the output power. Multiplying the $3\%$ mesh loss by this circulating-power factor drops overall efficiency to $\eta = 0.97(0.02)/(1.02 - 0.97) = 38.8\%$.

> [!question]- Check 5. A car with an open bevel differential is jacked up on the right rear wheel while the left rear wheel rests on the floor ($n_L = 0$). If the differential cage turns at $150\text{ rpm}$, how fast does the raised right wheel spin?
> > [!success]- Answer
> > From $n_c = (n_L + n_R)/2$, setting $n_L = 0$ gives $n_R = 2n_c = 300\text{ rpm}$.

> [!question]- Check 6. A 6-slot external Geneva drive has center distance $C = 100\text{ mm}$ and driver speed $\omega_1 = 10\text{ rad/s}$. Find its crank radius $a$, dwell fraction, and maximum wheel angular velocity $\omega_{2,\max}$.
> > [!success]- Answer
> > For $n = 6$, $\lambda = \sin 30^\circ = 0.500$, so $a = 100(0.500) = 50.0\text{ mm}$. Dwell fraction $= \frac{1}{2} + \frac{1}{6} = \frac{2}{3}$ ($66.7\%$). Maximum wheel angular velocity $\omega_{2,\max} = \omega_1 \dfrac{\lambda}{1 - \lambda} = 10 \dfrac{0.5}{0.5} = 10.0\text{ rad/s}$.

> [!question]- Check 7. Why does a modified-trapezoidal cam indexer produce lower peak inertial torque than a 4-slot Geneva drive for the same $90^\circ$ index time?
> > [!success]- Answer
> > A 4-slot Geneva drive concentrates its acceleration into a sharp interior spike ($\alpha_{\max} = 5.407\,\omega_1^2$) plus an entry shock jump ($\alpha_{\text{entry}} = \omega_1^2$). A modified-trapezoidal cam starts and ends at zero acceleration and holds a flat acceleration plateau over most of the half-stroke. That profile cuts peak acceleration and peak inertial torque by $42.4\%$.

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1. Simple planetary speed problem
- **Spot it.** Given tooth counts $N_S, N_P, N_R$ (or two of them), one fixed member, and one input speed; asked for another member's speed or planet speed.
- **3-Minute Steps.**
  1. Fill any missing tooth count from $N_R = N_S + 2N_P$.
  2. Write $N_S n_S + N_R n_R = (N_S + N_R) n_A$ directly and substitute the two known speeds (setting the fixed member to $0$).
  3. If planet speed $n_P$ is asked, apply $(n_P - n_A)/(n_S - n_A) = -N_S/N_P$.
- **Traps and conventions.** Never drop the minus sign in $e_0 = -N_S/N_R$; always check whether the question asks for planet speed relative to ground ($n_P$) or relative to the carrier pin ($n_P - n_A$).
- **Sanity check.** In Mode 1 ($R$ fixed, $S \to A$), $n_A$ must be in the same direction as $n_S$ and slower than $0.5\,n_S$.

### Pattern 2. Compound epicyclic (Fergusson) or bevel epicyclic train
- **Spot it.** Two rigidly joined planets $B, C$ on one carrier pin, or bevel gears inside a rotating carrier, where $e_0$ is not $-N_S/N_R$.
- **3-Minute Steps.**
  1. Lock the arm mentally ($n_A = 0$) and compute $e = (-1)^q (\prod N_{\text{drivers}})/(\prod N_{\text{driven}})$ from first coaxial gear $F$ to last coaxial gear $L$.
  2. Substitute $e$ into $(n_L - n_A)/(n_F - n_A) = e$ with the given boundary speeds.
  3. If an intermediate gear speed is requested, build the 3-row superposition table ($x$ arm-locked, $y$ all-locked).
- **Traps and conventions.** Internal meshes add $0$ to $q$; external meshes add $1$. Two external meshes ($A\text{--}B$ and $C\text{--}D$) give $q = 2$, so $e$ is **positive**.
- **Sanity check.** Verify coaxial center distances ($N_A + N_B = N_D + N_C$ for same module) before computing $e$.

### Pattern 3. Holding torque and power balance on a planetary gearbox
- **Spot it.** Given input power $P_{\text{in}}$ (or $T_{\text{in}}$), speeds, and optionally efficiency $\eta$; asked for output torque and holding (fixing) torque on the frame.
- **3-Minute Steps.**
  1. Compute $T_{\text{in}} = P_{\text{in}}/\omega_{\text{in}}$ and $T_{\text{out,load}} = \eta\,P_{\text{in}}/\omega_{\text{out}}$.
  2. Assign signs on the gearbox control volume: input torque $+T_{\text{in}}$ (same sense as $\omega_{\text{in}}$) and resisting load torque $-T_{\text{out,load}}$ (opposite to $\omega_{\text{out}}$).
  3. Solve $T_{\text{in}} + T_{\text{out}} + T_{\text{hold}} = 0$ for $T_{\text{hold}}$.
- **Traps and conventions.** If output rotates **opposite** to input (reversing train), the resisting load torque acts in the **same** sense as $T_{\text{in}}$, so $T_{\text{hold}} = -(T_{\text{in}} + T_{\text{out,load}})$ has magnitude equal to the **sum**, not the difference, of input and output torques.
- **Sanity check.** Check that $T_S + T_A + T_R = 0$ identically.

### Pattern 4. Automotive bevel or planetary differential
- **Spot it.** Two output axles driven by one cage/carrier, with cornering radius $R$, track $T$, split-$\mu$ traction limit, or AWD torque ratio.
- **3-Minute Steps.**
  1. For bevel differential: use $n_c = (n_L + n_R)/2$ and $n_{\text{outer/inner}} = n_c(1 \pm T/(2R))$.
  2. For split-$\mu$: open diff gives $T_{\text{tot}} = 2T_{\min}$; Torsen LSD gives $T_{\text{tot}} = (1 + \text{TBR})T_{\min}$ (capped by the high-traction wheel limit).
  3. For planetary center diff: torque split is $N_S : N_R$, and speed law is $N_S n_S + N_R n_R = (N_S + N_R)n_c$.
- **Traps and conventions.** Do not forget the final-drive crown/pinion ratio between the propeller shaft and the differential cage.
- **Sanity check.** The average of outer and inner wheel speeds must equal $n_c$ exactly.

### Pattern 5. External or internal Geneva drive sizing and kinematics
- **Spot it.** Given slot count $n$, center distance $C$, and driver speed $N_1$; asked for crank radius $a$, dwell time, $\omega_{2,\max}$, or $\alpha_{\text{entry}}$.
- **3-Minute Steps.**
  1. Compute $\lambda = \sin(\pi/n)$, $a = C\lambda$, $b = C\cos(\pi/n)$, and $\omega_1 = 2\pi N_1/60$.
  2. External: motion fraction $= \frac{1}{2} - \frac{1}{n}$, $\omega_{2,\max} = \omega_1 \lambda/(1 - \lambda)$.
  3. Internal: motion fraction $= \frac{1}{2} + \frac{1}{n}$, $\omega_{2,\max} = \omega_1 \lambda/(1 + \lambda)$, and $\alpha_{\max} = \alpha_{\text{entry}} = \omega_1^2 \tan(\pi/n)$.
- **Traps and conventions.** Always check whether the problem specifies **external** or **internal** before picking the sign in $1 \mp \lambda$ and $\frac{1}{2} \mp \frac{1}{n}$.
- **Sanity check.** For $n = 6$ external, $\omega_{2,\max}$ must equal $\omega_1$ exactly ($\lambda = 0.5$).

### Pattern 6. Ratchet self-locking and cam indexer torque comparison
- **Spot it.** Given ratchet tooth count, radius, friction $\mu$, and pawl angle; or table inertia $I$, index angle $\Delta\theta$, and index time $t_{\text{idx}}$.
- **3-Minute Steps.**
  1. For ratchet: compute $\rho = \arctan\mu$, verify pawl tilts inward (or less than $\rho$ outward), and find $T_{\text{hold}} = F_p \cos\theta_{\text{in}} \cdot R_r$.
  2. For cam indexer: convert $\Delta\theta$ to radians and compute $\alpha_{\max} = C_a \Delta\theta / t_{\text{idx}}^2$ ($C_a = 2\pi$ cycloidal, $4.8881$ modified-trapezoidal), then $T_{\max} = I\alpha_{\max}$.
- **Traps and conventions.** Use radians (not degrees) for $\Delta\theta$ in $\alpha_{\max} = C_a \Delta\theta / t_{\text{idx}}^2$, and substitute the active index duration $t_{\text{idx}}$ rather than the total cycle period $T_{\text{cyc}}$.
- **Sanity check.** Peak torque must satisfy $T_{\text{mod-trap}} < T_{\text{cycloidal}} < T_{\text{4-slot Geneva}}$ for the same index duration.

## Appendix A. Formula sheet

| Quantity | Formula | Conditions / Notes |
| :--- | :--- | :--- |
| Coaxial constraint | $N_R = N_S + 2N_P$ | Simple planetary, equal module $m$ |
| Assembly constraint | $(N_S + N_R)/k \in \mathbb{Z}$ | $k$ equally spaced planets |
| Adjacency constraint | $(N_S + N_P)\sin(\pi/k) > N_P + 2$ | Standard full-depth teeth ($a_g = m$) |
| Willis equation | $e = \dfrac{n_L - n_A}{n_F - n_A} = (-1)^q \dfrac{\prod N_{\text{drivers}}}{\prod N_{\text{driven}}}$ | $q =$ number of external meshes |
| Simple planetary speed law | $N_S n_S + N_R n_R = (N_S + N_R)n_A$ | Valid for all 6 modes and center diffs |
| Global torque equilibrium | $T_S + T_A + T_R = 0$ | Steady speed, external torques on unit |
| Ideal planetary torque split | $T_S : T_R : T_A = N_S : N_R : -(N_S + N_R)$ | Frictionless ($\eta = 1$) |
| Planet design tooth load | $W_{t,\text{design}} = K_\gamma \dfrac{T_S}{k\,r_S}$ | $r_S = m N_S/2$; $K_\gamma \approx 1.10\text{--}1.25$ |
| Simple planetary efficiency (Mode 1) | $\eta = 1 - (1 - \eta_0)\dfrac{N_R}{N_S + N_R}$ | Exceeds arm-locked $\eta_0$ |
| Fergusson efficiency ($e_0 > 1$) | $\eta = \dfrac{\eta_0(e_0 - 1)}{e_0 - \eta_0}$ | Falls toward zero as $e_0 \to 1$ |
| Bevel differential speeds | $n_c = \dfrac{n_L + n_R}{2}$, $n_{o/i} = n_c\!\left(1 \pm \dfrac{T}{2R}\right)$ | Symmetric side gears ($e = -1$) |
| Split-$\mu$ tractive torque | $T_{\text{open}} = 2T_{\min}$; $T_{\text{LSD}} = (1 + \text{TBR})T_{\min}$ | Capped by $T_{\min} + T_{\text{high},\max}$ |
| Geneva geometry | $\lambda = \sin(\pi/n)$, $a = C\lambda$, $b = C\cos(\pi/n)$ | Tangency at pin entry/exit ($n \ge 3$) |
| Geneva motion / dwell fractions | Ext: $\frac{1}{2} \mp \frac{1}{n}$; Int: $\frac{1}{2} \pm \frac{1}{n}$ | Top sign = motion, bottom = dwell |
| Geneva peak velocity | Ext: $\omega_1 \dfrac{\lambda}{1 - \lambda}$; Int: $\omega_1 \dfrac{\lambda}{1 + \lambda}$ | Occurs at $\varphi = 0$ (mid-index) |
| Geneva entry acceleration | $\alpha_{\text{entry}} = \omega_1^2 \tan(\pi/n)$ | Infinite jerk jump; equals $\alpha_{\max}$ for internal |
| Cam indexer peak acceleration | $\alpha_{\max} = C_a \dfrac{\Delta\theta}{t_{\text{idx}}^2}$ | $C_a = 2\pi$ (cycloidal), $4.8881$ (mod-trap) |
| Ratchet self-locking & torque | $\rho = \arctan\mu$; $T_{\text{hold}} = F_p \cos\theta_{\text{in}}\cdot R_r$ | Pawl pivot inward ($\theta_{\text{in}} > 0$) |

## Appendix B. Board traps

1. **Forgetting the minus sign in $e_0 = -N_S/N_R$.** A simple planetary train has one external mesh ($S\text{--}P$) and one internal mesh ($P\text{--}R$), so $q = 1$ and $e_0$ is negative. Dropping the minus sign turns $(N_S + N_R)$ into $(N_R - N_S)$.
2. **Treating an internal mesh as reversing rotation.** An external pinion inside an internal ring gear rotates in the **same** direction as the ring; only external-to-external meshes reverse rotation.
3. **Checking assembly without checking adjacency.** Passing $(N_S + N_R)/k \in \mathbb{Z}$ does not guarantee neighboring planets clear each other; always check $(N_S + N_P)\sin(\pi/k) > N_P + 2$.
4. **Confusing planet absolute speed $n_P$ with pin-bearing speed $n_P - n_A$.** Gear mesh pitch-line velocity and planet bearing life depend on relative speed in the carrier frame rather than ground-frame speed.
5. **Adding instead of subtracting (or vice versa) for holding torque.** When input and output rotate in the **same** direction (Mode 1), $|T_{\text{hold}}| = |T_{\text{out}}| - |T_{\text{in}}|$; when they rotate in **opposite** directions (Mode 5 or reversing Fergusson), $|T_{\text{hold}}| = |T_{\text{out}}| + |T_{\text{in}}|$.
6. **Assuming $\eta$ of an epicyclic train equals $\eta_0$.** Simple planetary reducers run **above** $\eta_0$ because coupling power bypasses the teeth; high-ratio Fergusson trains run far **below** $\eta_0$ due to circulating power.
7. **Forgetting that friction reduces holding torque.** At $\eta < 1$, output load torque drops by $\eta$ while input torque stays fixed, so the housing supplies **less** holding torque than in the ideal case.
8. **Misreading open differential torque on ice.** An open differential does not "send all torque to the spinning wheel"; it sends **equal** torque to both wheels, capped by the low-traction tire ($T_L = T_R = T_{\min}$).
9. **Assuming a pure Torsen LSD works with one wheel in mid-air.** Because $T_{\text{high}} = \text{TBR}\cdot T_{\text{low}}$, zero torque on an airborne wheel multiplies to zero unless brake drag or preload supplies a seed torque.
10. **Swapping external and internal Geneva formulas.** External Geneva has $\theta_{\text{dwell}} > 180^\circ$ and $\omega_{\max}/\omega_1 = \lambda/(1-\lambda)$; internal Geneva has $\theta_{\text{dwell}} < 180^\circ$ and $\omega_{\max}/\omega_1 = \lambda/(1+\lambda)$.
11. **Thinking zero entry velocity means zero entry shock in a Geneva drive.** Tangency makes $\omega_2 = 0$ at entry, but $\alpha_2$ still jumps instantly to $\omega_1^2 \tan(\pi/n)$ with infinite jerk.
12. **Plugging total cycle time $T_{\text{cyc}}$ instead of index time $t_{\text{idx}}$ into cam indexer formulas.** In $\alpha_{\max} = C_a \Delta\theta / t_{\text{idx}}^2$, $t_{\text{idx}}$ is only the active motion duration (for example, $0.25\text{ s}$ out of a $1.0\text{ s}$ cycle), and $\Delta\theta$ must be in radians.

## Appendix C. Source index

### Reference mapping

| Topic area | Primary textbook / pack references |
| :--- | :--- |
| Planetary geometry, assembly & adjacency | Norton, *Design of Machinery*, 5th ed., Ch. 9, pp. 475–482; Uicker, Pennock & Shigley, 4th ed., Ch. 9, pp. 342–348 |
| Willis equation, tabular method & Fergusson's paradox | Norton, Ch. 9, pp. 482–490; Myszka, 4th ed., Ch. 10, pp. 318–326; Khurmi & Gupta, 14th ed., Ch. 13, pp. 424–452; [[Gears and Gear Trains]] |
| Torque balance, holding torque & efficiency | Uicker, Pennock & Shigley, Ch. 9, pp. 350–358; Khurmi & Gupta, Ch. 13, pp. 453–466; AGMA 6123 load-sharing guidelines |
| Bevel, LSD & planetary AWD differentials | Norton, Ch. 9, pp. 490–496; Myszka, Ch. 10, pp. 326–332; Khurmi & Gupta, Ch. 13, pp. 460–466 |
| External & internal Geneva drives | Norton, Ch. 3, pp. 130–136; Uicker, Pennock & Shigley, Ch. 1; [[Mechanisms, Linkages and Mobility]] (Section 10) |
| Ratchets, escapements, star wheels & cam indexers | Myszka, Ch. 9–10; Norton, Ch. 8, pp. 388–408 (cycloidal & modified-trapezoidal cam laws) |

### Figure inventory

| Figure | Filename | Section | Content |
| :--- | :--- | :---: | :--- |
| Figure 1 | `epicyclic-geometry-constraints.webp` | 1 | 4-planet coaxial layout ($24/18/60$) and neighboring-planet adjacency triangle |
| Figure 2 | `epicyclic-modes-and-fergusson.webp` | 2 | Six operating mode ratios ($30/20/70$) and compound Fergusson axial section |
| Figure 3 | `epicyclic-torque-and-efficiency.webp` | 3 | Control-volume torque equilibrium ($\eta = 97\%$) and circulating-power efficiency curves |
| Figure 4 | `differential-types-and-torque.webp` | 4 | Asymmetric planetary AWD center differential ($36/72$) and split-$\mu$ traction plot |
| Figure 5 | `geneva-external-vs-internal.webp` | 5 | Dimensionless velocity and acceleration profiles for external ($n = 4, 6$) and internal ($n = 4$) Geneva drives |
| Figure 6 | `intermittent-mechanisms-comparison.webp` | 6 | Ratchet-and-pawl self-locking friction cone and Geneva vs. cam indexer acceleration comparison |
