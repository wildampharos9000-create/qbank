---
type: reading-pack
area: "Power and Industrial Plant Engineering"
subject: Fluid Mechanics
topic: "Pipe flow & losses"
subtopic:
  - Water hammer & pressure surge transients
  - Slurry pipe flow
  - Gas-liquid two-phase pipe flow
concepts:
  - Rigid-column (inelastic) surge vs. elastic water hammer
  - Korteweg-Joukowsky acoustic wave speed and pipe restraint factor c1
  - Effect of entrained free air bubbles on effective bulk modulus and wave speed
  - Joukowsky equation, critical closure time 2L/a, rapid vs. slow valve closure
  - Michaud formula, Allievi dimensionless parameters, two-stage valve closure
  - ASME B31.4 (110% MOP) and ASME B31.3 (133% occasional) surge pressure limits
  - Liquid column separation, transient cavitation, Method of Characteristics (MOC)
  - Surge suppression: open surge tanks (Thoma stability), air vessels, PRVs, air valves, flywheels
  - Slurry concentration conversions (Cw, Cv, Sm), terminal settling velocity, Bingham plastic rheology
  - Durand-Condolios critical deposition velocity (Schiller-Herbich FL) and heterogeneous head loss
  - Wasp two-vehicle slurry model and inclined slurry pipe gradient
  - Gas-liquid two-phase definitions: quality x, superficial velocities, void fraction, holdup, slip ratio
  - Horizontal and vertical two-phase flow regime maps (Mandhane, Baker, Taitel-Dukler) and slug loads
  - Two-phase pressure drop: Homogeneous Equilibrium Model (HEM) vs. Lockhart-Martinelli (Chisholm)
sources:
  - "Wylie, E. B., Streeter, V. L., and Suo, L., Fluid Transients in Systems, Prentice Hall (1993), Ch. 1-4, 10"
  - "Chaudhry, M. H., Applied Hydraulic Transients, 3rd ed., Springer (2014), Ch. 1-4, 10-11"
  - "ASME B31.4, Pipeline Transportation Systems for Liquids and Slurries, and ASME B31.3, Process Piping"
  - "Wilson, K. C., Addie, G. R., Sellgren, A., and Clift, R., Slurry Transport Using Centrifugal Pumps, 3rd ed., Springer (2006), Ch. 2-6"
  - "Wasp, E. J., Kenny, J. P., and Gandhi, R. L., Solid-Liquid Flow: Slurry Pipeline Transportation, Trans Tech (1977), Ch. 2-4"
  - "Lockhart, R. W., and Martinelli, R. C., Chemical Engineering Progress 45(1), pp. 39-48 (1949); Chisholm, D., Int. J. Heat Mass Transfer 10(12), pp. 1767-1778 (1967)"
  - "Collier, J. G., and Thome, J. R., Convective Boiling and Condensation, 3rd ed., Oxford (1994), Ch. 1-3"
status: unread
board-subject: PIPE
tags:
  - fluid-mechanics
  - reading-pack
  - optional
  - water-hammer
  - pressure-surge
  - slurry-flow
  - two-phase-flow
semester: 3rd Year - 1st Semester
needs:
  - "[[Pipe Flow, Losses and Networks]]"
---

# Water Hammer, Pressure Surge Transients, and Slurry-Two-Phase Pipe Flow (optional)

> [!abstract] Overview
> - **Sections 1 to 3:** unsteady pipe flow, rigid-column inertia versus elastic water hammer, acoustic wave speed $a$ in steel and polymer pipes (including the sharp drop in $a$ with trace entrained air), the Joukowsky surge equation, critical closure time $2L/a$, slow closure (Michaud and Allievi), and ASME B31.4/B31.3 surge allowances.
> - **Sections 4 and 5:** liquid column separation and transient cavitation after pump trips, the Method of Characteristics (MOC) numerical grid, and surge suppression sizing for open surge tanks (mass oscillation and Thoma stability) and hydropneumatic air vessels.
> - **Sections 6 and 7:** solid-liquid slurry mechanics, concentration conversions ($C_w$, $C_v$, $S_m$), terminal settling velocity, non-Newtonian homogeneous slurries, Durand-Condolios critical deposition velocity (with Schiller-Herbich $F_L$), heterogeneous head loss, and the Wasp two-vehicle concept.
> - **Sections 8 and 9:** gas-liquid two-phase flow in geothermal, boiler, and oil-gas pipelines, superficial velocities, void fraction and slip ratio, horizontal and vertical flow regime maps (slug flow loads), and frictional pressure drop comparing the Homogeneous Equilibrium Model (HEM) against Lockhart-Martinelli with Chisholm's multiplier.
> - **Worked examples:** nine original engineering problems, each computed in Python with $g = 9.81\ \text{m/s}^2$ and water at 20 deg C ($\rho = 1000\ \text{kg/m}^3$, $\nu = 1.004\times10^{-6}\ \text{m}^2/\text{s}$, $K = 2.15\ \text{GPa}$) unless stated otherwise.

**Sources.** Transient hydraulic theory follows Wylie, Streeter, and Suo, *Fluid Transients in Systems* (1993), and Chaudhry, *Applied Hydraulic Transients*, 3rd ed. (2014). Pipeline overpressure limits follow ASME B31.4 (*Pipeline Transportation Systems for Liquids and Slurries*) and ASME B31.3 (*Process Piping*). Slurry transport follows Wilson et al., *Slurry Transport Using Centrifugal Pumps*, 3rd ed. (2006), Wasp et al., *Solid-Liquid Flow: Slurry Pipeline Transportation* (1977), and Durand and Condolios (1952). Gas-liquid two-phase hydraulics follows Lockhart and Martinelli (1949), Chisholm (1967), Mandhane et al. (1974), and Collier and Thome, *Convective Boiling and Condensation*, 3rd ed. (1994). Citations name the governing section or published paper pages.

**How to read this pack.** This is an optional advanced extension of [[Pipe Flow, Losses and Networks]]. Sections 1 to 5 drop the steady-flow assumption and handle rapid pressure waves in liquid pipelines. Sections 6 and 7 drop the single-phase Newtonian assumption for solid-liquid slurries. Sections 8 and 9 drop the single-phase assumption for gas-liquid mixtures. Every section keeps the same friction factor $f$ (Darcy), head loss $h_f$, and grade-line definitions established in [[Pipe Flow, Losses and Networks]].

**Assumed background.** Steady Darcy-Weisbach head loss, Colebrook friction factor, energy and hydraulic grade lines (EGL and HGL), minor losses, and pipeline pump power from [[Pipe Flow, Losses and Networks]]. Basic control-volume momentum and compressible gas relations ($p V^n = \text{const}$) from core Fluid Mechanics and Thermodynamics.

**Property basis.** Water at 20 deg C: $\rho = 1000\ \text{kg/m}^3$ ($\gamma = 9.81\ \text{kN/m}^3$), $\mu = 1.002\times10^{-3}\ \text{Pa}\cdot\text{s}$, $\nu = 1.004\times10^{-6}\ \text{m}^2/\text{s}$, bulk modulus $K = 2.15\ \text{GPa}$, vapor pressure $p_v = 2.34\ \text{kPa}$ abs ($0.24\ \text{m}$ water). Saturated steam-water properties in Examples 8 and 9 are taken at $1.0\ \text{MPa}$ ($T_{\text{sat}} \approx 179.9\ ^\circ\text{C}$).

## 1. Unsteady pipe flow: rigid-column vs. elastic water hammer

Close a ball valve quickly on a pressurized water line and you hear a sharp metallic bang while the pipe jumps in its hangers. Inside the steel wall, hundreds of kilograms of moving water cannot stop at once. As the liquid next to the closed valve comes to rest, its kinetic energy converts into elastic strain energy: the water compresses slightly, the pipe wall stretches radially, and a high-pressure acoustic front races upstream at roughly $1000$ to $1400\ \text{m/s}$. Left unchecked, that pressure spike bursts flanges, splits longitudinal welds, or collapses pump casings.

Before jumping to wave equations, separate two physical regimes of unsteady pipe flow: **rigid-column (inelastic) theory** and **elastic water hammer**.

> [!info] Rigid-column theory
> **Rigid-column (inelastic) theory** treats the entire liquid column in a pipe of length $L$ as a single incompressible, rigid slug moving inside a non-deforming wall. Every cross-section accelerates or decelerates at the exact same instant, so Newton's second law on the column gives the inertial head change:
>
> $$\Delta H_{\text{inert}} = -\frac{L}{g}\frac{dV}{dt}, \qquad \Delta p_{\text{inert}} = -\rho L\frac{dV}{dt}$$
>
> Units: $\Delta H_{\text{inert}}$ in m, $\Delta p_{\text{inert}}$ in Pa, $L$ in m, $dV/dt$ in $\text{m/s}^2$.
>
> *(Wylie, Streeter & Suo, Ch. 1, pp. 1-4; Chaudhry, Ch. 1, pp. 3-7)*

Rigid-column theory is accurate only when the flow changes slowly compared to the time an acoustic wave needs to travel down the pipe and back, $T_c = 2L/a$ (typically $t_c > 5 T_c$ to $10 T_c$). It governs slow pump startups, long gravity-line draining, and mass oscillation in open surge tanks (Section 5). If a valve slams shut in less than $2L/a$, rigid-column theory predicts an infinite pressure rise because $dV/dt \to -\infty$, which is physically impossible.

In **elastic water hammer**, both fluid compressibility and pipe-wall elasticity act as distributed springs. A sudden stop at $x = L$ is not felt at the upstream reservoir ($x = 0$) until time $t = L/a$. That finite travel time produces a periodic four-stage reflection cycle in a frictionless reservoir-pipe-valve system:

1. **Stage 1 ($0 < t < L/a$):** A compression wave of magnitude $+\Delta H$ travels upstream at speed $a$ from the valve toward the reservoir. Behind the front, velocity drops to $V = 0$, pressure rises to $H_0 + \Delta H$, and the pipe wall expands.
2. **Stage 2 ($L/a < t < 2L/a$):** At $t = L/a$, the entire pipe is stopped at $H_0 + \Delta H$, while the reservoir remains fixed at $H_0$. The unbalanced pressure drives water backward into the reservoir at $-V_0$ and sends a relief wave back down the pipe toward the valve.
3. **Stage 3 ($2L/a < t < 3L/a$):** At $t = 2L/a$, the relief wave reaches the closed valve. Water cannot flow through the closed valve, so the reversing column is halted again, dropping the pressure at the valve to $H_0 - \Delta H$ and sending a rarefaction (low-pressure) wave upstream.
4. **Stage 4 ($3L/a < t < 4L/a$):** At $t = 3L/a$, the reservoir pressure $H_0$ exceeds the pipe head $H_0 - \Delta H$ and drives flow forward at $+V_0$ back toward the valve. At $t = 4L/a$, the cycle completes and repeats until pipe friction (from [[Pipe Flow, Losses and Networks]]) damps the oscillation.

![[wh-01-wave-cycle.webp|560]]
*Fig. 1. Four-stage elastic water hammer reflection cycle and piezometric head traces at the closed valve ($x = L$) and pipe midpoint ($x = L/2$). Standard hydraulic transient model (Wylie, Streeter & Suo, Ch. 1, pp. 4-8).*

> [!tip] Quick fact
> In a frictionless horizontal pipe with instantaneous downstream valve closure, the full surge head $+\Delta H$ stays at the valve for duration $2L/a$, then flips to $-\Delta H$ for the next $2L/a$. The complete acoustic oscillation period is $4L/a$.

> [!example] Worked Example 1. Rigid-column surge vs. elastic water hammer check (original problem, built on Section 1)
> Water at 20 deg C flows at $V_0 = 2.2\ \text{m/s}$ through a $400\ \text{m}$ long, $250\ \text{mm}$ diameter steel pipeline with acoustic wave speed $a = 1150\ \text{m/s}$.
> **(a)** Find the acoustic round-trip time $T_c = 2L/a$.
> **(b)** If a control valve reduces the velocity linearly from $2.2\ \text{m/s}$ to zero in $t_c = 8.0\ \text{s}$, verify whether rigid-column theory applies and calculate the inertial pressure rise.
> **(c)** Compare this against the elastic pressure spike if the valve slammed shut in less than $T_c$ ($\Delta p = \rho a V_0$, derived in Section 3).
>
> **Basis:** $\rho = 1000\ \text{kg/m}^3$, $g = 9.81\ \text{m/s}^2$, friction neglected during the transient check.
>
> **(a) Acoustic round-trip time:**
> $$T_c = \frac{2L}{a} = \frac{2(400\ \text{m})}{1150\ \text{m/s}} = 0.6957\ \text{s}$$
>
> **(b) Rigid-column check and pressure rise:**
> $$\frac{t_c}{T_c} = \frac{8.0\ \text{s}}{0.6957\ \text{s}} = 11.50 > 10$$
> Because the closure lasts more than eleven round-trip wave periods, rigid-column theory gives a sound first estimate. With constant deceleration $dV/dt = -2.2 / 8.0 = -0.275\ \text{m/s}^2$:
> $$\Delta p_{\text{inert}} = -\rho L\frac{dV}{dt} = -(1000\ \text{kg/m}^3)(400\ \text{m})(-0.275\ \text{m/s}^2) = 110{,}000\ \text{Pa} = 110.0\ \text{kPa}$$
> $$\Delta H_{\text{inert}} = \frac{\Delta p_{\text{inert}}}{\rho g} = \frac{110{,}000\ \text{Pa}}{(1000\ \text{kg/m}^3)(9.81\ \text{m/s}^2)} = 11.21\ \text{m}$$
>
> **(c) Comparison with rapid elastic closure ($t_c \le 0.696\ \text{s}$):**
> $$\Delta p_{\text{elastic}} = \rho a V_0 = (1000\ \text{kg/m}^3)(1150\ \text{m/s})(2.2\ \text{m/s}) = 2.530\times10^6\ \text{Pa} = 2.53\ \text{MPa}$$
> $$\Delta H_{\text{elastic}} = \frac{2.530\times10^6\ \text{Pa}}{(1000\ \text{kg/m}^3)(9.81\ \text{m/s}^2)} = 257.9\ \text{m}$$
>
> > [!success] Answer
> > (a) $T_c = 0.696\ \text{s}$. (b) Rigid-column applies ($t_c / T_c = 11.5$); $\Delta p = 110\ \text{kPa}$ ($\Delta H = 11.2\ \text{m}$). (c) Rapid closure would reach $2.53\ \text{MPa}$ ($258\ \text{m}$), 23 times higher.

## 2. Acoustic wave speed in elastic pipes and entrained gas effects

In an unbounded body of pure water, a small pressure disturbance travels at the acoustic speed $a_0 = \sqrt{K/\rho} = \sqrt{2.15\times10^9 / 1000} = 1466\ \text{m/s}$. Inside a real pipe, the wall stretches radially when pressure rises, so the compressed liquid has extra volume to occupy. That added compliance softens the system and slows the pressure wave.

Combining continuity across a moving wave front with thin-wall hoop stress ($\Delta\sigma_\theta = \Delta p\,D/(2e)$) yields the **Korteweg-Joukowsky wave speed equation**:

> [!info] Acoustic wave speed in a thin-walled elastic pipe
> The **wave speed (celerity)** $a$ of a pressure transient in a liquid-filled pipe of inner diameter $D$, wall thickness $e$, elastic modulus $E$, and Poisson's ratio $\nu$ is:
>
> $$a = \sqrt{\frac{K/\rho}{1 + \dfrac{K}{E}\dfrac{D}{e}c_1}}$$
>
> where $K$ is the liquid bulk modulus ($\text{Pa}$), $\rho$ is liquid density ($\text{kg/m}^3$), and $c_1$ is the dimensionless pipe-anchoring restraint factor.
>
> Units: $a$ in m/s; $K$ and $E$ must share the same stress units (Pa or GPa), and $D$ and $e$ must share the same length units (m or mm).
>
> *(Wylie, Streeter & Suo, Ch. 2, pp. 18-24; Chaudhry, Ch. 2, pp. 42-48)*

**Pipe restraint factor $c_1$ (thin-walled pipes, $D/e > 25$).** Longitudinal pipe restraint alters the hoop strain through Poisson's effect ($\varepsilon_\theta = (\sigma_\theta - \nu\sigma_x)/E$). Three standard support cases apply:

| Pipe support condition | Thin-walled $c_1$ | Typical steel value ($\nu = 0.30$) |
|---|---|---|
| Anchored at upstream end only (free to move axially) | $c_1 = 1 - \dfrac{\nu}{2}$ | $0.85$ |
| Anchored throughout against axial movement (buried / thrust blocks) | $c_1 = 1 - \nu^2$ | $0.91$ |
| Expansion joints throughout (zero axial stress, $\sigma_x = 0$) | $c_1 = 1.0$ | $1.00$ |

For thick-walled conduits ($D/e < 25$), the thin-wall assumption underestimates wall stiffness. Wylie and Streeter give the thick-wall correction for a pipe anchored throughout as $c_1 = \frac{2e}{D}(1+\nu) + \frac{D}{D+e}(1-\nu^2)$.

**Typical engineering wave speeds for water at 20 deg C:**

| Pipe material | Elastic modulus $E$ (GPa) | Typical $D/e$ | Typical wave speed $a$ (m/s) |
|---|---|---|---|
| Welded steel | $200\text{ to }207$ | $40\text{ to }120$ | $950\text{ to }1280$ |
| Ductile / cast iron | $110\text{ to }170$ | $30\text{ to }60$ | $1050\text{ to }1250$ |
| Reinforced concrete | $20\text{ to }35$ | $10\text{ to }20$ | $950\text{ to }1150$ |
| Rigid PVC | $2.5\text{ to }3.3$ | $15\text{ to }26$ | $300\text{ to }450$ |
| HDPE (PE100) | $0.8\text{ to }1.2$ | $10\text{ to }17$ | $220\text{ to }360$ |

![[wh-02-wave-speed-air.webp|580]]
*Fig. 2. Left: Acoustic wave speed vs. $D/e$ for four common pipe materials carrying water at 20 deg C. Right: Drop in wave speed in a steel pipe ($D/e = 75$) caused by tiny amounts of free entrained air at three absolute pressures. Computed from Korteweg-Joukowsky and homogeneous gas-liquid bulk modulus relations (Wylie, Streeter & Suo, Ch. 2, pp. 24-27).*

**Entrained free air bubbles.** Dissolved air stays in solution and does not change $a$, but **free (undissolved) gas bubbles** act like soft springs in series with the stiff liquid. For a small gas void fraction $\alpha = V_g / V_{\text{total}}$, the effective bulk modulus $K_{\text{eff}}$ is governed by the harmonic average:

$$\frac{1}{K_{\text{eff}}} = \frac{1 - \alpha}{K_l} + \frac{\alpha}{K_g}$$

where $K_g = n p_{\text{abs}}$ ($n = 1.0$ for isothermal compression of small bubbles, $n = 1.4$ for adiabatic). Because $p_{\text{abs}}$ (say $300\ \text{kPa}$) is roughly $7{,}000$ times smaller than $K_w$ ($2.15\ \text{GPa}$), even $\alpha = 0.1\%$ free air cuts $K_{\text{eff}}$ by nearly an order of magnitude and slashes $a$ from over $1100\ \text{m/s}$ to under $500\ \text{m/s}$.

> [!tip] Quick fact
> Plastic pipes (PVC, HDPE) have wave speeds 3 to 4 times lower than steel pipes because $E_{\text{plastic}} \ll E_{\text{steel}}$. That cuts rapid-closure water hammer surges by a factor of 3 to 4 for the same flow velocity, though polymer pipes also have lower allowable hoop stress.

> [!example] Worked Example 2. Wave speed in steel vs. PVC and the effect of 0.1% free air (original problem, built on Section 2)
> Calculate the water hammer wave speed at 20 deg C ($K_w = 2.15\ \text{GPa}$, $\rho_w = 1000\ \text{kg/m}^3$) in:
> **(a)** A welded steel penstock with $D = 600\ \text{mm}$, $e = 8\ \text{mm}$, $E = 207\ \text{GPa}$, $\nu = 0.30$, anchored throughout against axial movement.
> **(b)** A PVC water main with $D = 200\ \text{mm}$, $e = 10\ \text{mm}$, $E = 2.8\ \text{GPa}$, $\nu = 0.38$, fitted with expansion joints throughout.
> **(c)** The steel penstock of part (a) if $0.1\%$ free air by volume ($\alpha = 0.001$) is entrained at an absolute pressure of $300\ \text{kPa}$ (isothermal gas behavior, $\rho_{\text{air}} = 3.55\ \text{kg/m}^3$).
>
> **Basis:** Thin-walled formula; $c_1 = 1 - \nu^2$ for (a) and $c_1 = 1.0$ for (b).
>
> **(a) Steel penstock ($D/e = 600/8 = 75.0$):**
> $$c_1 = 1 - (0.30)^2 = 0.910$$
> $$a = \sqrt{\frac{(2.15\times10^9\ \text{Pa})/(1000\ \text{kg/m}^3)}{1 + \left(\dfrac{2.15\ \text{GPa}}{207\ \text{GPa}}\right)(75.0)(0.910)}} = \sqrt{\frac{2.15\times10^6}{1 + 0.7089}} = 1121.7\ \text{m/s}$$
>
> **(b) PVC water main ($D/e = 200/10 = 20.0$, $c_1 = 1.0$):**
> $$a = \sqrt{\frac{2.15\times10^6\ \text{m}^2/\text{s}^2}{1 + \left(\dfrac{2.15\ \text{GPa}}{2.8\ \text{GPa}}\right)(20.0)(1.0)}} = \sqrt{\frac{2.15\times10^6}{1 + 15.357}} = 362.5\ \text{m/s}$$
>
> **(c) Steel penstock with 0.1% free air ($\alpha = 0.001$, $K_g = p_{\text{abs}} = 300\times10^3\ \text{Pa}$):**
> $$\frac{1}{K_{\text{eff}}} = \frac{1 - 0.001}{2.15\times10^9\ \text{Pa}} + \frac{0.001}{300\times10^3\ \text{Pa}} = 4.647\times10^{-10} + 3.333\times10^{-9} = 3.798\times10^{-9}\ \text{Pa}^{-1}$$
> $$K_{\text{eff}} = 263.3\ \text{MPa}, \qquad \rho_{\text{mix}} = (0.999)(1000) + (0.001)(3.55) = 999.0\ \text{kg/m}^3$$
> $$a = \sqrt{\frac{(263.3\times10^6\ \text{Pa})/(999.0\ \text{kg/m}^3)}{1 + \left(\dfrac{0.2633\ \text{GPa}}{207\ \text{GPa}}\right)(75.0)(0.910)}} = \sqrt{\frac{2.636\times10^5}{1 + 0.0868}} = 492.5\ \text{m/s}$$
>
> > [!success] Answer
> > (a) $a = 1122\ \text{m/s}$ (steel). (b) $a = 362.5\ \text{m/s}$ (PVC). (c) $a = 492.5\ \text{m/s}$ (steel with 0.1% free air, less than half the air-free speed).

## 3. Joukowsky equation, critical closure time and slow valve closure

Apply linear momentum to a control volume moving with the acoustic pressure front at speed $a$. In time $dt$, a fluid mass $dm = \rho A a\,dt$ crosses the front and decelerates by $\Delta V$. The net pressure force across the front is $-\Delta p\,A$, so impulse equals change in momentum:

$$-\Delta p\,A\,dt = (\rho A a\,dt)(-\Delta V) \quad \Rightarrow \quad \Delta p = \rho a\,\Delta V$$

Dividing by specific weight $\gamma = \rho g$ gives the **Joukowsky (or Allievi-Joukowsky) equation**, the single most important formula in surge analysis.

> [!info] Joukowsky equation and critical closure time
> For a **rapid** velocity change $\Delta V$ (occurring in closure time $t_c \le T_c$), the maximum pressure rise and piezometric head rise are:
>
> $$\Delta p = \rho a\,\Delta V, \qquad \Delta H = \frac{a\,\Delta V}{g}$$
>
> The **critical closure time** (pipe reflection period) $T_c$ is the round-trip travel time of the wave from the valve to the nearest reflecting boundary (reservoir, tank, or larger header) and back:
>
> $$T_c = \frac{2L}{a}$$
>
> - **Rapid closure ($t_c \le 2L/a$):** full Joukowsky surge develops before the first relief wave returns from the reservoir.
> - **Slow closure ($t_c > 2L/a$):** returning relief waves arrive at the valve before flow stops and cap the peak surge below the Joukowsky value.
>
> *(Wylie, Streeter & Suo, Ch. 1, pp. 2-6; Chaudhry, Ch. 1, pp. 10-14)*

> [!tip] Quick fact
> Rule of thumb for water in a steel pipe ($a \approx 1000\text{ to }1200\ \text{m/s}$): stopping $1\ \text{m/s}$ of velocity rapidly creates roughly **$100\text{ to }120\ \text{m}$ of surge head** ($\approx 1.0\text{ to }1.2\ \text{MPa}$, or $10\text{ to }12\ \text{bar}$). That is why water pipelines are usually sized around $1.5\text{ to }2.5\ \text{m/s}$ even when friction alone would allow faster flow.

**Slow closure estimates ($t_c > 2L/a$).** When a valve closes slowly, the surge depends on how the valve area drops with time. Two classical hand-calculation tools bridge the gap before running a full numerical simulation:

1. **Michaud's formula (linear velocity decay):** Assumes velocity drops linearly over $t_c$ and gives an upper-bound estimate for slow closures:
   $$\Delta H_{\text{Michaud}} = \frac{2 L V_0}{g t_c} = \Delta H_{\text{Jouk}}\left(\frac{T_c}{t_c}\right)$$
   Notice that Michaud's formula is simply **twice** the rigid-column pressure rise $\frac{L V_0}{g t_c}$ because it accounts for wave reflection superposing on the decelerating column.
2. **Allievi's method (uniform linear gate-area closure):** Defines two dimensionless groups, the **pipeline constant** $\rho^*$ and the **dimensionless closure time** $\theta$:
   $$\rho^* = \frac{a V_0}{2 g H_0}, \qquad \theta = \frac{a t_c}{2 L} = \frac{t_c}{T_c}$$
   For a slow uniform-rate gate closure ($\theta > 1$), Allievi's approximate peak surge ratio $N = (\rho^* / \theta)^2$ yields:
   $$\frac{\Delta H}{H_0} = \frac{N}{2} + \sqrt{\left(\frac{N}{2}\right)^2 + N}$$
   where $H_0$ is the steady static head at the valve before closure *(Chaudhry, Ch. 2, pp. 62-66)*.

![[wh-03-closure-pressure.webp|580]]
*Fig. 3. Left: Peak surge head ratio vs. dimensionless closure time $t_c / (2L/a)$ with the rapid plateau and slow decay zones. Right: Flow vs. time for a standard linear-stroke gate valve compared to a two-stage closure profile. Standard hydraulic transient behavior (Chaudhry, Ch. 2, pp. 58-66).*

> [!warning] Trap: nominal vs. effective valve closure time
> A gate, ball, or butterfly valve operated at constant actuator speed does not cut flow linearly. Because the valve's head loss $K$ is tiny compared to pipeline friction while the valve is more than half open, **70% to 85% of the flow shutoff happens in the final 20% to 30% of stroke**. A 15-second linear stroke can have an effective closure time of only 3 to 4 seconds and trigger full Joukowsky surge. Standard engineering practice uses **two-stage closure**: close the first 80% of stroke quickly, then creep through the final 20% slowly.

**Code surge pressure allowances.** Pipeline design codes set strict ceilings on transient overpressure:
- **ASME B31.4 (Liquid and Slurry Pipelines, Par. 402.2.4 / 404.1.2):** Surge pressure may not exceed **110% of the internal design pressure (MOP)** (a 10% transient allowance above maximum operating pressure).
- **ASME B31.3 (Process Piping, Par. 302.2.4):** Allows occasional pressure variations up to **133% of design pressure** for brief durations (no more than 10 hours at a time and no more than 100 hours per year), though many plant owners still enforce a stricter 110% limit on pump discharge lines.

> [!example] Worked Example 3. Rapid vs. slow valve closure and ASME B31.4 compliance (original problem, built on Section 3)
> A horizontal $1200\ \text{m}$ long welded steel pipeline ($D = 300\ \text{mm}$, $e = 6.4\ \text{mm}$, $E = 207\ \text{GPa}$, $\nu = 0.30$, anchored throughout) carries $Q = 0.14\ \text{m}^3/\text{s}$ of water at 20 deg C. Steady gauge pressure just upstream of the terminal valve is $p_0 = 600\ \text{kPa}$. The line's maximum operating pressure (MOP) is $1000\ \text{kPa}$ under ASME B31.4.
> **(a)** Find the steady velocity $V_0$, wave speed $a$, and critical closure time $T_c$.
> **(b)** Calculate the peak pressure at the valve for a rapid closure ($t_c = 1.5\ \text{s}$) and check ASME B31.4 compliance.
> **(c)** Calculate the peak pressure for a slow closure of $t_c = 10\ \text{s}$ using both Michaud's formula and Allievi's formula.
> **(d)** Find the minimum linear-velocity closure time (Michaud) required to stay within the ASME B31.4 surge ceiling.
>
> **Basis:** $K_w = 2.15\ \text{GPa}$, $\rho = 1000\ \text{kg/m}^3$, $g = 9.81\ \text{m/s}^2$, ASME B31.4 limit $= 1.10 \times \text{MOP} = 1100\ \text{kPa}$.
>
> **(a) Velocity, wave speed, and critical closure time:**
> $$A = \frac{\pi}{4}(0.30\ \text{m})^2 = 0.07069\ \text{m}^2, \qquad V_0 = \frac{0.14\ \text{m}^3/\text{s}}{0.07069\ \text{m}^2} = 1.9806\ \text{m/s}$$
> With $D/e = 300/6.4 = 46.875$ and $c_1 = 1 - 0.30^2 = 0.910$:
> $$a = \sqrt{\frac{2.15\times10^6\ \text{m}^2/\text{s}^2}{1 + (2.15/207)(46.875)(0.910)}} = \sqrt{\frac{2.15\times10^6}{1.4430}} = 1220.6\ \text{m/s}$$
> $$T_c = \frac{2L}{a} = \frac{2(1200\ \text{m})}{1220.6\ \text{m/s}} = 1.966\ \text{s}$$
>
> **(b) Rapid closure ($t_c = 1.5\ \text{s} \le 1.966\ \text{s}$):**
> $$\Delta p_{\text{Jouk}} = \rho a V_0 = (1000\ \text{kg/m}^3)(1220.6\ \text{m/s})(1.9806\ \text{m/s}) = 2417.5\ \text{kPa}$$
> $$\Delta H_{\text{Jouk}} = \frac{2417.5\times10^3}{(1000)(9.81)} = 246.4\ \text{m}$$
> $$p_{\max,\text{rapid}} = p_0 + \Delta p_{\text{Jouk}} = 600 + 2417.5 = 3017.5\ \text{kPa} \gg 1100\ \text{kPa} \quad (\textbf{FAILS ASME B31.4})$$
>
> **(c) Slow closure ($t_c = 10\ \text{s} > 1.966\ \text{s}$):**
> *Michaud:*
> $$\Delta H_{\text{Michaud}} = \frac{2 L V_0}{g t_c} = \frac{2(1200\ \text{m})(1.9806\ \text{m/s})}{(9.81\ \text{m/s}^2)(10\ \text{s})} = 48.45\ \text{m}$$
> $$\Delta p_{\text{Michaud}} = \rho g \Delta H_{\text{Michaud}} = (1000)(9.81)(48.45) = 475.3\ \text{kPa}$$
> $$p_{\max,\text{Michaud}} = 600 + 475.3 = 1075.3\ \text{kPa} \le 1100\ \text{kPa} \quad (\textbf{PASSES})$$
>
> *Allievi (with $H_0 = 600\times10^3 / 9810 = 61.16\ \text{m}$):*
> $$\rho^* = \frac{a V_0}{2 g H_0} = \frac{(1220.6)(1.9806)}{2(9.81)(61.16)} = 2.015, \qquad \theta = \frac{t_c}{T_c} = \frac{10}{1.966} = 5.086$$
> $$N = \left(\frac{\rho^*}{\theta}\right)^2 = \left(\frac{2.015}{5.086}\right)^2 = 0.1570$$
> $$\frac{\Delta H}{H_0} = \frac{0.1570}{2} + \sqrt{\left(\frac{0.1570}{2}\right)^2 + 0.1570} = 0.0785 + 0.4039 = 0.4824$$
> $$\Delta H_{\text{Allievi}} = (0.4824)(61.16\ \text{m}) = 29.50\ \text{m} \quad (\Delta p = 289.4\ \text{kPa}, \quad p_{\max} = 889.4\ \text{kPa})$$
>
> **(d) Minimum linear closure time for $p_{\max} \le 1100\ \text{kPa}$ ($\Delta p_{\text{allow}} = 500\ \text{kPa}$):**
> $$t_{c,\min} = \frac{2 L \rho V_0}{\Delta p_{\text{allow}}} = \frac{2(1200\ \text{m})(1000\ \text{kg/m}^3)(1.9806\ \text{m/s})}{500{,}000\ \text{Pa}} = 9.51\ \text{s}$$
>
> > [!success] Answer
> > (a) $V_0 = 1.98\ \text{m/s}$, $a = 1221\ \text{m/s}$, $T_c = 1.97\ \text{s}$. (b) Rapid closure hits $3018\ \text{kPa}$, nearly triple the $1100\ \text{kPa}$ ASME B31.4 limit. (c) At $t_c = 10\ \text{s}$, Michaud gives $1075\ \text{kPa}$ and Allievi gives $889\ \text{kPa}$ (both pass). (d) Minimum linear-velocity closure time is $9.51\ \text{s}$ (specify a longer two-stage valve closure in practice).

## 4. Column separation, transient cavitation and the Method of Characteristics

Valve closures create positive overpressure spikes first. **Pump power failures (trips)** create the opposite hazard first: a **negative (downsurge) pressure wave** racing downstream from the pump discharge. As the impeller coasts down, the liquid column already moving forward in the pipeline pulls away from the pump by inertia and drops the hydraulic grade line (HGL) sharply.

If the transient HGL dips below the pipeline elevation $z(x)$ by an amount equal to atmospheric head minus vapor pressure head (about $10.1\ \text{m}$ for 20 deg C water at sea level), the liquid boils locally and a vapor pocket opens. This event is **liquid column separation**.

> [!info] Liquid column separation and cavity collapse
> **Column separation** occurs when transient pressure drops to the liquid vapor pressure $p_v$, splitting the continuous liquid column with a vapor cavity (most often just downstream of a tripped pump or at a high crest along the pipeline profile). When the downstream reservoir head later reverses the flow and slams the two liquid columns back together, the cavity collapses instantaneously and triggers a **secondary water hammer spike** that can exceed the initial Joukowsky surge and rupture the pipe.
>
> Condition for cavitation onset at elevation $z$:
> $$H_{\min}(x) \le z(x) + H_{v,\text{gauge}} = z(x) + \frac{p_v - p_{\text{atm}}}{\rho g}$$
>
> *(Wylie, Streeter & Suo, Ch. 8, pp. 166-175; Chaudhry, Ch. 10, pp. 365-372)*

**Governing 1D transient equations and Method of Characteristics (MOC).** Real pipelines include wall friction, elevation changes, branching tees, pumps, and air vessels, so closed-form Joukowsky or Allievi equations cannot track every reflection. Commercial transient solvers (AFT Impulse, Bentley HAMMER, PIPENET) integrate the coupled one-dimensional momentum and continuity PDEs:

$$\frac{\partial H}{\partial x} + \frac{1}{g A}\frac{\partial Q}{\partial t} + \frac{f Q |Q|}{2 g D A^2} = 0 \qquad \text{(Momentum)}$$

$$\frac{\partial Q}{\partial x} + \frac{g A}{a^2}\frac{\partial H}{\partial t} = 0 \qquad \text{(Continuity)}$$

Using the **Method of Characteristics (MOC)**, these two partial differential equations reduce to ordinary differential equations valid along two straight space-time paths of slope $dx/dt = +a$ (the $C^+$ characteristic) and $dx/dt = -a$ (the $C^-$ characteristic). Dividing the pipe into $N$ equal reaches of length $\Delta x = L/N$ and locking the time step to the Courant condition $\Delta t = \Delta x / a$, the state $(H_P, Q_P)$ at interior node $i$ at time $t + \Delta t$ is computed explicitly from its two neighbors $A(i-1, t)$ and $B(i+1, t)$:

$$C^+:\quad H_P = C_P - B Q_P, \qquad C_P = H_A + B Q_A - R Q_A |Q_A|$$

$$C^-:\quad H_P = C_M + B Q_P, \qquad C_M = H_B - B Q_B + R Q_B |Q_B|$$

where the pipeline impedance $B$ and reach friction resistance $R$ are:

$$B = \frac{a}{g A}, \qquad R = \frac{f \Delta x}{2 g D A^2}$$

Solving the two linear equations for any interior node $P$ takes two lines of arithmetic:

$$H_P = \frac{C_P + C_M}{2}, \qquad Q_P = \frac{C_P - C_M}{2 B}$$

At a boundary node (such as a reservoir with fixed $H_P = H_{\text{res}}$, or a closed downstream valve with $Q_P = 0$), only one characteristic reaches the boundary ($C^-$ at the upstream end, $C^+$ at the downstream end), and the boundary condition supplies the second equation.

![[wh-04-moc-grid-cavitation.webp|580]]
*Fig. 4. Left: Method of Characteristics space-time grid showing $C^+$ and $C^-$ paths from $A$ and $B$ to $P$ with $\Delta t = \Delta x / a$. Right: Pipeline elevation profile where the minimum transient HGL after a pump trip drops below the vapor-pressure line at a high crest and opens a vapor cavity. Standard transient formulation (Wylie, Streeter & Suo, Ch. 3, pp. 42-49).*

> [!tip] Quick fact
> In the MOC scheme, the Courant number $Cr = a\Delta t / \Delta x$ must equal $1.0$ (or $\le 1.0$ with interpolation). Choosing $\Delta t > \Delta x / a$ violates physical causality because the numerical scheme steps faster than the acoustic wave and becomes unstable immediately.

> [!example] Worked Example 4. Single-step MOC calculation and high-point column separation check (original problem, built on Section 4)
> A $1000\ \text{m}$ long horizontal pipe ($D = 400\ \text{mm}$, $f = 0.020$, $a = 1000\ \text{m/s}$) is divided into $N = 4$ equal reaches for MOC analysis.
> **(a)** Find $\Delta x$, $\Delta t$, pipeline impedance $B$, and reach resistance $R$.
> **(b)** At time $t$, node $A$ ($i-1$) has $H_A = 52.0\ \text{m}$, $Q_A = 0.25\ \text{m}^3/\text{s}$, and node $B$ ($i+1$) has $H_B = 48.0\ \text{m}$, $Q_B = 0.20\ \text{m}^3/\text{s}$. Compute $H_P$ and $Q_P$ at interior node $P$ at $t + \Delta t$.
> **(c)** At the downstream valve boundary, the adjacent upstream node has $H = 46.0\ \text{m}$ and $Q = 0.25\ \text{m}^3/\text{s}$ just before the valve snaps completely shut ($Q_P = 0$). Find the valve head $H_{\text{valve}}$ one time step later.
> **(d)** On a separate hilly line ($a = 1000\ \text{m/s}$), a crest sits at elevation $z = 28.0\ \text{m}$ where the steady HGL is $45.0\ \text{m}$. What maximum negative velocity change $\Delta V_{\text{crit}}$ can a pump trip cause before column separation starts at the crest (20 deg C water, $p_{\text{atm}} = 10.33\ \text{m}$, $p_v = 0.24\ \text{m}$)?
>
> **Basis:** $g = 9.81\ \text{m/s}^2$; explicit friction approximation $R Q|Q|$.
>
> **(a) MOC grid constants:**
> $$A = \frac{\pi}{4}(0.40\ \text{m})^2 = 0.12566\ \text{m}^2$$
> $$\Delta x = \frac{1000\ \text{m}}{4} = 250.0\ \text{m}, \qquad \Delta t = \frac{\Delta x}{a} = \frac{250.0\ \text{m}}{1000\ \text{m/s}} = 0.250\ \text{s}$$
> $$B = \frac{a}{g A} = \frac{1000\ \text{m/s}}{(9.81\ \text{m/s}^2)(0.12566\ \text{m}^2)} = 811.19\ \text{s/m}^2$$
> $$R = \frac{f \Delta x}{2 g D A^2} = \frac{(0.020)(250.0\ \text{m})}{2(9.81\ \text{m/s}^2)(0.40\ \text{m})(0.12566\ \text{m}^2)^2} = 40.345\ \text{s}^2/\text{m}^5$$
>
> **(b) Interior node $P$:**
> $$C_P = H_A + B Q_A - R Q_A |Q_A| = 52.0 + (811.19)(0.25) - (40.345)(0.25)^2 = 52.0 + 202.80 - 2.52 = 252.28\ \text{m}$$
> $$C_M = H_B - B Q_B + R Q_B |Q_B| = 48.0 - (811.19)(0.20) + (40.345)(0.20)^2 = 48.0 - 162.24 + 1.61 = -112.62\ \text{m}$$
> $$H_P = \frac{C_P + C_M}{2} = \frac{252.28 + (-112.62)}{2} = 69.83\ \text{m}$$
> $$Q_P = \frac{C_P - C_M}{2 B} = \frac{252.28 - (-112.62)}{2(811.19)} = 0.2249\ \text{m}^3/\text{s}$$
>
> **(c) Closed valve boundary ($Q_P = 0$, $C^+$ only):**
> $$H_{\text{valve}} = C_{P,v} = 46.0 + (811.19)(0.25) - (40.345)(0.25)^2 = 246.28\ \text{m}$$
>
> **(d) High-point column separation margin:**
> $$H_{v,\text{gauge}} = 0.24 - 10.33 = -10.09\ \text{m}$$
> $$H_{\text{min,allow}} = z + H_{v,\text{gauge}} = 28.0 + (-10.09) = 17.91\ \text{m}$$
> $$\Delta H_{\text{margin}} = H_{\text{steady}} - H_{\text{min,allow}} = 45.0 - 17.91 = 27.09\ \text{m}$$
> $$\Delta V_{\text{crit}} = \frac{g \Delta H_{\text{margin}}}{a} = \frac{(9.81\ \text{m/s}^2)(27.09\ \text{m})}{1000\ \text{m/s}} = 0.266\ \text{m/s}$$
>
> > [!success] Answer
> > (a) $\Delta x = 250\ \text{m}$, $\Delta t = 0.250\ \text{s}$, $B = 811.2\ \text{s/m}^2$, $R = 40.35\ \text{s}^2/\text{m}^5$. (b) $H_P = 69.8\ \text{m}$, $Q_P = 0.225\ \text{m}^3/\text{s}$. (c) $H_{\text{valve}} = 246.3\ \text{m}$. (d) A velocity drop of only $0.266\ \text{m/s}$ reaches vapor pressure at the crest; elevated crests therefore require vacuum breakers or air vessels.

## 5. Surge suppression devices and protection sizing

Every surge-control device works by one of three physical levers: lengthening the deceleration time $t_c$, shortening the effective wave-reflection length $L$, or absorbing/venting liquid volume to cushion pressure swings.

| Protection device | Where it lives | Primary action | Key sizing / operating rule |
|---|---|---|---|
| **Two-stage control valve** | Pipeline discharge or turbine wicket gates | Stretches effective closure time $t_c \gg 2L/a$ | Close first 80% fast, last 20% slow |
| **Open surge tank** | Hydroelectric tunnel-to-penstock junction | Reflects waves as a free surface; converts fast water hammer into slow mass oscillation | Tank area $A_s > A_{\text{Thoma}}$ (typically $1.5\times$ to $2\times$ safety factor) |
| **Hydropneumatic air vessel (bladder tank)** | Just downstream of pump check valve | Supplies pressurized water during pump trip downsurge; cushions return upsurge | Polytropic gas law $p V^{1.2} = \text{const}$; asymmetric orifice (free outflow, throttled inflow) |
| **Surge relief valve (PRV) / anticipator** | Pump discharge header or valve station | Vents liquid to suction tank when pressure exceeds setpoint (typically 105% MOP) | Fast opening (milliseconds), slow closing so relief closure itself does not hammer |
| **Air/vacuum release valve** | High crests along pipeline profile | Admits air when pressure drops below atmospheric to prevent column separation | Large intake orifice, small/throttled air-exhaust orifice to prevent air-slam |
| **Pump flywheel** | Coupled to pump/motor shaft | Increases rotating inertia ($GD^2$ or $I$) to stretch coast-down time after power loss | Practical on small-to-medium pumps; limited by motor starting torque |

![[wh-05-surge-devices.webp|580]]
*Fig. 5. Left: Pumping main equipped with a hydropneumatic air vessel near the pump check valve and an air/vacuum valve at the high crest that lifts the minimum transient HGL clear of the pipe profile. Right: Open surge tank mass oscillation from Example 5 comparing the frictionless limit against tunnel-damped oscillation. Standard surge-protection layout (Chaudhry, Ch. 11, pp. 401-425).*

**Open surge tank equations (frictionless mass oscillation and Thoma stability).** When a hydroelectric turbine suddenly rejects full load, the water in the long headrace tunnel (length $L$, area $A_p$, velocity $V_0$) cannot stop immediately; it spills up into the vertical surge tank (cross-sectional area $A_s$). Converting the tunnel's kinetic energy $\frac{1}{2}\rho L A_p V_0^2$ into potential energy $\frac{1}{2}\rho g A_s Z_{\max}^2$ gives the frictionless maximum upsurge $Z_{\max}$ and oscillation period $T$:

$$Z_{\max} = V_0 \sqrt{\frac{L A_p}{g A_s}}, \qquad T = 2\pi \sqrt{\frac{L A_s}{g A_p}}$$

Because a turbine governor holds power constant by opening the gates slightly when head drops, too small a surge tank can amplify small oscillations instead of damping them. **Thoma (1910)** derived the minimum cross-sectional area $A_{\text{Th}}$ required for small-amplitude stability:

$$A_{\text{Th}} = \frac{L A_p}{2 g \alpha H_{\text{net}}}$$

where $\alpha = h_f / V_0^2 = f L / (2 g D_p)$ is the tunnel friction loss coefficient and $H_{\text{net}} = H_0 - h_f$ is the net head on the turbine *(Chaudhry, Ch. 11, pp. 412-418)*.

**Hydropneumatic air vessel sizing.** A closed steel pressure vessel (often with an internal rubber bladder separating nitrogen gas from water) is a compact surge tank for pumping mains where an open tower would have to be 50 to 100 m tall. During a pump trip, the gas pocket expands from initial volume $V_{g0}$ at absolute pressure $p_0$ to maximum volume $V_{g,\max}$ at minimum allowed pressure $p_{\min}$, following the polytropic law:

$$p_0 V_{g0}^n = p_{\min} V_{g,\max}^n \quad \Rightarrow \quad V_{g,\max} = V_{g0}\left(\frac{p_0}{p_{\min}}\right)^{1/n}$$

Standard transient practice uses **$n = 1.2$** as a compromise between isothermal ($n = 1.0$, slow swings) and adiabatic ($n = 1.4$, fast swings) gas behavior. The total vessel volume must exceed $V_{g,\max}$ by a water-seal margin (typically 15% to 25%) so gas never escapes into the main pipeline.

> [!tip] Quick fact
> Always use **absolute pressure** ($p_{\text{gauge}} + p_{\text{atm}}$) inside the polytropic air-vessel equation $p V^n = \text{const}$. Plugging gauge pressure into $p_0 / p_{\min}$ is the most common error in air-vessel sizing.

> [!example] Worked Example 5. Open surge tank and hydropneumatic air vessel sizing (original problem, built on Section 5)
> **(a)** A hydroelectric headrace tunnel ($L = 1500\ \text{m}$, $D_p = 2.4\ \text{m}$, $f = 0.018$) carries water at $V_0 = 3.0\ \text{m/s}$ from a reservoir at gross head $H_0 = 80\ \text{m}$ to a cylindrical open surge tank of diameter $D_s = 10.0\ \text{m}$. On sudden full-load rejection, compute the frictionless maximum upsurge $Z_{\max}$, the mass oscillation period $T$, and the Thoma stability safety factor $A_s / A_{\text{Th}}$.
> **(b)** A pumping main is protected by a hydropneumatic air vessel holding $V_{g0} = 2.50\ \text{m}^3$ of nitrogen at steady absolute pressure $p_0 = 500\ \text{kPa}$. During a pump trip, the vessel pressure is allowed to fall to $p_{\min} = 180\ \text{kPa}$ abs. Using $n = 1.2$, find the expanded gas volume $V_{g,\max}$ and the volume of water discharged into the pipeline.
>
> **Basis:** $g = 9.81\ \text{m/s}^2$; Thoma stability evaluated at steady net head $H_{\text{net}} = H_0 - h_f$.
>
> **(a) Open surge tank:**
> $$A_p = \frac{\pi}{4}(2.4\ \text{m})^2 = 4.5239\ \text{m}^2, \qquad A_s = \frac{\pi}{4}(10.0\ \text{m})^2 = 78.540\ \text{m}^2$$
> $$Z_{\max} = V_0\sqrt{\frac{L A_p}{g A_s}} = (3.0\ \text{m/s})\sqrt{\frac{(1500\ \text{m})(4.5239\ \text{m}^2)}{(9.81\ \text{m/s}^2)(78.540\ \text{m}^2)}} = (3.0)(2.967) = 8.90\ \text{m}$$
> $$T = 2\pi\sqrt{\frac{L A_s}{g A_p}} = 2\pi\sqrt{\frac{(1500\ \text{m})(78.540\ \text{m}^2)}{(9.81\ \text{m/s}^2)(4.5239\ \text{m}^2)}} = 323.7\ \text{s} \quad (5.40\ \text{min})$$
> Tunnel friction head and coefficient:
> $$h_f = f\frac{L}{D_p}\frac{V_0^2}{2g} = (0.018)\left(\frac{1500}{2.4}\right)\frac{3.0^2}{2(9.81)} = 5.16\ \text{m}$$
> $$\alpha = \frac{h_f}{V_0^2} = \frac{5.16\ \text{m}}{(3.0\ \text{m/s})^2} = 0.5734\ \text{s}^2/\text{m}, \qquad H_{\text{net}} = 80.0 - 5.16 = 74.84\ \text{m}$$
> $$A_{\text{Th}} = \frac{L A_p}{2 g \alpha H_{\text{net}}} = \frac{(1500\ \text{m})(4.5239\ \text{m}^2)}{2(9.81\ \text{m/s}^2)(0.5734\ \text{s}^2/\text{m})(74.84\ \text{m})} = 8.06\ \text{m}^2 \quad (D_{\text{Th}} = 3.20\ \text{m})$$
> $$\text{FS}_{\text{Thoma}} = \frac{A_s}{A_{\text{Th}}} = \frac{78.54}{8.06} = 9.74 \gg 1.5 \quad (\textbf{Stable})$$
>
> **(b) Hydropneumatic air vessel ($n = 1.2$):**
> $$V_{g,\max} = V_{g0}\left(\frac{p_0}{p_{\min}}\right)^{1/n} = (2.50\ \text{m}^3)\left(\frac{500\ \text{kPa}}{180\ \text{kPa}}\right)^{1/1.2} = (2.50)(2.7778)^{0.8333} = 5.857\ \text{m}^3$$
> $$\Delta V_{\text{water}} = V_{g,\max} - V_{g0} = 5.857 - 2.50 = 3.357\ \text{m}^3$$
>
> > [!success] Answer
> > (a) $Z_{\max} = 8.90\ \text{m}$, $T = 324\ \text{s}$, $A_{\text{Th}} = 8.06\ \text{m}^2$ (safety factor $9.74$, well above the $1.5$ stability threshold). (b) Gas expands to $5.86\ \text{m}^3$ and supplies $3.36\ \text{m}^3$ of water to arrest the downsurge (specify at least a $7.0\text{ to }7.5\ \text{m}^3$ total tank volume for water seal).

## 6. Slurry pipe flow fundamentals: properties, regimes and settling

Industrial plants move millions of tons of solids through pipelines every day: coal bottom ash at thermal power plants, copper and nickel tailings at Philippine mines, dredged sand, and limestone slurry in flue-gas desulfurization (FGD) scrubbers. A **slurry** is a two-phase solid-liquid mixture. Unlike pure water in [[Pipe Flow, Losses and Networks]], a slurry's density, apparent viscosity, and friction loss depend on both concentration and velocity, and slowing the pipe down too much lets solids settle into a stationary bed that plugs the line.

> [!info] Slurry concentration and mixture density
> For solid particles of specific gravity $S_s = \rho_s / \rho_w$ carried in a liquid of specific gravity $S_l = \rho_l / \rho_w$:
> - **Volumetric solids concentration:** $C_v = \dfrac{V_{\text{solids}}}{V_{\text{mixture}}}$
> - **Mass (weight) solids concentration:** $C_w = \dfrac{m_{\text{solids}}}{m_{\text{mixture}}}$
> - **Mixture specific gravity:** $S_m = S_l + C_v(S_s - S_l) = \dfrac{1}{\dfrac{C_w}{S_s} + \dfrac{1 - C_w}{S_l}}$
> - **Exact conversion ($C_w \leftrightarrow C_v$):**
> $$C_v = \frac{C_w / S_s}{C_w / S_s + (1 - C_w)/S_l}, \qquad C_w = \frac{C_v S_s}{S_m}$$
>
> *(Wilson et al., Ch. 1-2, pp. 12-18; Wasp et al., Ch. 2, pp. 19-24)*

**Four slurry flow regimes.** As mixture velocity $V_m$ decreases in a horizontal pipe, gravity competes against turbulent eddies and the flow passes through four distinct physical states:

1. **Homogeneous (non-settling) flow:** Fine particles (typically $d_p < 40\text{ to }50\ \mu\text{m}$, such as clay, mud, fine fly ash, or cement) stay uniformly dispersed across the pipe cross-section. The mixture behaves as a single-phase **non-Newtonian fluid**, commonly modeled as a **Bingham plastic**:
   $$\tau = \tau_y + \eta_p \dot{\gamma}$$
   where $\tau_y$ is the yield stress ($\text{Pa}$) that must be exceeded before flow starts and $\eta_p$ is the plastic viscosity ($\text{Pa}\cdot\text{s}$).
2. **Heterogeneous (settling) flow:** Coarser particles ($d_p \approx 0.1\text{ to }2\ \text{mm}$, such as sand or mine tailings) are kept in suspension by turbulence, but concentration is higher near the bottom of the pipe than at the top. Most long-distance industrial slurry lines operate here.
3. **Moving bed / saltation:** At lower speed, coarse particles drop onto the pipe invert and bounce (saltate) or slide as a dense moving bed while finer particles remain suspended above.
4. **Stationary bed (deposition):** Below the **critical deposition velocity $V_D$**, a stationary layer of solids builds up on the pipe floor. The open flow area shrinks, local velocity rises slightly to carry the remaining flow, and head loss spikes steeply. A slight dip in pump speed then plugs the pipeline solid.

![[wh-06-slurry-regimes.webp|540]]
*Fig. 6. Hydraulic gradient $i_m$ (m of water per m of pipe) vs. mixture velocity $V_m$ for a 20% sand-water slurry in a 250 mm pipe, compared with clear water $i_l$. The minimum of the $i_m$ curve sits near the critical deposition velocity $V_D$ and marks the lower edge of the safe operating window. Computed from Durand-Condolios relations (Wilson et al., Ch. 3, pp. 49-56).*

**Terminal settling velocity $v_t$.** Whether a particle settles out depends on its free-fall terminal velocity $v_t$ in the carrier liquid, found by balancing submerged weight against fluid drag:

$$v_t = \sqrt{\frac{4 g d_p (S_s - S_l)}{3 C_D S_l}}$$

For very fine particles ($Re_p = \rho_l v_t d_p / \mu_l < 0.1$), Stokes' law ($C_D = 24 / Re_p$) gives $v_t = \frac{g d_p^2 (S_s - S_l)}{18 \nu_l}$. For intermediate sand-sized particles ($0.1 < Re_p < 1000$), the **Schiller-Naumann** drag correlation $C_D = \frac{24}{Re_p}(1 + 0.15 Re_p^{0.687})$ requires a short iteration because $C_D$ depends on $v_t$. Above $Re_p > 1000$ (coarse gravel), $C_D \approx 0.44$ for spheres (up to $0.8\text{ to }1.2$ for angular crushed rock).

> [!tip] Quick fact
> Slurry hydraulic gradient $i_m$ is almost always expressed in **meters of clear water per meter of pipe** ($\text{m}_w/\text{m}$), NOT meters of slurry. Converting to pressure drop uses water's specific weight: $\Delta p = \rho_w g i_m L$. Mixing up $\rho_w$ and $\rho_m$ here introduces a 20% to 50% error.

> [!example] Worked Example 6. Slurry concentration conversion and terminal settling velocity (original problem, built on Section 6)
> Silica sand ($S_s = 2.65$, median grain diameter $d_{50} = 0.40\ \text{mm}$) is mixed with water at 20 deg C ($S_l = 1.00$, $\rho_w = 1000\ \text{kg/m}^3$, $\mu_w = 1.002\times10^{-3}\ \text{Pa}\cdot\text{s}$) to a mass concentration of $C_w = 35\%$.
> **(a)** Find the volumetric concentration $C_v$, mixture specific gravity $S_m$, and mixture density $\rho_m$.
> **(b)** Calculate the terminal settling velocity $v_t$ of a $0.40\ \text{mm}$ spherical sand grain using Schiller-Naumann drag, and show why uncorrected Stokes' law fails here.
>
> **Basis:** $g = 9.81\ \text{m/s}^2$, $\nu_w = 1.004\times10^{-6}\ \text{m}^2/\text{s}$, spherical particle approximation.
>
> **(a) Concentration and mixture density:**
> $$C_v = \frac{0.35 / 2.65}{0.35 / 2.65 + (1 - 0.35)/1.00} = \frac{0.13208}{0.13208 + 0.65000} = 0.1689 \quad (16.89\%)$$
> $$S_m = 1.00 + (0.1689)(2.65 - 1.00) = 1.2786, \qquad \rho_m = (1.2786)(1000\ \text{kg/m}^3) = 1278.6\ \text{kg/m}^3$$
>
> **(b) Terminal settling velocity ($d_p = 0.40\times10^{-3}\ \text{m}$):**
> First test Stokes' law:
> $$v_{t,\text{Stokes}} = \frac{(9.81\ \text{m/s}^2)(0.40\times10^{-3}\ \text{m})^2(2.65 - 1.00)}{18(1.004\times10^{-6}\ \text{m}^2/\text{s})} = 0.1433\ \text{m/s}$$
> That gives $Re_p = (0.1433)(0.40\times10^{-3}) / (1.004\times10^{-6}) = 57.1 \gg 0.1$, so Stokes' law is invalid (it overpredicts $v_t$ by more than double).
>
> Iterating with Schiller-Naumann ($C_D = \frac{24}{Re_p}(1 + 0.15 Re_p^{0.687})$) converges to:
> $$v_t = 0.0612\ \text{m/s}, \qquad Re_p = \frac{(1000)(0.0612)(0.40\times10^{-3})}{1.002\times10^{-3}} = 24.42$$
> $$C_D = \frac{24}{24.42}\left[1 + 0.15(24.42)^{0.687}\right] = (0.9828)(2.347) = 2.307$$
> Check: $v_t = \sqrt{\dfrac{4(9.81)(0.40\times10^{-3})(1.65)}{3(2.307)(1.00)}} = \sqrt{3.742\times10^{-3}} = 0.0612\ \text{m/s}$.
>
> > [!success] Answer
> > (a) $C_v = 16.9\%$, $S_m = 1.279$, $\rho_m = 1279\ \text{kg/m}^3$. (b) $v_t = 0.0612\ \text{m/s}$ ($Re_p = 24.4$, $C_D = 2.31$); Stokes' law overpredicts $v_t$ at $0.143\ \text{m/s}$ because inertial drag is significant at $Re_p = 24$.

## 7. Critical deposition velocity and slurry head loss

Designing a settling-slurry pipeline means threading a narrow velocity window. Run slower than the **critical deposition velocity $V_D$** and solids settle into a stationary bed that chokes the pipe. Run much faster than $V_D$ and two penalties hit at once: head loss grows roughly with $V_m^2$, and abrasive pipe-wall erosion scales steeply with velocity ($\text{wear rate} \propto V_m^{2.5\text{ to }3.0}$). Designers therefore target an operating velocity $10\%$ to $25\%$ above $V_D$ (typically $1.15 V_D$ to $1.25 V_D$).

> [!info] Durand-Condolios critical deposition velocity
> The **critical deposition velocity** $V_D$ (limit deposit velocity) is the lowest mean mixture velocity at which all solids remain in motion without forming a stationary bed on the pipe invert. Durand and Condolios (1952) correlated it through a modified Froude parameter $F_L$:
>
> $$V_D = F_L \sqrt{2 g D \left(\frac{S_s - S_l}{S_l}\right)}$$
>
> For water ($S_l = 1.0$) and particles between $0.08\ \text{mm}$ and $5\ \text{mm}$ up to $C_v = 30\%$, **Schiller and Herbich (1991)** fitted Durand's chart analytically as:
>
> $$F_L = 1.3\,C_v^{0.125}\left[1 - \exp(-6.9\,d_{50})\right]$$
>
> where $d_{50}$ is the median particle diameter in **millimeters** (mm) and $C_v$ is the volumetric solids fraction (decimal). For very coarse gravel ($d_{50} > 2\ \text{mm}$), $F_L$ approaches a constant ceiling near $1.34$.
>
> *(Durand & Condolios, 1952; Wilson et al., Ch. 5, pp. 102-112; Schiller & Herbich, 1991)*

![[wh-07-durand-fl.webp|540]]
*Fig. 7. Durand deposition velocity factor $F_L$ vs. median grain diameter $d_{50}$ (mm) for volumetric concentrations from 5% to 30%, plotted from the Schiller-Herbich analytical fit. Standard slurry correlation (Wilson et al., Ch. 5, pp. 104-109).*

**Heterogeneous slurry head loss (Durand-Condolios equation).** Above $V_D$, the slurry hydraulic gradient $i_m$ (in $\text{m}_w/\text{m}$) equals the clear-water Darcy-Weisbach gradient $i_l = f_l V_m^2 / (2 g D)$ plus an excess solids friction term:

$$\Phi = \frac{i_m - i_l}{C_v\,i_l} = K \left[\frac{V_m^2 \sqrt{C_D}}{g D (S_s - 1)}\right]^{-1.5} = K\,\Psi^{-1.5}$$

Rearranging for the total slurry gradient gives:

$$i_m = i_l\left(1 + \Phi\,C_v\right)$$

In the standard Worster/Durand form using the particle drag coefficient $C_D$, **$K = 81$** (some texts quote $82$ to $85$ depending on the exact definition of particle Froude number; always state $K$ in Basis). Notice the physical scaling: because $\Phi \propto V_m^{-3}$ while $i_l \propto V_m^2$, the excess solids term $(i_m - i_l) \propto V_m^{-1}$ **decreases** as velocity rises, while the clear-water friction term grows as $V_m^2$. The sum of those two opposing curves creates the characteristic U-shaped minimum near $V_D$ shown in Figure 6.

**Broad particle-size distributions (Wasp two-vehicle model) and inclined pipes.** Real mine tailings and coal slurries contain both fine silt ($< 50\ \mu\text{m}$) and coarse sand. **Wasp et al. (1977)** split the solids into two conceptual fractions:
1. A **homogeneous vehicle** (water plus fine particles) whose higher density $\rho_v$ and apparent viscosity $\mu_v$ reduce the settling rate of coarse grains and calculate the base friction gradient $i_v$.
2. A **heterogeneous bed-load fraction** (coarser size bands) whose excess gradient $\Delta i_{\text{het}}$ is summed via Durand's equation using the vehicle's properties.

For a pipe inclined at angle $\theta$ above horizontal, gravity reduces the normal force of solids against the pipe wall (multiplying the heterogeneous friction term by $\cos\theta$) while adding a static elevation term for the dense solids *(Wasp et al., Ch. 4, pp. 78-84)*:

$$i_{m,\theta} = i_l + (i_m - i_l)_{\text{horiz}}\cos\theta + C_v(S_s - 1)\sin\theta$$

> [!tip] Quick fact
> In a **vertical** slurry riser ($\theta = 90^\circ$), $\cos\theta = 0$ and $\sin\theta = 1$: the heterogeneous wall-sliding term disappears, and the slurry friction gradient stays close to clear water while the static head rises by $C_v(S_s - 1)$ per meter of lift.

> [!example] Worked Example 7. Critical deposition velocity, Durand head loss, and slurry pumping power (original problem, built on Section 7)
> A horizontal $1000\ \text{m}$ long commercial steel pipeline ($D = 250\ \text{mm}$, $\varepsilon = 0.045\ \text{mm}$) transports a silica sand-water slurry ($S_s = 2.65$, $d_{50} = 0.40\ \text{mm}$, $C_D = 2.307$ from Example 6) at volumetric concentration $C_v = 20\%$.
> **(a)** Calculate the Durand critical deposition velocity $V_D$ using the Schiller-Herbich $F_L$ fit.
> **(b)** Choose an operating velocity of $V_m = 3.20\ \text{m/s}$ (about $13\%$ above $V_D$). Find the clear-water gradient $i_l$, the Durand slurry gradient $i_m$ (using $K = 81$), the total pressure drop over $1000\ \text{m}$, and the hydraulic pumping power.
>
> **Basis:** Water at 20 deg C ($\rho_w = 1000\ \text{kg/m}^3$, $\nu_w = 1.004\times10^{-6}\ \text{m}^2/\text{s}$), $g = 9.81\ \text{m/s}^2$, Darcy $f_l$ iterated from Colebrook (as in [[Pipe Flow, Losses and Networks]]).
>
> **(a) Critical deposition velocity $V_D$:**
> $$F_L = 1.3(0.20)^{0.125}\left[1 - \exp(-6.9 \times 0.40)\right] = 1.3(0.8178)(1 - 0.0633) = 0.9958$$
> $$V_D = F_L\sqrt{2 g D (S_s - 1)} = (0.9958)\sqrt{2(9.81\ \text{m/s}^2)(0.25\ \text{m})(2.65 - 1)} = (0.9958)(2.845) = 2.833\ \text{m/s}$$
>
> **(b) Clear-water gradient, Durand gradient, and pumping power at $V_m = 3.20\ \text{m/s}$:**
> $$A = \frac{\pi}{4}(0.25\ \text{m})^2 = 0.04909\ \text{m}^2, \qquad Q = V_m A = (3.20)(0.04909) = 0.1571\ \text{m}^3/\text{s}$$
> $$Re_l = \frac{V_m D}{\nu_w} = \frac{(3.20)(0.25)}{1.004\times10^{-6}} = 7.968\times10^5, \qquad \frac{\varepsilon}{D} = \frac{0.045}{250} = 0.000180$$
> Colebrook gives $f_l = 0.01468$. The clear-water hydraulic gradient is:
> $$i_l = f_l\frac{V_m^2}{2 g D} = (0.01468)\frac{(3.20\ \text{m/s})^2}{2(9.81\ \text{m/s}^2)(0.25\ \text{m})} = 0.03064\ \text{m}_w/\text{m}$$
> Durand parameter $\Psi$ and excess factor $\Phi$:
> $$\Psi = \frac{V_m^2\sqrt{C_D}}{g D (S_s - 1)} = \frac{(3.20)^2\sqrt{2.307}}{(9.81)(0.25)(1.65)} = \frac{15.554}{4.047} = 3.8435$$
> $$\Phi = 81\,\Psi^{-1.5} = 81(3.8435)^{-1.5} = 10.750$$
> $$i_m = i_l(1 + \Phi\,C_v) = (0.03064)\left[1 + (10.750)(0.20)\right] = (0.03064)(3.150) = 0.09653\ \text{m}_w/\text{m}$$
> Over $L = 1000\ \text{m}$:
> $$h_{f,w} = i_m L = (0.09653)(1000\ \text{m}) = 96.53\ \text{m of water}$$
> $$\Delta p = \rho_w g h_{f,w} = (1000)(9.81)(96.53) = 946.9\ \text{kPa}$$
> $$P_{\text{hyd}} = Q\,\Delta p = (0.1571\ \text{m}^3/\text{s})(946.9\ \text{kPa}) = 148.7\ \text{kW}$$
>
> > [!success] Answer
> > (a) $V_D = 2.83\ \text{m/s}$. (b) $i_m = 0.0965\ \text{m}_w/\text{m}$ ($3.15\times$ the clear-water gradient), $\Delta p = 947\ \text{kPa}$ over $1\ \text{km}$, hydraulic power $148.7\ \text{kW}$.

## 8. Gas-liquid two-phase pipe flow: definitions, slip and flow regimes

In Philippine power and process plants, gas-liquid mixtures travel together inside geothermal two-phase steam-water gathering lines (such as at MakBan, Tiwi, and Tongonan), boiler waterwall riser tubes, refrigeration evaporator suction lines, and offshore oil-gas flowlines. Because the gas density $\rho_g$ is typically $50$ to $1000$ times smaller than the liquid density $\rho_l$, the gas expands to occupy most of the pipe cross-section and races ahead of the heavier liquid.

> [!info] Core gas-liquid two-phase definitions
> For total mass flow rate $\dot{m} = \dot{m}_g + \dot{m}_l$ in a pipe of cross-sectional area $A$:
> - **Mass flux:** $G = \dfrac{\dot{m}}{A}\quad(\text{kg/m}^2\cdot\text{s})$
> - **Vapor (gas) mass quality:** $x = \dfrac{\dot{m}_g}{\dot{m}}$
> - **Superficial velocities** (the velocity each phase *would* have if it occupied the whole pipe alone):
> $$j_g = \frac{\dot{m}_g}{\rho_g A} = \frac{G x}{\rho_g}, \qquad j_l = \frac{\dot{m}_l}{\rho_l A} = \frac{G (1 - x)}{\rho_l}$$
> - **Void fraction $\alpha$ and liquid holdup $H_l$:** $\alpha = \dfrac{A_g}{A}$, $\quad H_l = 1 - \alpha = \dfrac{A_l}{A}$
> - **Actual phase velocities and slip ratio $S$:** $u_g = \dfrac{j_g}{\alpha}$, $\quad u_l = \dfrac{j_l}{1 - \alpha}$, $\quad S = \dfrac{u_g}{u_l}$
> - **Fundamental void-fraction identity:**
> $$\alpha = \frac{1}{1 + \left(\dfrac{1 - x}{x}\right)\left(\dfrac{\rho_g}{\rho_l}\right) S}$$
>
> *(Collier & Thome, Ch. 1-2, pp. 4-12, 34-40)*

Because gas moves faster than liquid ($S > 1$, typically $S = 1.5$ to $5$ in separated pipe flow), the liquid slows down and **piles up inside the pipe** (higher holdup $H_l$ than a no-slip calculation predicts). Consequently, the true in-situ mixture density $\rho_{tp} = \alpha \rho_g + (1 - \alpha)\rho_l$ is significantly larger than the homogeneous density $\rho_h$ calculated at $S = 1$.

**Flow regimes in horizontal vs. vertical pipes.** Gravity acts perpendicular to the flow in horizontal pipes (causing stratification) and parallel to the flow in vertical risers (maintaining axial symmetry):

| Horizontal pipe regimes (increasing $j_g$) | Vertical upward pipe regimes (increasing $j_g$) | Physical structure and engineering impact |
|---|---|---|
| **Stratified smooth / wavy** | **Bubbly flow** | Low gas speed; horizontal liquid rides along bottom with gas above; smooth interface turns wavy as gas shears the surface. |
| **Plug (elongated bubble)** | **Slug (Taylor bubble)** | Bullet-shaped gas pockets alternate with liquid bridges. |
| **Slug flow** | **Churn flow** | Full-bore liquid slugs shoot down the pipe at gas speed. **Primary mechanical hazard:** delivers violent cyclic momentum impacts on elbows, tees, and pipe supports. |
| **Annular / mist flow** | **Annular / mist flow** | High-speed gas core with entrained droplets surrounded by a thin liquid film on the pipe wall. High pressure drop, low vibration, preferred for geothermal two-phase lines. |
| **Dispersed bubble** | **Dispersed bubble** | Very high liquid velocity shears gas into fine uniform bubbles; behaves nearly homogeneously. |

Engineers predict which regime will form using **flow regime maps**: **Baker (1954)** (mass-flux parameters corrected for density and surface tension), **Mandhane et al. (1974)** (plotted directly on $j_g$ vs. $j_l$ coordinates for horizontal pipes), and the mechanistic **Taitel-Dukler (1976)** model (which adjusts boundaries for pipe diameter, inclination, and high-pressure fluid properties).

![[wh-08-twophase-regimes.webp|560]]
*Fig. 8. Horizontal gas-liquid flow regime map in Mandhane-style superficial velocity coordinates ($j_g$ vs. $j_l$), locating the hazardous slug flow zone and plotting the Example 8 geothermal pipeline operating point near the slug-to-annular transition. Adapted from Mandhane et al. (1974) and Collier & Thome, Ch. 1, pp. 14-19.*

> [!tip] Quick fact
> Avoid operating long two-phase lines inside the **slug flow** region. When a $1000\ \text{kg}$ liquid slug hits a $90^\circ$ elbow at $12\ \text{m/s}$, the sudden momentum deflection generates tens of kilonewtons of cyclic thrust that fatigues hanger welds and floods downstream separators.

> [!example] Worked Example 8. Superficial velocities, slip void fraction, and liquid holdup (original problem, built on Section 8)
> A horizontal $300\ \text{mm}$ diameter geothermal gathering line carries $\dot{m} = 25.0\ \text{kg/s}$ of saturated steam-water mixture at $1.0\ \text{MPa}$ ($T_{\text{sat}} \approx 179.9\ ^\circ\text{C}$, $\rho_l = 887.0\ \text{kg/m}^3$, $\rho_g = 5.147\ \text{kg/m}^3$) with steam quality $x = 0.20$.
> **(a)** Find the superficial velocities $j_g$ and $j_l$, and identify the approximate flow regime from Figure 8.
> **(b)** Compute the void fraction $\alpha$ and mixture density $\rho_h$ assuming homogeneous flow ($S = 1$).
> **(c)** Recompute $\alpha$, liquid holdup $H_l$, actual velocities $u_g$ and $u_l$, and true in-situ mixture density $\rho_{tp}$ for a realistic slip ratio $S = 2.5$.
>
> **Basis:** Pipe area $A = \frac{\pi}{4}(0.30)^2 = 0.07069\ \text{m}^2$.
>
> **(a) Phase mass flows and superficial velocities:**
> $$\dot{m}_g = (0.20)(25.0) = 5.00\ \text{kg/s}, \qquad \dot{m}_l = (0.80)(25.0) = 20.00\ \text{kg/s}$$
> $$j_g = \frac{\dot{m}_g}{\rho_g A} = \frac{5.00\ \text{kg/s}}{(5.147\ \text{kg/m}^3)(0.07069\ \text{m}^2)} = 13.74\ \text{m/s}$$
> $$j_l = \frac{\dot{m}_l}{\rho_l A} = \frac{20.00\ \text{kg/s}}{(887.0\ \text{kg/m}^3)(0.07069\ \text{m}^2)} = 0.319\ \text{m/s}$$
> On Figure 8, $(j_g = 13.74\ \text{m/s},\ j_l = 0.319\ \text{m/s})$ sits right at the **slug-to-annular transition** boundary.
>
> **(b) Homogeneous assumption ($S = 1$):**
> $$\alpha_{\text{hom}} = \frac{1}{1 + \left(\dfrac{0.80}{0.20}\right)\left(\dfrac{5.147}{887.0}\right)(1.0)} = \frac{1}{1 + 0.02321} = 0.9773$$
> $$\rho_h = \left(\frac{x}{\rho_g} + \frac{1 - x}{\rho_l}\right)^{-1} = \left(\frac{0.20}{5.147} + \frac{0.80}{887.0}\right)^{-1} = (0.03886 + 0.000902)^{-1} = 25.15\ \text{kg/m}^3$$
>
> **(c) Separated flow with slip ($S = 2.5$):**
> $$\alpha = \frac{1}{1 + \left(\dfrac{0.80}{0.20}\right)\left(\dfrac{5.147}{887.0}\right)(2.5)} = \frac{1}{1 + 0.05803} = 0.9452$$
> $$H_l = 1 - \alpha = 0.0548$$
> $$u_g = \frac{j_g}{\alpha} = \frac{13.74}{0.9452} = 14.54\ \text{m/s}, \qquad u_l = \frac{j_l}{H_l} = \frac{0.319}{0.0548} = 5.82\ \text{m/s} \quad \left(\text{check: }\frac{14.54}{5.82} = 2.50\right)$$
> $$\rho_{tp} = \alpha \rho_g + H_l \rho_l = (0.9452)(5.147) + (0.0548)(887.0) = 4.86 + 48.61 = 53.5\ \text{kg/m}^3$$
>
> > [!success] Answer
> > (a) $j_g = 13.74\ \text{m/s}$, $j_l = 0.319\ \text{m/s}$ (slug-to-annular transition). (b) Homogeneous: $\alpha = 0.977$, $\rho_h = 25.2\ \text{kg/m}^3$. (c) With slip $S = 2.5$: $\alpha = 0.945$, $H_l = 0.0548$, $\rho_{tp} = 53.5\ \text{kg/m}^3$ (more than double the homogeneous density, even though steam still fills 94.5% of the pipe).

## 9. Two-phase pressure drop: homogeneous vs. Lockhart-Martinelli

Total pressure gradient in a gas-liquid pipe is the sum of three physical terms:

$$\left(-\frac{dp}{dz}\right)_{\text{total}} = \left(-\frac{dp}{dz}\right)_f + \left(-\frac{dp}{dz}\right)_g + \left(-\frac{dp}{dz}\right)_a$$

- **Frictional gradient** $(-dp/dz)_f$: wall shear plus interfacial shear between the faster gas and slower liquid.
- **Gravitational (hydrostatic) gradient** $(-dp/dz)_g = \rho_{tp} g \sin\theta$: zero in horizontal pipes; uses the slip-corrected in-situ density $\rho_{tp} = \alpha \rho_g + (1 - \alpha)\rho_l$ in inclined or vertical pipes.
- **Accelerational gradient** $(-dp/dz)_a$: nonzero when boiling, condensation, or strong flashing changes quality $x$ or gas density along the pipe; negligible in adiabatic constant-quality flow.

**Method 1: Homogeneous Equilibrium Model (HEM).** Treats the two-phase mixture as a pseudo-single-phase fluid with $S = 1$, density $\rho_h$, and mixture viscosity $\mu_h$ (commonly the McAdams harmonic form $\frac{1}{\mu_h} = \frac{x}{\mu_g} + \frac{1-x}{\mu_l}$). Standard Darcy-Weisbach from [[Pipe Flow, Losses and Networks]] then gives:

$$\left(-\frac{dp}{dz}\right)_{f,\text{HEM}} = f_h \frac{G^2}{2 D \rho_h}$$

where $f_h$ is evaluated at $Re_h = G D / \mu_h$. HEM is fast and works well for dispersed bubble flow and high-pressure bubbly mixtures ($p / p_{\text{crit}} > 0.5$), but it **underpredicts friction in separated, wavy, slug, and annular flows** because it ignores interfacial drag between the fast gas core and slow liquid film.

**Method 2: Separated Flow Model (Lockhart-Martinelli with Chisholm's equation).** Lockhart and Martinelli (1949) related the two-phase frictional gradient to the hypothetical single-phase pressure gradients $(dp/dz)_l$ and $(dp/dz)_g$ computed as if each phase flowed **alone** in the full pipe at its superficial velocity ($j_l$ and $j_g$):

> [!info] Lockhart-Martinelli parameter and Chisholm two-phase multiplier
> 1. Compute single-phase superficial Reynolds numbers $Re_l = \rho_l j_l D / \mu_l$ and $Re_g = \rho_g j_g D / \mu_g$, then find Darcy friction factors $f_l$, $f_g$ and single-phase gradients:
> $$\left(-\frac{dp}{dz}\right)_l = f_l \frac{\rho_l j_l^2}{2 D}, \qquad \left(-\frac{dp}{dz}\right)_g = f_g \frac{\rho_g j_g^2}{2 D}$$
> 2. Form the **Lockhart-Martinelli parameter** $X$:
> $$X = \sqrt{\frac{(dp/dz)_l}{(dp/dz)_g}}$$
> (For smooth-pipe turbulent-turbulent flow with Blasius friction $f \propto Re^{-0.2}$, this simplifies to $X_{tt} \approx \left(\frac{1-x}{x}\right)^{0.9}\left(\frac{\rho_g}{\rho_l}\right)^{0.5}\left(\frac{\mu_l}{\mu_g}\right)^{0.1}$.)
> 3. Evaluate **Chisholm's (1967) two-phase friction multiplier** $\phi_l^2$ (or $\phi_g^2$):
> $$\phi_l^2 = 1 + \frac{C}{X} + \frac{1}{X^2}, \qquad \phi_g^2 = 1 + C X + X^2$$
> $$\left(-\frac{dp}{dz}\right)_{f,\text{TP}} = \phi_l^2 \left(-\frac{dp}{dz}\right)_l = \phi_g^2 \left(-\frac{dp}{dz}\right)_g$$
>
> *(Lockhart & Martinelli, 1949, pp. 39-48; Chisholm, 1967, pp. 1767-1778; Collier & Thome, Ch. 2, pp. 42-48)*

The Chisholm interaction constant $C$ depends on whether each phase flows laminarly (viscous, $v$: $Re < 2000$) or turbulently ($t$: $Re \ge 2000$):

| Liquid regime | Gas regime | Code | Chisholm constant $C$ |
|---|---|---|---|
| Turbulent | Turbulent | $tt$ | **20** |
| Laminar (viscous) | Turbulent | $vt$ | **12** |
| Turbulent | Laminar (viscous) | $tv$ | **10** |
| Laminar (viscous) | Laminar (viscous) | $vv$ | **5** |

Notice the mathematical symmetry: $\phi_g^2 = X^2 \phi_l^2$, so multiplying $(dp/dz)_l$ by $\phi_l^2$ yields the exact same two-phase gradient as multiplying $(dp/dz)_g$ by $\phi_g^2$. The $C/X$ cross-term captures the extra interfacial shear that the homogeneous model misses. As a quick liquid-holdup estimate, Chisholm's correlation also yields $H_l \approx 1 / \phi_l = (1 + C/X + 1/X^2)^{-0.5}$.

![[wh-09-lockhart-martinelli.webp|560]]
*Fig. 9. Chisholm two-phase friction multipliers $\phi_l$ (all four regime pairs) and $\phi_g$ ($tt$ regime) plotted against the Lockhart-Martinelli parameter $X$, with Example 9 marked at $X = 0.315$. Computed directly from Chisholm (1967, pp. 1767-1778).*

> [!tip] Quick fact
> In two-phase flow, **both** $\phi_l^2 > 1$ and $\phi_g^2 > 1$ always: the two-phase frictional pressure drop is strictly greater than the pressure drop of either phase flowing alone in the pipe, and in turbulent-turbulent flow ($C = 20$) it can be several times higher than the sum $(dp/dz)_l + (dp/dz)_g$.

> [!example] Worked Example 9. HEM vs. Lockhart-Martinelli (Chisholm) two-phase pressure drop (original problem, built on Section 9)
> The horizontal geothermal steam-water line of Example 8 ($D = 300\ \text{mm}$, $L = 500\ \text{m}$, commercial steel $\varepsilon = 0.045\ \text{mm}$, $\dot{m} = 25.0\ \text{kg/s}$, $x = 0.20$, $p = 1.0\ \text{MPa}$) has saturated phase viscosities $\mu_l = 1.50\times10^{-4}\ \text{Pa}\cdot\text{s}$ and $\mu_g = 1.50\times10^{-5}\ \text{Pa}\cdot\text{s}$. Calculate the $500\ \text{m}$ frictional pressure drop using:
> **(a)** The Homogeneous Equilibrium Model (HEM) with McAdams mixture viscosity.
> **(b)** The Lockhart-Martinelli method with Chisholm's multiplier.
>
> **Basis:** From Example 8: $A = 0.07069\ \text{m}^2$, $\rho_l = 887.0\ \text{kg/m}^3$, $\rho_g = 5.147\ \text{kg/m}^3$, $\rho_h = 25.15\ \text{kg/m}^3$, $j_l = 0.319\ \text{m/s}$, $j_g = 13.74\ \text{m/s}$, $\varepsilon/D = 0.000150$. Darcy friction factors from Colebrook.
>
> **(a) Homogeneous Equilibrium Model (HEM):**
> $$G = \frac{\dot{m}}{A} = \frac{25.0\ \text{kg/s}}{0.07069\ \text{m}^2} = 353.68\ \text{kg/(m}^2\cdot\text{s)}$$
> $$\frac{1}{\mu_h} = \frac{0.20}{1.50\times10^{-5}} + \frac{0.80}{1.50\times10^{-4}} = 13{,}333 + 5{,}333 = 18{,}667\ (\text{Pa}\cdot\text{s})^{-1} \Rightarrow \mu_h = 5.357\times10^{-5}\ \text{Pa}\cdot\text{s}$$
> $$Re_h = \frac{G D}{\mu_h} = \frac{(353.68)(0.30)}{5.357\times10^{-5}} = 1.981\times10^6 \quad \Rightarrow \quad f_h = 0.01359$$
> $$\left(-\frac{dp}{dz}\right)_{f,\text{HEM}} = f_h\frac{G^2}{2 D \rho_h} = (0.01359)\frac{(353.68)^2}{2(0.30)(25.15)} = 112.65\ \text{Pa/m}$$
> $$\Delta p_{\text{HEM}} = (112.65\ \text{Pa/m})(500\ \text{m}) = 56.33\ \text{kPa}$$
>
> **(b) Lockhart-Martinelli + Chisholm method:**
> Superficial Reynolds numbers:
> $$Re_l = \frac{\rho_l j_l D}{\mu_l} = \frac{(887.0)(0.319)(0.30)}{1.50\times10^{-4}} = 5.659\times10^5 \quad (\text{turbulent})$$
> $$Re_g = \frac{\rho_g j_g D}{\mu_g} = \frac{(5.147)(13.74)(0.30)}{1.50\times10^{-5}} = 1.415\times10^6 \quad (\text{turbulent})$$
> Both phases are turbulent ($tt$ regime), so **$C = 20$**. Colebrook at $\varepsilon/D = 0.000150$ gives $f_l = 0.01478$ and $f_g = 0.01381$.
>
> Single-phase superficial pressure gradients:
> $$\left(-\frac{dp}{dz}\right)_l = (0.01478)\frac{(887.0)(0.319)^2}{2(0.30)} = 2.223\ \text{Pa/m}$$
> $$\left(-\frac{dp}{dz}\right)_g = (0.01381)\frac{(5.147)(13.74)^2}{2(0.30)} = 22.38\ \text{Pa/m}$$
>
> Lockhart-Martinelli parameter $X$ and Chisholm multiplier $\phi_l^2$:
> $$X = \sqrt{\frac{2.223}{22.38}} = 0.3152 \quad (\text{Blasius } X_{tt}\text{ check: }0.3339)$$
> $$\phi_l^2 = 1 + \frac{20}{0.3152} + \frac{1}{(0.3152)^2} = 1 + 63.45 + 10.07 = 74.53$$
> $$\left(-\frac{dp}{dz}\right)_{f,\text{TP}} = (74.53)(2.223\ \text{Pa/m}) = 165.64\ \text{Pa/m}$$
> *(Cross-check via gas multiplier: $\phi_g^2 = 1 + 20(0.3152) + 0.3152^2 = 7.403$; $7.403 \times 22.38 = 165.64\ \text{Pa/m}$.)*
> $$\Delta p_{\text{LM}} = (165.64\ \text{Pa/m})(500\ \text{m}) = 82.82\ \text{kPa}$$
>
> > [!success] Answer
> > (a) HEM predicts $\Delta p = 56.3\ \text{kPa}$. (b) Lockhart-Martinelli/Chisholm predicts $\Delta p = 82.8\ \text{kPa}$ ($1.47\times$ HEM). For sizing a real geothermal line near the slug-annular boundary, use the higher separated-flow result.

## 10. Self-checks

> [!question]- 1. A 600 m steel pipeline ($a = 1200\ \text{m/s}$) has a valve that closes in 0.8 s. If you lengthen the closure time to 1.0 s, how much does the peak Joukowsky surge drop?
> > [!success]- Answer
> > Zero. The critical closure time is $T_c = 2L/a = 2(600)/1200 = 1.0\ \text{s}$. Both $0.8\ \text{s}$ and $1.0\ \text{s}$ satisfy $t_c \le T_c$, so both generate the exact same full Joukowsky surge $\Delta p = \rho a V_0$. You must push $t_c$ strictly beyond $1.0\ \text{s}$ (and well beyond $1.0\ \text{s}$ for a gate valve) to lower the peak.

> [!question]- 2. Why does adding 0.1% free air bubbles to water in a steel pipe slash the acoustic wave speed $a$ by more than half, while 0.1% dissolved air has almost no effect?
> > [!success]- Answer
> > Dissolved air sits in molecular solution and barely alters the liquid's bulk modulus $K_w$. Free gas bubbles form compressible pockets in series with the liquid; because gas bulk modulus $K_g \approx p_{\text{abs}}$ is thousands of times lower than $K_w = 2.15\ \text{GPa}$, even $\alpha = 0.001$ dominates $1/K_{\text{eff}} = (1-\alpha)/K_w + \alpha/K_g$ and drops $a = \sqrt{K_{\text{eff}}/\rho}$ sharply.

> [!question]- 3. Why can a pump power failure burst a pipeline even though a pump trip starts with a *drop* in pressure?
> > [!success]- Answer
> > Two mechanisms cause burst pressures after a trip: (1) if the downsurge drops pressure to vapor pressure at a high crest or pump discharge, a vapor cavity opens (column separation) and its later collapse creates a violent secondary water hammer spike; (2) if the check valve slams shut *after* reverse flow has already accelerated back toward the pump; arresting that reverse flow triggers a full Joukowsky surge.

> [!question]- 4. A slurry operator sees high discharge pressure on a sand-water tailings line and decides to slow the pump down to save power. Why can that backfire?
> > [!success]- Answer
> > If slowing the pump drops velocity below the critical deposition velocity $V_D$, sand settles into a stationary bed on the pipe invert. That shrinks the open flow area, pushes the operating point up the left branch of the U-shaped $i_m$–$V_m$ curve, increases head loss, and risks plugging the pipeline completely.

> [!question]- 5. Why is the Durand slurry gradient $i_m$ multiplied by $\rho_w g$ rather than $\rho_m g$ to get horizontal pressure drop $\Delta p$?
> > [!success]- Answer
> > By definition in Durand's correlation, $i_m$ is expressed in meters of clear carrier water per meter of pipe ($\text{m}_w/\text{m}$), referenced directly to $i_l$. Therefore $\Delta p = \rho_w g i_m L$. Using $\rho_m$ double-counts the solids density effect.

> [!question]- 6. In Example 8, steam has a mass quality of only 20% ($x = 0.20$), yet it occupies 94.5% of the pipe cross-sectional area ($\alpha = 0.945$). Why?
> > [!success]- Answer
> > At $1.0\ \text{MPa}$, water is $172$ times denser than steam ($\rho_l / \rho_g = 887 / 5.15 = 172$). Even at $20\%$ mass fraction, steam carries $43$ times more volumetric flow than water, so it fills nearly the entire cross-section even after slip ($S = 2.5$) slows the liquid down.

> [!question]- 7. Why does the Homogeneous Equilibrium Model (HEM) underpredict pressure drop compared to Lockhart-Martinelli in horizontal annular or slug flow?
> > [!success]- Answer
> > HEM assumes both phases travel at the same velocity ($S = 1$) with no interfacial shear. In separated flows, the faster gas drags across the wavy liquid interface and generates extra energy dissipation, which Chisholm's $C/X$ cross-term ($C = 20$ for $tt$) captures.

## Board-Exam Solving Guide (Under 3 Minutes)

**Pattern 1. Acoustic wave speed and entrained-air check**

- **Spot it:** "wave speed", "celerity", "bulk modulus $K$", "$D/e$", "anchored throughout", "free air void fraction".
- **3-Minute Steps:**
  1. Pick $c_1$: $1 - \nu^2$ (anchored throughout), $1 - \nu/2$ (upstream only), $1.0$ (expansion joints).
  2. If free air $\alpha$ is given, compute $K_{\text{eff}} = [(1-\alpha)/K_l + \alpha/p_{\text{abs}}]^{-1}$ first.
  3. Compute $a = \sqrt{(K/\rho) / [1 + (K/E)(D/e)c_1]}$ (match units on $K, E$ and $D, e$).
- **Traps & conventions:** mixing GPa and Pa inside $K/E$; forgetting to convert $p_{\text{gauge}}$ to $p_{\text{abs}}$ for $K_g$; using thin-wall $c_1$ blindly when $D/e < 10$.
- **Sanity check:** $a$ must stay below $a_0 = \sqrt{K/\rho} \approx 1466\ \text{m/s}$ for water; steel sits near $1000\text{ to }1250\ \text{m/s}$, PVC near $300\text{ to }450\ \text{m/s}$.

**Pattern 2. Joukowsky surge, critical closure time, and slow closure**

- **Spot it:** "water hammer", "valve closes in $t_c$ seconds", "rapid vs. slow closure", "maximum pressure", "ASME B31.4 limit".
- **3-Minute Steps:**
  1. Compute $T_c = 2L/a$.
  2. Compare $t_c$ vs. $T_c$: if $t_c \le T_c$, use Joukowsky $\Delta p = \rho a V_0$ ($\Delta H = a V_0 / g$).
  3. If $t_c > T_c$, use Michaud $\Delta H = 2LV_0 / (g t_c)$ (or Allievi $\rho^*, \theta$ when $H_0$ is given for linear gate closure).
  4. Add steady pressure: $p_{\max} = p_0 + \Delta p$ and check against $1.10 \times \text{MOP}$ (B31.4).
- **Traps & conventions:** forgetting to add $p_0$ when asked for *maximum* pressure (vs. *pressure rise*); using $L/a$ instead of $2L/a$ for critical time.
- **Sanity check:** rapid water surge in steel is roughly $1.0\text{ to }1.2\ \text{MPa}$ per $1\ \text{m/s}$ of stopped velocity.

**Pattern 3. Surge tank and air vessel sizing**

- **Spot it:** "surge tank", "maximum upsurge $Z_{\max}$", "Thoma area", "air vessel", "bladder tank", "$p V^{1.2} = \text{const}$".
- **3-Minute Steps:**
  1. Surge tank: $Z_{\max} = V_0\sqrt{LA_p/(gA_s)}$; $T = 2\pi\sqrt{LA_s/(gA_p)}$.
  2. Thoma stability: $\alpha = h_f / V_0^2$, $A_{\text{Th}} = LA_p / (2 g \alpha H_{\text{net}})$; require $A_s > 1.5 A_{\text{Th}}$.
  3. Air vessel: convert all pressures to **absolute**, then $V_{g,\max} = V_{g0}(p_0 / p_{\min})^{1/n}$ with $n = 1.2$.
- **Traps & conventions:** using gauge pressure in $p_0 / p_{\min}$; using gross head $H_0$ instead of net head $H_0 - h_f$ in Thoma's denominator (difference is small when $h_f \ll H_0$, but net head is conservative).
- **Sanity check:** surge tank period $T$ is minutes (hundreds of seconds), never milliseconds; air-vessel $V_{g,\max}$ must be larger than $V_{g0}$ during a downsurge.

**Pattern 4. Slurry deposition velocity and Durand head loss**

- **Spot it:** "slurry", "sand/tailings", "$C_w$ or $C_v$", "critical deposition velocity", "Durand", "$F_L$", "hydraulic gradient $i_m$".
- **3-Minute Steps:**
  1. Convert $C_w \to C_v = (C_w/S_s)/[C_w/S_s + (1-C_w)/S_l]$ if mass fraction is given.
  2. Compute $F_L = 1.3 C_v^{0.125}[1 - \exp(-6.9 d_{50})]$ ($d_{50}$ in mm) and $V_D = F_L\sqrt{2 g D (S_s - 1)}$.
  3. Find clear-water $i_l = f_l V_m^2 / (2 g D)$ via Colebrook.
  4. Compute $\Psi = V_m^2\sqrt{C_D} / [g D (S_s - 1)]$, $\Phi = 81 \Psi^{-1.5}$, and $i_m = i_l(1 + \Phi C_v)$.
  5. Pressure drop $\Delta p = \rho_w g i_m L$ (water density!) and $P_{\text{hyd}} = Q \Delta p$.
- **Traps & conventions:** plugging $d_{50}$ in meters instead of mm into $\exp(-6.9 d_{50})$; using $\rho_m$ instead of $\rho_w$ with $i_m$; operating below $V_D$.
- **Sanity check:** $C_v$ is always smaller than $C_w$ when $S_s > S_l$; typical sand $V_D$ in a 200 to 300 mm pipe is $2.5\text{ to }3.5\ \text{m/s}$; $i_m$ is typically $1.5\times$ to $4\times$ clear water $i_l$.

**Pattern 5. Lockhart-Martinelli two-phase pressure drop**

- **Spot it:** "steam-water", "gas-liquid", "quality $x$", "superficial velocity", "void fraction", "Lockhart-Martinelli", "Chisholm".
- **3-Minute Steps:**
  1. Split $\dot{m}_g = x\dot{m}$, $\dot{m}_l = (1-x)\dot{m}$; find $j_g = \dot{m}_g/(\rho_g A)$ and $j_l = \dot{m}_l/(\rho_l A)$.
  2. Compute $Re_l$, $Re_g$ using superficial velocities; pick Chisholm $C$ ($20\ tt$, $12\ vt$, $10\ tv$, $5\ vv$).
  3. Find single-phase gradients $(dp/dz)_l$ and $(dp/dz)_g$ with Darcy $f_l$, $f_g$.
  4. $X = \sqrt{(dp/dz)_l / (dp/dz)_g}$; $\phi_l^2 = 1 + C/X + 1/X^2$; $(dp/dz)_{\text{TP}} = \phi_l^2(dp/dz)_l$.
- **Traps & conventions:** using actual phase velocities $u_g, u_l$ instead of superficial velocities $j_g, j_l$ in $Re_l, Re_g$; confusing $\phi_l$ with $\phi_l^2$ (Chisholm gives $\phi_l^2$ directly!).
- **Sanity check:** $(dp/dz)_{\text{TP}}$ must be strictly larger than both $(dp/dz)_l$ and $(dp/dz)_g$, and usually $1.2\times$ to $2.0\times$ the HEM estimate in separated flow.

## Appendix A. Formula sheet

**Water hammer and wave speed**

- Rigid-column surge: $\Delta p_{\text{inert}} = -\rho L \dfrac{dV}{dt}$, $\quad \Delta H_{\text{inert}} = -\dfrac{L}{g}\dfrac{dV}{dt}$ (valid when $t_c \gg 2L/a$).
- Acoustic wave speed: $a = \sqrt{\dfrac{K/\rho}{1 + (K/E)(D/e)c_1}}$, with $c_1 = 1 - \nu^2$ (anchored throughout), $1 - \nu/2$ (upstream only), $1.0$ (expansion joints).
- Entrained free air bulk modulus: $\dfrac{1}{K_{\text{eff}}} = \dfrac{1 - \alpha}{K_l} + \dfrac{\alpha}{n p_{\text{abs}}}$ ($n = 1.0$ isothermal, $1.4$ adiabatic).
- Critical closure time: $T_c = \dfrac{2L}{a}$.
- Joukowsky (rapid closure, $t_c \le T_c$): $\Delta p = \rho a \Delta V$, $\quad \Delta H = \dfrac{a \Delta V}{g}$.
- Slow closure ($t_c > T_c$): Michaud $\Delta H = \dfrac{2 L V_0}{g t_c}$; Allievi $\rho^* = \dfrac{a V_0}{2 g H_0}$, $\theta = \dfrac{a t_c}{2L}$, $N = (\rho^*/\theta)^2$, $\dfrac{\Delta H}{H_0} = \dfrac{N}{2} + \sqrt{(N/2)^2 + N}$.

**MOC and surge protection**

- MOC constants ($\Delta t = \Delta x / a$): $B = \dfrac{a}{g A}$, $\quad R = \dfrac{f \Delta x}{2 g D A^2}$.
- Compatibility: $C_P = H_A + B Q_A - R Q_A|Q_A|$, $\quad C_M = H_B - B Q_B + R Q_B|Q_B|$; interior node $H_P = \dfrac{C_P + C_M}{2}$, $Q_P = \dfrac{C_P - C_M}{2B}$.
- Column separation onset: $H_{\min}(x) \le z(x) + \dfrac{p_v - p_{\text{atm}}}{\rho g}$.
- Open surge tank: $Z_{\max} = V_0\sqrt{\dfrac{L A_p}{g A_s}}$, $\quad T = 2\pi\sqrt{\dfrac{L A_s}{g A_p}}$, $\quad A_{\text{Th}} = \dfrac{L A_p}{2 g \alpha H_{\text{net}}}$ ($\alpha = h_f / V_0^2$).
- Air vessel: $p_0 V_{g0}^n = p_{\min} V_{g,\max}^n$ ($n = 1.2$, absolute pressures).

**Slurry pipe flow**

- Concentration and density: $C_v = \dfrac{C_w / S_s}{C_w / S_s + (1 - C_w)/S_l}$, $\quad S_m = S_l + C_v(S_s - S_l)$, $\quad \rho_m = S_m \rho_w$.
- Terminal settling velocity: $v_t = \sqrt{\dfrac{4 g d_p (S_s - S_l)}{3 C_D S_l}}$; Schiller-Naumann $C_D = \dfrac{24}{Re_p}(1 + 0.15 Re_p^{0.687})$ ($Re_p < 1000$).
- Bingham plastic: $\tau = \tau_y + \eta_p \dot{\gamma}$.
- Durand deposition velocity: $V_D = F_L\sqrt{2 g D (S_s - 1)}$, with Schiller-Herbich $F_L = 1.3 C_v^{0.125}[1 - \exp(-6.9 d_{50})]$ ($d_{50}$ in mm).
- Durand head loss ($K = 81$): $\Psi = \dfrac{V_m^2\sqrt{C_D}}{g D (S_s - 1)}$, $\quad \Phi = 81\Psi^{-1.5}$, $\quad i_m = i_l(1 + \Phi C_v)$, $\quad \Delta p = \rho_w g i_m L$.
- Inclined slurry line: $i_{m,\theta} = i_l + (i_m - i_l)_{\text{horiz}}\cos\theta + C_v(S_s - 1)\sin\theta$.

**Gas-liquid two-phase flow**

- Superficial velocities and slip: $j_g = \dfrac{G x}{\rho_g}$, $\quad j_l = \dfrac{G(1-x)}{\rho_l}$, $\quad u_g = \dfrac{j_g}{\alpha}$, $\quad u_l = \dfrac{j_l}{1-\alpha}$, $\quad S = \dfrac{u_g}{u_l}$.
- Void fraction: $\alpha = \dfrac{1}{1 + \left(\dfrac{1-x}{x}\right)\left(\dfrac{\rho_g}{\rho_l}\right)S}$, $\quad H_l = 1 - \alpha$, $\quad \rho_{tp} = \alpha \rho_g + H_l \rho_l$.
- HEM: $\dfrac{1}{\rho_h} = \dfrac{x}{\rho_g} + \dfrac{1-x}{\rho_l}$, $\quad \dfrac{1}{\mu_h} = \dfrac{x}{\mu_g} + \dfrac{1-x}{\mu_l}$, $\quad \left(-\dfrac{dp}{dz}\right)_{f,\text{HEM}} = f_h\dfrac{G^2}{2 D \rho_h}$.
- Lockhart-Martinelli / Chisholm: $X = \sqrt{\dfrac{(dp/dz)_l}{(dp/dz)_g}}$, $\quad \phi_l^2 = 1 + \dfrac{C}{X} + \dfrac{1}{X^2}$, $\quad \phi_g^2 = 1 + C X + X^2$, $\quad \left(-\dfrac{dp}{dz}\right)_{f,\text{TP}} = \phi_l^2\left(-\dfrac{dp}{dz}\right)_l$ ($C = 20\ tt,\ 12\ vt,\ 10\ tv,\ 5\ vv$).

## Appendix B. Board traps

1. **Critical closure time is $2L/a$, not $L/a$.** The wave must travel to the reservoir *and* return to the valve before relieving pressure.
2. **Pressure rise $\Delta p$ vs. maximum pressure $p_{\max}$.** Joukowsky gives the *increment* $\Delta p$; always add steady $p_0$ before checking pipe ratings or ASME B31.4 limits.
3. **Nominal vs. effective valve closure time.** Linear gate and butterfly strokes shut off most flow in the last 20% of travel; treating nominal stroke time as linear velocity decay underestimates surge severely.
4. **Gauge vs. absolute pressure in air vessels and entrained air.** Both $K_g = n p_{\text{abs}}$ and $p_0 V_{g0}^{1.2} = p_{\min} V_{g,\max}^{1.2}$ break completely if gauge pressure is entered.
5. **High-point cavitation ignored during pump trips.** Checking only the pump discharge pressure misses column separation at elevated hills along the pipeline route.
6. **ASME B31.4 (110% MOP) vs. ASME B31.3 (133% occasional).** Cross-country liquid/slurry pipelines follow B31.4 (110% cap); plant process piping follows B31.3 (time-limited 133% cap). Do not swap code limits.
7. **Slurry $C_w$ vs. $C_v$.** A 35% mass sand slurry is only 16.9% by volume. Plugging $C_w$ into $S_m = 1 + C_v(S_s - 1)$ or Durand's $i_m = i_l(1 + \Phi C_v)$ grossly overestimates density and head loss.
8. **Water density $\rho_w$ vs. slurry density $\rho_m$ with $i_m$.** Durand's $i_m$ is in meters of clear water per meter of pipe, so $\Delta p = \rho_w g i_m L$.
9. **Millimeters in Schiller-Herbich $F_L$.** The exponent $-6.9 d_{50}$ requires $d_{50}$ in millimeters; entering meters gives $F_L \approx 0$.
10. **Uncorrected Stokes' law for sand.** Above $d_p \approx 0.1\ \text{mm}$ in water, $Re_p > 1$ and Stokes' law overpredicts $v_t$ by a factor of two or more.
11. **Superficial vs. actual phase velocities in Lockhart-Martinelli.** Single-phase gradients $(dp/dz)_l$ and $(dp/dz)_g$ use superficial velocities $j_l$ and $j_g$, never actual velocities $u_l$ and $u_g$.
12. **Chisholm $\phi_l^2$ vs. $\phi_l$.** The algebraic equation $1 + C/X + 1/X^2$ gives $\phi_l^2$ directly; squaring it a second time inflates the pressure drop by an order of magnitude.

## Appendix C. Source index

**Authoritative engineering references**

| Reference | Chapters / Sections / Pages | Content | Section of this pack |
|---|---|---|---|
| Wylie, Streeter & Suo, *Fluid Transients in Systems* (1993) | Ch. 1 (pp. 1-14), Ch. 2 (pp. 18-32), Ch. 3 (pp. 42-55), Ch. 8 (pp. 166-178) | Rigid-column vs. elastic hammer, wave speed $a$ and $c_1$, entrained air, MOC, column separation | 1, 2, 3, 4 |
| Chaudhry, *Applied Hydraulic Transients*, 3rd ed. (2014) | Ch. 1 (pp. 3-18), Ch. 2 (pp. 42-68), Ch. 10 (pp. 365-378), Ch. 11 (pp. 401-428) | Wave reflection cycle, Allievi slow closure, cavitation, surge tank Thoma stability, air vessels | 1, 2, 3, 4, 5 |
| ASME B31.4 & ASME B31.3 | B31.4 Par. 402.2.4 / 404.1.2; B31.3 Par. 302.2.4 | Liquid/slurry pipeline 110% MOP surge ceiling; process piping 133% occasional allowance | 3 |
| Wilson et al., *Slurry Transport Using Centrifugal Pumps*, 3rd ed. (2006) | Ch. 1-3 (pp. 12-60), Ch. 5 (pp. 102-118) | Slurry concentration relations, flow regimes, settling velocity, deposition velocity $V_D$ | 6, 7 |
| Wasp et al., *Solid-Liquid Flow: Slurry Pipeline Transportation* (1977) | Ch. 2 (pp. 19-30), Ch. 4 (pp. 68-88) | Two-vehicle homogeneous/heterogeneous model, inclined slurry pipe gradient | 6, 7 |
| Durand & Condolios (1952); Schiller & Herbich (1991) | Durand & Condolios (1952); Schiller & Herbich (1991) | Critical deposition velocity $F_L$ fit and heterogeneous excess gradient $\Phi = 81 \Psi^{-1.5}$ | 7 |
| Collier & Thome, *Convective Boiling and Condensation*, 3rd ed. (1994) | Ch. 1 (pp. 4-22), Ch. 2 (pp. 34-54) | Two-phase definitions, slip ratio, flow regime maps (Mandhane/Baker), HEM vs. separated flow | 8, 9 |
| Lockhart & Martinelli (1949); Chisholm (1967) | *Chem. Eng. Prog.* 45(1), pp. 39-48; *IJHMT* 10(12), pp. 1767-1778 | Parameter $X$, two-phase multipliers $\phi_l^2$, $\phi_g^2$, and Chisholm $C$ constants | 9 |

**Figure inventory (all generated as `.webp` in `Images/`)**

| Figure | File | Section | Specification / Data basis |
|---|---|---|---|
| Fig. 1 | `wh-01-wave-cycle.webp` | 1 | Four-stage water hammer reflection cycle and piezometric head traces at valve ($x=L$) and midpoint ($x=L/2$) |
| Fig. 2 | `wh-02-wave-speed-air.webp` | 2 | Wave speed $a$ vs. $D/e$ for steel, ductile iron, PVC, HDPE, plus air-fraction wave speed drop ($\alpha = 0\text{ to }2\%$) |
| Fig. 3 | `wh-03-closure-pressure.webp` | 3 | Peak surge ratio vs. $t_c / (2L/a)$ and linear-stroke vs. two-stage valve closure flow-time curves |
| Fig. 4 | `wh-04-moc-grid-cavitation.webp` | 4 | MOC $x$–$t$ characteristic grid ($C^+$, $C^-$) and high-point pipeline column separation HGL profile |
| Fig. 5 | `wh-05-surge-devices.webp` | 5 | Pumping main surge protection layout (air vessel + air/vacuum valve) and Example 5 surge tank oscillation |
| Fig. 6 | `wh-06-slurry-regimes.webp` | 6 | Slurry gradient $i_m$ vs. $V_m$ compared to clear water $i_l$, showing $V_D$ and safe operating window |
| Fig. 7 | `wh-07-durand-fl.webp` | 7 | Durand factor $F_L$ vs. $d_{50}$ (mm) for $C_v = 5\%, 10\%, 20\%, 30\%$ from Schiller-Herbich equation |
| Fig. 8 | `wh-08-twophase-regimes.webp` | 8 | Horizontal gas-liquid flow regime map ($j_g$ vs. $j_l$, Mandhane-style) with Example 8 plotted |
| Fig. 9 | `wh-09-lockhart-martinelli.webp` | 9 | Chisholm two-phase multipliers $\phi_l$ ($tt, vt, tv, vv$) and $\phi_g$ ($tt$) vs. $X$ with Example 9 plotted |
