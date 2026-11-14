# Statics of Rigid Bodies

Statics is the mechanics of things that do not move: forces balanced so completely that nothing accelerates. It is the first engineering mechanics course and the quiet foundation of every later one — the free-body diagram learned here is the single most transferable skill in the curriculum. The content: force systems and their resultants, moments and couples, equilibrium with its supports and reactions, friction, and the centroids and moments of inertia that feed directly into strength of materials.

The subject is the oldest exact science in engineering. Archimedes balanced the lever twenty-two centuries ago ("give me a place to stand"); Stevin composed forces on his inclined plane in 1586, effectively discovering the parallelogram law; and Varignon's theorem — the moment of a resultant equals the sum of its components' moments — completed the toolkit by 1687. Nothing since has been added but notation: statics is Newton's second law with the acceleration set to zero, applied with bookkeeping discipline.

Board items are steady and predictable: resolve forces, take moments, solve reactions, check a friction condition, locate a centroid. They appear in the mathematics-and-basics subject directly and inside every machine-design and strength problem indirectly — a course that is never not being examined.

## Force systems and equilibrium

> [!summary]
> Forces add as vectors, turn things through moments, and balance when both sums vanish. The free-body diagram converts any physical situation into exactly that arithmetic.

### Resultants and components

A force resolves along axes: $F_x = F\cos\theta$, $F_y = F\sin\theta$; a system of forces collapses to one **resultant**:

$$R = \sqrt{\left(\sum F_x\right)^2 + \left(\sum F_y\right)^2} \qquad \tan\theta_R = \frac{\sum F_y}{\sum F_x}$$

Concurrent forces need only this; non-concurrent systems also carry a net moment, and the resultant's line of action places itself where it reproduces that moment (Varignon's theorem doing the locating). Three-force members stay in equilibrium only if the three forces are concurrent or parallel — the geometric shortcut behind many "find the unknown force" items.

> [!example] Resultant of two forces
> Forces of 300 N at 30° and 500 N at 120° from the x-axis:
> $$\sum F_x = 300\cos 30^\circ + 500\cos 120^\circ = 259.8 - 250 = 9.8\ \text{N}$$
> $$\sum F_y = 300\sin 30^\circ + 500\sin 120^\circ = 150 + 433 = 583\ \text{N}$$
> $$R = \sqrt{9.8^2 + 583^2} = 583\ \text{N at } \theta = \arctan\frac{583}{9.8} \approx 89^\circ$$
> Components first, always — the parallelogram law done with a calculator instead of a drawing.

### Moments and couples

The **moment** of a force about a point is force times perpendicular distance, $M = F\,d$ — the turning effectiveness, sign by chosen rotation sense. A **couple** — two equal, opposite, non-collinear forces — produces pure moment with zero resultant force, and its moment is the same about *every* point, which is what lets couples be moved freely around a body. Any force translates to a parallel position by adding the compensating couple ($F$ at distance $d$ becomes $F$ through the new point plus couple $Fd$) — the force-couple system that reduces any loading to one force and one moment at any chosen point. The steering wheel, the tap wrench, and the torque of every shaft are couples in hardware.

### Equilibrium and supports

Equilibrium in the plane is three equations:

$$\sum F_x = 0 \qquad \sum F_y = 0 \qquad \sum M = 0$$

and the craft is the **free-body diagram**: isolate the body, replace every contact and support with its reaction — roller (one force, normal), pin (two components), fixed support (two components and a moment), cable (tension along itself, only pulling), smooth surface (normal only). Three unknowns solve; more means static indeterminacy and a ticket to strength of materials. Technique the exam rewards: take moments about a point through which unwanted unknowns pass, and they vanish from the equation — one line to any single reaction.

> [!example] Beam reactions by moments
> A 6 m simple beam carries 10 kN at 2 m from the left support A.
> $$\sum M_A = 0: \quad R_B(6) - 10(2) = 0 \Rightarrow R_B = 3.33\ \text{kN} \qquad R_A = 10 - 3.33 = 6.67\ \text{kN}$$
> The load splits inversely as the distances — the lever rule — and the moment equation about A never saw $R_A$ at all.

Trusses extend the same equations member by member: the **method of joints** (two equations per pin, members as two-force axial links) and the **method of sections** (cut three members, one moment equation isolates each) — with zero-force members spotted by inspection at unloaded two-member joints.

## Friction

> [!summary]
> Friction resists impending motion up to a ceiling proportional to the normal force. The inequality — not the equality — is the concept; the wedge and the belt are its classic applications.

Dry (Coulomb) friction supplies whatever force equilibrium demands, **up to** the limit:

$$F \leq \mu_s N$$

with sliding governed by the smaller kinetic coefficient thereafter. The block on the incline organizes every case: it rests while $\tan\theta \leq \mu_s$, and the **angle of friction** $\phi = \arctan\mu_s$ names the tipping point — the total reaction leans at most $\phi$ from the normal, a geometric restatement the exam uses. Standard problems: the ladder against the wall (friction at floor, moments about the base), the block pushed versus pulled (a downward push component raises $N$ and the friction bill with it), **wedges** (two free bodies sharing a reaction, self-locking when the wedge angle stays inside the friction angles), the square-thread screw (a wedge wrapped around a cylinder — the machine-design jack revisited), and **belt friction**, where tension grows exponentially around a rough drum:

$$\frac{T_1}{T_2} = e^{\mu\beta}$$

— the capstan equation, letting a sailor hold a ship with two turns of rope, and the same law the belt-drive chapter runs on.

> [!example] Will the crate slide?
> A 50 kg crate rests on a floor with $\mu_s = 0.35$; a worker pushes horizontally with 150 N.
> $$N = 50 \times 9.81 = 490.5\ \text{N} \qquad F_{max} = 0.35 \times 490.5 = 171.7\ \text{N}$$
> The 150 N push is below the ceiling, so the crate holds still and friction supplies exactly 150 N — not 171.7. Reporting the maximum instead of the demanded value is the inequality misread as an equality, and the distractor list is built on it.

> [!warning] Friction does not know the area
> Coulomb's law carries no contact-area term: a brick slides at the same angle on any face. Questions that dangle "wider base" or "more contact area" as the reason for more friction are testing whether the model — friction proportional to normal force alone — is actually believed.

## Centroids and moments of inertia

> [!summary]
> The centroid is where area balances; the moment of inertia is how far the area sits from an axis, squared. Both are bookkeeping for composite shapes, and both are consumed whole by beam theory.

The **centroid** of a composite area is the area-weighted average of part centroids:

$$\bar{x} = \frac{\sum A_i \bar{x}_i}{\sum A_i} \qquad \bar{y} = \frac{\sum A_i \bar{y}_i}{\sum A_i}$$

with holes entering as negative areas — the L-section, T-section, and plate-with-hole problems all reduce to a two-line table. Symmetry places the centroid on every axis of symmetry, which answers half the questions by inspection. Lines and volumes centroid the same way with length and volume weights, and Pappus's theorems turn centroid distances into surface areas and volumes of revolution — the elegant shortcut for the torus and the hemisphere that surfaces on the board every few years.

The **area moment of inertia** measures spread about an axis: $I = \int y^2\,dA$, with the base results $I = \dfrac{bh^3}{12}$ (rectangle, centroidal), $\dfrac{\pi d^4}{64}$ (circle), and composites assembled by the **parallel-axis theorem**:

$$I = \bar{I} + A\,d^2$$

— every part's own centroidal $I$ plus its area times the transfer distance squared. The **radius of gyration** $r = \sqrt{I/A}$ repackages the same information for column slenderness. The $h^3$ and the $Ad^2$ term together explain the I-beam one more time: depth is cubic, distance is squared, and material far from the axis does the work — the sentence this course hands to strength of materials as its parting gift.

## Further study

Books, in the order a reviewer would reach for them:

- **Singer, *Engineering Mechanics: Statics and Dynamics*** — the Philippine classroom standard; board items speak its dialect.
- **Hibbeler, *Engineering Mechanics: Statics*** — the modern standard with the cleanest free-body pedagogy.
- **Beer and Johnston, *Vector Mechanics for Engineers*** — the rigorous alternative.
- **MATHalino engineering mechanics modules** — Singer-style solved problems, free.

Video, for topics that resist reading:

- **The Efficient Engineer** — free-body diagrams, trusses, and moments of inertia in tight essays.
- **Michel van Biezen** — exhaustive statics playlists, one worked problem per clip.
- **structurefree** — trusses and centroids at exam pace.
- **NPTEL Engineering Mechanics** — full derivations where wanted.

*Curriculum source: CHED Memorandum Order No. 97, s. 2017 — BSME program.*
