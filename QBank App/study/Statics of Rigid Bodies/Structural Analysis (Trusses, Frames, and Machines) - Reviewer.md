---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)"
subject: Statics of Rigid Bodies
topic: "Statics: force systems & equilibrium"
drill: stat-structural-analysis-trusses-frames
board-subject: MESL
tags:
  - statics-of-rigid-bodies
  - reviewer
  - structural-analysis
  - trusses
  - frames-and-machines
---

# Structural Analysis (Trusses, Frames, and Machines) - Reviewer

> [!abstract] What this lesson asks for
> - Classify planar and 3D trusses, verify static determinacy ($m + r = 2j$ or $m + r = 3j$), and recognize instability.
> - Find member forces in tension ($T$) or compression ($C$) using the Method of Joints and tilted-axis shortcuts.
> - Spot zero-force members by inspection in 2D and 3D before writing equilibrium equations.
> - Extract single interior forces, non-parallel chord intersections, and compound-truss links with the Method of Sections.
> - Solve 3D space trusses using position unit vectors and ball-and-socket joint equilibrium.
> - Dismember frames, machines, compound beams, and frictionless pulley hoists using Newton's third law and two-force member shortcuts.

Full treatment, derivations, and every worked step: [[Structural Analysis (Trusses, Frames, and Machines)]].

## 1. Terms

- **Truss and planar truss**: A rigid framework of slender straight bars pinned at their ends. A planar truss lies in one plane and carries coplanar loads through purlins (roofs) or floor beams (bridges).
- **Truss design idealizations**: All external loads act at the joints (half the member weight at each end pin if self-weight is included), and joints behave as smooth frictionless pins when bar centerlines are concurrent. Every bar becomes a two-force member.
- **Tension ($T$) and compression ($C$)**: Tension elongates a bar and pulls away from the joint on a joint free-body diagram. Compression shortens a bar and pushes toward the joint.
- **Simple truss**: A rigid truss built from a base triangle (2D, $m = 2j - 3$ with $r = 3$) or a base tetrahedron (3D, $m = 3j - 6$ with $r = 6$) by adding 2 bars and 1 joint (2D) or 3 bars and 1 joint (3D).
- **Compound truss**: Two or more simple trusses joined by three non-parallel, non-concurrent links, or by a common pin plus one non-concurrent link.
- **Zero-force member**: A truss bar carrying zero axial force under the given load case. Builders keep it to brace compression chords against buckling and to handle reversed or erection loads.
- **Space truss**: A 3D pin-jointed framework modeled with ball-and-socket joints carrying spatial axial forces.
- **Multi-force member**: A member subjected to three or more forces, or forces plus a couple moment. Its pin forces do not act along the bar axis and must be drawn as rectangular components ($B_x, B_y$).
- **Frame and machine**: A frame is a stationary structure containing at least one multi-force member. A machine has moving parts that transmit and alter applied forces.

![[stat-4-01.png|420]]
*Simple truss expansion from a base triangle, axial force sense on a joint, and a two-part compound truss linked by three bars. Based on Hibbeler Figs. 6-4 to 6-6 and MESL Roadmap §9.4.*

> [!tip] Quick fact Compression members require thicker cross-sections than tension members carrying the same force because compressive bars can fail by buckling.

## 2. Formulas

### Static determinacy and truss equilibrium

| Structure type | Determinacy condition | Unstable | Indeterminate |
| :---- | :---- | :---- | :---- |
| Planar truss (2D) | $m + r = 2j$ | $m + r < 2j$ | $m + r > 2j$ |
| Space truss (3D) | $m + r = 3j$ | $m + r < 3j$ | $m + r > 3j$ |

- Variables: $m$ = number of members, $r$ = external support reactions, $j$ = number of joints.
- Necessary condition only: parallel or concurrent support reactions, or an unbraced rectangular panel, make a truss unstable even when $m + r = 2j$.

$$\sum F_x = 0, \qquad \sum F_y = 0 \quad \text{(2D Method of Joints, } \le 2 \text{ unknowns)}$$

$$\sum F_x = 0, \qquad \sum F_y = 0, \qquad \sum M_O = 0 \quad \text{(2D Method of Sections, } \le 3 \text{ unknowns)}$$

- Zero-force Rule 1 (2D): Two non-collinear bars at an unloaded, unsupported joint both carry zero force.
- Zero-force Rule 2 (2D): Three bars at a joint with two collinear carry zero force in the third bar if no external load or reaction has a component along that third bar. The collinear pair carries equal force.
- Tilted-axis shortcut: When two unknown bars at a joint are both inclined, orient $x'$ along one unknown and write $\sum F_{y'} = 0$ perpendicular to it to isolate the other unknown in one line.
- Units: forces in $\text{N}$, $\text{kN}$, $\text{lb}$, or $\text{kip}$; moments in $\text{N}\cdot\text{m}$, $\text{kN}\cdot\text{m}$, or $\text{lb}\cdot\text{ft}$.

![[stat-4-02.png|420]]
*Truss geometry, Joint A free-body diagram with 3-4-5 slope components, and the two zero-force joint inspection rules. Based on Hibbeler Figs. 6-10 to 6-12.*

![[stat-4-03.png|420]]
*Method of Sections cut a-a isolating the left segment (moment centers G and C), and extending non-parallel chords GF and CD to external intersection O. Based on Hibbeler Figs. 6-16 and 6-17.*

### Space trusses (3D)

$$\mathbf{F}_{AB} = F_{AB},\frac{\mathbf{r}_{AB}}{r_{AB}} = F_{AB}\left(\frac{x_B - x_A}{r_{AB}}\mathbf{i} + \frac{y_B - y_A}{r_{AB}}\mathbf{j} + \frac{z_B - z_A}{r_{AB}}\mathbf{k}\right)$$

$$\sum F_x = \sum F_y = \sum F_z = 0 \quad \text{(3D joint, } \le 3 \text{ unknowns)}$$

- 3D Method of Sections: 6 scalar equations ($\sum \mathbf{F} = \mathbf{0}$, $\sum \mathbf{M} = \mathbf{0}$).
- 3D zero-force rule: At an unloaded, unsupported joint, if all bars except one lie in a single plane, that out-of-plane bar carries zero force.

![[stat-4-04.png|420]]
*3D geometry and joint vector equilibrium for the space truss in Worked Answer 6. Based on Hibbeler Fig. 6-20.*

### Frames, machines, and pulley hoists

$$\sum F_x = 0, \qquad \sum F_y = 0, \qquad \sum M_O = 0 \quad \text{(each dismembered 2D member)}$$

$$W = mg \quad (g = 9.81\text{ m/s}^2), \qquad \text{IMA} = \frac{W}{P} = n_{\text{segments}}$$

- Two-force member rule: Any bar pinned at two points only, with no intermediate load or couple, carries one scalar force $F$ along the line joining the pins.
- Continuous frictionless cable: Tension $P$ is uniform everywhere along a single rope wrapped over frictionless pulleys.

![[stat-4-05.png|420]]
*Dismembering a two-member frame using two-force member AB and separating a compound beam at internal pin B. Based on Hibbeler Figs. 6-28 and 6-29.*

## 3. Worked answers

**1. Method of Joints without reactions first (Hibbeler Ex. 6.1).** Right-triangle truss ($AB = 2\text{ m}$ vertical, $AC = 2\text{ m}$ horizontal, $BC$ at $45^\circ$, $500\text{ N}$ right at $B$).

- Joint $B$, $\sum F_x = 0$: $500\text{ N} - F_{BC}\sin 45^\circ = 0 \implies \boxed{F_{BC} = 707.1\text{ N (C)}}$
- Joint $B$, $\sum F_y = 0$: $(707.11\text{ N})\cos 45^\circ - F_{BA} = 0 \implies \boxed{F_{BA} = 500\text{ N (T)}}$
- Joint $C$, $\sum F_x = 0$: $-F_{CA} + (707.11\text{ N})\cos 45^\circ = 0 \implies \boxed{F_{CA} = 500\text{ N (T)}}$
- Joint $C$, $\sum F_y = 0$: $C_y - (707.11\text{ N})\sin 45^\circ = 0 \implies \boxed{C_y = 500\text{ N (up)}}$

**2. Reactions first, 3-4-5 slope (Hibbeler Ex. 6.3).** Roller at $A(0,0)$, $400\text{ N}$ down at $B(3,4)\text{ m}$, pin at $C(6,4)\text{ m}$, $600\text{ N}$ right at $D(6,0)$.

- Global: $C_x = 600\text{ N}$ (left); $\sum M_C = 0 \implies A_y = (400(3) + 600(4))/6 = 600\text{ N}$ (up); $C_y = 200\text{ N}$ (down).
- Joint $A$, $\sum F_y = 0$: $600\text{ N} - (4/5)F_{AB} = 0 \implies \boxed{F_{AB} = 750\text{ N (C)}}$
- Joint $A$, $\sum F_x = 0$: $F_{AD} - (3/5)(750\text{ N}) = 0 \implies \boxed{F_{AD} = 450\text{ N (T)}}$
- Joint $D$, $\sum F_x = 0$: $-450\text{ N} + (3/5)F_{DB} + 600\text{ N} = 0 \implies F_{DB} = -250\text{ N} \implies \boxed{F_{DB} = 250\text{ N (T)}}$
- Joint $D$, $\sum F_y = 0$: $-F_{DC} - (4/5)(-250\text{ N}) = 0 \implies \boxed{F_{DC} = 200\text{ N (C)}}$
- Joint $C$, $\sum F_x = 0$: $F_{CB} - 600\text{ N} = 0 \implies \boxed{F_{CB} = 600\text{ N (C)}}$

**3. Zero-force inspection in a Fink truss (Hibbeler Ex. 6.4).** Bottom chord $A\text{-}H\text{-}G\text{-}F\text{-}E$, rafters $A\text{-}B\text{-}C\text{-}D\text{-}E$, $2\text{ kN}$ perpendicular to left rafter at $B$, $5\text{ kN}$ down at $C$.

- Joint $G$ (Rule 2): $F_{GC} = 0$.
- Joint $D$ (Rule 2): $F_{DF} = 0$.
- Joint $F$ (Rule 2, after removing $DF$): $F_{FC} = 0$.
- Joint $B$ carries $2\text{ kN}$ along $BH$, so $F_{BH} = 2\text{ kN (C)}$ and $HC$ is nonzero.
- Answer: $\boxed{\text{Zero-force members: } GC,; DF,; FC}$

**4. Method of Sections, parallel chords (Hibbeler Ex. 6.5).** Cut $a\text{-}a$ through $GE$, $GC$, $BC$; $A(0,0)$ pin, $D(12,0)$ roller, $1200\text{ N}$ down at $C(8,0)$, $400\text{ N}$ right at $E(8,3)$, $G(4,3)$.

- Global: $A_x = 400\text{ N}$ (left); $D_y = (1200(8) + 400(3))/12 = 900\text{ N}$ (up); $A_y = 300\text{ N}$ (up).
- $\sum M_G = 0$: $-(300\text{ N})(4\text{ m}) - (400\text{ N})(3\text{ m}) + F_{BC}(3\text{ m}) = 0 \implies \boxed{F_{BC} = 800\text{ N (T)}}$
- $\sum M_C = 0$: $-(300\text{ N})(8\text{ m}) + F_{GE}(3\text{ m}) = 0 \implies \boxed{F_{GE} = 800\text{ N (C)}}$
- $\sum F_y = 0$: $300\text{ N} - (3/5)F_{GC} = 0 \implies \boxed{F_{GC} = 500\text{ N (T)}}$

**5. Non-parallel chords (Hibbeler Ex. 6.6).** Cut $a\text{-}a$ through $GF$, $CF$ ($45^\circ$), $CD$; $16\text{ m}$ span, $5\text{ kN}$ at $C(8,0)$, $3\text{ kN}$ at $D(12,0)$, $F(12,4)$, $G(8,6)$.

- Global $\sum M_A = 0$: $E_y = (5(8) + 3(12))/16 = 4.75\text{ kN}$ (up).
- Extend $GF$ to $O$ at distance $x$ right of $E$: $4/(4+x) = 6/(8+x) \implies x = 4\text{ m}$.
- Slide $F_{CF}$ to $C$ ($12\text{ m}$ left of $O$), $\sum M_O = 0$: $-F_{CF}\sin 45^\circ(12\text{ m}) + (3\text{ kN})(8\text{ m}) - (4.75\text{ kN})(4\text{ m}) = 0$
- $F_{CF} = (24 - 19)/(12\sin 45^\circ) = 5/8.4853 \implies \boxed{F_{CF} = 0.589\text{ kN (C)}}$

**6. 3D space truss (Hibbeler Ex. 6.8).** $A(0,0,2)$ with $-4\mathbf{j}\text{ kN}$; $B(0,2,2)$ with $-2\mathbf{k}\text{ kN}$; $C(0,0,0)$, $D(0,2,0)$, $E(2,2,0)\text{ m}$.

- Joint $A$: $\mathbf{u}_{AE} = (2\mathbf{i} + 2\mathbf{j} - 2\mathbf{k})/(2\sqrt{3}) \implies F_{AE} = 0,; F_{AC} = 0,; \boxed{F_{AB} = 4.00\text{ kN (T)}}$
- Joint $B$, $\sum F_x = 0$: $F_{BE}/\sqrt{2} = 0 \implies F_{BE} = 0$.
- Joint $B$, $\sum F_y = 0$: $-4\text{ kN} + F_{CB}/\sqrt{2} = 0 \implies \boxed{F_{CB} = 5.66\text{ kN (C)}}$[^1]
- Joint $B$, $\sum F_z = 0$: $-2\text{ kN} - F_{BD} + (5.657\text{ kN})/\sqrt{2} = 0 \implies \boxed{F_{BD} = 2.00\text{ kN (T)}}$[^2]
- Base bars by 3D zero-force rule: $F_{DE} = F_{DC} = F_{CE} = 0$.

**7. Frictionless pulley machine (Hibbeler Ex. 6.14).** $600\text{ N}$ load on pulley $A$ (3 upward ropes), link $BC$ tension $T$, pulley $B$ (2 ropes down), pulley $C$ (2 ropes down + ceiling reaction $R$).

- Pulley $A$: $3P - 600\text{ N} = 0 \implies \boxed{P = 200\text{ N}}$
- Pulley $B$: $T - 2(200\text{ N}) = 0 \implies \boxed{T = 400\text{ N}}$
- Pulley $C$: $R - 2(200\text{ N}) - 400\text{ N} = 0 \implies \boxed{R = 800\text{ N}}$

**8. Frame with two-force member (Hibbeler Ex. 6.16).** Horizontal beam $BC$ ($4\text{ m}$) pinned at wall $C$, $2000\text{ N}$ down at midpoint, braced at $B$ by two-force strut $AB$ at $60^\circ$.

- Member $BC$, $\sum M_C = 0$: $(2000\text{ N})(2\text{ m}) - (F_{AB}\sin 60^\circ)(4\text{ m}) = 0 \implies F_{AB} = 1154.7\text{ N}$
- $\sum F_x = 0$: $C_x = (1154.7\text{ N})\cos 60^\circ \implies \boxed{C_x = 577\text{ N (left on } BC\text{)}}$
- $\sum F_y = 0$: $C_y = 2000\text{ N} - (1154.7\text{ N})\sin 60^\circ \implies \boxed{C_y = 1000\text{ N (up on } BC\text{)}}$

**9. Compound beam with internal hinge (Hibbeler Ex. 6.17).** Fixed at $A$, pin at $B$ ($AB = 4\text{ m}$), roller at $C$ ($BC = 2\text{ m}$). $10\text{ kN}$ load (3-4-5, down-left) at $2\text{ m}$ from $A$; $4\text{ kN/m}$ UDL on $BC$ ($8\text{ kN}$ at $1\text{ m}$ from $B$).

- Segment $BC$: $B_x = 0$; $\sum M_B = 0 \implies \boxed{C_y = 4.00\text{ kN (up)}}$; $\sum F_y = 0 \implies B_y = 4.00\text{ kN}$ (up on $BC$).
- Segment $AB$ (reverse $B_y$ down): $A_x = 10(3/5) \implies \boxed{A_x = 6.00\text{ kN (right)}}$
- $\sum M_A = 0$: $M_A - (10\text{ kN})(4/5)(2\text{ m}) - (4.00\text{ kN})(4\text{ m}) = 0 \implies \boxed{M_A = 32.0\text{ kN}\cdot\text{m (CCW)}}$
- $\sum F_y = 0$: $A_y - (10\text{ kN})(4/5) - 4.00\text{ kN} = 0 \implies \boxed{A_y = 12.0\text{ kN (up)}}$

## 4. Traps

- **Tension vs. compression arrow direction**: Tension pulls away from the joint; compression pushes toward it. Reversing the arrow flips the label.
- **Skipping reactions before Method of Joints**: When every joint starts with three or more unknown bars, solve global support reactions first (or start at an unloaded two-bar corner).
- **Zero-force misidentification**: A two-member joint is not zero-force if a support reaction or external load acts at that pin. Re-scan after crossing out each zero-force bar.
- **Cutting too many unknowns**: A planar section provides three equations. Cut at most three unknowns, unless three of four cut members intersect at a single moment center.
- **Moment center location**: Summing moments about a joint on the discarded half (or an external intersection $O$) is valid, provided only forces on the kept segment enter the equation.
- **Forgetting to reverse pin forces**: In frames and compound beams, internal pin components $B_x, B_y$ must act equal and opposite on mating members.
- **Mislabeling two-force members**: Treating an unloaded two-pin strut as a multi-force member doubles the algebra. Conversely, adding even one intermediate load or couple turns a bar into a multi-force member.
- **Three-part pins and pulleys**: Draw a separate FBD for a pin joining three or more parts (or a pulley plus two bars). For hoists, count only the rope segments pulling directly on the movable load block.
- **Stability vs. determinacy**: $m + r = 2j$ does not guarantee stability when support reactions are parallel or concurrent, or when a rectangular panel lacks diagonal bracing.
- **Mixing mass and force units**: Convert mass in $\text{kg}$ to weight with $W = mg$ ($g = 9.81\text{ m/s}^2$) before adding it to forces in $\text{N}$ or $\text{kN}$.

[^1]: Hibbeler (p. 302) prints $F_{CB} = 5.65\text{ kN (C)}$ by truncating $4\sqrt{2} = 5.6569\text{ kN}$; three-significant-figure rounding gives $5.66\text{ kN (C)}$.

[^2]: Hibbeler (p. 302) prints $-2 + F_{BD} - F_{BE}/\sqrt{2} + F_{CB}/\sqrt{2} = 0$, which conflicts with the downward tension arrow in Fig. 6-20c. Matching the arrow gives $-2 - F_{BD} + F_{CB}/\sqrt{2} = 0$ and yields the stated answer $F_{BD} = 2.00\text{ kN (T)}$.
