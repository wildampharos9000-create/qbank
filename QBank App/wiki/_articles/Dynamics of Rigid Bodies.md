# Dynamics of Rigid Bodies

Dynamics is statics with the acceleration restored to the ledger: forces now cause motion, and the course tracks both sides of that causation. Its two halves are **kinematics** — describing motion without asking why (position, velocity, acceleration, trajectories) — and **kinetics** — connecting motion to its causes through Newton's second law and its two great repackagings, work-energy and impulse-momentum, with rotation extending everything from particles to rigid bodies.

The subject is Galileo's and Newton's. Galileo timed balls down inclines and found free fall's constant acceleration (1638); Newton's *Principia* (1687) delivered the three laws that made motion computable; and the energy and momentum theorems, formalized through the eighteenth century, turned hard force-and-acceleration problems into easy before-and-after bookkeeping. The engineering payoff is constant: every flywheel, vehicle, projectile, and impact problem in the profession is one of this course's three methods wearing hardware, chosen by the same selection rule.

Board questions favor the methods over the calculus: constant-acceleration kinematics, projectile arithmetic, second-law setups, and the energy and momentum shortcuts — each a formula family with a selection rule, and choosing the right method is most of the speed.

## Kinematics of particles

> [!summary]
> Kinematics is pure description. Constant acceleration gives three formulas; projectiles are two independent constant-acceleration problems sharing a clock.

### Rectilinear motion and free fall

Under constant acceleration the three kinematic equations close every straight-line problem:

$$v = v_0 + at \qquad s = v_0 t + \tfrac{1}{2}at^2 \qquad v^2 = v_0^2 + 2as$$

— pick the one that omits the quantity not asked about. Free fall is the constant-acceleration case with $a = g = 9.81\ \text{m/s}^2$ downward, air neglected: rise time equals fall time, impact speed equals launch speed, and maximum height $h = \dfrac{v_0^2}{2g}$. Variable acceleration returns to the definitions ($v = ds/dt$, $a = dv/dt$, and the chain-rule form $a = v\,dv/ds$) — differential calculus collecting its dividend.

> [!example] Meeting problems
> A stone is dropped down a 60 m shaft; a second is thrown down at 12 m/s one second later. When does the second catch the first?
> Positions from each release: $s_1 = 4.905t^2$ and $s_2 = 12(t-1) + 4.905(t-1)^2$. Setting $s_1 = s_2$:
> $$4.905t^2 = 12t - 12 + 4.905t^2 - 9.81t + 4.905 \Rightarrow 0 = 2.19t - 7.095 \Rightarrow t = 3.24\ \text{s}$$
> Separate clocks reconciled to one origin — the entire craft of two-body kinematics is in the time bookkeeping.

> [!tip] Choosing the method
> Three questions route every kinetics problem: asked about *acceleration or force at an instant* — Newton's law; about *speed after a distance* — work-energy; about *speed after a time, or a collision* — impulse-momentum. The wrong method still works but costs triple the algebra; the exam's time limit is really a method-selection test.

### Projectile motion

Split the motion: horizontal at constant velocity ($x = v_0\cos\theta\,t$), vertical in free fall ($y = v_0\sin\theta\,t - \tfrac{1}{2}gt^2$). The standard results on level ground:

$$R = \frac{v_0^2\sin 2\theta}{g} \qquad h_{max} = \frac{v_0^2\sin^2\theta}{2g} \qquad t_{flight} = \frac{2v_0\sin\theta}{g}$$

Range peaks at 45°, and complementary angles share a range — the pair of facts the multiple choices orbit. Off-level targets — the cliff launch, the wall in the way — go back to the component equations rather than the canned formulas, solving the vertical equation for time and feeding it to the horizontal; curvilinear motion in general adds the normal-tangential picture, with centripetal acceleration $a_n = \dfrac{v^2}{r}$ pointing at the center — the term that connects to rotation below.

## Kinetics, work-energy and momentum

> [!summary]
> Three tools open every kinetics problem: Newton's law when acceleration is wanted, work-energy when speeds and distances are, impulse-momentum when forces act over time or bodies collide. The selection rule is the syllabus.

### Newton's laws and force

$$\sum F = ma$$

applied on a free-body diagram exactly as statics taught, with $ma$ as the honest right-hand side. The standard casts: blocks and pulleys (one acceleration shared along an inextensible cord), the inclined plane with friction ($ma = mg\sin\theta - \mu mg\cos\theta$), elevator apparent weight ($N = m(g \pm a)$ — heavier accelerating up), and curves: unbanked turns held by friction ($\mu g \geq v^2/r$), banked turns designed frictionless at $\tan\theta = \dfrac{v^2}{gr}$ — the highway formula. D'Alembert's device — adding the inertia force $ma$ reversed and treating the problem as statics — is the same equation rearranged, and the exam accepts either dialect.

### Work, energy and power

Work is force through displacement along it, $W = Fs\cos\theta$; energy is stored capacity, kinetic $\tfrac{1}{2}mv^2$ and potential $mgh$ (elastic $\tfrac{1}{2}kx^2$ when springs join). The **work-energy theorem** — net work equals kinetic-energy change — and its conservation form when only gravity and springs act:

$$\tfrac{1}{2}mv_1^2 + mgh_1 = \tfrac{1}{2}mv_2^2 + mgh_2 + W_{friction}$$

skip the acceleration entirely: speeds from heights in one line, friction entering as an energy toll. **Power** is work's rate, $P = \dfrac{W}{t} = Fv$ — the towing, hoisting, and vehicle-on-grade computation, with efficiency dividing as always.

> [!example] Speed at the bottom, with friction
> A 20 kg crate slides from rest down a 5 m ramp inclined 30°, $\mu_k = 0.2$.
> Drop $h = 5\sin 30^\circ = 2.5$ m; friction work $= 0.2 \times 20 \times 9.81 \times \cos 30^\circ \times 5 = 169.9$ J.
> $$\tfrac{1}{2}(20)v^2 = 20(9.81)(2.5) - 169.9 = 490.5 - 169.9 = 320.6 \Rightarrow v = 5.66\ \text{m/s}$$
> No acceleration, no time — energy accounting straight to the answer, which is why the method is chosen whenever the question links speed to distance.

### Impulse and momentum

When force acts over time, its **impulse** changes momentum: $F\,t = m\,\Delta v$ — the hammer-blow and jet-force computation. With no external impulse, momentum conserves through any collision:

$$m_1v_1 + m_2v_2 = m_1v_1' + m_2v_2'$$

The **coefficient of restitution** $e = \dfrac{v_2' - v_1'}{v_1 - v_2}$ grades the bounce: $e = 1$ elastic (energy kept), $e = 0$ perfectly plastic (bodies couple, maximum energy loss). Momentum survives every collision; kinetic energy survives only the elastic one — the conceptual pair the exam tests directly, alongside the dropped-ball rebound ($h' = e^2h$), where the restitution coefficient is measured from two heights and a ruler — the cheapest materials test in physics.

> [!example] An impulsive stop
> A 1,200 kg car at 20 m/s hits a barrier and stops in 0.15 s. Average force:
> $$F = \frac{m\,\Delta v}{t} = \frac{1200 \times 20}{0.15} = 160{,}000\ \text{N} = 160\ \text{kN}$$
> Thirteen times the car's weight — the arithmetic behind crumple zones, which exist to stretch the 0.15 into something survivable. Impulse problems are momentum problems with the clock showing.

> [!warning] Momentum is a vector
> Collision components conserve separately: a two-dimensional impact needs the x- and y-momentum equations both, and adding speeds without direction is the standard wrong path. Energy, a scalar, needs no components — one more reason the two conservation laws must never be blurred into each other.

## Rotation and rigid-body dynamics

> [!summary]
> Rotation is translation's mirror: angle for distance, torque for force, moment of inertia for mass. Every linear formula has a rotational twin, and the flywheel runs on the pair.

The dictionary: $\theta, \omega, \alpha$ mirror $s, v, a$ with the same three constant-acceleration equations; the coupling to translation is $v = r\omega$, $a_t = r\alpha$, $a_n = r\omega^2$ (rpm converting through $\omega = \dfrac{2\pi N}{60}$). Kinetics mirrors too:

$$\sum T = I\alpha \qquad KE = \tfrac{1}{2}I\omega^2 \qquad T\,t = I\,\Delta\omega$$

with the **mass moment of inertia** $I = \int r^2\,dm$ playing mass: $\tfrac{1}{2}mr^2$ for a solid disk or cylinder, $mr^2$ for a hoop or rim, $\tfrac{2}{5}mr^2$ for a solid sphere, $\tfrac{1}{12}mL^2$ for a rod about its center — plus the parallel-axis transfer $I = \bar{I} + md^2$, the mass twin of the area theorem from statics. Rolling without slipping splits kinetic energy into $\tfrac{1}{2}mv^2 + \tfrac{1}{2}I\omega^2$, which is why a hoop loses the downhill race to a sphere: more of its energy budget rides in rotation. Angular momentum $I\omega$ conserves without external torque — the skater pulling in her arms trades $I$ for $\omega$ at constant product, spinning faster by shrinking — and the flywheel-and-governor arithmetic of power-plant practice is rotational kinetics applied at industrial scale.

## Further study

Books, in the order a reviewer would reach for them:

- **Singer, *Engineering Mechanics*** — the local standard; the dynamics half speaks the board's dialect.
- **Hibbeler, *Engineering Mechanics: Dynamics*** — the modern classroom standard.
- **Beer and Johnston, *Vector Mechanics: Dynamics*** — the rigorous companion.
- **Schaum's *Engineering Mechanics*** — solved problems for method drill.

Video, for topics that resist reading:

- **Michel van Biezen** — the deepest worked-problem library in kinematics and kinetics.
- **The Efficient Engineer** — moments of inertia and rigid-body motion visualized.
- **Flipping Physics** — projectile and energy problems taught with unusual care.
- **NPTEL Engineering Dynamics** — full course for derivations.

*Curriculum source: CHED Memorandum Order No. 97, s. 2017 — BSME program.*
