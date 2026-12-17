---
type: reading-pack
area: Power and Industrial Plant Engineering
subject: Heat Transfer
topic: "Convection, radiation & combined heat transfer"
subtopic:
  - "Convection & film coefficients"
board-subject: PIPE
semester: 3rd Year - 1st Semester
status: unread
needs:
  - "[[Steady-State Conduction and Thermal Resistance Networks]]"
  - "[[Pipe Flow, Losses and Networks]]"
  - "[[External Flow, Boundary Layers, Drag and Lift]]"
concepts:
  - Newton's law of cooling and physical meaning of the convection coefficient h
  - Conduction-convection wall interface matching and Nusselt number Nu
  - Dimensionless groups in convection (Re, Pr, Nu, Gr, Ra, St, Pe, Gz)
  - Velocity vs. thermal boundary layer thickness and Prandtl number scaling
  - Reynolds analogy and Chilton-Colburn analogy between skin friction and heat transfer
  - Film temperature evaluation and altitude pressure correction for gas viscosity
  - External forced convection over flat plates (laminar, turbulent, mixed, uniform heat flux)
  - External forced convection over circular cylinders, spheres, and tube banks
  - Internal forced convection hydrodynamic and thermal entrance lengths
  - Constant surface heat flux vs. constant surface temperature axial profiles and LMTD
  - Fully developed laminar pipe and noncircular duct Nusselt numbers (3.66 vs. 4.36)
  - Turbulent internal flow correlations (Dittus-Boelter, Sieder-Tate, Gnielinski) and hydraulic diameter
  - Buoyancy-driven natural convection, Boussinesq approximation, and Grashof/Rayleigh numbers
  - Natural convection correlations across vertical plates, inclined plates, horizontal plates, cylinders, spheres, and enclosures
  - Simplified free-convection equations for air at atmospheric pressure
  - Mixed convection regime criterion (Richardson number Gr/Re^2) and parallel radiation pairing
sources:
  - "Çengel, Introduction to Thermodynamics and Heat Transfer, 2nd ed. (2008), Ch. 12 External Forced Convection (§12-1 to §12-8, pp. 528-572; PDF pp. 533-577)"
  - "Çengel, Introduction to Thermodynamics and Heat Transfer, 2nd ed. (2008), Ch. 13 Internal Forced Convection (§13-1 to §13-6, pp. 574-608; PDF pp. 579-613)"
  - "Çengel, Introduction to Thermodynamics and Heat Transfer, 2nd ed. (2008), Ch. 14 Natural Convection (§14-1 to §14-5, pp. 614-643; PDF pp. 620-649)"
  - "Holman, Heat Transfer, 10th ed. (2009), Ch. 5-7 (§5-4 to §5-10, §6-1 to §6-6, §7-1 to §7-12, pp. 215-366; PDF pp. 240-391)"
  - "PIPE Reviewer Day 8: Heat Transfer (pp. 1-10)"
  - "Capote and Mandawe, Industrial Plant Engineering, Ch. 1 Heat Transfer (pp. I-9 to I-11)"
tags:
  - heat-transfer
  - convection
  - forced-convection
  - natural-convection
  - pipe
  - reading-pack
---

# Forced and Natural Convection Correlations

> [!abstract] Overview
> In [[Steady-State Conduction and Thermal Resistance Networks]], the convection heat transfer coefficient $h$ was treated as a given number so you could build thermal circuits. This pack shows where $h$ actually comes from: how fluid motion thins the stagnant thermal film next to a solid wall, how dimensionless numbers compress geometry and fluid properties into usable correlations, and how to pick and solve the right correlation for flat plates, pipes, ducts, cylinders, spheres, heated plates, and rooms.
>
> **Prerequisites:** [[Steady-State Conduction and Thermal Resistance Networks]] (Newton's law of cooling, thermal resistance $R_{\text{conv}} = 1/(hA_s)$, energy balances), [[Pipe Flow, Losses and Networks]] (Reynolds number $Re = \rho V D/\mu$, hydraulic diameter $D_h = 4A_c/p$, laminar vs. turbulent pipe regimes, Darcy friction factor $f$), and [[External Flow, Boundary Layers, Drag and Lift]] (Blasius laminar boundary layer, critical $Re_{cr} = 5 \times 10^5$, flow separation on cylinders and spheres).
>
> **Scope and next steps:** Everything here treats single-phase fluids without phase change. Boiling and condensation film coefficients belong to phase-change heat transfer, while overall heat exchanger sizing ($U$, LMTD, $\varepsilon$-NTU) builds directly on the internal and external $h$ values computed here.

---

## 1. Physical mechanism and dimensionless numbers

Convection is heat transfer between a solid surface and an adjacent moving fluid, combining two physical processes at once: **conduction** (random molecular diffusion across the fluid layer touching the wall) and **advection** (bulk fluid motion carrying heated or cooled fluid away from the surface). Because bulk fluid motion is required, convection occurs only in liquids and gases, never in solids or vacuum.

At the solid wall ($y = 0$), the **no-slip condition** forces the fluid velocity to zero. A fluid particle stuck to the wall has no bulk velocity, so heat must cross the wall-fluid interface strictly by pure conduction through that stationary molecular layer:

$$q''_s = -k_f \left.\frac{\partial T}{\partial y}\right|_{y=0}$$

Away from the wall, fluid motion sweeps warm fluid downstream and brings cooler fluid closer to the surface. Faster flow or stronger turbulent eddies steepen the temperature gradient $\partial T/\partial y|_{y=0}$, which raises the heat flux without changing the fluid's thermal conductivity $k_f$.

Rather than solving the coupled Navier-Stokes and energy differential equations for every engineering surface, we package all the flow physics into a single coefficient $h$ through **Newton's law of cooling**:

$$\dot{Q}_{\text{conv}} = h A_s (T_s - T_\infty), \qquad q''_s = h (T_s - T_\infty)$$

Here $A_s$ is the wetted heat transfer surface area ($\text{m}^2$), $T_s$ is the surface temperature, and $T_\infty$ is the freestream fluid temperature far from the surface (for internal pipe flow, $T_\infty$ is replaced by the bulk mean fluid temperature $T_m$). Matching the wall conduction equation to Newton's law gives the physical definition of $h$:

$$h = \frac{-k_f \left.\partial T/\partial y\right|_{y=0}}{T_s - T_\infty}$$

![[conv-00-wall-mechanism.webp|480]]
*Figure 9: No-slip conduction at the solid wall combined with bulk advection in the fluid (left), and typical order-of-magnitude ranges of $h$ across convection modes (right).*

Unlike thermal conductivity $k$, **$h$ is not a fluid property**. It depends on the fluid properties ($k_f, \rho, \mu, c_p$), the surface geometry, the surface roughness, the flow regime (laminar or turbulent), and what drives the flow.

> [!tip] Quick fact
> Typical order-of-magnitude values of $h$ help you catch calculator errors immediately:
> - Free convection of gases: $2\text{ to }25\ \text{W/(m}^2\cdot\text{K)}$
> - Free convection of liquids: $10\text{ to }1{,}000\ \text{W/(m}^2\cdot\text{K)}$
> - Forced convection of gases: $25\text{ to }250\ \text{W/(m}^2\cdot\text{K)}$
> - Forced convection of liquids: $50\text{ to }20{,}000\ \text{W/(m}^2\cdot\text{K)}$
> - Boiling and condensation (phase change): $2{,}500\text{ to }100{,}000\ \text{W/(m}^2\cdot\text{K)}$

### Forced vs. natural convection

Convection splits into two main classes based on what drives the fluid motion:

- **Forced convection:** an external device (a pump, fan, blower, compressor, or wind) pushes the fluid across the surface. Inertia and viscosity govern the flow, so the Reynolds number $Re$ controls the regime.
- **Natural (free) convection:** no mechanical driver is present. Heating or cooling near the surface creates a density difference in a gravitational field, and **buoyancy** drives the motion (warm fluid rises, cool fluid sinks). The Grashof number $Gr$ and Rayleigh number $Ra$ govern the regime.

### The dimensionless groups that organize all correlations

Every empirical convection correlation is written in dimensionless form so one equation works across different fluids, pipe sizes, and flow speeds. You need eight groups on sight:

| Group | Symbol & Definition | Physical Meaning | Primary Role |
| :--- | :--- | :--- | :--- |
| **Nusselt** | $Nu = \dfrac{h L_c}{k_f}$ | Convective heat transfer / conductive heat transfer across fluid layer $L_c$ | Output of every correlation; gives $h = Nu\,k_f / L_c$ |
| **Reynolds** | $Re = \dfrac{\rho V L_c}{\mu} = \dfrac{V L_c}{\nu}$ | Inertial forces / viscous forces | Determines laminar vs. turbulent forced flow |
| **Prandtl** | $Pr = \dfrac{\nu}{\alpha} = \dfrac{\mu c_p}{k_f}$ | Momentum diffusivity / thermal diffusivity | Fluid property linking velocity and thermal boundary layers |
| **Grashof** | $Gr = \dfrac{g \beta (T_s - T_\infty) L_c^3}{\nu^2}$ | Buoyancy forces / viscous forces | Plays the role of $Re^2$ in natural convection |
| **Rayleigh** | $Ra = Gr \cdot Pr = \dfrac{g \beta (T_s - T_\infty) L_c^3}{\nu \alpha}$ | Buoyancy-to-diffusion driving strength | Primary input for natural convection correlations |
| **Stanton** | $St = \dfrac{h}{\rho c_p V} = \dfrac{Nu}{Re \cdot Pr}$ | Actual wall heat flux / enthalpy flux capacity of flow | Used in the Reynolds-Colburn analogy |
| **Peclet** | $Pe = Re \cdot Pr = \dfrac{V L_c}{\alpha}$ | Advective heat transport / conductive heat transport | Governs liquid metals and thermal entry |
| **Graetz** | $Gz = \dfrac{D}{L} Re_D Pr$ | Thermal capacity flow rate / axial conduction scale | Governs thermally developing laminar tube flow |

Look closely at the Nusselt number $Nu = h L_c / k_f$. Imagine a stagnant fluid layer of thickness $L_c$ between two plates at $T_s$ and $T_\infty$: pure conduction gives $q''_{\text{cond}} = k_f \Delta T / L_c$, while convection gives $q''_{\text{conv}} = h \Delta T$. Their ratio is $q''_{\text{conv}} / q''_{\text{cond}} = h L_c / k_f = Nu$. Therefore, **$Nu = 1$ represents pure conduction** across a motionless fluid layer of thickness $L_c$. Any $Nu > 1$ measures how many times fluid motion enhances heat transfer over pure conduction.

Notice also the critical distinction between the **Nusselt number** ($Nu = h L_c / k_f$, using the **fluid** thermal conductivity) and the **Biot number** ($Bi = h L_c / k_s$, using the **solid** thermal conductivity in transient conduction). They look identical on paper, but swapping $k_f$ and $k_s$ produces an error of two to three orders of magnitude for metals in air.

> [!info] How fluid viscosity affects $h$
> Board theory questions often ask what happens to the convection coefficient $h$ if a fluid's viscosity increases while flow speed and geometry stay fixed. Higher viscosity lowers $Re = \rho V L_c / \mu$ (and in natural convection lowers $Gr \propto 1/\nu^2$ even more sharply). Because $Nu$ increases with $Re$ and $Ra$ (for example, $Nu \propto Re^{0.8} Pr^{0.4} \propto \mu^{-0.4}$ in Dittus-Boelter), **increasing viscosity decreases $h$**, and **decreasing viscosity increases $h$**.

---

## 2. Boundary layers and the Reynolds-Colburn analogy

When a fluid with uniform velocity $V$ and temperature $T_\infty$ flows over a heated flat plate at $T_s$, two thin regions grow from the leading edge ($x = 0$):

1. The **velocity boundary layer** of thickness $\delta(x)$, where viscous shear slows the fluid from $V$ down to $0$ at the wall (defined where $u = 0.99 V$, covered in [[External Flow, Boundary Layers, Drag and Lift]]).
2. The **thermal boundary layer** of thickness $\delta_t(x)$, where the fluid temperature transitions from $T_s$ at the wall to $T_\infty$ in the freestream (defined where $(T_s - T)/(T_s - T_\infty) = 0.99$).

The ratio of how fast momentum diffuses away from the wall ($\nu$) to how fast heat diffuses away from the wall ($\alpha$) is the **Prandtl number** $Pr = \nu / \alpha$. For laminar flow over a flat plate, the two thicknesses scale as:

$$\frac{\delta}{\delta_t} \approx Pr^{1/3}$$

![[conv-01-boundary-layers.webp|480]]
*Figure 1: Relative growth of the velocity boundary layer $\delta(x)$ and thermal boundary layer $\delta_t(x)$ for liquid metals ($Pr \ll 1$), gases ($Pr \approx 1$), and water or oils ($Pr \gg 1$).*

This single scaling explains the behavior of every engineering fluid:

- **Liquid metals** ($Pr \approx 0.004\text{ to }0.03$, such as liquid sodium or mercury): heat diffuses much faster than momentum, so $\delta_t \gg \delta$. Even if the velocity boundary layer is thin, heat penetrates deep into the stream by conduction.
- **Gases** ($Pr \approx 0.7\text{ to }1.0$; for air at atmospheric conditions, $Pr \approx 0.71$): momentum and heat diffuse at nearly the same rate, so $\delta_t \approx \delta$.
- **Water** ($Pr \approx 1.7\text{ to }13.7$) and **engine oils** ($Pr \approx 50\text{ to }100{,}000$): momentum diffuses far faster than heat, so $\delta_t \ll \delta$. The temperature change is squeezed into a razor-thin layer right at the wall.

Because $h \approx k_f / \delta_t$, a thinner thermal boundary layer produces a larger convection coefficient $h$. That is why $h_x$ is highest at the leading edge (where $\delta_t \to 0$) and falls as $\delta_t(x)$ thickens downstream.

### The Reynolds and Chilton-Colburn analogies

In both laminar and turbulent boundary layers, the same fluid eddies and molecular collisions that transport momentum to the wall (creating wall shear stress $\tau_s$ and skin friction coefficient $C_f$) also transport thermal energy to the wall (creating heat flux $q''_s$ and convection coefficient $h$).

When $Pr = 1$ and the pressure gradient is zero (a flat plate), the dimensionless momentum and energy equations become identical, yielding the **Reynolds analogy**:

$$St = \frac{C_f}{2} \qquad (Pr = 1)$$

For real fluids where $0.6 < Pr < 60$, Chilton and Colburn generalized this link using the Colburn $j$-factor, giving the **Chilton-Colburn (modified Reynolds) analogy**:

$$j_H = St \cdot Pr^{2/3} = \frac{C_f}{2} \qquad (0.6 < Pr < 60)$$

For internal pipe flow, recall from [[Pipe Flow, Losses and Networks]] that the Darcy friction factor $f$ equals $4 C_f$ (since $f = 8\tau_s / (\rho V^2)$ while $C_f = 2\tau_s / (\rho V^2)$). Substituting $C_f = f / 4$ gives the pipe-flow form of the Chilton-Colburn analogy:

$$St \cdot Pr^{2/3} = \frac{f}{8} \quad \Longrightarrow \quad Nu_D = \frac{f}{8} Re_D Pr^{1/3}$$

This relation lets you estimate heat transfer directly from a measured pressure drop (or friction factor), and it is the backbone of modern turbulent pipe correlations like Gnielinski's equation.

> [!tip] Quick fact
> For external flow over a flat plate or cylinder, evaluate all fluid properties ($k, \nu, Pr, \rho$) at the **film temperature**:
> $$T_f = \frac{T_s + T_\infty}{2}$$
> The two standard exceptions are the **Whitaker sphere correlation** (Section 4) and the **Sieder-Tate internal pipe correlation** (Section 6), which evaluate bulk properties at $T_\infty$ or $T_b$ and apply an explicit viscosity ratio $(\mu/\mu_s)^m$.

---

## 3. External forced convection over flat plates

Consider steady parallel flow of velocity $V$ and temperature $T_\infty$ over a smooth flat plate of length $L$ held at uniform surface temperature $T_s$. As shown in [[External Flow, Boundary Layers, Drag and Lift]], the boundary layer begins **laminar** at the leading edge ($x = 0$) and transitions to **turbulent** once the local Reynolds number reaches the engineering critical value:

$$Re_{cr} = \frac{V x_{cr}}{\nu} = 5 \times 10^5$$

Inside the laminar zone, the boundary layer thickens as $x^{1/2}$, so the local convection coefficient decays as $h_x \propto x^{-1/2}$. At $x = x_{cr}$, turbulent eddies mix cooler freestream fluid down toward the wall and thin the conductive sublayer. As a result, **$h_x$ jumps sharply upward at transition** and then decays more gently as $h_x \propto x^{-1/5}$ downstream.

![[conv-02-flat-plate-regimes.webp|480]]
*Figure 2: Boundary-layer transition at $Re_{cr} = 5 \times 10^5$ and the corresponding axial profile of the local convection coefficient $h_x$ along an isothermal flat plate.*

### Isothermal flat-plate correlations ($T_s = \text{const}$)

Evaluate all fluid properties at the film temperature $T_f = (T_s + T_\infty)/2$.

**1. Laminar flow ($Re_x \le 5 \times 10^5$, $Pr \ge 0.6$):**

$$\text{Local: } Nu_x = \frac{h_x x}{k} = 0.332 Re_x^{1/2} Pr^{1/3}$$

$$\text{Average over } 0 \text{ to } L: \quad Nu_L = \frac{h L}{k} = 0.664 Re_L^{1/2} Pr^{1/3} \qquad (Re_L \le 5 \times 10^5)$$

Notice a neat calculus consequence of $h_x \propto x^{-1/2}$: integrating from $0$ to $L$ yields **$h_{\text{avg}} = 2 h_L$**. The average convection coefficient over a laminar flat plate is exactly twice the local value at its trailing edge.

**2. Fully turbulent flow (tripped at the leading edge, or $x_{cr} \ll L$, $5 \times 10^5 \le Re_L \le 10^7$, $0.6 \le Pr \le 60$):**

$$\text{Local: } Nu_x = 0.0296 Re_x^{4/5} Pr^{1/3}$$

$$\text{Average: } Nu_L = 0.037 Re_L^{4/5} Pr^{1/3}$$

**3. Mixed laminar-and-turbulent flow ($5 \times 10^5 < Re_L \le 10^7$, $0.6 \le Pr \le 60$):**

When the plate is long enough for transition to occur ($Re_L > 5 \times 10^5$) but the laminar front section is not negligible, we integrate the laminar correlation from $0$ to $x_{cr}$ and the turbulent correlation from $x_{cr}$ to $L$. With $Re_{cr} = 5 \times 10^5$, that integral simplifies cleanly to:

$$Nu_L = \frac{h L}{k} = \left(0.037 Re_L^{4/5} - 871\right) Pr^{1/3}$$

The constant $871$ comes directly from $0.037(5\times 10^5)^{4/5} - 0.664(5\times 10^5)^{1/2} = 1340.5 - 469.5 = 871$. If you ignore the laminar front and use $0.037 Re_L^{4/5} Pr^{1/3}$ when $Re_L$ is around $1\text{ to }2 \times 10^6$, you will overestimate $\dot{Q}$ by 25% to 40%.

**4. Special flat-plate cases:**

- **Uniform surface heat flux ($q''_s = \text{const}$):** the local Nusselt number is slightly higher than for an isothermal plate:
  - Laminar: $Nu_x = 0.453 Re_x^{1/2} Pr^{1/3}$ (about 36% higher than $0.332$).
  - Turbulent: $Nu_x = 0.0308 Re_x^{4/5} Pr^{1/3}$ (about 4% higher than $0.0296$).
- **Liquid metals ($Pr < 0.05$, $Pe_x = Re_x Pr > 100$):** $Nu_x = 0.565 Pe_x^{1/2}$.
- **Altitude pressure correction for ideal gases:** dynamic viscosity $\mu$ and thermal conductivity $k$ of an ideal gas depend almost exclusively on temperature, not pressure. However, density scales linearly with pressure ($\rho \propto P$), so **kinematic viscosity scales inversely with pressure**:

$$\nu(P) = \frac{\nu_{1\,\text{atm}}}{P\,(\text{in atm})}$$

At high altitude, lower air pressure raises $\nu$, which lowers $Re_L$ and reduces forced-convection cooling.

> [!example] Worked Example 1: Laminar engine oil over a flat plate (Çengel Ex. 12-1)
> Engine oil at $T_\infty = 60{}^\circ\text{C}$ flows at $V = 2\ \text{m/s}$ over a $L = 5\ \text{m}$ long flat plate maintained at $T_s = 20{}^\circ\text{C}$. Determine the total drag force and the rate of heat transfer per unit width ($w = 1\ \text{m}$) of the plate.
>
> **Step 1: Film temperature and fluid properties**
> $$T_f = \frac{T_s + T_\infty}{2} = \frac{20 + 60}{2} = 40{}^\circ\text{C}$$
> From oil property tables at $40{}^\circ\text{C}$ (Çengel Table A-16):
> $$\rho = 876\ \text{kg/m}^3, \quad k = 0.1444\ \text{W/(m}\cdot\text{K)}, \quad \nu = 2.485 \times 10^{-4}\ \text{m}^2/\text{s}, \quad Pr = 2962$$
>
> **Step 2: Reynolds number and flow regime**
> $$Re_L = \frac{V L}{\nu} = \frac{(2\ \text{m/s})(5\ \text{m})}{2.485 \times 10^{-4}\ \text{m}^2/\text{s}} = 4.024 \times 10^4$$
> Since $Re_L = 4.024 \times 10^4 < 5 \times 10^5$, the flow is **laminar** over the entire plate.
>
> **Step 3: Average skin friction and drag force per unit width**
> $$C_f = \frac{1.328}{Re_L^{1/2}} = \frac{1.328}{(4.024 \times 10^4)^{1/2}} = 0.00662$$
> $$F_D = C_f A_s \frac{\rho V^2}{2} = (0.00662)(5\ \text{m} \times 1\ \text{m}) \frac{(876\ \text{kg/m}^3)(2\ \text{m/s})^2}{2} = 58.0\ \text{N/m}$$
>
> **Step 4: Average Nusselt number, $h$, and heat transfer rate**
> $$Nu_L = 0.664 Re_L^{1/2} Pr^{1/3} = 0.664 (4.024 \times 10^4)^{1/2} (2962)^{1/3} = 1913$$
> $$h = \frac{Nu_L k}{L} = \frac{(1913)(0.1444\ \text{W/(m}\cdot\text{K)})}{5\ \text{m}} = 55.25\ \text{W/(m}^2\cdot\text{K)}$$
> $$\dot{Q} = h A_s (T_\infty - T_s) = (55.25\ \text{W/(m}^2\cdot\text{K)})(5\ \text{m}^2)(60 - 20)\ \text{K} = 11{,}050\ \text{W/m}$$
>
> > [!success] Answer
> > Drag force per unit width: **$F_D / w = 58.0\ \text{N/m}$**; heat transfer rate from oil to plate: **$\dot{Q} / w = 11.05\ \text{kW/m}$**.

> [!example] Worked Example 2: Mixed laminar-turbulent cooling at high altitude (Çengel Ex. 12-2)
> In Denver ($P_{\text{atm}} = 83.4\ \text{kPa}$), air at $T_\infty = 20{}^\circ\text{C}$ flows at $V = 8\ \text{m/s}$ over a $1.5\ \text{m} \times 6\ \text{m}$ hot plate at $T_s = 140{}^\circ\text{C}$. Find $\dot{Q}$ when air flows parallel to (a) the $6\ \text{m}$ side and (b) the $1.5\ \text{m}$ side.
>
> **Step 1: Film temperature and altitude-corrected viscosity**
> $$T_f = \frac{140 + 20}{2} = 80{}^\circ\text{C}$$
> At $80{}^\circ\text{C}$ and $1\ \text{atm}$ (Çengel Table A-22): $k = 0.02953\ \text{W/(m}\cdot\text{K)}$, $Pr = 0.7154$, $\nu_{1\,\text{atm}} = 2.097 \times 10^{-5}\ \text{m}^2/\text{s}$.
> Convert local pressure to atmospheres and scale $\nu$:
> $$P = \frac{83.4\ \text{kPa}}{101.325\ \text{kPa/atm}} = 0.8231\ \text{atm}$$
> $$\nu = \frac{2.097 \times 10^{-5}\ \text{m}^2/\text{s}}{0.8231} = 2.548 \times 10^{-5}\ \text{m}^2/\text{s}$$
> Surface area for both orientations: $A_s = (1.5\ \text{m})(6\ \text{m}) = 9.0\ \text{m}^2$.
>
> **Step 2: Case (a) Flow along the $L = 6\ \text{m}$ side**
> $$Re_L = \frac{(8\ \text{m/s})(6\ \text{m})}{2.548 \times 10^{-5}\ \text{m}^2/\text{s}} = 1.884 \times 10^6 > 5 \times 10^5 \quad (\text{mixed laminar-turbulent})$$
> $$Nu_L = \left[0.037(1.884 \times 10^6)^{0.8} - 871\right](0.7154)^{1/3} = 2687$$
> $$h_a = \frac{(2687)(0.02953\ \text{W/(m}\cdot\text{K)})}{6\ \text{m}} = 13.22\ \text{W/(m}^2\cdot\text{K)}$$
> $$\dot{Q}_a = (13.22\ \text{W/(m}^2\cdot\text{K)})(9.0\ \text{m}^2)(140 - 20)\ \text{K} = 14{,}280\ \text{W} = 14.3\ \text{kW}$$
>
> **Step 3: Case (b) Flow along the $L = 1.5\ \text{m}$ side**
> $$Re_L = \frac{(8\ \text{m/s})(1.5\ \text{m})}{2.548 \times 10^{-5}\ \text{m}^2/\text{s}} = 4.710 \times 10^5 < 5 \times 10^5 \quad (\text{entirely laminar})$$
> $$Nu_L = 0.664(4.710 \times 10^5)^{0.5}(0.7154)^{1/3} = 407.6$$
> $$h_b = \frac{(407.6)(0.02953\ \text{W/(m}\cdot\text{K)})}{1.5\ \text{m}} = 8.02\ \text{W/(m}^2\cdot\text{K)}$$
> $$\dot{Q}_b = (8.02\ \text{W/(m}^2\cdot\text{K)})(9.0\ \text{m}^2)(140 - 20)\ \text{K} = 8{,}670\ \text{W} = 8.67\ \text{kW}$$
>
> **Physical insight:** Flowing along the longer side triggers transition to turbulence ($Re_L = 1.88 \times 10^6$). That transition raises the heat transfer rate by 65% over the shorter-side laminar flow.
>
> > [!success] Answer
> > (a) Along the $6\ \text{m}$ side: **$\dot{Q}_a = 14.3\ \text{kW}$**; (b) along the $1.5\ \text{m}$ side: **$\dot{Q}_b = 8.67\ \text{kW}$**.

---

## 4. External forced convection over cylinders and spheres

Unlike a flat plate, a circular cylinder or sphere placed across a stream forces the fluid to accelerate around the front half and decelerate along the back half against an adverse pressure gradient. As reviewed in [[External Flow, Boundary Layers, Drag and Lift]], the boundary layer separates from the surface and forms a turbulent wake behind the body.

This flow physics directly shapes the local Nusselt number $Nu_\theta$ around a cylinder:

- At the **front stagnation point** ($\theta = 0{}^\circ$), the thermal boundary layer is thinnest, so $Nu_\theta$ starts high.
- As the laminar boundary layer grows around the front, $Nu_\theta$ drops to a minimum right at the **laminar separation point** ($\theta \approx 82{}^\circ$ for subcritical $Re_D < 2 \times 10^5$), then rises again in the recirculating wake.
- Above the critical Reynolds number ($Re_D \gtrsim 2 \times 10^5$, the same drag-crisis regime), the boundary layer transitions to turbulent before separating, creating a **second sharp peak** in $Nu_\theta$ near $\theta \approx 110{}^\circ$ before turbulent separation occurs near $\theta \approx 140{}^\circ$.

![[conv-03-cylinder-sphere-crossflow.webp|480]]
*Figure 3: Local Nusselt number distribution around a circular cylinder in subcritical vs. supercritical crossflow (left), and in-line vs. staggered tube-bank geometries (right).*

### Circular cylinder in crossflow

Use the outer diameter $D$ as the characteristic length ($Re_D = V D / \nu$) and evaluate fluid properties at the film temperature $T_f = (T_s + T_\infty)/2$.

**1. Churchill-Bernstein equation (single all-range correlation, $Re_D Pr > 0.2$):**

$$Nu_{\text{cyl}} = \frac{h D}{k} = 0.3 + \frac{0.62 Re_D^{1/2} Pr^{1/3}}{\left[1 + (0.4/Pr)^{2/3}\right]^{1/4}} \left[1 + \left(\frac{Re_D}{282{,}000}\right)^{5/8}\right]^{4/5}$$

This is the preferred single equation in Çengel because it covers every Reynolds number range in one formula without table lookups.

**2. Hilpert power-law correlation ($Nu = C Re_D^m Pr^{1/3}$):**

When a board exam or textbook supplies a quick power-law table (Holman Table 6-2, Çengel Table 12-3), use $Nu_D = C Re_D^m Pr^{1/3}$ with constants selected by $Re_D$:

| $Re_D$ Range (Circular Cylinder) | $C$ | $m$ |
| :--- | :--- | :--- |
| $0.4\text{ to }4$ | $0.989$ | $0.330$ |
| $4\text{ to }40$ | $0.911$ | $0.385$ |
| $40\text{ to }4{,}000$ | $0.683$ | $0.466$ |
| $4{,}000\text{ to }40{,}000$ | $0.193$ | $0.618$ |
| $40{,}000\text{ to }400{,}000$ | $0.027$ | $0.805$ |

For noncircular cylinders (squares, hexagons, vertical plates in crossflow), the same form $Nu = C Re_D^m Pr^{1/3}$ applies with geometry-specific $(C, m)$ constants tabulated in Çengel Table 12-3.

### Sphere in crossflow (Whitaker correlation)

For flow past a sphere of diameter $D$ ($3.5 \le Re_D \le 8 \times 10^4$, $0.7 \le Pr \le 380$):

$$Nu_{\text{sph}} = \frac{h D}{k} = 2 + \left(0.4 Re_D^{1/2} + 0.06 Re_D^{2/3}\right) Pr^{0.4} \left(\frac{\mu_\infty}{\mu_s}\right)^{1/4}$$

Look closely at two details in Whitaker's formula:
1. **Property temperature exception:** evaluate all fluid properties ($k, \nu, Pr, \mu_\infty$) at the **freestream temperature $T_\infty$**, except $\mu_s$, which is evaluated at the surface temperature $T_s$.
2. **Physical limit at zero flow:** when $V \to 0$ ($Re_D \to 0$), the formula reduces to **$Nu_{\text{sph}} = 2$**, which is the exact analytical solution for pure radial conduction from a sphere into an infinite stagnant medium.

### Flow across tube banks (overview)

In shell-and-tube heat exchangers, air-cooled condensers, and boiler economizers, fluid crosses banks of tubes arranged either **in-line** or **staggered** (Figure 3, right). Because the tubes constrict the flow passage, the Reynolds number is evaluated using the **maximum velocity** $V_{\max}$ inside the minimum gap between tubes:

- In-line banks: $V_{\max} = \dfrac{S_T}{S_T - D} V$, where $S_T$ is the transverse pitch.
- Staggered banks: $V_{\max}$ is the larger of $\dfrac{S_T}{S_T - D} V$ and $\dfrac{S_T}{2(S_D - D)} V$, where $S_D = \sqrt{S_L^2 + (S_T/2)^2}$ is the diagonal pitch.

Zhukauskas correlations take the form $Nu_D = C Re_D^m Pr^n (Pr / Pr_s)^{0.25}$ (with a row correction factor $F$ when the number of tube rows $N_L < 16$). Staggered banks generate stronger wake mixing and higher $h$ than in-line banks, at the price of a larger pressure drop $\Delta P$.

> [!example] Worked Example 3: Bare steam pipe in a crosswind (Çengel Ex. 12-5)
> A long $D = 10\ \text{cm}$ outer-diameter steam pipe with surface temperature $T_s = 110{}^\circ\text{C}$ is exposed to wind at $T_\infty = 10{}^\circ\text{C}$ blowing normal to the pipe at $V = 8\ \text{m/s}$. Find the rate of heat loss per meter of pipe length.
>
> **Step 1: Film temperature and air properties**
> $$T_f = \frac{110 + 10}{2} = 60{}^\circ\text{C}$$
> Air at $60{}^\circ\text{C}$ and $1\ \text{atm}$ (Çengel Table A-22): $k = 0.02808\ \text{W/(m}\cdot\text{K)}$, $\nu = 1.896 \times 10^{-5}\ \text{m}^2/\text{s}$, $Pr = 0.7202$.
>
> **Step 2: Reynolds number**
> $$Re_D = \frac{V D}{\nu} = \frac{(8\ \text{m/s})(0.10\ \text{m})}{1.896 \times 10^{-5}\ \text{m}^2/\text{s}} = 42{,}194$$
>
> **Step 3: Nusselt number via Churchill-Bernstein**
> $$Nu_D = 0.3 + \frac{0.62(42{,}194)^{1/2}(0.7202)^{1/3}}{\left[1 + (0.4/0.7202)^{2/3}\right]^{1/4}} \left[1 + \left(\frac{42{,}194}{282{,}000}\right)^{5/8}\right]^{4/5}$$
> $$Nu_D = 0.3 + \frac{(0.62)(205.41)(0.8964)}{(1 + 0.6754)^{0.25}} (1 + 0.3046)^{0.8} = 0.3 + \frac{114.16}{1.1376}(1.2367) = 124.5$$
> *(Quick cross-check with Hilpert for $40{,}000\text{ to }400{,}000$: $Nu = 0.027(42{,}194)^{0.805}(0.7202)^{1/3} = 128.0$, which agrees within 2.8%.)*
>
> **Step 4: Heat transfer coefficient and heat loss per meter**
> $$h = \frac{Nu_D k}{D} = \frac{(124.5)(0.02808\ \text{W/(m}\cdot\text{K)})}{0.10\ \text{m}} = 34.95\ \text{W/(m}^2\cdot\text{K)}$$
> $$A_s / L = \pi D = \pi(0.10\ \text{m}) = 0.3142\ \text{m}^2/\text{m}$$
> $$\dot{Q} / L = h (\pi D)(T_s - T_\infty) = (34.95\ \text{W/(m}^2\cdot\text{K)})(0.3142\ \text{m}^2/\text{m})(110 - 10)\ \text{K} = 1{,}098\ \text{W/m}$$
>
> > [!success] Answer
> > Convection coefficient **$h = 35.0\ \text{W/(m}^2\cdot\text{K)}$**; heat loss per meter of pipe **$\dot{Q}/L = 1{,}098\ \text{W/m}$** (about $1.10\ \text{kW/m}$).

> [!example] Worked Example 4: Cooling of a hot steel sphere in air (adapted from Çengel Ex. 12-6)
> A $D = 25\ \text{cm}$ diameter steel ball at $T_s = 100{}^\circ\text{C}$ is cooled by an air stream at $T_\infty = 25{}^\circ\text{C}$ moving at $V = 3\ \text{m/s}$. Determine the convection coefficient and the initial rate of convective heat transfer from the ball.
>
> **Step 1: Properties at freestream temperature $T_\infty = 25{}^\circ\text{C}$ (Whitaker rule)**
> Air at $25{}^\circ\text{C}$: $k = 0.02551\ \text{W/(m}\cdot\text{K)}$, $\nu = 1.562 \times 10^{-5}\ \text{m}^2/\text{s}$, $Pr = 0.7296$, $\mu_\infty = 1.849 \times 10^{-5}\ \text{kg/(m}\cdot\text{s)}$.
> Air dynamic viscosity at $T_s = 100{}^\circ\text{C}$: $\mu_s = 2.181 \times 10^{-5}\ \text{kg/(m}\cdot\text{s)}$.
>
> **Step 2: Reynolds number and Whitaker Nusselt number**
> $$Re_D = \frac{V D}{\nu} = \frac{(3\ \text{m/s})(0.25\ \text{m})}{1.562 \times 10^{-5}\ \text{m}^2/\text{s}} = 48{,}015$$
> $$Nu_D = 2 + \left[0.4(48{,}015)^{1/2} + 0.06(48{,}015)^{2/3}\right](0.7296)^{0.4}\left(\frac{1.849 \times 10^{-5}}{2.181 \times 10^{-5}}\right)^{1/4}$$
> $$Nu_D = 2 + \left[87.65 + 79.22\right](0.8815)(0.9596) = 2 + 141.2 = 143.2$$
>
> **Step 3: Convection coefficient and heat transfer rate**
> $$h = \frac{Nu_D k}{D} = \frac{(143.2)(0.02551\ \text{W/(m}\cdot\text{K)})}{0.25\ \text{m}} = 14.61\ \text{W/(m}^2\cdot\text{K)}$$
> $$A_s = \pi D^2 = \pi (0.25\ \text{m})^2 = 0.1963\ \text{m}^2$$
> $$\dot{Q} = h A_s (T_s - T_\infty) = (14.61\ \text{W/(m}^2\cdot\text{K)})(0.1963\ \text{m}^2)(100 - 25)\ \text{K} = 215.2\ \text{W}$$
>
> > [!success] Answer
> > **$h = 14.6\ \text{W/(m}^2\cdot\text{K)}$** and **$\dot{Q} = 215\ \text{W}$**.

---

## 5. Internal forced convection: thermal entry and energy balances

In external flow, the fluid has an infinite freestream at constant $T_\infty$. Inside a pipe or duct, the fluid is completely enclosed by the wall, so there is **no freestream**. Two immediate changes follow:

1. The velocity and thermal boundary layers grow inward from the pipe wall until they meet at the centerline. Beyond the **hydrodynamic entry length** $L_h$ and **thermal entry length** $L_t$, the dimensionless profiles stop changing and the flow is **fully developed**, meaning the local convection coefficient settles to a constant value $h_{\text{fd}}$.
2. Because heat enters or leaves across the wall, the fluid's **mean (bulk) temperature** $T_m(x)$ changes continuously along the pipe. Fluid properties for internal correlations are evaluated at the **bulk mean temperature**:

$$T_b = \frac{T_i + T_e}{2}$$

![[conv-04-internal-thermal-entry.webp|480]]
*Figure 4: Growth of the velocity ($L_h$) and thermal ($L_t$) boundary layers inside a tube, and the axial decay of local $h_x$ from a peak at the inlet to the constant fully developed value $h_{\text{fd}}$.*

### Entry lengths and flow regimes in pipes

Recall from [[Pipe Flow, Losses and Networks]] that the pipe Reynolds number is $Re_D = \rho V_{\text{avg}} D / \mu = 4 \dot{m} / (\pi D \mu)$. For a noncircular duct, replace $D$ with the **hydraulic diameter**:

$$D_h = \frac{4 A_c}{p}$$

The standard regime boundaries and entry-length estimates are:

- **Laminar flow** ($Re_D \le 2300$; Philippine ME board problems often use $2000$ as the cutoff):
  $$L_{h,\text{lam}} \approx 0.05 Re_D D, \qquad L_{t,\text{lam}} \approx 0.05 Re_D Pr D = Pr \cdot L_{h,\text{lam}}$$
  For high-$Pr$ oils ($Pr \sim 1000$), $L_{t,\text{lam}}$ can exceed the entire pipe length, so the flow stays thermally developing from inlet to exit.
- **Turbulent flow** ($Re_D \ge 10{,}000$; transition spans $2300 < Re_D < 10{,}000$):
  $$L_{h,\text{turb}} \approx L_{t,\text{turb}} \approx 10 D$$
  Turbulent eddies mix both momentum and heat rapidly across the cross section, so $L_t$ is independent of $Pr$ and short enough that most industrial pipes ($L \gg 10D$) can be treated as fully developed over their entire length.

### Global energy balance and the two thermal boundary conditions

Regardless of the wall boundary condition, steady conservation of energy on an incompressible fluid (or ideal gas with constant $c_p$) flowing through a tube gives:

$$\dot{Q} = \dot{m} c_p (T_e - T_i)$$

What changes between boundary conditions is how $T_m(x)$ and $T_s(x)$ evolve along the tube length $x$.

![[conv-05-internal-bc-profiles.webp|480]]
*Figure 5: Axial temperature profiles along a tube for constant surface heat flux $q''_s = \text{const}$ (left, linear $T_m$ and constant $T_s - T_m$) vs. constant surface temperature $T_s = \text{const}$ (right, exponential approach governed by $\Delta T_{\ln}$).*

**Case A: Constant surface heat flux ($q''_s = \text{const}$)**, typical of electric resistance heating or nuclear fuel rods:

- Total heat rate is simply $\dot{Q} = q''_s A_s$.
- Because equal heat enters every meter of pipe, the mean fluid temperature rises **linearly** with $x$:
  $$T_m(x) = T_i + \frac{q''_s p}{\dot{m} c_p} x$$
- In the fully developed region ($h = \text{const}$), the wall-to-fluid temperature difference stays constant:
  $$T_s(x) - T_m(x) = \frac{q''_s}{h} = \text{const}$$
  Both $T_s(x)$ and $T_m(x)$ march upward as parallel straight lines.

**Case B: Constant surface temperature ($T_s = \text{const}$)**, typical of steam condensing or liquid boiling on the outside of the tube:

- As the fluid warms toward $T_s$, the local driving difference $T_s - T_m(x)$ shrinks, so the local heat flux shrinks too. Integrating the differential energy balance $\dot{m} c_p dT_m = h (T_s - T_m) p\,dx$ yields an **exponential** profile for the exit temperature:

$$T_e = T_s - (T_s - T_i) \exp\!\left(-\frac{h A_s}{\dot{m} c_p}\right) = T_s - (T_s - T_i) \exp(-\text{NTU})$$

where $\text{NTU} = h A_s / (\dot{m} c_p)$ is the **Number of Transfer Units**. When $\text{NTU} > 5$, $\exp(-5) < 0.007$, meaning the fluid has essentially reached the wall temperature and extending the pipe further adds almost no heat transfer.

- Substituting the exponential solution into $\dot{Q} = \dot{m} c_p (T_e - T_i)$ gives the exact **logarithmic mean temperature difference (LMTD)** form of Newton's law for an isothermal tube:

$$\dot{Q} = h A_s \Delta T_{\ln}, \qquad \Delta T_{\ln} = \frac{\Delta T_i - \Delta T_e}{\ln(\Delta T_i / \Delta T_e)} = \frac{T_e - T_i}{\ln\!\left[(T_s - T_i)/(T_s - T_e)\right]}$$

Never use the arithmetic average $\Delta T_{\text{avg}} = (\Delta T_i + \Delta T_e)/2$ when $\Delta T_i / \Delta T_e > 1.5$; it always overestimates $\dot{Q}$ because the fluid temperature follows an exponential curve.

> [!example] Worked Example 5: Tube length for steam-heated water (Çengel Ex. 13-1)
> Water enters a $D = 2.5\ \text{cm}$ internal-diameter copper tube at $T_i = 15{}^\circ\text{C}$ with a mass flow rate of $\dot{m} = 0.3\ \text{kg/s}$ and is heated by condensing steam on the outside that keeps the tube wall isothermal at $T_s = 120{}^\circ\text{C}$. If the average internal convection coefficient is $h = 800\ \text{W/(m}^2\cdot\text{K)}$, find the tube length needed to heat the water to $T_e = 115{}^\circ\text{C}$.
>
> **Step 1: Bulk mean temperature and specific heat**
> $$T_b = \frac{15 + 115}{2} = 65{}^\circ\text{C} \quad \Longrightarrow \quad c_p = 4{,}187\ \text{J/(kg}\cdot\text{K)}$$
>
> **Step 2: Required heat transfer rate**
> $$\dot{Q} = \dot{m} c_p (T_e - T_i) = (0.3\ \text{kg/s})(4{,}187\ \text{J/(kg}\cdot\text{K)})(115 - 15)\ \text{K} = 125{,}610\ \text{W} = 125.6\ \text{kW}$$
>
> **Step 3: Logarithmic mean temperature difference**
> $$\Delta T_i = T_s - T_i = 120 - 15 = 105{}^\circ\text{C}, \qquad \Delta T_e = T_s - T_e = 120 - 115 = 5{}^\circ\text{C}$$
> $$\Delta T_{\ln} = \frac{\Delta T_i - \Delta T_e}{\ln(\Delta T_i / \Delta T_e)} = \frac{105 - 5}{\ln(105 / 5)} = \frac{100}{\ln(21)} = 32.85{}^\circ\text{C}$$
> *(Notice that the arithmetic mean would be $(105 + 5)/2 = 55{}^\circ\text{C}$, which is wrong by 67%!)*
>
> **Step 4: Surface area and required tube length**
> $$A_s = \frac{\dot{Q}}{h \Delta T_{\ln}} = \frac{125{,}610\ \text{W}}{(800\ \text{W/(m}^2\cdot\text{K)})(32.85\ \text{K})} = 4.780\ \text{m}^2$$
> $$L = \frac{A_s}{\pi D} = \frac{4.780\ \text{m}^2}{\pi(0.025\ \text{m})} = 60.9\ \text{m}$$
>
> > [!success] Answer
> > Required heat rate **$\dot{Q} = 125.6\ \text{kW}$** and tube length **$L = 60.9\ \text{m}$** (corresponding to $\text{NTU} = 3.04$).

---

## 6. Internal forced convection correlations

Once you know the flow regime from $Re_D$ (using $D_h = 4A_c/p$ for noncircular ducts), selecting the right Nusselt correlation depends on whether the flow is laminar or turbulent, and whether the thermal entry region is long.

![[conv-06-internal-correlations-map.webp|480]]
*Figure 6: Fully developed Nusselt number vs. Reynolds number in a smooth circular tube, from constant laminar values ($3.66$ and $4.36$) across transition to turbulent Gnielinski and Dittus-Boelter curves.*

### Laminar flow in tubes and ducts ($Re_D \le 2300$)

In fully developed laminar flow, there are no eddies, so heat crosses the fluid strictly by radial conduction. Remarkably, **$Nu_D$ becomes a pure geometric constant**, independent of both $Re_D$ and $Pr$:

| Cross-Section Geometry | $Nu$ ($T_s = \text{const}$) | $Nu$ ($q''_s = \text{const}$) | Friction Factor $f \cdot Re$ |
| :--- | :--- | :--- | :--- |
| **Circular tube** | **$3.66$** | **$4.36$** | $64.0$ |
| **Square duct** ($a/b = 1$) | $2.98$ | $3.61$ | $56.9$ |
| **Rectangular duct** ($a/b = 2$) | $3.39$ | $4.12$ | $62.2$ |
| **Rectangular duct** ($a/b = 4$) | $4.44$ | $5.33$ | $72.9$ |
| **Parallel plates** ($a/b = \infty$) | $7.54$ | $8.24$ | $96.0$ |
| **Equilateral triangle** | $2.47$ | $3.11$ | $53.3$ |

> [!tip] Quick fact
> Memorize the two circular-tube laminar constants cold: **$Nu = 3.66$** for constant surface temperature ($T_s = \text{const}$) and **$Nu = 4.36$** for constant surface heat flux ($q''_s = \text{const}$). Notice also that because $h = Nu \cdot k / D$, a **smaller-diameter** laminar tube has a **higher** $h$ ($h \propto 1/D$).

**Developing laminar flow (short tubes or high-$Pr$ oils):**

When the tube length $L$ is shorter than or comparable to the thermal entry length $L_t \approx 0.05 Re_D Pr D$, the thin inlet boundary layer raises the average $Nu$ well above $3.66$. For a circular tube with $T_s = \text{const}$ and hydrodynamically developed flow, use the **Hausen (Edwards) correlation**:

$$Nu_D = 3.66 + \frac{0.065 (D/L) Re_D Pr}{1 + 0.04 \left[(D/L) Re_D Pr\right]^{2/3}} = 3.66 + \frac{0.065\,Gz}{1 + 0.04\,Gz^{2/3}}$$

If both velocity and temperature develop together from the inlet and viscosity varies significantly with temperature ($T_s = \text{const}$, $Gz > 10$), use the **Sieder-Tate laminar correlation**:

$$Nu_D = 1.86 \left(\frac{Re_D Pr D}{L}\right)^{1/3} \left(\frac{\mu_b}{\mu_s}\right)^{0.14}$$

### Turbulent flow in tubes and ducts

In turbulent flow, almost the entire temperature drop occurs across the razor-thin viscous sublayer right at the wall. Two practical consequences follow: (1) the wall thermal boundary condition ($T_s = \text{const}$ vs. $q''_s = \text{const}$) makes very little difference except for liquid metals, and (2) circular-tube correlations apply to **noncircular ducts** and **concentric annuli** ($D_h = D_o - D_i$) simply by substituting $D_h$ for $D$.

**1. Dittus-Boelter equation (the board-exam workhorse):**

Valid for smooth tubes, $Re_D \ge 10{,}000$, $0.7 \le Pr \le 160$, $L/D \ge 10$, and moderate wall-to-bulk temperature differences (all properties at $T_b$):

$$Nu_D = 0.023 Re_D^{0.8} Pr^n, \qquad n = \begin{cases} 0.4 & \text{for heating } (T_s > T_b) \\ 0.3 & \text{for cooling } (T_s < T_b) \end{cases}$$

**2. Sieder-Tate equation (large viscosity variation between wall and bulk):**

Valid for $Re_D \ge 10{,}000$, $0.7 \le Pr \le 16{,}700$, $L/D \ge 10$:

$$Nu_D = 0.027 Re_D^{0.8} Pr^{1/3} \left(\frac{\mu_b}{\mu_s}\right)^{0.14}$$

Evaluate all properties at $T_b$, except $\mu_s$ at $T_s$.

**3. Gnielinski equation (highest accuracy, covers transition down to $Re_D = 3000$):**

Dittus-Boelter can have errors up to $\pm 25\%$. Gnielinski reduces that error below $\pm 10\%$ across $3{,}000 \le Re_D \le 5 \times 10^6$ and $0.5 \le Pr \le 2{,}000$:

$$Nu_D = \frac{(f/8)(Re_D - 1000) Pr}{1 + 12.7(f/8)^{1/2}\left(Pr^{2/3} - 1\right)}$$

For smooth tubes, obtain the Darcy friction factor $f$ from Petukhov's explicit formula:

$$f = \left(0.790 \ln Re_D - 1.64\right)^{-2} \qquad (3{,}000 \le Re_D \le 5 \times 10^6)$$

For **rough tubes**, compute $f$ from the Colebrook or Haaland equation (from [[Pipe Flow, Losses and Networks]]) and plug it into Gnielinski's formula. Wall roughness disrupts the viscous sublayer and can double $h$, though the benefit saturates once $f > 4 f_{\text{smooth}}$.

> [!example] Worked Example 6: Turbulent water in an electrically heated tube (Çengel Ex. 13-5)
> Water flows at $\dot{V} = 10\ \text{L/min}$ through a smooth $D = 3\ \text{cm}$ ID, $L = 5\ \text{m}$ long tube wrapped with a uniform electric resistance heater ($q''_s = \text{const}$). Water enters at $T_i = 15{}^\circ\text{C}$ and leaves at $T_e = 65{}^\circ\text{C}$. Find (a) the required heater power rating and (b) the inner wall temperature at the tube exit.
>
> **Step 1: Bulk mean temperature and water properties**
> $$T_b = \frac{15 + 65}{2} = 40{}^\circ\text{C}$$
> Water at $40{}^\circ\text{C}$ (Çengel Table A-15): $\rho = 992.1\ \text{kg/m}^3$, $c_p = 4{,}179\ \text{J/(kg}\cdot\text{K)}$, $k = 0.631\ \text{W/(m}\cdot\text{K)}$, $\nu = 0.658 \times 10^{-6}\ \text{m}^2/\text{s}$, $Pr = 4.32$.
>
> **Step 2: Mass flow rate, heater power, and surface heat flux**
> $$\dot{V} = \frac{10\ \text{L/min}}{(1000\ \text{L/m}^3)(60\ \text{s/min})} = 1.667 \times 10^{-4}\ \text{m}^3/\text{s}$$
> $$\dot{m} = \rho \dot{V} = (992.1\ \text{kg/m}^3)(1.667 \times 10^{-4}\ \text{m}^3/\text{s}) = 0.1653\ \text{kg/s}$$
> $$\dot{Q} = \dot{m} c_p (T_e - T_i) = (0.1653\ \text{kg/s})(4{,}179\ \text{J/(kg}\cdot\text{K)})(65 - 15)\ \text{K} = 34{,}550\ \text{W} = 34.6\ \text{kW}$$
> $$A_s = \pi D L = \pi(0.03\ \text{m})(5\ \text{m}) = 0.4712\ \text{m}^2$$
> $$q''_s = \frac{\dot{Q}}{A_s} = \frac{34{,}550\ \text{W}}{0.4712\ \text{m}^2} = 73{,}320\ \text{W/m}^2$$
>
> **Step 3: Reynolds number and convection coefficient**
> $$A_c = \frac{\pi D^2}{4} = \frac{\pi(0.03\ \text{m})^2}{4} = 7.069 \times 10^{-4}\ \text{m}^2$$
> $$V_{\text{avg}} = \frac{\dot{V}}{A_c} = \frac{1.667 \times 10^{-4}\ \text{m}^3/\text{s}}{7.069 \times 10^{-4}\ \text{m}^2} = 0.2358\ \text{m/s}$$
> $$Re_D = \frac{V_{\text{avg}} D}{\nu} = \frac{(0.2358\ \text{m/s})(0.03\ \text{m})}{0.658 \times 10^{-6}\ \text{m}^2/\text{s}} = 10{,}750$$
> Since $Re_D > 10{,}000$ and $L_t \approx 10D = 0.3\ \text{m} \ll 5\ \text{m}$, the flow is fully developed turbulent. Using Dittus-Boelter for **heating** ($n = 0.4$):
> $$Nu_D = 0.023 (10{,}750)^{0.8} (4.32)^{0.4} = 69.4$$
> $$h = \frac{Nu_D k}{D} = \frac{(69.4)(0.631\ \text{W/(m}\cdot\text{K)})}{0.03\ \text{m}} = 1{,}459\ \text{W/(m}^2\cdot\text{K)}$$
> *(Check with Gnielinski: $f = (0.790 \ln 10{,}750 - 1.64)^{-2} = 0.03085$, which gives $Nu = 70.5$ and $h = 1{,}483\ \text{W/(m}^2\cdot\text{K)}$, within 1.6%.)*
>
> **Step 4: Exit wall temperature**
> $$T_{s,\text{exit}} = T_e + \frac{q''_s}{h} = 65{}^\circ\text{C} + \frac{73{,}320\ \text{W/m}^2}{1{,}459\ \text{W/(m}^2\cdot\text{K)}} = 65 + 50.3 = 115.3{}^\circ\text{C}$$
>
> > [!success] Answer
> > Heater power rating: **$\dot{Q} = 34.6\ \text{kW}$**; inner wall temperature at exit: **$T_{s,\text{exit}} = 115{}^\circ\text{C}$**.

> [!example] Worked Example 7: Heat loss from a square air duct (Çengel Ex. 13-6)
> Hot air at $1\ \text{atm}$ and $T_i = 80{}^\circ\text{C}$ enters an $L = 8\ \text{m}$ long uninsulated square duct ($a = 0.20\ \text{m}$ per side) at $\dot{V} = 0.15\ \text{m}^3/\text{s}$. The duct wall is nearly isothermal at $T_s = 60{}^\circ\text{C}$. Find the air exit temperature $T_e$ and the heat loss rate $\dot{Q}$.
>
> **Step 1: Initial property evaluation**
> Because $T_e$ is unknown, evaluate air properties at the inlet temperature $80{}^\circ\text{C}$ first (and verify afterward):
> $\rho = 0.9994\ \text{kg/m}^3$, $c_p = 1{,}008\ \text{J/(kg}\cdot\text{K)}$, $k = 0.02953\ \text{W/(m}\cdot\text{K)}$, $\nu = 2.097 \times 10^{-5}\ \text{m}^2/\text{s}$, $Pr = 0.7154$.
>
> **Step 2: Hydraulic diameter, velocity, and Reynolds number**
> $$D_h = \frac{4 A_c}{p} = \frac{4 a^2}{4 a} = a = 0.20\ \text{m}$$
> $$V_{\text{avg}} = \frac{\dot{V}}{a^2} = \frac{0.15\ \text{m}^3/\text{s}}{(0.20\ \text{m})^2} = 3.75\ \text{m/s}$$
> $$Re_D = \frac{V_{\text{avg}} D_h}{\nu} = \frac{(3.75\ \text{m/s})(0.20\ \text{m})}{2.097 \times 10^{-5}\ \text{m}^2/\text{s}} = 35{,}765$$
>
> **Step 3: Turbulent Nusselt number (cooling: $n = 0.3$)**
> $$Nu_D = 0.023 (35{,}765)^{0.8} (0.7154)^{0.3} = 91.4$$
> $$h = \frac{Nu_D k}{D_h} = \frac{(91.4)(0.02953\ \text{W/(m}\cdot\text{K)})}{0.20\ \text{m}} = 13.49\ \text{W/(m}^2\cdot\text{K)}$$
>
> **Step 4: Exit temperature and heat loss**
> $$A_s = 4 a L = 4(0.20\ \text{m})(8\ \text{m}) = 6.40\ \text{m}^2$$
> $$\dot{m} = \rho \dot{V} = (0.9994\ \text{kg/m}^3)(0.15\ \text{m}^3/\text{s}) = 0.1499\ \text{kg/s}$$
> $$T_e = T_s - (T_s - T_i) \exp\!\left(-\frac{h A_s}{\dot{m} c_p}\right) = 60 - (60 - 80) \exp\!\left(-\frac{13.49 \times 6.40}{0.1499 \times 1{,}008}\right) = 60 + 20\exp(-0.5715) = 71.3{}^\circ\text{C}$$
> $$\dot{Q} = \dot{m} c_p (T_i - T_e) = (0.1499\ \text{kg/s})(1{,}008\ \text{J/(kg}\cdot\text{K)})(80 - 71.29)\ \text{K} = 1{,}316\ \text{W}$$
>
> > [!success] Answer
> > Air exit temperature **$T_e = 71.3{}^\circ\text{C}$** and duct heat loss **$\dot{Q} = 1.32\ \text{kW}$**.

> [!example] Worked Example 8: Laminar oil flow (fully developed vs. thermal entry effect)
> Engine oil ($T_b = 40{}^\circ\text{C}$: $k = 0.1444\ \text{W/(m}\cdot\text{K)}$, $\mu = 0.2177\ \text{kg/(m}\cdot\text{s)}$, $Pr = 2962$) flows at $\dot{m} = 0.05\ \text{kg/s}$ through a $D = 2\ \text{cm}$ ID, $L = 4\ \text{m}$ long tube held at constant wall temperature $T_s = 80{}^\circ\text{C}$. Compare the convection coefficient $h$ assuming fully developed flow against the Hausen developing-flow correlation.
>
> **Step 1: Reynolds number and thermal entry length**
> $$Re_D = \frac{4 \dot{m}}{\pi D \mu} = \frac{4(0.05\ \text{kg/s})}{\pi(0.02\ \text{m})(0.2177\ \text{kg/(m}\cdot\text{s)})} = 14.62 \ll 2300 \quad (\text{laminar})$$
> $$L_{t,\text{lam}} = 0.05 Re_D Pr D = 0.05(14.62)(2962)(0.02\ \text{m}) = 43.3\ \text{m} \gg L = 4\ \text{m}$$
> The entire $4\ \text{m}$ tube lies inside the thermal entrance region.
>
> **Step 2: Fully developed estimate vs. Hausen entry-region correlation**
> Fully developed ($Nu = 3.66$):
> $$h_{\text{fd}} = \frac{3.66\,k}{D} = \frac{(3.66)(0.1444\ \text{W/(m}\cdot\text{K)})}{0.02\ \text{m}} = 26.4\ \text{W/(m}^2\cdot\text{K)}$$
> Graetz number and Hausen correlation:
> $$Gz = \frac{D}{L} Re_D Pr = \frac{0.02}{4}(14.62)(2962) = 216.5$$
> $$Nu_D = 3.66 + \frac{0.065(216.5)}{1 + 0.04(216.5)^{2/3}} = 3.66 + \frac{14.07}{1 + 1.441} = 9.42$$
> $$h_{\text{dev}} = \frac{9.42\,k}{D} = \frac{(9.42)(0.1444\ \text{W/(m}\cdot\text{K)})}{0.02\ \text{m}} = 68.0\ \text{W/(m}^2\cdot\text{K)}$$
>
> **Physical insight:** Because oil has a large Prandtl number, the thermal boundary layer remains thin throughout the $4\ \text{m}$ tube. As a result, the true average $h$ is more than 2.5 times higher than the fully developed value.
>
> > [!success] Answer
> > Fully developed estimate **$h_{\text{fd}} = 26.4\ \text{W/(m}^2\cdot\text{K)}$** vs. developing-flow **$h_{\text{dev}} = 68.0\ \text{W/(m}^2\cdot\text{K)}$**.

---

## 7. Natural (free) convection correlations and enclosures

When a heated body sits in still air or water, the fluid layer touching the body warms up, expands, and becomes lighter than the cooler surrounding fluid. Gravity pulls the denser surrounding fluid downward and pushes the lighter warm fluid upward to drive a **buoyancy plume**. Because the velocities are small (typically under $1\ \text{m/s}$), natural convection coefficients are much smaller than forced convection coefficients, which means **radiation is often comparable in magnitude to natural convection** and cannot be ignored in room-air problems.

### Buoyancy physics and the Grashof and Rayleigh numbers

Under the **Boussinesq approximation**, density variation is ignored everywhere except in the gravitational buoyancy term, where $\rho_\infty - \rho = \rho \beta (T - T_\infty)$. Here $\beta$ is the **volume expansion coefficient** ($\text{K}^{-1}$):

$$\beta = -\frac{1}{\rho}\left(\frac{\partial \rho}{\partial T}\right)_P$$

For any **ideal gas** (such as air), differentiating $\rho = P/(RT)$ at constant pressure gives a formula you must know by heart:

$$\beta_{\text{ideal gas}} = \frac{1}{T_f} \qquad \text{(with } T_f \text{ in Kelvin!)}$$

Using $T_f$ in ${}^\circ\text{C}$ inside $\beta = 1/T_f$ is one of the most frequent exam errors in heat transfer. For liquids, look up $\beta$ directly in property tables.

Balancing buoyancy forces against viscous forces gives the **Grashof number** $Gr_L$, and multiplying by $Pr$ gives the **Rayleigh number** $Ra_L$:

$$Gr_L = \frac{g \beta |T_s - T_\infty| L_c^3}{\nu^2}, \qquad Ra_L = Gr_L Pr = \frac{g \beta |T_s - T_\infty| L_c^3}{\nu \alpha}$$

Just as $Re_L$ governs transition in forced convection, **$Ra_L$ governs transition in natural convection**. For a vertical plate, the boundary layer transitions from laminar to turbulent near **$Ra_{cr} \approx 10^9$**.

### Characteristic length $L_c$ and standard correlations

In natural convection, orientation controls the flow because the surface itself can either guide or obstruct the rising plume.

![[conv-07-natural-convection-orientations.webp|480]]
*Figure 7: Buoyancy plume paths, characteristic lengths $L_c$, and Nusselt correlations for vertical plates, horizontal hot-up and hot-down plates, and horizontal cylinders.*

Evaluate all fluid properties at the film temperature $T_f = (T_s + T_\infty)/2$ (Çengel Table 14-1):

| Geometry | Characteristic Length $L_c$ | Rayleigh Range | Nusselt Correlation |
| :--- | :--- | :--- | :--- |
| **Vertical plate** (laminar) | Height $L$ | $10^4\text{ to }10^9$ | $Nu = 0.59 Ra_L^{1/4}$ |
| **Vertical plate** (turbulent) | Height $L$ | $10^9\text{ to }10^{13}$ | $Nu = 0.10 Ra_L^{1/3}$ |
| **Vertical plate** (all $Ra$, Churchill-Chu) | Height $L$ | Entire range | $Nu = \left\{0.825 + \dfrac{0.387 Ra_L^{1/6}}{\left[1 + (0.492/Pr)^{9/16}\right]^{8/27}}\right\}^2$ |
| **Inclined plate** ($\theta \le 60{}^\circ$ from vertical) | Length $L$ | Use vertical formula | Replace $g$ with $g \cos\theta$ (cold-up / hot-down face) |
| **Horizontal plate: hot up** (or cold down) | $L_c = A_s / p$ | $10^4\text{ to }10^7$ / $10^7\text{ to }10^{11}$ | $Nu = 0.54 Ra_L^{1/4}$ (lam) / $Nu = 0.15 Ra_L^{1/3}$ (turb) |
| **Horizontal plate: hot down** (or cold up) | $L_c = A_s / p$ | $10^5\text{ to }10^{11}$ | $Nu = 0.27 Ra_L^{1/4}$ |
| **Horizontal cylinder** (Churchill-Chu) | Diameter $D$ | $Ra_D \le 10^{12}$ | $Nu = \left\{0.60 + \dfrac{0.387 Ra_D^{1/6}}{\left[1 + (0.559/Pr)^{9/16}\right]^{8/27}}\right\}^2$ |
| **Sphere** (Churchill, $Pr \ge 0.7$) | Diameter $D$ | $Ra_D \le 10^{11}$ | $Nu = 2 + \dfrac{0.589 Ra_D^{1/4}}{\left[1 + (0.469/Pr)^{9/16}\right]^{4/9}}$ |

Look at two structural insights built into that table:

1. **Why hot-up beats hot-down by roughly 2 to 1:** On a heated upward-facing plate (or a cooled downward-facing plate), buoyant fluid rises (or sinks) straight off the surface while fresh ambient fluid sweeps in from the edges. On a heated downward-facing plate, the plate blocks the warm fluid from rising; heat must travel horizontally to the edges before escaping, which cuts $h$ roughly in half.
2. **Vertical cylinder rule:** A vertical cylinder of diameter $D$ and height $L$ can be treated as a flat vertical plate of height $L$ whenever curvature is small, specifically when $D \ge 35 L / Gr_L^{1/4}$.
3. **Why turbulent natural convection is independent of $L$:** In the turbulent correlations ($Nu = C Ra_L^{1/3}$), notice that $h = (k / L_c) C (L_c^3)^{1/3} = C k (g \beta \Delta T / \nu \alpha)^{1/3}$. The length $L_c$ cancels out completely.

### Simplified free-convection equations for air at $1\ \text{atm}$ (Holman Table 7-2)

When air at atmospheric pressure is the medium and no full property table is provided, Holman's dimensional shortcuts give $h$ directly in $\text{W/(m}^2\cdot\text{K)}$ (with $\Delta T = |T_s - T_\infty|$ in $\text{K}$ or ${}^\circ\text{C}$, and $L, D$ in meters):

| Geometry (Air at $1\ \text{atm}$) | Laminar ($10^4 < Ra < 10^9$) | Turbulent ($Ra > 10^9$) |
| :--- | :--- | :--- |
| **Vertical plate or cylinder** | $h = 1.42 \left(\Delta T / L\right)^{1/4}$ | $h = 1.31 (\Delta T)^{1/3}$ |
| **Horizontal cylinder** | $h = 1.32 \left(\Delta T / D\right)^{1/4}$ | $h = 1.24 (\Delta T)^{1/3}$ |
| **Horizontal plate: hot up** (or cold down) | $h = 1.32 \left(\Delta T / L\right)^{1/4}$ | $h = 1.52 (\Delta T)^{1/3}$ |
| **Horizontal plate: hot down** (or cold up) | $h = 0.59 \left(\Delta T / L\right)^{1/4}$ | (remains stratified) |

### Natural convection inside enclosures

Inside a closed air gap (such as a double-pane window of spacing $L$ and height $H$ between walls at $T_1$ and $T_2$), fluid cannot escape to infinity; it circulates in closed rolls. We express heat transfer via an **effective thermal conductivity** $k_{\text{eff}} = k \cdot Nu$:

$$\dot{Q} = k_{\text{eff}} A \frac{T_1 - T_2}{L}, \qquad Nu = \frac{h L}{k}$$

- **Horizontal enclosure heated from above:** warm light air sits stably on top of cool heavy air. No convection currents form, so **$Nu = 1$** (pure conduction).
- **Horizontal enclosure heated from below:** fluid remains motionless ($Nu = 1$) until the Rayleigh number based on spacing $L$ exceeds the **critical Rayleigh number $Ra_L > 1708$**, where Bénard convection cells appear.
- **Vertical rectangular enclosure** (double-pane window, Berkovsky-Polevikov, $1 \le H/L \le 10$, $Pr < 10^5$):
  $$Nu = 0.22 \left(\frac{Pr}{0.2 + Pr} Ra_L\right)^{0.28} \left(\frac{H}{L}\right)^{-1/4}$$

> [!example] Worked Example 9: Horizontal hot-water pipe in a room, convection vs. radiation (Çengel Ex. 14-1)
> A $L = 6\ \text{m}$ long, $D = 8\ \text{cm}$ OD horizontal pipe carrying hot water has a surface temperature of $T_s = 70{}^\circ\text{C}$ and emissivity $\varepsilon = 0.80$ in a large room whose air and walls are at $T_\infty = 20{}^\circ\text{C}$. Find (a) the natural convection heat loss, (b) the radiation heat loss, and (c) check $h$ with Holman's simplified air formula.
>
> **Step 1: Film temperature and air properties**
> $$T_f = \frac{70 + 20}{2} = 45{}^\circ\text{C} = 318.15\ \text{K}$$
> Air at $45{}^\circ\text{C}$ (Çengel Table A-22): $k = 0.02699\ \text{W/(m}\cdot\text{K)}$, $\nu = 1.749 \times 10^{-5}\ \text{m}^2/\text{s}$, $Pr = 0.7241$.
> $$\beta = \frac{1}{T_f} = \frac{1}{318.15\ \text{K}} = 3.143 \times 10^{-3}\ \text{K}^{-1}$$
>
> **Step 2: Rayleigh number and Churchill-Chu Nusselt number**
> $$Ra_D = \frac{g \beta (T_s - T_\infty) D^3}{\nu^2} Pr = \frac{(9.81\ \text{m/s}^2)(3.143 \times 10^{-3}\ \text{K}^{-1})(70 - 20\ \text{K})(0.08\ \text{m})^3}{(1.749 \times 10^{-5}\ \text{m}^2/\text{s})^2}(0.7241) = 1.869 \times 10^6$$
> $$Nu_D = \left\{0.60 + \frac{0.387(1.869 \times 10^6)^{1/6}}{\left[1 + (0.559/0.7241)^{9/16}\right]^{8/27}}\right\}^2 = \left\{0.60 + \frac{0.387(11.10)}{(1 + 0.8649)^{0.2963}}\right\}^2 = (0.60 + 3.571)^2 = 17.40$$
>
> **Step 3: Natural convection coefficient and heat loss**
> $$h = \frac{Nu_D k}{D} = \frac{(17.40)(0.02699\ \text{W/(m}\cdot\text{K)})}{0.08\ \text{m}} = 5.87\ \text{W/(m}^2\cdot\text{K)}$$
> $$A_s = \pi D L = \pi(0.08\ \text{m})(6\ \text{m}) = 1.508\ \text{m}^2$$
> $$\dot{Q}_{\text{nat}} = h A_s (T_s - T_\infty) = (5.87\ \text{W/(m}^2\cdot\text{K)})(1.508\ \text{m}^2)(70 - 20)\ \text{K} = 442.5\ \text{W}$$
>
> **Step 4: Parallel radiation loss and simplified air check**
> $$\dot{Q}_{\text{rad}} = \varepsilon \sigma A_s \left(T_s^4 - T_{\text{surr}}^4\right) = (0.80)(5.67 \times 10^{-8}\ \text{W/(m}^2\cdot\text{K}^4))(1.508\ \text{m}^2)\left(343.15^4 - 293.15^4\right)\ \text{K}^4 = 443.3\ \text{W}$$
> $$\dot{Q}_{\text{total}} = \dot{Q}_{\text{nat}} + \dot{Q}_{\text{rad}} = 442.5 + 443.3 = 885.8\ \text{W}$$
> Holman simplified air check: $h_{\text{simp}} = 1.32 (\Delta T / D)^{1/4} = 1.32 (50 / 0.08)^{1/4} = 6.60\ \text{W/(m}^2\cdot\text{K)}$ (within 12%, fast for sanity checks).
>
> **Physical insight:** At $\varepsilon = 0.80$, radiation accounts for **50% of the total heat loss** from this pipe. Ignoring radiation in still-air problems cuts the true heat loss in half.
>
> > [!success] Answer
> > Natural convection **$\dot{Q}_{\text{nat}} = 443\ \text{W}$** ($h = 5.87\ \text{W/(m}^2\cdot\text{K)}$); radiation **$\dot{Q}_{\text{rad}} = 443\ \text{W}$**; total **$\dot{Q}_{\text{total}} = 886\ \text{W}$**.

> [!example] Worked Example 10: Effect of orientation on a heated square plate (Çengel Ex. 14-2)
> A $0.6\ \text{m} \times 0.6\ \text{m}$ thin square plate with one side insulated has its exposed surface at $T_s = 90{}^\circ\text{C}$ in still room air at $T_\infty = 30{}^\circ\text{C}$. Compare the natural convection heat transfer rate when the exposed surface is (a) vertical, (b) horizontal facing upward, and (c) horizontal facing downward.
>
> **Step 1: Film temperature and air properties**
> $$T_f = \frac{90 + 30}{2} = 60{}^\circ\text{C} = 333.15\ \text{K}$$
> Air at $60{}^\circ\text{C}$: $k = 0.02808\ \text{W/(m}\cdot\text{K)}$, $\nu = 1.896 \times 10^{-5}\ \text{m}^2/\text{s}$, $Pr = 0.7202$, $\beta = 1/333.15 = 3.002 \times 10^{-3}\ \text{K}^{-1}$.
> Exposed area: $A_s = (0.6\ \text{m})^2 = 0.36\ \text{m}^2$.
>
> **Step 2: (a) Vertical orientation ($L_c = L = 0.6\ \text{m}$)**
> $$Ra_L = \frac{(9.81)(3.002 \times 10^{-3})(90 - 30)(0.6)^3}{(1.896 \times 10^{-5})^2}(0.7202) = 7.646 \times 10^8$$
> Using Churchill-Chu for a vertical plate:
> $$Nu_L = \left\{0.825 + \frac{0.387(7.646 \times 10^8)^{1/6}}{\left[1 + (0.492/0.7202)^{9/16}\right]^{8/27}}\right\}^2 = 113.3$$
> $$h_v = \frac{(113.3)(0.02808)}{0.6} = 5.30\ \text{W/(m}^2\cdot\text{K)}, \qquad \dot{Q}_v = (5.30)(0.36)(60) = 114.6\ \text{W}$$
>
> **Step 3: (b) Horizontal hot surface facing upward ($L_c = A_s / p = 0.36 / 2.4 = 0.15\ \text{m}$)**
> $$Ra_L = \frac{(9.81)(3.002 \times 10^{-3})(60)(0.15)^3}{(1.896 \times 10^{-5})^2}(0.7202) = 1.195 \times 10^7$$
> Since $10^7 < Ra_L < 10^{11}$ (turbulent range for hot-up):
> $$Nu_L = 0.15 Ra_L^{1/3} = 0.15(1.195 \times 10^7)^{1/3} = 34.3$$
> $$h_{\text{up}} = \frac{(34.3)(0.02808)}{0.15} = 6.42\ \text{W/(m}^2\cdot\text{K)}, \qquad \dot{Q}_{\text{up}} = (6.42)(0.36)(60) = 138.7\ \text{W}$$
>
> **Step 4: (c) Horizontal hot surface facing downward ($L_c = 0.15\ \text{m}$, same $Ra_L = 1.195 \times 10^7$)**
> $$Nu_L = 0.27 Ra_L^{1/4} = 0.27(1.195 \times 10^7)^{1/4} = 15.9$$
> $$h_{\text{dn}} = \frac{(15.9)(0.02808)}{0.15} = 2.97\ \text{W/(m}^2\cdot\text{K)}, \qquad \dot{Q}_{\text{dn}} = (2.97)(0.36)(60) = 64.2\ \text{W}$$
>
> > [!success] Answer
> > (a) Vertical: **$\dot{Q}_v = 115\ \text{W}$**; (b) Horizontal hot-up: **$\dot{Q}_{\text{up}} = 139\ \text{W}$**; (c) Horizontal hot-down: **$\dot{Q}_{\text{dn}} = 64.2\ \text{W}$** (less than half of hot-up).

---

## 8. Mixed convection and radiation pairing

Real engineering equipment rarely sits in perfectly still air or a hurricane. A low-speed cooling fan blowing past a hot transformer or heated vertical panel produces **both** forced flow and buoyancy plumes at the same time. How do you know whether you can safely ignore natural convection, ignore forced convection, or combine both?

Compare the ratio of buoyancy forces ($Gr_L$) to the square of inertial forces ($Re_L^2$), known as the **Richardson number** $\text{Ri} = Gr_L / Re_L^2$:

![[conv-08-mixed-convection-map.webp|480]]
*Figure 8: Decision map for forced, mixed, and natural convection based on the Richardson number $Gr_L / Re_L^2$.*

- **$Gr_L / Re_L^2 < 0.1$:** forced convection dominates; natural convection is negligible (error $< 10\%$).
- **$0.1 \le Gr_L / Re_L^2 \le 10$:** **mixed convection**; neither mechanism can be neglected.
- **$Gr_L / Re_L^2 > 10$:** natural convection dominates; forced convection is negligible.

In the mixed regime ($0.1 \le Gr_L / Re_L^2 \le 10$), combine the independently calculated forced and natural Nusselt numbers using Churchill's superposition rule:

$$Nu_{\text{comb}} = \left(Nu_{\text{forced}}^n \pm Nu_{\text{natural}}^n\right)^{1/n}$$

- Use the **$+$ sign** for **assisting flow** (buoyancy pushes fluid in the same direction as the forced stream, such as upward airflow over a hot vertical plate) and for **transverse (cross) flow**.
- Use the **$-$ sign** for **opposing flow** (buoyancy fights the forced stream, such as downward airflow over a hot vertical plate).
- Use **$n = 3$** for vertical surfaces (and $n = 3.5\text{ to }4$ for horizontal plates or transverse cylinders).

### Parallel convection and radiation in circuit form

Whenever a surface exchanges heat with a transparent gas (like air) and surrounding walls at $T_{\text{surr}} \approx T_\infty$, convection and radiation act in **parallel** from the same surface area $A_s$:

$$\dot{Q}_{\text{total}} = \dot{Q}_{\text{conv}} + \dot{Q}_{\text{rad}} = (h_{\text{conv}} + h_{\text{rad}}) A_s (T_s - T_\infty)$$

where the linearized radiation coefficient (introduced in [[Steady-State Conduction and Thermal Resistance Networks]]) is:

$$h_{\text{rad}} = \varepsilon \sigma (T_s + T_{\text{surr}})(T_s^2 + T_{\text{surr}}^2) \qquad \text{(with } T_s, T_{\text{surr}} \text{ in K)}$$

For a surface near room temperature with $\varepsilon \approx 0.9$, $h_{\text{rad}} \approx 5\text{ to }6\ \text{W/(m}^2\cdot\text{K)}$, which is right on par with natural convection in air ($3\text{ to }8\ \text{W/(m}^2\cdot\text{K)}$). That is why combined-mode problems in still air almost always include radiation, whereas high-speed water forced convection ($h_{\text{conv}} \sim 2{,}000\ \text{W/(m}^2\cdot\text{K)}$) swamps radiation completely.

> [!example] Worked Example 11: Checking the mixed-convection regime on a heated panel
> A $L = 0.5\ \text{m}$ tall vertical electronics panel at $T_s = 80{}^\circ\text{C}$ is cooled by upward air at $T_\infty = 20{}^\circ\text{C}$ ($\nu = 1.798 \times 10^{-5}\ \text{m}^2/\text{s}$ at $T_f = 50{}^\circ\text{C}$). Classify the convection regime for air velocities of (a) $V = 0.3\ \text{m/s}$, (b) $V = 1.0\ \text{m/s}$, and (c) $V = 4.0\ \text{m/s}$.
>
> **Step 1: Grashof number (same for all three velocities)**
> $$T_f = \frac{80 + 20}{2} = 50{}^\circ\text{C} = 323.15\ \text{K}, \qquad \beta = \frac{1}{323.15\ \text{K}} = 3.095 \times 10^{-3}\ \text{K}^{-1}$$
> $$Gr_L = \frac{g \beta (T_s - T_\infty) L^3}{\nu^2} = \frac{(9.81)(3.095 \times 10^{-3})(80 - 20)(0.5)^3}{(1.798 \times 10^{-5})^2} = 7.043 \times 10^8$$
>
> **Step 2: Reynolds number and $Gr_L / Re_L^2$ for each velocity**
> - **(a) $V = 0.3\ \text{m/s}$:**
>   $$Re_L = \frac{(0.3)(0.5)}{1.798 \times 10^{-5}} = 8.343 \times 10^3 \quad \Longrightarrow \quad \frac{Gr_L}{Re_L^2} = \frac{7.043 \times 10^8}{(8.343 \times 10^3)^2} = 10.1 > 10 \quad (\text{Pure natural dominates})$$
> - **(b) $V = 1.0\ \text{m/s}$:**
>   $$Re_L = \frac{(1.0)(0.5)}{1.798 \times 10^{-5}} = 2.781 \times 10^4 \quad \Longrightarrow \quad \frac{Gr_L}{Re_L^2} = \frac{7.043 \times 10^8}{(2.781 \times 10^4)^2} = 0.911 \quad (\text{Mixed convection})$$
> - **(c) $V = 4.0\ \text{m/s}$:**
>   $$Re_L = \frac{(4.0)(0.5)}{1.798 \times 10^{-5}} = 1.112 \times 10^5 \quad \Longrightarrow \quad \frac{Gr_L}{Re_L^2} = \frac{7.043 \times 10^8}{(1.112 \times 10^5)^2} = 0.057 < 0.1 \quad (\text{Pure forced dominates})$$
>
> > [!success] Answer
> > (a) $0.3\ \text{m/s}$: **Natural convection dominates** ($Gr/Re^2 = 10.1$); (b) $1.0\ \text{m/s}$: **Mixed convection** ($Gr/Re^2 = 0.91$); (c) $4.0\ \text{m/s}$: **Forced convection dominates** ($Gr/Re^2 = 0.057$).

---

## 9. Self-checks

Try each question before opening the answer.

> [!question]- Self-Check 1: Nusselt vs. Biot number
> Both $Nu = h L_c / k_f$ and $Bi = h L_c / k_s$ have the same algebraic form. What is the physical difference between them, and what does $Nu = 1$ mean?
>
> > [!success]- Answer
> > $Nu$ uses the **fluid** thermal conductivity $k_f$ and compares convective heat transfer across a fluid layer to pure conduction across the same stagnant fluid layer ($Nu = 1$ means pure conduction with no fluid motion). $Bi$ uses the **solid** thermal conductivity $k_s$ and compares internal conductive resistance of a solid body to external convective resistance at its surface.

> [!question]- Self-Check 2: Prandtl number and boundary-layer thickness
> Air has $Pr \approx 0.71$, engine oil has $Pr \approx 3000$, and liquid sodium has $Pr \approx 0.005$. Rank them from largest to smallest ratio of thermal-to-velocity boundary-layer thickness ($\delta_t / \delta$).
>
> > [!success]- Answer
> > Since $\delta_t / \delta \approx Pr^{-1/3}$: **liquid sodium ($\delta_t \gg \delta$) $>$ air ($\delta_t \approx \delta$) $>$ engine oil ($\delta_t \ll \delta$)**.

> [!question]- Self-Check 3: Flat-plate laminar average vs. local $h$
> In laminar flow over an isothermal flat plate of length $L$, the local convection coefficient at the trailing edge ($x = L$) is $h_L = 12\ \text{W/(m}^2\cdot\text{K)}$. What is the average convection coefficient over the entire plate?
>
> > [!success]- Answer
> > Because $h_x \propto x^{-1/2}$ in laminar flow, integrating from $0$ to $L$ gives $h_{\text{avg}} = 2 h_L = 2(12) = \mathbf{24\ \text{W/(m}^2\cdot\text{K)}}$.

> [!question]- Self-Check 4: Heating vs. cooling exponent in Dittus-Boelter
> Hot water at $90{}^\circ\text{C}$ flows turbulently ($Re_D = 40{,}000$) through a chilled condenser tube whose inner wall is at $30{}^\circ\text{C}$. Which Prandtl exponent $n$ should you use in $Nu = 0.023 Re_D^{0.8} Pr^n$, and why?
>
> > [!success]- Answer
> > Use **$n = 0.3$**, because the **fluid** inside the tube is being **cooled** ($T_s < T_b$). (The exponent $0.4$ is for heating the fluid, $T_s > T_b$.)

> [!question]- Self-Check 5: Laminar pipe diameter scaling
> Suppose fully developed laminar flow of oil inside a circular tube at constant wall temperature is switched to a tube of half the diameter ($D_2 = D_1 / 2$) while remaining fully developed laminar. How does $h$ change?
>
> > [!success]- Answer
> > For fully developed laminar flow at $T_s = \text{const}$, $Nu_D = 3.66$ is constant regardless of $Re_D$. Therefore $h = 3.66 k / D$, so halving $D$ **doubles $h$**.

> [!question]- Self-Check 6: Horizontal plate natural convection orientation
> A flat solar absorber panel at $80{}^\circ\text{C}$ loses heat by natural convection to $25{}^\circ\text{C}$ ambient air from both its top face and its bottom face. Which face loses more heat, and roughly by what factor?
>
> > [!success]- Answer
> > The **top face** (hot surface facing upward) loses roughly **twice as much heat** as the bottom face, because rising warm plumes detach freely from the top face, whereas the bottom face traps warm air beneath the plate until it spills around the edges ($Nu = 0.54 Ra^{1/4}$ or $0.15 Ra^{1/3}$ vs. $0.27 Ra^{1/4}$).

> [!question]- Self-Check 7: Double-pane window air gap
> If you make the air gap $L$ of a vertical double-pane window wider and wider (say from $1\ \text{cm}$ to $10\ \text{cm}$), does the heat loss keep decreasing indefinitely?
>
> > [!success]- Answer
> > No. For very narrow gaps ($L \lesssim 1\text{ to }1.5\ \text{cm}$), $Ra_L$ is small enough that air stays nearly stagnant ($Nu \approx 1$), so widening $L$ reduces conduction ($k/L$). Once the gap widens further, $Ra_L \propto L^3$ rises rapidly and natural convection cells develop inside the cavity. Those cells raise $k_{\text{eff}} = k\,Nu$ and offset the thicker gap.

---

## Board-Exam Solving Guide (Under 3 Minutes)

When a convection problem appears on the PIPE board exam, run this 5-step decision tree in order so you never grab the wrong formula or wrong property temperature:

1. **Identify the mode and geometry first:**
   - Is a fan, pump, wind, or pipe velocity given? If yes, start with **forced convection** (check $Gr/Re^2$ only if velocity is very low, under $\sim 1\ \text{m/s}$, on a hot surface in air).
   - If the fluid is still/quiescent, use **natural convection** (and check whether the problem also gives emissivity $\varepsilon$ for parallel radiation!).
   - Is the fluid flowing *over* a plate, cylinder, or sphere (**external**) or *inside* a pipe, tube, or duct (**internal**)?
2. **Pick the right reference temperature for properties:**
   - External forced or natural convection $\rightarrow$ **film temperature** $T_f = (T_s + T_\infty)/2$ (exception: Whitaker sphere uses $T_\infty$ + $\mu_s$ at $T_s$).
   - Internal forced convection $\rightarrow$ **bulk mean temperature** $T_b = (T_i + T_e)/2$.
   - Ideal gas at non-standard pressure? Scale $\nu = \nu_{1\,\text{atm}} / P_{\text{atm}}$.
   - Ideal gas in natural convection? Compute $\beta = 1 / T_f$ with **$T_f$ in Kelvin**.
3. **Compute the governing dimensionless number using the exact $L_c$:**
   - Flat plate: $L_c = L$ (length in flow direction), $Re_{cr} = 5 \times 10^5$.
   - Cylinder or sphere: $L_c = D$.
   - Pipe or duct: $L_c = D_h = 4A_c / p$ ($= D$ for circle, $= a$ for square, $= 2ab/(a+b)$ for rectangle, $= D_o - D_i$ for annulus); laminar cutoff $Re_D \le 2300$ (board habit $2000$), turbulent $Re_D \ge 10{,}000$.
   - Horizontal natural-convection plate: $L_c = A_s / p$ ($= a/4$ for a square of side $a$).
4. **Compute $Nu$, then $h = Nu \cdot k_f / L_c$:**
   - Sanity-check $h$ against the physical ranges in Section 1 (gases in free air: $3\text{ to }15$; forced air: $20\text{ to }150$; turbulent water in pipes: $1{,}000\text{ to }15{,}000\ \text{W/(m}^2\cdot\text{K)}$).
5. **Compute $\dot{Q}$ or $T_e$ with the right driving $\Delta T$:**
   - External surface: $\dot{Q} = h A_s (T_s - T_\infty)$.
   - Internal $q''_s = \text{const}$: $\dot{Q} = \dot{m} c_p (T_e - T_i) = q''_s A_s$, and $T_s(x) = T_m(x) + q''_s / h$.
   - Internal $T_s = \text{const}$: $\dot{Q} = h A_s \Delta T_{\ln}$ and $T_e = T_s - (T_s - T_i)\exp(-h A_s / \dot{m} c_p)$.

---

## Appendix A. Formula sheet

**Fundamentals and dimensionless groups**

- Newton's law of cooling: $\dot{Q} = h A_s (T_s - T_\infty)$
- Nusselt: $Nu = \dfrac{h L_c}{k_f}$
- Reynolds: $Re = \dfrac{\rho V L_c}{\mu} = \dfrac{V L_c}{\nu} = \dfrac{4\dot{m}}{\pi D \mu}$ (circular pipe)
- Prandtl: $Pr = \dfrac{\nu}{\alpha} = \dfrac{\mu c_p}{k_f}$
- Grashof & Rayleigh: $Gr = \dfrac{g \beta |T_s - T_\infty| L_c^3}{\nu^2}$, $\quad Ra = Gr \cdot Pr$, $\quad \beta_{\text{ideal gas}} = \dfrac{1}{T_f\,(\text{K})}$
- Chilton-Colburn analogy: $St \cdot Pr^{2/3} = \dfrac{C_f}{2} = \dfrac{f}{8}$

**External forced convection (properties at $T_f = (T_s + T_\infty)/2$)**

- Flat plate laminar ($Re_L \le 5 \times 10^5$): $Nu_x = 0.332 Re_x^{1/2} Pr^{1/3}$, $\quad Nu_L = 0.664 Re_L^{1/2} Pr^{1/3}$
- Flat plate turbulent ($5 \times 10^5 \le Re_L \le 10^7$): $Nu_L = 0.037 Re_L^{4/5} Pr^{1/3}$
- Flat plate mixed ($5 \times 10^5 < Re_L \le 10^7$): $Nu_L = (0.037 Re_L^{4/5} - 871) Pr^{1/3}$
- Cylinder (Churchill-Bernstein): $Nu_D = 0.3 + \dfrac{0.62 Re_D^{1/2} Pr^{1/3}}{\left[1+(0.4/Pr)^{2/3}\right]^{1/4}} \left[1+\left(\dfrac{Re_D}{282{,}000}\right)^{5/8}\right]^{4/5}$
- Cylinder (Hilpert): $Nu_D = C Re_D^m Pr^{1/3}$
- Sphere (Whitaker, properties at $T_\infty$, $\mu_s$ at $T_s$): $Nu_D = 2 + (0.4 Re_D^{1/2} + 0.06 Re_D^{2/3}) Pr^{0.4} (\mu_\infty / \mu_s)^{1/4}$

**Internal forced convection (properties at $T_b = (T_i + T_e)/2$)**

- Hydraulic diameter: $D_h = \dfrac{4 A_c}{p}$
- Energy balance: $\dot{Q} = \dot{m} c_p (T_e - T_i)$
- Isothermal wall ($T_s = \text{const}$): $T_e = T_s - (T_s - T_i)\exp\!\left(-\dfrac{h A_s}{\dot{m} c_p}\right)$, $\quad \dot{Q} = h A_s \Delta T_{\ln}$
- Laminar circular tube (fully developed): $Nu = 3.66$ ($T_s = \text{const}$), $\quad Nu = 4.36$ ($q''_s = \text{const}$)
- Laminar developing (Hausen, $T_s = \text{const}$): $Nu = 3.66 + \dfrac{0.065\,Gz}{1 + 0.04\,Gz^{2/3}}$, $\quad Gz = \dfrac{D}{L} Re_D Pr$
- Turbulent Dittus-Boelter ($Re \ge 10^4$): $Nu = 0.023 Re_D^{0.8} Pr^n$ ($n = 0.4$ heating, $0.3$ cooling)
- Turbulent Sieder-Tate: $Nu = 0.027 Re_D^{0.8} Pr^{1/3} (\mu_b / \mu_s)^{0.14}$
- Turbulent Gnielinski ($3000 \le Re \le 5 \times 10^6$): $Nu = \dfrac{(f/8)(Re_D - 1000) Pr}{1 + 12.7(f/8)^{1/2}(Pr^{2/3} - 1)}$, $\quad f = (0.790 \ln Re_D - 1.64)^{-2}$

**Natural and mixed convection (properties at $T_f = (T_s + T_\infty)/2$)**

- Vertical plate: $Nu = 0.59 Ra_L^{1/4}$ (lam), $0.10 Ra_L^{1/3}$ (turb), or Churchill-Chu Eq. (14-21)
- Horizontal plate ($L_c = A_s/p$): hot-up $0.54 Ra_L^{1/4}$ / $0.15 Ra_L^{1/3}$; hot-down $0.27 Ra_L^{1/4}$
- Horizontal cylinder: Churchill-Chu $Nu = \left\{0.60 + \dfrac{0.387 Ra_D^{1/6}}{\left[1+(0.559/Pr)^{9/16}\right]^{8/27}}\right\}^2$
- Mixed convection criterion: $Gr_L / Re_L^2 < 0.1$ (forced), $0.1\text{ to }10$ (mixed), $> 10$ (natural)

---

## Appendix B. Board traps

1. **Using ${}^\circ\text{C}$ in $\beta = 1/T_f$:** For ideal gases in natural convection, $T_f$ must be in Kelvin ($T_f({}^\circ\text{C}) + 273.15$). Putting $45{}^\circ\text{C}$ instead of $318.15\ \text{K}$ inflates $Gr$ and $Ra$ by a factor of 7.
2. **Swapping $k_f$ and $k_s$ in $Nu = h L_c / k_f$:** The Nusselt number always uses the **fluid** thermal conductivity, never the pipe wall or steel plate conductivity.
3. **Mixing up heating vs. cooling in Dittus-Boelter:** The exponent $n$ depends on whether the **fluid inside the tube** is being heated ($n = 0.4$, $T_s > T_b$) or cooled ($n = 0.3$, $T_s < T_b$), rather than whether the pipe cools a room.
4. **Using arithmetic $\Delta T_{\text{avg}}$ instead of $\Delta T_{\ln}$ for an isothermal tube:** When a fluid approaches $T_s$ closely (like $15{}^\circ\text{C} \to 115{}^\circ\text{C}$ in a $120{}^\circ\text{C}$ steam tube), $\Delta T_{\text{avg}}$ can overestimate $\dot{Q}$ by 50% or more.
5. **Forgetting the laminar leading section on a flat plate:** When $Re_L$ is between $5 \times 10^5$ and $5 \times 10^6$, using pure turbulent $0.037 Re_L^{0.8} Pr^{1/3}$ without subtracting $871$ overestimates $h$ significantly.
6. **Wrong characteristic length for horizontal natural-convection plates:** Use $L_c = A_s / p$, not the side length $L$. For a square plate of side $a$, $L_c = a/4$, which cuts $Ra_L \propto L_c^3$ by a factor of 64 compared to using $a$.
7. **Forgetting to adjust $\nu$ for altitude or non-1 atm gas pressure:** Gas tables are at $1\ \text{atm}$. Because $\rho \propto P$ while $\mu$ is nearly independent of $P$, you must divide $\nu_{1\,\text{atm}}$ by $P$ (in atm) before computing $Re$ or $Gr$.
8. **Using film temperature $T_f$ in Whitaker's sphere formula:** Whitaker evaluates $k, \nu, Pr, \mu_\infty$ at the freestream temperature $T_\infty$, and only $\mu_s$ at $T_s$.
9. **Using the wrong characteristic length in $h = Nu\,k / L_c$:** Always recover $h$ using the **exact same $L_c$** you plugged into $Re$ or $Ra$ (diameter $D$ for pipes/cylinders/spheres, $D_h$ for ducts, $A_s/p$ for horizontal natural-convection plates).
10. **Ignoring radiation in still-air natural convection:** In room air, $h_{\text{rad}} \approx 4\text{ to }6\ \text{W/(m}^2\cdot\text{K)}$ is roughly equal to $h_{\text{nat}}$. If emissivity $\varepsilon$ is given, compute $\dot{Q}_{\text{rad}}$ in parallel and add it to $\dot{Q}_{\text{nat}}$.
11. **Confusing laminar vs. turbulent flat-plate and pipe cutoffs:** Pipe transition starts at $Re_D \approx 2300$ (board habit $2000$), whereas flat-plate transition occurs at $Re_{cr} = 5 \times 10^5$.
12. **Assuming $Nu = 3.66$ for a short laminar oil tube:** High-$Pr$ liquids have huge thermal entry lengths ($L_t = 0.05 Re_D Pr D$). Always check $L$ against $L_t$; if $L < L_t$, use Hausen or Sieder-Tate instead of $3.66$.

---

## Appendix C. Source index

### Primary textbooks and course references

- **Çengel, Y. A.**, *Introduction to Thermodynamics and Heat Transfer*, 2nd ed. (McGraw-Hill, 2008):
  - Ch. 12 External Forced Convection (§12-1 to §12-8, pp. 528–572; Examples 12-1, 12-2, 12-5, 12-6; Table 12-3).
  - Ch. 13 Internal Forced Convection (§13-1 to §13-6, pp. 574–608; Examples 13-1, 13-5, 13-6; Tables 13-1, 13-4).
  - Ch. 14 Natural Convection (§14-1 to §14-5, pp. 614–643; Examples 14-1, 14-2; Table 14-1).
- **Holman, J. P.**, *Heat Transfer*, 10th ed. (McGraw-Hill, 2009):
  - Ch. 5–6 Empirical and Practical Relations for Forced-Convection Heat Transfer (Tables 5-2, 6-2, 6-8; Eq. 6-30).
  - Ch. 7 Natural Convection Systems (Table 7-2 simplified air equations; §7-12 Combined Free and Forced Convection).
- **Capote, R. S., and Mandawe, J. A.**, *Industrial Plant Engineering*, Ch. 1 Heat Transfer (pp. I-9 to I-11), and **PIPE Reviewer Day 8: Heat Transfer** (pp. 1–10): board-exam conventions for $N_{Re}$, $N_{Pr}$, $N_{Nu}$, $N_{Gr}$, and Dittus-Boelter film coefficients.

### Figures in this pack

| Figure | File | Section | Content |
| :--- | :--- | :--- | :--- |
| Figure 1 | `conv-00-wall-mechanism.webp` | §1 | No-slip wall conduction vs. bulk advection and typical $h$ ranges |
| Figure 2 | `conv-01-boundary-layers.webp` | §2 | Velocity vs. thermal boundary layer thickness across $Pr \ll 1$, $Pr \approx 1$, $Pr \gg 1$ |
| Figure 3 | `conv-02-flat-plate-regimes.webp` | §3 | Flat-plate boundary-layer transition at $Re_{cr} = 5 \times 10^5$ and local $h_x$ curve |
| Figure 4 | `conv-03-cylinder-sphere-crossflow.webp` | §4 | Cylinder crossflow local $Nu_\theta$ (subcritical vs. supercritical) and tube-bank layouts |
| Figure 5 | `conv-04-internal-thermal-entry.webp` | §5 | Pipe hydrodynamic/thermal entry lengths $L_h, L_t$ and local $h_x$ decay to $h_{\text{fd}}$ |
| Figure 6 | `conv-05-internal-bc-profiles.webp` | §5 | Axial $T_s(x)$ and $T_m(x)$ profiles for $q''_s = \text{const}$ vs. $T_s = \text{const}$ |
| Figure 7 | `conv-06-internal-correlations-map.webp` | §6 | Circular-tube $Nu_D$ vs. $Re_D$ across laminar, transition, Gnielinski, and Dittus-Boelter |
| Figure 8 | `conv-07-natural-convection-orientations.webp` | §7 | Buoyancy plumes and $L_c$ for vertical plate, horizontal hot-up/hot-down, and cylinder |
| Figure 9 | `conv-08-mixed-convection-map.webp` | §8 | Richardson number $Gr_L / Re_L^2$ regime map for forced, mixed, and natural convection |
