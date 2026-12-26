---
type: drill-set
generated: drill_to_md
drill: fmech-fluid-properties-and-fundamentals
area: Power and Industrial Plant Engineering (PIPE)
subject: Fluid Mechanics
semester: 3rd Year - 1st Semester
topic: "Fluid Properties and Fundamentals"
companion: "[[Fluid Properties and Fundamentals - Reviewer]]"
tags:
  - drill
---
# Fluid Properties and Fundamentals - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Fluid Properties and Fundamentals - Reviewer]].

## Formulas from memory

> [!question]- FPF1. Density $\rho$, specific weight $\gamma$, specific volume $v$, and specific gravity $\text{SG}$
> $$\rho = \frac{m}{V}, \quad \gamma = \frac{W}{V} = \rho g, \quad v = \frac{1}{\rho}, \quad \text{SG} = \frac{\rho}{\rho_w} = \frac{\gamma}{\gamma_w}$$ with standard board water $\rho_w = 1000\text{ kg/m}^3$ and $\gamma_w = 9.81\text{ kN/m}^3$.

> [!question]- FPF2. API gravity to specific gravity conversion and petroleum temperature correction (in $^\circ\text{C}$)
> $$\text{SG}_{15.6} = \frac{141.5}{131.5 + {}^\circ\text{API}}, \qquad \text{SG}_t = \text{SG}_{15.6}\,[1 - 0.00072(t - 15.6)]$$ with $t$ in $^\circ\text{C}$ (English form uses $1 - 0.0004(t - 60)$ for $t$ in $^\circ\text{F}$).

> [!question]- FPF3. Baume gravity formulas for liquids lighter than water and heavier than water
> Lighter than water: $$^\circ\text{B\'e} = \frac{140}{\text{SG}} - 130$$ Heavier than water: $$^\circ\text{B\'e} = 145 - \frac{145}{\text{SG}}$$

> [!question]- FPF4. Ideal-gas density and specific weight
> $$\rho = \frac{p}{RT}, \qquad \gamma = \rho g$$ with absolute pressure $p$ (Pa or kPa), absolute temperature $T$ (K), and gas constant $R$ ($0.287\text{ kJ/(kg}\cdot\text{K)}$ or $287\text{ J/(kg}\cdot\text{K)}$ for air).

> [!question]- FPF5. Bulk modulus of elasticity $E_v$, compressibility $\beta$, finite liquid volume change, and ideal-gas $E_v$
> $$E_v = -V\frac{dp}{dV} = \rho\frac{dp}{d\rho}, \quad \beta = \frac{1}{E_v}, \quad \frac{\Delta V}{V} \approx -\frac{\Delta p}{E_v}$$ For an ideal gas (absolute $p$): $E_v = p$ (isothermal) and $E_v = kp$ (isentropic).

> [!question]- FPF6. Speed of sound $c$ in a liquid (SI and English) and in an ideal gas, plus Mach number $\text{Ma}$
> $$c = \sqrt{\frac{E_v}{\rho}} \text{ (liquid SI)}, \quad c = \sqrt{\frac{E_v g_c}{\rho}} \text{ (liquid English)}, \quad c = \sqrt{kRT} \text{ (ideal gas)}, \quad \text{Ma} = \frac{V}{c}$$

> [!question]- FPF7. Newton's law of viscosity, linear-profile shear force, kinematic viscosity $\nu$, and CGS conversions
> $$\tau = \mu\frac{du}{dy}, \quad F = \mu A\frac{U}{h}, \quad \nu = \frac{\mu}{\rho}$$ Conversions: $1\text{ Pa}\cdot\text{s} = 10\text{ P} = 1000\text{ cP}$, $1\text{ m}^2/\text{s} = 10^4\text{ St} = 10^6\text{ cSt}$, and $1\text{ lbf}\cdot\text{s/ft}^2 = 47.88\text{ Pa}\cdot\text{s}$.

> [!question]- FPF8. Shear stress, torque, and power loss in a concentric journal bearing (radius $R$, length $L$, radial clearance $c$, speed $\omega$)
> $$\tau = \frac{\mu \omega R}{c}, \qquad T = \tau(2\pi R L)R = \frac{2\pi \mu \omega R^3 L}{c}, \qquad P = T\omega$$ where $\omega = 2\pi N/60$ in rad/s.

> [!question]- FPF9. Power-law and Bingham plastic non-Newtonian shear stress and apparent viscosity $\mu_a$
> Power law: $$\tau = K\left(\frac{du}{dy}\right)^n, \quad \mu_a = K\left(\frac{du}{dy}\right)^{n-1}$$ Bingham plastic: $$\tau = \tau_y + \mu_p\frac{du}{dy}, \quad \mu_a = \frac{\tau}{du/dy}$$

> [!question]- FPF10. Excess internal pressure $\Delta p$ due to surface tension $\sigma$ in a droplet, a soap bubble, and a cylindrical jet (diameter $d$)
> Droplet (1 surface): $$\Delta p = \frac{4\sigma}{d}$$ Soap bubble (2 surfaces): $$\Delta p = \frac{8\sigma}{d}$$ Cylindrical jet (1 surface): $$\Delta p = \frac{2\sigma}{d}$$

> [!question]- FPF11. Capillary rise or depression $h$ in a circular tube of diameter $d$ and between parallel plates spaced $t$ apart
> Circular tube: $$h = \frac{4\sigma\cos\theta}{\gamma d}$$ Parallel plates: $$h = \frac{2\sigma\cos\theta}{\gamma t}$$ with $\sigma$ in N/m, $\gamma$ in $\text{N/m}^3$, and $d, t$ in m.

> [!question]- FPF12. Theoretical maximum suction lift $h_{\max}$ and cavitation number $\text{Ca}$
> $$h_{\max} = \frac{p_{\text{atm}} - p_v}{\gamma}, \qquad \text{Ca} = \frac{p - p_v}{\frac{1}{2}\rho V^2}$$ using absolute pressures $p_{\text{atm}}, p, p_v$ and liquid specific weight $\gamma$ at the operating temperature.


## Problems with fresh numbers

### FPP1

A diesel engine burns fuel oil rated at 29 $^\circ\text{API}$ at a steady mass rate of 0.25 kg/s. The fuel in the day tank is kept at 55 $^\circ\text{C}$. Take standard water density as $1000\text{ kg/m}^3$.

> [!question]- Part 1. Find the specific gravity of the fuel oil at $15.6^\circ\text{C}$ and at 55 $^\circ\text{C}$.
> **Hint**
>
> $\text{SG}_{15.6} = 141.5/(131.5 + {}^\circ\text{API})$ and $\text{SG}_t = \text{SG}_{15.6}[1 - 0.00072(t - 15.6)]$.
>
> **Work**
>
> $\text{SG}_{15.6} = 141.5/(131.5 + 29) = 0.8816$; $\text{SG}_{t} = 0.8816[1 - 0.00072(55 - 15.6)] = 0.8566$.
>
> **Answer:** $SG at 15.6 C = 0.8816$; $SG at t = 0.8566$

> [!question]- Part 2. Find the day-tank volume needed for one 24-hour day in $\text{m}^3$.
> **Hint**
>
> Compute daily mass $m = \dot{m}(86{,}400\text{ s})$ and divide by $\rho_t = 1000\,\text{SG}_t$.
>
> **Work**
>
> $m = (0.25)(86{,}400) = 21,600\text{ kg}$; $V = 21,600/856.6 = 25.22\text{ m}^3$.
>
> **Answer:** $V_day = 25.22$ m^3

### FPP2

A volume of 4.25 $\text{m}^3$ of water (initial density $\rho_1 = 1,000.0\text{ kg/m}^3$, bulk modulus $E_v = 2.18\text{ GPa}$) is pressurized from 100 kPa to 14 MPa.

> [!question]- Part 1. Find the volume change $\Delta V$ in $\text{m}^3$ (include the negative sign for compression).
> **Hint**
>
> $\Delta V = -V_1\,\Delta p / E_v$ with $\Delta p$ and $E_v$ in the same pressure units.
>
> **Work**
>
> $\Delta p = 14 - 100/1000 = 13.900\text{ MPa}$; $\Delta V = -(4.25)(13.900)/(2.18\times 1000) = -0.02710\text{ m}^3$.
>
> **Answer:** $Delta V = -0.02710$ m^3

> [!question]- Part 2. Find the final density $\rho_2$ in $\text{kg/m}^3$.
> **Hint**
>
> Mass is constant: $\rho_2 = \rho_1 / (1 + \Delta V / V_1)$.
>
> **Work**
>
> $\rho_2 = 1,000.0 / (1 + (-0.02710)/4.25) = 1,006.4\text{ kg/m}^3$.
>
> **Answer:** $rho_2 = 1,006.4$ kg/m^3

### FPP3

Air ($k = 1.4$, $R = 287\text{ J/(kg}\cdot\text{K)}$) at 10 $^\circ\text{C}$ flows past a body at a speed of 280 m/s.

> [!question]- Part 1. Find the local speed of sound $c$ in m/s.
> **Hint**
>
> Convert temperature to kelvin first, then use $c = \sqrt{kRT}$.
>
> **Work**
>
> $T = 10 + 273.15 = 283.15\text{ K}$; $c = \sqrt{1.4(287)(283.15)} = 337.3\text{ m/s}$.
>
> **Answer:** $c = 337.3$ m/s

> [!question]- Part 2. Find the Mach number $\text{Ma}$ of the flow.
> **Hint**
>
> $\text{Ma} = V / c$.
>
> **Work**
>
> $\text{Ma} = 280 / 337.3 = 0.830$.
>
> **Answer:** $Ma = 0.8301$

### FPP4

A lubricating oil has a specific gravity of 0.82 and a dynamic viscosity of 4.2 poise (P).

> [!question]- Part 1. Find the dynamic viscosity $\mu$ in $\text{Pa}\cdot\text{s}$.
> **Hint**
>
> $1\text{ Pa}\cdot\text{s} = 10\text{ P}$, so multiply poise by $0.1$.
>
> **Work**
>
> $\mu = 4.2 \times 0.1 = 0.42\text{ Pa}\cdot\text{s}$.
>
> **Answer:** $mu = 0.4200$ Pa*s

> [!question]- Part 2. Find the kinematic viscosity $\nu$ in centistokes (cSt).
> **Hint**
>
> $\nu = \mu / \rho$ in $\text{m}^2/\text{s}$, and $1\text{ m}^2/\text{s} = 10^6\text{ cSt}$.
>
> **Work**
>
> $\rho = 0.82 \times 1000 = 820\text{ kg/m}^3$; $\nu = (0.42/820) \times 10^6 = 512.2\text{ cSt}$.
>
> **Answer:** $nu = 512.2$ cSt

### FPP5

A 8 kg block with a square base 0.21 m on a side slides down an incline at 30$^\circ$ to the horizontal on a thin oil film of viscosity $\mu = 0.8\text{ Pa}\cdot\text{s}$ and thickness 0.4 mm. Assume a linear velocity profile and $g = 9.81\text{ m/s}^2$.

> [!question]- Part 1. Find the shear stress $\tau$ in the oil film at steady speed, in Pa.
> **Hint**
>
> At constant speed, $W\sin\theta = \tau A$ with $A = s^2$.
>
> **Work**
>
> $W\sin\theta = (8)(9.81)\sin(30^\circ) = 39.24\text{ N}$; $A = (0.21)^2 = 0.0441\text{ m}^2$; $\tau = 39.24/0.0441 = 889.8\text{ Pa}$.
>
> **Answer:** $tau = 889.8$ Pa

> [!question]- Part 2. Find the terminal (steady) sliding speed $V$ of the block in m/s.
> **Hint**
>
> $V = \tau h / \mu$ with $h$ in metres.
>
> **Work**
>
> $V = (889.8)(0.4\times 10^{-3}) / 0.8 = 0.44\text{ m/s}$.
>
> **Answer:** $V = 0.4449$ m/s

### FPP6

A 90 mm diameter shaft rotates at 1200 rpm inside a concentric journal bearing 80 mm long. The radial clearance is 0.25 mm and the lubricating oil has $\mu = 0.03\text{ Pa}\cdot\text{s}$. Assume a linear velocity profile in the film.

> [!question]- Part 1. Find the viscous resisting torque $T$ in $\text{N}\cdot\text{m}$.
> **Hint**
>
> $\omega = 2\pi N/60$, $\tau = \mu\omega R/c$, $A = 2\pi R L$, and $T = \tau A R$.
>
> **Work**
>
> $\omega = 125.66\text{ rad/s}$, $V = 5.655\text{ m/s}$, $\tau = 678.6\text{ Pa}$, $A = 0.02262\text{ m}^2$, $T = (678.6)(0.02262)(0.045) = 0.691\text{ N}\cdot\text{m}$.
>
> **Answer:** $T = 0.6907$ N*m

> [!question]- Part 2. Find the power lost to fluid friction $P$ in W.
> **Hint**
>
> $P = T\omega$.
>
> **Work**
>
> $P = (0.691)(125.66) = 86.8\text{ W}$.
>
> **Answer:** $P = 86.80$ W

### FPP7

Take water at $20^\circ\text{C}$ with surface tension $\sigma = 0.0728\text{ N/m}$, specific weight $\gamma = 9.790\text{ kN/m}^3$, and contact angle $\theta = 0^\circ$ on clean glass.

> [!question]- Part 1. Find the excess internal pressure $\Delta p$ inside a spherical water droplet of diameter 1.4 mm, in Pa.
> **Hint**
>
> A droplet has 1 surface: $\Delta p = 4\sigma / d$.
>
> **Work**
>
> $\Delta p = 4(0.0728)/(1.4\times 10^{-3}) = 208.0\text{ Pa}$.
>
> **Answer:** $Delta p = 208.0$ Pa

> [!question]- Part 2. Find the capillary rise $h$ of water in a clean glass tube of diameter 3.50 mm, in mm.
> **Hint**
>
> $h = 4\sigma\cos\theta / (\gamma d)$ with $\gamma$ in $\text{N/m}^3$ and $d$ in m.
>
> **Work**
>
> $h = 4(0.0728)(1) / (9790 \times 3.50\times 10^{-3}) \times 1000 = 8.5\text{ mm}$.
>
> **Answer:** $h = 8.498$ mm

### FPP8

Water ($\rho = 998\text{ kg/m}^3$, vapor pressure $p_v = 31.510\text{ kPa}$ abs) is handled at an atmospheric pressure of 84.560 kPa abs. In a test section of the piping, the undisturbed water flows at 22 m/s where the local absolute pressure is 110 kPa. Take $g = 9.81\text{ m/s}^2$.

> [!question]- Part 1. Find the theoretical maximum suction lift $h_{\max}$ in m.
> **Hint**
>
> $h_{\max} = (p_{\text{atm}} - p_v)/\gamma$ with $\gamma = \rho g / 1000$ in $\text{kN/m}^3$.
>
> **Work**
>
> $\gamma = (998)(9.81)/1000 = 9.790\text{ kN/m}^3$; $h_{\max} = (84.560 - 31.510)/9.790 = 5.42\text{ m}$.
>
> **Answer:** $h_max = 5.419$ m

> [!question]- Part 2. Find the cavitation number $\text{Ca}$ in the test section.
> **Hint**
>
> $\text{Ca} = (p - p_v)/(\frac{1}{2}\rho V^2)$ with pressures in Pa.
>
> **Work**
>
> $\text{Ca} = (110 - 31.510)\times 1000 / (0.5 \times 998 \times 22^2) = 0.325$.
>
> **Answer:** $Ca = 0.3250$


## Terms

> [!question]- FPT1. Fluid
> A substance that deforms continuously under an applied shear stress, however small. At rest, a fluid cannot sustain a shear stress.

> [!question]- FPT2. Continuum hypothesis and Knudsen number ($Kn$)
> Treating a fluid as continuous matter without molecular gaps so density and velocity are smooth functions of position. It holds when the Knudsen number $Kn = \lambda/L < 0.01$ (mean free path $\lambda$ divided by characteristic length $L$).

> [!question]- FPT3. Ideal (perfect) fluid
> An idealized fluid with zero viscosity (no internal friction) and zero compressibility. No real fluid is ideal, but the model is used where viscous effects are small.

> [!question]- FPT4. No-slip condition
> The physical boundary condition that a real fluid layer in direct contact with a solid surface sticks to it and has zero velocity relative to that surface.

> [!question]- FPT5. Hydrometer, Jolly balance, and tensiometer
> A hydrometer reads liquid SG where the free surface cuts its stem; a Jolly balance measures the SG of a solid by weighing it in air and in water; a tensiometer measures surface tension by the force needed to detach a ring.

> [!question]- FPT6. Viscosity index (VI) and Saybolt Universal Seconds (SSU)
> VI is an empirical rating of how little an oil's viscosity changes with temperature (higher VI means less change). SSU is the time in seconds for 60 mL of oil to flow through a standard orifice.

> [!question]- FPT7. Apparent viscosity ($\mu_a$)
> The ratio $\tau/(du/dy)$ at a given shear rate. It is constant for a Newtonian fluid and varies with shear rate for a non-Newtonian fluid.

> [!question]- FPT8. Bingham plastic, pseudoplastic, dilatant, thixotropic, and rheopectic fluids
> Bingham plastic needs a yield stress $\tau_y$ before flowing (toothpaste, drilling mud); pseudoplastic thins with shear rate ($n < 1$, paint, ketchup); dilatant thickens with shear rate ($n > 1$, cornstarch-water); thixotropic thins with time under steady shear; rheopectic thickens with time.

> [!question]- FPT9. Cohesion, adhesion, surfactant, and contact angle ($\theta$)
> Cohesion is attraction between like liquid molecules; adhesion is attraction between liquid and solid wall molecules; a surfactant lowers surface tension; contact angle $\theta$ is the angle measured inside the liquid between the liquid surface and the wall ($\theta < 90^\circ$ wets, $\theta > 90^\circ$ does not wet).

> [!question]- FPT10. Vapor pressure ($p_v$) and cavitation
> Vapor pressure is the absolute saturation pressure at which a liquid and its vapor are in equilibrium at a given temperature. Cavitation is the formation of vapor bubbles where local flow pressure drops to $p_v$, followed by their violent collapse where pressure recovers, causing noise, vibration, pitting, and head loss.


## Theory check

> [!question]- FPC1. Why does the viscosity of a liquid decrease as temperature rises, whereas the viscosity of a gas increases?
> In liquids, viscosity comes mainly from cohesive attraction between closely packed molecules, which weakens as temperature rises. In gases, viscosity comes from momentum exchange by molecules colliding across layers, which grows with molecular speed as temperature rises.

> [!question]- FPC2. Why is the isothermal bulk modulus of an ideal gas at 100 kPa gauge pressure not equal to 100 kPa?
> Gas bulk modulus ($E_v = p$ isothermal, $E_v = kp$ isentropic) uses absolute pressure, not gauge pressure. At 100 kPa gauge and 101.325 kPa atmospheric pressure, $E_v = 201.325\text{ kPa}$.

> [!question]- FPC3. What Mach number limit allows a gas flow to be treated as incompressible, and how does it differ from the subsonic regime?
> A gas flow is treated as incompressible for $\text{Ma} < 0.3$ (density change under about 4.5% since $\Delta\rho/\rho \approx \text{Ma}^2/2$). Subsonic flow extends up to $\text{Ma} < 0.8$ (or $< 1$), so flows between Ma 0.3 and 0.8 are subsonic yet compressible.

> [!question]- FPC4. A liquid droplet and a soap bubble have the same diameter and surface tension. Which has the larger excess internal pressure, and by what factor?
> The soap bubble has twice the excess internal pressure ($8\sigma/d$ vs. $4\sigma/d$) because a thin soap film has two free surfaces (inner and outer) while a droplet has only one.

> [!question]- FPC5. Mercury stands lower inside a clean glass capillary tube than outside. What does this tell you about cohesion vs. adhesion, the contact angle $\theta$, and the sign of $h$?
> Cohesion in mercury exceeds its adhesion to glass, so mercury does not wet glass ($\theta > 90^\circ$, about $130^\circ$ to $140^\circ$). Because $\cos\theta < 0$, the formula $h = 4\sigma\cos\theta/(\gamma d)$ gives a negative $h$, indicating a capillary depression.

> [!question]- FPC6. Why can a pump at sea level never lift $20^\circ\text{C}$ water more than about 10.1 m on the suction side, no matter how powerful the pump is?
> Atmospheric pressure pushes the water up the suction pipe, and the pressure at the top of the column cannot fall below the vapor pressure $p_v$ ($2.339\text{ kPa}$ at $20^\circ\text{C}$) without the water boiling into vapor. Thus $h_{\max} = (p_{\text{atm}} - p_v)/\gamma \approx 10.1\text{ m}$.

> [!question]- FPC7. In a concentric piston-cylinder or journal bearing, what is the film thickness $h$, and what error happens if you plug in the diametral clearance?
> The film thickness is the radial clearance $h = (D - d)/2$, half the difference between bore and shaft diameters. Using the diametral difference doubles $h$ and halves the calculated shear stress, force, torque, and power.

> [!question]- FPC8. How does pressure affect kinematic viscosity $\nu$ in gases vs. liquids, and why is water's $\nu$ smaller than air's even though water has a much larger $\mu$?
> In gases, $\mu$ is nearly independent of pressure while $\rho \propto p$, so $\nu = \mu/\rho$ decreases inversely with pressure; in liquids, $\nu$ is nearly independent of pressure. At $20^\circ\text{C}$, water is about 55 times higher in $\mu$ than air but about 830 times denser, making its $\nu$ about 15 times smaller.
