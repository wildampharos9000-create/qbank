---
type: reviewer
area: "Power and Industrial Plant Engineering"
subject: Fluid Machineries
topic: "Pumps"
drill: fmach-pumps
board-subject: PIPE
tags:
  - fluid-machineries
  - pumps
  - reviewer
---

# Pumps - Reviewer

> [!abstract] What this lesson asks for
> - Classify pump families (centrifugal, rotary, reciprocating, deep well) and centrifugal casing, suction, stage and impeller types.
> - Compute total dynamic head $H$ from flange gauges or reservoir elevations, velocities and pipe losses.
> - Compute hydraulic power, brake power, motor input, shaft torque and boiler feed pump work or temperature rise.
> - Read pump and system curves, and compare pumps in series and in parallel.
> - Apply affinity laws for speed and diameter, and find specific speed $N_s$, stage count and impeller diameter.
> - Compute $\text{NPSH}_A$, maximum suction lift, and reciprocating displacement, slip and volumetric efficiency.

Full treatment, derivations and every worked step: [[Pumps]].

## 1. Terms

- **Pump:** machine that adds energy to a liquid to move it to a higher energy level.
- **Centrifugal pump:** imparts kinetic energy via a rotating impeller, then converts velocity to pressure in a volute casing or diffuser vanes. Suits large flows at moderate head and can run briefly against a closed valve.
- **Rotary pump:** positive displacement pump using gears, cams, screws, vanes or plungers in a fixed casing.
- **Reciprocating pump:** positive displacement pump using a piston or plunger in a valved cylinder; flow is fixed by displacement and speed, so a relief valve is required.
- **Deep well pump:** plunger, turbine, ejector-centrifugal or air-lift unit for submerged well pumping.
- **Centrifugal variants:** *casing* (volute or diffuser/turbine), *suction* (single or double, each eye taking half the flow), *stages* (single or multistage in series), *impeller* (closed for clean liquids, semi-open or open for solids), *split* (horizontal split case parallel to shaft, or vertical split).
- **System fittings:** foot valve with strainer keeps suction primed; gate valve isolates the pump; discharge check valve stops backflow.
- **Pump and system curves:** at constant speed, head falls from **shutoff head** ($Q=0$) as flow rises; efficiency peaks at the **best efficiency point (BEP)**. The **operating point** is where the pump curve meets $H_{\text{sys}} = H_{\text{static}} + KQ^2$.
- **Series vs parallel:** series passes the same flow and adds heads (steep systems); parallel shares the same head and adds flows (flat systems). Against a system curve, neither doubles flow or head.
- **Specific speed ($N_s$):** speed at which a geometrically similar impeller delivers 1 gpm at 1 ft head. US ranges: radial 500 to 4000, mixed 4000 to 9000, axial above 9000.
- **Cavitation and NPSH:** vapour bubbles form at the impeller eye when absolute pressure falls to $P_v$ and collapse downstream, causing noise, pitting and head loss. Avoid cavitation with $\text{NPSH}_A \ge \text{NPSH}_R$.
- **Slip and volumetric efficiency (reciprocating):** slip $S = V_D - Q$; volumetric efficiency $e_v = Q/V_D$.

![[pump-01-pump-system.png|420]]
*Pump system with gauges $P_s$, $P_d$ and elevations $z_s$, $z_d$ from the pump centreline. Redrawn after Capote & Mandawe IPE, p. III-1.*

## 2. Formulas

Constants: $\gamma_w = 9.81\ \text{kN/m}^3 = 62.4\ \text{lb/ft}^3$, $g = 9.81\ \text{m/s}^2 = 32.2\ \text{ft/s}^2$, $1\ \text{gal} = 3.785\ \text{L}$, $1\ \text{ft}^3 = 7.481\ \text{gal}$, $1\ \text{hp} = 0.746\ \text{kW}$, $1\ \text{inHg} = 14.7/29.92\ \text{psi}$, $1\ \text{mmHg} = 101.325/760\ \text{kPa}$, $1\ \text{kg/cm}^2 = 98.07\ \text{kPa}$.

### Heads and total dynamic head

- $h_p = P/\gamma$, $h_v = V^2/(2g)$, $h_f = fLV^2/(2gD)$ (Darcy) or $2fLV^2/(gD)$ (Morse).

$$H = (Z_d - Z_s) + \frac{P_d - P_s}{\gamma} + \frac{V_d^2 - V_s^2}{2g} + (h_{fd} + h_{fs})$$

- **Gauge form** (flange gauges; friction inside readings): $H = (P_d - P_s)/\gamma + (z_d - z_s) + (V_d^2 - V_s^2)/(2g)$.
- **Reservoir form** (surfaces at rest): $H = (Z_d - Z_s) + (P_{\text{tank}} - P_{\text{source}})/\gamma + h_{f,s} + h_{f,d}$.

### Power, efficiencies and boiler feed pump

$$P_w = \gamma Q H = 9.81,(\text{SG}),Q,H = 0.00981,\dot m,H = Q,\Delta P \quad (\text{kW})$$

- English: $P_w = wQH/550\ \text{hp}$ ($Q$ in $\text{ft}^3/\text{s}$, $H$ in ft) or $w,(\text{gpm}/7.481),H/33{,}000\ \text{hp}$.
- Efficiencies: $e_p = P_w/P_b$, $e_m = P_b/P_i$, $e = e_p e_m$. Torque: $P_b = 2\pi TN/60$ (W, $\text{N}\cdot\text{m}$, rpm).
- Boiler feed pump: $w_p = 0.00981,H = v,\Delta P$ ($\text{kJ/kg}$); $w_{\text{shaft}} = w_p/e_p$; heat in water $q = w_p(1/e_p - 1)$, $\Delta t = q/c_p$.

![[pump-02-hq-system-curve.png|420]]
*Pump curve, system curve and efficiency curve meeting at the operating point.*

![[pump-04-series-parallel.png|420]]
*Two identical pumps in series (added head) and parallel (added flow) against a system curve.*

### Affinity laws, specific speed and impeller diameter

- Speed change (same $D$): $Q_1/Q_2 = N_1/N_2$, $H_1/H_2 = (N_1/N_2)^2$, $P_1/P_2 = (N_1/N_2)^3$.
- Trimmed impeller (same $N$, board rule): $Q \propto D$, $H \propto D^2$, $P \propto D^3$. Exact similar pumps: $Q \propto ND^3$, $H \propto N^2D^2$, $P \propto N^3D^5$.

![[pump-06-affinity-laws.png|420]]
*Speed change moves homologous points along the parabola $H \propto Q^2$.*

$$N_s = \frac{N\sqrt{Q}}{H^{3/4}} \quad (N\text{ in rpm, } Q\text{ in gpm, } H\text{ in ft per stage})$$

- SI form: $\omega_s = \omega\sqrt{Q}/(gH)^{3/4}$, $N_s(\text{US}) = 2733,\omega_s$.
- Double suction: use $Q/2$. Multistage: $H_{\text{stage}} = (N\sqrt{Q}/N_s)^{4/3}$, stages $= \lceil H_{\text{total}}/H_{\text{stage}} \rceil$.
- Board tip-speed rule ($K_u = 1$): $\pi DN = \sqrt{2gH}$ ($N$ in rps, $H$ per impeller).

![[pump-05-specific-speed.png|420]]
*Impeller shape from radial to mixed and axial flow as $N_s$ rises.*

### NPSH and reciprocating pumps

$$\text{NPSH}_A = \frac{P_0 - P_v}{\gamma} + z_s - h_{f,s} \quad (\text{absolute pressures})$$

with $z_s > 0$ for flooded suction and $z_s < 0$ for suction lift.

![[pump-03-npsh.png|420]]
*Tank absolute head minus lift, suction friction and vapour pressure head equals $\text{NPSH}_A$.*

- Double-acting displacement (rod neglected): $V_D = \pi D^2LN/2$ (single-acting: $\pi D^2LN/4$; with rod $d$: $(\pi/4)(2D^2 - d^2)LN$).
- Slip and volumetric efficiency: $S = V_D - Q$, $\%S = 100(V_D - Q)/V_D$, $e_v = Q/V_D = 1 - \%S/100$.

## 3. Worked answers

**1. Flange gauges and water power (ALCO No. 36):** $\dot m = 60.6\ \text{kg/s}$, $z_s = -1.22\ \text{m}$, $P_s = 68.95\ \text{kPa}$, $z_d = -0.61\ \text{m}$, $P_d = 344.75\ \text{kPa}$, $A_s = 0.093\ \text{m}^2$, $A_d = 0.069\ \text{m}^2$, $e_p = 70\%$. Find $P_w$.

- $Q = 60.6/1000 = 0.0606\ \text{m}^3/\text{s}$; $V_s = 0.652\ \text{m/s}$, $V_d = 0.878\ \text{m/s}$
- $H = (344.75-68.95)/9.81 + (-0.61+1.22) + (0.878^2-0.652^2)/[2(9.81)] = 28.742\ \text{m}$
- $P_w = (9.81\ \text{kN/m}^3)(0.0606\ \text{m}^3/\text{s})(28.742\ \text{m}) = \boxed{17.09\ \text{kW}}$

**2. English units and vacuum suction (ALCO No. 23):** $80\ \text{gpm}$ water at $140\ ^\circ\text{F}$ ($w = 61.424\ \text{lb/ft}^3$), $P_d = 150\ \text{psig}$, $P_s = 2\ \text{inHg}$ vac, $D_s = 5\ \text{in}$, $D_d = 4\ \text{in}$, $e_p = 70\%$, $e_m = 80\%$. Find motor input.

- $Q = 80/(7.481\times 60) = 0.1782\ \text{ft}^3/\text{s}$; $V_s = 1.307\ \text{ft/s}$, $V_d = 2.042\ \text{ft/s}$; $P_s = -2(14.7/29.92) = -0.983\ \text{psig}$
- $H = [150-(-0.983)](http://144)/61.424 + (2.042^2-1.307^2)/[2(32.2)] = 354.0\ \text{ft}$
- $P_{\text{in}} = [(61.424)(0.1782)(354.0)/(550\times 0.70\times 0.80)](http://0.746) = \boxed{9.39\ \text{kW}}$

**3. Boiler feed pump temperature rise (ALCO No. 28):** Water at $190\ ^\circ\text{C}$, $H = 952\ \text{m}$, $e_p = 70\%$, $c_p = 4.187\ \text{kJ/(kg}\cdot\text{K)}$. Find $t_2$.

- $w_p = 952(0.00981) = 9.339\ \text{kJ/kg}$; $w_{\text{shaft}} = 9.339/0.70 = 13.342\ \text{kJ/kg}$
- $q = 13.342-9.339 = 4.002\ \text{kJ/kg}$; $t_2 = 190 + 4.002/4.187 = \boxed{190.96\ ^\circ\text{C}}$

**4. Affinity speed change (ALCO No. 45, No. 14):** (a) $1770\ \text{rpm}$, $200\ \text{ft}$ raised to $375\ \text{ft}$; find $N_2$. (b) $15\ \text{kW}$ at $350\ \text{rpm}$ raised to $370\ \text{rpm}$; find $\Delta P$.

- (a) $N_2 = 1770\sqrt{375/200} = \boxed{2424\ \text{rpm}}$
- (b) $\Delta P = 15(370/350)^3-15 = 17.72-15 = \boxed{2.72\ \text{kW}}$

**5. Double-suction specific speed (ALCO No. 31) and tip-speed diameter (ALCO No. 3):** (a) Double-suction, $900\ \text{m}^3/\text{h}$, $1750\ \text{rpm}$, suction $4.6+0.8\ \text{m}$, discharge $3+3\ \text{m}$. (b) $H = 40\ \text{ft}$ at $1600\ \text{rpm}$; find $D$.

- (a) $H = 11.4\ \text{m} = 37.40\ \text{ft}$; $Q_{\text{eye}} = 450(1000)/(3.785\times 60) = 1981.5\ \text{gpm}$; $N_s = 1750\sqrt{1981.5}/37.40^{3/4} = \boxed{5151\ \text{rpm}}$
- (b) $V = \sqrt{2(9.81)(40/3.281)} = 15.47\ \text{m/s}$; $D = 15.47/[\pi(1600/60)] = \boxed{184.6\ \text{mm}}$

**6. NPSH available and maximum lift:** Open tank ($101.325\ \text{kPa}$), $60\ ^\circ\text{C}$ water ($P_v = 19.95\ \text{kPa}$, $\rho = 983.3\ \text{kg/m}^3$), lift $3.0\ \text{m}$, $h_{f,s} = 0.8\ \text{m}$, $\text{NPSH}_R = 4.0\ \text{m}$.

- $\gamma = 983.3(9.81)/1000 = 9.646\ \text{kN/m}^3$
- $\text{NPSH}_A = (101.325-19.95)/9.646-3.0-0.8 = \boxed{4.64\ \text{m}}$; $z_{\max} = 8.436-0.8-4.0 = \boxed{3.64\ \text{m}}$

**7. Reciprocating pump:** Double-acting, $D = 150\ \text{mm}$, $L = 200\ \text{mm}$, $N = 60\ \text{rpm}$, rod neglected, slip $4\%$.

- $V_D = \pi(0.150)^2(0.200)(60)/2 = \boxed{0.4241\ \text{m}^3/\text{min}}$; $Q = 0.4241(0.96) = \boxed{0.4072\ \text{m}^3/\text{min}}$ ($6.79\ \text{L/s}$); $e_v = \boxed{96\%}$

## 4. Traps

- **Vacuum suction sign:** vacuum enters $P_s$ as negative, so $P_d - P_s$ adds.
- **Power term requested:** $P_w$ does not divide by efficiency; $P_b$ divides by $e_p$; motor input divides by $e_p e_m$. In ALCO No. 26, "power output of the driving motor" means motor input.
- **Increase vs new value:** affinity items often ask for $\Delta Q$, $\Delta H$ or $\Delta P$, with the new values listed as distractors.
- **Double suction and multistage $N_s$:** halve $Q$ for double suction and divide $H$ by the stage count. Keep US units (rpm, gpm, ft) separate from SI $\omega_s$ ($N_s = 2733,\omega_s$).
- **Stage count unit slip:** ALCO No. 35 divides $640\ \text{m}$ by $319.54\ \text{ft/stage}$ and prints 2 stages instead of 7 ($2100/319.5 = 6.6 \to 7$).
- **Boiler feed enthalpy rise:** ALCO No. 25 gives $60\%$ efficiency yet prints the ideal $h_2 = h_1 + 0.00981H$ ($773.57$ vs $779.46\ \text{kJ/kg}$); check which matches the choices.
- **Combined trim and speed error:** ALCO No. 17 applies diameter and speed laws to the same head drop and prints $1500\ \text{rpm}$; restoring the original head needs $N_2 = N_1(D_1/D_2) = 2161\ \text{rpm}$.
- **Tip-speed convention:** $\pi DN = \sqrt{2gH}$ assumes $K_u = 1$; textbooks take $K_u$ near 1.
- **Hot water density:** without a given $v$, ALCO uses $\rho = 1000\ \text{kg/m}^3$ (No. 39 at $110\ ^\circ\text{C}$ prints $7.04\ \text{kW}$ vs true $7.4\ \text{kW}$); use $v$ when given.
- **NPSH signs and pressure basis:** use absolute pressures ($P_0$, $P_v$) and negative $z_s$ for suction lift; hot water has high $P_v$ (at $20\ ^\circ\text{C}$, $P_v = 2.34\ \text{kPa}$ sets a $10.16\ \text{m}$ barometric lift limit).
- **Single-acting vs double-acting:** single-acting uses $\pi D^2LN/4$, half of double-acting.
- **Unequal pumps in series:** heads add ($H = H_1 + H_2$), and board items take the smaller capacity as the line flow.
