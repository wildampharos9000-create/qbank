---
type: drill-set
generated: drill_to_md
drill: fmech-external-flow-boundary-layers-drag
area: Power and Industrial Plant Engineering (PIPE)
subject: Fluid Mechanics
semester: 3rd Year - 1st Semester
topic: "External Flow, Boundary Layers, Drag and Lift"
companion: "[[External Flow, Boundary Layers, Drag and Lift - Reviewer]]"
tags:
  - drill
---
# External Flow, Boundary Layers, Drag and Lift - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[External Flow, Boundary Layers, Drag and Lift - Reviewer]].

## Formulas from memory

> [!question]- EF1F1. Couette flow velocity profile, shear stress $\tau$, drag force $F$, and power $P$ for a plate moving at speed $U$ over a film of thickness $h$
> $$u = U\frac{y}{h}, \qquad \tau = \mu\frac{U}{h}, \qquad F = \tau A = \frac{\mu U A}{h}, \qquad P = F U$$

> [!question]- EF1F2. Plane Poiseuille flow between fixed parallel plates separated by $h$: maximum velocity $u_{\max}$, mean velocity $\bar{u}$, flow per unit width $q$, and wall shear stress $\tau_w$
> $$u_{\max} = \frac{h^2}{8\mu}\frac{\Delta p}{L}, \qquad \bar{u} = \frac{2}{3}u_{\max}, \qquad q = \frac{h^3\Delta p}{12\mu L}, \qquad \tau_w = \frac{h\Delta p}{2L}$$

> [!question]- EF1F3. Hagen-Poiseuille laminar pipe flow ($\mathrm{Re} < 2000$): pressure drop $\Delta p$, discharge $Q$, mean-to-max velocity ratio, wall shear stress $\tau_w$, and Darcy friction factor $f$
> $$\Delta p = \frac{32\mu L\bar{u}}{D^2}, \qquad Q = \frac{\pi D^4\Delta p}{128\mu L}, \qquad \bar{u} = \frac{1}{2}u_{\max}, \qquad \tau_w = \frac{8\mu\bar{u}}{D}, \qquad f = \frac{64}{\mathrm{Re}}$$

> [!question]- EF1F4. 2-D velocity components $(u, v)$ from stream function $\psi$ and velocity potential $\phi$, plus volume flow per unit depth between two streamlines
> $$u = \frac{\partial\psi}{\partial y} = \frac{\partial\phi}{\partial x}, \qquad v = -\frac{\partial\psi}{\partial x} = \frac{\partial\phi}{\partial y}, \qquad q = \psi_2 - \psi_1$$

> [!question]- EF1F5. Potential flow past a circular cylinder of radius $R$ in free stream $U$: surface tangential speed $v_\theta$ and pressure coefficient $C_p$
> $$v_\theta = 2 U \sin\theta, \qquad C_p = \frac{p - p_\infty}{\tfrac{1}{2}\rho U^2} = 1 - 4\sin^2\theta$$ with $C_p = +1$ at $\theta = 0^\circ$, $0$ at $30^\circ$, and $-3$ at $90^\circ$.

> [!question]- EF1F6. Blasius laminar flat-plate boundary layer ($\mathrm{Re}_L < 5\times 10^5$): $\delta$, $\delta^*$, $\theta$, shape factor $H$, local $C_{f,x}$, and average $C_D$
> $$\delta = \frac{4.91 x}{\sqrt{\mathrm{Re}_x}}, \quad \delta^* = \frac{1.721 x}{\sqrt{\mathrm{Re}_x}}, \quad \theta = \frac{0.664 x}{\sqrt{\mathrm{Re}_x}}, \quad H = 2.59, \quad C_{f,x} = \frac{0.664}{\sqrt{\mathrm{Re}_x}}, \quad C_D = \frac{1.328}{\sqrt{\mathrm{Re}_L}}$$

> [!question]- EF1F7. Turbulent and mixed smooth flat-plate boundary layer: thickness $\delta$, turbulent $C_D$ ($5\times 10^5 < \mathrm{Re}_L < 10^7$), mixed $C_D$, and Schlichting $C_D$ ($10^7 < \mathrm{Re}_L < 10^9$)
> $$\delta = \frac{0.37 x}{\mathrm{Re}_x^{1/5}}, \quad C_{D,\text{turb}} = \frac{0.074}{\mathrm{Re}_L^{1/5}}, \quad C_{D,\text{mixed}} = \frac{0.074}{\mathrm{Re}_L^{1/5}} - \frac{1742}{\mathrm{Re}_L}, \quad C_{D,\text{Schl}} = \frac{0.455}{(\log_{10}\mathrm{Re}_L)^{2.58}}$$

> [!question]- EF1F8. General drag force $F_D$, power to overcome drag $P$, and Karman vortex-shedding frequency $f$ behind a cylinder
> $$F_D = C_D\left(\frac{1}{2}\rho V^2\right) A, \qquad P = F_D V = C_D\frac{1}{2}\rho A V^3, \qquad f = \mathrm{St}\frac{V}{D} \quad (\mathrm{St}\approx 0.2)$$

> [!question]- EF1F9. Stokes law drag force and drag coefficient for a sphere ($\mathrm{Re} < 1$), plus the intermediate sphere $C_D$ formula ($\mathrm{Re} < 800$)
> $$F_D = 3\pi\mu V D, \qquad C_D = \frac{24}{\mathrm{Re}}, \qquad C_{D,\text{int}} = \frac{24}{\mathrm{Re}}\left(1 + 0.15\,\mathrm{Re}^{0.687}\right)$$

> [!question]- EF1F10. Terminal velocity $V$ of a falling sphere of diameter $D$ and density $\rho_s$ in fluid $\rho_f$ in the Stokes regime ($\mathrm{Re} < 1$) and Newton regime (constant $C_D$)
> $$V_{\text{Stokes}} = \frac{(\rho_s - \rho_f) g D^2}{18\mu}, \qquad V_{\text{Newton}} = \sqrt{\frac{4 g D (\rho_s - \rho_f)}{3\rho_f C_D}}$$

> [!question]- EF1F11. Wing lift force $F_L$, stall speed $V_s$, finite-wing aspect ratio $AR$, induced drag $C_{D,i}$, and total drag coefficient $C_D$
> $$F_L = C_L\frac{1}{2}\rho V^2 S, \qquad V_s = \sqrt{\frac{2W}{\rho S C_{L,\max}}}, \qquad AR = \frac{b^2}{S}, \qquad C_D = C_{D,0} + \frac{C_L^2}{\pi e\,AR}$$

> [!question]- EF1F12. Kutta-Joukowski lift per unit span $L'$, ideal Magnus circulation $\Gamma$ and $C_L$ on a spinning cylinder, and standard wind velocity pressure $q$ in SI
> $$L' = \rho V \Gamma, \qquad \Gamma = 2\pi R^2\omega, \qquad C_L = 2\pi\frac{\omega R}{V}, \qquad q = \frac{1}{2}\rho V^2 = 0.613 V^2\ \text{Pa}\ (V\text{ in m/s})$$


## Problems with fresh numbers

### EF1P1

A square block of mass 27 kg with base 0.30 m by 0.30 m slides at steady speed down a 25-degree incline on an oil film of thickness 0.8 mm and viscosity $\mu = 0.05$ Pa$\cdot$s. Assume a linear (Couette) velocity profile and $g = 9.81\ \text{m/s}^2$.

> [!question]- Part 1. Find the weight component along the incline (equal to the viscous drag force) in N.
> **Hint**
>
> $F_w = m g \sin\theta$
>
> **Work**
>
> $F_w = (27)(9.81)\sin(25^\circ) = 111.94\ \text{N}$
>
> **Answer:** $F_w = 111.94$ N

> [!question]- Part 2. Find the steady sliding speed $V$ in m/s.
> **Hint**
>
> Balance shear force $\mu V A / h = F_w$ with $A = s^2$ and $h$ in metres.
>
> **Work**
>
> $A = 0.30^2 = 0.0900\ \text{m}^2$, $h = 0.0008\ \text{m}$. $V = \frac{F_w h}{\mu A} = \frac{(111.94)(0.0008)}{(0.05)(0.0900)} = 19.90\ \text{m/s}$
>
> **Answer:** $V = 19.90$ m/s

### EF1P2

Oil ($\mu = 0.08$ Pa$\cdot$s, $\rho = 880\ \text{kg/m}^3$) flows at $Q = 0.75$ L/s through a smooth horizontal pipe of inside diameter 30 mm and length 11 m.

> [!question]- Part 1. Find the mean velocity $\bar{u}$ in m/s and the Reynolds number $\mathrm{Re}$ (confirming laminar flow).
> **Hint**
>
> $\bar{u} = Q / (\pi D^2/4)$ and $\mathrm{Re} = \rho \bar{u} D / \mu$.
>
> **Work**
>
> $A = \frac{\pi(0.030)^2}{4} = 0.000707\ \text{m}^2$, $\bar{u} = \frac{0.00075}{0.000707} = 1.061\ \text{m/s}$, $\mathrm{Re} = \frac{(880)(1.061)(0.030)}{0.08} = 350.1 < 2000$
>
> **Answer:** $\bar{u} = 1.061$ m/s; $Re = 350.1$

> [!question]- Part 2. Find the Hagen-Poiseuille pressure drop $\Delta p$ in kPa and the wall shear stress $\tau_w$ in Pa.
> **Hint**
>
> $\Delta p = 32\mu L\bar{u}/D^2$ and $\tau_w = 8\mu\bar{u}/D$.
>
> **Work**
>
> $\Delta p = \frac{32(0.08)(11)(1.061)}{(0.030)^2\times 1000} = 33.20\ \text{kPa}$, $\tau_w = \frac{8(0.08)(1.061)}{0.030} = 22.64\ \text{Pa}$
>
> **Answer:** $\Delta p = 33.20$ kPa; $\tau_w = 22.64$ Pa

### EF1P3

Air ($\rho = 1.225\ \text{kg/m}^3$) at free-stream speed $U = 16$ m/s flows past a long circular cylinder in ideal (potential) flow.

> [!question]- Part 1. Find the surface tangential speed $v_\theta$ in m/s at $\theta = 70^\circ$ from the front stagnation point.
> **Hint**
>
> $v_\theta = 2 U \sin\theta$
>
> **Work**
>
> $v_\theta = 2(16)\sin(70^\circ) = 30.07\ \text{m/s}$
>
> **Answer:** $v_\theta = 30.07$ m/s

> [!question]- Part 2. Find the pressure coefficient $C_p$ and the surface pressure relative to the free stream $(p - p_\infty)$ in Pa at $\theta = 70^\circ$.
> **Hint**
>
> $C_p = 1 - 4\sin^2\theta$ and $p - p_\infty = C_p (\tfrac{1}{2}\rho U^2)$.
>
> **Work**
>
> $q = \tfrac{1}{2}(1.225)(16)^2 = 156.8\ \text{Pa}$, $C_p = 1 - 4\sin^2(70^\circ) = -2.532$, $p - p_\infty = (-2.532)(156.8) = -397.0\ \text{Pa}$
>
> **Answer:** $C_p = -2.532$; $p - p_\infty = -397.0$ Pa

### EF1P4

Air ($\rho = 1.2\ \text{kg/m}^3$, $\nu = 1.5\times 10^{-5}\ \text{m}^2/\text{s}$) flows parallel to a smooth flat plate of length $L = 0.6$ m and width $w = 3.0$ m at $U = 3.0$ m/s. Use the exact Blasius coefficient $4.91$ for $\delta$ and transition at $\mathrm{Re}_{x,\text{cr}} = 5\times 10^5$.

> [!question]- Part 1. Find the trailing-edge Reynolds number (in multiples of $10^5$) and the laminar boundary-layer thickness $\delta$ at the trailing edge in mm.
> **Hint**
>
> $\mathrm{Re}_L = UL/\nu$ and $\delta = 4.91 L / \sqrt{\mathrm{Re}_L}$.
>
> **Work**
>
> $\mathrm{Re}_L = \frac{(3.0)(0.6)}{1.5\times 10^{-5}} = 1.20\times 10^5$ (laminar). $\delta = \frac{4.91(0.6)}{\sqrt{120,000}}\times 1000 = 8.50\ \text{mm}$
>
> **Answer:** $Re_L / 10^5 = 1.200$; $\delta = 8.504$ mm

> [!question]- Part 2. Find the total friction drag on **both sides** of the plate in N.
> **Hint**
>
> $C_D = 1.328/\sqrt{\mathrm{Re}_L}$ per side; multiply by 2 for both sides.
>
> **Work**
>
> $C_D = \frac{1.328}{\sqrt{120,000}} = 0.00383$, $q = 5.40\ \text{Pa}$, $D_{\text{both}} = 2(0.00383)(5.40)(3.0)(0.6) = 0.075\ \text{N}$
>
> **Answer:** $D_{\text{both}} = 0.07453$ N

### EF1P5

Air ($\rho = 1.2\ \text{kg/m}^3$, $\nu = 1.5\times 10^{-5}\ \text{m}^2/\text{s}$) flows at $U = 18$ m/s over one side of a smooth flat plate of length $L = 2.5$ m and width $w = 2.0$ m. Transition occurs at $\mathrm{Re}_{x,\text{cr}} = 5\times 10^5$.

> [!question]- Part 1. Find the transition distance $x_{\text{cr}}$ in m and the turbulent boundary-layer thickness $\delta_L$ at the trailing edge in mm.
> **Hint**
>
> $x_{\text{cr}} = 5\times 10^5 \nu / U$ and $\delta_L = 0.37 L / \mathrm{Re}_L^{1/5}$.
>
> **Work**
>
> $\mathrm{Re}_L = \frac{(18)(2.5)}{1.5\times 10^{-5}} = 3,000,000$. $x_{\text{cr}} = \frac{5\times 10^5(1.5\times 10^{-5})}{18} = 0.417\ \text{m}$, $\delta_L = \frac{0.37(2.5)(1000)}{(3,000,000)^{0.2}} = 46.9\ \text{mm}$
>
> **Answer:** $x_{\text{cr}} = 0.4167$ m; $\delta_L = 46.85$ mm

> [!question]- Part 2. Find the mixed-layer friction drag on **one side** of the plate in N.
> **Hint**
>
> $C_D = 0.074/\mathrm{Re}_L^{1/5} - 1742/\mathrm{Re}_L$, then $D = C_D (\tfrac{1}{2}\rho U^2) w L$.
>
> **Work**
>
> $C_D = \frac{0.074}{(3,000,000)^{0.2}} - \frac{1742}{3,000,000} = 0.00317$, $q = 194.4\ \text{Pa}$, $D = (0.00317)(194.4)(2.0)(2.5) = 3.08\ \text{N}$
>
> **Answer:** $D = 3.079$ N

### EF1P6

A cylindrical chimney of diameter $D = 0.8$ m and height $H = 38$ m stands in a steady wind of 84 km/h (air $\rho = 1.2\ \text{kg/m}^3$). Take $C_D = 1.1$ over the full height and Strouhal number $\mathrm{St} = 0.2$.

> [!question]- Part 1. Find the total wind drag force $F$ in kN and the overturning moment $M$ at the base in $\text{kN}\cdot\text{m}$.
> **Hint**
>
> Convert km/h to m/s, use projected area $A = D H$, and apply the resultant at $H/2$.
>
> **Work**
>
> $V = 84/3.6 = 23.33\ \text{m/s}$, $q = \tfrac{1}{2}(1.2)(23.33)^2 = 326.7\ \text{Pa}$, $A = (0.8)(38) = 30.4\ \text{m}^2$. $F = (1.1)(326.7)(30.4)/1000 = 10.92\ \text{kN}$, $M = (10.92)(38/2) = 207.6\ \text{kN}\cdot\text{m}$
>
> **Answer:** $F = 10.92$ kN; $M = 207.6$ kN*m

> [!question]- Part 2. Find the Karman vortex-shedding frequency $f$ in Hz.
> **Hint**
>
> $f = \mathrm{St}\, V / D$
>
> **Work**
>
> $f = \frac{0.2(23.33)}{0.8} = 5.83\ \text{Hz}$
>
> **Answer:** $f = 5.833$ Hz

### EF1P7

A solid sphere ($\rho_s = 2500\ \text{kg/m}^3$) of diameter $D = 1.5$ mm falls at terminal velocity in a viscous oil ($\rho_f = 900\ \text{kg/m}^3$, $\mu = 1.2$ Pa$\cdot$s). Use $g = 9.81\ \text{m/s}^2$.

> [!question]- Part 1. Assuming Stokes flow, find the terminal velocity $V$ in mm/s.
> **Hint**
>
> $V = (\rho_s - \rho_f) g D^2 / (18\mu)$; keep buoyancy and convert $D$ to metres.
>
> **Work**
>
> $V = \frac{(2500 - 900)(9.81)(0.0015)^2}{18(1.2)} = 0.001635\ \text{m/s} = 1.64\ \text{mm/s}$
>
> **Answer:** $V = 1.635$ mm/s

> [!question]- Part 2. Find the Reynolds number $\mathrm{Re}$ to verify that Stokes flow ($\mathrm{Re} < 1$) applies.
> **Hint**
>
> $\mathrm{Re} = \rho_f V D / \mu$
>
> **Work**
>
> $\mathrm{Re} = \frac{(900)(0.001635)(0.0015)}{1.2} = 0.0018 < 1$
>
> **Answer:** $Re = 0.001839$

### EF1P8

A light aircraft of mass 900 kg has wing area $S = 16\ \text{m}^2$, aspect ratio $AR = 6$, $C_{L,\max} = 1.4$, $C_{D,0} = 0.032$, and span efficiency $e = 0.80$. It flies level at sea level ($\rho = 1.225\ \text{kg/m}^3$, $g = 9.81\ \text{m/s}^2$) at a cruise speed of $V = 55$ m/s.

> [!question]- Part 1. Find the stall speed $V_s$ in m/s and the cruise lift coefficient $C_L$.
> **Hint**
>
> $W = mg$, $V_s = \sqrt{2W / (\rho S C_{L,\max})}$, and $C_L = 2W / (\rho V^2 S)$.
>
> **Work**
>
> $W = 8,829\ \text{N}$. $V_s = \sqrt{\frac{2(8,829)}{1.225(16)(1.4)}} = 25.37\ \text{m/s}$, $C_L = \frac{2(8,829)}{1.225(55)^2(16)} = 0.298$
>
> **Answer:** $V_s = 25.37$ m/s; $C_L = 0.2978$

> [!question]- Part 2. Find the total cruise drag $D$ in kN and the thrust power $P$ required in kW.
> **Hint**
>
> $C_D = C_{D,0} + C_L^2/(\pi e AR)$, $D = C_D\tfrac{1}{2}\rho V^2 S$, and $P = D V$.
>
> **Work**
>
> $C_{D,i} = \frac{0.298^2}{\pi(0.80)(6)} = 0.00588$, $C_D = 0.03788$, $D = 1.123\ \text{kN}$, $P = (1.123)(55) = 61.8\ \text{kW}$
>
> **Answer:** $D = 1.123$ kN; $P = 61.77$ kW


## Terms

> [!question]- EF1T1. Couette flow vs. Poiseuille flow
> Both are exact parallel laminar solutions where convective inertia vanishes. Couette flow is shear-driven by a moving plate with zero pressure gradient (linear velocity profile); Poiseuille flow is pressure-driven between fixed walls (parabolic velocity profile).

> [!question]- EF1T2. Stream function ($\psi$) and velocity potential ($\phi$)
> $\psi$ exists for any 2-D incompressible flow, is constant along streamlines, and gives volume flow per unit depth between streamlines ($q = \Delta\psi$). $\phi$ exists only for irrotational flow, with equipotentials perpendicular to streamlines.

> [!question]- EF1T3. d'Alembert's paradox
> In steady ideal (frictionless) potential flow, the pressure distribution around any body is symmetric front to back, predicting zero drag. Real bodies experience drag because viscosity causes friction and boundary-layer separation.

> [!question]- EF1T4. Boundary layer and boundary-layer thickness ($\delta$)
> The thin region next to a solid wall where viscous shear is significant and velocity rises from zero (no slip) to the outer flow. Conventionally, $\delta$ is the wall distance where $u = 0.99 U$.

> [!question]- EF1T5. Displacement thickness ($\delta^*$), momentum thickness ($\theta$), and shape factor ($H$)
> $\delta^*$ is the outward shift of outer streamlines caused by the mass-flow deficit in the boundary layer; $\theta$ is the free-stream thickness carrying the momentum lost to wall friction; $H = \delta^*/\theta$ rises as the profile approaches separation.

> [!question]- EF1T6. Friction (skin-friction) drag vs. pressure (form) drag
> Friction drag is the integral of wall shear stress $\tau_w$ along the flow (dominant on aligned flat plates and streamlined bodies). Pressure drag is the integral of pressure forces caused by a low-pressure separated wake (dominant on blunt bodies).

> [!question]- EF1T7. Flow separation and adverse pressure gradient
> When outer flow decelerates and pressure rises along the flow ($dp/dx > 0$, an adverse pressure gradient), slow near-wall fluid stops ($\partial u/\partial y = 0$ at the wall), reverses, and leaves the surface to form a wake.

> [!question]- EF1T8. Drag crisis
> The abrupt drop in $C_D$ on a smooth sphere or cylinder near $\mathrm{Re} \approx 3\times 10^5$ when the front boundary layer turns turbulent before separation, delaying separation from about $80^\circ$ to $120^\circ$ and narrowing the wake.

> [!question]- EF1T9. Karman vortex street and Strouhal number ($\mathrm{St}$)
> A staggered row of alternating vortices shed behind a cylinder for $\mathrm{Re} > 40$, creating an oscillating transverse force at frequency $f = \mathrm{St}\,V/D$, where $\mathrm{St} \approx 0.2$ over $300 < \mathrm{Re} < 2\times 10^5$.

> [!question]- EF1T10. Stall, induced drag, and Magnus effect
> Stall is the sudden loss of lift past the critical angle of attack ($12^\circ$ to $18^\circ$) due to upper-surface separation; induced drag is drag caused by finite-wing tip vortices; the Magnus effect is sideways lift on a spinning body in a stream.


## Theory check

> [!question]- EF1C1. Which term is dropped from the Navier-Stokes equation to obtain the Euler and Bernoulli equations, and why does Bernoulli fail inside a boundary layer?
> Dropping the viscous term $\mu\nabla^2\mathbf{V}$ gives the Euler equation, which integrates along a streamline to Bernoulli's equation. Inside a boundary layer or wake, viscous shear is large, so frictionless Bernoulli does not hold there.

> [!question]- EF1C2. In laminar Hagen-Poiseuille pipe flow at fixed pressure drop $\Delta p$, what happens to $Q$ if the diameter $D$ is halved? How does $\bar{u}/u_{\max}$ differ between a pipe and parallel plates?
> Since $Q \propto D^4$, halving $D$ reduces $Q$ to $1/16$ of its value. The mean velocity is $1/2$ of $u_{\max}$ in a circular pipe, compared with $2/3$ of $u_{\max}$ between parallel plates.

> [!question]- EF1C3. Can a 2-D incompressible rotational flow (such as simple shear $u = 3y$, $v = 0$) have a stream function $\psi$? Can it have a velocity potential $\phi$?
> Yes for $\psi$, because $\psi$ only requires 2-D incompressible continuity. No for $\phi$, because a velocity potential exists only if vorticity is zero (irrotational flow).

> [!question]- EF1C4. How does a turbulent boundary layer on a flat plate differ from a laminar one in profile shape, thickness growth, wall shear, and separation resistance?
> A turbulent layer has a fuller velocity profile, grows thicker and faster ($\delta \propto x^{4/5}$ vs. $x^{1/2}$), produces larger wall shear stress, and resists flow separation much better because turbulent mixing brings momentum toward the wall.

> [!question]- EF1C5. Why does the drag on a smooth sphere suddenly drop at the drag crisis even though turbulent surface friction is higher, and how do golf-ball dimples use this?
> A turbulent boundary layer delays separation from about $80^\circ$ to $120^\circ$, shrinking the low-pressure wake so pressure drag drops far more than friction drag rises. Golf-ball dimples trip the layer to turbulence at drive speeds to trigger this drop.

> [!question]- EF1C6. How does a sphere's terminal velocity scale with diameter $D$ and viscosity $\mu$ in the Stokes regime vs. the Newton regime, and when must buoyancy be kept?
> In the Stokes regime ($\mathrm{Re} < 1$), $V \propto D^2 / \mu$. In the Newton regime ($10^3 < \mathrm{Re} < 2\times 10^5$), $V \propto \sqrt{D}$ and is independent of $\mu$. Buoyancy $(\rho_s - \rho_f)$ must always be kept in liquids and can be neglected only in gases.

> [!question]- EF1C7. Why is stall fundamentally an angle-of-attack limit rather than a fixed airspeed, and why do extended flaps lower the stall speed?
> A wing stalls whenever its angle of attack exceeds the critical angle (causing upper-surface separation), at any speed. Flaps increase camber and raise $C_{L,\max}$, allowing level flight at a lower stall speed since $V_s \propto 1/\sqrt{C_{L,\max}}$.

> [!question]- EF1C8. A ball moves to the right while spinning clockwise (topspin, seen from the side). Which way does the Magnus force act and why?
> It acts downward. In the ball's frame air flows to the left, so the bottom surface moves with the oncoming air (faster flow, lower pressure) while the top moves against it, pushing the ball toward the faster, lower-pressure bottom side.
