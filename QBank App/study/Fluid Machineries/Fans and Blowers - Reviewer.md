---
type: reviewer
area: Power and Industrial Plant Engineering
subject: Fluid Machineries
topic: "Fans & blowers"
drill: fmach-fans-and-blowers
board-subject: PIPE
tags:
  - fluid-machineries
  - fans-and-blowers
  - reviewer
---

# Fans and Blowers - Reviewer

> [!abstract] What this lesson asks for
> - Distinguish fans, blowers, exhausters and compressors by pressure ratio and resistance side.
> - Identify the four fan types and match centrifugal blade forms to boiler and HVAC service.
> - Compute static, velocity and total head, capacity, air power, brake power, mechanical efficiency and static efficiency.
> - Apply the three fan laws (speed, wheel diameter, density) singly or combined.
> - Apply Bernoulli's equation across a fan with signed suction/discharge readings and two duct sizes.

Full treatment, derivations and every worked step: [[Fans and Blowers]].

## 1. Terms

- **Fan:** Applies shaft power to a gas for low pressure rise (a few mm of water to ~50 mmHg, or 6.7 kPa) and large volume at low speed.
- **Blower:** Pushes air against resistance mainly on the **discharge** side (up to 241 kPa gage, usually uncooled, up to 15,000 rpm).
- **Exhauster:** Pulls air under suction, with resistance mainly on the **inlet** side.
- **ASME pressure-ratio classes ($P_2/P_1$):** **Fans** $\le 1.11$; **blowers** $1.11$ to $1.20$; **compressors** $> 1.20$. Below ~1.1, gas density stays nearly constant and incompressible fan formulas hold.
- **Axial vs. centrifugal flow:** **Axial** air moves parallel to the shaft at constant radius; **centrifugal** air enters axially at the eye, turns 90°, and exits radially into a scroll casing.

| Type | Wheel and housing | Guide vanes | Flow |
| :---- | :---- | :---- | :---- |
| Propeller | Propeller/disk wheel in a ring or plate | None | Axial |
| Tubeaxial | Propeller/disk wheel inside a cylinder | None | Axial |
| Vaneaxial | Disk wheel inside a cylinder | Present | Axial |
| Centrifugal | Rotor inside a scroll housing | None (scroll recovers velocity) | Radial |

![[6.2-08-axial-fan-types.png|420]]
*Propeller, tubeaxial and vaneaxial fans, front and side views. Agulan L2.3, slide 19.*

| Centrifugal blade form | Characteristics | Typical use |
| :---- | :---- | :---- |
| Forward-curved | High flow at low speed; lower efficiency; power rises with flow (can overload motor) | Ventilation, air conditioning |
| Backward-curved (airfoil) | Highest efficiency; power peaks then falls (non-overloading) | Forced draft fans on clean air |
| Radial (straight) | Rugged, self-cleaning; moderate efficiency | Induced draft fans on dusty gas, material handling |

![[6.2-05-centrifugal-blade-types.png|420]]
*(a) Forward-curved, (b) backward-curved and (c) radial blades. Agulan L2.3, slide 18.*

- **Draft fans:** **Forced draft (FD)** is a blower pushing cold, clean combustion air into the furnace (backward-curved); **induced draft (ID)** is an exhauster pulling hot, dusty flue gas to the chimney (radial or rugged backward-curved); **combined (balanced) draft** uses both.

![[6.2-10-combined-draft-fans.png|420]]
*Combined draft: forced draft fan, boiler, induced draft fan and chimney. Agulan L2.3, slide 24.*

## 2. Formulas

**Constants (Capote & Mandawe):** Standard air ($101.325\ \text{kPa}$, $21.2\ ^\circ\text{C}$): $\rho_a = 1.2\ \text{kg/m}^3$, $\gamma_a = 0.011772\ \text{kN/m}^3$. Water: $\rho_w = 1000\ \text{kg/m}^3$, $\gamma_w = 9.81\ \text{kN/m}^3$. Ratio $\gamma_w/\gamma_a = 833.3$; $g = 9.81\ \text{m/s}^2$; $R = 0.287\ \text{kJ/(kg K)}$; $1\ \text{mm H}_2\text{O} = 9.81\ \text{Pa}$. For non-standard gas, $\rho = P/(RT)$ ($P$ in kPa, $T$ in K).

### Heads and Bernoulli's equation

$$h_s = \frac{\gamma_w h_w}{\gamma_a}, \qquad h_v = \frac{V_o^2}{2g}, \qquad h = h_s + h_v$$

$$h = \frac{P_2 - P_1}{\gamma_a} + \frac{V_2^2 - V_1^2}{2g}$$

$h_s, h_v, h$ in m of air; $h_w$ in m of water; $V$ in m/s; $P_1, P_2$ gauge pressures in kPa (suction below atmospheric is negative).

![[6.2-09-fan-with-ducts.png|420]]
*Supply fan between a return (suction) duct at section 1 and a supply (discharge) duct at sections 2 and 3; the fan does work $W_{1-2}$ on the air. Agulan L2.3, slide 20.*

### Capacity, power and efficiency

$$Q = AV, \qquad P_{\text{air}} = \gamma_a Q h = Q,\Delta P_t, \qquad P_{\text{brake}} = \frac{P_{\text{air}}}{e_m}, \qquad e_s = e_m,\frac{h_s}{h}$$

$Q$ in $\text{m}^3/\text{s}$ (at outlet); $\Delta P_t$ in kPa; $P_{\text{air}}, P_{\text{brake}}$ in kW; $e_m$ mechanical (total) efficiency; $e_s$ static efficiency.

### Fan laws

| Law | Varied (others constant) | Capacity $Q$ | Pressure $\Delta P$ (or $h_w$) | Power $P$ |
| :---- | :---- | :---- | :---- | :---- |
| 1 | Speed $N$ | $N_2/N_1$ | $(N_2/N_1)^2$ | $(N_2/N_1)^3$ |
| 2 | Wheel diameter $D$ | $(D_2/D_1)^3$ | $(D_2/D_1)^2$ | $(D_2/D_1)^5$ |
| 3 | Gas density $\rho$ | $Q_2 = Q_1$ | $\rho_2/\rho_1$ | $\rho_2/\rho_1$ |

Combined: $Q \propto ND^3$, $\Delta P \propto \rho N^2D^2$, $P \propto \rho N^3D^5$.

> [!tip] Quick fact At fixed speed and size, a fan is a constant-volume machine: changing gas density leaves $Q$ and head in metres of gas unchanged, while manometer pressure and power scale directly with $\rho$.

## 3. Worked answers

**1. Heads, power and efficiencies.** Outlet $900 \times 600\ \text{mm}$, $V_o = 12\ \text{m/s}$, $h_w = 50\ \text{mm H}_2\text{O}$, std air, $e_m = 65\%$.

- $Q = (0.900)(0.600)(12) = \boxed{6.48\ \text{m}^3/\text{s}}$
- $h_s = (1000)(0.050)/1.2 = \boxed{41.67\ \text{m air}}$
- $h_v = 12^2/[2(9.81)] = \boxed{7.34\ \text{m air}}$
- $h = 41.67 + 7.34 = \boxed{49.01\ \text{m air}}$
- $P_{\text{air}} = (0.011772\ \text{kN/m}^3)(6.48\ \text{m}^3/\text{s})(49.01\ \text{m}) = \boxed{3.74\ \text{kW}}$
- $P_{\text{brake}} = 3.738/0.65 = \boxed{5.75\ \text{kW}}$
- $e_s = 0.65(41.67/49.01) = \boxed{55.3\%}$

**2. Total pressure in cm of water (ME Board Oct. 1996).** $V = 7.62\ \text{m/s}$, $h_{s,w} = 2.16\ \text{cm H}_2\text{O}$, $D = 1.22\ \text{m}$ (unused), $P = 99.4\ \text{kPa}$, $T = 30\ ^\circ\text{C}$.

- $h_v = 7.62^2/[2(9.81)] = 2.959\ \text{m air}$
- $\rho = 99.4/[(0.287)(30 + 273)] = 1.143\ \text{kg/m}^3$
- $h_{v,w} = 2.959(1.143/1000)(100) = 0.338\ \text{cm H}_2\text{O}$
- $h_{t,w} = 2.16 + 0.338 = \boxed{2.50\ \text{cm H}_2\text{O}}$

**3. Density change with barometer and temperature (ME Board Apr. 1984).** Std air: $120\ \text{m}^3/\text{s}$, $7.0\ \text{rps}$, $310\ \text{mm H}_2\text{O}$, $620\ \text{kW}$. Same speed at $93\ ^\circ\text{C}$, $735\ \text{mmHg}$.

- $P_2 = 735(101.325/760) = 97.99\ \text{kPa}$
- $\rho_2 = 97.99/[(0.287)(93 + 273)] = 0.9329\ \text{kg/m}^3$
- $\rho_2/\rho_1 = 0.9329/1.2 = 0.7774$
- $P_{\text{brake},2} = 620(0.7774) = \boxed{482\ \text{kW}}$
- $h_{s,2} = 310(0.7774) = \boxed{241\ \text{mm H}_2\text{O}}$

**4. Speed and temperature change (ME Board Apr. 1995).** At $250\ \text{rpm}$, $21\ ^\circ\text{C}$: $500\ \text{m}^3/\text{min}$, $2.54\ \text{cm H}_2\text{O}$,[^1] $3.6\ \text{kW}$. Changed to $305\ \text{rpm}$, $65\ ^\circ\text{C}$ (same pressure).

- $P_{305} = 3.6(305/250)^3 = 6.537\ \text{kW}$
- $\rho_2/\rho_1 = (21 + 273)/(65 + 273) = 294/338 = 0.8698$
- $P_2 = 6.537(0.8698) = \boxed{5.69\ \text{kW}}$ (ALCO prints $5.68\ \text{kW}$)

**5. Fan efficiency with signed readings (ME Board Oct. 1994).** Inlet: $6.3\ \text{m/s}$, $-2.5\ \text{cm H}_2\text{O}$. Outlet: $11.25\ \text{m/s}$, $+7.62\ \text{cm H}_2\text{O}$. $\rho_a = 1.20\ \text{kg/m}^3$, $Q = 9.45\ \text{m}^3/\text{s}$, $P_{\text{brake}} = 13.75\ \text{kW}$.

- $h_s = [0.0762 - (-0.025)](http://1000/1.20) = 84.33\ \text{m air}$
- $h_v = (11.25^2 - 6.3^2)/[2(9.81)] = 4.428\ \text{m air}$
- $h = 84.33 + 4.428 = 88.76\ \text{m air}$
- $P_{\text{air}} = (1.20 \times 0.00981)(9.45)(88.76) = 9.874\ \text{kW}$
- $e_m = 9.874/13.75 = \boxed{71.8\%}$

**6. Static efficiency with two duct sizes (ME Board Oct. 1997).** $Q = 1.42\ \text{m}^3/\text{s}$, $h_w = 2.54\ \text{cm H}_2\text{O}$, $D_1 = 300\ \text{mm}$, $D_2 = 275\ \text{mm}$, $e_m = 70\%$, $25\ ^\circ\text{C}$, $760\ \text{mmHg}$.

- $\rho = 101.325/[(0.287)(25 + 273)] = 1.185\ \text{kg/m}^3$
- $h_s = (0.0254)(1000/1.185) = 21.44\ \text{m air}$
- $V_1 = 1.42/[(\pi/4)(0.300)^2] = 20.09\ \text{m/s}$, $V_2 = 1.42/[(\pi/4)(0.275)^2] = 23.91\ \text{m/s}$
- $h_v = (23.91^2 - 20.09^2)/[2(9.81)] = 8.56\ \text{m air}$
- $h = 21.44 + 8.56 = 30.00\ \text{m air}$
- $e_s = 0.70(21.44/30.00) = \boxed{50.0\%}$[^2]

## 4. Traps

1. **Mixing $\gamma_w$ and $\rho_a$ units:** Use $1000/1.2$ or $9.81/0.011772$ (both give $833.3$), never $9.81/1.2$.
2. **Manometer units in $h_s$:** Convert $h_w$ from mm or cm into **metres** of water before applying $h_s = \gamma_w h_w/\gamma_a$.
3. **Specific weight vs. density in power:** $P_{\text{air}} = \gamma_a Q h$ needs $\gamma_a$ in $\text{kN/m}^3$ ($0.011772$ for std air). If a problem calls $1.20\ \text{kg/m}^3$ "specific weight", treat it as $\rho$ and multiply by $0.00981$.
4. **$833.3$ applies to standard air only:** When barometer or temperature is given, compute $\rho = P/(RT)$ with $P$ in kPa ($\text{mmHg} \times 101.325/760$) and $T$ in K.
5. **Celsius ratio in the density law:** For hot gas at constant pressure, $\rho_2/\rho_1 = T_1/T_2$ uses kelvin, never Celsius.
6. **Suction sign:** An inlet reading below atmospheric is negative ($P_1 < 0$), so $P_2 - P_1$ adds the magnitudes. Dropping the sign cuts head and power roughly in half.
7. **Two duct diameters:** Use $h_v = (V_2^2 - V_1^2)/(2g)$, not $V_o^2/(2g)$.
8. **Air head vs. water head:** $V^2/(2g)$ is metres of air; multiply by $\rho_a/\rho_w$ before adding to a water manometer reading.
9. **Static vs. mechanical efficiency:** $e_s = e_m(h_s/h)$ is always less than $e_m$. When only $e_s$ is given, divide static air power ($Q,\Delta P_s$) by $e_s$ (velocity head is not needed). ALCO's "fan efficiency" and "total fan mechanical efficiency" both mean $e_m$.
10. **Fan law exponents and cold starts:** Speed: $1, 2, 3$; diameter: $3, 2, 5$; density: $Q$ fixed, $\Delta P$ and $P$ linear. Size an ID fan motor for cold-air startup, not only hot flue gas.
11. **Classification pairs:** Blower has resistance on discharge, exhauster on inlet; tubeaxial and vaneaxial both sit in a cylinder, and only vaneaxial has guide vanes.

[^1]: ALCO No. 14 prints "254 cm of water", a misprint for 2.54 cm; pressure does not enter the power calculation.

[^2]: ALCO No. 2 rounds $\rho$ to $1.18\ \text{kg/m}^3$ and prints 50.113% (choice A: 50.11%); exact $\rho = 1.185\ \text{kg/m}^3$ gives 50.0%.
