---
type: drill-set
generated: drill_to_md
drill: fmech-fluid-statics-flow-and-pipe-losses
area: Power and Industrial Plant Engineering (PIPE)
subject: Fluid Mechanics
semester: 3rd Year - 1st Semester
topic: "Fluid Statics, Flow and Pipe Losses"
companion: "[[Fluid Statics, Flow and Pipe Losses - Reviewer]]"
tags:
  - drill
---
# Fluid Statics, Flow and Pipe Losses - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Fluid Statics, Flow and Pipe Losses - Reviewer]].

## Formulas from memory

> [!question]- FS1F1. Specific weight $w$ in terms of density $\rho$, and standard water values in SI and English units
> $$w = \rho g$$ Standard water: $\rho = 1000\ \text{kg/m}^3$, $w = 9.81\ \text{kN/m}^3$ in SI, or $w = 62.4\ \text{lbf/ft}^3$ in English units.

> [!question]- FS1F2. Newton's law of viscosity and the definition of kinematic viscosity $\nu$ (with poise and stokes conversions)
> $$\tau = \mu\frac{dV}{dy}, \qquad \nu = \frac{\mu}{\rho}$$ with $1\ \text{poise} = 0.1\ \text{Pa}\cdot\text{s}$ and $1\ \text{stokes} = 10^{-4}\ \text{m}^2/\text{s}$.

> [!question]- FS1F3. Hydrostatic gage pressure at depth $h$, absolute pressure, and pressure head
> $$P_{\text{gage}} = wh, \qquad P_{\text{abs}} = P_{\text{gage}} + P_{\text{atm}}, \qquad h = \frac{P}{w}$$

> [!question]- FS1F4. Specific gravity of a liquid mixture on a volume basis
> $$SG_{\text{mix}} = \sum x_i SG_i$$ where $x_i$ is the volume fraction of each liquid component.

> [!question]- FS1F5. Buoyant force $B$, apparent weight in water, and specific gravity of an object weighed in air and water
> $$B = w_{\text{fluid}} V_{\text{displaced}}, \qquad W_{\text{apparent}} = W - B, \qquad SG = \frac{W_{\text{air}}}{W_{\text{air}} - W_{\text{water}}}$$

> [!question]- FS1F6. Metacentric height $GM$ for stability of a floating body
> $$GM = \frac{I}{V_{\text{displaced}}} - BG$$ where $I$ is the second moment of the waterline area; stable when $GM > 0$.

> [!question]- FS1F7. Steady incompressible continuity equation and mass flow rate
> $$Q = A_1 V_1 = A_2 V_2, \qquad \dot{m} = \rho Q$$

> [!question]- FS1F8. Steady-flow energy equation between sections 1 and 2 with head loss $h_L$
> $$\frac{P_1}{w} + \frac{V_1^2}{2g} + z_1 = \frac{P_2}{w} + \frac{V_2^2}{2g} + z_2 + h_L$$ Add pump head $h_p$ on the left; add turbine head $h_t$ on the right.

> [!question]- FS1F9. Horizontal venturi meter pressure difference, actual venturi flow rate, and orifice discharge equation
> $$P_1 - P_2 = \frac{w}{2g}(V_2^2 - V_1^2), \qquad Q = C_v A_2 \sqrt{\frac{2g\Delta h}{1 - (A_2/A_1)^2}}$$ Orifice: $Q = C_d A_o \sqrt{2gH}$ with $C_d = C_c C_v$.

> [!question]- FS1F10. Pitot tube local velocity from stagnation and static pressure difference
> $$V = \sqrt{\frac{2(P_0 - P)}{\rho}}$$ With a heavier manometer liquid, $P_0 - P = (w_m - w)h$.

> [!question]- FS1F11. Free jet force on a stationary flat wall, deflecting vane force, jet kinetic power, and hydraulic power
> $$F = \rho Q V \text{ (flat wall)}, \qquad F = \rho Q V(1 - \cos\theta) \text{ (vane)}, \qquad P = \frac{1}{2}\rho Q V^2 = w Q h = \Delta P \cdot Q$$

> [!question]- FS1F12. Reynolds number, Darcy-Weisbach head loss, laminar friction factor, minor loss, and hydraulic radius
> $$Re = \frac{VD}{\nu} = \frac{\rho VD}{\mu}, \qquad h_f = f\frac{L}{D}\frac{V^2}{2g}, \qquad f_{\text{laminar}} = \frac{64}{Re}$$ Minor loss: $h_m = K\frac{V^2}{2g}$. Hydraulic radius: $R_h = \frac{A}{P_{\text{wetted}}}$ ($D/4$ for a full circle).


## Problems with fresh numbers

### FS1P1

The liquid in a U-tube manometer is a volume mixture of 60% water ($w = 62.4\ \text{lbf/ft}^3$) and 40% alcohol ($SG = 0.80$). A pressure difference of 11.6 psi is applied across the two ends.

> [!question]- Part 1. Find the specific weight of the mixture in $\text{lbf/ft}^3$.
> **Hint**
>
> $SG_{\text{mix}} = x_w(1) + x_a SG_a$, then $w_{\text{mix}} = SG_{\text{mix}}(62.4)$.
>
> **Work**
>
> $SG_{\text{mix}} = (60/100)(1) + (40/100)(0.80) = 0.9200$, so $w_{\text{mix}} = 0.9200(62.4) = 57.41\ \text{lbf/ft}^3$.
>
> **Answer:** $w_mix = 57.41$ lbf/ft^3

> [!question]- Part 2. Find the height difference of the manometer liquid in inches.
> **Hint**
>
> Convert psi to $\text{lbf/ft}^2$ by multiplying by 144, divide by $w_{\text{mix}}$, then multiply by 12.
>
> **Work**
>
> $h = \frac{ 11.6(144)}{ 57.41} = 29.10\ \text{ft} = 349.2\ \text{in}$.
>
> **Answer:** $h = 349.2$ in

### FS1P2

An air bubble rises from a depth of 6.0 m in a freshwater well ($w = 9.81\ \text{kN/m}^3$) at 24 °C to the surface at 33 °C. Atmospheric pressure is 101.528 kPa. Use $T(\text{K}) = T(^{\circ}\text{C}) + 273$.

> [!question]- Part 1. Find the absolute pressure of the bubble at depth 6.0 m in kPa.
> **Hint**
>
> $P_1 = wh + P_{\text{atm}}$.
>
> **Work**
>
> $P_1 = 9.81(6.0) + 101.528 = 160.388\ \text{kPa}$.
>
> **Answer:** $P_1 = 160.39$ kPa

> [!question]- Part 2. Find the percent increase in the bubble's volume as it reaches the surface.
> **Hint**
>
> Use $\frac{V_2}{V_1} = \frac{P_1}{P_2}\frac{T_2}{T_1}$ with absolute pressures and temperatures.
>
> **Work**
>
> $\frac{V_2}{V_1} = \frac{ 160.388}{ 101.528} \cdot \frac{ 306}{ 297} = 1.6276$, so the volume increases by $62.8\%$.
>
> **Answer:** $% increase = 62.76$ %

### FS1P3

An open rectangular box 5.8 m long, 4.0 m wide, and 3.7 m deep weighs 300 kN and floats upright in fresh water ($w = 9.81\ \text{kN/m}^3$).

> [!question]- Part 1. Find the empty floating draft of the box in metres.
> **Hint**
>
> Set weight equal to buoyant force: $W = w L B d$.
>
> **Work**
>
> $d = \frac{ 300}{9.81(5.8)(4.0)} = 1.32\ \text{m}$.
>
> **Answer:** $d = 1.318$ m

> [!question]- Part 2. Find the stone load in kN required to submerge the box to its full depth so it rests on the bottom.
> **Hint**
>
> At full submergence, $W_{\text{box}} + W_s = w L B H$.
>
> **Work**
>
> $W_s = 9.81(5.8)(4.0)(3.7) - 300 = 842.09 - 300 = 542.1\ \text{kN}$.
>
> **Answer:** $W_s = 542.1$ kN

### FS1P4

Water ($w = 9.81\ \text{kN/m}^3$) flows downward at 0.024 $\text{m}^3/\text{s}$ through a vertical tapered pipe 3.0 m high. The diameter tapers from 80 mm at the top (section 1) to 40 mm at the bottom (section 2). Neglect friction losses.

> [!question]- Part 1. Find the water velocity at the bottom section in $\text{m/s}$.
> **Hint**
>
> Use continuity $V_2 = \frac{Q}{(\pi/4)D_2^2}$.
>
> **Work**
>
> $V_2 = \frac{ 0.024}{(\pi/4)(0.040)^2} = 19.10\ \text{m/s}$.
>
> **Answer:** $V_2 = 19.10$ m/s

> [!question]- Part 2. Find the pressure difference $P_1 - P_2$ in kPa (negative if $P_2 > P_1$).
> **Hint**
>
> With downward flow $z_2 - z_1 = -\Delta z$, $\frac{P_1 - P_2}{w} = \frac{V_2^2 - V_1^2}{2g} - \Delta z$.
>
> **Work**
>
> $V_1 = 4.77\ \text{m/s}$. $P_1 - P_2 = 9.81\left(\frac{ 19.10^2 - 4.77^2}{2(9.81)} - 3.0\right) = 141.5\ \text{kPa}$.
>
> **Answer:** $P_1 - P_2 = 141.5$ kPa

### FS1P5

A horizontal frictionless venturi meter with a 350 mm inlet and a 75 mm throat carries water at 45 L/s.

> [!question]- Part 1. Find the velocity at the throat in $\text{m/s}$.
> **Hint**
>
> Convert L/s to $\text{m}^3/\text{s}$ and divide by $(\pi/4)D_2^2$.
>
> **Work**
>
> $Q = 0.045\ \text{m}^3/\text{s}$, $V_2 = \frac{ 0.045}{(\pi/4)(0.075)^2} = 10.19\ \text{m/s}$.
>
> **Answer:** $V_2 = 10.19$ m/s

> [!question]- Part 2. Find the drop in pressure head $\Delta h = (P_1 - P_2)/w$ in metres of water.
> **Hint**
>
> $\Delta h = \frac{V_2^2 - V_1^2}{2g}$.
>
> **Work**
>
> $V_1 = 0.468\ \text{m/s}$, $\Delta h = \frac{ 10.19^2 - 0.468^2}{2(9.81)} = 5.28\ \text{m}$.
>
> **Answer:** $Delta h = 5.277$ m

### FS1P6

A circular water jet ($\rho = 1000\ \text{kg/m}^3$) of diameter 65 mm and speed 36 m/s strikes a stationary flat wall at right angles with no rebound.

> [!question]- Part 1. Find the force exerted on the wall in newtons.
> **Hint**
>
> $Q = \frac{\pi}{4}D^2 V$ and $F = \rho Q V$.
>
> **Work**
>
> $Q = \frac{\pi}{4}(0.065)^2(36) = 0.11946\ \text{m}^3/\text{s}$, $F = 1000(0.11946)(36) = 4,300.5\ \text{N}$.
>
> **Answer:** $F = 4,300.5$ N

> [!question]- Part 2. Find the kinetic power carried by the jet in kW.
> **Hint**
>
> $P = \frac{1}{2}\rho Q V^2$ (divide watts by 1000 for kW).
>
> **Work**
>
> $P = \frac{1}{2}(1000)(0.11946)(36)^2 / 1000 = 77.41\ \text{kW}$.
>
> **Answer:** $P = 77.41$ kW

### FS1P7

Water ($w = 62.4\ \text{lbf/ft}^3$, $g = 32.2\ \text{ft/s}^2$, $1\ \text{ft}^3 = 7.481\ \text{gal}$) flows at 3750 gal/min through a horizontal pipe of diameter 10 in and length 1000 ft. The Darcy friction factor is $f = 0.016$.

> [!question]- Part 1. Find the friction head loss $h_f$ in feet of water.
> **Hint**
>
> Convert gpm to $\text{ft}^3/\text{s}$ using $7.481 \times 60$, find $V = Q/A$, then $h_f = f\frac{L}{D}\frac{V^2}{2g}$.
>
> **Work**
>
> $Q = \frac{ 3750}{7.481(60)} = 8.354\ \text{ft}^3/\text{s}$, $V = 15.32\ \text{ft/s}$, $h_f = 0.016\left(\frac{ 1000}{ 0.833}\right)\frac{ 15.32^2}{2(32.2)} = 69.95\ \text{ft}$.
>
> **Answer:** $h_f = 69.95$ ft

> [!question]- Part 2. Find the corresponding friction pressure drop in $\text{lbf/ft}^2$.
> **Hint**
>
> $\Delta P = w h_f$ with $w = 62.4\ \text{lbf/ft}^3$.
>
> **Work**
>
> $\Delta P = 62.4(69.95) = 4,365.0\ \text{lbf/ft}^2$.
>
> **Answer:** $Delta P = 4,365.0$ lbf/ft^2

### FS1P8

Medium oil with kinematic viscosity $\nu = 7.5 \times 10^{-6}\ \text{m}^2/\text{s}$ is delivered at 8.5 L/s through a circular pipe. Use the board laminar limit $Re = 2000$.

> [!question]- Part 1. Find the minimum pipe diameter in mm so the flow stays laminar.
> **Hint**
>
> Substitute $V = \frac{4Q}{\pi d^2}$ into $Re = \frac{Vd}{\nu}$ to get $d = \frac{4Q}{\pi Re\,\nu}$.
>
> **Work**
>
> $d = \frac{4(0.0085)}{\pi(2000)(7.5 \times 10^{-6})} = 0.722\ \text{m} = 721.5\ \text{mm}$.
>
> **Answer:** $d = 721.5$ mm


## Terms

> [!question]- FS1T1. Fluid (and the main difference between a liquid and a gas)
> A substance that deforms continuously under any shear stress. Liquids are nearly incompressible, while gases are easily compressed.

> [!question]- FS1T2. Specific weight ($w$) and specific gravity ($SG$)
> Specific weight is weight per unit volume ($w = \rho g$). Specific gravity is the dimensionless ratio of a fluid's density or specific weight to that of water at $4\ ^\circ\text{C}$ (mercury is $13.6$).

> [!question]- FS1T3. Dynamic viscosity ($\mu$) and kinematic viscosity ($\nu$)
> Dynamic viscosity is the ratio of shear stress to velocity gradient ($\text{Pa}\cdot\text{s}$) measuring resistance to flow. Kinematic viscosity is $\nu = \mu/\rho$ ($\text{m}^2/\text{s}$).

> [!question]- FS1T4. Newtonian fluid
> A fluid with a constant dynamic viscosity $\mu$ independent of shear rate, such as water, air, and light oils.

> [!question]- FS1T5. Pressure head ($h = P/w$)
> Pressure expressed as the equivalent vertical height of a column of a given fluid; the same pressure gives a smaller head in a denser fluid.

> [!question]- FS1T6. Archimedes' principle and centre of buoyancy
> A body wholly or partly immersed in a fluid experiences an upward buoyant force equal to the weight of displaced fluid, acting through the centre of gravity of the displaced volume (the centre of buoyancy).

> [!question]- FS1T7. Metacentre ($M$) and metacentric height ($GM$)
> The metacentre is the point where the line of action of buoyancy intersects the tilted body's vertical axis. Metacentric height $GM$ is the distance from the centre of gravity $G$ to $M$.

> [!question]- FS1T8. Energy line (EL) and hydraulic grade line (HGL)
> The EL plots total head $P/w + V^2/2g + z$, and the HGL plots piezometric head $P/w + z$. The vertical gap between them is the velocity head $V^2/2g$, and their downward slope is the friction loss.

> [!question]- FS1T9. Orifice coefficients ($C_v$, $C_c$, $C_d$) and vena contracta
> $C_v = V_{\text{actual}}/V_{\text{ideal}}$ accounts for jet friction, $C_c = A_{\text{jet}}/A_{\text{orifice}}$ measures jet narrowing at the vena contracta (the narrowest jet section), and $C_d = C_c C_v$.

> [!question]- FS1T10. Hydraulic radius ($R_h$) and minor losses ($h_m$)
> Hydraulic radius is flow area divided by wetted perimeter ($R_h = A/P_{\text{wetted}}$, giving $D/4$ for a full circular pipe). Minor losses are local head losses across valves, bends, entrances, and enlargements ($h_m = K V^2/2g$).


## Theory check

> [!question]- FS1C1. How does temperature change the viscosity of liquids versus gases, and how strongly does pressure affect viscosity?
> As temperature rises, liquid viscosity falls while gas viscosity rises. Viscosity is almost independent of pressure.

> [!question]- FS1C2. Why does the hydrostatic pressure at the bottom of a tank depend on depth and not on the tank's shape?
> In a static fluid, $\Delta P = w\,\Delta h$ along any vertical path; horizontal width adds no extra column weight above a point at a given depth.

> [!question]- FS1C3. What is the walking rule for reading a U-tube manometer, and how is gas column weight treated?
> Start at one known pressure, add $wh$ moving down through a liquid, subtract $wh$ moving up, and equate to the other end. The weight of a gas column is neglected.

> [!question]- FS1C4. What condition on the metacentre $M$ and centre of gravity $G$ makes a floating body stable?
> A floating body is stable when the metacentre $M$ lies above the centre of gravity $G$ ($GM > 0$), creating a restoring righting moment when tilted.

> [!question]- FS1C5. Why does static pressure drop at the throat of a horizontal venturi meter?
> Continuity forces the fluid to speed up in the smaller throat area, and by Bernoulli's equation the rise in velocity head $V^2/2g$ comes directly out of the pressure head $P/w$.

> [!question]- FS1C6. How do a venturi meter and an orifice plate compare in accuracy, cost, and permanent pressure loss?
> The venturi tube is the most accurate of common flowmeters and has the lowest permanent pressure loss; the orifice plate is cheapest but produces the highest permanent loss.

> [!question]- FS1C7. If a pipe's diameter is doubled at the same volume flow rate $Q$ and friction factor $f$, by what factor does friction head loss $h_f$ change?
> Velocity drops to $1/4$ (so $V^2$ drops to $1/16$) and $D$ doubles, so $h_f \propto V^2/D$ falls to $1/32$ of its original value.

> [!question]- FS1C8. What are the circular-pipe Reynolds number regimes, and how does the Darcy friction factor compare to the Fanning friction factor?
> Flow is laminar for $Re < 2000$, transitional for $2000 < Re < 4000$, and turbulent for $Re > 4000$. The Darcy friction factor is four times the Fanning friction factor.
