---
type: drill-set
generated: drill_to_md
drill: dyn-particle-kinetics-work-energy-power
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Dynamics of Rigid Bodies
semester: 3rd Year - 1st Semester
topic: "Particle Kinetics - Work, Energy, Power, and Conservation"
companion: "[[Particle Kinetics - Work, Energy, Power, and Conservation - Reviewer]]"
tags:
  - drill
---
# Particle Kinetics - Work, Energy, Power, and Conservation - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Particle Kinetics - Work, Energy, Power, and Conservation - Reviewer]].

## Formulas from memory

> [!question]- WEF1. Differential work $dU$ and scalar line integral $U_{1\to 2}$ of a force along a 3D curvilinear path (with SI and English unit conversion)
> $$dU = \mathbf{F}\cdot d\mathbf{r} = F\,ds\cos\theta, \qquad U_{1\to 2} = \int_{\mathbf{r}_1}^{\mathbf{r}_2} \mathbf{F}\cdot d\mathbf{r} = \int_{x_1}^{x_2} F_x\,dx + \int_{y_1}^{y_2} F_y\,dy + \int_{z_1}^{z_2} F_z\,dz = \int_{s_1}^{s_2} F\cos\theta\,ds$$ with $1\ \text{J} = 1\ \text{N}\cdot\text{m}$ and $1\ \text{ft}\cdot\text{lb}_f = 1.35582\ \text{J}$.

> [!question]- WEF2. Closed-form work of a constant force $\mathbf{F}_c$ and of weight $W = mg$ over vertical change $\Delta y = y_2 - y_1$
> $$U_c = \mathbf{F}_c\cdot(\mathbf{r}_2 - \mathbf{r}_1) = F_c\,\Delta s\cos\theta, \qquad U_W = -W(y_2 - y_1) = -mg\,\Delta y$$ Weight work is path-independent: positive moving down and negative moving up.

> [!question]- WEF3. Work done by a linear elastic spring ($F_s = ks$) moving from deformation $s_1$ to $s_2$
> $$U_s = -\frac{1}{2}k(s_2^2 - s_1^2), \qquad s = l - l_0$$ where $l_0$ is the unstretched (free) length, $k$ is in $\text{N/m}$ or $\text{lb}_f/\text{ft}$, and $U_s < 0$ when $|s_2| > |s_1|$.

> [!question]- WEF4. Work done by kinetic dry friction ($F_f = \mu_k N$) along path length $s$
> $$U_f = -\int_0^s \mu_k N\,ds = -\mu_k N s \quad (\text{for constant } N)$$ Always negative ($U_f \le 0$) and depends on total path length $s$, never just endpoints.

> [!question]- WEF5. Translational kinetic energy $T$ (mass and weight forms) and its first derivatives with respect to velocity and time
> $$T = \frac{1}{2}mv^2 = \frac{Wv^2}{2g}, \qquad \frac{dT}{dv} = mv = p \ (\text{linear momentum}), \qquad \frac{dT}{dt} = F_t v = P \ (\text{net power})$$ with $g = 9.81\ \text{m/s}^2$ or $32.2\ \text{ft/s}^2$.

> [!question]- WEF6. Principle of Work and Energy for a single particle and for a system of connected particles
> $$T_1 + \sum U_{1\to 2} = T_2 \quad (\text{single particle}), \qquad \sum T_1 + \sum U_{1\to 2} = \sum T_2 \quad (\text{system of particles})$$ Internal tension work cancels in an inextensible cord over massless, frictionless pulleys.

> [!question]- WEF7. Instantaneous power $P$, average power $P_{\text{avg}}$, and mechanical vs. metric horsepower conversions
> $$P = \frac{dU}{dt} = \mathbf{F}\cdot\mathbf{v} = Fv\cos\theta, \qquad P_{\text{avg}} = \frac{U_{1\to 2}}{\Delta t} = \frac{\Delta T}{\Delta t}$$ Units: $1\ \text{W} = 1\ \text{J/s}$; $1\ \text{mech hp} = 550\ \text{ft}\cdot\text{lb}_f/\text{s} = 745.7\ \text{W}$; $1\ \text{metric hp} = 735.5\ \text{W}$.

> [!question]- WEF8. Mechanical efficiency $\eta$, cascaded (series) efficiency, and cable force for an accelerating incline hoist
> $$\eta = \frac{P_{\text{out}}}{P_{\text{in}}} = \frac{U_{\text{out}}}{U_{\text{in}}} \le 1, \qquad \eta_{\text{overall}} = \eta_1 \eta_2 \cdots \eta_n, \qquad P_{\text{in}} = \frac{P_{\text{out}}}{\eta_{\text{overall}}}$$ Accelerating hoist cable force: $F = mg\sin\theta + F_f + F_{\text{drag}} + ma_t$, with $P_{\text{out}} = Fv$.

> [!question]- WEF9. Conservative force gradient relation, conservative work from potential energy, and the curl test
> $$\mathbf{F} = -\nabla V = -\left(\frac{\partial V}{\partial x}\mathbf{i} + \frac{\partial V}{\partial y}\mathbf{j} + \frac{\partial V}{\partial z}\mathbf{k}\right), \qquad U_{1\to 2}^{\text{cons}} = V_1 - V_2, \qquad \nabla\times\mathbf{F} = \mathbf{0}$$ In 2D, the curl test reduces to $\dfrac{\partial F_x}{\partial y} = \dfrac{\partial F_y}{\partial x}$.

> [!question]- WEF10. Gravitational and elastic potential energies and the general energy balance with non-conservative work
> $$V_g = mgy = Wy, \qquad V_e = +\frac{1}{2}ks^2 \ge 0, \qquad T_1 + V_1 + U_{1\to 2}^{\text{nc}} = T_2 + V_2$$ When $U_{1\to 2}^{\text{nc}} = 0$, mechanical energy is conserved: $T_1 + V_1 = T_2 + V_2$.

> [!question]- WEF11. Coupled energy conservation and normal-tangential ($n$-$t$) kinetics equation for curved-track reactions
> Solve $T_1 + V_1 + U_{1\to 2}^{\text{nc}} = T_2 + V_2$ for $v_2^2$, orient $+n$ toward the center of curvature, and substitute into: $$\sum F_n = \frac{mv_2^2}{\rho}$$ Set $N = 0$ for loss of contact on a one-sided track.

> [!question]- WEF12. Universal smooth-track contact-loss benchmarks from rest: vertical circular loop minimum release height and hemispherical dome separation angle
> Vertical loop of radius $R$: $v_{\text{top,min}} = \sqrt{gR}$, $h_{\min} = 2.5R$, $v_{\text{bot}} = \sqrt{5gR}$, and $N_{\text{bot}} = 6mg$. Smooth hemispherical dome from apex: $\theta_{\text{sep}} = \arccos(2/3) = 48.2^\circ$ and $v_{\text{sep}} = \sqrt{\frac{2}{3}gR}$.


## Problems with fresh numbers

### WEP1

A constant force of 320 $\text{lb}_f$ acts on a block at an angle of 18$^\circ$ with respect to the horizontal. The block is pushed 3.5 ft horizontally. Use $1\ \text{ft}\cdot\text{lb}_f = 1.35582\ \text{J}$.

> [!question]- Part 1. Compute the work done by the force in $\text{ft}\cdot\text{lb}_f$.
> **Hint**
>
> $U = F\,\Delta s\cos\theta$
>
> **Work**
>
> $U = (320)(3.5)\cos(18^\circ) = 1,065.18\ \text{ft}\cdot\text{lb}_f$
>
> **Answer:** $U = 1,065.18$ ft*lbf

> [!question]- Part 2. Convert this work to joules (J).
> **Hint**
>
> Multiply $\text{ft}\cdot\text{lb}_f$ by $1.35582\ \text{J}/(\text{ft}\cdot\text{lb}_f)$.
>
> **Work**
>
> $U = (1,065.18)(1.35582) = 1,444.20\ \text{J}$
>
> **Answer:** $U = 1,444.2$ J

### WEP2

A collar moves along the smooth horizontal parabolic path $y = 0.20x^2$ (coordinates in meters) from $x_1 = 0\ \text{m}$ to $x_2 = 3.0\ \text{m}$ under the variable force $\mathbf{F} = (12x\,\mathbf{i} + 10y\,\mathbf{j})\ \text{N}$. At the same time, an attached linear spring ($k = 450\ \text{N/m}$) stretches from an initial stretch of $s_1 = 0.15\ \text{m}$ to a final stretch of $s_2 = 0.40\ \text{m}$.

> [!question]- Part 1. Find the work done on the collar by the pre-stretched spring $U_s$ (include the sign).
> **Hint**
>
> $U_s = -\frac{1}{2}k(s_2^2 - s_1^2)$, not $-\frac{1}{2}k(s_2 - s_1)^2$.
>
> **Work**
>
> $U_s = -\frac{1}{2}(450)(0.40^2 - 0.15^2) = -30.94\ \text{J}$
>
> **Answer:** $U_s = -30.94$ J

> [!question]- Part 2. Find the total work $\sum U_{1\to 2}$ done on the collar by $\mathbf{F}$ and the spring.
> **Hint**
>
> Evaluate $y_2 = 0.20x_2^2$, integrate $U_F = \int_0^{x_2} 12x\,dx + \int_0^{y_2} 10y\,dy$, and add $U_s$.
>
> **Work**
>
> $y_2 = 0.20(3.0)^2 = 1.800\ \text{m}$; $U_F = \frac{1}{2}(12)(3.0)^2 + \frac{1}{2}(10)(1.800)^2 = 70.20\ \text{J}$; $\sum U = 70.20 + (-30.94) = 39.26\ \text{J}$
>
> **Answer:** $U_tot = 39.26$ J

### WEP3

A lead hammer weighs 55 N and strikes a nail horizontally with an impact speed of 6.5 m/s, driving the nail 1.00 cm into a wood block before coming to rest. Use $g = 9.81\ \text{m/s}^2$ and neglect gravity over the penetration distance.

> [!question]- Part 1. Compute the initial kinetic energy $T_1$ of the hammer at impact in J.
> **Hint**
>
> Find mass $m = W/g$, then $T_1 = \frac{1}{2}mv_1^2$.
>
> **Work**
>
> $m = 55/9.81 = 5.607\ \text{kg}$; $T_1 = \frac{1}{2}(5.607)(6.5)^2 = 118.44\ \text{J}$
>
> **Answer:** $T_1 = 118.44$ J

> [!question]- Part 2. Determine the average resisting force $R_{\text{avg}}$ of the wood block in N.
> **Hint**
>
> From $T_1 - R_{\text{avg}} d = 0$, $R_{\text{avg}} = T_1/d$ with $d$ in meters.
>
> **Work**
>
> $R_{\text{avg}} = 118.44/0.0100 = 11,843.8\ \text{N}$
>
> **Answer:** $R_avg = 11,843.8$ N

### WEP4

Block A ($m_A = 35\ \text{kg}$) rests on a rough 20$^\circ$ incline ($\mu_k = 0.25$) and is connected by an inextensible cord over a fixed pulley and a 2-to-1 movable pulley ($s_A + 2s_B = L$) to hanging Block B ($m_B = 65\ \text{kg}$). The system is released from rest. Neglect pulley mass and friction, and use $g = 9.81\ \text{m/s}^2$.

> [!question]- Part 1. Determine the speed $v_B$ of Block B after it descends $\Delta s_B = 1.75\ \text{m}$.
> **Hint**
>
> Use $\Delta s_A = 2\Delta s_B$, $v_A = 2v_B$, and $\sum U = \frac{1}{2}(4m_A + m_B)v_B^2$.
>
> **Work**
>
> $\Delta s_A = 3.50\ \text{m}$; $F_{f,A} = 80.66\ \text{N}$; $\sum U = 1,115.89 + (-411.01) + (-282.31) = 422.56\ \text{J}$; $v_B = \sqrt{2(422.56)/(4(35)+65)} = 2.030\ \text{m/s}$
>
> **Answer:** $v_B = 2.030$ m/s

> [!question]- Part 2. Determine the corresponding speed $v_A$ of Block A up the incline.
> **Hint**
>
> From $s_A + 2s_B = L$, $v_A = 2v_B$.
>
> **Work**
>
> $v_A = 2(2.030) = 4.061\ \text{m/s}$
>
> **Answer:** $v_A = 4.061$ m/s

### WEP5

A rocket of mass 17000 slugs moves through a vacuum and decelerates from 8500 ft/s to 5500 ft/s in 30 s. Use $1\ \text{hp} = 550\ \text{ft}\cdot\text{lb}_f/\text{s}$.

> [!question]- Part 1. Compute the magnitude of the average power required in millions of horsepower ($10^6\ \text{hp}$).
> **Hint**
>
> $P_{\text{avg}} = |\Delta T|/\Delta t = \frac{m(v_1^2 - v_2^2)}{2\Delta t}$, then divide by $550 \times 10^6$.
>
> **Work**
>
> $|\Delta T| = \frac{1}{2}(17000)(8500^2 - 5500^2)$; $P_{\text{avg}} = |\Delta T|/(30 \times 550 \times 10^6) = 21.64 \times 10^6\ \text{hp}$
>
> **Answer:** $P_avg = 21.64$ 10^6 hp

### WEP6

A mine hoist pulls a 1400 kg loaded skip up a 28$^\circ$ incline ($\mu_k = 0.10$) at $v = 1.50\ \text{m/s}$. The drive chain consists of an electric motor ($\eta_m = 0.82$) coupled in series to a gear reducer ($\eta_g = 0.86$). Use $g = 9.81\ \text{m/s}^2$.

> [!question]- Part 1. Find the required electrical input power $P_{\text{in},a}$ in kW when the skip moves at constant speed.
> **Hint**
>
> $\eta_{\text{overall}} = \eta_m \eta_g$, $F_a = mg(\sin\theta + \mu_k\cos\theta)$, and $P_{\text{in},a} = F_a v / (1000\,\eta_{\text{overall}})$.
>
> **Work**
>
> $\eta_{\text{overall}} = 0.7052$; $F_a = 6,447.7 + 1,212.6 = 7,660.4\ \text{N}$; $P_{\text{out},a} = 11.49\ \text{kW}$; $P_{\text{in},a} = 11.49/0.7052 = 16.29\ \text{kW}$
>
> **Answer:** $P_in,a = 16.29$ kW

> [!question]- Part 2. Find the required electrical input power $P_{\text{in},b}$ in kW when the skip is accelerating up the incline at $a = 0.40\ \text{m/s}^2$ at the same speed.
> **Hint**
>
> Add $+ma$ to the cable force before multiplying by $v$ and dividing by $\eta_{\text{overall}}$.
>
> **Work**
>
> $F_b = 7,660.4 + (1400)(0.40) = 8,220.4\ \text{N}$; $P_{\text{out},b} = 12.33\ \text{kW}$; $P_{\text{in},b} = 12.33/0.7052 = 17.49\ \text{kW}$
>
> **Answer:** $P_in,b = 17.49$ kW

### WEP7

A 14 kg crate starts from rest at the top of a smooth chute of vertical height $h = 2.5\ \text{m}$, slides across a 4.0 m rough horizontal floor ($\mu_k = 0.25$), and strikes a horizontal bumper spring ($k = 1600\ \text{N/m}$) mounted on a smooth pad. Use $g = 9.81\ \text{m/s}^2$.

> [!question]- Part 1. Determine the maximum compression $\delta_{\max}$ of the spring in m.
> **Hint**
>
> Apply $mgh - \mu_k mgd = \frac{1}{2}k\delta_{\max}^2$.
>
> **Work**
>
> $V_{g1} = 343.35\ \text{J}$; $|U_{f,\text{pass}}| = 137.34\ \text{J}$; $V_{e3} = 206.01\ \text{J}$; $\delta_{\max} = \sqrt{2(206.01)/1600} = 0.507\ \text{m}$
>
> **Answer:** $delta_max = 0.5075$ m

> [!question]- Part 2. Determine the rebound height $h_{\text{rebound}}$ the crate reaches back up the smooth chute after crossing the rough floor a second time.
> **Hint**
>
> Subtract a second rough-floor pass $|U_{f,\text{pass}}|$ from $V_{e3}$, or directly $h_{\text{rebound}} = h - 2\mu_k d$.
>
> **Work**
>
> $h_{\text{rebound}} = 2.5 - 2(0.25)(4.0) = 0.50\ \text{m}$
>
> **Answer:** $h_rebound = 0.5000$ m

### WEP8

A 4.0 kg collar slides without friction along a vertical circular guide rod of radius $R = 0.50\ \text{m}$. A linear spring ($k = 120\ \text{N/m}$, unstretched length $l_0 = 0.40\ \text{m}$) connects the collar to a fixed pin $P$ at the top of the circle. The collar is released from rest at State A (horizontal level of the circle center $O$). Use $g = 9.81\ \text{m/s}^2$.

> [!question]- Part 1. Determine the speed $v_B$ of the collar as it passes the bottom point B in m/s.
> **Hint**
>
> Find $l_1 = R\sqrt{2}$, $l_2 = 2R$, $s_i = l_i - l_0$, then solve $mgR + \frac{1}{2}ks_1^2 = \frac{1}{2}mv_B^2 + \frac{1}{2}ks_2^2$.
>
> **Work**
>
> $s_1 = 0.3071\ \text{m}$, $s_2 = 0.6000\ \text{m}$; $T_B = 19.62 + 5.66 - 21.60 = 3.68\ \text{J}$; $v_B = \sqrt{2(3.68)/4.0} = 1.356\ \text{m/s}$
>
> **Answer:** $v_B = 1.356$ m/s

> [!question]- Part 2. Determine the normal force $N_B$ exerted by the guide rod on the collar at B (take upward toward $O$ as positive; enter a negative value if downward).
> **Hint**
>
> At B, $N_B + F_{s,B} - mg = mv_B^2/R$ with $F_{s,B} = ks_2$.
>
> **Work**
>
> $F_{s,B} = 72.00\ \text{N}$; $N_B = (4.0)(1.356)^2/0.50 + (4.0)(9.81) - 72.00 = -18.04\ \text{N}$
>
> **Answer:** $N_B = -18.04$ N


## Terms

> [!question]- WET1. Work ($U_{1\to 2}$) in engineering dynamics
> The scalar line integral $\int_{\mathbf{r}_1}^{\mathbf{r}_2} \mathbf{F}\cdot d\mathbf{r}$ measuring energy transferred by a force along a path. Engineering dynamics writes $U_{1\to 2}$ instead of $W$ so weight keeps the symbol $W = mg$.

> [!question]- WET2. Zero-work force
> Any force whose point of application does not move (such as a fixed hinge or pin reaction) or whose line of action stays perpendicular to the particle velocity at every instant (such as normal force $N$ on a fixed smooth track or centripetal tension in a circular orbit).

> [!question]- WET3. Translational kinetic energy ($T$)
> The nonnegative scalar energy of motion $T = \frac{1}{2}mv^2 = Wv^2/(2g)$, which depends only on the particle's mass and speed, never on its direction of travel.

> [!question]- WET4. Internal cord tension in a connected pulley system
> Tension in an inextensible cord routed over massless, frictionless pulleys; when the system boundary encloses all connected blocks, the positive and negative work done by cord tension sums to zero.

> [!question]- WET5. Instantaneous power ($P$) vs. average power ($P_{\text{avg}}$)
> Instantaneous power is the time rate of doing work at a single instant ($P = dU/dt = \mathbf{F}\cdot\mathbf{v}$), whereas average power divides total work done over a finite interval by elapsed time ($P_{\text{avg}} = U_{1\to 2}/\Delta t$).

> [!question]- WET6. Mechanical efficiency ($\eta$) and cascaded (series) efficiency
> Efficiency is the dimensionless ratio of useful output to total input ($\eta = P_{\text{out}}/P_{\text{in}} \le 1$). Across series stages (motor, gearbox, drum), efficiencies multiply: $\eta_{\text{overall}} = \eta_1 \eta_2 \cdots \eta_n$.

> [!question]- WET7. Conservative force
> A position-dependent force whose work between two points is path-independent ($\oint \mathbf{F}\cdot d\mathbf{r} = 0$, $\nabla\times\mathbf{F} = \mathbf{0}$, and $\mathbf{F} = -\nabla V$), such as gravity and an ideal linear elastic spring.

> [!question]- WET8. Potential energy ($V$)
> A scalar function of position that stores the work capacity of conservative forces so that $U_{1\to 2}^{\text{cons}} = V_1 - V_2$, consisting of gravitational potential energy ($V_g = mgy$) and elastic potential energy ($V_e = \frac{1}{2}ks^2$).

> [!question]- WET9. Non-conservative work ($U_{1\to 2}^{\text{nc}}$)
> Work done by path-dependent or external forces that cannot be represented by a potential function, such as kinetic dry friction, fluid drag, or an external motor or cable pull.

> [!question]- WET10. One-sided track constraint vs. two-sided guide-rod constraint
> A one-sided track or dome can only push on a particle ($N \ge 0$) and loses contact when $N = 0$. A two-sided guide rod or slot captures a collar so $N$ can act inward or outward and simply flips sign without separation.


## Theory check

> [!question]- WEC1. Why does writing $U_s = -\frac{1}{2}k(s_2 - s_1)^2$ underestimate the work of a pre-stretched spring?
> Because $F_s = ks$ starts at $ks_1$ rather than zero, so the area under the force-stretch graph from $s_1$ to $s_2$ is a trapezoid of area $\frac{1}{2}k(s_2^2 - s_1^2)$. Using $\frac{1}{2}k(s_2 - s_1)^2$ drops the rectangular base $ks_1(s_2 - s_1)$.

> [!question]- WEC2. In a 2-to-1 movable-pulley system ($s_A + 2s_B = L$), why does cord tension cancel in the system work-energy equation, and what happens to the speed ratio inside kinetic energy?
> Block A moves twice as far as Block B under tension $T$ ($+T\cdot 2\Delta s_B$) while two strands pull Block B with $2T$ over $\Delta s_B$ ($-2T\Delta s_B$), summing to zero. Inside kinetic energy, $v_A = 2v_B$ squares to $v_A^2 = 4v_B^2$, so $\frac{1}{2}m_A v_A^2 = \frac{1}{2}(4m_A)v_B^2$.

> [!question]- WEC3. A block of ice slides from rest down a frictionless $30^\circ$ incline of vertical height $h$. Does changing the slope angle change its final speed at the foot?
> No. By energy conservation $mgh = \frac{1}{2}mv^2$, so $v = \sqrt{2gh}$ depends only on vertical drop $h$. Changing the slope angle changes the acceleration and descent time, not the final speed.

> [!question]- WEC4. Why must you never include $-mg\Delta y$ or $U_s$ inside $U_{1\to 2}^{\text{nc}}$ when applying $T_1 + V_1 + U_{1\to 2}^{\text{nc}} = T_2 + V_2$?
> Because $V_1 - V_2$ already accounts for all conservative work of gravity and springs. Including them again in $U_{1\to 2}^{\text{nc}}$ double-counts those forces.

> [!question]- WEC5. Can elastic potential energy $V_e = \frac{1}{2}ks^2$ be negative when a spring is compressed, and how does shifting the horizontal datum affect gravitational potential energy $V_g = mgy$?
> Elastic potential energy is always nonnegative ($V_e \ge 0$) whether stretched ($s > 0$) or compressed ($s < 0$). Shifting the $y = 0$ datum can make $V_g$ positive, zero, or negative, but adds the same constant to $V_1$ and $V_2$ so the physical result is unchanged.

> [!question]- WEC6. Why does releasing a car from $h = 2R$ on a smooth vertical loop fail to clear the crest, and what apparent load does it experience at the bottom when released from $h_{\min} = 2.5R$?
> At $h = 2R$, energy conservation gives $v_{\text{top}} = 0$, so the car loses contact before reaching the top; staying on the track requires $N_{\text{top}} \ge 0 \implies v_{\text{top}} \ge \sqrt{gR}$ and $h_{\min} = 2.5R$. At the bottom, $v_{\text{bot}}^2 = 5gR$, giving $N_{\text{bot}} = mg + 5mg = 6mg$ ($6g$ apparent load).

> [!question]- WEC7. Why is the separation angle $\theta = \arccos(2/3) \approx 48.2^\circ$ for a particle sliding from rest at the apex of a smooth hemispherical dome independent of mass $m$ and radius $R$?
> Energy gives $v^2 = 2gR(1 - \cos\theta)$ and radial kinetics at $N = 0$ gives $mg\cos\theta = mv^2/R$. Both $m$ and $gR$ cancel out completely, leaving $3\cos\theta = 2$.

> [!question]- WEC8. How do work and torque differ despite sharing the SI dimension $\text{N}\cdot\text{m}$, and why does an accelerating incline hoist require more input power than one at the same constant speed?
> Work is a scalar dot product ($\mathbf{F}\cdot d\mathbf{r}$) expressed in joules, whereas torque is a vector cross product ($\mathbf{r}\times\mathbf{F}$) expressed in $\text{N}\cdot\text{m}$. An accelerating hoist must supply an extra inertia force $+ma_t$ in the cable, increasing $P_{\text{out}} = Fv$ and therefore $P_{\text{in}} = P_{\text{out}}/\eta_{\text{overall}}$.
