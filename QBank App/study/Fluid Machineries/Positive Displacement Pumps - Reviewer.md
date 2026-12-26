---
type: reviewer
area: "Power and Industrial Plant Engineering"
subject: Fluid Machineries
topic: "Pumps"
drill: fmach-positive-displacement-pumps
board-subject: PIPE
tags:
  - fluid-machineries
  - reviewer
  - positive-displacement-pumps
  - reciprocating-pumps
  - rotary-pumps
---

# Positive Displacement Pumps - Reviewer

> [!abstract] What this lesson asks for
> - Contrast positive displacement and centrifugal pumps (curves, priming, viscosity, relief valves).
> - Compute reciprocating displacement (single/double acting, rod, multi-cylinder) and read steam-pump markings.
> - Relate discharge, slip, percent slip, $e_v$, and $C_d$ (including negative slip).
> - Compute hydraulic power, brake power, efficiency, hoist volume, and pressure-tank drawdown.
> - Evaluate acceleration head, speed limit, air-vessel volume, $\text{NPSH}_A$, and rotary pump displacement and torque.

Full treatment, derivations, and self-checks: [[Positive Displacement Pumps]].

## 1. Terms

- **Positive displacement pump:** Traps a fixed liquid volume and forces it into the discharge by reducing that space. Flow is fixed by displacement and speed; pressure is set by the system.
- **Reciprocating pump:** Moves liquid by back-and-forth motion of a piston, plunger, or diaphragm inside a valved cylinder.
- **Rotary pump:** Valveless fixed-casing pump using rotating gears, lobes, vanes, screws, or cams to carry liquid in pockets from suction to discharge.
- **Pressure relief valve:** Required discharge safety valve returning excess flow to suction or tank. Never throttle or start against a closed discharge valve.
- **Self-priming:** Positive displacement pumps can evacuate air from a dry suction up to the clearance-volume limit; centrifugal pumps cannot.

![[5.3-07-characteristics.png|420]]
*Constant-speed curves: positive displacement flow stays nearly vertical to relief-valve opening (left); slip rises with pressure and falls with viscosity (right).*

- **Liquid-end types:** **Piston** (ringed piston in liner, moderate pressure, clean liquids); **plunger** (solid ram through packing, high pressure, deep wells); **diaphragm** (flexing membrane with no moving seal in liquid; acids, sludge, gritty slurries).
- **Cylinder arrangements:** **Single-acting** delivers once per revolution; **double-acting** uses both faces with four valves (two deliveries per revolution, rod reduces rod-end volume). **Simplex, duplex, triplex** mean 1, 2, or 3 cylinders; odd counts (triplex) give the smoothest flow.
- **Direct-acting vs. power pump:** Direct-acting steam pumps share one rod between steam and liquid pistons (in duplex units, each rod moves the other side's steam valve so it cannot stall); power pumps use a motor, crank, and connecting rod. **Tandem pump:** one steam cylinder driving two liquid cylinders on one rod.
- **Steam-pump size marking:** $3 \times 4 \times 6$ (or 646) in inches reads **steam bore $\times$ liquid bore $\times$ stroke**.

![[5.3-02-double-acting-pump.png|420]]
*Double-acting piston pump with four check valves; the piston rod reduces rod-end swept volume.*

- **Slip ($S$):** Capacity lost to leakage, delayed valve seating, or entrained air. **Positive slip** ($Q < V_D$, $C_d < 1$) is normal; **negative slip** ($Q > V_D$, $C_d > 1$) occurs with a long suction pipe, short delivery pipe, and high speed when suction inertia opens the delivery valve early.
- **Air vessel (air chamber):** Air-cushioned chamber mounted near the cylinder. On discharge it damps pressure pulses; on suction it shortens the accelerated liquid column. Recharge periodically or it becomes waterlogged.
- **Jerky operation:** Caused by small suction-line leaks, a partly open suction valve, or a dirty suction valve.
- **Rotary types:** **External gear** (fuel transfer, lube oil, low-to-medium pressure hydraulics); **internal gear** (crescent seal, viscous oils); **lobe** (non-touching timed rotors, food and solids); **sliding vane** (eccentric rotor, light fuels, LPG, solvents); **screw** (axial, quiet, high-pressure heavy oil); **progressive cavity** (helical rotor in rubber stator, sludge); **peristaltic** (rollers squeeze a tube, chemicals and abrasives).

![[5.3-06-rotary-pump-types.png|420]]
*Four rotary pump principles: external gear, lobe, sliding vane, and screw.*

| Feature | Positive displacement | Centrifugal |
| :---- | :---- | :---- |
| Flow control | Speed or bypass; never throttle | Discharge throttle or speed |
| Viscosity effect | $e_v$ improves (less slip) | Efficiency falls sharply |
| Best duty | High head, small flow, viscous, metering | Large flow, moderate head, thin liquids |
| Closed-valve start | Not allowed | Allowed briefly |

> [!tip] Quick fact Positive displacement pumps in parallel add their flows directly because each delivers its displacement regardless of head.

## 2. Formulas

Symbols: $D$ = bore ($\text{m}$), $d$ = rod diameter ($\text{m}$), $L$ = stroke ($\text{m}$), $r=L/2$, $N$ = speed ($\text{rpm}$ unless noted), $n$ = cylinders, $A$ = piston area ($\text{m}^2$), $a$ = pipe area ($\text{m}^2$), $\ell$ = pipe length ($\text{m}$), $\gamma = 9.81,\text{SG}$ ($\text{kN/m}^3$), $1\ \text{hp}=0.7457\ \text{kW}$.

### Reciprocating displacement, slip, and power

$$V_D = n\frac{\pi D^2}{4}LN \ (\text{SA}), \quad V_D = n\frac{\pi D^2}{2}LN \ (\text{DA, no rod}), \quad V_D = n\frac{\pi}{4}LN(2D^2 - d^2) \ (\text{DA, rod})$$

$$S = V_D - Q, \qquad \%S = \frac{V_D - Q}{V_D}\times 100, \qquad e_v = C_d = \frac{Q}{V_D} = 1 - \frac{\%S}{100}$$

$$P_w = \gamma Q H = Q,\Delta p, \qquad P_b = \frac{P_w}{e_p}, \qquad P_i = p_m A L N \ (\text{per face})$$

Hydraulic hoist at constant pressure: $V_{\text{ideal}} = mgh/p$, $V_{\text{actual}} = V_{\text{ideal}}/\eta$.

### Kinematics, acceleration head, air vessels, and NPSH

![[5.3-04-indicator-diagram.png|420]]
*Indicator diagram: ideal rectangle (left) versus real diagram with suction-start dip and delivery-start peak from column acceleration (right).*

With $\omega = 2\pi N/60$: $x = r(1-\cos\theta)$, $v = r\omega\sin\theta$, $a = r\omega^2\cos\theta$. Peak-to-mean flow ratio: $\pi$ ($3.14$) simplex SA, $\pi/2$ ($1.57$) simplex DA, $1.11$ duplex DA, $1.05$ triplex.

$$h_a = \frac{\ell}{g}\frac{A}{a}\omega^2 r\cos\theta, \qquad h_{a,\max} = \frac{\ell}{g}\frac{A}{a}\omega^2 r \ (\theta=0)$$

$$h_f = \frac{f\ell}{d_p}\frac{v_p^2}{2g}, \qquad v_p = \frac{A}{a}r\omega\sin\theta \ (\text{peaks at }\theta=90^\circ)$$

$$\text{NPSH}_A = \frac{p_0 - p_v}{\gamma} + z_s - h_{f,s} - h_{a,s}$$

Here $z_s < 0$ for a lift; for a boiling liquid in a closed tank, $p_0 = p_v$ so $\text{NPSH}_A = z_s - h_{f,s}$ (no $h_{a,s}$ for rotary pumps).

![[5.3-05-air-vessel.png|420]]
*Air vessel storing excess stroke volume (left) and shortening the accelerated suction pipe to $\ell_1$ (right).*

Air vessel volume (allowable swing $\varepsilon$, stroke volume $V_s = AL$): $V_a = kV_s/\varepsilon$, where $k = 0.551$ (simplex SA), $0.421$ (simplex DA), $0.169$ (duplex DA), $0.054$ (triplex SA). Steam-pump rule: air chamber $\approx 2.5,V_D$.

Pressure tank drawdown (**absolute** pressures): $p_1 V_{a1} = p_2 V_{a2}$, $V_{\text{out}} = V_{a2} - V_{a1}$.

### Rotary pump displacement and torque

$$Q = e_v V_d N \ (N\text{ in rev/s}), \qquad T = \frac{\Delta p,V_d}{2\pi e_m}$$

Sliding vane ($e = R-r$, width $b$): $V_d = \pi b(R^2-r^2) = \pi b e(R+r)$. External gear ($D_o, D_i$, width $b$): $V_d \approx \frac{\pi}{4}(D_o^2-D_i^2)b$.

## 3. Worked answers

**1. Single-acting delivery.** $D = 6\ \text{in}$, $L = 2.5\ \text{in}$, $N = 300\ \text{rpm}$, $e_v = 94\%$.

- $A = \frac{\pi}{4}(0.5\ \text{ft})^2 = 0.19635\ \text{ft}^2$; $L = 0.20833\ \text{ft}$
- $V_D = (0.19635\ \text{ft}^2)(0.20833\ \text{ft})(300\ \text{rpm}) = 12.272\ \text{ft}^3/\text{min}$
- $Q = (0.94)(12.272\ \text{ft}^3/\text{min}) = \boxed{11.54\ \text{ft}^3/\text{min} = 5.44\ \text{L/s}}$

**2. Double-acting pump with rod, slip, and power.** $D=200\ \text{mm}$, $d=40\ \text{mm}$, $L=300\ \text{mm}$, $N=90\ \text{rpm}$, $\%S=3\%$, $H=40\ \text{m}$ water, $e_p=82\%$.

- $V_D = \frac{\pi}{4}(0.300\ \text{m})(90\ \text{rpm})[2(0.200\ \text{m})^2-(0.040\ \text{m})^2] = \boxed{1.663\ \text{m}^3/\text{min}}$
- $Q = (1.6625\ \text{m}^3/\text{min})(0.97) = \boxed{1.613\ \text{m}^3/\text{min} = 26.88\ \text{L/s}}$
- $P_w = (9.81\ \text{kN/m}^3)(0.02688\ \text{m}^3/\text{s})(40\ \text{m}) = 10.55\ \text{kW}$; $P_b = \frac{10.55\ \text{kW}}{0.82} = \boxed{12.86\ \text{kW}}$

**3. Negative slip and boiling-liquid NPSH.**

- *Slip ($V_D=0.0200$, $Q=0.0204\ \text{m}^3/\text{s}$):* $C_d = \frac{0.0204}{0.0200} = \boxed{1.02}$; $\%S = \frac{0.0200-0.0204}{0.0200}\times 100 = \boxed{-2.0\%}$
- *Butane NPSH (Capote p. III-29, $\text{SG}=0.60$, $z_s=+4\ \text{m}$, $h_{f,s}=1.5\ \text{m}$):* $p_0=p_v$, $\text{NPSH}_A = 0 + 4.0 - 1.5 = \boxed{2.5\ \text{m}}$

**4. Acceleration head, speed limit, and suction vessel.** Simplex SA, $D=100\ \text{mm}$, $L=150\ \text{mm}$, $N=60\ \text{rpm}$, $h_s=2.5\ \text{m}$, $\ell=6.0\ \text{m}$, $d_p=60\ \text{mm}$, $p_{\text{atm}}=101.325\ \text{kPa}$, $p_v=2.34\ \text{kPa}$, $\rho=998.2\ \text{kg/m}^3$, $\text{NPSH}_R=3.0\ \text{m}$.

- $A/a = (100/60)^2 = 2.778$; $r = 0.075\ \text{m}$; $\omega = 6.283\ \text{rad/s}$
- $h_{a,\max} = \frac{6.0\ \text{m}}{9.81\ \text{m/s}^2}(2.778)(6.283\ \text{rad/s})^2(0.075\ \text{m}) = \boxed{5.03\ \text{m}}$
- $\frac{p_{\text{atm}}-p_v}{\gamma} = \frac{98.985\ \text{kPa}}{9.792\ \text{kN/m}^3} = 10.11\ \text{m}$; $\text{NPSH}_A = 10.11 - 2.5 - 5.03 = \boxed{2.58\ \text{m}}$
- $h_{a,\text{allow}} = 4.61\ \text{m}$; $N_{\max} = 60\sqrt{4.61/5.03} = \boxed{57.4\ \text{rpm}}$
- Vessel at $\ell_1=0.8\ \text{m}$: $h_{a,\max}=0.67\ \text{m}$; $\text{NPSH}_A = 10.11-2.5-0.67 = \boxed{6.94\ \text{m}}$

**5. Pressure tank drawdown and hydraulic hoist.**

- *Tank ($200\ \text{L}$, $60\%$ water, $300$ to $150\ \text{kPa g}$, refill $3\ \text{m}^3/\text{h}$):* $V_{a1}=80.0\ \text{L}$; $p_1=401.325\ \text{kPa}$; $p_2=251.325\ \text{kPa}$
- $V_{a2}=80.0(401.325/251.325)=127.75\ \text{L}$; $V_{\text{out}} = \boxed{47.75\ \text{L}}$; $t = \frac{0.04775\ \text{m}^3}{3\ \text{m}^3/\text{h}}\times 3600\ \text{s/h} = \boxed{57.3\ \text{s}}$
- *Hoist ($1200\ \text{kg}$, $1.5\ \text{m}$, $700\ \text{kPa}$, $\eta=85\%$):* $W = (1200)(9.81)(1.5) = 17.658\ \text{kJ}$
- $V_{\text{ideal}} = \frac{17.658\ \text{kJ}}{700\ \text{kPa}} = 25.23\ \text{L}$; $V_{\text{actual}} = \frac{25.23\ \text{L}}{0.85} = \boxed{29.7\ \text{L}}$

**6. Rotary pump power (Capote Past Board Problem 14) and sliding vane.**

- *Board problem ($5\ \text{hp}$, oil $\text{SG}=0.85$, $Q=20\ \text{L/s}$, $\Delta p=175\ \text{kPa}$):* $P_w = (0.020\ \text{m}^3/\text{s})(175\ \text{kPa}) = 3.50\ \text{kW} = \boxed{4.69\ \text{hp}}$; $e_p = \frac{4.69}{5} = \boxed{93.9\%}$[^1]
- *Vane ($R=45$, $r=35$, $b=30\ \text{mm}$, $1450\ \text{rpm}$, $7\ \text{MPa}$, $e_v=90\%$, $e=82\%$):* $V_d = \pi(0.030)(0.010)(0.080) = \boxed{75.40\ \text{cm}^3/\text{rev}}$
- $Q = 0.90(75.40\times 10^{-6})(1450/60) = \boxed{1.640\ \text{L/s}}$
- $P_b = \frac{(0.001640)(7000)}{0.82} = \boxed{14.00\ \text{kW}}$; $T = \frac{14,000\ \text{W}}{2\pi(1450)/60\ \text{rad/s}} = \boxed{92.2\ \text{N}\cdot\text{m}}$

## 4. Traps

1. **Double-acting speed vs. area:** Double-acting doubles deliveries per revolution; never double both rpm and swept volume.
2. **Piston rod subtraction:** Subtract $\frac{\pi}{4}d^2 L N$ once (rod sits on one face only), giving $\frac{\pi}{4}LN(2D^2-d^2)$. Multiply by $n$ for duplex ($2$) or triplex ($3$).
3. **Steam-pump plate order:** $3\times 4\times 6$ is steam bore, **liquid bore**, stroke (in inches). Liquid bore is the second number.
4. **Slip vs. $e_v$:** $e_v = C_d = 1 - \%S/100$. Positive slip gives $C_d < 1$; negative slip gives $C_d > 1$.
5. **Specific gravity in $P_w = Q,\Delta p$:** Specific gravity cancels when pressure rise is in $\text{kPa}$; multiply by $\text{SG}$ only when using head $H$ ($\gamma = 9.81,\text{SG}$).
6. **Gauge pressure in Boyle and NPSH:** Add $101.325\ \text{kPa}$ before computing tank drawdown or $\text{NPSH}_A$; gauge pressure shifts drawdown by about $30\%$.
7. **Acceleration vs. friction head:** $h_a \propto N^2$ peaks at stroke start ($\theta=0$); $h_f$ peaks mid-stroke ($\theta=90^\circ$). Do not add their peaks, and do not use mean velocity for $\omega^2 r$.
8. **Closed discharge:** Never throttle a positive displacement pump discharge; without a relief valve, pressure rises until failure.
9. **Efficiency naming:** Capote calls $P_w/P_b$ "mechanical efficiency" in Past Board Problem 14; standard texts call $P_w/P_b$ **pump efficiency**. The value ($93.9\%$) is identical.

[^1]: Capote and Mandawe (pp. III-14 to III-15) label $P_w/P_b$ as "mechanical efficiency" in Past Board Problem 14; standard textbook usage defines $P_w/P_b$ as pump efficiency.
