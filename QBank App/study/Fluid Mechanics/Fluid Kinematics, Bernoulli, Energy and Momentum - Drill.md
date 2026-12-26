---
type: drill-set
generated: drill_to_md
drill: fmech-fluid-kinematics-bernoulli-energy
area: Power and Industrial Plant Engineering (PIPE)
subject: Fluid Mechanics
semester: 3rd Year - 1st Semester
topic: "Fluid Kinematics, Bernoulli, Energy and Momentum"
companion: "[[Fluid Kinematics, Bernoulli, Energy and Momentum - Reviewer]]"
tags:
  - drill
---
# Fluid Kinematics, Bernoulli, Energy and Momentum - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Fluid Kinematics, Bernoulli, Energy and Momentum - Reviewer]].

## Formulas from memory

> [!question]- FK1F1. Material derivative for fluid particle acceleration $\vec{a}$ in Eulerian coordinates (and 1D along a streamline)
> $$\vec{a} = \frac{D\vec{V}}{Dt} = \frac{\partial\vec{V}}{\partial t} + (\vec{V}\cdot\nabla)\vec{V}$$ In 1D along a streamline: $a_s = \frac{\partial V}{\partial t} + V\frac{\partial V}{\partial s}$ (in $\text{m/s}^2$). The first term is local acceleration (zero if steady) and the second is convective acceleration (zero if uniform).

> [!question]- FK1F2. Normal acceleration $a_n$ and pressure gradient across a curved steady streamline (gravity ignored)
> $$a_n = \frac{V^2}{R}, \qquad \frac{\partial p}{\partial n} = \rho\frac{V^2}{R}$$ where $R$ is the radius of curvature (m) and pressure increases away from the center of curvature (Pa/m).

> [!question]- FK1F3. Steady continuity equation for compressible flow and for incompressible flow in a circular pipe
> Compressible: $$\dot{m} = \rho_1 A_1 V_1 = \rho_2 A_2 V_2$$ (kg/s). Incompressible: $$Q = A_1 V_1 = A_2 V_2 \implies D_1^2 V_1 = D_2^2 V_2$$ ($\text{m}^3/\text{s}$).

> [!question]- FK1F4. Unsteady continuity equation for the liquid level rate of change $dh/dt$ in a tank
> $$A_{\text{surface}}\frac{dh}{dt} = Q_{\text{in}} - Q_{\text{out}}$$ with $A_{\text{surface}}$ in $\text{m}^2$, $Q$ in $\text{m}^3/\text{s}$, and $dh/dt$ in m/s.

> [!question]- FK1F5. Bernoulli's equation in head form (m) and pressure form (Pa)
> Head form (m): $$\frac{p_1}{\gamma} + \frac{V_1^2}{2g} + z_1 = \frac{p_2}{\gamma} + \frac{V_2^2}{2g} + z_2$$ Pressure form (Pa): $$p_1 + \frac{1}{2}\rho V_1^2 + \rho g z_1 = p_2 + \frac{1}{2}\rho V_2^2 + \rho g z_2$$

> [!question]- FK1F6. Torricelli's theorem for a free jet from an open tank and from a pressurized tank
> Open tank: $$V = \sqrt{2gh}$$ Pressurized tank (surface gauge pressure $p_s$): $$V = \sqrt{2\left(gh + \frac{p_s}{\rho}\right)}$$ in m/s.

> [!question]- FK1F7. Incompressible stagnation pressure $p_0$ and Pitot tube velocity $V$
> $$p_0 = p + \frac{1}{2}\rho V^2, \qquad V = \sqrt{2g\,\Delta h} = \sqrt{\frac{2(p_0 - p)}{\rho}}$$ where $\Delta h$ is the Pitot column rise above static head (m).

> [!question]- FK1F8. General energy equation between sections 1 and 2 with pump head, turbine head, and head loss
> $$\frac{p_1}{\gamma} + \alpha_1\frac{V_1^2}{2g} + z_1 + h_p = \frac{p_2}{\gamma} + \alpha_2\frac{V_2^2}{2g} + z_2 + h_t + h_L$$ with every term in meters of the flowing fluid.

> [!question]- FK1F9. Pump and turbine water power $P_w$ and shaft (brake) power using efficiency
> Water power: $$P_w = \gamma Q h = \rho g Q h$$ (kW if $\gamma$ in $\text{kN/m}^3$, $Q$ in $\text{m}^3/\text{s}$, $h$ in m). Pump shaft input: $P_{\text{shaft}} = P_w / \eta_p$. Turbine shaft output: $P_{\text{shaft}} = \eta_t P_w$. Board conversion: $1\text{ hp} = 746\text{ W}$.

> [!question]- FK1F10. Force of a free jet on a stationary vane turning it through angle $\theta$ (and special cases for $90^\circ$ and $180^\circ$)
> $$F_x = \rho Q V(1 - \cos\theta), \qquad F_y = \rho Q V\sin\theta$$ Normal flat plate ($\theta = 90^\circ$): $F = \rho Q V = \rho A V^2$. Hemispherical vane ($\theta = 180^\circ$): $F = 2\rho Q V$.

> [!question]- FK1F11. Jet force on a single moving vane vs. a series of moving vanes, plus power carried in a free jet
> Single moving vane: $$F = \rho A(V - u)^2(1 - \cos\theta)$$ Series of vanes: $$F = \rho A V(V - u)(1 - \cos\theta)$$ Output power: $P = F u$. Jet power: $$P_{\text{jet}} = \frac{1}{2}\rho Q V^2 = \frac{1}{2}\rho A V^3$$

> [!question]- FK1F12. Moment-of-momentum torque equation, rotating sprinkler torque, and Euler turbomachine head
> Torque: $$T = \dot{m}(r_2 V_{t2} - r_1 V_{t1})$$ Sprinkler (jets perpendicular to arms): $$T = \rho Q r(V_r - \omega r), \quad \omega_{\text{free}} = \frac{V_r}{r}$$ Euler head: $$h = \frac{U_2 V_{t2} - U_1 V_{t1}}{g}$$ with $U = \omega r$.


## Problems with fresh numbers

### FK1P1

A cylindrical tank of diameter 1.6 m is filled by a pump supplying 0.100 $\text{m}^3/\text{s}$ of water while water drains through a 65-mm pipe at 5.0 m/s.

> [!question]- Part 1. Find the outflow rate $Q_{\text{out}}$ in $\text{m}^3/\text{s}$.
> **Hint**
>
> $Q_{\text{out}} = \frac{\pi}{4} d^2 V_{\text{out}}$ with $d$ in meters.
>
> **Work**
>
> $Q_{\text{out}} = \frac{\pi}{4}(0.065)^2(5.0) = 0.01659\text{ m}^3/\text{s}$
>
> **Answer:** $Q_out = 0.01659$ m^3/s

> [!question]- Part 2. Find the rate at which the water level rises, in m/h.
> **Hint**
>
> $dh/dt = (Q_{\text{in}} - Q_{\text{out}}) / A_{\text{tank}}$, then multiply by 3600 s/h.
>
> **Work**
>
> $A_{\text{tank}} = \frac{\pi}{4}(1.6)^2 = 2.0106\text{ m}^2$, $dh/dt = (0.100 - 0.01659)/2.0106 = 0.04148\text{ m/s} = 149.3\text{ m/h}$
>
> **Answer:** $dh/dt = 149.3$ m/h

### FK1P2

Air flows steadily through a converging duct whose diameter narrows from 0.22 m to 0.12 m. At the inlet, $\rho_1 = 1.8\text{ kg/m}^3$ and $V_1 = 20$ m/s. At the outlet, $\rho_2 = 1.1\text{ kg/m}^3$.

> [!question]- Part 1. Find the mass flow rate $\dot{m}$ in kg/s.
> **Hint**
>
> $\dot{m} = \rho_1 A_1 V_1$ with $A_1 = \frac{\pi}{4}D_1^2$.
>
> **Work**
>
> $A_1 = \frac{\pi}{4}(0.22)^2 = 0.03801\text{ m}^2$, $\dot{m} = (1.8)(0.03801)(20) = 1.368\text{ kg/s}$
>
> **Answer:** $m_dot = 1.368$ kg/s

> [!question]- Part 2. Find the exit velocity $V_2$ in m/s.
> **Hint**
>
> Mass flow is conserved: $V_2 = \dot{m} / (\rho_2 A_2)$.
>
> **Work**
>
> $A_2 = \frac{\pi}{4}(0.12)^2 = 0.01131\text{ m}^2$, $V_2 = 1.368 / ((1.1)(0.01131)) = 110.0\text{ m/s}$
>
> **Answer:** $V_2 = 110.0$ m/s

### FK1P3

A frictionless siphon of 40-mm diameter draws water ($\gamma = 9.81\text{ kN/m}^3$) from a large open tank. The outlet is 3.8 m below the tank water surface, and the summit of the pipe is 2.6 m above the tank water surface.

> [!question]- Part 1. Find the discharge velocity $V$ (m/s) and flow rate $Q$ (L/s).
> **Hint**
>
> Torricelli from tank surface to outlet: $V = \sqrt{2gh_2}$ and $Q = A V$.
>
> **Work**
>
> $V = \sqrt{2(9.81)(3.8)} = 8.63\text{ m/s}$; $Q = \frac{\pi}{4}(0.040)^2(8.63)(1000) = 10.85\text{ L/s}$
>
> **Answer:** $V = 8.635$ m/s; $Q = 10.85$ L/s

> [!question]- Part 2. Find the gauge pressure at the summit $p_s$ in kPa (include the negative sign).
> **Hint**
>
> Bernoulli from surface to summit: $0 = p_s/\gamma + V^2/(2g) + z_s$, with $V^2/(2g) = h_2$.
>
> **Work**
>
> $p_s = -\gamma(z_s + h_2) = -9.81(2.6 + 3.8) = -62.78\text{ kPa gauge}$
>
> **Answer:** $p_s = -62.78$ kPa

### FK1P4

A pump delivers 0.060 $\text{m}^3/\text{s}$ of water ($\gamma = 9.81\text{ kN/m}^3$). The suction gauge reads -20 kPa and the discharge gauge reads 280 kPa, with the discharge gauge 1.0 m higher than the suction gauge. Pipe diameters are 200 mm (suction) and 125 mm (discharge), and overall efficiency is 78%.

> [!question]- Part 1. Find the pump head $h_p$ in meters.
> **Hint**
>
> $h_p = (p_d - p_s)/\gamma + (V_d^2 - V_s^2)/(2g) + (z_d - z_s)$. Watch the minus sign on negative $p_s$.
>
> **Work**
>
> $V_s = 1.910\text{ m/s}$, $V_d = 4.889\text{ m/s}$; $h_p = \frac{ 280 - (-20)}{9.81} + \frac{ 4.889^2 - 1.910^2}{19.62} + 1.0 = 32.61\text{ m}$
>
> **Answer:** $h_p = 32.61$ m

> [!question]- Part 2. Find the water power $P_w$ (kW) and motor input power $P_m$ (hp, using 746 W/hp).
> **Hint**
>
> $P_w = \gamma Q h_p$; $P_m = P_w / \eta_p$; divide watts by 746 for hp.
>
> **Work**
>
> $P_w = 9.81(0.060)(32.61) = 19.20\text{ kW}$; $P_m = 19.20/(78/100) = 24.61\text{ kW} = 33.0\text{ hp}$
>
> **Answer:** $P_w = 19.20$ kW; $P_m = 32.99$ hp

### FK1P5

A 180-mm pipe carrying 0.025 $\text{m}^3/\text{s}$ of water ($\gamma = 9.81\text{ kN/m}^3$) reduces to 125 mm. Section 1 reads 420 kPa gauge, section 2 reads 320 kPa gauge, and section 2 is 1.5 m higher than section 1.

> [!question]- Part 1. Find the head loss $h_L$ between sections 1 and 2, in meters.
> **Hint**
>
> $h_L = (p_1 - p_2)/\gamma + (V_1^2 - V_2^2)/(2g) + (z_1 - z_2)$.
>
> **Work**
>
> $V_1 = 0.982\text{ m/s}$, $V_2 = 2.037\text{ m/s}$; $h_L = \frac{ 420 - 320}{9.81} + \frac{ 0.982^2 - 2.037^2}{19.62} - 1.5 = 8.531\text{ m}$
>
> **Answer:** $h_L = 8.531$ m

> [!question]- Part 2. Find the power dissipated by friction $P_L$ in kW.
> **Hint**
>
> $P_L = \gamma Q h_L$.
>
> **Work**
>
> $P_L = 9.81(0.025)(8.531) = 2.092\text{ kW}$
>
> **Answer:** $P_L = 2.092$ kW

### FK1P6

Water ($\rho = 1000\text{ kg/m}^3$) flows at 0.20 $\text{m}^3/\text{s}$ through a horizontal $90^\circ$ reducing bend from 350 mm (inlet along $+x$) to 175 mm (outlet along $+y$). The inlet gauge pressure is 320 kPa. Neglect friction losses.

> [!question]- Part 1. Find the outlet gauge pressure $p_2$ in kPa.
> **Hint**
>
> Horizontal Bernoulli: $p_2 = p_1 + \frac{1}{2}\rho(V_1^2 - V_2^2)$.
>
> **Work**
>
> $V_1 = 2.079\text{ m/s}$, $V_2 = 8.315\text{ m/s}$; $p_2 = 320 + 0.5(1000)(2.079^2 - 8.315^2)/1000 = 287.59\text{ kPa}$
>
> **Answer:** $p_2 = 287.6$ kPa

> [!question]- Part 2. Find the magnitude of the resultant force $F_R$ exerted by the fluid on the bend, in kN.
> **Hint**
>
> For a $90^\circ$ bend, $F_x = p_1 A_1 + \dot{m}V_1$ and $F_y = -(p_2 A_2 + \dot{m}V_2)$, so $F_R = \sqrt{F_x^2 + F_y^2}$.
>
> **Work**
>
> $F_x = 31.20\text{ kN}$, $|F_y| = 8.58\text{ kN}$; $F_R = \sqrt{ 31.20^2 + 8.58^2} = 32.36\text{ kN}$
>
> **Answer:** $F_R = 32.36$ kN

### FK1P7

A 35-mm water jet ($\rho = 1000\text{ kg/m}^3$) at 22.5 m/s strikes a frictionless vane that deflects the jet through 180 degrees while moving away from the nozzle at 14 m/s.

> [!question]- Part 1. Find the axial force $F_{\text{single}}$ on a single isolated moving vane, in N.
> **Hint**
>
> A single receding vane intercepts $\dot{m} = \rho A(V - u)$, giving $F = \rho A(V - u)^2(1 - \cos\theta)$.
>
> **Work**
>
> $A = 0.000962\text{ m}^2$, $1 - \cos(180^\circ) = 2.0000$; $F_{\text{single}} = 1000(0.000962)(22.5 - 14)^2(2.0000) = 139.0\text{ N}$
>
> **Answer:** $F_single = 139.0$ N

> [!question]- Part 2. For a series of vanes on a wheel, find the output power $P_{\text{series}}$ (kW) and hydraulic efficiency $\eta_{\text{series}}$ (%).
> **Hint**
>
> Series of vanes uses all jet flow: $F = \rho A V(V - u)(1 - \cos\theta)$, $P = F u$, and $\eta = P / (\frac{1}{2}\rho A V^3)$.
>
> **Work**
>
> $F_{\text{series}} = 368.0\text{ N}$, $P_{\text{series}} = 5.15\text{ kW}$, $P_{\text{jet}} = 5.48\text{ kW}$, $\eta = 94.0\%$
>
> **Answer:** $P_series = 5.152$ kW; $eta_series = 94.02$ %

### FK1P8

A centrifugal pump runs at 1450 rpm with an impeller outer radius of 0.140 m and zero inlet swirl ($V_{t1} = 0$). At the outlet, the absolute tangential velocity of the water is 60% of the blade tip speed $U_2$, and the pump delivers 0.025 $\text{m}^3/\text{s}$ of water ($\rho = 1000\text{ kg/m}^3$).

> [!question]- Part 1. Find the theoretical Euler head $h$ in meters.
> **Hint**
>
> $\omega = 2\pi N/60$, $U_2 = \omega r_2$, $V_{t2} = (\text{fraction}) U_2$, and $h = U_2 V_{t2}/g$.
>
> **Work**
>
> $\omega = 151.84\text{ rad/s}$, $U_2 = 21.26\text{ m/s}$, $V_{t2} = 12.75\text{ m/s}$; $h = (21.26)(12.75)/9.81 = 27.6\text{ m}$
>
> **Answer:** $h = 27.64$ m

> [!question]- Part 2. Find the shaft torque $T$ ($\text{N}\cdot\text{m}$) and theoretical power $P$ (kW).
> **Hint**
>
> $T = \rho Q r_2 V_{t2}$ and $P = T\omega = \gamma Q h$.
>
> **Work**
>
> $T = 1000(0.025)(0.140)(12.75) = 44.6\text{ N}\cdot\text{m}$; $P = T\omega/1000 = 6.78\text{ kW}$
>
> **Answer:** $T = 44.64$ N*m; $P = 6.779$ kW


## Terms

> [!question]- FK1T1. Lagrangian description vs. Eulerian description
> Lagrangian follows an individual fluid particle (a fixed mass/system) through space and time. Eulerian watches fixed points in space and records velocity and pressure fields; it is the standard view for pipes, nozzles, and turbomachines.

> [!question]- FK1T2. Local acceleration vs. convective acceleration
> Local acceleration ($\partial\vec{V}/\partial t$) is the time rate of change of velocity at a fixed point (zero in steady flow). Convective acceleration ($(\vec{V}\cdot\nabla)\vec{V}$) is the velocity change as a particle moves to a location with a different velocity (zero in uniform flow).

> [!question]- FK1T3. Streamline, pathline, and streakline
> A streamline is tangent to velocity everywhere at one instant; a pathline is the trajectory of one particle over time; a streakline is the instantaneous locus of all particles that passed through a fixed point (such as smoke from a chimney). All three coincide in steady flow.

> [!question]- FK1T4. Control volume (CV) and Reynolds transport theorem (RTT)
> A control volume is a fixed (or moving) region in space bounded by a control surface crossed by fluid. The RTT converts a system law into a control-volume balance: rate of change for the system equals storage inside the CV plus net flux out across the control surface.

> [!question]- FK1T5. Ideal (perfect) fluid
> A fluid assumed to have zero viscosity (no friction) and constant density (incompressible). Bernoulli's equation is the mechanical energy equation of an ideal fluid.

> [!question]- FK1T6. Hydraulic radius ($R_H$) and hydraulic diameter ($D_h$)
> Hydraulic radius is $R_H = A / P_{\text{wet}}$ (flow area divided by wetted perimeter). Hydraulic diameter is $D_h = 4 R_H = 4A / P_{\text{wet}}$, which replaces $D$ in the Reynolds number for non-circular ducts (for a full circle, $R_H = D/4$ and $D_h = D$).

> [!question]- FK1T7. Static, dynamic, and stagnation pressure
> Static pressure $p$ is the pressure of the moving fluid (read by a flush wall tap or piezometer). Dynamic pressure $q = \frac{1}{2}\rho V^2$ is the pressure equivalent of kinetic energy. Stagnation pressure $p_0 = p + \frac{1}{2}\rho V^2$ is the pressure where fluid is brought to rest isentropically (read by a Pitot tube).

> [!question]- FK1T8. Energy grade line (EGL) and hydraulic grade line (HGL)
> The EGL plots total head $p/\gamma + V^2/(2g) + z$ above a datum. The HGL plots piezometric head $p/\gamma + z$ (the level water rises in a piezometer) and always lies one velocity head $V^2/(2g)$ below the EGL.

> [!question]- FK1T9. Kinetic energy correction factor ($\alpha$)
> The ratio of true kinetic energy flux across a section to that calculated from the mean velocity: $\alpha = \frac{1}{A}\int (u/V)^3\,dA$. It equals $2.0$ for laminar pipe flow, about $1.05$ for turbulent pipe flow, and is taken as $1.0$ on the board unless stated.

> [!question]- FK1T10. Propulsive efficiency ($\eta_p$)
> The ratio of useful thrust power $T V_b$ to total mechanical power imparted to the fluid (thrust power plus wake kinetic energy loss): $\eta_p = 2V_b / (V_b + V_e)$ when intake speed equals vehicle speed $V_b$.


## Theory check

> [!question]- FK1C1. Can a fluid particle accelerate in a steady flow? Explain with an example.
> Yes. Steady means local acceleration $\partial\vec{V}/\partial t = 0$ at fixed points, but a particle still has convective acceleration $V\,dV/ds$ whenever it moves into a region of different velocity, such as water speeding up through a converging nozzle at constant discharge.

> [!question]- FK1C2. What four conditions must hold for Bernoulli's equation, and why does it fail across a sudden expansion?
> The flow must be steady, incompressible ($Ma < 0.3$ for gases), frictionless (inviscid), and evaluated along a single streamline (or in irrotational flow) with no shaft work or heat transfer. Across a sudden expansion, turbulent eddies dissipate mechanical energy so the frictionless condition fails.

> [!question]- FK1C3. In a siphon, what controls the discharge velocity and what limits the height of the summit?
> The vertical drop from the upstream free surface to the outlet sets $V = \sqrt{2gh_2}$; the summit height has no effect on ideal speed. The summit height is limited by cavitation: pressure at the summit equals $-\gamma(z_s + V^2/2g)$ gauge and must stay above the liquid's vapor pressure.

> [!question]- FK1C4. How do the EGL and HGL behave across a pump in a constant-diameter pipe, and what does it mean when the HGL drops below the pipe centerline?
> Both lines jump upward by the pump head $h_p$ with their vertical gap $V^2/(2g)$ unchanged, then slope downward in the flow direction due to friction. Whenever the HGL falls below the pipe centerline, the gauge pressure inside the pipe is negative (sub-atmospheric vacuum).

> [!question]- FK1C5. Why is the force on a stationary $180^\circ$ vane twice that on a flat normal plate, and why is jet power not equal to $F \cdot V$?
> A normal plate destroys axial momentum (change from $+\dot{m}V$ to $0$, giving $F = \rho A V^2$), whereas a $180^\circ$ vane reverses it (from $+\dot{m}V$ to $-\dot{m}V$, giving $2\rho A V^2$). Jet power is the kinetic energy rate $\frac{1}{2}\dot{m}V^2 = \frac{1}{2}\rho A V^3$, which carries the $1/2$ factor that force does not.

> [!question]- FK1C6. Why is the force on a single moving vane proportional to $(V - u)^2$ while a series of vanes is proportional to $V(V - u)$? What speed ratios maximize power?
> A single receding vane outruns part of the jet, so both the intercepted mass flow $\rho A(V - u)$ and the relative momentum change depend on $(V - u)$; its power peaks at $u = V/3$. A series of vanes (Pelton wheel) intercepts the full jet $\rho A V$, leaving one factor of $(V - u)$; its power peaks at $u = V/2$.

> [!question]- FK1C7. In a water pipe bend, which force term usually dominates ($pA$ or $\dot{m}V$), and how is the force on the pipe related to the force on the fluid?
> At normal water pipe pressures, the pressure-area terms $pA$ are usually several times larger than the momentum flux terms $\dot{m}V$. The momentum equation yields the wall reaction $\vec{R}$ on the fluid; the force of the fluid on the pipe (carried by thrust blocks or bolts) is equal and opposite, $-\vec{R}$.

> [!question]- FK1C8. For a frictionless rotating lawn sprinkler, at what angular speed is torque zero and at what speed is power maximum?
> Torque $T = \rho Q r(V_r - \omega r)$ drops linearly to zero at the free-running speed $\omega_{\text{free}} = V_r / r$, where the absolute tangential velocity of the leaving jet is zero (power is also zero there). Power $P = T\omega$ is a parabola peaking at half the free-running speed, $\omega = V_r / (2r)$.
