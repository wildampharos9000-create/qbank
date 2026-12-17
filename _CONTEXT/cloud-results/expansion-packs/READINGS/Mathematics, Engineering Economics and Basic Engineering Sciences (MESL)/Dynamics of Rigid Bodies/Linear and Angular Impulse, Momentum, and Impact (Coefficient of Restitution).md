---
type: reading-pack
area: "Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)"
subject: Dynamics of Rigid Bodies
topic: "Kinetics, work-energy & momentum"
subtopic:
  - "Impulse & momentum"
concepts:
  - linear impulse-momentum principle and variable forces
  - impulsive vs. non-impulsive forces and systems of particles
  - conservation of linear momentum, recoil, and center-of-mass invariance
  - direct central impact, deformation and restitution phases, and coefficient of restitution
  - kinetic energy loss in collisions, drop-and-rebound, and ballistic pendulum
  - 2D oblique central impact and smooth-surface rebound angle conventions
  - steady fluid-jet momentum on stationary, single moving, and Pelton-series vanes
  - variable-mass systems (mass accretion and rocket propulsion)
  - angular impulse, angular momentum, central-force motion, and planar rigid-body systems
  - eccentric impact on rigid bodies and center of percussion
sources:
  - "AERC Engineering Sciences (Physics & Mechanics) Day 16 (AERC Day 24), pp. 1-4"
  - "Capote & Mandawe, Complete Engineering Mathematics & Sciences, Ch. 13 Physics - Mechanics (pp. 370-373)"
  - "Hibbeler, Engineering Mechanics: Dynamics (14th ed.), Ch. 15 and Ch. 19"
  - "Meriam & Kraige, Engineering Mechanics: Dynamics (8th ed.), Ch. 3, Ch. 4, and Ch. 6"
status: unread
board-subject: MESL
needs:
  - "[[Particle Kinetics - Work, Energy, Power, and Conservation]]"
tags:
  - dynamics-of-rigid-bodies
  - impulse-momentum
  - impact
  - coefficient-of-restitution
  - angular-momentum
  - eccentric-impact
  - mesl
---

# Linear and Angular Impulse, Momentum, and Impact (Coefficient of Restitution)

> [!abstract] Overview
> - **Section 1** builds linear impulse and linear momentum from the time integral of Newton's Second Law, separates impulsive from non-impulsive forces, handles English $g_c$ units, and applies momentum conservation to recoil and center-of-mass invariance.
> - **Section 2** derives the coefficient of restitution $e$ from the deformation and restitution phases of direct central impact, proves the closed-form kinetic energy loss formula, and solves drop-and-rebound and ballistic pendulum problems.
> - **Section 3** decomposes 2D oblique central impact and smooth-floor rebounds onto the line of impact ($n$) and plane of contact ($t$), resolving the angle-convention split between floor-referenced and normal-referenced formulas.
> - **Section 4** extends linear momentum to open control volumes for steady fluid jets (stationary vanes, single moving vanes, and Pelton bucket series) and variable-mass systems (conveyor accretion and vertical rockets).
> - **Section 5** develops angular momentum and angular impulse for particles, central-force orbits, and planar rigid bodies, showing how moments about the contact point $C$ bypass unknown rolling friction.
> - **Section 6** analyzes eccentric impact on pivoted rigid bodies, locates the center of percussion $q$, and proves why pin reactions vanish when impact strikes at $q$.
> - **Section 7, the Board-Exam Solving Guide, and Appendices A to C** provide folded self-checks, six 3-minute solution templates, a grouped formula sheet, twelve board traps, and a full source index.

**Sources.** *AERC Engineering Sciences (Physics & Mechanics) Day 16* (`AERC Day 24`, pp. 1 to 4); Capote & Mandawe, *Complete Engineering Mathematics & Sciences* (Ch. 13, pp. 370 to 373); Hibbeler, *Engineering Mechanics: Dynamics* (14th ed., Ch. 15 and Ch. 19); Meriam & Kraige, *Engineering Mechanics: Dynamics* (8th ed., Ch. 3, Ch. 4, and Ch. 6).

**How to read this pack.** Sections 1 through 3 build particle impulse, direct impact, and 2D oblique impact in sequence. Section 4 shifts to open control volumes (jets and rockets). Sections 5 and 6 extend the same time-integral logic to rotation and eccentric rigid-body impact. Work through the 11 worked examples with a calculator, test yourself on Section 7, and use the Board-Exam Solving Guide and Appendix A for timed drills.

**Assumed background.** This pack builds on [[Particle Kinetics - Work, Energy, Power, and Conservation]] for work-energy coupling after collisions, extends the introductory momentum overview in [[Work, Energy, Power, and Linear Momentum]], and connects directly to [[Kinetics, work-energy & momentum]] and [[Rotation & rigid-body dynamics]].

## 1. Linear impulse, momentum, and systems of particles

When a hammer strikes a nail, a railcar couples to a stationary car, or brakes slow a truck over a known time interval, acceleration is rarely constant and displacement during contact is rarely known. Integrating Newton's Second Law $\sum \mathbf{F} = m\frac{d\mathbf{v}}{dt}$ with respect to **time** instead of displacement bypasses acceleration completely and links **force, time, and velocity** directly *(Capote & Mandawe p. 370; Hibbeler Sec. 15.1)*:

$$\sum \int_{t_1}^{t_2} \mathbf{F}\,dt = \int_{\mathbf{v}_1}^{\mathbf{v}_2} m\,d\mathbf{v} = m\mathbf{v}_2 - m\mathbf{v}_1$$

Rearranging into initial-plus-change-equals-final form gives the **Principle of Linear Impulse and Momentum**:

$$m\mathbf{v}_1 + \sum \int_{t_1}^{t_2} \mathbf{F}\,dt = m\mathbf{v}_2$$

Unlike the work-energy equation, which is a single scalar balance, linear impulse-momentum is a **vector equation**. In Cartesian coordinates it splits into three independent scalar equations along $x$, $y$, and $z$, so signs carry direction and must never be dropped.

> [!info] Linear Momentum ($\mathbf{L}$ or $\mathbf{P}$) and Linear Impulse ($\mathbf{I}$)
> **Linear momentum** is the vector product of a particle's mass and velocity: $\mathbf{L} = m\mathbf{v}$ (Capote & Mandawe denote it $\mathbf{P} = m\mathbf{V}$).
>
> **Linear impulse** is the time integral of a force over the interval $t_1$ to $t_2$: $\mathbf{I} = \int_{t_1}^{t_2} \mathbf{F}\,dt$. Geometrically, it is the signed area under the force-time curve $F(t)$. For a constant or average force, $\mathbf{I} = \mathbf{F}_{\text{avg}}\,\Delta t$.
>
> Units: $\text{kg}\cdot\text{m/s} = \text{N}\cdot\text{s}$ in SI; $\text{slug}\cdot\text{ft/s} = \text{lb}_f\cdot\text{s}$ in US Customary.
>
> *(Capote & Mandawe p. 370; Hibbeler Sec. 15.1; AERC Day 24, p. 2)*

### 1.1 Variable forces, impulsive forces, and English units

Real contact forces during collisions rise sharply to a peak and drop back to zero within milliseconds. Because the exact force profile $F(t)$ is often unknown in impact problems, engineers replace it with an **equivalent average force** $F_{\text{avg}} = \frac{1}{\Delta t}\int_{t_1}^{t_2} F\,dt$ that encloses the same area under the $F$-$t$ graph (Figure 1a).

During a very short collision ($\Delta t \approx 10^{-3}\ \text{s}$), forces separate into two distinct classes *(Hibbeler Sec. 15.3; Meriam & Kraige Sec. 3/9)*:

- **Impulsive forces** are very large forces acting over a very short duration that produce a finite, significant impulse (contact forces between colliding spheres, bullet-block friction, hammer blows, explosive gas pressure).
- **Non-impulsive forces** are finite, moderate forces whose impulse $\int F\,dt = F\,\Delta t$ approaches zero as $\Delta t \to 0$ (weight $mg$, moderate spring forces, and ordinary air drag during an instantaneous collision). Non-impulsive forces are neglected during the instant of impact, then restored immediately after impact.

> [!tip] Quick fact
> In US Customary (English) problems, weight $W$ is given in $\text{lb}_f$ (or mass in $\text{lb}_m$). Always divide by $g_c = 32.2\ \text{ft/s}^2$ to convert to slugs before computing momentum in $\text{lb}_f\cdot\text{s}$: $L = \frac{W}{g}\,v$. Forgetting $g_c$ inflates momentum and impact force by a factor of $32.2$. *(Capote & Mandawe p. 369; Hibbeler Sec. 15.1)*

![[dyn-imp-01-impulse-force-time.webp|480]]
*Left: trapezoidal braking force-time curve showing exact impulse area versus equivalent average force $F_{\text{avg}}$ (Example 1a). Right: internal cable tension canceling between two barges so the system center of mass remains fixed (Example 2b). Basis: Hibbeler Sec. 15.1 to 15.3.*

> [!example] Worked Example 1. Variable braking impulse and English-unit projectile momentum
> **(a)** A $1{,}200\ \text{kg}$ vehicle moving at $18.0\ \text{m/s}$ applies a braking force that ramps linearly from $0$ to $10.0\ \text{kN}$ in $0.40\ \text{s}$, stays constant at $10.0\ \text{kN}$ for $0.80\ \text{s}$, and drops linearly to $0$ over the next $0.40\ \text{s}$ (Figure 1a). Determine the total braking impulse, the vehicle's final speed, and the equivalent average braking force over the $1.60\ \text{s}$ interval.
> **(b)** A $40\ \text{lb}_m$ projectile travels at $420\ \text{mi/h}$. Compute its linear momentum in $\text{lb}_f\cdot\text{s}$ and the average stopping force in $\text{lb}_f$ if a target brings it to rest in $0.025\ \text{s}$ *(Capote & Mandawe p. 370; Hibbeler Sec. 15.1 style)*.
>
> **Basis:** Horizontal rectilinear motion; braking force opposes initial $+x$ velocity; standard gravity $g_c = 32.2\ \text{lb}_m\cdot\text{ft}/(\text{lb}_f\cdot\text{s}^2)$ and $1\ \text{mi/h} = 5{,}280/3{,}600\ \text{ft/s}$.
>
> **Step 1. Part (a) Compute total braking impulse from the trapezoidal area under $F(t)$.**
> $$I_{\text{brake}} = \int_{0}^{1.60} F(t)\,dt = \frac{1}{2}(10{,}000\ \text{N})(0.40\ \text{s}) + (10{,}000\ \text{N})(0.80\ \text{s}) + \frac{1}{2}(10{,}000\ \text{N})(0.40\ \text{s})$$
> $$I_{\text{brake}} = 2{,}000\ \text{N}\cdot\text{s} + 8{,}000\ \text{N}\cdot\text{s} + 2{,}000\ \text{N}\cdot\text{s} = 12{,}000\ \text{N}\cdot\text{s}$$
>
> **Step 2. Part (a) Apply linear impulse-momentum to find final speed $v_2$ and $F_{\text{avg}}$.**
> $$m v_1 - I_{\text{brake}} = m v_2$$
> $$(1{,}200\ \text{kg})(18.0\ \text{m/s}) - 12{,}000\ \text{N}\cdot\text{s} = (1{,}200\ \text{kg})\,v_2$$
> $$v_2 = \frac{21{,}600 - 12{,}000}{1{,}200}\ \text{m/s} = 8.00\ \text{m/s}$$
> $$F_{\text{avg}} = \frac{I_{\text{brake}}}{\Delta t} = \frac{12{,}000\ \text{N}\cdot\text{s}}{1.60\ \text{s}} = 7{,}500\ \text{N} = 7.50\ \text{kN}$$
>
> **Step 3. Part (b) Convert projectile speed to $\text{ft/s}$ and mass to slugs.**
> $$v = 420\ \frac{\text{mi}}{\text{h}} \times \frac{5{,}280\ \text{ft/mi}}{3{,}600\ \text{s/h}} = 616.0\ \text{ft/s}$$
> $$m = \frac{40\ \text{lb}_m}{32.2\ \text{lb}_m\cdot\text{ft}/(\text{lb}_f\cdot\text{s}^2)} = 1.2422\ \text{slug}$$
>
> **Step 4. Part (b) Compute linear momentum and average stopping force.**
> $$L = m v = (1.2422\ \text{slug})(616.0\ \text{ft/s}) = 765.2\ \text{lb}_f\cdot\text{s}$$
> $$F_{\text{avg}} = \frac{\Delta L}{\Delta t} = \frac{765.2\ \text{lb}_f\cdot\text{s}}{0.025\ \text{s}} = 30{,}609\ \text{lb}_f \approx 30.6\ \text{kips}$$
>
> > [!success] Answer
> > (a) $I_{\text{brake}} = \mathbf{12.0\ \text{kN}\cdot\text{s}}$, $v_2 = \mathbf{8.00\ \text{m/s}}$, $F_{\text{avg}} = \mathbf{7.50\ \text{kN}}$; (b) $L = \mathbf{765\ \text{lb}_f\cdot\text{s}}$, $F_{\text{avg}} = \mathbf{30.6\ \text{kips}}$.

### 1.2 Systems of particles, conservation of linear momentum, and center-of-mass invariance

For a system of $n$ interacting particles, summing the impulse-momentum equation across all particles eliminates every internal action-reaction pair ($\mathbf{f}_{ij} + \mathbf{f}_{ji} = \mathbf{0}$ by Newton's Third Law). Only **external impulses** remain *(Capote & Mandawe p. 371; Hibbeler Sec. 15.2 to 15.3)*:

$$\sum m_i \mathbf{v}_{i1} + \sum \int_{t_1}^{t_2} \mathbf{F}_{\text{ext}}\,dt = \sum m_i \mathbf{v}_{i2}$$

When the resultant external impulse along an axis is zero ($\sum \int F_{\text{ext},x}\,dt = 0$), **total linear momentum along that axis is conserved**:

$$\sum m_i (v_{i1})_x = \sum m_i (v_{i2})_x$$

A direct consequence applies to any system starting from **rest** with zero external horizontal force (a fisherman walking across a boat, or two barges winched together by a cable in still water). Because total momentum stays zero at every instant, the center of mass never moves ($\Delta x_G = 0$), which yields the displacement balance *(Hibbeler Sec. 15.3)*:

$$\sum m_i \Delta x_i = 0 \implies m_1 \Delta x_1 + m_2 \Delta x_2 = 0$$

> [!tip] Quick fact
> In recoil and cable-pull problems with no external horizontal resistance, mass and weight are proportional ($W = mg$), so $g$ cancels out. You may substitute weights in tons, kN, or $\text{lb}_f$ directly into $\sum W_i v_{i1} = \sum W_i v_{i2}$ or $\sum W_i \Delta x_i = 0$ without converting to slugs or kg. *(AERC Day 24, p. 4)*

> [!example] Worked Example 2. Cannon recoil and two-barge center-of-mass displacement
> **(a)** A $1{,}550\ \text{kg}$ cannon, initially at rest on a smooth horizontal mount, fires a $60\ \text{kg}$ shell horizontally at $525\ \text{m/s}$ relative to the ground. Find the cannon's recoil velocity.
> **(b)** Two barges weighing $10\ \text{tons}$ and $20\ \text{tons}$ rest $100\ \text{ft}$ apart in quiet water, connected by a cable (Figure 1b). A winch on the $20\text{-ton}$ barge reels in the cable until the two barges touch. Neglecting water resistance, how far does the $20\text{-ton}$ barge move *(Hibbeler Sec. 15.3; AERC Day 24 style)*?
>
> **Basis:** Zero external horizontal impulse on each system; $+x$ directed rightward (direction of shell in part a, from $10\text{-ton}$ toward $20\text{-ton}$ barge in part b).
>
> **Step 1. Part (a) Apply horizontal momentum conservation to cannon plus shell.**
> $$0 = m_c v_c + m_s v_s$$
> $$0 = (1{,}550\ \text{kg})\,v_c + (60\ \text{kg})(525\ \text{m/s})$$
> $$v_c = -\frac{31{,}500\ \text{kg}\cdot\text{m/s}}{1{,}550\ \text{kg}} = -20.32\ \text{m/s}$$
>
> **Step 2. Part (b) Apply center-of-mass invariance to the two-barge system.**
> Let $x_2$ be the leftward distance moved by the $20\text{-ton}$ barge ($\Delta x_2 = -x_2$). The $10\text{-ton}$ barge must move rightward by $\Delta x_1 = 100\ \text{ft} - x_2$ so they meet:
> $$W_1 \Delta x_1 + W_2 \Delta x_2 = 0$$
> $$(10\ \text{tons})(100\ \text{ft} - x_2) + (20\ \text{tons})(-x_2) = 0$$
> $$1{,}000\ \text{ton}\cdot\text{ft} = (30\ \text{tons})\,x_2 \implies x_2 = \frac{1{,}000}{30}\ \text{ft} = 33.33\ \text{ft}$$
> The lighter $10\text{-ton}$ barge moves $x_1 = 100 - 33.33 = 66.67\ \text{ft}$ (twice as far as the $20\text{-ton}$ barge).
>
> > [!success] Answer
> > (a) Recoil velocity $v_c = \mathbf{-20.3\ \text{m/s}}$ ($20.3\ \text{m/s}$ opposite the shell); (b) the $20\text{-ton}$ barge moves $\mathbf{33.3\ \text{ft}}$ toward the $10\text{-ton}$ barge.

## 2. Direct central impact and the coefficient of restitution

An **impact** occurs when two bodies collide over a very short interval and produce large impulsive contact forces. Impact is **central** when the mass centers of both bodies lie on the **line of impact** (the common normal to the contacting surfaces), and **direct** when the initial velocities of both bodies also lie along that same line *(Hibbeler Sec. 15.4; Meriam & Kraige Sec. 3/12)*.

Momentum conservation alone gives only **one** scalar equation for two unknown post-impact velocities ($v_{A2}$ and $v_{B2}$). The missing physics lives inside the contact deformation itself.

### 2.1 Deformation phase, restitution phase, and derivation of $e$

Watch two spheres $A$ and $B$ collide head-on with $v_{A1} > v_{B1}$ (Figure 2a). The collision unfolds in two distinct phases *(Hibbeler Sec. 15.4; Meriam & Kraige Sec. 3/12)*:

1. **Deformation (compression) phase ($t_1$ to $t_c$):** The bodies push into each other under normal contact force $P(t)$ until they reach maximum deformation. At that exact instant $t_c$, relative motion ceases and both bodies share a single **common velocity** $v_c = \frac{m_A v_{A1} + m_B v_{B1}}{m_A + m_B}$.
2. **Restitution (recovery) phase ($t_c$ to $t_2$):** Stored elastic strain energy pushes the bodies apart under restoring force $R(t)$ until they separate at velocities $v_{A2}$ and $v_{B2}$. Because real materials suffer internal friction, plastic yielding, and heat generation, the recovery impulse $\int R\,dt$ is smaller than the compression impulse $\int P\,dt$.

Applying linear impulse-momentum to particle $A$ separately over each phase gives:

$$\text{Deformation on } A:\quad m_A v_{A1} - \int P\,dt = m_A v_c \implies \int P\,dt = m_A(v_{A1} - v_c)$$

$$\text{Restitution on } A:\quad m_A v_c - \int R\,dt = m_A v_{A2} \implies \int R\,dt = m_A(v_c - v_{A2})$$

> [!info] Coefficient of Restitution ($e$)
> The **coefficient of restitution** $e$ is defined as the ratio of the restitution impulse to the deformation impulse during impact:
>
> $$e = \frac{\int R\,dt}{\int P\,dt} = \frac{v_c - v_{A2}}{v_{A1} - v_c} = \frac{v_{B2} - v_c}{v_c - v_{B1}}$$
>
> Eliminating the common velocity $v_c$ between the equations for $A$ and $B$ produces the working kinematic form:
>
> $$e = \frac{v_{B2} - v_{A2}}{v_{A1} - v_{B1}} = -\frac{v_{A2} - v_{B2}}{v_{A1} - v_{B1}} = \frac{\text{relative velocity of separation}}{\text{relative velocity of approach}}$$
>
> Units: dimensionless ($0 \le e \le 1$).
>
> *(Capote & Mandawe p. 373; Hibbeler Sec. 15.4; AERC Day 24, p. 2)*

Three physical regimes follow directly from $0 \le e \le 1$:

| Regime | Value of $e$ | Physical behavior | Kinetic energy |
|---|---|---|---|
| **Perfectly elastic** | $e = 1$ | Full elastic recovery ($\int R\,dt = \int P\,dt$); separation speed equals approach speed | Conserved ($\Delta T = 0$) |
| **Inelastic (semi-elastic)** | $0 < e < 1$ | Partial elastic recovery; bodies separate with reduced relative speed | Partially lost to heat and deformation |
| **Perfectly plastic (completely inelastic)** | $e = 0$ | Zero recovery ($\int R\,dt = 0$); bodies stick together at $v_{A2} = v_{B2} = v_c$ | Maximum possible loss for given momentum |

Solving the momentum and restitution equations simultaneously yields the **exact kinetic energy dissipated** in any direct central impact *(Meriam & Kraige Sec. 3/12)*:

$$\Delta T_{\text{loss}} = T_1 - T_2 = \frac{1}{2}\,\frac{m_A m_B}{m_A + m_B}\,(1 - e^2)\,(v_{A1} - v_{B1})^2$$

Notice two immediate checks from this formula: when $e = 1$, $(1 - e^2) = 0$ so zero kinetic energy is lost; when $e = 0$, the loss reaches its maximum $\frac{1}{2}\mu(v_{A1} - v_{B1})^2$ where $\mu = \frac{m_A m_B}{m_A + m_B}$ is the reduced mass.

> [!tip] Quick fact
> **Special mass-ratio rules for perfectly elastic ($e = 1$) impact against a stationary target ($v_{B1} = 0$):**
> - Equal masses ($m_A = m_B$): the striker stops dead ($v_{A2} = 0$) and the target leaves at $v_{B2} = v_{A1}$ (complete velocity swap).
> - Lighter hits heavier ($m_A < m_B$): the lighter striker rebounds backward ($v_{A2} < 0$).
> - Heavier hits lighter ($m_A > m_B$): the heavier striker keeps moving forward ($v_{A2} > 0$). *(Hibbeler Sec. 15.4)*

![[dyn-imp-02-direct-impact-phases.webp|480]]
*Left: normal contact force history separated into deformation impulse $\int P\,dt$ and restitution impulse $\int R\,dt$ across the common-velocity instant $t_c$. Right: multi-bounce elevation decay $h_n = e^{2n}h_0$ for a sphere dropped from $h_0 = 2.50\ \text{m}$ with $e = 0.80$ (Example 4b). Basis: Hibbeler Sec. 15.4; Capote & Mandawe p. 373.*

> [!example] Worked Example 3. Direct central impact: final velocities, impulse, and energy loss
> Sphere $A$ ($m_A = 4.0\ \text{kg}$) moves rightward at $v_{A1} = +8.0\ \text{m/s}$ and strikes sphere $B$ ($m_B = 6.0\ \text{kg}$) moving leftward at $v_{B1} = -2.0\ \text{m/s}$ along the same horizontal line. If $e = 0.65$, determine (a) the common velocity $v_c$ at maximum deformation, (b) the post-impact velocities $v_{A2}$ and $v_{B2}$, (c) the deformation, restitution, and total impulses on $A$, and (d) the kinetic energy lost *(Hibbeler Sec. 15.4 style)*.
>
> **Basis:** Frictionless horizontal track; $+x$ rightward; impulsive contact forces only during impact.
>
> **Step 1. Part (a) Common velocity $v_c$ at maximum deformation.**
> $$v_c = \frac{m_A v_{A1} + m_B v_{B1}}{m_A + m_B} = \frac{(4.0\ \text{kg})(+8.0\ \text{m/s}) + (6.0\ \text{kg})(-2.0\ \text{m/s})}{4.0\ \text{kg} + 6.0\ \text{kg}} = \frac{20.0\ \text{kg}\cdot\text{m/s}}{10.0\ \text{kg}} = +2.00\ \text{m/s}$$
>
> **Step 2. Part (b) Solve momentum conservation and restitution simultaneously.**
> Momentum conservation:
> $$4.0\,v_{A2} + 6.0\,v_{B2} = 20.0\ \text{kg}\cdot\text{m/s}$$
> Restitution ($v_{A1} - v_{B1} = 8.0 - (-2.0) = 10.0\ \text{m/s}$):
> $$v_{B2} - v_{A2} = 0.65(10.0\ \text{m/s}) = 6.50\ \text{m/s} \implies v_{B2} = v_{A2} + 6.50\ \text{m/s}$$
> Substituting into momentum conservation:
> $$4.0\,v_{A2} + 6.0(v_{A2} + 6.50) = 20.0 \implies 10.0\,v_{A2} = 20.0 - 39.0 = -19.0$$
> $$v_{A2} = -1.90\ \text{m/s}\quad (\text{rebounds left})$$
> $$v_{B2} = -1.90 + 6.50 = +4.60\ \text{m/s}\quad (\text{rebounds right})$$
>
> **Step 3. Part (c) Compute deformation, restitution, and total impulses on $A$.**
> $$\int P\,dt = m_A(v_{A1} - v_c) = (4.0\ \text{kg})(8.0 - 2.0)\ \text{m/s} = 24.0\ \text{N}\cdot\text{s}$$
> $$\int R\,dt = m_A(v_c - v_{A2}) = (4.0\ \text{kg})(2.0 - (-1.90))\ \text{m/s} = 15.6\ \text{N}\cdot\text{s}$$
> $$I_{\text{total}} = \int P\,dt + \int R\,dt = 24.0 + 15.6 = 39.6\ \text{N}\cdot\text{s}\quad \left(\text{check: }\frac{15.6}{24.0} = 0.65 = e\right)$$
>
> **Step 4. Part (d) Compute kinetic energy lost (verified two ways).**
> $$T_1 = \frac{1}{2}(4.0\ \text{kg})(8.0\ \text{m/s})^2 + \frac{1}{2}(6.0\ \text{kg})(-2.0\ \text{m/s})^2 = 128.0 + 12.0 = 140.0\ \text{J}$$
> $$T_2 = \frac{1}{2}(4.0\ \text{kg})(-1.90\ \text{m/s})^2 + \frac{1}{2}(6.0\ \text{kg})(4.60\ \text{m/s})^2 = 7.22 + 63.48 = 70.70\ \text{J}$$
> $$\Delta T_{\text{loss}} = 140.0 - 70.70 = 69.30\ \text{J}\quad (49.5\%\ \text{of}\ T_1)$$
> Closed-form check: $\frac{1}{2}\left(\frac{4.0 \times 6.0}{10.0}\right)(1 - 0.65^2)(10.0)^2 = 1.2(0.5775)(100) = 69.30\ \text{J}$.
>
> > [!success] Answer
> > (a) $v_c = \mathbf{+2.00\ \text{m/s}}$; (b) $v_{A2} = \mathbf{-1.90\ \text{m/s}}$, $v_{B2} = \mathbf{+4.60\ \text{m/s}}$; (c) $I_{\text{def}} = \mathbf{24.0\ \text{N}\cdot\text{s}}$, $I_{\text{rest}} = \mathbf{15.6\ \text{N}\cdot\text{s}}$, $I_{\text{tot}} = \mathbf{39.6\ \text{N}\cdot\text{s}}$; (d) $\Delta T_{\text{loss}} = \mathbf{69.3\ \text{J}}$ ($\mathbf{49.5\%}$).

### 2.2 Ballistic pendulum and multi-bounce floor rebound

Two classic board problems pair impact with gravity:

1. **Ballistic pendulum:** A bullet of mass $m_b$ and speed $v_b$ embeds into a hanging block of mass $M$ suspended by a cord of length $L$. Split the event strictly into two stages *(Hibbeler Sec. 15.3; AERC Day 24, p. 4)*:
   - *Stage 1 (Impact, $e = 0$):* Conserve horizontal momentum only: $v_f = \frac{m_b v_b}{m_b + M}$. Mechanical energy is **not** conserved here (typically over $95\%$ turns into heat and wood/lead deformation).
   - *Stage 2 (Post-impact swing):* Conserve mechanical energy only: $\frac{1}{2}(m_b + M)v_f^2 = (m_b + M)gh \implies h = \frac{v_f^2}{2g}$, and $\cos\theta_{\max} = 1 - \frac{h}{L}$. Momentum is **not** conserved during the swing because gravity and cord tension exert external impulses.
2. **Drop-and-rebound on a massive fixed floor ($v_{\text{floor}} = 0$):** A ball dropped from rest at height $h_0$ strikes at $v_1 = \sqrt{2gh_0}$ and rebounds at $v_2 = e\,v_1 = e\sqrt{2gh_0}$. That rebound reaches $h_1 = \frac{v_2^2}{2g} = e^2 h_0$ *(Capote & Mandawe p. 373)*:

$$e = \sqrt{\frac{h_1}{h_0}}, \qquad h_n = e^{2n} h_0$$

Summing the infinite geometric series of down-and-up bounces ($0 < e < 1$) gives total distance traveled and total time until rest:

$$S_{\text{total}} = h_0 + 2\sum_{n=1}^{\infty} h_0 e^{2n} = h_0\,\frac{1 + e^2}{1 - e^2}, \qquad t_{\text{total}} = \sqrt{\frac{2h_0}{g}}\,\frac{1 + e}{1 - e}$$

> [!example] Worked Example 4. Ballistic pendulum and multi-bounce rebound series
> **(a)** A $5.0\ \text{N}$ bullet fired horizontally at $320\ \text{m/s}$ embeds into a $500\ \text{N}$ wooden block hanging from a $1.80\ \text{m}$ rope. Find the vertical rise $h$ of the block, the maximum swing angle $\theta_{\max}$, and the percentage of kinetic energy lost during impact.
> **(b)** A steel ball is dropped from rest at $h_0 = 2.50\ \text{m}$ onto a heavy horizontal plate with $e = 0.80$ (Figure 2b). Find the rebound height after the 1st and 3rd bounces, the total vertical distance traveled before coming to rest, and the total elapsed time *(Capote & Mandawe p. 373; Hibbeler Sec. 15.4 style)*.
>
> **Basis:** Standard gravity $g = 9.81\ \text{m/s}^2$; negligible air resistance; perfectly plastic embedding ($e = 0$) in part (a); stationary infinite-mass plate in part (b).
>
> **Step 1. Part (a) Impact stage: conservation of horizontal momentum.**
> Since $m = W/g$, weights replace masses directly:
> $$v_f = \frac{W_b v_b}{W_b + W_{\text{blk}}} = \frac{(5.0\ \text{N})(320\ \text{m/s})}{5.0\ \text{N} + 500\ \text{N}} = \frac{1{,}600}{505}\ \text{m/s} = 3.1683\ \text{m/s}$$
>
> **Step 2. Part (a) Swing stage: conservation of mechanical energy.**
> $$h = \frac{v_f^2}{2g} = \frac{(3.1683\ \text{m/s})^2}{2(9.81\ \text{m/s}^2)} = 0.5116\ \text{m} = 51.16\ \text{cm}$$
> $$\cos\theta_{\max} = 1 - \frac{h}{L} = 1 - \frac{0.5116\ \text{m}}{1.80\ \text{m}} = 0.7158 \implies \theta_{\max} = 44.3^\circ$$
> Fractional kinetic energy lost during impact: $\frac{W_{\text{blk}}}{W_b + W_{\text{blk}}} = \frac{500}{505} = 99.01\%$.
>
> **Step 3. Part (b) Rebound heights after 1st and 3rd bounces.**
> $$h_1 = e^2 h_0 = (0.80)^2(2.50\ \text{m}) = 1.600\ \text{m}$$
> $$h_3 = e^6 h_0 = (0.80)^6(2.50\ \text{m}) = (0.26214)(2.50\ \text{m}) = 0.6554\ \text{m}$$
>
> **Step 4. Part (b) Total distance and total time before rest.**
> $$S_{\text{total}} = h_0\,\frac{1 + e^2}{1 - e^2} = (2.50\ \text{m})\,\frac{1 + 0.64}{1 - 0.64} = (2.50)\left(\frac{1.64}{0.36}\right)\ \text{m} = 11.39\ \text{m}$$
> $$t_{\text{total}} = \sqrt{\frac{2h_0}{g}}\,\frac{1 + e}{1 - e} = \sqrt{\frac{2(2.50\ \text{m})}{9.81\ \text{m/s}^2}}\,\frac{1.80}{0.20} = (0.7139\ \text{s})(9.0) = 6.43\ \text{s}$$
>
> > [!success] Answer
> > (a) $h = \mathbf{51.2\ \text{cm}}$, $\theta_{\max} = \mathbf{44.3^\circ}$, $\mathbf{99.0\%}$ of initial KE lost on impact; (b) $h_1 = \mathbf{1.60\ \text{m}}$, $h_3 = \mathbf{0.655\ \text{m}}$, $S_{\text{total}} = \mathbf{11.39\ \text{m}}$, $t_{\text{total}} = \mathbf{6.43\ \text{s}}$.

## 3. Oblique central impact and inclined-wall rebound

When one or both colliding bodies approach at an angle to the line connecting their centers, the impact is **oblique central impact** *(Hibbeler Sec. 15.4; Meriam & Kraige Sec. 3/12)*. Solving it in $x$-$y$ coordinates mixes normal and tangential impulses needlessly. Instead, align a local coordinate system directly with the collision geometry (Figure 3a):

- **Line of impact ($n$-axis):** passes through the mass centers perpendicular to the contacting surfaces. All impulsive contact forces act strictly along $n$.
- **Plane of contact ($t$-axis):** tangent to both surfaces at the contact point. For **smooth (frictionless)** bodies, **zero impulsive force** acts along $t$.

Because neither body feels any $t$-direction impulse, the 2D collision decouples into **four scalar equations**:

1. **Tangential momentum of $A$ alone:** $(v_{A2})_t = (v_{A1})_t$
2. **Tangential momentum of $B$ alone:** $(v_{B2})_t = (v_{B1})_t$
3. **System normal momentum:** $m_A(v_{A1})_n + m_B(v_{B1})_n = m_A(v_{A2})_n + m_B(v_{B2})_n$
4. **Normal restitution:** $(v_{B2})_n - (v_{A2})_n = e\big[(v_{A1})_n - (v_{B1})_n\big]$

### 3.1 Oblique rebound off a smooth wall or floor (angle conventions)

When a sphere strikes a stationary smooth floor ($v_{\text{floor}} = 0$), its tangential velocity stays unchanged ($(v_2)_t = (v_1)_t$) while its normal component reverses and scales by $e$: $(v_2)_n = -e\,(v_1)_n$. Because the normal component shrinks while the tangential component stays constant, **an inelastic rebound always flattens closer to the floor** ($\theta < \beta$).

Check which axis the problem measures angles from before writing $\tan$ or $\cot$ (Figure 3b)[^angle-conv].

- **Angles measured from the floor/wall surface ($\beta$ incoming, $\theta$ rebounding, Capote & Mandawe p. 373):**
  $$(v_1)_t = v_1\cos\beta, \quad |(v_1)_n| = v_1\sin\beta \implies \tan\theta = \frac{|(v_2)_n|}{(v_2)_t} = \frac{e\,v_1\sin\beta}{v_1\cos\beta} = e\tan\beta$$
  $$e = \tan\theta \cot\beta = \frac{\tan\theta}{\tan\beta}$$
- **Angles measured from the surface normal ($\alpha_1$ incoming, $\alpha_2$ rebounding, Hibbeler convention):**
  $$e = \frac{\tan\alpha_1}{\tan\alpha_2}$$

> [!tip] Quick fact
> Never memorize $\tan\theta\cot\beta$ blindly without checking the angle reference. Physical check: for $e < 1$, the ball bounces **lower** (closer to the surface, farther from the normal), so the surface angle shrinks ($\theta < \beta$) while the normal angle grows ($\alpha_2 > \alpha_1$). *(Capote & Mandawe p. 373)*

![[dyn-imp-03-oblique-impact-rebound.webp|480]]
*Left: 2D oblique central impact of two smooth spheres resolved onto the line of impact ($n$) and plane of contact ($t$) (Example 6). Right: oblique rebound off a smooth horizontal floor contrasting floor-referenced angles ($\beta, \theta$) and normal-referenced angles ($\alpha_1, \alpha_2$) (Example 5). Basis: Hibbeler Sec. 15.4; Capote & Mandawe p. 373.*

> [!example] Worked Example 5. Oblique rebound off a smooth horizontal floor
> A ball is thrown toward a smooth horizontal floor at $v_1 = 15.0\ \text{m/s}$ making an angle $\beta = 35^\circ$ with the horizontal (Figure 3b). If the coefficient of restitution is $e = 0.75$, determine (a) the rebound angle $\theta$ measured from the floor and (b) the rebound speed $v_2$ *(Capote & Mandawe p. 373)*.
>
> **Basis:** Smooth horizontal floor ($+t$ rightward along floor, $+n$ upward perpendicular to floor); non-impulsive gravity neglected during contact.
>
> **Step 1. Resolve incoming velocity into $t$ and $n$ components.**
> $$(v_1)_t = 15.0\cos 35^\circ = +12.287\ \text{m/s}$$
> $$(v_1)_n = -15.0\sin 35^\circ = -8.604\ \text{m/s}$$
>
> **Step 2. Apply smooth-contact and normal restitution equations.**
> $$(v_2)_t = (v_1)_t = +12.287\ \text{m/s}$$
> $$(v_2)_n = -e\,(v_1)_n = -(0.75)(-8.604\ \text{m/s}) = +6.453\ \text{m/s}$$
>
> **Step 3. Compute rebound angle $\theta$ and rebound speed $v_2$.**
> $$\theta = \tan^{-1}\left(\frac{(v_2)_n}{(v_2)_t}\right) = \tan^{-1}\left(\frac{6.453}{12.287}\right) = 27.71^\circ$$
> Formula check (Capote & Mandawe p. 373): $\tan\theta = e\tan\beta = 0.75\tan 35^\circ = 0.5252 \implies \theta = 27.71^\circ$.
> $$v_2 = \sqrt{(12.287\ \text{m/s})^2 + (6.453\ \text{m/s})^2} = 13.88\ \text{m/s}$$
>
> > [!success] Answer
> > (a) Rebound angle $\theta = \mathbf{27.7^\circ}$ above the floor; (b) rebound speed $v_2 = \mathbf{13.9\ \text{m/s}}$.

> [!example] Worked Example 6. 2D oblique central impact of two smooth spheres
> Two smooth steel spheres collide on a frictionless horizontal table (Figure 3a). Sphere $A$ ($m_A = 1.5\ \text{kg}$) approaches at $v_{A1} = 10.0\ \text{m/s}$ directed $40^\circ$ above the $+n$ line of impact. Sphere $B$ ($m_B = 2.5\ \text{kg}$) approaches at $v_{B1} = 5.0\ \text{m/s}$ directed $150^\circ$ from $+n$ ($30^\circ$ above $-n$). For $e = 0.80$, find the final speed and direction of each sphere, the impulse magnitude delivered to $A$, and the kinetic energy lost *(Hibbeler Sec. 15.4 style)*.
>
> **Basis:** Smooth contact ($\sum F_t = 0$ on each sphere individually); $+n$ directed from center of $A$ to center of $B$, $+t$ directed upward along the plane of contact.
>
> **Step 1. Resolve initial velocities along $n$ and $t$.**
> $$(v_{A1})_n = 10.0\cos 40^\circ = +7.660\ \text{m/s}, \qquad (v_{A1})_t = 10.0\sin 40^\circ = +6.428\ \text{m/s}$$
> $$(v_{B1})_n = 5.0\cos 150^\circ = -4.330\ \text{m/s}, \qquad (v_{B1})_t = 5.0\sin 150^\circ = +2.500\ \text{m/s}$$
>
> **Step 2. Preserve tangential components.**
> $$(v_{A2})_t = +6.428\ \text{m/s}, \qquad (v_{B2})_t = +2.500\ \text{m/s}$$
>
> **Step 3. Solve normal momentum and restitution along the $n$-axis.**
> Normal momentum:
> $$(1.5)(7.660) + (2.5)(-4.330) = 1.5(v_{A2})_n + 2.5(v_{B2})_n \implies 1.5(v_{A2})_n + 2.5(v_{B2})_n = +0.6654\ \text{kg}\cdot\text{m/s}$$
> Normal restitution:
> $$(v_{B2})_n - (v_{A2})_n = 0.80\big[7.660 - (-4.330)\big] = 9.592\ \text{m/s} \implies (v_{B2})_n = (v_{A2})_n + 9.592$$
> Substituting $(v_{B2})_n$ into normal momentum:
> $$4.0(v_{A2})_n + 2.5(9.592) = 0.6654 \implies (v_{A2})_n = \frac{0.6654 - 23.981}{4.0} = -5.829\ \text{m/s}$$
> $$(v_{B2})_n = -5.829 + 9.592 = +3.764\ \text{m/s}$$
>
> **Step 4. Recombine final vectors, impulse on $A$, and energy lost.**
> $$v_{A2} = \sqrt{(-5.829)^2 + (6.428)^2} = 8.677\ \text{m/s}, \qquad \theta_{A2} = \text{atan2}(6.428, -5.829) = 132.2^\circ$$
> $$v_{B2} = \sqrt{(3.764)^2 + (2.500)^2} = 4.518\ \text{m/s}, \qquad \theta_{B2} = \text{atan2}(2.500, 3.764) = 33.6^\circ$$
> $$I_A = m_A\big|(v_{A2})_n - (v_{A1})_n\big| = (1.5\ \text{kg})\big|-5.829 - 7.660\big|\ \text{m/s} = 20.23\ \text{N}\cdot\text{s}$$
> $$T_1 = \frac{1}{2}(1.5)(10.0)^2 + \frac{1}{2}(2.5)(5.0)^2 = 75.00 + 31.25 = 106.25\ \text{J}$$
> $$T_2 = \frac{1}{2}(1.5)(8.677)^2 + \frac{1}{2}(2.5)(4.518)^2 = 56.47 + 25.52 = 81.99\ \text{J}$$
> $$\Delta T_{\text{loss}} = 106.25 - 81.99 = 24.26\ \text{J}\quad (22.8\%)$$
>
> > [!success] Answer
> > $v_{A2} = \mathbf{8.68\ \text{m/s}}$ at $\mathbf{132.2^\circ}$; $v_{B2} = \mathbf{4.52\ \text{m/s}}$ at $\mathbf{33.6^\circ}$; $I_A = \mathbf{20.2\ \text{N}\cdot\text{s}}$; $\Delta T_{\text{loss}} = \mathbf{24.3\ \text{J}}$ ($\mathbf{22.8\%}$).

## 4. Steady fluid jets and variable-mass systems

Fixed-mass equations cover billiard balls and railcars, but mechanical engineers also calculate forces on turbine blades, pipe bends, conveyor belts, and rockets where **mass crosses the system boundary** continuously. Applying linear impulse-momentum to a **control volume** over an infinitesimal time $dt$ handles both steady fluid streams and variable-mass vehicles *(Hibbeler Sec. 15.8 to 15.9; Meriam & Kraige Sec. 4/7)*.

### 4.1 Steady fluid jets on stationary and moving vanes

When a fluid stream of density $\rho$ and cross-sectional area $A$ enters a smooth vane at velocity $\mathbf{v}_{\text{in}}$ and leaves at $\mathbf{v}_{\text{out}}$ with steady mass flow rate $\dot{m} = \rho A v$, the resultant force exerted **by the vane on the fluid** is *(Hibbeler Sec. 15.8; Meriam & Kraige Sec. 4/7)*:

$$\sum \mathbf{F}_{\text{on fluid}} = \dot{m}\,(\mathbf{v}_{\text{out}} - \mathbf{v}_{\text{in}})$$

By Newton's Third Law, the force exerted **by the jet on the vane** is equal and opposite:

$$\mathbf{F}_{\text{on vane}} = \dot{m}\,(\mathbf{v}_{\text{in}} - \mathbf{v}_{\text{out}})$$

When a vane translates away from the jet at speed $u$ along the jet axis, the fluid strikes and leaves the vane at relative speed $v_{\text{rel}} = v_j - u$. Two cases must never be confused *(Hibbeler Sec. 15.8)*:

- **Single moving vane:** the vane moves away from the nozzle, so the jet lengthens and less mass reaches the vane per second: $\dot{m}_{\text{rel}} = \rho A(v_j - u)$, giving $F_x = \rho A(v_j - u)^2(1 - \cos\theta_{\text{def}})$.
- **Series of moving vanes (Pelton wheel buckets):** as one bucket moves away, the next bucket immediately intercepts the jet, so the **full nozzle flow rate** $\dot{m} = \rho A v_j$ is deflected, so $F_x = \rho A v_j (v_j - u)(1 - \cos\theta_{\text{def}})$.

> [!tip] Quick fact
> For a **series of Pelton buckets**, power $P = F_x u = \rho A v_j(v_j - u)u(1 - \cos\theta_{\text{def}})$ is maximized when the bucket speed equals half the jet speed ($u = v_j/2$). For a **single moving vane**, $P \propto (v_j - u)^2 u$ reaches its maximum at $u = v_j/3$. *(Hibbeler Sec. 15.8; Meriam & Kraige Sec. 4/7)*

![[dyn-imp-04-jet-vane-rocket.webp|480]]
*Left: control volume around a $150^\circ$ curved vane showing inlet/outlet jet velocities and force components $F_x, F_y$ on the vane (Example 7). Right: Tsiolkovsky rocket burnout speed ratio $\Delta v/v_e$ versus mass ratio $m_0/m_f$ with the vertical gravity loss $-g t_b/v_e$ marked (Example 8b). Basis: Hibbeler Sec. 15.8 to 15.9.*

> [!example] Worked Example 7. Water jet striking a $150^\circ$ Pelton-style curved vane
> A horizontal water jet ($\rho = 1{,}000\ \text{kg/m}^3$) of diameter $d = 40\ \text{mm}$ and velocity $v_j = 30.0\ \text{m/s}$ strikes a smooth curved vane that deflects the stream through $150^\circ$ from the $+x$ direction (Figure 4a). Find (a) the force components $F_x, F_y$ and resultant $|\mathbf{F}|$ exerted by the jet on a stationary vane, and (b) the horizontal thrust and power developed if the jet drives a **series of Pelton buckets** moving at $u = 12.0\ \text{m/s}$ in the $+x$ direction (compare with a single moving vane at the same speed) *(Hibbeler Sec. 15.8 style)*.
>
> **Basis:** Steady incompressible frictionless flow (relative exit speed equals relative inlet speed); $+x$ rightward, $+y$ upward; deflection angle $\theta_{\text{def}} = 150^\circ$ ($\cos 150^\circ = -0.8660$, $\sin 150^\circ = +0.5000$).
>
> **Step 1. Compute jet area and full nozzle mass flow rate.**
> $$A = \frac{\pi d^2}{4} = \frac{\pi (0.040\ \text{m})^2}{4} = 1.2566 \times 10^{-3}\ \text{m}^2$$
> $$\dot{m} = \rho A v_j = (1{,}000\ \text{kg/m}^3)(1.2566 \times 10^{-3}\ \text{m}^2)(30.0\ \text{m/s}) = 37.70\ \text{kg/s}$$
>
> **Step 2. Part (a) Force of jet on the stationary vane.**
> $$F_x = \dot{m}(v_{\text{in},x} - v_{\text{out},x}) = (37.70\ \text{kg/s})\big[30.0 - 30.0\cos 150^\circ\big]\ \text{m/s} = (37.70)(55.981)\ \text{N} = +2{,}110\ \text{N}$$
> $$F_y = \dot{m}(v_{\text{in},y} - v_{\text{out},y}) = (37.70\ \text{kg/s})\big[0 - 30.0\sin 150^\circ\big]\ \text{m/s} = (37.70)(-15.0)\ \text{N} = -565.5\ \text{N}$$
> $$|\mathbf{F}| = \sqrt{(2{,}110.4\ \text{N})^2 + (-565.5\ \text{N})^2} = 2{,}185\ \text{N} = 2.19\ \text{kN}$$
>
> **Step 3. Part (b) Series of Pelton buckets at $u = 12.0\ \text{m/s}$ (full $\dot{m} = 37.70\ \text{kg/s}$).**
> $$v_{\text{rel}} = v_j - u = 30.0\ \text{m/s} - 12.0\ \text{m/s} = 18.0\ \text{m/s}$$
> $$F_{x,\text{series}} = \dot{m}\,v_{\text{rel}}(1 - \cos 150^\circ) = (37.70\ \text{kg/s})(18.0\ \text{m/s})(1.8660) = 1{,}266\ \text{N}$$
> $$P_{\text{series}} = F_{x,\text{series}}\,u = (1{,}266.3\ \text{N})(12.0\ \text{m/s}) = 15{,}195\ \text{W} = 15.20\ \text{kW}$$
> For a single moving vane at $u = 12.0\ \text{m/s}$, $\dot{m}_{\text{rel}} = \rho A v_{\text{rel}} = 22.62\ \text{kg/s}$, which gives $F_{x,\text{single}} = 759.8\ \text{N}$ and $P_{\text{single}} = 9.12\ \text{kW}$ ($40\%$ less because $40\%$ of the jet never catches the single vane).
>
> > [!success] Answer
> > (a) Stationary vane: $F_x = \mathbf{2.11\ \text{kN}}$ (right), $F_y = \mathbf{-566\ \text{N}}$ (down), $|\mathbf{F}| = \mathbf{2.19\ \text{kN}}$; (b) Pelton bucket series: $F_x = \mathbf{1.27\ \text{kN}}$, $P = \mathbf{15.2\ \text{kW}}$ (single vane: $760\ \text{N}$, $9.12\ \text{kW}$).

### 4.2 Variable-mass systems: accretion (conveyors) and ejection (rockets)

When the mass $m(t)$ inside a body changes over time, the general variable-mass equation of motion adds a thrust or drag term equal to the mass-transfer rate times the **relative velocity** $\mathbf{v}_{\text{rel}}$ of the entering or exiting mass *(Hibbeler Sec. 15.9; Meriam & Kraige Sec. 4/7)*:

- **Mass accretion (conveyor belt receiving vertical material at rate $\dot{m}_{\text{in}}$):** Material lands with zero horizontal velocity and must be accelerated to belt speed $v$. The required horizontal driving force is $F = \dot{m}_{\text{in}} v$, and the input power is $P = Fv = \dot{m}_{\text{in}} v^2$. Because the rate of kinetic energy gained by the material is only $\frac{1}{2}\dot{m}_{\text{in}} v^2$, **exactly half of the belt drive power dissipates as impact friction** when the material slips up to belt speed.
- **Mass ejection (rocket expelling gas at rate $\dot{m}_e = -dm/dt$ and constant relative exhaust speed $v_e$):** The exhaust produces an upward thrust $T = \dot{m}_e v_e$. For vertical launch against constant gravity $g$ (neglecting drag), integrating $m\frac{dv}{dt} = \dot{m}_e v_e - mg$ from $m_0$ to burnout mass $m_f$ over burn time $t_b = (m_0 - m_f)/\dot{m}_e$ gives the **Tsiolkovsky rocket equation with gravity loss** (Figure 4b):

$$v_{\text{burnout}} = v_0 + v_e \ln\!\left(\frac{m_0}{m_f}\right) - g\,t_b$$

> [!example] Worked Example 8. Conveyor belt accretion and sounding rocket burnout speed
> **(a)** Crushed ore drops vertically onto a horizontal conveyor belt at $80\ \text{kg/s}$. The belt runs at a constant speed of $2.50\ \text{m/s}$. Neglecting bearing friction, find the horizontal drive force, the mechanical power supplied to the belt, and the rate at which kinetic energy is imparted to the ore.
> **(b)** A vertical sounding rocket has initial launch mass $m_0 = 4{,}000\ \text{kg}$ ($3{,}000\ \text{kg}$ propellant and $1{,}000\ \text{kg}$ dry structure). Its engine burns propellant at a steady rate $\dot{m}_e = 50\ \text{kg/s}$ with relative exhaust velocity $v_e = 2{,}200\ \text{m/s}$. Neglecting aerodynamic drag, find (i) the rocket thrust, (ii) the initial upward acceleration at liftoff, and (iii) the burnout speed at fuel exhaustion *(Hibbeler Sec. 15.9; Meriam & Kraige Sec. 4/7)*.
>
> **Basis:** Constant belt speed in part (a); vertical launch from rest ($v_0 = 0$) with constant $g = 9.81\ \text{m/s}^2$ in part (b).
>
> **Step 1. Part (a) Conveyor belt drive force, power, and ore kinetic energy rate.**
> $$F_{\text{belt}} = \dot{m}_{\text{in}}\,v = (80\ \text{kg/s})(2.50\ \text{m/s}) = 200.0\ \text{N}$$
> $$P_{\text{belt}} = F_{\text{belt}}\,v = (200.0\ \text{N})(2.50\ \text{m/s}) = 500.0\ \text{W}$$
> $$\dot{T}_{\text{ore}} = \frac{1}{2}\dot{m}_{\text{in}}\,v^2 = \frac{1}{2}(80\ \text{kg/s})(2.50\ \text{m/s})^2 = 250.0\ \text{W}\quad (250\ \text{W}\ \text{dissipated in slip friction})$$
>
> **Step 2. Part (b) Rocket thrust and initial acceleration.**
> $$T = \dot{m}_e v_e = (50\ \text{kg/s})(2{,}200\ \text{m/s}) = 110{,}000\ \text{N} = 110.0\ \text{kN}$$
> $$a_0 = \frac{T - m_0 g}{m_0} = \frac{110{,}000\ \text{N} - (4{,}000\ \text{kg})(9.81\ \text{m/s}^2)}{4{,}000\ \text{kg}} = \frac{70{,}760\ \text{N}}{4{,}000\ \text{kg}} = 17.69\ \text{m/s}^2$$
>
> **Step 3. Part (b) Burn duration and burnout velocity.**
> $$t_b = \frac{m_0 - m_f}{\dot{m}_e} = \frac{4{,}000\ \text{kg} - 1{,}000\ \text{kg}}{50\ \text{kg/s}} = 60.0\ \text{s}$$
> $$v_{\text{burnout}} = v_e \ln\!\left(\frac{m_0}{m_f}\right) - g\,t_b = (2{,}200\ \text{m/s})\ln(4.0) - (9.81\ \text{m/s}^2)(60.0\ \text{s})$$
> $$v_{\text{burnout}} = 3{,}049.85\ \text{m/s} - 588.60\ \text{m/s} = 2{,}461\ \text{m/s}$$
>
> > [!success] Answer
> > (a) $F_{\text{belt}} = \mathbf{200\ \text{N}}$, $P_{\text{belt}} = \mathbf{500\ \text{W}}$, $\dot{T}_{\text{ore}} = \mathbf{250\ \text{W}}$; (b) $T = \mathbf{110\ \text{kN}}$, $a_0 = \mathbf{17.7\ \text{m/s}^2}$, $v_{\text{burnout}} = \mathbf{2{,}461\ \text{m/s}}$.

## 5. Angular impulse, angular momentum, and planar rigid-body systems

Torque is the rotational analogue of force; **angular momentum** is the rotational analogue of linear momentum. Taking the moment of linear momentum $m\mathbf{v}$ about a fixed reference point $O$ produces the particle angular momentum vector *(Capote & Mandawe p. 371; Hibbeler Sec. 15.5 to 15.6)*:

$$\mathbf{H}_O = \mathbf{r} \times m\mathbf{v}$$

In planar (2D) motion, its scalar magnitude is $H_O = d\,(mv) = mrv\sin\phi$ (counterclockwise positive), where $d = r\sin\phi$ is the perpendicular lever arm from $O$ to the velocity line of action (Figure 5a).

Differentiating $\mathbf{H}_O$ with respect to time gives $\dot{\mathbf{H}}_O = (\mathbf{v} \times m\mathbf{v}) + (\mathbf{r} \times m\mathbf{a}) = \mathbf{r} \times \sum\mathbf{F} = \sum \mathbf{M}_O$. Integrating from $t_1$ to $t_2$ yields the **Principle of Angular Impulse and Momentum**:

$$(\mathbf{H}_O)_1 + \sum \int_{t_1}^{t_2} \mathbf{M}_O\,dt = (\mathbf{H}_O)_2$$

When all external forces pass through the fixed point $O$ (central-force motion, such as planetary gravity or a tether cord through a table hole), $\sum \mathbf{M}_O = \mathbf{0}$ and **angular momentum about $O$ is conserved** ($r_1 v_1 \sin\phi_1 = r_2 v_2 \sin\phi_2$).

### 5.1 Planar rigid-body angular momentum and the rolling-contact shortcut

Summing $\mathbf{r}_i \times m_i \mathbf{v}_i$ across every particle of a planar rigid body gives three clean forms for scalar angular momentum *(Hibbeler Sec. 19.1 to 19.2; Meriam & Kraige Sec. 6/8)*:

- **About the mass center $G$ (always valid):** $H_G = I_G \omega$, governed by $I_G \omega_1 + \sum \int M_G\,dt = I_G \omega_2$.
- **About a fixed axis of rotation $O$:** $H_O = I_G \omega + m v_G \bar{r} = (I_G + m\bar{r}^2)\omega = I_O \omega$, governed by $I_O \omega_1 + \sum \int M_O\,dt = I_O \omega_2$.
- **About any arbitrary reference point $P$ in general plane motion:** $H_P = I_G \omega + m v_G d$, where $d$ is the signed perpendicular arm from $P$ to $\mathbf{v}_G$.

For a wheel, drum, or spool **rolling without slipping** on a fixed surface, the instantaneous contact point $C$ has $v_G = \omega R$ and $H_C = I_G\omega + m(\omega R)R = (I_G + mR^2)\omega = I_C\omega$. Taking angular impulse-momentum about $C$ **eliminates the unknown static friction force $F_f$ and normal force $N$ in one step** (Figure 5b):

$$I_C \omega_1 + \sum \int_{t_1}^{t_2} M_C\,dt = I_C \omega_2$$

> [!tip] Quick fact
> When internal forces pull sliding masses inward on a freely spinning turntable (or when a spinning clutch engages a stationary disk), external torque is zero so $I_1 \omega_1 = I_2 \omega_2$. **Rotational kinetic energy is NOT conserved**: pulling masses inward *increases* kinetic energy (positive internal work), while slipping clutch friction *decreases* kinetic energy (heat loss). *(Hibbeler Sec. 19.3)*

![[dyn-imp-05-angular-momentum-rigid.webp|480]]
*Left: particle angular momentum $H_O = d\,(mv) = mr v\sin\phi$ about fixed point $O$. Right: rolling spool pulled horizontally at the top of its inner hub; taking moments about instantaneous contact $C$ bypasses static friction $F_f$ (Example 10). Basis: Hibbeler Sec. 15.5, 19.2.*

> [!example] Worked Example 9. Spinning turntable with inward-sliding blocks
> A horizontal turntable with centroidal mass moment of inertia $I_t = 12.0\ \text{kg}\cdot\text{m}^2$ rotates freely about a frictionless vertical axis at $\omega_1 = 3.00\ \text{rad/s}$. Two $2.0\ \text{kg}$ blocks sit in radial slots at $r_1 = 0.80\ \text{m}$ from the axis. Internal cords pull both blocks inward to $r_2 = 0.25\ \text{m}$. Determine (a) the new angular velocity $\omega_2$ and (b) the mechanical work performed by the internal pulling cords *(Hibbeler Sec. 19.3 style)*.
>
> **Basis:** Frictionless vertical pivot ($\sum M_z = 0$); treat blocks as point masses ($I_{\text{block}} = mr^2$).
>
> **Step 1. Compute initial and final system moments of inertia about the vertical axis.**
> $$I_1 = I_t + 2m r_1^2 = 12.0\ \text{kg}\cdot\text{m}^2 + 2(2.0\ \text{kg})(0.80\ \text{m})^2 = 12.0 + 2.56 = 14.56\ \text{kg}\cdot\text{m}^2$$
> $$I_2 = I_t + 2m r_2^2 = 12.0\ \text{kg}\cdot\text{m}^2 + 2(2.0\ \text{kg})(0.25\ \text{m})^2 = 12.0 + 0.25 = 12.25\ \text{kg}\cdot\text{m}^2$$
>
> **Step 2. Part (a) Conserve angular momentum about the vertical axis.**
> $$I_1 \omega_1 = I_2 \omega_2 \implies \omega_2 = \left(\frac{14.56\ \text{kg}\cdot\text{m}^2}{12.25\ \text{kg}\cdot\text{m}^2}\right)(3.00\ \text{rad/s}) = 3.566\ \text{rad/s}$$
>
> **Step 3. Part (b) Compute internal pulling work from the change in rotational kinetic energy.**
> $$T_1 = \frac{1}{2}I_1 \omega_1^2 = \frac{1}{2}(14.56\ \text{kg}\cdot\text{m}^2)(3.00\ \text{rad/s})^2 = 65.52\ \text{J}$$
> $$T_2 = \frac{1}{2}I_2 \omega_2^2 = \frac{1}{2}(12.25\ \text{kg}\cdot\text{m}^2)(3.5657\ \text{rad/s})^2 = 77.88\ \text{J}$$
> $$U_{\text{cords}} = T_2 - T_1 = 77.88\ \text{J} - 65.52\ \text{J} = +12.36\ \text{J}$$
>
> > [!success] Answer
> > (a) $\omega_2 = \mathbf{3.57\ \text{rad/s}}$; (b) internal work done by cords $U_{\text{cords}} = \mathbf{12.4\ \text{J}}$.

> [!example] Worked Example 10. Horizontal cable impulse on a rolling spool
> A $50\ \text{kg}$ spool with radius of gyration $k_G = 0.25\ \text{m}$, outer radius $R = 0.40\ \text{m}$, and inner hub radius $r = 0.20\ \text{m}$ starts from rest on a rough horizontal floor (Figure 5b). A cable wrapped over the **top** of the inner hub pulls horizontally to the right with a constant force $P = 120\ \text{N}$ for $t = 3.0\ \text{s}$. Assuming rolling without slipping, find (a) the angular speed $\omega_2$ and center speed $v_{G2}$ at $t = 3.0\ \text{s}$, and (b) the magnitude, direction, and minimum static friction coefficient $\mu_s$ required to prevent slipping *(Hibbeler Sec. 19.2 style)*.
>
> **Basis:** Rolling without slipping ($v_G = \omega R$); clockwise rotation positive, $+x$ rightward; $g = 9.81\ \text{m/s}^2$.
>
> **Step 1. Compute $I_G$ and $I_C$ about the bottom contact point $C$.**
> $$I_G = m k_G^2 = (50\ \text{kg})(0.25\ \text{m})^2 = 3.125\ \text{kg}\cdot\text{m}^2$$
> $$I_C = I_G + m R^2 = 3.125\ \text{kg}\cdot\text{m}^2 + (50\ \text{kg})(0.40\ \text{m})^2 = 3.125 + 8.000 = 11.125\ \text{kg}\cdot\text{m}^2$$
>
> **Step 2. Part (a) Apply angular impulse-momentum about contact point $C$ (bypasses $F_f$).**
> The lever arm of $P$ above $C$ is $R + r = 0.40 + 0.20 = 0.60\ \text{m}$ (clockwise):
> $$0 + P(R + r)\,t = I_C \omega_2$$
> $$(120\ \text{N})(0.60\ \text{m})(3.0\ \text{s}) = (11.125\ \text{kg}\cdot\text{m}^2)\,\omega_2$$
> $$\omega_2 = \frac{216.0\ \text{N}\cdot\text{m}\cdot\text{s}}{11.125\ \text{kg}\cdot\text{m}^2} = 19.42\ \text{rad/s}\quad (\text{CW})$$
> $$v_{G2} = \omega_2 R = (19.416\ \text{rad/s})(0.40\ \text{m}) = 7.77\ \text{m/s}\quad (\text{right})$$
>
> **Step 3. Part (b) Apply horizontal linear impulse-momentum to find $F_f$ and $\mu_{s,\min}$.**
> Assuming $F_f$ initially points to the left:
> $$(P - F_f)\,t = m v_{G2} \implies F_f = P - \frac{m v_{G2}}{t} = 120\ \text{N} - \frac{(50\ \text{kg})(7.766\ \text{m/s})}{3.0\ \text{s}} = 120 - 129.44 = -9.44\ \text{N}$$
> The negative sign proves $F_f = 9.44\ \text{N}$ acts to the **right** (assisting the pull because the high lever arm drives clockwise spin faster than pure translation would).
> $$\mu_{s,\min} = \frac{|F_f|}{mg} = \frac{9.44\ \text{N}}{(50\ \text{kg})(9.81\ \text{m/s}^2)} = 0.0192$$
>
> > [!success] Answer
> > (a) $\omega_2 = \mathbf{19.4\ \text{rad/s}}$ (CW), $v_{G2} = \mathbf{7.77\ \text{m/s}}$ (right); (b) $F_f = \mathbf{9.44\ \text{N}}$ to the **right**, so $\mu_s \ge \mathbf{0.0192}$ prevents slipping.

## 6. Eccentric impact of rigid bodies and the center of percussion

When a projectile strikes a hanging bar, a baseball hits a bat, or a striker hits a pivoted pendulum below its hinge, the line of impact does not pass through the mass centers of both bodies. This is **eccentric impact** *(Hibbeler Sec. 19.4; Meriam & Kraige Sec. 6/8)*.

### 6.1 Conservation of $H_O$, contact-point restitution, and the center of percussion

A pivoted rigid body struck horizontally at distance $d$ below its hinge $O$ experiences two horizontal impulses: the impact impulse $\int F\,dt$ at $C$ and an unknown **impulsive pin reaction** $\int O_x\,dt$ at $O$ (Figure 6a). Because $\int O_x\,dt$ is external to the projectile-plus-bar system, **linear momentum is NOT conserved**. Two governing equations replace it:

1. **Conserve angular momentum about the fixed pivot $O$:** The pin impulse passes directly through $O$ (zero lever arm), so $\sum H_{O1} = \sum H_{O2}$ holds exactly:
   $$m_s v_{s1} d = I_O \omega_2 + m_s v_{s2} d$$
2. **Apply the coefficient of restitution $e$ strictly to the normal velocities of the contact point $C$** (never to the bar's mass center $G$):
   $$e = \frac{(v_{C,\text{bar}})_2 - v_{s2}}{v_{s1} - (v_{C,\text{bar}})_1} = \frac{d\,\omega_2 - v_{s2}}{v_{s1} - 0}$$

Solving those two equations together gives the post-impact angular speed of any stationary pivoted body struck by a particle of mass $m_s$ at distance $d$:

$$\omega_2 = \frac{m_s v_{s1} d\,(1 + e)}{I_O + m_s d^2}$$

Now inspect the horizontal pin reaction on the bar alone. From linear and angular impulse-momentum on the bar:

$$\int F\,dt + \int O_x\,dt = m_b v_{G2} = m_b \bar{r}\,\omega_2, \qquad d\int F\,dt = I_O \omega_2$$

Eliminating $\omega_2$ expresses the pin impulse ratio directly in terms of the impact distance $d$ (Figure 6b):

$$\frac{\int O_x\,dt}{\int F\,dt} = \frac{m_b \bar{r}\,d}{I_O} - 1 = \frac{d}{q} - 1$$

> [!info] Center of Percussion ($P$ at distance $q$)
> The **center of percussion** is the unique impact point along a pivoted rigid body at which a transverse blow produces **zero impulsive reaction** at the pivot pin ($\int O_x\,dt = 0$). Its distance from pivot $O$ is:
>
> $$q = \frac{I_O}{m\bar{r}} = \bar{r} + \frac{k_G^2}{\bar{r}}$$
>
> For a uniform slender rod of length $L$ pivoted at one end ($I_O = \frac{1}{3}mL^2$, $\bar{r} = \frac{L}{2}$): $q = \frac{2}{3}L$.
>
> *(Hibbeler Sec. 19.4; Meriam & Kraige Sec. 6/8)*

> [!tip] Quick fact
> Striking **above** the center of percussion ($d < q$) forces the pin to push **opposite** the blow ($\int O_x\,dt < 0$). Striking **below** $q$ ($d > q$) forces the pin to push **in the same direction** as the blow ($\int O_x\,dt > 0$). Striking at $d = q$ eliminates the sting at the pivot completely (the "sweet spot" of a bat or Charpy impact pendulum). *(Hibbeler Sec. 19.4)*

![[dyn-imp-06-eccentric-impact-percussion.webp|480]]
*Left: pivoted uniform slender bar struck horizontally at distance $d$ below pin $O$ with mass center $G$ and center of percussion $P$ at $q = \frac{2}{3}L$. Right: horizontal pin impulse ratio $(\int O_x\,dt)/(\int F\,dt) = (d/q) - 1$ versus normalized impact location $d/L$; the line crosses zero at $d = \frac{2}{3}L$ (Example 11). Basis: Hibbeler Sec. 19.4.*

> [!example] Worked Example 11. Eccentric impact on a pivoted bar and zero-reaction verification
> A uniform slender bar ($m_b = 6.0\ \text{kg}$, $L = 1.20\ \text{m}$) hangs vertically at rest from a smooth top pin $O$ (Figure 6a). A $0.40\ \text{kg}$ steel ball moving horizontally to the right at $v_{s1} = 15.0\ \text{m/s}$ strikes the bar at $d = 1.00\ \text{m}$ below $O$ with $e = 0.50$.
> **(a)** Find the bar's angular velocity $\omega_2$, the ball's rebound velocity $v_{s2}$, the impact impulse $\int F\,dt$, and the horizontal pin impulse $\int O_x\,dt$.
> **(b)** Locate the bar's center of percussion $q$ and verify that striking at $d = q$ reduces $\int O_x\,dt$ to zero *(Hibbeler Sec. 19.4 style)*.
>
> **Basis:** $+x$ rightward, CCW about $O$ positive; $I_O = \frac{1}{3}m_b L^2$ and $\bar{r} = L/2 = 0.60\ \text{m}$; gravity is non-impulsive during contact.
>
> **Step 1. Compute $I_O$ and Part (a) angular velocity $\omega_2$ and rebound speed $v_{s2}$.**
> $$I_O = \frac{1}{3}(6.0\ \text{kg})(1.20\ \text{m})^2 = 2.880\ \text{kg}\cdot\text{m}^2$$
> $$\omega_2 = \frac{m_s v_{s1} d(1 + e)}{I_O + m_s d^2} = \frac{(0.40\ \text{kg})(15.0\ \text{m/s})(1.00\ \text{m})(1 + 0.50)}{2.880\ \text{kg}\cdot\text{m}^2 + (0.40\ \text{kg})(1.00\ \text{m})^2} = \frac{9.000}{3.280}\ \text{rad/s} = 2.744\ \text{rad/s}\quad (\text{CCW})$$
> $$v_{s2} = d\,\omega_2 - e\,v_{s1} = (1.00\ \text{m})(2.7439\ \text{rad/s}) - (0.50)(15.0\ \text{m/s}) = 2.744 - 7.500 = -4.756\ \text{m/s}\quad (\text{left})$$
>
> **Step 2. Part (a) Compute impact impulse $\int F\,dt$ and horizontal pin impulse $\int O_x\,dt$.**
> From linear impulse-momentum on the ball alone:
> $$\int F\,dt = m_s(v_{s1} - v_{s2}) = (0.40\ \text{kg})\big[15.0 - (-4.756)\big]\ \text{m/s} = 7.902\ \text{N}\cdot\text{s}$$
> From linear impulse-momentum on the bar alone ($v_{G2} = \bar{r}\,\omega_2 = 0.60 \times 2.7439 = 1.6463\ \text{m/s}$):
> $$\int O_x\,dt = m_b v_{G2} - \int F\,dt = (6.0\ \text{kg})(1.6463\ \text{m/s}) - 7.902\ \text{N}\cdot\text{s} = 9.878 - 7.902 = +1.976\ \text{N}\cdot\text{s}$$
> Ratio check: $1.976 / 7.902 = +0.250 = (1.00/0.80) - 1$, which matches Figure 6b.
>
> **Step 3. Part (b) Locate center of percussion $q$ and verify zero pin impulse.**
> $$q = \frac{I_O}{m_b \bar{r}} = \frac{2.880\ \text{kg}\cdot\text{m}^2}{(6.0\ \text{kg})(0.60\ \text{m})} = 0.800\ \text{m} = \frac{2}{3}(1.20\ \text{m})$$
> At $d = q = 0.800\ \text{m}$:
> $$\omega_2 = \frac{(0.40)(15.0)(0.80)(1.50)}{2.880 + (0.40)(0.80)^2} = \frac{7.200}{3.136} = 2.2959\ \text{rad/s}$$
> $$v_{s2} = (0.80)(2.2959) - 7.500 = -5.6633\ \text{m/s}$$
> $$\int F\,dt = 0.40\big[15.0 - (-5.6633)\big] = 8.2653\ \text{N}\cdot\text{s}, \qquad m_b \bar{r}\omega_2 = 6.0(0.60)(2.2959) = 8.2653\ \text{N}\cdot\text{s}$$
> $$\int O_x\,dt = 8.2653 - 8.2653 = 0\ \text{N}\cdot\text{s}$$
>
> > [!success] Answer
> > (a) $\omega_2 = \mathbf{2.74\ \text{rad/s}}$ (CCW), $v_{s2} = \mathbf{-4.76\ \text{m/s}}$ (left), $\int F\,dt = \mathbf{7.90\ \text{N}\cdot\text{s}}$, $\int O_x\,dt = \mathbf{+1.98\ \text{N}\cdot\text{s}}$ (right); (b) $q = \mathbf{0.800\ \text{m}}$, where $\int O_x\,dt = \mathbf{0}$.

## 7. Self-checks

> [!question]- 1. A $12\ \text{kg}$ aluminum box drops $0.20\ \text{m}$ from rest onto a heavy wooden beam and rebounds $0.05\ \text{m}$ upward. What impulse did the beam deliver to the box, and what is $e$?
> > [!success]- Answer
> > Impact speed $v_1 = -\sqrt{2(9.81)(0.20)} = -1.981\ \text{m/s}$ (downward); rebound speed $v_2 = +\sqrt{2(9.81)(0.05)} = +0.9905\ \text{m/s}$ (upward). Taking $+y$ upward, $I = m(v_2 - v_1) = 12\big[0.9905 - (-1.981)\big] = \mathbf{35.7\ \text{N}\cdot\text{s}}$ upward (never subtract magnitudes!). Restitution $e = \sqrt{0.05/0.20} = \mathbf{0.50}$.

> [!question]- 2. In a ballistic pendulum, why can you NOT equate the bullet's initial kinetic energy $\frac{1}{2}m_b v_b^2$ directly to the block's final potential energy $(m_b + M)gh$?
> > [!success]- Answer
> > The embedding collision is perfectly plastic ($e = 0$), so a fraction $\frac{M}{m_b + M}$ (typically $95\%$ to $99\%$) of the bullet's initial kinetic energy dissipates as heat and deformation during impact. Mechanical energy is conserved only **after** impact during the upward swing.

> [!question]- 3. A smooth ball hits a smooth horizontal floor at $45^\circ$ from the floor with $e = 0.60$. What is its rebound angle measured from the floor?
> > [!success]- Answer
> > Using floor-referenced angles: $\tan\theta = e\tan\beta = 0.60\tan 45^\circ = 0.60 \implies \theta = \mathbf{31.0^\circ}$. (Check: $e < 1$, so the rebound angle must be smaller than $45^\circ$.)

> [!question]- 4. Two identical smooth spheres collide head-on with $e = 1$. Sphere $A$ moves at $+0.85\ \text{m/s}$ and sphere $B$ moves at $-0.53\ \text{m/s}$. Without writing any algebra, what are their velocities right after impact?
> > [!success]- Answer
> > Equal-mass perfectly elastic 1D impact swaps velocities completely: $v_{A2} = \mathbf{-0.53\ \text{m/s}}$ and $v_{B2} = \mathbf{+0.85\ \text{m/s}}$.

> [!question]- 5. A water jet strikes a single moving vane versus a Pelton wheel (series of buckets), both moving at speed $u = 0.4\,v_j$. Why does the Pelton wheel generate $67\%$ more thrust and power?
> > [!success]- Answer
> > On a Pelton wheel, consecutive buckets intercept the entire nozzle flow $\dot{m} = \rho A v_j$. On a single vane moving away at $0.4\,v_j$, only $\dot{m}_{\text{rel}} = \rho A(v_j - u) = 0.6\,\dot{m}$ catches the vane, so the ratio is $1.0 / 0.6 = 1.667$ ($67\%$ higher).

> [!question]- 6. A horizontal cable pulls a rolling drum along a rough floor. Why does taking angular impulse-momentum about the bottom contact point $C$ give $\omega_2$ directly, whereas taking it about $G$ leaves two unknowns?
> > [!success]- Answer
> > Both the unknown static friction force $F_f$ and the normal force $N$ pass through $C$ and have zero moment arm about $C$. About $G$, $F_f$ has lever arm $R$ and appears as a second unknown alongside $\omega_2$.

> [!question]- 7. A projectile hits a hanging uniform slender rod at its bottom tip ($d = L$). Does the top hinge $O$ push in the same direction as the projectile or opposite to it?
> > [!success]- Answer
> > Because $d = L$ is **below** the center of percussion $q = \frac{2}{3}L$, $\frac{\int O_x\,dt}{\int F\,dt} = \frac{L}{(2/3)L} - 1 = +0.50 > 0$: the hinge pushes in the **same direction** as the strike to keep the top end from whipping backward.

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Direct impulse, average impact force, and English $g_c$ units
- **Spot it:** Gives mass (or weight in $\text{lb}_m/\text{lb}_f$), initial and final velocities, and a short stopping or contact time $\Delta t$ (or an $F$-$t$ graph).
- **3-Minute Steps:**
  1. Pick a positive axis and assign explicit $+$ / $-$ signs to $v_1$ and $v_2$ (rebound reverses sign!).
  2. In English units, convert $v$ to $\text{ft/s}$ ($\text{mi/h} \times 5280/3600$) and divide weight by $32.2$ to get slugs.
  3. Compute $I = m(v_2 - v_1)$ (or area under $F(t)$), then divide by $\Delta t$ for $F_{\text{avg}} = I/\Delta t$.
- **Traps & conventions:** Subtracting $|v_2| - |v_1|$ instead of adding $|v_2| + |v_1|$ on a rebound; forgetting $g_c = 32.2$ on $\text{lb}_m$ momentum.
- **Sanity check:** Stopping a fast bullet or projectile in milliseconds produces forces in the tens of kN or kips.

### Pattern 2: 1D direct central impact and coefficient of restitution $e$
- **Spot it:** Two bodies collide head-on with given $e$ (or keywords "perfectly elastic", "stick together / couple / perfectly plastic").
- **3-Minute Steps:**
  1. Write momentum conservation with signed velocities: $m_A v_{A1} + m_B v_{B1} = m_A v_{A2} + m_B v_{B2}$.
  2. If $e = 0$, solve directly: $v_f = (m_A v_{A1} + m_B v_{B1})/(m_A + m_B)$.
  3. Otherwise write $v_{B2} = v_{A2} + e(v_{A1} - v_{B1})$, substitute into step 1, and solve for $v_{A2}$, then $v_{B2}$.
  4. If asked for energy loss, use $\Delta T = \frac{1}{2}\frac{m_A m_B}{m_A + m_B}(1 - e^2)(v_{A1} - v_{B1})^2$ directly.
- **Traps & conventions:** Flipping the sign order in the numerator of $e$ (always match $B - A$ over $A - B$); using weights in mixed units without checking consistency.
- **Sanity check:** Total momentum after must equal total momentum before to 4 significant digits, and $T_2 \le T_1$.

### Pattern 3: Ballistic pendulum, recoil, and two-body center-of-mass shift
- **Spot it:** Bullet fired into hanging block, cannon firing shell, or fisherman/barges moving in still water.
- **3-Minute Steps:**
  1. **Ballistic pendulum:** First find $v_f = \frac{W_b v_b}{W_b + W_{\text{blk}}}$ (momentum only), then $h = \frac{v_f^2}{2g}$ and $\cos\theta = 1 - h/L$ (energy only).
  2. **Recoil:** $v_{\text{gun}} = -(m_{\text{shell}}/m_{\text{gun}})v_{\text{shell}}$.
  3. **Barge / boat shift from rest:** $x_{\text{heavy}} = \frac{W_{\text{light}}}{W_{\text{light}} + W_{\text{heavy}}} D$.
- **Traps & conventions:** Equating bullet KE directly to block PE (wrong by a factor of $M/m_b$); forgetting that the lighter barge moves farther than the heavier one.
- **Sanity check:** For a ballistic pendulum, $v_f \ll v_b$ and $h$ is typically centimeters to a few decimeters.

### Pattern 4: Drop-and-rebound and 2D oblique impact / wall bounce
- **Spot it:** Ball dropped from $h_0$ rebounding to $h_1$, ball thrown at an angle against a smooth floor, or two smooth spheres colliding at angles.
- **3-Minute Steps:**
  1. **Vertical drop:** $e = \sqrt{h_1/h_0}$, $h_n = e^{2n}h_0$, $S_{\text{total}} = h_0\frac{1+e^2}{1-e^2}$.
  2. **Smooth floor oblique bounce:** Keep $(v_2)_t = (v_1)_t$, scale $(v_2)_n = -e(v_1)_n$; if angles are from the floor, $\tan\theta = e\tan\beta$.
  3. **Two spheres in 2D:** Resolve onto $n$ (line of centers) and $t$ (tangent); freeze both $t$ components; solve 1D impact along $n$; recombine with Pythagoras and $\text{atan2}$.
- **Traps & conventions:** Using $e = h_1/h_0$ instead of $\sqrt{h_1/h_0}$; applying $e = \tan\theta\cot\beta$ when the problem gave angles measured from the **normal** ($\alpha_1, \alpha_2$).
- **Sanity check:** For $e < 1$, rebound angle from the floor must satisfy $\theta < \beta$ and rebound speed $v_2 < v_1$.

### Pattern 5: Steady fluid jets, moving vanes, and rockets
- **Spot it:** Water jet hitting a curved blade/Pelton wheel, ore dropping on a conveyor belt, or rocket burn rate and exhaust speed.
- **3-Minute Steps:**
  1. Compute $\dot{m} = \rho A v_j$ (Pelton series / stationary) or $\dot{m}_{\text{rel}} = \rho A(v_j - u)$ (single moving vane).
  2. Force on vane: $F_x = \dot{m}_{\text{eff}} v_{\text{rel}}(1 - \cos\theta_{\text{def}})$, $F_y = -\dot{m}_{\text{eff}} v_{\text{rel}}\sin\theta_{\text{def}}$; power $P = F_x u$.
  3. Rocket: $T = \dot{m}_e v_e$, $t_b = (m_0 - m_f)/\dot{m}_e$, $v_b = v_e\ln(m_0/m_f) - g t_b$.
- **Traps & conventions:** Using $\dot{m}_{\text{rel}}$ for a Pelton bucket series (or full $\dot{m}$ for a single vane); flipping the sign of $\cos\theta_{\text{def}}$ when $\theta_{\text{def}} > 90^\circ$ (for $150^\circ$, $1 - \cos 150^\circ = 1.866$, not $0.134$).
- **Sanity check:** A $180^\circ$ reversal doubles the thrust of a flat $90^\circ$ plate ($1 - (-1) = 2$).

### Pattern 6: Angular momentum, clutches/turntables, rolling impulse, and eccentric impact
- **Spot it:** Spinning disk/turntable with changing radius or clutch lockup, rolling spool pulled for time $t$, or projectile hitting a pivoted rod.
- **3-Minute Steps:**
  1. **Clutch / turntable:** Conserve $H_z$: $I_1\omega_1 = I_2\omega_2$; find slip time from $I_B\omega_f = M_f t$; compute $\Delta T = T_1 - T_2$.
  2. **Rolling spool / drum:** Compute $I_C = I_G + mR^2$ and solve $I_C\omega_2 = I_C\omega_1 + \sum M_C t$ directly.
  3. **Eccentric impact on pivoted rod:** Use $\omega_2 = \frac{m_s v_{s1} d(1 + e)}{I_O + m_s d^2}$, then $v_{s2} = d\omega_2 - e v_{s1}$, and $q = I_O/(m_b \bar{r})$.
- **Traps & conventions:** Conserving linear momentum on a pivoted bar (wrong because of pin impulse $\int O_x\,dt$); applying $e$ to mass center $v_G$ instead of contact point $v_C = d\omega_2$.
- **Sanity check:** Center of percussion $q$ always lies **below** $G$ ($q > \bar{r}$); for a uniform rod pivoted at an end, $q = \frac{2}{3}L$.

## Appendix A. Formula Sheet

### Linear impulse, momentum, and direct / oblique impact

| Quantity / Law | Formula | Units (SI / English) |
|---|---|---|
| Linear momentum | $\mathbf{L} = m\mathbf{v} = \frac{W}{g}\mathbf{v}$ | $\text{kg}\cdot\text{m/s}$ ($\text{N}\cdot\text{s}$) / $\text{lb}_f\cdot\text{s}$ |
| Linear impulse | $\mathbf{I} = \int_{t_1}^{t_2} \mathbf{F}\,dt = \mathbf{F}_{\text{avg}}\,\Delta t$ | $\text{N}\cdot\text{s}$ / $\text{lb}_f\cdot\text{s}$ |
| Impulse-momentum principle | $m\mathbf{v}_1 + \sum \int_{t_1}^{t_2}\mathbf{F}\,dt = m\mathbf{v}_2$ | $\text{N}\cdot\text{s}$ / $\text{lb}_f\cdot\text{s}$ |
| Conservation of linear momentum | $\sum m_i \mathbf{v}_{i1} = \sum m_i \mathbf{v}_{i2}$ (when $\sum \int \mathbf{F}_{\text{ext}}\,dt = \mathbf{0}$) | $\text{kg}\cdot\text{m/s}$ |
| Center-of-mass invariance (from rest) | $m_1 \Delta x_1 + m_2 \Delta x_2 = 0$ | $\text{kg}\cdot\text{m}$ or $\text{ton}\cdot\text{ft}$ |
| Coefficient of restitution ($e$) | $e = \frac{\int R\,dt}{\int P\,dt} = \frac{(v_{B2})_n - (v_{A2})_n}{(v_{A1})_n - (v_{B1})_n}$ | Dimensionless ($0 \le e \le 1$) |
| Kinetic energy loss (direct impact) | $\Delta T_{\text{loss}} = \frac{1}{2}\frac{m_A m_B}{m_A + m_B}(1 - e^2)(v_{A1} - v_{B1})^2$ | $\text{J}$ / $\text{ft}\cdot\text{lb}_f$ |
| Drop-and-rebound height & series | $e = \sqrt{h_1/h_0},\quad h_n = e^{2n}h_0,\quad S_{\text{tot}} = h_0\frac{1+e^2}{1-e^2},\quad t_{\text{tot}} = \sqrt{\frac{2h_0}{g}}\frac{1+e}{1-e}$ | $\text{m}$, $\text{s}$ |
| Smooth-floor oblique rebound | $e = \tan\theta\cot\beta$ (floor angles); $e = \tan\alpha_1/\tan\alpha_2$ (normal angles) | Dimensionless |
| Smooth 2D oblique impact | $(v_{A2})_t = (v_{A1})_t,\quad (v_{B2})_t = (v_{B1})_t$ (normal $n$ follows 1D rules) | $\text{m/s}$ |

### Steady fluid jets, variable-mass systems, angular momentum, and eccentric impact

| Quantity / Law | Formula | Units (SI / English) |
|---|---|---|
| Fluid jet force on vane | $\mathbf{F}_{\text{on vane}} = \dot{m}(\mathbf{v}_{\text{in}} - \mathbf{v}_{\text{out}})$ | $\text{N}$ / $\text{lb}_f$ |
| Single moving vane vs. Pelton series | Single: $\dot{m}_{\text{rel}} = \rho A(v_j - u)$; Pelton series: $\dot{m} = \rho A v_j$ | $\text{kg/s}$ |
| Conveyor belt accretion force & power | $F = \dot{m}_{\text{in}} v,\quad P = \dot{m}_{\text{in}} v^2$ ($50\%$ to KE, $50\%$ slip heat) | $\text{N}$, $\text{W}$ |
| Rocket thrust & burnout speed | $T = \dot{m}_e v_e,\quad v_{\text{burnout}} = v_0 + v_e\ln(m_0/m_f) - g t_b$ | $\text{N}$, $\text{m/s}$ |
| Particle angular momentum | $\mathbf{H}_O = \mathbf{r} \times m\mathbf{v}$ (2D scalar: $H_O = d\,mv = mr v\sin\phi$) | $\text{kg}\cdot\text{m}^2\text{/s}$ |
| Angular impulse-momentum | $(\mathbf{H}_O)_1 + \sum \int_{t_1}^{t_2}\mathbf{M}_O\,dt = (\mathbf{H}_O)_2$ | $\text{N}\cdot\text{m}\cdot\text{s}$ |
| Rigid-body planar angular momentum | $H_G = I_G\omega$; fixed pivot $H_O = I_O\omega$; rolling contact $H_C = I_C\omega$ | $\text{kg}\cdot\text{m}^2\text{/s}$ |
| Eccentric impact on pivoted body | $\omega_2 = \frac{m_s v_{s1} d(1 + e)}{I_O + m_s d^2},\quad v_{s2} = d\omega_2 - e v_{s1}$ | $\text{rad/s}$, $\text{m/s}$ |
| Center of percussion ($q$) | $q = \frac{I_O}{m\bar{r}} = \bar{r} + \frac{k_G^2}{\bar{r}}$ (uniform end-pivoted rod: $q = \frac{2}{3}L$) | $\text{m}$ / $\text{ft}$ |
| Horizontal pin impulse ratio | $\frac{\int O_x\,dt}{\int F\,dt} = \frac{d}{q} - 1$ | Dimensionless |

## Appendix B. Board Traps

1. **Forgetting $g_c = 32.2$ in English momentum problems:** Computing $P = Wv$ with $W$ in $\text{lb}_m$ produces $\text{lb}_m\cdot\text{ft/s}$, which is $32.2$ times larger than $\text{lb}_f\cdot\text{s}$. Always divide by $32.2\ \text{ft/s}^2$.
2. **Dropping the sign reversal on a rebound:** When a ball strikes a wall at $-10\ \text{m/s}$ and rebounds at $+6\ \text{m/s}$, $\Delta v = +6 - (-10) = +16\ \text{m/s}$, not $4\ \text{m/s}$.
3. **Equating kinetic energy before and after a ballistic-pendulum strike:** Plastic embedding dissipates $\frac{M}{m_b + M}$ of the initial kinetic energy. Use momentum for impact, then mechanical energy for the swing.
4. **Confusing $e = \sqrt{h_1/h_0}$ with $e = h_1/h_0$:** Height scales with $v^2$, so the height ratio is $e^2$, not $e$. For $e = 0.90$, the ball rebounds to $0.81\,h_0$.
5. **Mixing floor angles and normal angles in oblique rebound:** Capote & Mandawe's $e = \tan\theta\cot\beta$ requires $\beta$ and $\theta$ measured from the **surface**. If angles $\alpha_1, \alpha_2$ are measured from the **normal**, the relation flips to $e = \tan\alpha_1/\tan\alpha_2$.
6. **Applying $e$ to total velocity magnitudes in 2D oblique impact:** Restitution applies **only** to the normal velocity components along the line of impact ($n$-axis), never to total speeds $v_A$ and $v_B$.
7. **Forgetting the negative sign of $\cos\theta_{\text{def}}$ for deflection angles above $90^\circ$:** A $150^\circ$ Pelton vane reverses the $x$-velocity component ($\cos 150^\circ = -0.866$), so $v_{\text{in},x} - v_{\text{out},x} = v(1 - (-0.866)) = 1.866\,v$.
8. **Using single-vane flow rate on a Pelton bucket series (or vice versa):** A single moving vane intercepts $\dot{m}_{\text{rel}} = \rho A(v_j - u)$; a wheel carrying a series of buckets intercepts the full jet $\dot{m} = \rho A v_j$.
9. **Assuming conveyor-belt accretion power equals kinetic energy rate:** Accelerating dropped material onto a moving belt requires $P = \dot{m}v^2$, which is **double** the kinetic energy gain $\frac{1}{2}\dot{m}v^2$ because $50\%$ is lost to slip friction.
10. **Conserving mechanical energy during clutch lockup or inward radial pulling:** Angular momentum is conserved when external torque is zero, but kinetic energy drops during clutch slip (heat) and rises when masses are pulled inward (positive internal work).
11. **Conserving linear momentum during eccentric impact on a pivoted bar:** The fixed hinge $O$ supplies an impulsive reaction $\int O_x\,dt$ unless impact hits the center of percussion $q$. Always conserve **angular momentum about $O$**.
12. **Applying restitution to the mass center $G$ instead of contact point $C$ in eccentric impact:** On a pivoted bar struck at distance $d$ from $O$, the contact point moves at $v_C = d\omega_2$, whereas $G$ moves at $\bar{r}\omega_2$. Restitution always uses $v_C$.

## Appendix C. Source Index

### AERC Engineering Sciences (Physics & Mechanics) Day 16 (`AERC Day 24`, pp. 1 to 4)

| Page | Content | Placed in section |
|---|---|---|
| 1 | Work-energy and momentum bridge overview | Assumed background, Sec. 1 |
| 2 | Linear impulse-momentum, conservation of momentum, coefficient of restitution $e$ | Sec. 1, Sec. 2.1 |
| 3 | Impact regimes and rotational momentum overview | Sec. 2.1, Sec. 5 |
| 4 | Railcar coupling, inelastic collision energy, ballistic pendulum, recoil applications | Sec. 1.2, Sec. 2.2, Solving Guide |

### Capote & Mandawe, *Complete Engineering Mathematics & Sciences* (Ch. 13, pp. 370 to 373)

| Page | Content | Placed in section |
|---|---|---|
| 370 | Linear impulse ($I = F\Delta t$), momentum ($P = mV$), impulse-momentum theorem, angular impulse | Sec. 1, Sec. 5, Appendix A |
| 371 | Angular momentum ($H = r \times mV = I\omega$), Law of Conservation of Momentum | Sec. 1.2, Sec. 5, Appendix A |
| 372 | Collision equations and restitution summary | Sec. 2.1 |
| 373 | Coefficient of restitution ($e = 0, 1, 0 < e < 1$), drop-and-rebound ($e = \sqrt{h_2/h_1}$), oblique rebound ($e = \tan\theta\cot\beta$) | Sec. 2.1, Sec. 2.2, Sec. 3.1, Appendix A |

### Textbook spine (Hibbeler 14th ed. Ch. 15 and Ch. 19; Meriam & Kraige 8th ed. Ch. 3, Ch. 4, and Ch. 6)

| Source section | Content | Placed in section |
|---|---|---|
| Hibbeler Sec. 15.1 to 15.3 / Meriam Sec. 3/9 | Principle of linear impulse-momentum, variable forces, impulsive vs. non-impulsive forces, systems of particles | Sec. 1.1, Sec. 1.2 |
| Hibbeler Sec. 15.4 / Meriam Sec. 3/12 | Direct central impact (deformation/restitution derivation), energy loss, 2D oblique central impact | Sec. 2.1, Sec. 2.2, Sec. 3 |
| Hibbeler Sec. 15.5 to 15.7 / Meriam Sec. 3/10 | Particle angular momentum, moment-angular-momentum law, central-force conservation | Sec. 5 |
| Hibbeler Sec. 15.8 to 15.9 / Meriam Sec. 4/7 | Steady fluid streams (stationary/moving vanes, Pelton buckets) and variable-mass systems (accretion, rockets) | Sec. 4.1, Sec. 4.2 |
| Hibbeler Sec. 19.1 to 19.4 / Meriam Sec. 6/8 | Planar rigid-body angular momentum, rolling contact shortcut, clutches/turntables, eccentric impact, center of percussion | Sec. 5.1, Sec. 6.1 |

### Figure Specifications (`Images/`)

| Figure file | Section | Description |
|---|---|---|
| `dyn-imp-01-impulse-force-time.webp` | Sec. 1 | Trapezoidal braking $F(t)$ impulse area vs. $F_{\text{avg}}$ (Ex. 1a) and two-barge CM invariance (Ex. 2b) |
| `dyn-imp-02-direct-impact-phases.webp` | Sec. 2 | Deformation vs. restitution contact force history and multi-bounce height decay $h_n = e^{2n}h_0$ (Ex. 4b) |
| `dyn-imp-03-oblique-impact-rebound.webp` | Sec. 3 | 2D oblique central impact $n$-$t$ axes (Ex. 6) and oblique floor rebound angle conventions (Ex. 5) |
| `dyn-imp-04-jet-vane-rocket.webp` | Sec. 4 | $150^\circ$ curved vane control volume (Ex. 7) and Tsiolkovsky rocket burnout curve with gravity loss (Ex. 8b) |
| `dyn-imp-05-angular-momentum-rigid.webp` | Sec. 5 | Particle angular momentum lever arm $d = r\sin\phi$ and rolling spool impulse-momentum about $C$ (Ex. 10) |
| `dyn-imp-06-eccentric-impact-percussion.webp` | Sec. 6 | Pivoted slender bar with $G$ and center of percussion $P$ ($q = \frac{2}{3}L$) and pin impulse ratio plot (Ex. 11) |

[^angle-conv]: Capote & Mandawe (p. 373) define $\beta$ and $\theta$ relative to the horizontal floor or wall surface, so $e = \tan\theta\cot\beta$. Several US mechanics textbooks (including Hibbeler Sec. 15.4) define incidence and rebound angles $\alpha_1$ and $\alpha_2$ relative to the surface normal, which is the complement ($\alpha_1 = 90^\circ - \beta$, $\alpha_2 = 90^\circ - \theta$) and yields $e = \tan\alpha_1/\tan\alpha_2$. Both expressions are identical once the angle reference is identified.
