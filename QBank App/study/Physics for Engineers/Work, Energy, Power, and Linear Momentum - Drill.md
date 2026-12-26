---
type: drill-set
generated: drill_to_md
drill: phys-work-energy-power-and-linear
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Physics for Engineers
semester: 1st Year - 2nd Semester
topic: "Work, Energy, Power, and Linear Momentum"
companion: "[[Work, Energy, Power, and Linear Momentum - Reviewer]]"
tags:
  - drill
---
# Work, Energy, Power, and Linear Momentum - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Work, Energy, Power, and Linear Momentum - Reviewer]].

## Formulas from memory

> [!question]- WEF1. Work done by a constant force along a straight path, general variable-force work, and vertical lifting work (SI and English $\text{lb}_m$)
> $$W = \mathbf{F}\cdot\mathbf{s} = Fs\cos\theta, \qquad W = \int_{\mathbf{r}_1}^{\mathbf{r}_2} \mathbf{F}\cdot d\mathbf{r}, \qquad W_{\text{lift}} = mgh\ \text{(SI)} = \frac{mgh}{g_c}\ \text{(lb}_m\text{)}$$ with $1\ \text{J} = 10^7\ \text{erg}$ and $1\ \text{ft}\cdot\text{lb}_f = 1.3558\ \text{J}$.

> [!question]- WEF2. Hooke's law spring force $F_s$, work done by the spring $W_s$, and work done by an external agent $W_{\text{ext}}$ from $x_1$ to $x_2$
> $$F_s = -kx, \qquad W_s = \frac{1}{2}k(x_1^2 - x_2^2), \qquad W_{\text{ext}} = \frac{1}{2}k(x_2^2 - x_1^2)$$ where $x$ is measured from the spring's unstretched free length ($k$ in $\text{N/m}$ or $\text{lb}_f/\text{ft}$).

> [!question]- WEF3. Average power, instantaneous power, mechanical efficiency $\eta$, and English vs. metric horsepower equivalents
> $$P_{\text{avg}} = \frac{W}{\Delta t}, \qquad P = \mathbf{F}\cdot\mathbf{v} = Fv\cos\theta, \qquad \eta = \frac{P_{\text{out}}}{P_{\text{in}}} = \frac{\text{AMA}}{\text{IMA}} \le 1$$ with $1\ \text{hp} = 550\ \text{ft}\cdot\text{lb}_f/\text{s} = 746\ \text{W}$ and $1\ \text{MHP} = 75\ \text{kg}_f\cdot\text{m/s} = 736\ \text{W}$.

> [!question]- WEF4. Kinetic energy $K$ (SI/slug and English $\text{lb}_m$ or weight $W_g$) and the Work-Energy Theorem
> $$K = \frac{1}{2}mv^2\ \text{(SI, slug)}, \qquad K = \frac{mv^2}{2g_c} = \frac{W_g v^2}{2g}\ \text{(lb}_m\text{)}, \qquad W_{\text{net}} = \Delta K = K_2 - K_1$$ with $g_c = 32.174\ \text{lb}_m\cdot\text{ft}/(\text{lb}_f\cdot\text{s}^2)$.

> [!question]- WEF5. Gravitational and elastic potential energy, force from a potential energy function, and general mechanical energy balance
> $$U_g = mgy\ \left(\text{or }\frac{mgh}{g_c}\right), \quad U_s = \frac{1}{2}kx^2, \quad F_x = -\frac{dU}{dx}, \quad K_1 + U_1 + W_{\text{nc}} = K_2 + U_2$$ with $W_c = -\Delta U = U_1 - U_2$.

> [!question]- WEF6. Linear momentum $\mathbf{p}$, general Newton's Second Law in rate form, and the Impulse-Momentum Theorem
> $$\mathbf{p} = m\mathbf{v}, \qquad \mathbf{F}_{\text{net}} = \frac{d\mathbf{p}}{dt}, \qquad \mathbf{J} = \int_{t_1}^{t_2} \mathbf{F}_{\text{net}}\,dt = \mathbf{F}_{\text{avg}}\Delta t = \Delta\mathbf{p} = m(\mathbf{v}_f - \mathbf{v}_i)$$ in $\text{N}\cdot\text{s} = \text{kg}\cdot\text{m/s}$ (or $\mathbf{p} = m\mathbf{v}/g_c$ in $\text{lb}_f\cdot\text{s}$ for $\text{lb}_m$).

> [!question]- WEF7. Conservation of linear momentum for an isolated system and coefficient of restitution $e$ along the line of impact
> $$m_1 v_{1i} + m_2 v_{2i} = m_1 v_{1f} + m_2 v_{2f}, \qquad e = -\frac{v_{2f} - v_{1f}}{v_{2i} - v_{1i}} = \frac{v_{2f} - v_{1f}}{v_{1i} - v_{2i}}$$ with $0 \le e \le 1$ (dimensionless).

> [!question]- WEF8. Direct 1D post-impact velocities $v_{1f}, v_{2f}$ and kinetic energy lost $\Delta K_{\text{lost}}$ in terms of $e$
> $$v_{1f} = \frac{m_1 v_{1i} + m_2 v_{2i} - m_2 e(v_{1i} - v_{2i})}{m_1 + m_2}, \qquad \Delta K_{\text{lost}} = \frac{1}{2}\left(\frac{m_1 m_2}{m_1 + m_2}\right)(1 - e^2)(v_{1i} - v_{2i})^2$$ and $v_{2f} = v_{1f} + e(v_{1i} - v_{2i})$.

> [!question]- WEF9. Drop-and-rebound restitution $e$, $n$-th bounce height $h_n$, total vertical travel $H_{\text{total}}$, and Capote surface-angle oblique bounce
> $$e = \sqrt{\frac{h_2}{h_1}}, \qquad h_n = e^{2(n-1)} h_1, \qquad H_{\text{total}} = h_1\left(\frac{1 + e^2}{1 - e^2}\right), \qquad e = \tan\theta\cot\beta$$ where $\beta$ and $\theta$ are measured from the floor/wall surface.

> [!question]- WEF10. Two-stage ballistic pendulum speed $v_b$ in terms of bullet mass $m_b$, block mass $M$, and swing rise $h$
> $$v_b = \frac{m_b + M}{m_b}\sqrt{2gh}$$ combining Stage 1 momentum conservation $m_b v_b = (m_b + M)V$ with Stage 2 energy conservation $V = \sqrt{2gh}$.

> [!question]- WEF11. Center of mass $\mathbf{r}_{\text{cm}}$ (discrete and continuous), total system momentum $\mathbf{P}_{\text{tot}}$, and CM equation of motion
> $$\mathbf{r}_{\text{cm}} = \frac{\sum m_i \mathbf{r}_i}{\sum m_i} = \frac{1}{M}\int \mathbf{r}\,dm, \qquad \mathbf{P}_{\text{tot}} = M\mathbf{v}_{\text{cm}}, \qquad \sum\mathbf{F}_{\text{ext}} = M\mathbf{a}_{\text{cm}}$$ with $\mathbf{r}_{\text{cm}}$ in $\text{m}$ or $\text{ft}$.

> [!question]- WEF12. Variable-mass rocket thrust $F_{\text{th}}$, vertical lift-off acceleration $a_0$, and Tsiolkovsky burnout velocity (space and vertical launch)
> $$F_{\text{th}} = v_{\text{ex}}\left|\frac{dm}{dt}\right|, \qquad a_0 = \frac{F_{\text{th}} - m_i g}{m_i}, \qquad v_f - v_i = v_{\text{ex}}\ln\left(\frac{m_i}{m_f}\right) - g t_b$$ dropping $-g t_b$ in field-free space, where $t_b = (m_i - m_f)/|dm/dt|$.


## Problems with fresh numbers

### WEP1

(a) A block is pulled $5.0\ \text{ft}$ across a floor by a constant $220\ \text{lb}_f$ force directed $32^\circ$ above the horizontal ($1\ \text{ft}\cdot\text{lb}_f = 1.3558\ \text{J}$). (b) Separately, a linear spring of stiffness $k = 1800\ \text{N/m}$ is compressed from $x_1 = 4.0\ \text{cm}$ to $x_2 = 14.0\ \text{cm}$.

> [!question]- Part 1. Find the work done by the pulling force in $\text{ft}\cdot\text{lb}_f$ and in $\text{J}$.
> **Hint**
>
> $W = F s \cos\theta$, then multiply by $1.3558\ \text{J/(ft}\cdot\text{lb}_f)$.
>
> **Work**
>
> $W = (220)(\cos 32^\circ)(5.0) = 932.85\ \text{ft}\cdot\text{lb}_f$; $W_{\text{SI}} = (932.85)(1.3558) = 1,264.76\ \text{J}$
>
> **Answer:** $W (English) = 932.9$ ft*lbf; $W (SI) = 1,264.8$ J

> [!question]- Part 2. Find the work done by the external agent on the spring ($W_{\text{ext}}$) and the work done by the spring ($W_s$), both in $\text{J}$.
> **Hint**
>
> $W_{\text{ext}} = \frac{1}{2}k(x_2^2 - x_1^2)$ with $x$ in meters, and $W_s = -W_{\text{ext}}$.
>
> **Work**
>
> $W_{\text{ext}} = 0.5(1800)(0.140^2 - 0.040^2) = 16.20\ \text{J}$; $W_s = -16.20\ \text{J}$
>
> **Answer:** $W_ext = 16.20$ J; $W_s = -16.20$ J

### WEP2

A $1800\ \text{kg}$ car travels up a road of slope $1\text{ vertical} : 11\text{ horizontal}$ at instantaneous speed $v = 32\ \text{m/s}$ while accelerating at $a = 0.85\ \text{m/s}^2$. Aerodynamic drag is $F_d = 0.26v^2$ (in $\text{N}$), and drivetrain efficiency is $\eta = 90\%$. Use $g = 9.81\ \text{m/s}^2$ and $1\ \text{hp} = 746\ \text{W}$.

> [!question]- Part 1. Find the required tractive force $F_{\text{tractive}}$ in $\text{N}$ and wheel power $P_{\text{wheel}}$ in $\text{kW}$.
> **Hint**
>
> $F_{\text{tractive}} = ma + mg\sin\theta + c_d v^2$ with $\sin\theta = 1/\sqrt{1 + \text{run}^2}$; $P_{\text{wheel}} = F_{\text{tractive}} v$.
>
> **Work**
>
> $\sin\theta = 1/\sqrt{1 + 11^2} = 0.09054$; $F_{\text{tractive}} = (1800)(0.85) + 1,598.7 + 266.2 = 3,394.9\ \text{N}$; $P_{\text{wheel}} = (3,394.9)(32)/1000 = 108.64\ \text{kW}$
>
> **Answer:** $F_tractive = 3,394.9$ N; $P_wheel = 108.64$ kW

> [!question]- Part 2. Find the required engine power $P_{\text{engine}}$ in $\text{kW}$ and in English $\text{hp}$.
> **Hint**
>
> $P_{\text{engine}} = P_{\text{wheel}}/\eta$, then convert $\text{W}$ to $\text{hp}$ by dividing by $746$.
>
> **Work**
>
> $P_{\text{engine}} = 108.64/(90/100) = 120.71\ \text{kW} = 161.81\ \text{hp}$
>
> **Answer:** $P_engine (kW) = 120.71$ kW; $P_engine (hp) = 161.8$ hp

### WEP3

A steel crate of mass $630\ \text{lb}_m$ (weight $630\ \text{lb}_f$ at standard gravity) moves along a horizontal conveyor at $10.5\ \text{mph}$. The conveyor locks and the crate slides to rest against kinetic friction $\mu_k = 0.36$. Use $g_c = 32.174\ \text{lb}_m\cdot\text{ft}/(\text{lb}_f\cdot\text{s}^2)$.

> [!question]- Part 1. Find its initial kinetic energy $K_1$ in $\text{ft}\cdot\text{lb}_f$.
> **Hint**
>
> Convert $\text{mph}$ to $\text{ft/s}$ ($\times 5280/3600$), then use $K_1 = mv_1^2/(2g_c)$.
>
> **Work**
>
> $v_1 = 10.5(5280/3600) = 15.400\ \text{ft/s}$; $K_1 = (630)(15.400)^2/(2 \times 32.174) = 2,321.92\ \text{ft}\cdot\text{lb}_f$
>
> **Answer:** $K1 = 2,321.9$ ft*lbf

> [!question]- Part 2. Find the stopping distance $s$ in $\text{ft}$.
> **Hint**
>
> By the Work-Energy Theorem, $-\mu_k N s = 0 - K_1$ with $N = W_g$.
>
> **Work**
>
> $s = 2,321.92/[(0.36)(630)] = 10.24\ \text{ft}$
>
> **Answer:** $s = 10.24$ ft

### WEP4

A $16.5\ \text{kg}$ block falls from rest through a vertical free distance $h = 1.60\ \text{m}$ onto the top of an uncompressed vertical helical spring of stiffness $k = 2.8\ \text{kg}_f/\text{cm}$. Neglect air drag and use $g = 9.81\ \text{m/s}^2$ ($1\ \text{kg}_f = 9.81\ \text{N}$).

> [!question]- Part 1. Find the speed $v$ of the block after compressing the spring by $y = 0.18\ \text{m}$, in $\text{m/s}$.
> **Hint**
>
> Convert $k$ to $\text{N/m}$ ($\times 981$), then apply $mg(h + y) = \frac{1}{2}mv^2 + \frac{1}{2}ky^2$.
>
> **Work**
>
> $k = 2.8(981) = 2,746.8\ \text{N/m}$; $v = \sqrt{2(9.81)(1.60 + 0.18) - (2,746.8/16.5)(0.18)^2} = 5.43\ \text{m/s}$
>
> **Answer:** $v = 5.434$ m/s

> [!question]- Part 2. Find the maximum spring compression $y_{\max}$ in $\text{m}$.
> **Hint**
>
> Set $v = 0$ in $\frac{1}{2}k y_{\max}^2 - mg y_{\max} - mgh = 0$ and take the positive root.
>
> **Work**
>
> $y_{\max} = [mg + \sqrt{(mg)^2 + 2kmgh}]/k = 0.497\ \text{m}$
>
> **Answer:** $y_max = 0.4972$ m

### WEP5

A $0.145\ \text{kg}$ ball approaches a bat horizontally at $32.0\ \text{m/s}$ in the $-x$ direction and leaves at $44.0\ \text{m/s}$ directed $34^\circ$ above the $+x$ axis. Contact lasts $\Delta t = 0.80\ \text{ms}$. Neglect gravity during impact.

> [!question]- Part 1. Find the impulse components $J_x$ and $J_y$ exerted on the ball in $\text{N}\cdot\text{s}$.
> **Hint**
>
> $J_x = m(v_f\cos\theta - (-v_i))$ and $J_y = m(v_f\sin\theta - 0)$.
>
> **Work**
>
> $J_x = 0.145[36.478 - (-32.0)] = 9.93\ \text{N}\cdot\text{s}$; $J_y = 0.145(24.604) = 3.57\ \text{N}\cdot\text{s}$
>
> **Answer:** $Jx = 9.929$ N*s; $Jy = 3.568$ N*s

> [!question]- Part 2. Find the impulse magnitude $|\mathbf{J}|$ ($\text{N}\cdot\text{s}$), its angle $\theta_J$ above $+x$ (degrees), and the average bat force $F_{\text{avg}}$ in $\text{kN}$.
> **Hint**
>
> $|\mathbf{J}| = \sqrt{J_x^2 + J_y^2}$, $\theta_J = \arctan(J_y/J_x)$, and $F_{\text{avg}} = |\mathbf{J}|/\Delta t$.
>
> **Work**
>
> $|\mathbf{J}| = 10.55\ \text{N}\cdot\text{s}$; $\theta_J = 19.8^\circ$; $F_{\text{avg}} = 10.55/(0.80\times 10^{-3}) = 13.19\ \text{kN}$
>
> **Answer:** $|J| = 10.55$ N*s; $theta_J = 19.76$ deg; $F_avg = 13.19$ kN

### WEP6

A $3.0\ \text{kg}$ sphere moving right ($+x$) at $5.0\ \text{m/s}$ collides head-on with a $5.0\ \text{kg}$ sphere moving left ($-x$) at $5.0\ \text{m/s}$. The coefficient of restitution is $e = 0.70$.

> [!question]- Part 1. Find the signed final velocities $v_{1f}$ and $v_{2f}$ along $+x$ in $\text{m/s}$.
> **Hint**
>
> Solve $m_1 v_{1i} + m_2 v_{2i} = m_1 v_{1f} + m_2 v_{2f}$ with $v_{2f} - v_{1f} = e(v_{1i} - v_{2i})$ using $v_{2i} = -5.0$.
>
> **Work**
>
> $v_{1f} = [(3.0)(5.0) - (5.0)(5.0) - (5.0)(0.70)(5.0 + 5.0)]/(3.0 + 5.0) = -5.62\ \text{m/s}$; $v_{2f} = 1.38\ \text{m/s}$
>
> **Answer:** $v1f = -5.625$ m/s; $v2f = 1.375$ m/s

> [!question]- Part 2. Find the kinetic energy lost $\Delta K_{\text{lost}}$ in $\text{J}$ and the percentage of initial kinetic energy lost.
> **Hint**
>
> $\Delta K_{\text{lost}} = \frac{1}{2}\frac{m_1 m_2}{m_1 + m_2}(1 - e^2)(v_{1i} - v_{2i})^2$; divide by $K_i$ and multiply by $100$.
>
> **Work**
>
> $K_i = 100.00\ \text{J}$; $\Delta K_{\text{lost}} = 47.81\ \text{J}$; $\text{Percent lost} = 47.8\%$
>
> **Answer:** $dK_lost = 47.81$ J; $Percent lost = 47.81$ %

### WEP7

(a) A $17.0\ \text{g}$ bullet embeds in a $1.80\ \text{kg}$ ballistic pendulum block, which swings up by $h = 0.26\ \text{m}$. (b) Separately, a ball dropped from $h_1 = 6.00\ \text{m}$ rebounds to $h_2 = 3.48\ \text{m}$, then strikes a smooth floor obliquely at $\beta = 55^\circ$ measured from the floor surface. Use $g = 9.81\ \text{m/s}^2$.

> [!question]- Part 1. For the ballistic pendulum, find the bullet's initial speed $v_b$ in $\text{m/s}$ and the percentage of kinetic energy lost during impact.
> **Hint**
>
> $V = \sqrt{2gh}$, $v_b = \frac{m_b + M}{m_b}V$, and fraction lost is $M/(m_b + M)$.
>
> **Work**
>
> $V = \sqrt{2(9.81)(0.26)} = 2.259\ \text{m/s}$; $v_b = (0.017 + 1.80)/0.017(2.259) = 241.4\ \text{m/s}$; $\text{Lost} = 99.06\%$
>
> **Answer:** $v_b = 241.4$ m/s; $KE lost = 99.06$ %

> [!question]- Part 2. For the vertical drop-and-rebound, find $e$, the third bounce height $h_3$ ($\text{m}$), and the total vertical distance $H_{\text{total}}$ ($\text{m}$).
> **Hint**
>
> $e = \sqrt{h_2/h_1}$, $h_3 = e^2 h_2$, and $H_{\text{total}} = h_1(1 + e^2)/(1 - e^2)$.
>
> **Work**
>
> $e = \sqrt{3.48/6.00} = 0.762$; $h_3 = 2.02\ \text{m}$; $H_{\text{total}} = 22.57\ \text{m}$
>
> **Answer:** $e = 0.7616$; $h3 = 2.018$ m; $H_total = 22.57$ m

> [!question]- Part 3. For the oblique bounce at $\beta = 55^\circ$ from the floor, find the rebound angle $\theta$ from the floor (degrees).
> **Hint**
>
> Using Capote's surface-angle convention, $\tan\theta = e\tan\beta$.
>
> **Work**
>
> $\theta = \arctan(0.762\tan 55^\circ) = 47.4^\circ$
>
> **Answer:** $theta = 47.40$ deg

### WEP8

A sounding rocket has initial mass $m_i = 3600\ \text{kg}$ and final empty mass $m_f = 1,260\ \text{kg}$. Its engine burns propellant at a constant rate $|dm/dt| = 20.0\ \text{kg/s}$ with exhaust speed $v_{\text{ex}} = 2800\ \text{m/s}$ relative to the rocket. Launching vertically from rest in uniform gravity $g = 9.81\ \text{m/s}^2$ (neglecting air drag):

> [!question]- Part 1. Find the rocket thrust $F_{\text{th}}$ in $\text{kN}$ and initial upward acceleration $a_0$ in $\text{m/s}^2$.
> **Hint**
>
> $F_{\text{th}} = v_{\text{ex}}|dm/dt|$ and $a_0 = (F_{\text{th}} - m_i g)/m_i$.
>
> **Work**
>
> $F_{\text{th}} = (2800)(20.0)/1000 = 56.00\ \text{kN}$; $a_0 = [56.00(1000) - (3600)(9.81)]/3600 = 5.75\ \text{m/s}^2$
>
> **Answer:** $F_th = 56.00$ kN; $a0 = 5.746$ m/s^2

> [!question]- Part 2. Find the burn duration $t_b$ in $\text{s}$ and the burnout speed $v_f$ in $\text{m/s}$.
> **Hint**
>
> $t_b = (m_i - m_f)/|dm/dt|$ and $v_f = v_{\text{ex}}\ln(m_i/m_f) - g t_b$.
>
> **Work**
>
> $t_b = (3600 - 1,260)/20.0 = 117.0\ \text{s}$; $v_f = 2800\ln(3600/1,260) - 9.81(117.0) = 1,791.7\ \text{m/s}$
>
> **Answer:** $t_b = 117.0$ s; $v_f = 1,791.7$ m/s


## Terms

> [!question]- WET1. Mechanical work ($W$)
> The scalar energy transfer produced when a force acts through a displacement of its point of application ($W = \mathbf{F}\cdot\mathbf{s}$). Positive when $0^\circ \le \theta < 90^\circ$, zero when $\theta = 90^\circ$ or $s = 0$, and negative when $90^\circ < \theta \le 180^\circ$.

> [!question]- WET2. Power ($P$) and mechanical efficiency ($\eta$)
> Power is the time rate of doing work or transferring energy ($P = dW/dt = \mathbf{F}\cdot\mathbf{v}$). Efficiency $\eta = P_{\text{out}}/P_{\text{in}} = \text{AMA}/\text{IMA} \le 1$ is the fraction of input power delivered after friction losses.

> [!question]- WET3. Conservative vs. non-conservative force
> A conservative force does path-independent work ($\oint \mathbf{F}\cdot d\mathbf{r} = 0$) and has an associated potential energy $U$, such as gravity or an ideal spring. A non-conservative force (friction, aerodynamic drag) does path-dependent work that dissipates mechanical energy into heat.

> [!question]- WET4. Turning points and equilibrium stability on a $U(x)$ energy diagram
> Turning points occur where $U(x) = E$ ($K = 0$) and motion reverses. At equilibrium ($dU/dx = 0$), a local minimum ($d^2U/dx^2 > 0$) is stable, a local maximum ($d^2U/dx^2 < 0$) is unstable, and a flat region ($d^2U/dx^2 = 0$) is neutral.

> [!question]- WET5. Linear momentum ($\mathbf{p}$) and linear impulse ($\mathbf{J}$)
> Linear momentum $\mathbf{p} = m\mathbf{v}$ is the vector product of mass and velocity. Linear impulse $\mathbf{J} = \int \mathbf{F}\,dt = \mathbf{F}_{\text{avg}}\Delta t = \Delta\mathbf{p}$ is the time integral of force (area under the $F(t)$ curve) equal to the change in momentum.

> [!question]- WET6. Coefficient of restitution ($e$)
> The dimensionless ratio ($0 \le e \le 1$) of relative speed of separation to relative speed of approach along the line of impact: $e = (v_{2f} - v_{1f})/(v_{1i} - v_{2i})$.

> [!question]- WET7. Elastic, inelastic, and completely inelastic collisions
> All isolated collisions conserve total momentum. Perfectly elastic ($e = 1$) also conserves total kinetic energy; inelastic ($0 < e < 1$) loses part of $K$ to heat, sound, and deformation; completely inelastic ($e = 0$) causes bodies to stick together with maximum $K$ loss.

> [!question]- WET8. Ballistic pendulum
> A two-stage device for measuring projectile speed: momentum is conserved during the brief inelastic embedding impact (kinetic energy is lost), and mechanical energy is conserved during the subsequent upward swing (linear momentum is not).

> [!question]- WET9. Center of mass (CM), center of gravity (CG), and centroid
> CM is the mass-weighted average position; CG is the point where resultant weight acts (coincides with CM in uniform $\mathbf{g}$); centroid is the purely geometric center (coincides with CM only for uniform density).

> [!question]- WET10. Rocket thrust ($F_{\text{th}}$)
> The forward reaction force $F_{\text{th}} = v_{\text{ex}}|dm/dt|$ generated by ejecting exhaust mass at relative speed $v_{\text{ex}}$, derived from a fixed-mass control-volume momentum balance without requiring external air.


## Theory check

> [!question]- WEC1. A $50\ \text{kg}$ crate is carried horizontally across a $12\ \text{m}$ warehouse floor at constant velocity. How much work does gravity do on the crate?
> Zero. Gravity acts vertically downward while displacement is horizontal ($\theta = 90^\circ$), so $W_g = mgs\cos 90^\circ = 0$.

> [!question]- WEC2. Why does $KE = \frac{1}{2}mv^2$ give the wrong answer in $\text{ft}\cdot\text{lb}_f$ if you plug in $m$ in $\text{lb}_m$ and $v$ in $\text{ft/s}$ directly?
> Because $\text{lb}_m\cdot\text{ft}^2/\text{s}^2$ is not $\text{ft}\cdot\text{lb}_f$; you must divide by $g_c = 32.174\ \text{lb}_m\cdot\text{ft}/(\text{lb}_f\cdot\text{s}^2)$ (or convert $m$ to slugs first), otherwise the result is too large by a factor of $32.174$.

> [!question]- WEC3. A truck of mass $4m$ at speed $v$ and a car of mass $m$ at speed $2v$ brake under identical constant friction forces. Which has larger momentum, and which stops in a longer distance?
> The truck has twice the momentum ($4mv$ vs. $2mv$), but both have identical kinetic energy ($2mv^2$), so by $Fs = K$ both stop in the exact same distance.

> [!question]- WEC4. Why is $W_{\text{ext}} = \frac{1}{2}k(x_2 - x_1)^2$ wrong when stretching a spring from a nonzero initial stretch $x_1$ to $x_2$?
> Because spring force $F = kx$ is not zero at $x_1$; integrating $kx\,dx$ from $x_1$ to $x_2$ gives the trapezoidal area $\frac{1}{2}k(x_2^2 - x_1^2)$, which is strictly larger than $\frac{1}{2}k(x_2 - x_1)^2$ whenever $x_1 > 0$.

> [!question]- WEC5. In a 1D elastic collision ($e = 1$) with a stationary target ($v_{2i} = 0$), what happens when $m_1 = m_2$, $m_1 < m_2$, and $m_1 > m_2$?
> For $m_1 = m_2$, body 1 stops and transfers all velocity to body 2; for $m_1 < m_2$, the lighter body rebounds backward ($v_{1f} < 0$); for $m_1 > m_2$, the heavier body continues forward slower while the lighter target shoots ahead faster ($v_{2f} > v_{1i}$).

> [!question]- WEC6. A ball strikes a smooth floor at $30^\circ$ measured from the normal with $e = 0.60$. Can you plug $\beta = 30^\circ$ directly into Capote's $e = \tan\theta\cot\beta$?
> No. Capote defines $\beta$ and $\theta$ from the surface, so $\beta = 90^\circ - 30^\circ = 60^\circ$. For angles measured from the normal ($\alpha_i, \alpha_r$), the ratio flips to $e = \tan\alpha_i\cot\alpha_r$.

> [!question]- WEC7. If a projectile shell explodes mid-flight, how does the explosion affect the trajectory of its center of mass before any fragment hits an obstacle?
> It does not affect $\mathbf{a}_{\text{cm}}$ or the CM trajectory at all. Explosion forces are internal and cancel in action-reaction pairs, so $\sum\mathbf{F}_{\text{ext}} = M\mathbf{a}_{\text{cm}}$ keeps the CM on the original parabolic path.

> [!question]- WEC8. Does a rocket need external air to push against in space, and why does its upward acceleration increase during a constant-thrust burn?
> No: thrust $F_{\text{th}} = v_{\text{ex}}|dm/dt|$ is a Newton's Third Law reaction against its own ejected exhaust gas. Acceleration $a = (F_{\text{th}} - mg)/m$ increases continuously because total mass $m$ drops as propellant burns.
