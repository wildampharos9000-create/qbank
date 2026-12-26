---
type: drill-set
generated: drill_to_md
drill: dyn-kinetics-work-energy-and-momentum
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Dynamics of Rigid Bodies
semester: 3rd Year - 1st Semester
topic: "Kinetics, work-energy & momentum"
companion: "[[Kinetics, work-energy & momentum - Reviewer]]"
tags:
  - drill
---
# Kinetics, work-energy & momentum - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Kinetics, work-energy & momentum - Reviewer]].

## Formulas from memory

> [!question]- KWMF1. Newton's Second Law in rectangular coordinates, D'Alembert's Reversed Effective Force (REF), and system mass-center motion
> $$\sum F_x = m a_x, \qquad \sum F_y = m a_y, \qquad \sum F_z = m a_z, \qquad F_{\text{REF}} = ma = \frac{W}{g}a, \qquad \sum \mathbf{F}_{\text{ext}} = m_{\text{tot}} \mathbf{a}_G$$ with $g = 9.81\ \text{m/s}^2$ (SI) or $32.2\ \text{ft/s}^2$ (English), and $\mathbf{F}_{\text{REF}}$ directed opposite to $\mathbf{a}$.

> [!question]- KWMF2. Normal-tangential ($n$-$t$-$b$) equations of motion and vertical circular loop top/bottom tensions and minimum crest speed
> $$\sum F_t = m\dot{v}, \qquad \sum F_n = \frac{mv^2}{\rho}, \qquad \sum F_b = 0$$ Vertical loop of radius $R$: $$T_{\text{top}} = \frac{mv^2}{R} - W, \qquad T_{\text{bot}} = \frac{mv^2}{R} + W, \qquad v_{\min} = \sqrt{gR}$$

> [!question]- KWMF3. Three governing formulas for flat, ideally banked, and rough banked highway curves at impending outward skid
> Flat curve: $$\mu = \frac{v^2}{gR}$$ Ideal bank (zero side friction): $$\tan\theta = \frac{v^2}{gR}$$ Rough bank (maximum speed): $$\tan(\theta + \phi) = \frac{v^2}{gR}, \qquad \phi = \arctan\mu$$

> [!question]- KWMF4. Cylindrical ($r$-$\theta$-$z$) equations of motion and normal angle $\psi$ for a polar guide curve $r = f(\theta)$
> $$\sum F_r = m(\ddot{r} - r\dot{\theta}^2), \qquad \sum F_\theta = m(r\ddot{\theta} + 2\dot{r}\dot{\theta}), \qquad \sum F_z = m\ddot{z}, \qquad \tan\psi = \frac{r}{dr/d\theta}$$ with $\dot{\theta}$ in $\text{rad/s}$ and $2\dot{r}\dot{\theta}$ as the Coriolis acceleration.

> [!question]- KWMF5. Principle of Work and Energy and closed-form work expressions for constant force, weight, linear spring, and kinetic friction
> $$T_1 + \sum U_{1\to 2} = T_2, \qquad T = \frac{1}{2}mv^2 = \frac{Wv^2}{2g}$$ Constant force: $U = F_c s\cos\theta$; weight: $U_W = -mg\Delta y$; spring: $U_s = -\frac{1}{2}k(s_2^2 - s_1^2)$; dry friction: $U_f = -\mu_k N s$ ($1\ \text{ft}\cdot\text{lb}_f = 1.35582\ \text{J}$).

> [!question]- KWMF6. Rotational kinetic energy, mass moment of inertia, radius of gyration, and parallel-axis theorem
> $$T_{\text{rot}} = \frac{1}{2}I\omega^2, \qquad I = \int r^2\,dm = mk^2, \qquad k = \sqrt{\frac{I}{m}}, \qquad I = I_G + md^2$$ with $\omega = 2\pi N_{\text{rpm}}/60\ \text{rad/s}$ and $I$ in $\text{kg}\cdot\text{m}^2$.

> [!question]- KWMF7. Centroidal mass moments of inertia $I_G$ for a thin ring, solid disk, hollow cylinder, solid sphere, and slender rod (center and end)
> Thin ring: $mR^2$; solid disk/cylinder: $\frac{1}{2}mR^2$; hollow cylinder: $\frac{1}{2}m(R^2 + r^2)$; solid sphere: $\frac{2}{5}mR^2$; thin hollow sphere: $\frac{2}{3}mR^2$; slender rod: $\frac{1}{12}mL^2$ (center) and $\frac{1}{3}mL^2$ (end).

> [!question]- KWMF8. Translational, shaft, hydraulic, and fuel power formulas, mechanical efficiency, and board hp/kWh conversions
> $$P = Fv\cos\theta = \tau\omega = 2\pi\tau N_{\text{rps}}, \qquad P_w = \gamma Q H, \qquad P_f = \dot{m}_f Q_H, \qquad \eta = \frac{P_{\text{out}}}{P_{\text{in}}}$$ Conversions: $1\ \text{hp} = 550\ \text{ft}\cdot\text{lb}_f/\text{s} = 0.746\ \text{kW}$; $1\ \text{kWh} = 3{,}600\ \text{kJ}$.

> [!question]- KWMF9. Conservative force gradient relation, potential energy functions $V_g$ and $V_e$, and general mechanical energy balance
> $$\mathbf{F} = -\nabla V, \qquad U_{1\to 2}^{\text{cons}} = V_1 - V_2, \qquad V_g = mgy, \qquad V_e = \frac{1}{2}ks^2$$ General balance: $$T_1 + V_{g1} + V_{e1} + U_{1\to 2}^{\text{nc}} = T_2 + V_{g2} + V_{e2}$$

> [!question]- KWMF10. Principle of Linear Impulse and Momentum, momentum conservation, and coefficient of restitution $e$ (including drop-rebound form)
> $$m\mathbf{v}_1 + \sum \int_{t_1}^{t_2} \mathbf{F}\,dt = m\mathbf{v}_2, \qquad \sum m_i \mathbf{v}_{i1} = \sum m_i \mathbf{v}_{i2}$$ Restitution ($0 \le e \le 1$): $$e = \frac{(v_{B2})_n - (v_{A2})_n}{(v_{A1})_n - (v_{B1})_n}, \qquad e = \sqrt{\frac{h_2}{h_1}}$$

> [!question]- KWMF11. Four scalar equations for 2D oblique central impact of two smooth bodies along the $n$ and $t$ axes
> Plane of contact ($t$): $$(v_{A2})_t = (v_{A1})_t, \qquad (v_{B2})_t = (v_{B1})_t$$ Line of impact ($n$): $$m_A(v_{A1})_n + m_B(v_{B1})_n = m_A(v_{A2})_n + m_B(v_{B2})_n, \qquad (v_{B2})_n - (v_{A2})_n = e\big[(v_{A1})_n - (v_{B1})_n\big]$$

> [!question]- KWMF12. Steady fluid-jet force on a vane, angular momentum $\mathbf{H}_O$, moment-angular momentum law, and central-force conservation
> Fluid jet: $$\mathbf{F}_{\text{on vane}} = \dot{m}(\mathbf{v}_{\text{in}} - \mathbf{v}_{\text{out}}), \quad \dot{m}_{\text{rel}} = \rho A(v_j - u)$$ Angular momentum: $$\mathbf{H}_O = \mathbf{r} \times m\mathbf{v}, \qquad \sum \mathbf{M}_O = \dot{\mathbf{H}}_O, \qquad r_1 v_1 \sin\phi_1 = r_2 v_2 \sin\phi_2$$


## Problems with fresh numbers

### KWMP1

An elevator weighing 2500 lb moves vertically upward with an acceleration of 4.0 $\text{ft/s}^2$. A passenger standing inside weighs 220 lb. Use $g = 32.2\ \text{ft/s}^2$.

> [!question]- Part 1. Compute the supporting cable tension $T$ in lb.
> **Hint**
>
> Include both the elevator and passenger in $W_{\text{tot}}$ and add the downward $F_{\text{REF}} = (W_{\text{tot}}/g)a$.
>
> **Work**
>
> $W_{\text{tot}} = 2500 + 220 = 2720\ \text{lb}$; $F_{\text{REF}} = (2720/32.2)(4.0) = 337.89\ \text{lb}$; $T = 2720 + 337.89 = 3,057.9\ \text{lb}$.
>
> **Answer:** $T = 3,057.9$ lb

> [!question]- Part 2. Find the apparent weight $N_{\text{man}}$ of the passenger on the elevator floor in lb.
> **Hint**
>
> $N_{\text{man}} = W_{\text{man}}(1 + a/g)$
>
> **Work**
>
> $N_{\text{man}} = (220)(1 + 4.0/32.2) = 247.3\ \text{lb}$.
>
> **Answer:** $N_man = 247.3$ lb

### KWMP2

Block $A$ ($m_A = 16$ kg) rests on a rough horizontal table ($\mu_k = 0.20$) and carries a light movable pulley on its right face. A single inextensible cord is anchored to the right wall, wraps around the movable pulley on $A$, passes over a smooth fixed corner pulley, and supports hanging block $B$ ($m_B = 13$ kg). The system is released from rest ($g = 9.81\ \text{m/s}^2$).

> [!question]- Part 1. Determine the accelerations $a_A$ and $a_B$ in $\text{m/s}^2$.
> **Hint**
>
> Cord length $2(d - x_A) + y_B = L$ gives $a_B = 2a_A$, and $2T - \mu_k m_A g = m_A a_A$ with $m_B g - T = m_B a_B$.
>
> **Work**
>
> $a_A = \frac{(2(13) - 0.20(16))(9.81)}{16 + 4(13)} = 3.29\ \text{m/s}^2$; $a_B = 2 a_A = 6.58\ \text{m/s}^2$.
>
> **Answer:** $a_A = 3.289$ m/s^2; $a_B = 6.578$ m/s^2

> [!question]- Part 2. Find the cord tension $T$ in N.
> **Hint**
>
> $T = m_B(g - a_B)$
>
> **Work**
>
> $T = (13)(9.81 - 6.58) = 42.0\ \text{N}$.
>
> **Answer:** $T = 42.01$ N

### KWMP3

A concrete highway curve of radius $R = 400$ ft is banked to a lateral slope of $\tan\theta = 0.16$. A vehicle travels around the curve at 65 mph ($g = 32.2\ \text{ft/s}^2$).

> [!question]- Part 1. Find the banking angle $\theta$ in degrees.
> **Hint**
>
> $\theta = \arctan(\tan\theta)$
>
> **Work**
>
> $\theta = \arctan(0.16) = 9.09^\circ$.
>
> **Answer:** $theta = 9.090$ deg

> [!question]- Part 2. Determine the limiting coefficient of friction $\mu$ at which outward skidding impends.
> **Hint**
>
> Convert mph to ft/s, solve $\tan(\theta + \phi) = v^2/(gR)$, then $\mu = \tan\phi$.
>
> **Work**
>
> $v = 65(88/60) = 95.33\ \text{ft/s}$; $\tan(\theta+\phi) = (95.33)^2/(32.2\times400) = 0.7056 \implies \theta+\phi = 35.21^\circ$; $\phi = 35.21^\circ - 9.09^\circ = 26.12^\circ$; $\mu = \tan(26.12^\circ) = 0.490$.
>
> **Answer:** $mu = 0.4903$

### KWMP4

A 1.0 kg collar slides along a smooth horizontal slotted arm rotating counterclockwise at constant angular velocity $\dot{\theta} = 5.0$ rad/s. A light cord through pivot $O$ controls the collar at constant radial velocity $\dot{r} = -0.30$ m/s (negative means inward). Consider the instant $r = 0.65$ m.

> [!question]- Part 1. Find the inward cord tension $T_{\text{cord}}$ in N.
> **Hint**
>
> With $\ddot{r} = 0$, $-T_{\text{cord}} = m(-r\dot{\theta}^2)$.
>
> **Work**
>
> $a_r = -(0.65)(5.0)^2 = -16.25\ \text{m/s}^2$; $T_{\text{cord}} = (1.0)(0.65)(5.0)^2 = 16.25\ \text{N}$.
>
> **Answer:** $T_cord = 16.25$ N

> [!question]- Part 2. Find the signed transverse normal force $N_{\text{arm}}$ exerted by the slot wall on the collar (positive along $+\mathbf{u}_\theta$ CCW) in N.
> **Hint**
>
> With $\ddot{\theta} = 0$, $N_{\text{arm}} = m(2\dot{r}\dot{\theta})$.
>
> **Work**
>
> $a_\theta = 2(-0.30)(5.0) = -3.00\ \text{m/s}^2$; $N_{\text{arm}} = (1.0)(-3.00) = -3.00\ \text{N}$.
>
> **Answer:** $N_arm = -3.000$ N

### KWMP5

A winch lifts a mass of 1600 kg vertically through a height of 40 m at constant speed in 25 s. The mechanical efficiency of the winch is 75% ($g = 9.81\ \text{m/s}^2$).

> [!question]- Part 1. Calculate the useful output power $P_{\text{out}}$ and the electrical input power $P_{\text{in}}$ in kW.
> **Hint**
>
> $P_{\text{out}} = mgh/(1000t)$ and $P_{\text{in}} = P_{\text{out}}/\eta$.
>
> **Work**
>
> $U_{\text{out}} = (1600)(9.81)(40)/1000 = 627.84\ \text{kJ}$; $P_{\text{out}} = 627.84/25 = 25.11\ \text{kW}$; $P_{\text{in}} = 25.11/0.75 = 33.48\ \text{kW}$.
>
> **Answer:** $P_out = 25.11$ kW; $P_in = 33.48$ kW

> [!question]- Part 2. Find the total electrical energy consumed $E_{\text{in}}$ in kWh.
> **Hint**
>
> $E_{\text{in}} = (U_{\text{out}}/\eta)/3600$
>
> **Work**
>
> $E_{\text{in}} = (627.84/0.75)/3600 = 0.2325\ \text{kWh}$.
>
> **Answer:** $E_in = 0.2325$ kWh

### KWMP6

A 4.0 kg collar is pressed against a horizontal spring ($k = 1100$ N/m) by $\delta = 0.40$ m and released from rest on a smooth track entering a vertical circular loop of radius $R = 0.80$ m ($g = 9.81\ \text{m/s}^2$).

> [!question]- Part 1. Determine the speed of the collar $v_{\text{top}}$ at the top of the loop in m/s.
> **Hint**
>
> Set $y = 0$ at the bottom so $\frac{1}{2}k\delta^2 = \frac{1}{2}mv_{\text{top}}^2 + mg(2R)$.
>
> **Work**
>
> $V_{e1} = 0.5(1100)(0.40)^2 = 88.00\ \text{J}$; $V_{g2} = (4.0)(9.81)(2\times0.80) = 62.78\ \text{J}$; $T_2 = 25.22\ \text{J}$; $v_{\text{top}} = \sqrt{2(25.22)/4.0} = 3.55\ \text{m/s}$.
>
> **Answer:** $v_top = 3.551$ m/s

> [!question]- Part 2. Find the downward normal force $N_{\text{top}}$ exerted by the track on the collar at the crest in N.
> **Hint**
>
> $N_{\text{top}} + mg = mv_{\text{top}}^2/R$
>
> **Work**
>
> $N_{\text{top}} = (4.0)(3.55)^2/(0.80) - (4.0)(9.81) = 23.8\ \text{N}$.
>
> **Answer:** $N_top = 23.80$ N

### KWMP7

Two smooth disks undergo 2D oblique central impact on a frictionless plane. Disk $A$ ($m_A = 3.0$ kg) approaches at $v_{A1} = 4.0$ m/s directed $40^\circ$ above the $+n$ line of impact. Disk $B$ ($m_B = 1.5$ kg) approaches at $v_{B1} = 4.5$ m/s directed $120^\circ$ from the $+n$ axis. The coefficient of restitution is $e = 0.75$.

> [!question]- Part 1. Find the signed post-impact normal velocity components $(v_{A2})_n$ and $(v_{B2})_n$ along $+n$ in m/s.
> **Hint**
>
> Solve $m_A(v_{A2})_n + m_B(v_{B2})_n = m_A(v_{A1})_n + m_B(v_{B1})_n$ with $(v_{B2})_n - (v_{A2})_n = e[(v_{A1})_n - (v_{B1})_n]$.
>
> **Work**
>
> $(v_{A1})_n = 3.064$, $(v_{B1})_n = -2.250$; $m_A(v_{A1})_n + m_B(v_{B1})_n = 5.818$; $(v_{B2})_n - (v_{A2})_n = 3.986$; giving $(v_{A2})_n = -0.04\ \text{m/s}$ and $(v_{B2})_n = 3.95\ \text{m/s}$.
>
> **Answer:** $(v_A2)_n = -0.03576$ m/s; $(v_B2)_n = 3.950$ m/s

> [!question]- Part 2. Find the post-impact speed $v_{A2}$ in m/s and the percentage of total kinetic energy lost.
> **Hint**
>
> Tangential speeds stay unchanged: $v_{A2} = \sqrt{(v_{A2})_n^2 + (v_{A1})_t^2}$, then $\text{Loss} = 100(T_1 - T_2)/T_1$.
>
> **Work**
>
> $(v_{A2})_t = 2.571\ \text{m/s} \implies v_{A2} = 2.57\ \text{m/s}$; $T_1 = 39.19\ \text{J}$, $T_2 = 33.01\ \text{J}$, loss $= 15.8\%$.
>
> **Answer:** $v_A2 = 2.571$ m/s; $KE loss = 15.76$ %

### KWMP8

A 2.0 kg puck orbits on a smooth horizontal table at radius $r_1 = 1.20$ m and speed $v_1 = 3.5$ m/s, tethered by a cord passing through a smooth center hole $O$. The cord is pulled slowly downward until the puck orbits at radius $r_2 = 0.72$ m.

> [!question]- Part 1. Find the new orbital speed $v_2$ in m/s and the new cord tension $T_2$ in N.
> **Hint**
>
> Central force conserves $H_O = mrv$, so $v_2 = v_1(r_1/r_2)$ and $T_2 = mv_2^2/r_2$.
>
> **Work**
>
> $v_2 = (3.5)(1.20/0.72) = 5.83\ \text{m/s}$; $T_2 = (2.0)(5.83)^2/(0.72) = 94.5\ \text{N}$.
>
> **Answer:** $v_2 = 5.833$ m/s; $T_2 = 94.52$ N

> [!question]- Part 2. Compute the mechanical work $U_{\text{pull}}$ done by the pulling force in J.
> **Hint**
>
> $U_{\text{pull}} = \frac{1}{2}m(v_2^2 - v_1^2)$
>
> **Work**
>
> $U_{\text{pull}} = 0.5(2.0)[(5.83)^2 - (3.5)^2] = 21.78\ \text{J}$.
>
> **Answer:** $U_pull = 21.78$ J


## Terms

> [!question]- KWMT1. Kinetics
> The branch of dynamics that relates unbalanced external forces acting on a body to the resulting change in its motion (acceleration, velocity, or momentum) via $\sum \mathbf{F} = m\mathbf{a}$.

> [!question]- KWMT2. Reversed effective force (REF)
> The fictitious inertia vector $\mathbf{F}_{\text{REF}} = -m\mathbf{a} = -(W/g)\mathbf{a}$ placed opposite to a body's acceleration so D'Alembert's dynamic equilibrium takes the static form $\sum \mathbf{F} + \mathbf{F}_{\text{REF}} = \mathbf{0}$.

> [!question]- KWMT3. Centripetal force vs. centrifugal force
> Centripetal force is the real inward net force ($\sum F_n = mv^2/\rho$) pulling a body onto a curved path. Centrifugal force ($F_c = mv^2/\rho = mr\omega^2$) is its radially outward D'Alembert reversed effective force.

> [!question]- KWMT4. Engineering dynamics symbols $U_{1\to 2}$, $T$, and $W$
> Engineering dynamics reserves $W$ for weight ($mg$), so it uses $U_{1\to 2} = \int \mathbf{F}\cdot d\mathbf{r}$ for work and $T = \frac{1}{2}mv^2$ for kinetic energy.

> [!question]- KWMT5. Mass moment of inertia ($I$) and radius of gyration ($k$)
> Mass moment of inertia $I = \int r^2\,dm$ measures rotational resistance about an axis ($\text{kg}\cdot\text{m}^2$); radius of gyration $k = \sqrt{I/m}$ is the radial distance where all mass could be concentrated with the same $I$.

> [!question]- KWMT6. Mechanical efficiency ($\eta$)
> The dimensionless ratio of useful output power (or work) to total input power (or work), $\eta = P_{\text{out}}/P_{\text{in}} = U_{\text{out}}/U_{\text{in}} \le 1$, so input power is always $P_{\text{in}} = P_{\text{out}}/\eta$.

> [!question]- KWMT7. Conservative force and potential energy ($V$)
> A conservative force does path-independent work depending only on endpoints ($\mathbf{F} = -\nabla V$, $U_{1\to 2}^{\text{cons}} = V_1 - V_2$), such as gravity ($V_g = mgy$) and ideal linear springs ($V_e = \frac{1}{2}ks^2$).

> [!question]- KWMT8. Coefficient of restitution ($e$) and its three impact regimes
> The ratio of relative separation speed to relative approach speed along the line of impact ($0 \le e \le 1$): $e = 1$ is perfectly elastic (KE conserved), $0 < e < 1$ is inelastic (partial KE loss), and $e = 0$ is perfectly plastic (bodies stick together).

> [!question]- KWMT9. Line of impact ($n$-axis) vs. plane of contact ($t$-axis)
> The line of impact ($n$) connects the mass centers at contact and carries all impulsive normal forces; the plane of contact ($t$) is tangent to both surfaces and carries zero impulsive force for smooth bodies.

> [!question]- KWMT10. Central force and angular momentum ($\mathbf{H}_O$)
> A central force always passes through a fixed center $O$, producing zero moment ($\sum \mathbf{M}_O = \mathbf{0}$) and strictly conserving angular momentum $\mathbf{H}_O = \mathbf{r} \times m\mathbf{v}$.


## Theory check

> [!question]- KWMC1. A truck moving forward slams on its brakes and decelerates uniformly. Which way does $\mathbf{F}_{\text{REF}}$ point, and why must you never write both $\mathbf{F}_{\text{REF}}$ and $= ma$ in the same equation?
> $\mathbf{F}_{\text{REF}} = -m\mathbf{a}$ points forward because deceleration points backward. Putting $\mathbf{F}_{\text{REF}}$ on the left and $ma$ on the right double-counts inertia; use either $\sum F = ma$ or $\sum F + F_{\text{REF}} = 0$.

> [!question]- KWMC2. If you double the mass of a block sliding down a rough incline of angle $\theta$ and friction $\mu_k$, how does its downward acceleration change?
> It does not change. From $a = g(\sin\theta - \mu_k\cos\theta)$, mass cancels out of every term when only gravity and dry Coulomb friction act.

> [!question]- KWMC3. A thin-walled ring ($I_G = mR^2$) and a solid disk ($I_G = \frac{1}{2}mR^2$) have the same mass $m$, outer radius $R$, and angular speed $\omega$. Which carries more rotational kinetic energy, and by what ratio?
> The thin-walled ring carries twice as much rotational kinetic energy ($T_{\text{ring}}/T_{\text{solid}} = I_{\text{ring}}/I_{\text{solid}} = 2$), because all its mass sits at the outer radius $R$.

> [!question]- KWMC4. Why can you apply the Principle of Work and Energy to a coupled two-block pulley system without ever solving for cord tension $T$?
> For an inextensible cord over massless, frictionless pulleys, the positive tension work on one block equals the negative tension work on the other (even with movable pulleys, $2T\cdot s_A = T\cdot s_B$), so internal tension work cancels identically.

> [!question]- KWMC5. Why can you not find the track normal force $N$ at the top of a smooth vertical loop using energy conservation alone?
> Because the smooth normal force $N$ is always perpendicular to velocity and does zero work, so it never appears in the energy equation. Use energy conservation to find $v_{\text{top}}$, then substitute into $\sum F_n = mv_{\text{top}}^2/R$.

> [!question]- KWMC6. In a 2D oblique central impact of two smooth disks with $e = 0.6$, which quantities are conserved and which are not?
> Conserved: total system linear momentum along the line of impact ($n$-axis) and each disk's individual velocity along the plane of contact ($t$-axis). Not conserved: total kinetic energy (because $e < 1$).

> [!question]- KWMC7. Why does a single vane moving away from a water jet at speed $u$ experience a smaller intercepted mass flow rate than a Pelton wheel with a series of buckets?
> As a single vane retreats, the jet overtakes it at $v_{\text{rel}} = v_j - u$, reducing intercepted flow to $\dot{m}_{\text{rel}} = \rho A(v_j - u)$. On a Pelton wheel, consecutive buckets continually enter the jet so every drop is intercepted at full $\dot{m} = \rho A v_j$.

> [!question]- KWMC8. A tethered puck on a smooth table is pulled inward through a center hole to half its radius ($r_2 = r_1/2$). Is its linear momentum conserved? Is its angular momentum conserved? What happens to its kinetic energy and tension?
> Linear momentum is not conserved (the inward tension changes velocity), but angular momentum $H_O$ is conserved ($\sum M_O = 0$). Halving $r$ doubles speed ($2v_1$), quadruples kinetic energy ($4T_1$, supplied by the pulling work), and multiplies cord tension by 8.
