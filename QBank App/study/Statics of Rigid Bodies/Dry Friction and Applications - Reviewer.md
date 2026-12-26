---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)"
subject: Statics of Rigid Bodies
topic: "Friction (statics)"
drill: stat-dry-friction-and-applications
board-subject: MESL
tags:
  - statics-of-rigid-bodies
  - reviewer
  - dry-friction
  - wedges
  - power-screws
  - belt-friction
  - bearings
  - rolling-resistance
---

# Dry Friction and Applications - Reviewer

> [!abstract] What this lesson asks for
> - Distinguish static, limiting static, and kinetic dry friction, plus friction angle and angle of repose.
> - Solve the three equilibrium classes: equilibrium check ($F \le \mu_s N$), impending slip at all contacts, and tipping versus slipping.
> - Analyze inclined-plane blocks, ladders against smooth or rough walls, and multi-body contact systems.
> - Set up separated free-body diagrams for lifting, lowering, and self-locking wedges.
> - Compute raising torque, lowering torque, and self-locking conditions for square-threaded screws.
> - Apply the belt-friction equation across flat belts, capstan turns, and pulley torque drives.
> - Calculate thrust torque in collar and pivot bearings, journal-bearing friction circles, and rolling resistance.

Full treatment, derivations, and every worked step: [[Dry Friction and Applications]].

## 1. Terms

- **Dry friction (Coulomb friction):** A tangential contact force between unlubricated solids that opposes actual or impending relative sliding.
- **Impending motion:** The threshold at which static friction reaches its maximum limiting value $F_s = \mu_s N$ just before sliding begins.
- **Kinetic friction ($F_k$):** The nearly constant tangential resistance during relative sliding. Typical $\mu_k$ is about 25% smaller than $\mu_s$.
- **Angle of static friction ($\phi_s$):** The angle between the resultant contact reaction $\mathbf{R}_s = \mathbf{N} + \mathbf{F}_s$ and the normal force $\mathbf{N}$ at impending slip.
- **Angle of repose:** The critical slope angle $\theta$ at which a block rests on an incline on the verge of slipping down. It equals $\phi_s$.
- **Normal-force shift ($x$):** The offset distance from the base centerline where the resultant normal force $\mathbf{N}$ acts to balance overturning moments.
- **Wedge:** An inclined-plane machine that converts a moderate driving force into large normal forces to lift or adjust heavy loads.
- **Self-locking:** A wedge or screw condition in which friction holds the load stationary with zero applied driving force.
- **Lead ($l$):** The axial advance of a screw in one full revolution ($l = p$ for single-start; $l = np$ for $n$-start threads).
- **Friction circle ($r_f$):** A circle of radius $r\sin\phi_k$ centered on a journal shaft axis. The bearing reaction stays tangent to it during rotation.
- **Coefficient of rolling resistance ($a$):** The forward offset of the resultant normal reaction ahead of the wheel axle due to surface deformation. It has units of length, not dimensionless units.

![[stat-6-01.png|420]]
*Friction force $F$ versus applied force $P$ across static and kinetic regimes, with resultant $R_s$, friction angle $\phi_s$, and normal offset $x$. Hibbeler Figs. 8-1 and 8-3.*

## 2. Formulas

### Coulomb friction, tipping, and inclines

$$F_s = \mu_s N, \qquad F_k = \mu_k N, \qquad \phi_s = \tan^{-1}\mu_s, \qquad \phi_k = \tan^{-1}\mu_k$$

$$P_{\text{slip}} = \mu_s N, \qquad P_{\text{tip}} = \frac{W(b/2)}{h}, \qquad x = \frac{Ph}{W} \le \frac{b}{2}$$

- General equilibrium before slip: $F \le \mu_s N$ (do not force equality until slip impends).
- Parallel push up an incline of angle $\theta$: $P = W(\sin\theta + \mu_s\cos\theta)$.
- Horizontal push on an incline: $P = W\tan(\theta \pm \phi_s)$ (use $+$ for impending up, $-$ for holding against slip down). Equivalently, pushing up gives $P = W\dfrac{\sin\theta + \mu_s\cos\theta}{\cos\theta - \mu_s\sin\theta}$.
- Units: $F, N, P, W$ in $\text{N}$, $\text{lbf}$, or $\text{kgf}$; $x, b, h$ in $\text{m}$, $\text{cm}$, or $\text{ft}$; $\mu_s, \mu_k$ dimensionless.

### Wedges and square-threaded screws

$$\theta = \tan^{-1}!\left(\frac{l}{2\pi r}\right), \qquad M = rW\tan(\theta + \phi_s)$$

- Wedge self-locking (two faces with equal $\phi_s$): $\theta \le 2\phi_s$. Positive pull-out force $P$ also confirms self-locking.
- Screw self-locking: $\phi_s \ge \theta$ (or $\mu_s \ge l/(2\pi r)$).
- Non-self-locking lowering torque ($\theta > \phi_s$, restraining moment): $M' = rW\tan(\theta - \phi_s)$.
- Self-locking lowering torque ($\phi_s > \theta$, reverse moment): $M'' = rW\tan(\phi_s - \theta)$.
- Double-ended turnbuckle: multiply single-screw torque by $2$. Use $\phi_k$ for steady rotation.
- Units: $l, r = d_m/2$ in $\text{m}$, $\text{mm}$, or $\text{in.}$; $W$ in $\text{N}$ or $\text{lbf}$; $M$ in $\text{N}\cdot\text{m}$ or $\text{lb}\cdot\text{in.}$

![[stat-6-02.png|420]]
*Wedge lifting block $W$ against a wall, showing separated free-body diagrams and equal-and-opposite interface forces $N_2$ and $F_2$. Hibbeler Fig. 8-12.*

![[stat-6-03.png|420]]
*Unwrapped square-thread helix over one turn ($2\pi r$ base, lead $l$) with raising and self-locking lowering force diagrams. Hibbeler Figs. 8-14 and 8-16.*

### Flat belts, V-belts, and band drives

$$T_{\text{tight}} = T_{\text{slack}},e^{\mu\beta}, \qquad \beta = 2\pi n, \qquad \tau = (T_{\text{tight}} - T_{\text{slack}})r$$

- V-belt with groove included angle $\alpha$: $T_{\text{tight}} = T_{\text{slack}},e^{\mu\beta / \sin(\alpha/2)}$.
- Flat-belt tension ratio is independent of drum radius $r$.
- Units: $T_{\text{tight}}, T_{\text{slack}}$ in $\text{N}$ or $\text{lbf}$; $\beta$ in $\text{rad}$; $n$ in turns; $\tau$ in $\text{N}\cdot\text{m}$ or $\text{lb}\cdot\text{ft}$.

>
> [!tip] Quick fact Hibbeler writes $T_2 = T_1 e^{\mu\beta}$ ($T_2$ tight), whereas Capote and Mandawe write $\ln(T_1/T_2) = \mu\beta$ ($T_1$ tight). Anchor the formula physically as $T_{\text{tight}} = T_{\text{slack}} e^{\mu\beta}$.

![[stat-6-04.png|420]]
*Flat belt over a fixed drum with wrap angle $\beta$ in radians and differential element yielding $dT/T = \mu,d\theta$. Hibbeler Fig. 8-18.*

### Collar, pivot, journal bearings, and rolling resistance

$$M_{\text{collar}} = \frac{2}{3}\mu_s P!\left(\frac{R_2^3 - R_1^3}{R_2^2 - R_1^2}\right), \qquad M_{\text{pivot}} = \frac{2}{3}\mu_s P R$$

$$r_f = r\sin\phi_k, \qquad M_{\text{journal}} = Rr\sin\phi_k \approx Rr\mu_k, \qquad P_{\text{roll}} \approx \frac{Wa}{r}$$

- Uniform-pressure collar ($R_1, R_2$ inner/outer radii) and solid pivot ($R_1 = 0, R_2 = R$); swap $\mu_k$ for steady rotation.
- Rolling resistance divides by radius $r = D/2$, with $a$ and $r$ in matching length units ($\text{mm}$ or $\text{in.}$).

![[stat-6-05.png|420]]
*Annular collar bearing under axial load $P$, journal bearing friction circle $r_f = r\sin\phi_k$, and rolling resistance offset $a$. Hibbeler Figs. 8-20, 8-23, and 8-25.*

## 3. Worked answers

**1. Tipping vs. slipping on a tall block (DAY 19 Lecture #17 / Take-Home #21)** Given: $W = 30\text{ kgf}$, $b = 25\text{ cm}$, $h = 50\text{ cm}$, $\mu_s = 0.33$, horizontal $P$ at top. $$P_{\text{slip}} = \mu_s W = (0.33)(30\text{ kgf}) = 9.90\text{ kgf}$$ $$P_{\text{tip}} = \frac{W(b/2)}{h} = \frac{(30\text{ kgf})(12.5\text{ cm})}{50\text{ cm}} = 7.50\text{ kgf}$$ $$P = \min(9.90,,7.50)\text{ kgf} = \boxed{7.50\text{ kgf}\text{ (tips first)}}$$

**2. Inclined plane, horizontal force (DAY 19 Lecture #16 and Take-Home #16)** **(a)** Given: $W = 500\text{ kgf}$, $\theta = 30^\circ$, $\mu_s = 0.30$, impending up. $$P = W\frac{\sin 30^\circ + \mu_s\cos 30^\circ}{\cos 30^\circ - \mu_s\sin 30^\circ} = (500\text{ kgf})\frac{0.5000 + (0.30)(0.8660)}{0.8660 - (0.30)(0.5000)} = \boxed{530.57\text{ kgf}}$$ **(b)** Given: $W = 600\text{ N}$, $\theta = 30^\circ$, $\phi_s = 15^\circ$, prevent slip down. $$P = W\tan(\theta - \phi_s) = (600\text{ N})\tan(30^\circ - 15^\circ) = (600\text{ N})\tan 15^\circ = \boxed{160.77\text{ N}}$$

**3. Ladder against a rough wall (DAY 19 Lecture #19 / Take-Home #54)** Given: $L = 4\text{ m}$, $W_L = 200\text{ N}$ at $2\text{ m}$, $W_m = 800\text{ N}$ at $3\text{ m}$, $30^\circ$ from vertical wall, $\mu_B = 0.20$. $$\sum M_A = 0: \quad N_B(4\cos 30^\circ\text{ m}) + 0.20N_B(4\sin 30^\circ\text{ m}) = (200\text{ N})(2\sin 30^\circ\text{ m}) + (800\text{ N})(3\sin 30^\circ\text{ m})$$ $$N_B = \frac{1400.0\text{ N}\cdot\text{m}}{3.8641\text{ m}} = 362.31\text{ N}$$ $$F_A = N_B = 362.31\text{ N}$$ $$N_A = 200\text{ N} + 800\text{ N} - (0.20)(362.31\text{ N}) = 927.54\text{ N}$$ $$\mu_A = \frac{F_A}{N_A} = \frac{362.31\text{ N}}{927.54\text{ N}} = \boxed{0.3906}$$

**4. Self-locking wedge pull-out (Hibbeler Example 8.6)** Given: $m = 500\text{ kg}$ ($W = 4905.0\text{ N}$), $L = 1\text{ m}$, $\theta = 7^\circ$, $\mu_s = 0.30$ at $B$ and $C$. $$N_B(\cos 7^\circ + 0.30\sin 7^\circ) = (4905.0\text{ N})(0.5) \implies N_B = 2383.13\text{ N}$$ $$N_C = N_B\cos 7^\circ + 0.30N_B\sin 7^\circ = 2452.50\text{ N}$$ $$P = 0.30N_C + 0.30N_B\cos 7^\circ - N_B\sin 7^\circ = \boxed{1.155\text{ kN}\text{ (self-locking)}}$$

**5. Double-screw turnbuckle torque (Hibbeler Example 8.7)** Given: $r = 5\text{ mm}$, $l = 2\text{ mm}$, $\mu_s = 0.25$, $W = 2000\text{ N}$ (two threads in series). $$\theta = \tan^{-1}!\left(\frac{2\text{ mm}}{2\pi(5\text{ mm})}\right) = 3.643^\circ, \qquad \phi_s = \tan^{-1}(0.25) = 14.036^\circ$$ $$M = 2\bigl[(5\text{ mm})(2000\text{ N})\tan(3.643^\circ + 14.036^\circ)\bigr] = \boxed{6.375\text{ N}\cdot\text{m}}$$ Since $\phi_s = 14.036^\circ > \theta = 3.643^\circ$, the turnbuckle is self-locking.

**6. Flat belt and capstan friction (DAY 19 Lecture #20; Take-Home #64)** **(a)** Given: $n = 4$ turns, $T_{\text{tight}} = 1000\text{ lbf}$, $T_{\text{slack}} = 10\text{ lbf}$. $$\beta = 4(2\pi\text{ rad}) = 25.133\text{ rad}$$ $$\mu = \frac{\ln(1000\text{ lbf}/10\text{ lbf})}{25.133\text{ rad}} = \frac{4.6052}{25.133\text{ rad}} = \boxed{0.1832}$$ **(b)** Given: $T_{\text{slack}} = 400\text{ N}$, $\mu = 0.25$, wrap angle $150^\circ$. $$\beta = 150^\circ\left(\frac{\pi\text{ rad}}{180^\circ}\right) = 2.6180\text{ rad}$$ $$T_{\text{tight}} = (400\text{ N})e^{(0.25)(2.6180)} = (400\text{ N})(1.9242) = \boxed{769.67\text{ N}}$$

**7. Collar bearing and rolling resistance (Hibbeler Prob. 8-107; DAY 19 Take-Home #65)** **(a)** Given: $R_1 = 0.150\text{ m}$, $R_2 = 0.200\text{ m}$, $P = 5000\text{ N}$, $\mu_s = 0.30$. $$M = \frac{2}{3}(0.30)(5000\text{ N})\frac{(0.200\text{ m})^3 - (0.150\text{ m})^3}{(0.200\text{ m})^2 - (0.150\text{ m})^2} = (1000\text{ N})\frac{0.004625\text{ m}^3}{0.01750\text{ m}^2} = \boxed{264.29\text{ N}\cdot\text{m}}$$ **(b)** Given: $D = 760\text{ mm}$ ($r = 380\text{ mm}$), $W = 500\text{ N}$, $a = 0.305\text{ mm}$. $$P_{\text{roll}} \approx \frac{Wa}{r} = \frac{(500\text{ N})(0.305\text{ mm})}{380\text{ mm}} = \boxed{0.4013\text{ N}}$$

## 4. Traps

- **Assuming $F = \mu_s N$ before checking equilibrium:** When external loads are given, solve $\sum F = 0$ and $\sum M = 0$ for $F$ first. Slipping occurs only if $F > \mu_s N$.
- **Reversing $F_s$ direction:** Because $F_s = \mu_s N$ relates magnitudes only, every friction arrow must oppose impending relative motion before writing equations.
- **Using $\mu_k$ to start motion from rest:** Breaking loose from rest requires overcoming $\mu_s$. Kinetic friction applies only once sliding begins.
- **Skipping the tipping check:** Slipping depends on $\mu_s$, while tipping depends on $b/(2h)$. Always compute both $P_{\text{slip}}$ and $P_{\text{tip}}$ and pick the smaller value.
- **Dropping $P\sin\theta$ on horizontal incline pushes:** A horizontal push adds to the normal force ($N = W\cos\theta + P\sin\theta$), raising the friction limit.
- **Misreading the ladder angle reference:** Problems often give $\theta$ from the vertical wall (as in DAY 19 Lecture #19), not from the floor. Swapping $\sin$ and $\cos$ in $\sum M_A = 0$ breaks the answer.
- **Forgetting wall friction reduces $N_A$:** On a rough wall ($\mu_B > 0$), upward $F_B = \mu_B N_B$ carries part of the load, so $N_A = W_{\text{total}} - F_B$.
- **Entering degrees in $e^{\mu\beta}$:** The wrap angle $\beta$ must be in radians ($\beta = 2\pi n$ or $\theta^\circ \times \pi/180^\circ$).
- **Confusing belt subscripts across textbooks:** Hibbeler uses $T_2$ tight; Capote and Mandawe use $T_1$ tight. Always place the larger tension on the tight side.
- **Dividing by diameter $D$ in rolling resistance:** $Wa/D$ gives half the true force. Always use radius $r = D/2$.
- **Multiplying `kgf` problems by $9.81$:** Several Philippine board items treat `kg` as `kgf`. Match the units of the given answer choices before multiplying by $g$.
- **Forgetting the factor of $2$:** Turnbuckles engage two screw threads in series ($M = 2rW\tan(\theta+\phi_s)$), and double-collar bearings sum both collar torques.
