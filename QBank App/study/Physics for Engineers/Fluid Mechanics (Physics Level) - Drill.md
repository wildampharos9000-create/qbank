---
type: drill-set
generated: drill_to_md
drill: phys-fluid-mechanics-physics-level
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Physics for Engineers
semester: 1st Year - 2nd Semester
topic: "Fluid Mechanics (Physics Level)"
companion: "[[Fluid Mechanics (Physics Level) - Reviewer]]"
tags:
  - drill
---
# Fluid Mechanics (Physics Level) - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Fluid Mechanics (Physics Level) - Reviewer]].

## Formulas from memory

> [!question]- FM1F1. Specific weight $\gamma$ in terms of mass density $\rho$ (SI/slugs and English $\text{lb}_m$) and specific gravity $SG$
> $$\gamma = \rho g\ \text{(SI and slugs)}, \quad \gamma = \frac{\rho g}{g_c}\ \text{(English }\text{lb}_m\text{)}, \quad SG = \frac{\rho}{\rho_w} = \frac{\gamma}{\gamma_w}$$ with $\rho_w = 1000\ \text{kg/m}^3$ and $\gamma_w = 9.81\ \text{kN/m}^3 = 62.4\ \text{lb}_f/\text{ft}^3$.

> [!question]- FM1F2. Bulk modulus of elasticity $B$ and compressibility $\beta$
> $$B = -\frac{\Delta P}{\Delta V / V_0} = \frac{\Delta P}{\Delta \rho / \rho_0}, \qquad \beta = \frac{1}{B}$$ with $B$ in $\text{Pa}$ ($\text{GPa}$) or $\text{psi}$ and $\beta$ in $\text{Pa}^{-1}$.

> [!question]- FM1F3. Excess internal gauge pressure $\Delta P$ inside a liquid droplet vs. a soap bubble of radius $R$, and capillary rise/depression $h$
> $$\Delta P_{\text{droplet}} = \frac{2\sigma}{R}, \qquad \Delta P_{\text{bubble}} = \frac{4\sigma}{R}, \qquad h = \frac{4\sigma \cos\theta}{\gamma d}$$ with $\sigma$ in $\text{N/m}$, $d = 2r$ in $\text{m}$, and $\gamma$ in $\text{N/m}^3$.

> [!question]- FM1F4. Newton's law of viscosity for a Newtonian fluid and kinematic viscosity $\nu$ (with poise and stoke conversions)
> $$\tau = \mu \frac{du}{dy} \quad \left(\text{thin gap: } \tau = \mu\frac{U}{\Delta y}\right), \qquad \nu = \frac{\mu}{\rho}$$ where $1\ \text{poise} = 0.1\ \text{Pa}\cdot\text{s}$ and $1\ \text{stoke} = 10^{-4}\ \text{m}^2/\text{s}$.

> [!question]- FM1F5. Hydrostatic pressure variation with depth, gauge/absolute pressure relation, and barometer equation with vapor pressure $P_v$
> $$P_2 = P_1 + \gamma h, \qquad P_{\text{abs}} = P_{\text{atm}} + P_{\text{gage}}, \qquad P_{\text{atm}} = P_v + \gamma h_{\text{bar}}$$ where $1\ \text{atm} = 101.325\ \text{kPa} = 14.696\ \text{psi} = 760\ \text{mmHg} = 10.33\ \text{m H}_2\text{O}$.

> [!question]- FM1F6. Pascal's hydraulic press force and stroke relations for circular pistons of diameters $d_1$ and $d_2$
> $$\frac{F_1}{A_1} = \frac{F_2}{A_2} \implies F_2 = F_1\left(\frac{d_2}{d_1}\right)^2, \qquad s_2 = s_1\left(\frac{d_1}{d_2}\right)^2$$ from incompressible volume conservation ($A_1 s_1 = A_2 s_2$).

> [!question]- FM1F7. Resultant hydrostatic force $F$ and center of pressure depth $h_p$ on a submerged plane surface inclined at angle $\theta$
> $$F = \gamma h_c A, \qquad h_p = h_c + \frac{I_g \sin^2\theta}{A h_c}$$ where $h_c$ is centroid depth and $I_g = bH^3/12$ for a rectangle of width $b$ and slant height $H$.

> [!question]- FM1F8. Archimedes buoyant force $F_B$, unloaded floating submerged fraction, and apparent-weight specific gravity in water
> $$F_B = \gamma_f V_{\text{sub}}, \qquad \frac{V_{\text{sub}}}{V} = \frac{SG_{\text{obj}}}{SG_f}, \qquad SG_{\text{obj}} = \frac{W_{\text{air}}}{W_{\text{air}} - W_{\text{water}}}$$

> [!question]- FM1F9. Steady incompressible continuity equation and ideal Bernoulli's equation (pressure form and head form)
> $$Q = A_1 v_1 = A_2 v_2, \qquad P_1 + \frac{1}{2}\rho v_1^2 + \rho g z_1 = P_2 + \frac{1}{2}\rho v_2^2 + \rho g z_2, \qquad \frac{P_1}{\gamma} + \frac{v_1^2}{2g} + z_1 = \frac{P_2}{\gamma} + \frac{v_2^2}{2g} + z_2$$

> [!question]- FM1F10. Torricelli's efflux speed (open and pressurized tank) and Pitot tube velocity
> $$v_{\text{ideal}} = \sqrt{2gh} \quad \left(\text{pressurized: } h_{\text{eq}} = h + \frac{P_{\text{gage}}}{\gamma}\right), \qquad v_{\text{Pitot}} = \sqrt{\frac{2(P_0 - P)}{\rho}}$$

> [!question]- FM1F11. Ideal horizontal Venturi meter discharge $Q$ and differential U-tube manometer piezometric head $\Delta h$
> $$Q_{\text{ideal}} = A_2\sqrt{\frac{2(P_1 - P_2)}{\rho\left[1 - (A_2/A_1)^2\right]}} = A_2\sqrt{\frac{2g\,\Delta h}{1 - (D_2/D_1)^4}}, \qquad \Delta h = h_m\left(\frac{SG_m}{SG_f} - 1\right)$$

> [!question]- FM1F12. Reynolds number $Re$ for a circular pipe and Poiseuille's Law for laminar pressure drop $\Delta P$ and friction head loss $h_f$
> $$Re = \frac{\rho V D}{\mu} = \frac{V D}{\nu}, \qquad \Delta P = \frac{8\mu L Q}{\pi r^4} = \frac{32\mu L V}{D^2}, \qquad h_f = \frac{\Delta P}{\gamma} = \frac{32\mu L V}{\gamma D^2}$$ valid for laminar pipe flow ($Re \le 2000$).


## Problems with fresh numbers

### FM1P1

Water ($B = 2.1\ \text{GPa}$, $\rho_0 = 1000\ \text{kg/m}^3$) initially at $0.1\ \text{MPa}$ occupying $1.10\ \text{m}^3$ is pressurized to $19.1\ \text{MPa}$.

> [!question]- Part 1. Find the volume change $\Delta V$ in liters (include the negative sign for compression).
> **Hint**
>
> $\Delta V = -V_0 (\Delta P / B)$, then multiply $\text{m}^3$ by $1000$ for liters.
>
> **Work**
>
> $\Delta P = 19.1 - 0.1 = 19.0\ \text{MPa}$. $\Delta V = -(1.10)\dfrac{19.0 \times 10^6}{2.1 \times 10^9} = -0.00995\ \text{m}^3 = -9.952\ \text{L}$.
>
> **Answer:** $Delta V = -9.952$ L

> [!question]- Part 2. Find the final water density $\rho$ in $\text{kg/m}^3$.
> **Hint**
>
> $\rho = \rho_0 / (1 + \Delta V / V_0)$.
>
> **Work**
>
> $\rho = \dfrac{1000}{1 + (-0.009048)} = 1,009.13\ \text{kg/m}^3$.
>
> **Answer:** $rho = 1,009.1$ kg/m^3

### FM1P2

A piston of diameter $D_p = 120\ \text{mm}$ and length $L = 140\ \text{mm}$ slides at $U = 2.5\ \text{m/s}$ concentrically inside a $120.24\ \text{mm}$ bore filled with oil ($SG = 0.92$, $\mu = 0.50\ \text{poise}$).

> [!question]- Part 1. Find the oil's kinematic viscosity $\nu$ in stokes.
> **Hint**
>
> Convert $\mu$ to $\text{Pa}\cdot\text{s}$ ($1\ \text{poise} = 0.1\ \text{Pa}\cdot\text{s}$), divide by $\rho = 1000\,SG$, then multiply by $10^4$ for stokes.
>
> **Work**
>
> $\mu = 0.050\ \text{Pa}\cdot\text{s}$, $\rho = 920\ \text{kg/m}^3$, $\nu = \dfrac{0.050}{920} \times 10^4 = 0.543\ \text{stokes}$.
>
> **Answer:** $nu = 0.5435$ stokes

> [!question]- Part 2. Find the oil shear stress $\tau$ in $\text{Pa}$ and the viscous drag force $F$ on the piston in $\text{N}$.
> **Hint**
>
> Use radial clearance $\Delta y = (D_c - D_p)/2$, then $\tau = \mu U / \Delta y$ and $F = \tau (\pi D_p L)$.
>
> **Work**
>
> $\Delta y = \dfrac{0.24\ \text{mm}}{2} = 0.000120\ \text{m}$; $\tau = (0.050)\dfrac{2.5}{0.000120} = 1,041.7\ \text{Pa}$; $F = (1,041.7)(\pi)(120/1000)(140/1000) = 54.98\ \text{N}$.
>
> **Answer:** $tau = 1,041.7$ Pa; $F = 54.98$ N

### FM1P3

A differential U-tube mercury manometer ($SG_{\text{Hg}} = 13.6$) connects pipe $A$ (carrying water, $\gamma_w = 9.81\ \text{kN/m}^3$) and pipe $B$ (carrying oil, $SG = 0.88$). The water-mercury interface in the left leg lies $h_1 = 0.70\ \text{m}$ below pipe $A$; mercury rises $h_{\text{Hg}} = 0.15\ \text{m}$ in the right leg to the mercury-oil interface, which lies $h_2 = 0.50\ \text{m}$ below pipe $B$.

> [!question]- Part 1. Find the pressure difference $P_A - P_B$ in $\text{kPa}$.
> **Hint**
>
> March from $A$ to $B$: $P_A + \gamma_w h_1 - \gamma_{\text{Hg}} h_{\text{Hg}} - \gamma_{\text{oil}} h_2 = P_B$.
>
> **Work**
>
> $P_A - P_B = (13.6)(9.81)(0.15) + (0.88)(9.81)(0.50) - (9.81)(0.70) = 20.01 + 4.32 - 6.87 = 17.46\ \text{kPa}$.
>
> **Answer:** $P_A - P_B = 17.46$ kPa

### FM1P4

A vertical rectangular sluice gate $b = 1.75\ \text{m}$ wide and $H = 1.6\ \text{m}$ tall has its top edge $1.5\ \text{m}$ below a free water surface ($\gamma_w = 9.81\ \text{kN/m}^3$).

> [!question]- Part 1. Find the resultant hydrostatic force $F$ on the gate in $\text{kN}$.
> **Hint**
>
> $h_c = h_{\text{top}} + H/2$, $A = bH$, and $F = \gamma_w h_c A$.
>
> **Work**
>
> $h_c = 1.5 + 1.6/2 = 2.30\ \text{m}$, $A = (1.75)(1.6) = 2.80\ \text{m}^2$, $F = (9.81)(2.30)(2.80) = 63.18\ \text{kN}$.
>
> **Answer:** $F = 63.18$ kN

> [!question]- Part 2. Find the depth $h_p$ of the center of pressure below the water surface in $\text{m}$.
> **Hint**
>
> $I_g = bH^3/12$ and $h_p = h_c + I_g/(A h_c)$ for a vertical plate.
>
> **Work**
>
> $I_g = \dfrac{(1.75)(1.6)^3}{12} = 0.597\ \text{m}^4$, $e = \dfrac{0.597}{(2.80)(2.30)} = 0.0928\ \text{m}$, $h_p = 2.30 + 0.0928 = 2.393\ \text{m}$.
>
> **Answer:** $h_p = 2.393$ m

### FM1P5

A rectangular timber block ($0.90\ \text{m} \times 0.45\ \text{m} \times 0.45\ \text{m}$ high, $SG = 0.52$) floats upright in seawater ($SG = 1.03$).

> [!question]- Part 1. What percentage of the block's volume is submerged when unloaded?
> **Hint**
>
> $V_{\text{sub},0}/V = SG_{\text{wood}}/SG_{\text{sea}}$, then multiply by $100$.
>
> **Work**
>
> $\dfrac{V_{\text{sub},0}}{V} = \dfrac{0.52}{1.03} \times 100\% = 50.5\%$.
>
> **Answer:** $Submerged % = 50.49$ %

> [!question]- Part 2. Find the submerged depth $h_{\text{sub}}$ in $\text{cm}$ when a $40\ \text{kg}$ iron mass rests on top.
> **Hint**
>
> Equate total mass ($m_{\text{wood}} + m_{\text{load}}$) to $\rho_{\text{sea}} V_{\text{sub}}$, then divide $V_{\text{sub}}$ by base area $L \times W$.
>
> **Work**
>
> $m_{\text{wood}} = (0.52)(1000)(0.1823) = 94.77\ \text{kg}$, $m_{\text{tot}} = 134.77\ \text{kg}$, $V_{\text{sub}} = 134.77/1030 = 0.13084\ \text{m}^3$, $h_{\text{sub}} = \dfrac{0.13084}{(0.90)(0.45)} \times 100 = 32.31\ \text{cm}$.
>
> **Answer:** $h_sub = 32.31$ cm

### FM1P6

Water ($\rho = 1000\ \text{kg/m}^3$) flows upward at $Q = 0.030\ \text{m}^3/\text{s}$ through an inclined frictionless reducer from section 1 ($D_1 = 220\ \text{mm}$, $z_1 = 0$, $P_1 = 340\ \text{kPag}$) to section 2 ($D_2 = 100\ \text{mm}$, $z_2 = 4.5\ \text{m}$).

> [!question]- Part 1. Find the mean velocities $v_1$ and $v_2$ in $\text{m/s}$.
> **Hint**
>
> Use $A = \pi D^2/4$ and $v = Q/A$.
>
> **Work**
>
> $A_1 = 0.03801\ \text{m}^2$, $v_1 = 0.030/0.03801 = 0.789\ \text{m/s}$; $A_2 = 0.00785\ \text{m}^2$, $v_2 = 0.030/0.00785 = 3.820\ \text{m/s}$.
>
> **Answer:** $v_1 = 0.7892$ m/s; $v_2 = 3.820$ m/s

> [!question]- Part 2. Find the downstream gauge pressure $P_2$ in $\text{kPag}$.
> **Hint**
>
> $P_2 = P_1 + \frac{1}{2}\rho(v_1^2 - v_2^2) + \rho g(z_1 - z_2)$, converting $\text{Pa}$ to $\text{kPa}$.
>
> **Work**
>
> $P_2 = 340 + (-6.98) + (-44.15) = 288.87\ \text{kPag}$.
>
> **Answer:** $P_2 = 288.9$ kPag

### FM1P7

A horizontal Venturi meter ($D_1 = 180\ \text{mm}$, $D_2 = 60\ \text{mm}$) carrying water ($\gamma_w = 9.81\ \text{kN/m}^3$) is connected to a U-tube mercury manometer ($SG_{\text{Hg}} = 13.6$) reading $h_{\text{Hg}} = 280\ \text{mm}$. Assume ideal flow.

> [!question]- Part 1. Find the pressure drop $P_1 - P_2$ in $\text{kPa}$.
> **Hint**
>
> $\Delta h_w = h_{\text{Hg}}(SG_{\text{Hg}}/SG_w - 1)$ and $P_1 - P_2 = \gamma_w \Delta h_w$.
>
> **Work**
>
> $\Delta h_w = (0.280)(13.6 - 1) = 3.528\ \text{m H}_2\text{O}$; $P_1 - P_2 = (9.81)(3.528) = 34.61\ \text{kPa}$.
>
> **Answer:** $P_1 - P_2 = 34.61$ kPa

> [!question]- Part 2. Find the throat velocity $v_2$ in $\text{m/s}$ and volumetric flow rate $Q$ in $\text{L/s}$.
> **Hint**
>
> $v_2 = \sqrt{2g\,\Delta h_w / [1 - (D_2/D_1)^4]}$ and $Q = A_2 v_2 \times 1000$.
>
> **Work**
>
> $(D_2/D_1)^4 = 0.0123$; $v_2 = \sqrt{\dfrac{2(9.81)(3.528)}{1 - 0.0123}} = 8.372\ \text{m/s}$; $Q = (0.00283)(8.372)(1000) = 23.67\ \text{L/s}$.
>
> **Answer:** $v_2 = 8.372$ m/s; $Q = 23.67$ L/s

### FM1P8

Lubricating oil ($SG = 0.92$, $\mu = 0.12\ \text{Pa}\cdot\text{s}$) flows at $Q = 0.55\ \text{L/s}$ through a horizontal $16\ \text{mm}$-ID pipe of length $L = 10\ \text{m}$.

> [!question]- Part 1. Find the mean velocity $V$ in $\text{m/s}$ and the Reynolds number $Re$.
> **Hint**
>
> $V = Q/(\pi D^2/4)$ with $Q$ in $\text{m}^3/\text{s}$, and $Re = \rho V D / \mu$.
>
> **Work**
>
> $V = \dfrac{0.000550}{\pi(0.016)^2/4} = 2.735\ \text{m/s}$; $Re = \dfrac{(920)(2.735)(0.016)}{0.12} = 335.6$ (laminar, $Re \le 2000$).
>
> **Answer:** $V = 2.735$ m/s; $Re = 335.6$

> [!question]- Part 2. Using Poiseuille's Law, find the pressure drop $\Delta P$ in $\text{kPa}$ and friction head loss $h_f$ in $\text{m}$.
> **Hint**
>
> $\Delta P = 8\mu L Q / (\pi r^4)$ with $r = D/2$, and $h_f = \Delta P / \gamma$.
>
> **Work**
>
> $\Delta P = \dfrac{8(0.12)(10)(0.000550)}{\pi(0.0080)^4} = 410,321\ \text{Pa} = 410.3\ \text{kPa}$; $h_f = \dfrac{410,321}{9,025.2} = 45.46\ \text{m}$.
>
> **Answer:** $Delta P = 410.3$ kPa; $h_f = 45.46$ m


## Terms

> [!question]- FM1T1. Fluid vs. ideal (perfect) fluid
> A fluid is a substance that deforms continuously under any applied shear stress, however small, and supports only normal stress at rest. An ideal fluid is modeled as incompressible and inviscid ($\mu = 0$) with zero shear resistance.

> [!question]- FM1T2. Specific gravity ($SG$) and maximum-density temperature of pure water
> Specific gravity is the dimensionless ratio of a substance's density or specific weight to that of water (at $4^\circ\text{C}$ in physics, $15.6^\circ\text{C}$ in engineering). Pure water reaches its peak density of $1000\ \text{kg/m}^3$ at $4^\circ\text{C}$.

> [!question]- FM1T3. Surface tension ($\sigma$) and vapor pressure ($P_v$)
> Surface tension is the cohesive force per unit length along a liquid free surface pulling toward minimum area ($\text{N/m}$). Vapor pressure is the equilibrium partial pressure exerted by vapor above a liquid in a closed space.

> [!question]- FM1T4. Capillarity (wetting vs. non-wetting liquid)
> Capillarity is the rise or depression of a liquid in a narrow tube driven by adhesion vs. cohesion. Wetting liquids (water in clean glass, $\theta < 90^\circ$) rise with a concave meniscus; non-wetting liquids (mercury in glass, $\theta > 90^\circ$) depress with a convex meniscus.

> [!question]- FM1T5. Absolute, gauge, and vacuum pressure
> Absolute pressure ($P_{\text{abs}} \ge 0$) is measured from a perfect vacuum, gauge pressure ($P_{\text{gage}} = P_{\text{abs}} - P_{\text{atm}}$) is measured from local atmospheric pressure, and vacuum pressure ($P_{\text{vac}} = P_{\text{atm}} - P_{\text{abs}}$) is the magnitude below $P_{\text{atm}}$.

> [!question]- FM1T6. Pascal's Law
> Hydrostatic pressure at any point in a fluid at rest acts with equal magnitude in all directions, and any external pressure applied to an enclosed incompressible fluid transmits undiminished everywhere in the fluid.

> [!question]- FM1T7. Center of pressure ($CP$) vs. geometric centroid ($CG$)
> The center of pressure is the line of action of the resultant hydrostatic force on a submerged plane surface. It always lies deeper than the geometric centroid because hydrostatic pressure increases linearly with depth.

> [!question]- FM1T8. Archimedes' principle and center of buoyancy
> A body wholly or partly submerged in a static fluid experiences an upward buoyant force equal to the weight of the displaced fluid, acting vertically upward through the centroid of the displaced volume (the center of buoyancy).

> [!question]- FM1T9. Steady flow and streamline
> In steady flow, fluid properties ($P, \rho, \mathbf{v}$) at every fixed point stay constant with time ($\partial/\partial t = 0$). A streamline is a curve everywhere tangent to the instantaneous velocity vector; in steady flow, streamlines stay fixed and never cross.

> [!question]- FM1T10. No-slip condition and Reynolds number ($Re$) pipe-flow regimes
> Real fluids adhere to stationary solid walls ($u = 0$ at the wall). The Reynolds number (inertial-to-viscous force ratio) classifies circular pipe flow as laminar ($Re \le 2000$), transition ($2000 < Re \le 4000$), or turbulent ($Re > 4000$).


## Theory check

> [!question]- FM1C1. If a tank of water ($\rho = 62.4\ \text{lb}_m/\text{ft}^3$, $\gamma = 62.4\ \text{lb}_f/\text{ft}^3$ on Earth) is moved to the Moon, which value changes?
> Only specific weight $\gamma$ changes. Mass density $\rho$ is an intrinsic mass property and stays $62.4\ \text{lb}_m/\text{ft}^3$ ($1.94\ \text{slug/ft}^3$), whereas $\gamma = \rho g / g_c$ drops proportionally with lunar gravity.

> [!question]- FM1C2. Why is the excess gauge pressure inside a soap bubble ($4\sigma/R$) double that inside a liquid droplet ($2\sigma/R$) of the same radius?
> A liquid droplet has one liquid-air surface (perimeter $2\pi R$), whereas a thin-walled soap bubble has two concentric surfaces (inner and outer walls, total perimeter $4\pi R$) pulling across any equatorial cut.

> [!question]- FM1C3. How does raising temperature affect the dynamic viscosity $\mu$ of a liquid versus a gas, and why?
> Heating lowers liquid viscosity because thermal agitation weakens intermolecular cohesion, whereas heating raises gas viscosity because faster random molecular motion increases cross-stream momentum exchange.

> [!question]- FM1C4. Two identical-volume blocks, one wood ($SG = 0.6$) and one steel ($SG = 7.8$), are placed in a deep water tank. Which experiences the larger buoyant force at equilibrium?
> The steel block. Buoyant force equals $\gamma_w V_{\text{sub}}$: wood floats with only $60\%$ of its volume submerged ($0.6\gamma_w V$), while steel sinks completely and displaces $100\%$ of its volume ($1.0\gamma_w V$).

> [!question]- FM1C5. What four assumptions are required for ideal Bernoulli's equation to apply between two points?
> Flow must be (1) steady, (2) incompressible ($\rho = \text{const}$), (3) inviscid (negligible friction, $h_L = 0$), and (4) evaluated along a single streamline with no pumps or turbines between points 1 and 2.

> [!question]- FM1C6. In a horizontal frictionless Venturi meter, why does static pressure drop at the narrow throat?
> Incompressible continuity ($A_1 v_1 = A_2 v_2$) forces higher speed $v_2$ in the smaller area $A_2$. By Bernoulli at constant elevation, $P + \frac{1}{2}\rho v^2$ is constant, so the kinetic energy rise comes directly from a drop in static pressure $P_2$.

> [!question]- FM1C7. In steady laminar pipe flow at fixed flow rate $Q$, how does the required pressure drop $\Delta P$ change if viscosity $\mu$ doubles and pipe radius $r$ also doubles?
> By Poiseuille's Law ($\Delta P = 8\mu L Q / (\pi r^4)$), doubling $\mu$ multiplies $\Delta P$ by $2$ while doubling $r$ divides $\Delta P$ by $2^4 = 16$, so $\Delta P$ falls to $2/16 = 1/8$ of its original value.

> [!question]- FM1C8. How does the laminar pipe velocity profile compare with the mean velocity $V_{\text{avg}}$, and what happens to $\Delta P$ scaling once flow becomes turbulent?
> Fully developed laminar pipe flow has a parabolic profile $u(r) = u_{\max}(1 - r^2/R^2)$ with centerline speed $u_{\max} = 2V_{\text{avg}}$ and $\Delta P \propto V$. In turbulent flow ($Re > 4000$), eddies flatten the profile and pressure drop becomes nearly quadratic ($\Delta P \propto V^2$).
