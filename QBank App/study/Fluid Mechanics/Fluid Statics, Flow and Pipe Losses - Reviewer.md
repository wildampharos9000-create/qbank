---
type: reviewer
area: "Power and Industrial Plant Engineering"
subject: Fluid Mechanics
topic: "Fluid statics & pressure"
drill: fmech-fluid-statics-flow-and-pipe-losses
board-subject: PIPE
tags:
  - fluid-mechanics
  - reviewer
---

# Fluid Statics, Flow and Pipe Losses - Reviewer

> [!abstract] What this lesson asks for
> - Convert fluid properties and English-unit weights (lb vs. lbf, 62.4 lbf/ft³, 7.481 gal/ft³).
> - Compute hydrostatic pressure, gage vs. absolute pressure, manometer heights, and trapped-gas compression.
> - Solve buoyancy, apparent weight, floating draft, and full-submergence load problems.
> - Apply continuity and the energy (Bernoulli) equation with elevation change and head loss.
> - Calculate flow rate, pressure drop, and velocity for venturi meters, orifices, and pitot tubes.
> - Find jet force, jet power, pressure-drop power, and hydraulic turbine flow rate.
> - Classify pipe flow by Reynolds number and compute Darcy-Weisbach friction loss.

Full treatment, derivations and every worked step: [[Fluid Statics, Flow and Pipe Losses]].

## 1. Terms

- **Fluid**: substance that deforms continuously under shear stress. Liquids are nearly incompressible; gases are compressible.
- **Density ($\rho$)**: mass per unit volume; water is $1000\ \text{kg/m}^3$. **Specific volume** is $v = 1/\rho$.
- **Specific weight ($w = \rho g$)**: weight per unit volume; water is $9.81\ \text{kN/m}^3$ or $62.4\ \text{lbf/ft}^3$.
- **Specific gravity ($SG$)**: ratio of a fluid's density or specific weight to water at $4\ ^\circ\text{C}$; mercury is $13.6$.
- **Dynamic viscosity ($\mu$)**: shear stress over velocity gradient in $\tau = \mu,dV/dy$ ($1\ \text{poise} = 0.1\ \text{Pa}\cdot\text{s}$). Measures resistance to flow; a **Newtonian fluid** has constant $\mu$.
- **Kinematic viscosity ($\nu = \mu/\rho$)**: $\text{m}^2/\text{s}$ ($1\ \text{stokes} = 10^{-4}\ \text{m}^2/\text{s}$); water at $20\ ^\circ\text{C}$ is about $1.0 \times 10^{-6}\ \text{m}^2/\text{s}$. Liquid viscosity falls as temperature rises; gas viscosity rises.
- **Head ($h = P/w$)**: pressure expressed as the height of a fluid column.
- **Buoyant force ($B$)**: upward force equal to the weight of displaced fluid (Archimedes' principle), acting at the **centre of buoyancy**.
- **Metacentric height ($GM$)**: distance from centre of gravity $G$ to metacentre $M$. A floating body is stable when $M$ lies above $G$ ($GM > 0$).
- **Energy line (EL) and hydraulic grade line (HGL)**: EL plots $P/w + V^2/2g + z$; HGL plots $P/w + z$. The gap is the velocity head $V^2/2g$; their downward slope is the friction loss.
- **Venturi meter**: gradual pipe contraction that speeds up flow and lowers static pressure; highest accuracy and lowest permanent loss among common flowmeters.
- **Orifice coefficients**: velocity $C_v = V_{\text{actual}}/V_{\text{ideal}}$, contraction $C_c = A_{\text{jet}}/A_{\text{orifice}}$ (at the vena contracta), discharge $C_d = C_c C_v$.
- **Pitot tube**: probe measuring stagnation pressure $P_0$; paired with static pressure $P$, it gives local velocity.
- **Reynolds number ($Re$)**: ratio of inertia to viscous forces. Pipe regimes: laminar ($Re < 2000$), transition ($2000 < Re < 4000$), turbulent ($Re > 4000$).
- **Hydraulic radius ($R_h = A/P_{\text{wetted}}$)**: flow area over wetted perimeter; full circular pipe gives $R_h = D/4$.

>
> [!tip] Quick fact Board conversions: $1\ \text{ft}^3 = 7.481\ \text{gal}$, $1\ \text{hp} = 33{,}000\ \text{ft}\cdot\text{lbf/min} = 0.746\ \text{kW}$, $1\ \text{atm} = 14.7\ \text{psia} = 101.325\ \text{kPa}$, $1\ \text{mile} = 5280\ \text{ft}$, $1\ \text{mi/h} = 1.467\ \text{ft/s}$, $1\ \text{ft}^2 = 144\ \text{in}^2$.

## 2. Formulas

### Hydrostatics and manometers

![[fm-01-manometer.png|420]]
*U-tube manometer balancing the pressure difference between two arms across liquid column $h$.*

$$P_{\text{gage}} = wh, \qquad P_{\text{abs}} = P_{\text{gage}} + P_{\text{atm}}$$

Add $w_i h_i$ moving down through a liquid layer, subtract moving up, and neglect gas weight. Mixed liquid: $SG_{\text{mix}} = \sum x_i SG_i$ (volume basis). Trapped gas: $P_1 V_1 / T_1 = P_2 V_2 / T_2$ (absolute $P$ and $T$).

### Buoyancy and flotation

![[fm-02-buoyancy.png|420]]
*Buoyant force on a floating body and on a body weighed in water.*

$$B = w_{\text{fluid}} V_{\text{displaced}}, \qquad W_{\text{apparent}} = W - B$$

Floating: $W = B$, submerged fraction $= SG_{\text{body}}/SG_{\text{fluid}}$. Weighed in air and water: $SG = W_{\text{air}}/(W_{\text{air}} - W_{\text{water}})$. Stability: $GM = I/V_{\text{displaced}} - BG$.

### Continuity and energy equation

![[fm-03-energy-line.png|420]]
*Energy line and hydraulic grade line of a uniform pipe; the gap is the velocity head and the common drop is the friction loss.*

$$Q = A_1 V_1 = A_2 V_2, \qquad \dot{m} = \rho Q$$

$$\frac{P_1}{w} + \frac{V_1^2}{2g} + z_1 = \frac{P_2}{w} + \frac{V_2^2}{2g} + z_2 + h_L$$

With $h_L = 0$, this is Bernoulli's equation. A pump adds $h_p$ on the left; a turbine adds $h_t$ on the right.

### Flow meters: venturi, orifice, pitot

![[fm-04-venturi.png|420]]
*Venturi meter throat accelerating flow and lowering static pressure.*

$$P_1 - P_2 = \frac{w}{2g}\left(V_2^2 - V_1^2\right), \qquad Q = C_v A_2 \sqrt{\frac{2g,\Delta h}{1 - (A_2/A_1)^2}}$$

Orifice: $Q = C_c C_v A_o \sqrt{2gH}$. Pitot: $V = \sqrt{2(P_0 - P)/\rho}$; with heavier manometer liquid, $P_0 - P = (w_m - w)h$.

### Jets and hydraulic power

![[fm-06-jet.png|420]]
*Free jet stopped by a flat wall, exerting force equal to momentum flux $\rho Q V$.*

$$F = \rho QV, \qquad P_{\text{jet}} = \frac{1}{2}\rho QV^2 = wQ\frac{V^2}{2g}$$

Deflecting vane (angle $\theta$): $F = \rho QV(1 - \cos\theta)$. Hydraulic power: $P = wQh = \Delta P \cdot Q$; in English units, $\text{hp} = (\Delta P\ [\text{lbf/ft}^2])(Q\ [\text{ft}^3/\text{min}])/33{,}000$. Turbine efficiency: $\eta = P_{\text{shaft}}/P_{\text{water}}$.

### Pipe friction and flow regimes

![[fm-05-flow-regimes.png|420]]
*Laminar parabolic velocity profile ($V_{\text{max}} = 2V_{\text{avg}}$) and turbulent profile in a circular pipe.*

$$Re = \frac{VD}{\nu} = \frac{\rho VD}{\mu} = \frac{4Q}{\pi D\nu}$$

$$h_f = f\frac{L}{D}\frac{V^2}{2g}, \qquad \Delta P = wh_f, \qquad h_m = K\frac{V^2}{2g}$$

Laminar ($Re < 2000$): $f = 64/Re$. Non-circular section: use $D = 4R_h$.

## 3. Worked answers

**1. Mixed-liquid manometer** *(ALCO Fluid 9)* Given: 60% water ($SG=1.0$), 40% alcohol ($SG=0.8$), $\Delta P = 6.2\ \text{psi}$. $SG_{\text{mix}} = 0.60(1.0) + 0.40(0.8) = 0.92$ $w_{\text{mix}} = 0.92(62.4\ \text{lbf/ft}^3) = 57.41\ \text{lbf/ft}^3$ $h = \dfrac{6.2(144)}{57.41} = 15.55\ \text{ft} = \boxed{186.6\ \text{in}}$[^1]

**2. Trapped air in a submerged can** *(ALCO Fluid 11)* Given: can height $0.30\ \text{m}$, top $0.50\ \text{m}$ deep, $P_{\text{atm}} = 101.325\ \text{kPa}$, isothermal. Open end at $0.80\ \text{m}$; water rises $x$ inside: $101.325 + 9.81(0.80 - x) = \dfrac{101.325(0.30)}{0.30 - x}$ $9.81x^2 - 112.116x + 2.3544 = 0 \implies x = 0.02104\ \text{m} = \boxed{2.10\ \text{cm}}$[^2]

**3. Rising air bubble** *(ALCO Fluid 10)* Given: $h = 5\ \text{m}$, $T_1 = 298\ \text{K}$, $T_2 = 300\ \text{K}$, $P_2 = 101.528\ \text{kPa}$. $P_1 = 9.81(5) + 101.528 = 150.578\ \text{kPa}$ $\dfrac{V_2}{V_1} = \dfrac{150.578}{101.528}\cdot\dfrac{300}{298} = 1.4931 \implies \boxed{49.3\%\ \text{increase}}$[^3]

**4. Loaded floating box** *(ALCO Fluid 29)* Given: open box $7.6\ \text{m} \times 3\ \text{m} \times 3.7\ \text{m}$, $W_{\text{box}} = 350\ \text{kN}$, fresh water. $B_{\text{full}} = 9.81(7.6)(3)(3.7) = 827.57\ \text{kN}$ $W_{\text{stone}} = 827.57 - 350 = \boxed{477.6\ \text{kN}}$

**5. Vertical tapered pipe** *(ALCO Fluid 16)* Given: $Q = 0.02\ \text{m}^3/\text{s}$ downward, $D_1 = 0.08\ \text{m}$, $D_2 = 0.04\ \text{m}$, $z_2 - z_1 = -1.5\ \text{m}$, no loss. $V_1 = \dfrac{0.02}{(\pi/4)(0.08)^2} = 3.979\ \text{m/s}$, $V_2 = \dfrac{0.02}{(\pi/4)(0.04)^2} = 15.915\ \text{m/s}$ $\dfrac{P_1 - P_2}{w} = \dfrac{15.915^2 - 3.979^2}{2(9.81)} - 1.5 = 10.604\ \text{m}$ $P_1 - P_2 = 9.81(10.604) = \boxed{104.0\ \text{kPa}}$

**6. Venturi meter** *(ALCO Fluid 1)* Given: $D_1 = 5\ \text{in}$, $D_2 = 1.8\ \text{in}$, horizontal, $\dot{W} = 80\ \text{lbf/s}$ water, ideal. $Q = 80/62.4 = 1.2821\ \text{ft}^3/\text{s}$ $V_1 = \dfrac{1.2821}{(\pi/4)(5/12)^2} = 9.40\ \text{ft/s}$, $V_2 = \dfrac{1.2821}{(\pi/4)(1.8/12)^2} = 72.55\ \text{ft/s}$ $P_1 - P_2 = \dfrac{62.4}{2(32.2)}(72.55^2 - 9.40^2) = 5014\ \text{lbf/ft}^2 = \boxed{34.8\ \text{psi}}$

**7. Jet force and turbine flow** *(ALCO Fluid 22, Fluid 15)* (a) $50\ \text{mm}$ water jet at $15\ \text{m/s}$ hitting a flat wall: $Q = (\pi/4)(0.05)^2(15) = 0.02945\ \text{m}^3/\text{s}$ $F = 1000(0.02945)(15) = \boxed{441.8\ \text{N}}$ (b) $P_{\text{shaft}} = 10{,}500\ \text{kW}$, $\eta = 0.85$, $h = 320\ \text{m}$: $P_{\text{water}} = 10{,}500/0.85 = 12{,}353\ \text{kW}$ $Q = \dfrac{12{,}353}{9.81(320)} = 3.935\ \text{m}^3/\text{s} = \boxed{3935\ \text{L/s}}$

**8. Friction head loss and laminar pipe size** *(ALCO Fluid 2, Fluid 18)* (a) $L = 5280\ \text{ft}$, $D = 17/12\ \text{ft}$, $f = 0.03$, $Q = 3300\ \text{gpm}$: $Q = \dfrac{3300}{7.481(60)} = 7.352\ \text{ft}^3/\text{s}$, $V = \dfrac{7.352}{(\pi/4)(17/12)^2} = 4.664\ \text{ft/s}$ $h_f = 0.03\left(\dfrac{5280}{17/12}\right)\dfrac{4.664^2}{2(32.2)} = \boxed{37.8\ \text{ft}}$ (b) $Q = 0.005\ \text{m}^3/\text{s}$, $\nu = 6.10 \times 10^{-6}\ \text{m}^2/\text{s}$, $Re = 2000$: $D = \dfrac{4(0.005)}{\pi(2000)(6.10 \times 10^{-6})} = 0.5218\ \text{m} = \boxed{522\ \text{mm}}$

## 4. Traps

- **lb vs. lbf**: $62.4\ \text{lbf/ft}^3$ is already a specific weight $w$; mixing it with slug density causes a factor-of-$32.2$ error. Divide $\text{lbf/ft}^2$ by $144$ to get psi.
- **Mixed manometer liquids**: 60% water and 40% alcohol uses the mixture $SG = 0.92$, not alcohol alone.
- **Full submergence**: "rests on the bottom" or "just submerged" means the full body volume is displaced.[^4]
- **Elevation sign**: downward flow gives $z_2 - z_1 < 0$; dropping the sign flips the pressure difference by $2w\Delta z$.
- **Uniform pipe**: equal diameters cancel velocity heads, leaving $h_L = (P_1 - P_2)/w + (z_1 - z_2)$.
- **Darcy vs. Fanning**: Darcy $f$ is four times the Fanning factor; board items giving "$f$" mean Darcy.
- **Viscosity units**: $Re = VD/\nu$ uses kinematic viscosity in $\text{m}^2/\text{s}$; convert poise ($0.1\ \text{Pa}\cdot\text{s}$) or stokes ($10^{-4}\ \text{m}^2/\text{s}$) first.
- **Laminar cutoff**: Philippine board problems use $Re = 2000$ (some textbooks use $2300$).
- **Turbine vs. pump efficiency**: a turbine extracts water power, so $P_{\text{water}} = P_{\text{shaft}}/\eta$.
- **Water density split**: ALCO pairs $62.4\ \text{lb/ft}^3 = 1000\ \text{kg/m}^3$ ($16.026$), whereas the exact factor is $16.0185$; foreign texts also use $g = 9.807\ \text{m/s}^2$ and $\rho = 998\ \text{kg/m}^3$ at $20\ ^\circ\text{C}$.

[^1]: ALCO Fluid 9 (p. 319) uses $SG = 0.8$ alone and prints $214.6\ \text{in}$; the mixture value $186.6\ \text{in}$ matches keyed choice B ($186\ \text{in}$).

[^2]: ALCO Fluid 11 (p. 320) prints $30.3795$ instead of $101.325 \times 0.30 = 30.3975$ and gets $2.12\ \text{cm}$; exact arithmetic gives $2.10\ \text{cm}$.

[^3]: ALCO Fluid 10 (p. 319) prints $P_1 = 150.378\ \text{kPa}$ and $49.10\%$; exact arithmetic gives $150.578\ \text{kPa}$ and $49.31\%$ (choice A, $49.3\%$).

[^4]: In ALCO Fluid 21 (p. 325), a $64\ \text{kg}$ man submerging a $0.30\ \text{m}$ raft in sea water ($SG = 1.03$) gives $A = 64/(1030 \times 0.30) = 0.207\ \text{m}^2$; the book multiplies by $0.30$ twice and prints $0.062\ \text{m}^2$.
