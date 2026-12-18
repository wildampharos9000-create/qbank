---
type: reading-pack
area: Power and Industrial Plant Engineering
subject: Fluid Mechanics
topic: "Fluid flow & energy equations"
subtopic:
  - "Jets, momentum & forces"
  - "Continuity & Bernoulli"
board-subject: PIPE
status: unread
needs:
  - "[[Fluid Kinematics, Bernoulli, Energy and Momentum]]"
---

# Linear and Angular Momentum in Control Volumes (Jets, Vanes, and Pipe Bends)

> [!abstract] Overview
> This pack builds the full control-volume linear and angular momentum toolkit for the PIPE board exam. Building on the Reynolds Transport Theorem and introductory examples in [[Fluid Kinematics, Bernoulli, Energy and Momentum]], it covers momentum-flux correction ($\beta$), Borda-Carnot sudden expansions, vertical oblique reducing bends, multi-port wyes, converging nozzles, stationary inclined plates and curved vanes, single vs. series moving vanes (Pelton buckets), accelerating control volumes, open-channel sluice gates, rotating sprinklers, and the Euler turbomachine equation that feeds into [[Turbomachinery Fundamentals]], [[Hydraulic Turbines]], and [[Pumps]].

A cast-iron elbow in an underground water main sits inside a poured concrete thrust block because pressurized water turning a corner pushes outward with tens of kilonewtons of force. A firefighter leans hard into a converging nozzle because accelerating water out of the tip kicks backward on the hose, while the flange bolts behind the nozzle pull in tension to keep the tip from flying forward. A Pelton wheel turns a mountain stream into shaft power by reversing a high-speed jet inside curved buckets, and a lawn sprinkler spins without a motor because water leaves its angled nozzles with tangential momentum.

Every one of those devices obeys Newton's second law applied to a control volume. In [[Fluid Kinematics, Bernoulli, Energy and Momentum]], you saw the Reynolds Transport Theorem, basic linear momentum on a horizontal $90^\circ$ bend and a stationary flat plate, and a short preview of moment of momentum. Here we extend that foundation to vertical oblique bends, multi-port junctions, moving and accelerating hardware, sluice gates, rotating sprinklers, and pump impellers.

## 1. Control volume momentum and sudden expansions

### Physical meaning and gauge pressure invariance

Newton's second law states that the net external force acting on a fixed mass of fluid equals the time rate of change of its linear momentum. Because tracking individual fluid particles through a pipe bend or turbine casing is impractical, we wrap a stationary **control volume (CV)** around the fluid inside the hardware and apply the Reynolds Transport Theorem.[^1]

$$\sum \mathbf{F} = \frac{\partial}{\partial t}\int_{\text{CV}} \rho \mathbf{V}\,d\mathcal{V} + \int_{\text{CS}} \rho \mathbf{V}(\mathbf{V}\cdot\mathbf{n})\,dA$$

For steady flow, the unsteady storage term inside the control volume vanishes. When fluid enters and leaves through discrete inlets and outlets with uniform velocity across each cross-section, the surface integral reduces to a sum over ports:

$$\sum \mathbf{F} = \sum_{\text{out}} \dot{m}\mathbf{V} - \sum_{\text{in}} \dot{m}\mathbf{V}$$

The left-hand side $\sum \mathbf{F}$ includes every external force acting **on the fluid inside the control volume**:

1. **Pressure forces** at cut flow boundaries ($pA$, always pointing **into** the control volume, perpendicular to the cut face).
2. **Body force** (the weight $\mathbf{W} = \gamma \mathcal{V}$ of the fluid enclosed inside the control volume, directed downward).
3. **Reaction force** $\mathbf{R}$ exerted by the solid walls, vanes, gates, or anchor bolts **on the fluid**.

Once you solve for $\mathbf{R}$, Newton's third law gives the force exerted **by the fluid on the structure**:

$$\mathbf{F}_{\text{on structure}} = -\mathbf{R}$$

A uniform atmospheric pressure $p_{\text{atm}}$ acting over the entire closed control surface integrates to zero ($\oint p_{\text{atm}}\,\mathbf{n}\,dA = \mathbf{0}$). You can therefore subtract $p_{\text{atm}}$ everywhere and use **gauge pressure** on every cut face. At any open-air exit (a free jet or a nozzle discharging to atmosphere), the gauge pressure is zero and drops out of the force sum.

![[cv-mom-01-control-volume-forces.webp|520]]
*Figure 1. (a) Free-body and momentum-flux diagram of a stationary control volume with inward gauge pressure forces, enclosed fluid weight, and wall-on-fluid reaction $\mathbf{R}$. (b) Sudden pipe expansion (Borda-Carnot) control volume linking linear momentum to mechanical energy head loss.*

> [!tip] Quick fact
> Always draw the control volume around the **fluid**, not the metal pipe. Pressure forces always push **into** the fluid across cut openings, and gauge pressure equals zero at any opening exposed to the atmosphere.

### Momentum-flux correction factor $\beta$

Real pipe flow is not uniform across the cross-section; friction slows the fluid to zero at the wall and speeds up the core. Because momentum flux integrates $v^2\,dA$ across the area, replacing the true profile $v(r)$ with the area-averaged velocity $V = Q/A$ underestimates the momentum flux. We account for this with the dimensionless **momentum-flux correction factor** $\beta$.[^2]

$$\beta = \frac{1}{A}\int_A \left(\frac{v}{V}\right)^2 dA \ge 1$$

The steady one-dimensional momentum equation then becomes:

$$\sum \mathbf{F} = \sum_{\text{out}} \beta \dot{m}\mathbf{V} - \sum_{\text{in}} \beta \dot{m}\mathbf{V}$$

Standard reference values for circular pipe flow are:

| Flow regime | Velocity profile | $\beta$ | Typical board-exam treatment |
| :--- | :--- | :---: | :--- |
| Uniform (ideal plug flow) | $v = V$ | $1.00$ | Default unless stated otherwise |
| Fully developed turbulent pipe flow | $v/v_{\max} = (1 - r/R)^{1/7}$ | $1.02$ | Usually approximated as $1.00$ |
| Fully developed laminar (Poiseuille) | $v/v_{\max} = 1 - (r/R)^2$ | $4/3 \approx 1.333$ | Must be included if laminar is specified |

### Borda-Carnot sudden expansion

A sudden enlargement from diameter $D_1$ to $D_2$ (Figure 1b) shows why linear momentum and the energy equation are distinct tools. Right after the step, separated eddies form in the annular corner. Experiments confirm that the pressure acting on the vertical step face equals the upstream pressure $p_1$, so the total upstream pressure force across the full downstream area $A_2$ is $p_1 A_2$. Neglecting wall shear over the short mixing length and assuming $\beta \approx 1$:

$$p_1 A_2 - p_2 A_2 = \dot{m}(V_2 - V_1) = \rho A_2 V_2 (V_2 - V_1)$$

Dividing by $A_2$ gives the actual pressure rise across the expansion:

$$p_2 - p_1 = \rho V_2 (V_1 - V_2)$$

Now apply the steady-flow energy equation between sections 1 and 2 (horizontal pipe, $\alpha \approx 1$) to find the head loss $h_L$:

$$h_L = \frac{p_1 - p_2}{\gamma} + \frac{V_1^2 - V_2^2}{2g} = -\frac{V_2(V_1 - V_2)}{g} + \frac{(V_1 - V_2)(V_1 + V_2)}{2g} = \frac{(V_1 - V_2)^2}{2g}$$

This is the **Borda-Carnot head loss** used in [[Pipe Flow, Losses and Networks]] for sudden pipe expansions. Linear momentum solves for the pressure recovery directly even though turbulent eddies dissipate mechanical energy; the energy equation then measures how much head was lost.

> [!example] Example 1: Momentum-flux correction factor and Borda-Carnot sudden expansion
> **(a)** Water ($\rho = 1000\text{ kg/m}^3$) flows at $Q = 0.015\text{ m}^3/\text{s}$ through a $D = 100\text{ mm}$ pipe. Compute the momentum flux $\beta \dot{m} V$ for uniform flow ($\beta = 1.00$), turbulent flow ($\beta = 1.02$), and laminar flow ($\beta = 4/3$).
> **(b)** Water flows at $Q = 0.080\text{ m}^3/\text{s}$ through a horizontal sudden expansion from $D_1 = 150\text{ mm}$ to $D_2 = 300\text{ mm}$. If the upstream pressure is $p_1 = 180\text{ kPa}$ gauge and $\beta \approx 1$, determine the downstream pressure $p_2$ and verify the head loss $h_L$.
>
> **Solution:**
>
> **Part (a):** Start with the pipe area, average velocity, and mass flow rate:
> $$A = \frac{\pi}{4}(0.100\text{ m})^2 = 0.007854\text{ m}^2$$
> $$V = \frac{Q}{A} = \frac{0.015\text{ m}^3/\text{s}}{0.007854\text{ m}^2} = 1.9099\text{ m/s}$$
> $$\dot{m} = \rho Q = (1000\text{ kg/m}^3)(0.015\text{ m}^3/\text{s}) = 15.00\text{ kg/s}$$
>
> Multiply $\dot{m}V$ by each value of $\beta$:
> $$\dot{m}V = (15.00\text{ kg/s})(1.9099\text{ m/s}) = 28.65\text{ N}$$
> $$(\beta\dot{m}V)_{\text{turb}} = (1.02)(28.65\text{ N}) = 29.22\text{ N}$$
> $$(\beta\dot{m}V)_{\text{lam}} = \left(\frac{4}{3}\right)(28.65\text{ N}) = 38.20\text{ N}$$
>
> **Part (b):** Determine the inlet and outlet flow velocities across the sudden expansion:
> $$A_1 = \frac{\pi}{4}(0.150\text{ m})^2 = 0.017671\text{ m}^2, \qquad A_2 = \frac{\pi}{4}(0.300\text{ m})^2 = 0.070686\text{ m}^2$$
> $$V_1 = \frac{0.080\text{ m}^3/\text{s}}{0.017671\text{ m}^2} = 4.5271\text{ m/s}, \qquad V_2 = \frac{0.080\text{ m}^3/\text{s}}{0.070686\text{ m}^2} = 1.1318\text{ m/s}$$
> $$\dot{m} = (1000\text{ kg/m}^3)(0.080\text{ m}^3/\text{s}) = 80.00\text{ kg/s}$$
>
> From the sudden-expansion momentum equation:
> $$\Delta p = p_2 - p_1 = \rho V_2(V_1 - V_2) = (1000\text{ kg/m}^3)(1.1318\text{ m/s})(4.5271 - 1.1318)\text{ m/s} = 3843\text{ Pa} = 3.843\text{ kPa}$$
> $$p_2 = 180\text{ kPa} + 3.843\text{ kPa} = 183.84\text{ kPa}\text{ gauge}$$
>
> Check the head loss from the energy equation against the Borda-Carnot formula ($g = 9.81\text{ m/s}^2$, $\gamma = 9810\text{ N/m}^3$):
> $$h_L = -\frac{\Delta p}{\gamma} + \frac{V_1^2 - V_2^2}{2g} = -\frac{3843\text{ Pa}}{9810\text{ N/m}^3} + \frac{(4.5271)^2 - (1.1318)^2}{2(9.81\text{ m/s}^2)} = -0.3917\text{ m} + 0.9793\text{ m} = 0.5876\text{ m}$$
> $$h_{L,\text{BC}} = \frac{(V_1 - V_2)^2}{2g} = \frac{(4.5271 - 1.1318)^2}{2(9.81\text{ m/s}^2)} = 0.5876\text{ m}$$
>
> > [!success] Answer
> > **(a)** Momentum flux is **$28.65\text{ N}$** (uniform), **$29.22\text{ N}$** (turbulent), and **$38.20\text{ N}$** (laminar).
> > **(b)** Downstream pressure **$p_2 = 183.84\text{ kPa}$ gauge** ($\Delta p = +3.843\text{ kPa}$); head loss **$h_L = 0.5876\text{ m}$**, which agrees with the Borda-Carnot equation to four significant figures.

## 2. Oblique pipe bends and multi-port junctions

### General vertical reducing bend

In real plant piping, bends are rarely horizontal $90^\circ$ elbows of constant diameter. Suppose a reducing bend turns the flow through an arbitrary angle $\theta$ measured counterclockwise from the $+x$ inlet direction, in a **vertical plane** where the outlet sits at an elevation $\Delta z = z_2 - z_1$ above the inlet and friction causes a head loss $h_L$.

![[cv-mom-02-oblique-bend-tee.webp|520]]
*Figure 2. (a) Vertical $135^\circ$ reducing bend with inward gauge pressure forces $p_1 A_1$ and $p_2 A_2$, fluid weight $W$, and wall-on-fluid reactions $R_x, R_y$. (b) Horizontal reducing wye manifold with three cut ports.*

Follow a fixed three-step sequence so you never lose a sign:

1. **Continuity and energy:** Compute $V_1 = Q/A_1$ and $V_2 = Q/A_2$. Solve the energy equation for the unknown outlet gauge pressure $p_2$:
   $$\frac{p_2}{\gamma} = \frac{p_1}{\gamma} + \frac{V_1^2 - V_2^2}{2g} - (z_2 - z_1) - h_L$$
2. **Resolve pressures and velocities:** The outlet velocity points along angle $\theta$, so $V_{2x} = V_2\cos\theta$ and $V_{2y} = V_2\sin\theta$. Because the outlet pressure force $p_2 A_2$ pushes **into** the control volume, it points directly opposite $\mathbf{V}_2$:
   $$F_{p2,x} = -p_2 A_2 \cos\theta, \qquad F_{p2,y} = -p_2 A_2 \sin\theta$$
   Check the sign when $\theta = 135^\circ$: $\cos 135^\circ = -0.7071$, so $-p_2 A_2 \cos 135^\circ = +0.7071\,p_2 A_2$ (pointing in $+x$, into the bend), while $-p_2 A_2 \sin 135^\circ = -0.7071\,p_2 A_2$ (pointing in $-y$, downward into the bend).
3. **Component momentum equations (wall on fluid):**
   $$p_1 A_1 - p_2 A_2 \cos\theta + R_x = \dot{m}(V_2\cos\theta - V_1)$$
   $$-p_2 A_2 \sin\theta - W + R_y = \dot{m}(V_2\sin\theta - 0)$$
   Here $W = \gamma \mathcal{V}$ is the weight of the fluid inside the bend. Finally, flip the signs to obtain the force **of the fluid on the bend**: $F_x = -R_x$ and $F_y = -R_y$.

> [!example] Example 2: Vertical $135^\circ$ reducing bend with weight and head loss
> Water ($\rho = 1000\text{ kg/m}^3$, $\gamma = 9810\text{ N/m}^3$) flows at $Q = 0.250\text{ m}^3/\text{s}$ into a vertical reducing bend that turns the flow through $\theta = 135^\circ$ upward and back toward the $-x$ direction. The inlet diameter is $D_1 = 350\text{ mm}$ at $p_1 = 280\text{ kPa}$ gauge, and the outlet diameter is $D_2 = 200\text{ mm}$ at an elevation $\Delta z = 1.20\text{ m}$ above the inlet. The head loss through the bend is $h_L = 0.45\text{ m}$, and the enclosed water volume is $\mathcal{V} = 0.14\text{ m}^3$. Find the magnitude and direction of the resultant force exerted by the water on the bend.
>
> **Solution:**
>
> Find the cross-sectional areas and mean speeds at both flanges:
> $$A_1 = \frac{\pi}{4}(0.350\text{ m})^2 = 0.096211\text{ m}^2, \qquad A_2 = \frac{\pi}{4}(0.200\text{ m})^2 = 0.031416\text{ m}^2$$
> $$V_1 = \frac{0.250\text{ m}^3/\text{s}}{0.096211\text{ m}^2} = 2.5984\text{ m/s}, \qquad V_2 = \frac{0.250\text{ m}^3/\text{s}}{0.031416\text{ m}^2} = 7.9577\text{ m/s}$$
> $$\dot{m} = (1000\text{ kg/m}^3)(0.250\text{ m}^3/\text{s}) = 250.0\text{ kg/s}$$
>
> Find $p_2$ from the steady-flow energy equation:
> $$p_2 = p_1 + \frac{1}{2}\rho(V_1^2 - V_2^2) - \gamma(\Delta z + h_L)$$
> $$p_2 = 280\,000\text{ Pa} + \frac{1}{2}(1000\text{ kg/m}^3)\left[(2.5984)^2 - (7.9577)^2\right]\text{ m}^2/\text{s}^2 - (9810\text{ N/m}^3)(1.20 + 0.45)\text{ m}$$
> $$p_2 = 280\,000 - 28\,287 - 16\,187 = 235\,526\text{ Pa} = 235.53\text{ kPa}\text{ gauge}$$
>
> Evaluate the pressure forces and fluid weight:
> $$p_1 A_1 = (280\,000\text{ Pa})(0.096211\text{ m}^2) = 26.939\text{ kN}$$
> $$p_2 A_2 = (235\,526\text{ Pa})(0.031416\text{ m}^2) = 7.399\text{ kN}$$
> $$W = \gamma \mathcal{V} = (9810\text{ N/m}^3)(0.14\text{ m}^3) = 1.3734\text{ kN}$$
>
> Resolve outlet velocity and pressure components at $\theta = 135^\circ$ ($\cos 135^\circ = -0.70711$, $\sin 135^\circ = +0.70711$):
> $$V_{2x} = (7.9577\text{ m/s})(-0.70711) = -5.6270\text{ m/s}, \qquad V_{2y} = (7.9577\text{ m/s})(+0.70711) = +5.6270\text{ m/s}$$
> $$p_2 A_2 \cos 135^\circ = -5.232\text{ kN}, \qquad p_2 A_2 \sin 135^\circ = +5.232\text{ kN}$$
>
> Apply linear momentum in $x$ and $y$ to solve for the wall-on-fluid reactions $R_x$ and $R_y$:
> $$\dot{m}(V_{2x} - V_1) = (250.0\text{ kg/s})(-5.6270 - 2.5984)\text{ m/s} = -2056.4\text{ N} = -2.0564\text{ kN}$$
> $$26.939\text{ kN} - (-5.232\text{ kN}) + R_x = -2.0564\text{ kN} \implies R_x = -34.23\text{ kN}$$
>
> $$\dot{m}(V_{2y} - 0) = (250.0\text{ kg/s})(5.6270\text{ m/s}) = 1406.7\text{ N} = 1.4067\text{ kN}$$
> $$-5.232\text{ kN} - 1.3734\text{ kN} + R_y = 1.4067\text{ kN} \implies R_y = +8.01\text{ kN}$$
>
> Reverse the signs to get the force exerted **by the water on the bend**:
> $$F_x = -R_x = +34.23\text{ kN}, \qquad F_y = -R_y = -8.01\text{ kN}$$
> $$F = \sqrt{(34.23)^2 + (-8.01)^2} = 35.15\text{ kN}, \qquad \alpha = \tan^{-1}\!\left(\frac{-8.01}{34.23}\right) = -13.17^\circ$$
>
> > [!success] Answer
> > The water exerts **$F = 35.15\text{ kN}$** on the bend ($F_x = +34.23\text{ kN}$, $F_y = -8.01\text{ kN}$), directed **$13.17^\circ$ below the $+x$-axis**. Notice how the pressure forces ($26.94\text{ kN}$ and $5.23\text{ kN}$) dominate the momentum-change term ($2.06\text{ kN}$).

### Multi-port junctions (wyes and tees)

For a horizontal manifold with one inlet (port 1) and two outlets (ports 2 and 3, Figure 2b), continuity requires $Q_1 = Q_2 + Q_3$ (or $\dot{m}_1 = \dot{m}_2 + \dot{m}_3$). Without head loss, Bernoulli applies along each streamline independently to give $p_2$ from $V_1, V_2$ and $p_3$ from $V_1, V_3$. The momentum equations sum over every outlet minus every inlet:

$$\sum F_x = \dot{m}_2 V_{2x} + \dot{m}_3 V_{3x} - \dot{m}_1 V_{1x}$$
$$\sum F_y = \dot{m}_2 V_{2y} + \dot{m}_3 V_{3y} - \dot{m}_1 V_{1y}$$

> [!example] Example 3: Horizontal reducing wye manifold
> Water ($\rho = 1000\text{ kg/m}^3$) enters a horizontal reducing wye at port 1 with $D_1 = 250\text{ mm}$, $Q_1 = 0.180\text{ m}^3/\text{s}$, and $p_1 = 220\text{ kPa}$ gauge. It leaves straight ahead through port 2 ($D_2 = 150\text{ mm}$, $Q_2 = 0.100\text{ m}^3/\text{s}$) and through branch port 3 ($D_3 = 125\text{ mm}$, $Q_3 = 0.080\text{ m}^3/\text{s}$) angled at $60^\circ$ counterclockwise from $+x$. Neglecting friction losses, find the horizontal force exerted by the water on the wye.
>
> **Solution:**
>
> Calculate the port cross-sections and flow speeds:
> $$A_1 = \frac{\pi}{4}(0.250\text{ m})^2 = 0.049087\text{ m}^2, \quad A_2 = \frac{\pi}{4}(0.150\text{ m})^2 = 0.017671\text{ m}^2, \quad A_3 = \frac{\pi}{4}(0.125\text{ m})^2 = 0.012272\text{ m}^2$$
> $$V_1 = \frac{0.180}{0.049087} = 3.6669\text{ m/s}, \quad V_2 = \frac{0.100}{0.017671} = 5.6588\text{ m/s}, \quad V_3 = \frac{0.080}{0.012272} = 6.5190\text{ m/s}$$
> $$\dot{m}_1 = 180.0\text{ kg/s}, \quad \dot{m}_2 = 100.0\text{ kg/s}, \quad \dot{m}_3 = 80.0\text{ kg/s}$$
>
> Apply Bernoulli (horizontal, frictionless) from port 1 to port 2 and from port 1 to port 3:
> $$p_2 = 220\,000 + \frac{1}{2}(1000)\left[(3.6669)^2 - (5.6588)^2\right] = 210\,712\text{ Pa} = 210.71\text{ kPa}$$
> $$p_3 = 220\,000 + \frac{1}{2}(1000)\left[(3.6669)^2 - (6.5190)^2\right] = 205\,475\text{ Pa} = 205.48\text{ kPa}$$
>
> Compute inward pressure forces at each cut face:
> $$p_1 A_1 = (220\,000)(0.049087) = 10.799\text{ kN}$$
> $$p_2 A_2 = (210\,712)(0.017671) = 3.724\text{ kN}$$
> $$p_3 A_3 = (205\,475)(0.012272) = 2.522\text{ kN}$$
>
> Write the $x$- and $y$-momentum equations for the wall-on-fluid reactions $R_x$ and $R_y$:
> $$p_1 A_1 - p_2 A_2 - p_3 A_3\cos 60^\circ + R_x = \dot{m}_2 V_2 + \dot{m}_3 V_3\cos 60^\circ - \dot{m}_1 V_1$$
> $$10.799 - 3.724 - (2.522)(0.500) + R_x = (100.0)(5.6588)\times 10^{-3} + (80.0)(6.5190)(0.500)\times 10^{-3} - (180.0)(3.6669)\times 10^{-3}$$
> $$5.814\text{ kN} + R_x = 0.5659 + 0.2608 - 0.6600 = +0.1666\text{ kN} \implies R_x = -5.648\text{ kN}$$
>
> $$-p_3 A_3\sin 60^\circ + R_y = \dot{m}_3 V_3\sin 60^\circ$$
> $$-(2.522)(0.86603) + R_y = (80.0)(6.5190)(0.86603)\times 10^{-3} = +0.4516\text{ kN}$$
> $$-2.184\text{ kN} + R_y = +0.4516\text{ kN} \implies R_y = +2.635\text{ kN}$$
>
> Reverse signs for the force exerted by the water on the wye:
> $$F_x = +5.65\text{ kN}, \qquad F_y = -2.64\text{ kN}$$
> $$F = \sqrt{(5.648)^2 + (-2.635)^2} = 6.23\text{ kN}, \qquad \alpha = \tan^{-1}\!\left(\frac{-2.635}{5.648}\right) = -25.01^\circ$$
>
> > [!success] Answer
> > The water pushes on the wye with **$F = 6.23\text{ kN}$** ($F_x = +5.65\text{ kN}$, $F_y = -2.64\text{ kN}$), directed **$25.01^\circ$ below the $+x$-axis**.

### Converging nozzles and flange bolt tension

A converging nozzle attached to a fire hose discharges to atmospheric pressure ($p_2 = 0$ gauge). The horizontal momentum equation on the fluid inside the nozzle is:

$$p_1 A_1 + R_x = \dot{m}(V_2 - V_1) \implies F_{\text{on nozzle}} = -R_x = p_1 A_1 - \dot{m}(V_2 - V_1)$$

Substitute $p_1 = \frac{1}{2}\rho(V_2^2 - V_1^2)$ from Bernoulli (horizontal, frictionless) and $\dot{m} = \rho A_1 V_1$:

$$F_{\text{on nozzle}} = \frac{1}{2}\rho A_1 (V_2^2 - V_1^2) - \rho A_1 V_1 (V_2 - V_1) = \frac{1}{2}\rho A_1 (V_2 - V_1)^2 > 0$$

Because $(V_2 - V_1)^2$ is always positive, the water pushes the nozzle **downstream** and puts the flange bolts in **tension**. Why does a firefighter still feel a **backward** kick? Because the flange tension pulls the hose forward while the hose-coupling pressure force $p_1 A_1$ pushes the hose backward; the net reaction on the nozzle-plus-bend assembly that turns the hose is $-\dot{m}V_2$ (a backward thrust of $\rho Q V_2$ on the firefighter's hands, as seen in ALCO Fluid Mechanics No. 24[^3]).

> [!example] Example 4: Fire-hose nozzle power and flange bolt tension
> A fire hose of diameter $D_1 = 75\text{ mm}$ tapers to a nozzle of exit diameter $D_2 = 25\text{ mm}$ discharging water ($\rho = 1000\text{ kg/m}^3$) to the atmosphere. Neglect friction inside the nozzle.
> **(a)** In a low-flow test matching PIPE Reviewer Day 5, Example 17[^4], the water velocity in the hose is $V_1 = 0.5\text{ m/s}$. Find the jet velocity $V_2$ and the kinetic power of the exiting jet.
> **(b)** Under full firefighting flow, the hose velocity increases to $V_1 = 3.2\text{ m/s}$. Find the inlet gauge pressure $p_1$, the axial tension carried by the nozzle flange bolts, and the jet power.
>
> **Solution:**
>
> **Part (a):** By continuity, $V_2 = V_1(D_1/D_2)^2$:
> $$V_2 = (0.5\text{ m/s})\left(\frac{75\text{ mm}}{25\text{ mm}}\right)^2 = (0.5)(9) = 4.50\text{ m/s}$$
> $$A_1 = \frac{\pi}{4}(0.075\text{ m})^2 = 0.0044179\text{ m}^2, \qquad Q = A_1 V_1 = (0.0044179\text{ m}^2)(0.5\text{ m/s}) = 0.0022089\text{ m}^3/\text{s}$$
> $$P_{\text{jet}} = \frac{1}{2}\rho Q V_2^2 = \frac{1}{2}(1000\text{ kg/m}^3)(0.0022089\text{ m}^3/\text{s})(4.50\text{ m/s})^2 = 22.36\text{ W}$$
>
> **Part (b):** At $V_1 = 3.2\text{ m/s}$:
> $$V_2 = (3.2\text{ m/s})(9) = 28.80\text{ m/s}$$
> $$Q = A_1 V_1 = (0.0044179\text{ m}^2)(3.2\text{ m/s}) = 0.014137\text{ m}^3/\text{s}, \qquad \dot{m} = 14.137\text{ kg/s}$$
>
> From Bernoulli ($p_2 = 0$ gauge):
> $$p_1 = \frac{1}{2}\rho(V_2^2 - V_1^2) = \frac{1}{2}(1000\text{ kg/m}^3)\left[(28.80)^2 - (3.2)^2\right]\text{ m}^2/\text{s}^2 = 409\,600\text{ Pa} = 409.60\text{ kPa}\text{ gauge}$$
> $$p_1 A_1 = (409\,600\text{ Pa})(0.0044179\text{ m}^2) = 1809.56\text{ N}$$
> $$\dot{m}(V_2 - V_1) = (14.137\text{ kg/s})(28.80 - 3.2)\text{ m/s} = 361.91\text{ N}$$
>
> Axial force exerted by the water on the nozzle (carried as tension by the flange bolts):
> $$F_{\text{bolt}} = p_1 A_1 - \dot{m}(V_2 - V_1) = 1809.56\text{ N} - 361.91\text{ N} = 1447.65\text{ N} \approx 1.45\text{ kN}\text{ (downstream)}$$
>
> Check with the closed-form identity:
> $$F_{\text{bolt}} = \frac{1}{2}\rho A_1(V_2 - V_1)^2 = \frac{1}{2}(1000)(0.0044179)(28.80 - 3.2)^2 = 1447.65\text{ N}$$
> $$P_{\text{jet}} = \frac{1}{2}\dot{m}V_2^2 = \frac{1}{2}(14.137\text{ kg/s})(28.80\text{ m/s})^2 = 5863\text{ W} = 5.86\text{ kW}$$
>
> > [!success] Answer
> > **(a)** **$V_2 = 4.50\text{ m/s}$** and **$P_{\text{jet}} = 22.36\text{ W}$** (matching PIPE Reviewer Day 5, Example 17).
> > **(b)** **$p_1 = 409.60\text{ kPa}$ gauge**, flange bolt tension **$F_{\text{bolt}} = 1.45\text{ kN}$** (water pushes nozzle downstream), and **$P_{\text{jet}} = 5.86\text{ kW}$**.

## 3. Free jets on stationary plates and curved vanes

When a free jet travels through air and strikes a plate or vane, the entire jet surface is exposed to atmospheric pressure. Gauge pressure is zero at both the inlet and every outlet of the control volume, so pressure terms disappear completely. Neglecting elevation change across a small vane, Bernoulli along a frictionless streamline shows that the fluid speed stays constant ($V_2 = V_1 = V$).

![[cv-mom-03-stationary-vanes-split.webp|520]]
*Figure 3. (a) Free jet hitting a smooth flat plate inclined at angle $\phi$ with normal force $F_n$ and asymmetric flow split $Q_2, Q_3$. (b) Stationary curved vane turning a jet through deflection angle $\theta = 135^\circ$ with surface friction factor $k = V_2/V_1$.*

### Smooth inclined flat plate and flow split

A horizontal jet of discharge $Q$ and speed $V$ hits a smooth flat plate inclined at angle $\phi$ to the jet axis (Figure 3a). Because the plate is smooth, it exerts **no tangential (shear) force** on the water; the only force between plate and water is the normal force $F_n$ perpendicular to the plate.

Resolve momentum **normal** to the plate (where exiting streams have zero normal velocity):

$$F_n = \rho Q V \sin\phi$$

Decomposing $F_n$ into horizontal ($+x$) and vertical ($-y$) components of force exerted by the jet on the plate:

$$F_x = F_n \sin\phi = \rho Q V \sin^2\phi, \qquad F_y = -F_n \cos\phi = -\rho Q V \sin\phi\cos\phi$$

Because tangential shear is zero, momentum **parallel** to the plate is conserved. With $V_2 = V_3 = V$:

$$0 = \rho Q_2 V - \rho Q_3 V - \rho Q V\cos\phi \implies Q_2 - Q_3 = Q\cos\phi$$

Solving simultaneously with continuity ($Q_2 + Q_3 = Q$) yields the exact flow split:

$$Q_2 = \frac{Q}{2}(1 + \cos\phi), \qquad Q_3 = \frac{Q}{2}(1 - \cos\phi)$$

Check the two limiting cases: when $\phi = 90^\circ$ (vertical wall, as in ALCO No. 22[^5]), $\cos 90^\circ = 0$, so $Q_2 = Q_3 = Q/2$ and $F_n = F_x = \rho Q V$. When $\phi \to 0^\circ$ (plate parallel to the jet), $Q_2 \to Q$, $Q_3 \to 0$, and $F_n \to 0$.

> [!example] Example 5: Smooth inclined flat plate force and flow split
> A horizontal water jet of diameter $d = 60\text{ mm}$ and velocity $V = 24\text{ m/s}$ strikes a smooth stationary flat plate inclined at $\phi = 40^\circ$ to the horizontal. Determine the normal force $F_n$, the horizontal and vertical force components on the plate, and the volume flow rates $Q_2$ (up the plate) and $Q_3$ (down the plate).
>
> **Solution:**
>
> Calculate the jet area, volume flow rate, and momentum flux $\rho Q V$:
> $$A = \frac{\pi}{4}(0.060\text{ m})^2 = 0.0028274\text{ m}^2$$
> $$Q = A V = (0.0028274\text{ m}^2)(24\text{ m/s}) = 0.067858\text{ m}^3/\text{s}, \qquad \dot{m} = 67.858\text{ kg/s}$$
> $$\rho Q V = (67.858\text{ kg/s})(24\text{ m/s}) = 1628.60\text{ N}$$
>
> Resolve the jet force on the plate ($\sin 40^\circ = 0.64279$, $\cos 40^\circ = 0.76604$):
> $$F_n = \rho Q V \sin 40^\circ = (1628.60\text{ N})(0.64279) = 1046.84\text{ N}$$
> $$F_x = F_n \sin 40^\circ = (1046.84\text{ N})(0.64279) = 672.90\text{ N}$$
> $$|F_y| = F_n \cos 40^\circ = (1046.84\text{ N})(0.76604) = 801.93\text{ N}\text{ (downward)}$$
>
> Flow split up and down the plate:
> $$Q_2 = \frac{0.067858\text{ m}^3/\text{s}}{2}(1 + 0.76604) = 0.05992\text{ m}^3/\text{s}\text{ (88.3\%)}$$
> $$Q_3 = \frac{0.067858\text{ m}^3/\text{s}}{2}(1 - 0.76604) = 0.00794\text{ m}^3/\text{s}\text{ (11.7\%)}$$
>
> > [!success] Answer
> > **$F_n = 1046.84\text{ N}$** ($F_x = 672.90\text{ N}$, $F_y = -801.93\text{ N}$); the flow splits as **$Q_2 = 0.05992\text{ m}^3/\text{s}$** ($88.3\%$) up the plate and **$Q_3 = 0.00794\text{ m}^3/\text{s}$** ($11.7\%$) down the plate.

### Stationary curved vane with surface friction

Now replace the flat plate with a curved vane that turns the jet smoothly through a total deflection angle $\theta$ measured from the incoming $+x$ direction (Figure 3b). Because of wall friction along the vane, the exit speed drops to $V_2 = k V_1$, where $k \le 1$ is the **blade velocity (friction) coefficient**.

Applying linear momentum to the fluid and flipping signs for the force **of the jet on the vane**:

$$F_x = \rho Q (V_1 - V_2\cos\theta) = \rho Q V_1 (1 - k\cos\theta)$$
$$F_y = -\rho Q V_2\sin\theta = -\rho Q V_1 k\sin\theta$$

> [!tip] Quick fact
> For a frictionless stationary vane ($k = 1$), turning a jet through $\theta = 90^\circ$ gives $F_x = \rho Q V_1$, whereas reversing it through $\theta = 180^\circ$ gives $F_x = 2\rho Q V_1$. Reversing the jet doubles the horizontal thrust because the vane both stops the forward momentum and launches it backward.

> [!example] Example 6: Curved stationary vane with friction
> A horizontal water jet of diameter $d = 45\text{ mm}$ and velocity $V_1 = 30\text{ m/s}$ enters a stationary curved vane tangentially and is deflected through $\theta = 135^\circ$. Surface friction reduces the exiting speed to $V_2 = 0.85 V_1$ ($k = 0.85$). Find the horizontal and vertical forces and the resultant force exerted by the jet on the vane.
>
> **Solution:**
>
> Find the jet mass flow rate and reduced exit speed:
> $$A = \frac{\pi}{4}(0.045\text{ m})^2 = 0.0015904\text{ m}^2$$
> $$Q = A V_1 = (0.0015904\text{ m}^2)(30\text{ m/s}) = 0.047713\text{ m}^3/\text{s}, \qquad \dot{m} = 47.713\text{ kg/s}$$
> $$V_2 = k V_1 = (0.85)(30\text{ m/s}) = 25.50\text{ m/s}$$
>
> Evaluate the force components exerted by the water on the vane ($\cos 135^\circ = -0.70711$, $\sin 135^\circ = +0.70711$):
> $$F_x = \dot{m}(V_1 - V_2\cos 135^\circ) = (47.713\text{ kg/s})\left[30 - (25.50)(-0.70711)\right]\text{ m/s} = 2291.7\text{ N}$$
> $$F_y = -\dot{m}V_2\sin 135^\circ = -(47.713\text{ kg/s})(25.50\text{ m/s})(0.70711) = -860.3\text{ N}$$
>
> Resultant magnitude and angle:
> $$F = \sqrt{(2291.7)^2 + (-860.3)^2} = 2447.9\text{ N} \approx 2.45\text{ kN}$$
> $$\alpha = \tan^{-1}\!\left(\frac{-860.3}{2291.7}\right) = -20.58^\circ$$
>
> > [!success] Answer
> > The jet exerts **$F = 2.45\text{ kN}$** on the vane ($F_x = 2291.7\text{ N}$, $F_y = -860.3\text{ N}$), directed **$20.58^\circ$ below the $+x$-axis**.

## 4. Moving vanes and Pelton buckets

A stationary vane receives a large force but produces **zero shaft power** ($P = F_x u = 0$) because it does not move. To extract mechanical work, the vane must move at speed $u$ in the direction of the jet. Attach a control volume that moves steadily with the vane at constant velocity $u$. Inside that moving frame, the flow is steady and the jet approaches the vane at the **relative velocity**:

$$V_{\text{rel}} = V - u \quad (\text{receding vane}), \qquad V_{\text{rel}} = V + u \quad (\text{advancing vane})$$

Friction along the vane reduces the exiting relative speed to $V_{\text{rel},2} = k V_{\text{rel}}$. The horizontal force on the vane depends on the **mass flow rate that actually strikes the vane**, which creates the main distinction in jet-impact problems:

1. **Single moving vane:** As the vane recedes at speed $u$, the jet column between the nozzle and the vane lengthens at rate $u$. Only the fluid overtaking the vane enters the moving control volume:
   $$\dot{m}_{\text{rel}} = \rho A (V - u)$$
   $$F_x = \rho A (V - u)^2 (1 - k\cos\theta), \qquad P = F_x u = \rho A u (V - u)^2 (1 - k\cos\theta)$$
   Dividing $P$ by the available jet kinetic power $P_{\text{jet}} = \frac{1}{2}\rho A V^3$ gives the hydraulic efficiency:
   $$\eta_{\text{single}} = 2\left(\frac{u}{V}\right)\left(1 - \frac{u}{V}\right)^2 (1 - k\cos\theta)$$
   Differentiating with respect to $u/V$ sets the optimum speed ratio at **$u/V = 1/3$**, so $\eta_{\max} = \frac{8}{27}(1 - k\cos\theta)$. Even for an ideal $180^\circ$ vane ($k = 1$), a single vane can capture at most $16/27 = 59.3\%$ of the jet power.

2. **Series of vanes (Pelton wheel):** On a turbine runner, a new bucket continuously cuts into the jet as the previous one moves away. Every drop leaving the nozzle strikes a bucket, so the effective mass flow rate is the **full nozzle mass flow rate** $\dot{m} = \rho A V$:
   $$F_x = \rho A V (V - u)(1 - k\cos\theta), \qquad P = F_x u = \rho A V u (V - u)(1 - k\cos\theta)$$
   $$\eta_{\text{series}} = 2\left(\frac{u}{V}\right)\left(1 - \frac{u}{V}\right)(1 - k\cos\theta)$$
   Differentiating with respect to $u/V$ puts the optimum speed ratio at **$u/V = 1/2$**, giving:
   $$\eta_{\max,\text{series}} = \frac{1 - k\cos\theta}{2}$$
   For an ideal $180^\circ$ bucket ($k = 1$, $\cos 180^\circ = -1$), $\eta_{\max} = 100\%$ because the exiting water has absolute velocity $V_{\text{abs},2} = u - (V - u) = 2u - V = 0$ and drops straight down with zero leftover kinetic energy. Real Pelton buckets (covered in [[Hydraulic Turbines]]) use $\theta \approx 165^\circ$ so exiting water clears the back of the next bucket.

![[cv-mom-04-moving-vane-efficiency.webp|520]]
*Figure 4. Hydraulic efficiency $\eta$ versus speed ratio $u/V$ comparing an ideal series of vanes (peak $100\%$ at $u/V = 1/2$), a real Pelton bucket with $\theta = 165^\circ, k = 0.90$ (peak $93.5\%$ at $u/V = 1/2$), and an ideal single moving vane (peak $59.3\%$ at $u/V = 1/3$).*

| Quantity | Single Moving Vane (Receding) | Series of Vanes (Pelton Wheel) |
| :--- | :--- | :--- |
| Effective mass flow rate | $\dot{m}_{\text{rel}} = \rho A (V - u)$ | $\dot{m} = \rho A V$ |
| Horizontal force $F_x$ | $\rho A (V - u)^2 (1 - k\cos\theta)$ | $\rho A V (V - u)(1 - k\cos\theta)$ |
| Power $P = F_x u$ | $\rho A u (V - u)^2 (1 - k\cos\theta)$ | $\rho A V u (V - u)(1 - k\cos\theta)$ |
| Optimum speed ratio $u/V$ | $1/3$ | $1/2$ |
| Ideal $\eta_{\max}$ ($\theta = 180^\circ, k = 1$) | $16/27 \approx 59.3\%$ | $100\%$ |

> [!example] Example 7: Pelton wheel bucket series with friction
> A Pelton wheel operates under a net head of $H = 120\text{ m}$ with a nozzle velocity coefficient $C_v = 0.98$ and jet diameter $d = 50\text{ mm}$. The buckets travel at $u = 22.0\text{ m/s}$, deflect the jet through $\theta = 165^\circ$, and have a bucket friction factor $k = 0.90$. Determine **(a)** the tangential force on the runner, developed shaft power, and hydraulic efficiency at $u = 22.0\text{ m/s}$, and **(b)** the optimum bucket speed $u_{\text{opt}}$ and maximum hydraulic efficiency.
>
> **Solution:**
>
> **Part (a):** Determine the nozzle jet velocity and full nozzle mass flow rate:
> $$V = C_v\sqrt{2gH} = (0.98)\sqrt{2(9.81\text{ m/s}^2)(120\text{ m})} = (0.98)(48.522\text{ m/s}) = 47.552\text{ m/s}$$
> $$A = \frac{\pi}{4}(0.050\text{ m})^2 = 0.0019635\text{ m}^2$$
> $$Q = A V = (0.0019635\text{ m}^2)(47.552\text{ m/s}) = 0.093368\text{ m}^3/\text{s}, \qquad \dot{m} = 93.368\text{ kg/s}$$
>
> Evaluate the deflection factor ($\cos 165^\circ = -0.96593$):
> $$1 - k\cos 165^\circ = 1 - (0.90)(-0.96593) = 1.8693$$
>
> Tangential force, developed power, jet power (compare ALCO No. 19[^6]), and hydraulic efficiency:
> $$F_x = \dot{m}(V - u)(1 - k\cos 165^\circ) = (93.368\text{ kg/s})(47.552 - 22.0)\text{ m/s}(1.8693) = 4459.7\text{ N}$$
> $$P = F_x u = (4459.7\text{ N})(22.0\text{ m/s}) = 98\,113\text{ W} = 98.11\text{ kW}$$
> $$P_{\text{jet}} = \frac{1}{2}\dot{m}V^2 = \frac{1}{2}(93.368\text{ kg/s})(47.552\text{ m/s})^2 = 105\,563\text{ W} = 105.56\text{ kW}$$
> $$\eta = \frac{P}{P_{\text{jet}}} = \frac{98.11\text{ kW}}{105.56\text{ kW}} = 92.95\%$$
>
> **Part (b):** Optimum bucket speed and maximum hydraulic efficiency:
> $$u_{\text{opt}} = \frac{V}{2} = \frac{47.552\text{ m/s}}{2} = 23.78\text{ m/s}$$
> $$\eta_{\max} = \frac{1 - k\cos 165^\circ}{2} = \frac{1.8693}{2} = 93.47\%$$
> $$P_{\max} = \eta_{\max} P_{\text{jet}} = (0.9347)(105.56\text{ kW}) = 98.66\text{ kW}$$
>
> > [!success] Answer
> > **(a)** **$F_x = 4459.7\text{ N}$**, **$P = 98.11\text{ kW}$**, and **$\eta = 92.95\%$**.
> > **(b)** **$u_{\text{opt}} = 23.78\text{ m/s}$**, **$\eta_{\max} = 93.47\%$**, and **$P_{\max} = 98.66\text{ kW}$**.

> [!example] Example 8: Single moving vane (receding vs. advancing)
> A horizontal water jet of diameter $d = 35\text{ mm}$ and speed $V = 22\text{ m/s}$ strikes a single smooth curved vane ($\theta = 120^\circ$, $k = 1.0$) moving at $u = 6\text{ m/s}$. Find the horizontal force on the vane and the rate of work when the vane is **(a)** receding from the nozzle and **(b)** advancing directly into the jet.
>
> **Solution:**
>
> Compute jet area and deflection factor ($\cos 120^\circ = -0.500$):
> $$A = \frac{\pi}{4}(0.035\text{ m})^2 = 0.00096211\text{ m}^2, \qquad 1 - \cos 120^\circ = 1.500$$
>
> **Part (a) Receding vane ($V_{\text{rel}} = V - u$):**
> $$V_{\text{rel}} = 22 - 6 = 16.0\text{ m/s}$$
> $$\dot{m}_{\text{rel}} = \rho A V_{\text{rel}} = (1000\text{ kg/m}^3)(0.00096211\text{ m}^2)(16.0\text{ m/s}) = 15.394\text{ kg/s}$$
> $$F_x = \dot{m}_{\text{rel}} V_{\text{rel}}(1 - \cos 120^\circ) = (15.394\text{ kg/s})(16.0\text{ m/s})(1.500) = 369.5\text{ N}$$
> $$P_{\text{out}} = F_x u = (369.5\text{ N})(6\text{ m/s}) = 2217\text{ W} = 2.22\text{ kW}\text{ (extracted from jet)}$$
>
> **Part (b) Advancing vane ($V_{\text{rel}} = V + u$):**
> $$V_{\text{rel}} = 22 + 6 = 28.0\text{ m/s}$$
> $$\dot{m}_{\text{rel}} = \rho A V_{\text{rel}} = (1000\text{ kg/m}^3)(0.00096211\text{ m}^2)(28.0\text{ m/s}) = 26.939\text{ kg/s}$$
> $$F_x = \dot{m}_{\text{rel}} V_{\text{rel}}(1 - \cos 120^\circ) = (26.939\text{ kg/s})(28.0\text{ m/s})(1.500) = 1131.4\text{ N}$$
> $$P_{\text{in}} = F_x u = (1131.4\text{ N})(6\text{ m/s}) = 6788\text{ W} = 6.79\text{ kW}\text{ (supplied to push vane)}$$
>
> > [!success] Answer
> > **(a) Receding:** **$F_x = 369.5\text{ N}$**, **$P_{\text{out}} = 2.22\text{ kW}$**.
> > **(b) Advancing:** **$F_x = 1131.4\text{ N}$**, **$P_{\text{in}} = 6.79\text{ kW}$**. Advancing triples the force because $F_x$ scales with $(V \pm u)^2$.

## 5. Accelerating control volumes and sluice gates

### Non-inertial control volumes and propulsion

When a cart, boat, or rocket accelerates at $\mathbf{a}_{\text{CV}}$, a control volume attached to the vehicle is non-inertial. Newton's second law adds an inertial force term $-m_{\text{CV}}\mathbf{a}_{\text{CV}}$ to the left-hand side (or $+m_{\text{CV}}\mathbf{a}_{\text{CV}}$ to the right-hand side).[^2]

$$\sum \mathbf{F}_{\text{ext}} - m_{\text{CV}}\mathbf{a}_{\text{CV}} = \frac{\partial}{\partial t}\int_{\text{CV}} \rho \mathbf{V}_{\text{rel}}\,d\mathcal{V} + \sum_{\text{out}} \dot{m}_{\text{rel}}\mathbf{V}_{\text{rel}} - \sum_{\text{in}} \dot{m}_{\text{rel}}\mathbf{V}_{\text{rel}}$$

For a **water-jet cart** of total mass $m$ (cart plus vane plus water film) rolling without friction under a jet striking a $180^\circ$ vane (Figure 5a), $\sum F_{\text{ext},x} = 0$ and the relative momentum change pushes the cart forward:

$$m a_{\text{CV}} = \rho A (V - u)^2 (1 - \cos\theta)$$

For a **rocket** carrying its own propellant onboard (zero inlet mass flow), the thrust accelerating the vehicle is:

$$T = \dot{m}_e V_e + (p_e - p_{\text{atm}})A_e$$

where $V_e$ is the exhaust velocity relative to the nozzle and $p_e$ is the nozzle exit pressure. For an **air-breathing jet engine** cruising at flight speed $V_0$, air enters at $\dot{m}_a$ with relative speed $V_0$, so the net thrust subtracts the ram drag: $T = \dot{m}_e V_e - \dot{m}_a V_0 + (p_e - p_{\text{atm}})A_e$.

![[cv-mom-05-propulsion-sluice.webp|520]]
*Figure 5. (a) Non-inertial control volume attached to a frictionless cart accelerating under a $180^\circ$ water jet. (b) Rectangular sluice-gate control volume combining hydrostatic pressure prisms $F_1, F_2$ with open-channel momentum flux.*

> [!example] Example 9: Accelerating water-jet cart
> A frictionless cart of mass $m = 45\text{ kg}$ carries a smooth $180^\circ$ curved vane. A stationary horizontal water jet ($d = 30\text{ mm}$, $V = 20\text{ m/s}$, $\rho = 1000\text{ kg/m}^3$) strikes the vane and pushes the cart in the $+x$ direction. Neglect the mass of water on the vane. Determine the jet thrust and cart acceleration **(a)** at the instant the cart is released from rest ($u = 0$) and **(b)** when the cart has accelerated to $u = 8.0\text{ m/s}$.
>
> **Solution:**
>
> Compute jet area and deflection factor ($1 - \cos 180^\circ = 2$):
> $$A = \frac{\pi}{4}(0.030\text{ m})^2 = 0.00070686\text{ m}^2$$
>
> **Part (a) At rest ($u = 0$, $V_{\text{rel}} = 20\text{ m/s}$):**
> $$F = 2\rho A (V - 0)^2 = 2(1000\text{ kg/m}^3)(0.00070686\text{ m}^2)(20\text{ m/s})^2 = 565.5\text{ N}$$
> $$a = \frac{F}{m} = \frac{565.5\text{ N}}{45\text{ kg}} = 12.57\text{ m/s}^2$$
>
> **Part (b) Moving at $u = 8.0\text{ m/s}$ ($V_{\text{rel}} = 20 - 8.0 = 12.0\text{ m/s}$):**
> $$F = 2\rho A (V - u)^2 = 2(1000\text{ kg/m}^3)(0.00070686\text{ m}^2)(12.0\text{ m/s})^2 = 203.6\text{ N}$$
> $$a = \frac{F}{m} = \frac{203.6\text{ N}}{45\text{ kg}} = 4.52\text{ m/s}^2$$
>
> > [!success] Answer
> > **(a) At $u = 0$:** **$F = 565.5\text{ N}$**, **$a = 12.57\text{ m/s}^2$**.
> > **(b) At $u = 8.0\text{ m/s}$:** **$F = 203.6\text{ N}$**, **$a = 4.52\text{ m/s}^2$**.

### Open-channel sluice gate

A vertical sluice gate in a horizontal rectangular channel of width $b$ holds back deep, slow water (depth $y_1$, velocity $V_1$) and releases a shallow, fast stream (depth $y_2$, velocity $V_2$) at the vena contracta (Figure 5b). Far enough upstream and downstream where streamlines are straight and parallel, the pressure distribution is hydrostatic (from [[Fluid Statics]]):

$$F_1 = \frac{1}{2}\gamma b y_1^2, \qquad F_2 = \frac{1}{2}\gamma b y_2^2$$

Neglecting bed friction over the short reach, Bernoulli along the free surface gives the velocities:

$$y_1 + \frac{V_1^2}{2g} = y_2 + \frac{V_2^2}{2g}, \qquad V_1 y_1 = V_2 y_2 \implies V_2 = \sqrt{\frac{2g(y_1 - y_2)}{1 - (y_2/y_1)^2}}$$

Horizontal linear momentum on the water inside the control volume (with $R_x$ directed upstream, holding the water back) gives the force $F_g = R_x$ exerted **by the water on the gate**:

$$F_1 - F_2 - F_g = \dot{m}(V_2 - V_1) \implies F_g = \frac{1}{2}\gamma b (y_1^2 - y_2^2) - \rho Q (V_2 - V_1)$$

Because the water accelerates under the gate ($V_2 > V_1$), the momentum-flux term subtracts a large fraction of the hydrostatic pressure difference. Calculating a sluice gate force using only static pressure ($F_1 - F_2$) severely overestimates the load. This same hydrostatic-plus-momentum balance determines the sequent depths of a hydraulic jump in [[Open Channel Flow and Flow Measurement]].

> [!example] Example 10: Rectangular sluice gate hydrodynamic force
> Water ($\rho = 1000\text{ kg/m}^3$, $\gamma = 9810\text{ N/m}^3$) flows beneath a vertical sluice gate in a horizontal rectangular channel of width $b = 2.5\text{ m}$. The upstream depth is $y_1 = 1.80\text{ m}$ and the downstream depth at the vena contracta is $y_2 = 0.45\text{ m}$. Neglecting bed friction, find the discharge $Q$ and the horizontal hydrodynamic force $F_g$ exerted by the water on the gate.
>
> **Solution:**
>
> Find the downstream and upstream velocities from Bernoulli and continuity ($y_2/y_1 = 0.45/1.80 = 0.25$):
> $$V_2 = \sqrt{\frac{2(9.81\text{ m/s}^2)(1.80 - 0.45)\text{ m}}{1 - (0.25)^2}} = \sqrt{\frac{26.487}{0.9375}} = 5.3153\text{ m/s}$$
> $$V_1 = V_2\left(\frac{y_2}{y_1}\right) = (5.3153\text{ m/s})(0.25) = 1.3288\text{ m/s}$$
> $$Q = b y_2 V_2 = (2.5\text{ m})(0.45\text{ m})(5.3153\text{ m/s}) = 5.9798\text{ m}^3/\text{s}, \qquad \dot{m} = 5979.8\text{ kg/s}$$
>
> Compute the upstream and downstream hydrostatic pressure forces and the momentum-flux change:
> $$F_1 = \frac{1}{2}\gamma b y_1^2 = \frac{1}{2}(9810\text{ N/m}^3)(2.5\text{ m})(1.80\text{ m})^2 = 39\,730.5\text{ N} = 39.730\text{ kN}$$
> $$F_2 = \frac{1}{2}\gamma b y_2^2 = \frac{1}{2}(9810\text{ N/m}^3)(2.5\text{ m})(0.45\text{ m})^2 = 2483.2\text{ N} = 2.483\text{ kN}$$
> $$\dot{m}(V_2 - V_1) = (5979.8\text{ kg/s})(5.3153 - 1.3288)\text{ m/s} = 23\,838.4\text{ N} = 23.838\text{ kN}$$
>
> Solve for the hydrodynamic force exerted by the water on the gate:
> $$F_g = F_1 - F_2 - \dot{m}(V_2 - V_1) = 39.730 - 2.483 - 23.838 = 13.41\text{ kN}$$
>
> > [!success] Answer
> > **$Q = 5.98\text{ m}^3/\text{s}$** and **$F_g = 13.41\text{ kN}$** (only $33.8\%$ of the upstream static force $F_1 = 39.73\text{ kN}$).

## 6. Angular momentum and the Euler turbomachine equation

### Moment-of-momentum theorem

To find the shaft torque on a rotating sprinkler, turbine runner, or pump impeller, take the cross product $\mathbf{r} \times \mathbf{F}$ of every force and momentum flux about the fixed axis of rotation ($z$-axis). For steady flow with uniform one-dimensional inlets and outlets, the **moment-of-momentum equation** reduces to a scalar balance about the shaft.[^1]

$$\sum T_z = \sum_{\text{out}} \dot{m} r V_t - \sum_{\text{in}} \dot{m} r V_t$$

Here $\sum T_z$ is the net external torque applied **to the fluid** about the axis of rotation, $r$ is the perpendicular radius from the axis to the port, and $V_t$ is the **absolute tangential (whirl) velocity** of the fluid, positive in the direction of rotation $\omega$. Radial and axial velocity components pass through or run parallel to the rotation axis and carry zero angular momentum about $z$.

![[cv-mom-06-angular-momentum-sprinkler-rotor.webp|520]]
*Figure 6. (a) Rotating two-arm lawn sprinkler with relative jet velocity $V_r$, nozzle angle $\alpha$, tip speed $\omega r$, and absolute tangential exit velocity $V_{t2} = \omega r - V_r\cos\alpha$. (b) Centrifugal pump impeller outlet velocity triangle linking blade angle $\beta_2$, tip speed $U_2$, radial velocity $V_{r2}$, and whirl velocity $V_{t2}$.*

### Rotating lawn sprinkler

Water enters a two-arm sprinkler vertically along the hub ($r_1 = 0$, so inlet angular momentum is zero) and discharges through two nozzles of area $A_n$ at radius $r$, angled at $\alpha$ from the backward tangent (Figure 6a). The relative exit speed is $V_r = Q / (2 A_n)$. Because the nozzle moves forward at tip speed $\omega r$ while shooting water backward at $V_r\cos\alpha$, the **absolute tangential velocity** (positive in the direction of $\omega$) is:

$$V_{t2} = \omega r - V_r \cos\alpha$$

From the moment-of-momentum equation, the torque applied by the shaft/bearings on the fluid is $T_{\text{on fluid}} = \dot{m} r (\omega r - V_r\cos\alpha)$. Flipping the sign gives the **driving torque exerted by the water on the sprinkler**:

$$T_{\text{drive}} = \dot{m} r (V_r\cos\alpha - \omega r)$$

Four operating points follow directly from this linear torque-speed relation:

1. **Stall (locked) torque ($\omega = 0$):** $T_{\text{stall}} = \dot{m} r V_r \cos\alpha$.
2. **Free-running (zero-friction) speed ($T_{\text{drive}} = 0$):** $\omega_{\text{free}} = \dfrac{V_r\cos\alpha}{r}$.
3. **Steady speed with bearing friction $T_f$ ($T_{\text{drive}} = T_f$):** $\omega = \dfrac{V_r\cos\alpha}{r} - \dfrac{T_f}{\dot{m} r^2}$.
4. **Maximum shaft power ($P = T_{\text{drive}}\omega$):** Occurs at $\omega_{\text{opt}} = \dfrac{\omega_{\text{free}}}{2}$, where $P_{\max} = \dfrac{1}{4} T_{\text{stall}} \omega_{\text{free}}$.

> [!example] Example 11: Rotating sprinkler with inclined nozzles and bearing friction
> A two-arm lawn sprinkler rotates about a vertical pivot with arm radius $r = 0.25\text{ m}$. Each nozzle has an exit diameter $d_n = 9.0\text{ mm}$ and is directed backward at $\alpha = 30^\circ$ to the tangent. Total water flow is $Q = 0.90\text{ L/s}$ ($\rho = 1000\text{ kg/m}^3$). Find **(a)** the stall torque required to hold the sprinkler stationary, **(b)** the free-running rotational speed in rpm with zero friction, **(c)** the steady speed in rpm when bearing friction exerts $T_f = 0.35\text{ N}\cdot\text{m}$, and **(d)** the maximum mechanical power the sprinkler could deliver to a shaft load.
>
> **Solution:**
>
> Find the single-nozzle area and relative discharge speed:
> $$A_n = \frac{\pi}{4}(0.0090\text{ m})^2 = 6.3617\times 10^{-5}\text{ m}^2$$
> $$Q = 0.90\times 10^{-3}\text{ m}^3/\text{s}, \qquad \dot{m} = 0.90\text{ kg/s}$$
> $$V_r = \frac{Q}{2 A_n} = \frac{0.90\times 10^{-3}\text{ m}^3/\text{s}}{2(6.3617\times 10^{-5}\text{ m}^2)} = 7.0736\text{ m/s}$$
> $$V_r\cos 30^\circ = (7.0736\text{ m/s})(0.86603) = 6.1259\text{ m/s}$$
>
> **Part (a) Stall torque ($\omega = 0$):**
> $$T_{\text{stall}} = \dot{m} r V_r\cos 30^\circ = (0.90\text{ kg/s})(0.25\text{ m})(6.1259\text{ m/s}) = 1.378\text{ N}\cdot\text{m}$$
>
> **Part (b) Free-running speed ($T_{\text{drive}} = 0$):**
> $$\omega_{\text{free}} = \frac{V_r\cos 30^\circ}{r} = \frac{6.1259\text{ m/s}}{0.25\text{ m}} = 24.50\text{ rad/s}$$
> $$N_{\text{free}} = \frac{60\,\omega_{\text{free}}}{2\pi} = \frac{60(24.50)}{2\pi} = 234.0\text{ rpm}$$
>
> **Part (c) Steady speed with $T_f = 0.35\text{ N}\cdot\text{m}$:**
> $$\omega = \omega_{\text{free}} - \frac{T_f}{\dot{m} r^2} = 24.50\text{ rad/s} - \frac{0.35\text{ N}\cdot\text{m}}{(0.90\text{ kg/s})(0.25\text{ m})^2} = 24.50 - 6.22 = 18.28\text{ rad/s}$$
> $$N = \frac{60(18.28)}{2\pi} = 174.6\text{ rpm}$$
>
> **Part (d) Maximum shaft power ($\omega_{\text{opt}} = \omega_{\text{free}}/2$):**
> $$\omega_{\text{opt}} = \frac{24.50\text{ rad/s}}{2} = 12.25\text{ rad/s}\text{ (117.0 rpm)}$$
> $$P_{\max} = \frac{1}{4} T_{\text{stall}} \omega_{\text{free}} = \frac{1}{4}(1.378\text{ N}\cdot\text{m})(24.50\text{ rad/s}) = 8.44\text{ W}$$
>
> > [!success] Answer
> > **(a)** **$T_{\text{stall}} = 1.378\text{ N}\cdot\text{m}$**; **(b)** **$234.0\text{ rpm}$** ($24.50\text{ rad/s}$); **(c)** **$174.6\text{ rpm}$** ($18.28\text{ rad/s}$); **(d)** **$P_{\max} = 8.44\text{ W}$** at $117.0\text{ rpm}$.

### The Euler turbomachine equation

Apply the moment-of-momentum theorem to a pump impeller or turbine runner rotating at constant angular speed $\omega$, where fluid enters at radius $r_1$ with absolute tangential velocity $V_{t1}$ and exits at radius $r_2$ with $V_{t2}$. The shaft torque delivered **to the fluid** (for a pump) is:

$$T_{\text{shaft}} = \dot{m}(r_2 V_{t2} - r_1 V_{t1})$$

Multiplying both sides by $\omega$ and noting that the blade peripheral speeds are $U_1 = \omega r_1$ and $U_2 = \omega r_2$ gives the **Euler turbomachine power equation**:

$$P_{\text{shaft}} = T_{\text{shaft}}\omega = \dot{m}(U_2 V_{t2} - U_1 V_{t1})$$

Dividing by weight flow rate $\gamma Q = \dot{m} g$ yields the theoretical **Euler head** $h_E$:

$$h_E = \frac{U_2 V_{t2} - U_1 V_{t1}}{g}$$

For a centrifugal pump with backward-curved blades at exit angle $\beta_2$ (Figure 6b), the radial flow velocity across the impeller outlet circumference is $V_{r2} = Q / (2\pi r_2 b_2)$, and the outlet velocity triangle gives:

$$V_{t2} = U_2 - V_{r2}\cot\beta_2$$

For a hydraulic turbine (power extracted from the fluid), the signs reverse: $T_{\text{out}} = \dot{m}(r_1 V_{t1} - r_2 V_{t2})$ and $h_E = (U_1 V_{t1} - U_2 V_{t2})/g$. You will use this exact velocity-triangle and Euler-head formulation throughout [[Turbomachinery Fundamentals]], [[Pumps]], and [[Hydraulic Turbines]].

> [!example] Example 12: Centrifugal pump impeller torque and Euler head
> A centrifugal water pump ($\rho = 1000\text{ kg/m}^3$, $\gamma = 9810\text{ N/m}^3$) delivers $Q = 0.045\text{ m}^3/\text{s}$ while rotating at $N = 1750\text{ rpm}$. Water enters the impeller radially ($V_{t1} = 0$). The impeller outlet has radius $r_2 = 0.120\text{ m}$, passage width $b_2 = 18\text{ mm}$, and backward-curved blade angle $\beta_2 = 25^\circ$. Neglecting blade thickness and slip, compute **(a)** the shaft torque $T$, **(b)** the ideal shaft power $P$, and **(c)** the Euler head $h_E$.
>
> **Solution:**
>
> Compute angular velocity $\omega$, peripheral tip speed $U_2$, and outlet radial velocity $V_{r2}$:
> $$\omega = \frac{2\pi N}{60} = \frac{2\pi(1750\text{ rpm})}{60} = 183.26\text{ rad/s}$$
> $$U_2 = \omega r_2 = (183.26\text{ rad/s})(0.120\text{ m}) = 21.991\text{ m/s}$$
> $$A_2 = 2\pi r_2 b_2 = 2\pi(0.120\text{ m})(0.018\text{ m}) = 0.013572\text{ m}^2$$
> $$V_{r2} = \frac{Q}{A_2} = \frac{0.045\text{ m}^3/\text{s}}{0.013572\text{ m}^2} = 3.3157\text{ m/s}$$
>
> From the outlet velocity triangle ($\cot 25^\circ = 2.1445$):
> $$V_{t2} = U_2 - V_{r2}\cot 25^\circ = 21.991 - (3.3157)(2.1445) = 14.881\text{ m/s}$$
>
> **Part (a) Shaft torque** ($\dot{m} = 45.00\text{ kg/s}$, $V_{t1} = 0$):
> $$T = \dot{m} r_2 V_{t2} = (45.00\text{ kg/s})(0.120\text{ m})(14.881\text{ m/s}) = 80.36\text{ N}\cdot\text{m}$$
>
> **Part (b) Ideal shaft power:**
> $$P = T\omega = (80.36\text{ N}\cdot\text{m})(183.26\text{ rad/s}) = 14\,726\text{ W} = 14.73\text{ kW}$$
>
> **Part (c) Euler head** (and cross-check via $\gamma Q h_E$):
> $$h_E = \frac{U_2 V_{t2}}{g} = \frac{(21.991\text{ m/s})(14.881\text{ m/s})}{9.81\text{ m/s}^2} = 33.36\text{ m}$$
> $$\text{Check: } \gamma Q h_E = (9810\text{ N/m}^3)(0.045\text{ m}^3/\text{s})(33.36\text{ m}) = 14\,726\text{ W} = 14.73\text{ kW}$$
>
> > [!success] Answer
> > **(a)** **$T = 80.36\text{ N}\cdot\text{m}$**; **(b)** **$P = 14.73\text{ kW}$**; **(c)** **$h_E = 33.36\text{ m}$**.

## Self-checks

> [!question]- Self-check 1: Why does $\beta = 4/3$ for laminar pipe flow matter in momentum problems?
> Because momentum flux integrates $v^2\,dA$ over the cross-section, a parabolic velocity profile carries $33.3\%$ more momentum per second than a uniform plug flow at the same discharge $Q$. Using $\beta = 1$ in a laminar-flow problem underestimates the momentum-flux term by a factor of $3/4$.

> [!question]- Self-check 2: In a vertical $135^\circ$ reducing bend, which direction does the outlet pressure force $p_2 A_2$ point in the $x$-momentum equation?
> Pressure always pushes **into** the control volume across a cut face. Because the outlet velocity points up and to the left ($\cos 135^\circ < 0$), the inward outlet pressure force pushes down and to the right, giving a **positive** contribution ($-p_2 A_2\cos 135^\circ > 0$) in the $+x$ force sum.

> [!question]- Self-check 3: A fire-hose nozzle discharges to the atmosphere. Are the bolts holding the nozzle to the hose in tension or compression?
> **Tension.** From $F_{\text{on nozzle}} = p_1 A_1 - \dot{m}(V_2 - V_1) = \frac{1}{2}\rho A_1(V_2 - V_1)^2 > 0$, the upstream gauge pressure force always exceeds the momentum-change term, so the water tries to push the nozzle off the end of the hose.

> [!question]- Self-check 4: A horizontal jet strikes a smooth plate inclined at $\phi = 60^\circ$. What fraction of the flow goes up the plate?
> Using $Q_2/Q = \frac{1}{2}(1 + \cos 60^\circ) = \frac{1}{2}(1 + 0.5) = 0.75$, **$75\%$** of the water flows up the plate and **$25\%$** flows down.

> [!question]- Self-check 5: Why does a Pelton wheel achieve peak efficiency at $u/V = 1/2$ while a single moving vane peaks at $u/V = 1/3$?
> On a Pelton wheel, consecutive buckets intercept the full nozzle flow $\dot{m} = \rho A V$, so $P \propto u(V - u)$, which peaks at $u/V = 1/2$. On a single receding vane, the mass flow rate catching the vane drops to $\rho A(V - u)$, so $P \propto u(V - u)^2$, which peaks at $u/V = 1/3$.

> [!question]- Self-check 6: How does the thrust on a frictionless cart carrying a $180^\circ$ vane change when the cart speeds up from $u = 0$ to $u = V/2$?
> Because $F = 2\rho A(V - u)^2$, reaching $u = V/2$ cuts the relative velocity in half and reduces the thrust (and acceleration) to **$1/4$** of its starting value.

> [!question]- Self-check 7: Why is the hydrodynamic force on a sluice gate much smaller than $\frac{1}{2}\gamma b(y_1^2 - y_2^2)$?
> Water accelerates from $V_1$ to $V_2$ beneath the gate, which demands a net downstream force $\dot{m}(V_2 - V_1)$. That momentum gain comes from the pressure difference $F_1 - F_2$, leaving a much smaller residual reaction $F_g = F_1 - F_2 - \dot{m}(V_2 - V_1)$ on the gate itself.

> [!question]- Self-check 8: In the Euler turbomachine equation $h_E = (U_2 V_{t2} - U_1 V_{t1})/g$, what happens to the pump head if flow rate $Q$ increases at constant speed $N$ with backward-curved blades ($\beta_2 < 90^\circ$)?
> Increasing $Q$ raises the radial velocity $V_{r2} = Q/(2\pi r_2 b_2)$. Since $V_{t2} = U_2 - V_{r2}\cot\beta_2$ and $\cot\beta_2 > 0$, $V_{t2}$ drops, so the theoretical Euler head $h_E$ **decreases linearly** as $Q$ increases.

## Board-Exam Solving Guide (Under 3 Minutes)

Use this four-step routine on any PIPE momentum problem:

1. **Draw the CV around the fluid only** and mark every cut face with its velocity arrow $\mathbf{V}$ and inward gauge pressure force $pA$. For a moving vane or cart, attach the CV to the vane and write $V_{\text{rel}} = V \mp u$.
2. **Check whether pressure is needed.** Free jets in air have $p = 0$ gauge everywhere; enclosed bends, nozzles, and wyes need Bernoulli (plus $\Delta z$ and $h_L$ if given) to find the unknown outlet pressure $p_2$.
3. **Write the governing component equation** ($\sum F_x = \sum \dot{m}_{\text{out}} V_{x,\text{out}} - \sum \dot{m}_{\text{in}} V_{x,\text{in}}$ or $\sum T_z = \dot{m}(r_2 V_{t2} - r_1 V_{t1})$) and solve for the wall/shaft reaction **on the fluid**.
4. **Flip the sign** to report the force or torque **of the fluid on the hardware**, then run a physical direction check (water turning upward pushes the bend downward; water accelerating out of a nozzle pulls the flange bolts in tension).

| Problem Pattern | Key Equation | Fast Sanity Check |
| :--- | :--- | :--- |
| Sudden pipe expansion | $\Delta p = \rho V_2(V_1 - V_2)$, $h_L = (V_1 - V_2)^2/2g$ | $p_2 > p_1$, but $h_L > 0$ |
| Pipe bend / wye / nozzle | $p_1 A_1 - p_2 A_2\cos\theta + R_x = \dot{m}(V_2\cos\theta - V_1)$ | Pressure term usually exceeds momentum term |
| Smooth inclined plate | $F_n = \rho Q V\sin\phi$, $Q_2 = \frac{Q}{2}(1+\cos\phi)$ | $Q_2 + Q_3 = Q$ and $Q_2 > Q_3$ for $\phi < 90^\circ$ |
| Stationary curved vane | $F_x = \rho Q V_1(1 - k\cos\theta)$, $F_y = -\rho Q V_1 k\sin\theta$ | For $\theta > 90^\circ$, $\cos\theta < 0$, so $1 - k\cos\theta > 1$ |
| Moving vane (single vs. series) | Single: $\rho A(V-u)^2$; Series: $\rho A V(V-u)$ | Peak $\eta$ at $u/V = 1/3$ (single) vs. $1/2$ (series) |
| Sluice gate | $F_g = \frac{1}{2}\gamma b(y_1^2 - y_2^2) - \dot{m}(V_2 - V_1)$ | $F_g$ is well below static $F_1$ |
| Sprinkler / impeller | $T = \dot{m}(r_2 V_{t2} - r_1 V_{t1})$, $h_E = (U_2 V_{t2} - U_1 V_{t1})/g$ | Always use **absolute** $V_t$, never relative $V_r$ |

## Appendix A. Formula sheet

**Standard SI constants:** $\rho_{\text{water}} = 1000\text{ kg/m}^3$, $g = 9.81\text{ m/s}^2$, $\gamma_{\text{water}} = 9810\text{ N/m}^3 = 9.81\text{ kN/m}^3$.

**Linear momentum and flux correction:**
$$\sum \mathbf{F} = \sum_{\text{out}} \beta \dot{m}\mathbf{V} - \sum_{\text{in}} \beta \dot{m}\mathbf{V}, \qquad \mathbf{F}_{\text{on structure}} = -\mathbf{R}$$
$$\beta = \frac{1}{A}\int_A \left(\frac{v}{V}\right)^2 dA \quad (\beta = 1.00\text{ uniform},\; 1.02\text{ turbulent},\; 4/3\text{ laminar})$$

**Borda-Carnot sudden expansion:**
$$p_2 - p_1 = \rho V_2(V_1 - V_2), \qquad h_L = \frac{(V_1 - V_2)^2}{2g}$$

**Pipe bend (turned through $\theta$ in vertical plane) and converging nozzle ($p_2 = 0$):**
$$p_1 A_1 - p_2 A_2\cos\theta + R_x = \dot{m}(V_2\cos\theta - V_1), \qquad -p_2 A_2\sin\theta - W + R_y = \dot{m}V_2\sin\theta$$
$$F_{\text{bolt, nozzle}} = p_1 A_1 - \dot{m}(V_2 - V_1) = \frac{1}{2}\rho A_1(V_2 - V_1)^2 \quad (\text{frictionless, } p_2 = 0)$$

**Free jets on stationary targets:**
$$F_n = \rho Q V\sin\phi, \qquad Q_2 = \frac{Q}{2}(1 + \cos\phi), \qquad Q_3 = \frac{Q}{2}(1 - \cos\phi) \quad (\text{smooth inclined plate})$$
$$F_x = \rho Q V_1(1 - k\cos\theta), \qquad F_y = -\rho Q V_1 k\sin\theta \quad (\text{curved vane, } V_2 = k V_1)$$

**Moving vanes and Pelton buckets:**
$$F_{x,\text{single}} = \rho A(V \mp u)^2(1 - k\cos\theta), \qquad \eta_{\max,\text{single}} = \frac{8}{27}(1 - k\cos\theta)\text{ at }\frac{u}{V} = \frac{1}{3}$$
$$F_{x,\text{series}} = \rho A V(V - u)(1 - k\cos\theta), \qquad \eta_{\max,\text{series}} = \frac{1 - k\cos\theta}{2}\text{ at }\frac{u}{V} = \frac{1}{2}$$
$$P_{\text{jet}} = \frac{1}{2}\rho Q V^2 = \frac{1}{2}\dot{m}V^2$$

**Accelerating control volumes and sluice gates:**
$$m a_{\text{CV}} = \rho A(V - u)^2(1 - \cos\theta), \qquad T_{\text{rocket}} = \dot{m}_e V_e + (p_e - p_{\text{atm}})A_e$$
$$F_g = \frac{1}{2}\gamma b(y_1^2 - y_2^2) - \rho Q(V_2 - V_1), \qquad V_2 = \sqrt{\frac{2g(y_1 - y_2)}{1 - (y_2/y_1)^2}}$$

**Angular momentum and Euler turbomachine equation:**
$$\sum T_z = \sum_{\text{out}} \dot{m} r V_t - \sum_{\text{in}} \dot{m} r V_t$$
$$T_{\text{drive}} = \dot{m} r (V_r\cos\alpha - \omega r), \qquad \omega_{\text{free}} = \frac{V_r\cos\alpha}{r}, \qquad P_{\max} = \frac{1}{4} T_{\text{stall}}\omega_{\text{free}}$$
$$T_{\text{shaft}} = \dot{m}(r_2 V_{t2} - r_1 V_{t1}), \qquad P_{\text{shaft}} = \dot{m}(U_2 V_{t2} - U_1 V_{t1}), \qquad h_E = \frac{U_2 V_{t2} - U_1 V_{t1}}{g}$$
$$U_2 = \omega r_2 = \frac{2\pi N r_2}{60}, \qquad V_{r2} = \frac{Q}{2\pi r_2 b_2}, \qquad V_{t2} = U_2 - V_{r2}\cot\beta_2$$

## Appendix B. Board traps

1. **Reporting $\mathbf{R}$ instead of $-\mathbf{R}$:** The momentum equation solves for the reaction force of the wall **on the fluid**. Board questions almost always ask for the force **of the fluid on the bend, vane, or gate**, which has the opposite sign.
2. **Using absolute pressure instead of gauge pressure:** Plugging $p_1 + 101.325\text{ kPa}$ into a pipe bend or nozzle equation without also integrating $p_{\text{atm}}$ over the exterior walls adds a huge bogus force. Always use **gauge pressure**.
3. **Mixing up single-vane and Pelton-series mass flow rates:** A single moving vane intercepts $\rho A(V - u)$ and peaks at $u/V = 1/3$. A Pelton wheel (series of buckets) intercepts the full nozzle flow $\rho A V$ and peaks at $u/V = 1/2$.
4. **Confusing deflection angle $\theta$ with blade exit angle $\beta_2$:** In $1 - k\cos\theta$, $\theta$ is the total angle turned from the incoming jet (e.g., $\theta = 165^\circ$, so $\cos\theta < 0$). If a problem instead gives the acute exit angle $\beta_2 = 180^\circ - \theta = 15^\circ$, the factor becomes $1 + k\cos\beta_2$.
5. **Forgetting to update $p_2$ in a reducing bend:** In a reducing elbow, $V_2 > V_1$, so $p_2$ is strictly lower than $p_1$ (and lower still if the outlet is elevated or has head loss $h_L$). Never set $p_2 = p_1$ unless $D_1 = D_2$, $\Delta z = 0$, and $h_L = 0$.
6. **Dropping fluid weight in a vertical bend:** Horizontal bends ignore weight because gravity acts perpendicular to the plane of flow. In a vertical bend, the enclosed water weight $W = \gamma\mathcal{V}$ enters the $y$-momentum equation directly.
7. **Plugging relative velocity $V_r$ into the angular momentum equation:** The moment-of-momentum theorem requires the **absolute** tangential velocity $V_t$. For a rotating sprinkler, $V_{t2} = \omega r - V_r\cos\alpha$; forgetting $\omega r$ gives the stall torque instead of the running torque.
8. **Treating a sluice gate as a static dam:** Using $F_g = \frac{1}{2}\gamma b(y_1^2 - y_2^2)$ ignores the momentum gain $\dot{m}(V_2 - V_1)$ and can overestimate the true gate force by more than $100\%$.

## Appendix C. Source index

### References and cross-links

This pack builds directly on [[Fluid Kinematics, Bernoulli, Energy and Momentum]] (Sections 6 and 7) and feeds forward into [[Pipe Flow, Losses and Networks]] (Borda-Carnot minor loss), [[Open Channel Flow and Flow Measurement]] (sluice gate and hydraulic jump), [[Turbomachinery Fundamentals]], [[Hydraulic Turbines]] (Pelton wheel), and [[Pumps]] (centrifugal impeller velocity triangles).

Board-exam examples and benchmark values draw on PIPE Reviewer, Day 5 lesson, p. 53 (Example 17, fire-hose nozzle velocity and jet power), together with ALCO Fluid Mechanics reviewer, No. 19 (p. 324, jet power), No. 22 (p. 326, jet on vertical wall), and No. 24 (p. 327, fire-truck nozzle reaction). Textbook derivations follow R. C. Hibbeler, *Fluid Mechanics in SI Units*, 2nd ed. (2021), Ch. 5, and Y. A. Cengel and J. M. Cimbala, *Fluid Mechanics: Fundamentals and Applications*, Ch. 6.

### Figure manifest

| File | Section | Subject |
| :--- | :---: | :--- |
| `cv-mom-01-control-volume-forces.webp` | 1 | Stationary CV force balance and Borda-Carnot sudden expansion |
| `cv-mom-02-oblique-bend-tee.webp` | 2 | Vertical $135^\circ$ reducing bend and horizontal 3-port reducing wye |
| `cv-mom-03-stationary-vanes-split.webp` | 3 | Smooth inclined flat plate flow split and curved vane with friction |
| `cv-mom-04-moving-vane-efficiency.webp` | 4 | Hydraulic efficiency $\eta$ vs. speed ratio $u/V$ (single vane vs. series/Pelton) |
| `cv-mom-05-propulsion-sluice.webp` | 5 | Accelerating water-jet cart (non-inertial CV) and rectangular sluice gate |
| `cv-mom-06-angular-momentum-sprinkler-rotor.webp` | 6 | Rotating two-arm sprinkler and centrifugal pump outlet velocity triangle |

[^1]: Hibbeler, *Fluid Mechanics in SI Units*, 2nd ed. (2021), Ch. 5, Sections 5.1-5.5.
[^2]: Cengel and Cimbala, *Fluid Mechanics: Fundamentals and Applications*, Ch. 6, Sections 6.3-6.6.
[^3]: ALCO Fluid Mechanics Reviewer, No. 24, p. 327 (50 mm fire-truck nozzle at 35 m/s, jet reaction 2.40 kN).
[^4]: PIPE Reviewer, Day 5 lesson, p. 53, Example 17 (75 mm hose at 0.5 m/s tapering to 25 mm nozzle, $V_2 = 4.5\text{ m/s}$, $P_{\text{jet}} = 22.36\text{ W}$).
[^5]: ALCO Fluid Mechanics Reviewer, No. 22, p. 326 (50 mm water jet at 15 m/s hitting a stationary vertical wall, $F = 442\text{ N}$).
[^6]: ALCO Fluid Mechanics Reviewer, No. 19, p. 324 (jet kinetic power $P_{\text{jet}} = \frac{1}{2}\rho Q V^2$).
