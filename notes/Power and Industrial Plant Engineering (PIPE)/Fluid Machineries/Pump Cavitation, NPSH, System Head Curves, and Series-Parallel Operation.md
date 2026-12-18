---
type: reading-pack
area: "Power and Industrial Plant Engineering"
subject: Fluid Machineries
topic: "Pumps"
subtopic:
  - "NPSH, cavitation & suction"
  - "Centrifugal pumps"
  - "Series & parallel pump operation"
concepts:
  - "cavitation"
  - "vapor pressure"
  - "NPSHA"
  - "NPSHR"
  - "suction specific speed"
  - "Thoma cavitation number"
  - "system head curve"
  - "operating point"
  - "flow control"
  - "pumps in series"
  - "pumps in parallel"
sources:
  - "[[Pumps]]"
  - "[[Turbomachinery Fundamentals]]"
  - "[[Positive Displacement Pumps]]"
  - "[[Condensers, Cooling Towers and Feedwater Pumps]]"
  - "day-6-Industrial-Plant.pdf (PIPE Day 6 review notes)"
status: unread
board-subject: PIPE
tags:
  - reading-pack
  - pipe
  - fluid-machineries
  - pumps
  - cavitation
  - npsh
needs:
  - "[[Pumps]]"
---

# Pump Cavitation, NPSH, System Head Curves, and Series-Parallel Operation

> [!abstract] Overview
> A centrifugal pump does not operate in isolation. Its suction piping decides whether the liquid stays liquid or flashes into destructive vapor bubbles at the impeller eye, and its discharge piping decides where along the $H$--$Q$ curve the machine settles. This pack builds directly on [[Pumps]] and [[Turbomachinery Fundamentals]] to cover cavitation physics, suction-flange and tank-based $\text{NPSH}_A$ calculations, speed and altitude scaling of $\text{NPSH}_R$, system head curves, throttling versus variable-frequency drive (VFD) flow control, and identical or dissimilar pumps operated in series and in parallel.

**Sources.** Drawn from the vault's Fluid Machineries and Power Plant packs ([[Pumps]], [[Turbomachinery Fundamentals]], [[Positive Displacement Pumps]], and [[Condensers, Cooling Towers and Feedwater Pumps]]) together with the PIPE Day 6 Industrial Plant review notes (`day-6-Industrial-Plant.pdf`, p. 1) and standard water saturation properties (Cengel and Boles, Table A-4, IAPWS-IF97).

**How to read this pack.** Sections 1 to 3 handle the suction side (cavitation, $\text{NPSH}_A$, $\text{NPSH}_R$, suction specific speed, and altitude). Sections 4 and 5 handle the discharge side and flow control (system curves, operating point, throttling, and VFDs). Sections 6 and 7 combine multiple pumps in series and parallel, including dissimilar units and single-pump runout. Work through the seven examples with a calculator, then test yourself on the seven self-checks in Section 8 and keep the Board-Exam Solving Guide ready for timed drills.

**Assumed background.** You should already be comfortable with total dynamic head (TDH), pump hydraulic and brake power, basic pump characteristic curves, and the affinity laws from [[Pumps]] and [[Turbomachinery Fundamentals]]. Where those packs introduce a formula or symbol (such as $z_s$ positive for flooded suction and negative for suction lift, or $H_{\text{sys}} = H_{\text{static}} + K Q^2$), this pack keeps the exact same notation and extends it to full plant and board-exam problems.

## 1. Cavitation physics and the 3% head-drop criterion

Before writing any suction-head formula, trace a water parcel from the supply tank into a running centrifugal pump. As the parcel climbs or accelerates through the suction pipe, wall friction and elevation consume static pressure. Just before the impeller vane leading edges, the flow turns sharply into the rotating eye and accelerates locally around the vane noses. That spot near the impeller eye is the lowest-pressure point in the entire pumping system.

If the absolute static pressure at the impeller eye falls to or below the liquid's vapor pressure $P_v$ at the pumping temperature, the liquid boils locally at ambient temperature. Vapor bubbles form in the eye, travel a few centimeters along the vane passage into the high-pressure region created by the rotating impeller, and implode violently back into liquid. Each implosion sends a microscopic liquid jet and a high-pressure shock wave against the metal surface. In the plant, operators hear a steady crackling sound like gravel or marbles rattling inside the casing, discharge pressure fluctuates, head and efficiency drop, and prolonged running pits the impeller metal into a rough sponge-like texture.

> [!info] Definition: Cavitation
> **Cavitation** is the formation of vapor cavities in the low-pressure suction zone of a pump when local absolute pressure drops to or below the liquid's vapor pressure $P_v$, followed by the rapid collapse of those cavities as the flow enters higher-pressure zones inside the impeller.[^1]

> [!tip] Quick fact
> Cavitation is a **boiling** failure caused by low absolute pressure, not an air leak. Air entrained through a loose stuffing box causes noise and head loss, but it does not implode with the metallic pitting damage of collapsing vapor bubbles.

Manufacturers cannot easily place a pressure transducer on a spinning vane tip inside every commercial pump. Instead, the Hydraulic Institute (HI) and ISO 9906 define the pump's cavitation limit through a standardized test at constant speed $N$ and constant flow rate $Q$: the test engineer gradually lowers the suction pressure (reducing $\text{NPSH}_A$) until the pump's total dynamic head drops by **3%** below its non-cavitating baseline $H_0$. That suction head is published on the pump curve as $\text{NPSH}_R$ (more precisely $\text{NPSH}_{3\%}$).

![[pump-cav-01-pressure-profile-impeller.webp|560]]
*Figure 1. (a) Absolute pressure head along the suction pipe, impeller eye, vane passage, and volute for safe and cavitating operation. (b) Standardized 3% head-drop test defining $\text{NPSH}_R = \text{NPSH}_{3\%}$ at constant speed and flow.*

Notice one practical consequence of Figure 1(b): at $\text{NPSH}_A = \text{NPSH}_R$, cavitation is **already underway** inside the impeller enough to knock 3% off the head. Vapor bubbles actually begin forming at a higher suction head called incipient cavitation ($\text{NPSH}_i$). For continuous plant service, engineers therefore maintain a positive safety margin ($\text{NPSH}_A > \text{NPSH}_R$) rather than running right on the 3% line.

### Vapor pressure of water and why hot water destroys suction lift

Because cavitation starts when $P_{\text{abs}} \leq P_v$, the pumping temperature sets how much atmospheric pressure head is available to push liquid into the eye. Atmospheric pressure at sea level is $P_{\text{atm}} = 101.325\text{ kPa}$, which supports a $10.33\text{ m}$ column of cold water only if the water had zero vapor pressure. Subtracting $P_v/\gamma$ leaves the theoretical maximum suction lift in an ideal frictionless pipe with zero $\text{NPSH}_R$:

$$z_{\text{lift, max, ideal}} = \frac{P_{\text{atm}} - P_v}{\gamma}$$

| Temperature ($^\circ\text{C}$) | Vapor pressure $P_v$ (kPa) | Density $\rho$ ($\text{kg/m}^3$) | Specific weight $\gamma$ ($\text{kN/m}^3$) | Vapor head $P_v/\gamma$ (m) | Ideal max lift $(P_{\text{atm}} - P_v)/\gamma$ (m) |
|---:|---:|---:|---:|---:|---:|
| 0 | 0.611 | 999.8 | 9.808 | 0.062 | 10.27 |
| 10 | 1.228 | 999.7 | 9.807 | 0.125 | 10.21 |
| 20 | 2.339 | 998.2 | 9.792 | 0.239 | 10.11 |
| 30 | 4.247 | 995.6 | 9.767 | 0.435 | 9.94 |
| 40 | 7.385 | 992.2 | 9.733 | 0.759 | 9.65 |
| 50 | 12.352 | 988.0 | 9.692 | 1.274 | 9.18 |
| 60 | 19.947 | 983.2 | 9.645 | 2.068 | 8.44 |
| 70 | 31.202 | 977.8 | 9.592 | 3.253 | 7.31 |
| 80 | 47.416 | 971.8 | 9.533 | 4.974 | 5.66 |
| 90 | 70.183 | 965.3 | 9.470 | 7.411 | 3.29 |
| 100 | 101.42 | 958.4 | 9.402 | 10.787 | $-0.01$ |

*Table 1. Water vapor pressure, specific weight (using $g = 9.81\text{ m/s}^2$), vapor head, and ideal sea-level suction lift from $0^\circ\text{C}$ to $100^\circ\text{C}$.[^2]*

Look at the jump between $20^\circ\text{C}$ and $80^\circ\text{C}$: vapor head rises more than twentyfold, from $0.24\text{ m}$ to $4.97\text{ m}$. At $100^\circ\text{C}$, $P_v$ equals atmospheric pressure, so an open-tank pump cannot lift water at all; the tank must sit above the pump centerline (flooded suction) to provide any $\text{NPSH}_A$.

## 2. Net Positive Suction Head Available ($\text{NPSH}_A$) and suction layouts

As introduced in [[Pumps]], **Net Positive Suction Head Available** ($\text{NPSH}_A$) is a property of the **installation** (tank pressure, elevation, fluid temperature, and suction piping), not the pump itself. It measures the total absolute head at the pump suction flange centerline above the liquid's vapor pressure head.

There are two equivalent ways to compute $\text{NPSH}_A$, depending on whether the problem gives you **suction-flange gauge readings** or **source-tank conditions**.

### Form A: Suction-flange (test-stand or field gauge) equation

When you measure static pressure at the suction flange, total head above vapor pressure includes the kinetic energy (velocity head) entering the eye:

$$\text{NPSH}_A = \frac{P_{s,\text{abs}} - P_v}{\gamma} + \frac{V_s^2}{2g}$$

where $P_{s,\text{abs}}$ is the absolute static pressure **corrected to the pump impeller centerline**, $P_v$ is the vapor pressure at pumping temperature, $\gamma = \rho g$ is the liquid specific weight, and $V_s = Q / A_s$ is the average velocity in the suction nozzle.

If the suction gauge is mounted at an elevation $\Delta z_g$ above the pump centerline (and the gauge line is filled with the pumped liquid), the static pressure at the centerline is higher than at the gauge by $\gamma \Delta z_g$:

$$P_{s,\text{abs}}(\text{CL}) = P_{\text{atm}} + P_{s,\text{gauge}} + \gamma \Delta z_g$$

Watch the sign of $P_{s,\text{gauge}}$: a vacuum reading of $28\text{ kPa}$ vacuum means $P_{s,\text{gauge}} = -28\text{ kPa}$.

### Form B: Source-tank (design) equation

Applying the energy equation from the free surface of the supply tank (station 0, where $V_0 \approx 0$) to the pump suction flange (station $s$) gives:

$$\frac{P_0}{\gamma} + z_s = \frac{P_{s,\text{abs}}}{\gamma} + \frac{V_s^2}{2g} + h_{f,s}$$

Substituting $\frac{P_{s,\text{abs}}}{\gamma} + \frac{V_s^2}{2g} = \frac{P_0}{\gamma} + z_s - h_{f,s}$ directly into Form A eliminates $V_s^2/(2g)$ cleanly:

$$\text{NPSH}_A = \frac{P_0 - P_v}{\gamma} + z_s - h_{f,s}$$

where:
- $P_0$ is the absolute pressure on the liquid surface in the supply tank ($P_0 = P_{\text{atm}}$ for an open tank),
- $z_s = z_0 - z_{\text{CL}}$ is the static elevation of the liquid surface relative to the pump centerline ($z_s > 0$ for flooded suction, $z_s < 0$ for suction lift), and
- $h_{f,s}$ is the total head loss in the suction line (pipe friction plus entrance, foot valve, strainer, elbow, and reducer losses).

> [!tip] Quick fact
> Why does $V_s^2/(2g)$ appear in the suction-flange equation but vanish in the tank equation? Because the tank equation uses total head at the quiet liquid surface ($V_0 = 0$), which already accounts for the static pressure converted into velocity head as the fluid accelerates into the suction pipe. Do **not** add $V_s^2/(2g)$ to the tank equation, and do **not** drop it from the flange equation.

![[pump-cav-02-npsh-suction-configs.webp|580]]
*Figure 2. The three standard plant suction arrangements and their $\text{NPSH}_A$ expressions: (a) open-tank suction lift, (b) open-tank flooded suction, and (c) elevated closed vessel containing saturated liquid ($P_0 = P_v$).*

### Special plant cases of $\text{NPSH}_A$

1. **Boiling or saturated closed vessels (deaerators, condenser hotwells, LPG tanks).** Inside a deaerator or steam condenser hotwell (see [[Condensers, Cooling Towers and Feedwater Pumps]]), the liquid sits in thermodynamic equilibrium with its own vapor, so $P_0 = P_v$. The pressure term $(P_0 - P_v)/\gamma$ drops to zero regardless of how high the vessel pressure is, leaving:
   $$\text{NPSH}_A = z_s - h_{f,s}$$
   Every meter of available suction head must come from static elevation $z_s$ above the pump centerline. That is why deaerators sit high on the power-plant superstructure and condensate pumps sit in deep vertical cans below the condenser hotwell.
2. **Reciprocating positive-displacement pumps.** As covered in [[Positive Displacement Pumps]], pulsating piston flow accelerates and decelerates the entire liquid column in the suction pipe on every stroke. That inertial drop adds an **acceleration head** $h_{a,s}$ to the losses:
   $$\text{NPSH}_A = \frac{P_0 - P_v}{\gamma} + z_s - h_{f,s} - h_{a,s}$$
   Centrifugal pumps have steady suction flow, so $h_{a,s} = 0$.
3. **Design safety margins.** Because $\text{NPSH}_R$ represents a 3% head drop, plant design standards typically require a margin ratio $\text{NPSH}_A / \text{NPSH}_R \geq 1.1\text{ to }1.3$ or a minimum additive margin of $0.6\text{ to }1.5\text{ m}$ (stricter for high-energy boiler feed pumps).

> [!example] Worked Example 1: Suction-flange gauge, datum correction, and temperature rise
> A centrifugal pump delivers $Q = 0.045\text{ m}^3/\text{s}$ of water through a $150\text{ mm}$ ID suction pipe at sea level ($P_{\text{atm}} = 101.325\text{ kPa}$). A vacuum gauge mounted $0.40\text{ m}$ above the pump centerline reads $28.0\text{ kPa}$ vacuum (the gauge line is water-filled). The pump manufacturer specifies $\text{NPSH}_R = 4.2\text{ m}$ at this flow rate.
> 1. Calculate $\text{NPSH}_A$ and the cavitation margin when pumping water at $30^\circ\text{C}$ ($\rho = 995.6\text{ kg/m}^3$, $P_v = 4.247\text{ kPa}$).
> 2. If a process upset raises the water temperature to $80^\circ\text{C}$ ($\rho = 971.8\text{ kg/m}^3$, $P_v = 47.416\text{ kPa}$) at the same gauge reading and flow rate, will the pump cavitate?
>
> **Solution.**
> First compute the suction pipe area, velocity, and velocity head (independent of temperature):
> $$A_s = \frac{\pi D_s^2}{4} = \frac{\pi (0.150\text{ m})^2}{4} = 0.017671\text{ m}^2$$
> $$V_s = \frac{Q}{A_s} = \frac{0.045\text{ m}^3/\text{s}}{0.017671\text{ m}^2} = 2.5465\text{ m/s}$$
> $$\frac{V_s^2}{2g} = \frac{(2.5465\text{ m/s})^2}{2(9.81\text{ m/s}^2)} = 0.3305\text{ m}$$
>
> **Part 1 (Water at $30^\circ\text{C}$):**
> Specific weight is $\gamma = \rho g = (995.6)(9.81)/1000 = 9.7668\text{ kN/m}^3$.
> Correct the gauge reading down to the pump centerline ($\Delta z_g = +0.40\text{ m}$, $P_{s,\text{gauge}} = -28.0\text{ kPa}$):
> $$P_{s,\text{abs}}(\text{CL}) = 101.325 - 28.0 + (9.7668)(0.40) = 77.232\text{ kPa}$$
> Apply the suction-flange equation:
> $$\text{NPSH}_A = \frac{77.232 - 4.247}{9.7668} + 0.3305 = 7.4728 + 0.3305 = 7.803\text{ m}$$
> Margin: $\text{NPSH}_A - \text{NPSH}_R = 7.803 - 4.20 = 3.60\text{ m}$ (ratio $7.803 / 4.20 = 1.86$). The pump operates safely.
>
> **Part 2 (Water at $80^\circ\text{C}$):**
> Specific weight drops to $\gamma = (971.8)(9.81)/1000 = 9.5334\text{ kN/m}^3$.
> $$P_{s,\text{abs}}(\text{CL}) = 101.325 - 28.0 + (9.5334)(0.40) = 77.138\text{ kPa}$$
> $$\text{NPSH}_A = \frac{77.138 - 47.416}{9.5334} + 0.3305 = 3.1177 + 0.3305 = 3.448\text{ m}$$
> Because $\text{NPSH}_A = 3.45\text{ m} < \text{NPSH}_R = 4.20\text{ m}$, the pump **will cavitate**.
>
> > [!success] Answer
> > At $30^\circ\text{C}$, $\text{NPSH}_A = \mathbf{7.80\text{ m}}$ (safe, margin $3.60\text{ m}$). At $80^\circ\text{C}$, $\text{NPSH}_A = \mathbf{3.45\text{ m}} < 4.20\text{ m}$, so the pump **cavitates**.

> [!example] Worked Example 2: Minimum deaerator elevation for a boiler feed pump
> A boiler feed pump draws saturated water at $150^\circ\text{C}$ from a deaerator storage tank. Suction piping friction and minor losses total $h_{f,s} = 1.35\text{ m}$ at rated flow, and the pump requires $\text{NPSH}_R = 5.50\text{ m}$. Plant standards mandate that $\text{NPSH}_A$ satisfy both an additive margin of $1.50\text{ m}$ ($\text{NPSH}_A \geq \text{NPSH}_R + 1.50\text{ m}$) and a margin ratio of $1.30$ ($\text{NPSH}_A \geq 1.30\,\text{NPSH}_R$). Find the minimum required elevation $z_{s,\min}$ of the deaerator lowest water level above the pump centerline.
>
> **Solution.**
> First determine the governing required $\text{NPSH}_A$:
> $$\text{Additive criterion: } \text{NPSH}_R + 1.50 = 5.50 + 1.50 = 7.00\text{ m}$$
> $$\text{Ratio criterion: } 1.30\,\text{NPSH}_R = 1.30(5.50) = 7.15\text{ m}$$
> The stricter (larger) requirement governs: $\text{NPSH}_{A,\text{req}} = 7.15\text{ m}$.
>
> Because the water in the deaerator is saturated, $P_0 = P_v$, so $(P_0 - P_v)/\gamma = 0$ and the tank equation reduces to $\text{NPSH}_A = z_s - h_{f,s}$:
> $$z_{s,\min} = \text{NPSH}_{A,\text{req}} + h_{f,s} = 7.15 + 1.35 = 8.50\text{ m}$$
> Notice that we never even needed to look up $P_v$ at $150^\circ\text{C}$ ($476\text{ kPa}$): the steam blanket above the water sits at that exact same pressure and cancels $P_v$ completely.
>
> > [!success] Answer
> > The deaerator lowest water level must be at least $\mathbf{8.50\text{ m}}$ above the boiler feed pump centerline.

## 3. $\text{NPSH}_R$, Thoma cavitation number, suction specific speed, and altitude

While $\text{NPSH}_A$ belongs to the piping system, **Net Positive Suction Head Required** ($\text{NPSH}_R$) belongs to the **pump impeller**. As flow rate $Q$ increases, fluid enters the impeller eye at higher velocity ($V \propto Q$), so the local pressure dip around the vane leading edges deepens roughly with $Q^2$. Meanwhile, suction pipe friction $h_{f,s}$ also grows with $Q^2$ and pulls $\text{NPSH}_A$ downward.

The two curves therefore move in opposite directions and cross at a maximum cavitation-free flow rate $Q_{\max}$. Running a pump beyond that intersection drives it into cavitation.

![[pump-cav-03-npsha-npshr-intersection.webp|520]]
*Figure 3. $\text{NPSH}_A(Q)$ decreases with suction friction while $\text{NPSH}_R(Q)$ rises with flow rate. Increasing pump speed from $N_1$ to $N_2 = 1.3\,N_1$ raises $\text{NPSH}_R$ as $N^2$, shrinking the maximum cavitation-free flow rate from $Q_{\max,1}$ down to $Q_{\max,2}$.*

### Scaling $\text{NPSH}_R$ with speed and dimensionless cavitation parameters

From dynamic similarity (derived in [[Turbomachinery Fundamentals]]), the pressure drop inside the impeller eye scales with the square of the tip speed, just like total dynamic head $H$:

$$\frac{\text{NPSH}_{R2}}{\text{NPSH}_{R1}} = \left(\frac{N_2}{N_1}\right)^2 \left(\frac{D_2}{D_1}\right)^2$$

For a fixed impeller diameter ($D_2 = D_1$) whose speed increases by $20\%$, $\text{NPSH}_R$ jumps by $1.20^2 = 1.44$ (a 44% increase). That is why speeding up an existing pump with a VFD or a faster motor often triggers cavitation even when the old setup ran quietly.

Two standard dimensionless numbers characterize cavitation resistance across pump designs:

1. **Thoma cavitation number ($\sigma$):**
   $$\sigma = \frac{\text{NPSH}_A}{H}, \qquad \sigma_c = \frac{\text{NPSH}_R}{H}$$
   Safe operation requires $\sigma > \sigma_c$. Because both $\text{NPSH}_R$ and $H$ scale with $N^2$, $\sigma_c$ stays approximately constant along a homologous operating point as speed changes.

2. **Suction specific speed ($S$ or $N_{ss}$):**
   $$S = \frac{N \sqrt{Q_{\text{eye}}}}{\text{NPSH}_R^{3/4}}$$
   In US customary board and Hydraulic Institute units ($N$ in rpm, $Q_{\text{eye}}$ in gpm **per impeller eye**, $\text{NPSH}_R$ in ft), well-designed commercial centrifugal pumps have $S$ around $8000\text{ to }11{,}000$. Values above $11{,}000$ indicate a wide-eye impeller that lowers $\text{NPSH}_R$ at BEP but narrows the stable operating window due to suction recirculation at part load. To convert to the dimensionless SI form ($\omega\text{ in rad/s}$, $Q\text{ in m}^3/\text{s}$, $g\,\text{NPSH}_R\text{ in m}^2/\text{s}^2$), divide the US value by $2734$ (or multiply the dimensionless value by $2734$ to get US units).

> [!tip] Quick fact
> For a **double-suction** impeller, total pump flow $Q$ splits evenly between two opposing eyes, so $Q_{\text{eye}} = Q / 2$. At the same speed $N$ and suction specific speed $S$, switching from single-suction to double-suction cuts $\text{NPSH}_R$ by a factor of $(1/2)^{2/3} = 0.630$ (a 37% reduction).

### Altitude penalty and six field remedies for cavitation

At high-elevation sites (mountain mines, highland water districts, geothermal plants), lower barometric pressure directly strips away $\text{NPSH}_A$. Roughly speaking, atmospheric pressure drops by about $1.0\text{ to }1.2\text{ m}$ of water head for every $1000\text{ m}$ of elevation gain.

When a pump cavitates in service, you can fix it from either side of the inequality $\text{NPSH}_A > \text{NPSH}_R$:
- **Raise $\text{NPSH}_A$ (installation fixes):** lower the pump or raise the supply tank liquid level (increase $z_s$); enlarge the suction pipe diameter, shorten the run, and remove unnecessary elbows, strainers, or partially closed suction valves (cut $h_{f,s}$); cool the liquid or subcool condensate before the suction nozzle (lower $P_v$); pressurize a closed supply tank if process allows (raise $P_0$).
- **Lower $\text{NPSH}_R$ (pump fixes):** slow the pump down ($\text{NPSH}_R \propto N^2$); throttle the **discharge** valve to move left to a lower flow rate $Q$ (never throttle the suction valve!); switch to a double-suction first stage or add an axial inducer ahead of the impeller eye; install a low-speed booster pump upstream.

> [!example] Worked Example 3: Speed scaling, high-altitude installation, and double-suction redesign
> A single-suction centrifugal pump runs at $N_1 = 1750\text{ rpm}$, delivering $Q_1 = 1200\text{ gpm}$ against $H_1 = 160\text{ ft}$ with $\text{NPSH}_{R1} = 18.0\text{ ft}$.
> 1. Compute its critical Thoma cavitation number $\sigma_c$ and US suction specific speed $S$.
> 2. If the pump is sped up to $N_2 = 2100\text{ rpm}$, find the new $Q_2$, $H_2$, and $\text{NPSH}_{R2}$ (in ft and m).
> 3. The $2100\text{ rpm}$ pump is to be installed at a highland site at $1200\text{ m}$ altitude ($P_{\text{atm}} = 87.72\text{ kPa}$), pumping $25^\circ\text{C}$ water ($\rho = 997.0\text{ kg/m}^3$, $P_v = 3.169\text{ kPa}$) from an open tank with suction loss $h_{f,s} = 1.10\text{ m}$ and a required $1.00\text{ m}$ safety margin. Find the minimum static suction head $z_{s,\min}$. Can it use a suction lift?
> 4. If replaced by a double-suction pump running at $N_2 = 2100\text{ rpm}$ and $Q_2 = 1440\text{ gpm}$ with a design limit of $S = 9000$ (US), what is the new $\text{NPSH}_R$?
>
> **Solution.**
> **Part 1:**
> $$\sigma_c = \frac{\text{NPSH}_{R1}}{H_1} = \frac{18.0}{160} = 0.1125$$
> $$S = \frac{N_1 \sqrt{Q_1}}{\text{NPSH}_{R1}^{3/4}} = \frac{1750 \sqrt{1200}}{(18.0)^{0.75}} = \frac{60{,}621.8}{8.7389} = 6937\text{ (US)}$$
>
> **Part 2:** Speed ratio $r = N_2 / N_1 = 2100 / 1750 = 1.20$.
> $$Q_2 = r Q_1 = 1.20(1200) = 1440\text{ gpm}$$
> $$H_2 = r^2 H_1 = (1.20)^2(160) = 230.4\text{ ft}$$
> $$\text{NPSH}_{R2} = r^2\,\text{NPSH}_{R1} = (1.20)^2(18.0) = 25.92\text{ ft} = 25.92 \times 0.3048 = 7.900\text{ m}$$
>
> **Part 3:** At $25^\circ\text{C}$, $\gamma = (997.0)(9.81)/1000 = 9.7806\text{ kN/m}^3$.
> Available atmospheric head above vapor pressure at $1200\text{ m}$ altitude:
> $$\frac{P_{\text{atm}} - P_v}{\gamma} = \frac{87.72 - 3.169}{9.7806} = 8.645\text{ m}$$
> Required $\text{NPSH}_A$ with the $1.00\text{ m}$ margin:
> $$\text{NPSH}_{A,\text{req}} = 7.900 + 1.00 = 8.900\text{ m}$$
> Solve $\text{NPSH}_A = (P_{\text{atm}} - P_v)/\gamma + z_s - h_{f,s}$ for $z_{s,\min}$:
> $$z_{s,\min} = 8.900 - 8.645 + 1.10 = +1.355\text{ m}$$
> Because $z_{s,\min}$ is **positive**, a suction lift is impossible; the tank water level must sit at least $1.36\text{ m}$ above the pump centerline (flooded suction).
>
> **Part 4:** For a double-suction impeller, flow per eye is $Q_{\text{eye}} = 1440 / 2 = 720\text{ gpm}$. Rearranging $S = N\sqrt{Q_{\text{eye}}}/\text{NPSH}_R^{3/4}$:
> $$\text{NPSH}_{R,\text{ds}} = \left(\frac{N_2 \sqrt{Q_{\text{eye}}}}{S}\right)^{4/3} = \left(\frac{2100 \sqrt{720}}{9000}\right)^{4/3} = (6.26099)^{4/3} = 11.54\text{ ft} = 3.52\text{ m}$$
> Switching to double-suction cuts $\text{NPSH}_R$ by more than half and restores comfortable suction margin.
>
> > [!success] Answer
> > (1) $\sigma_c = \mathbf{0.1125}$, $S = \mathbf{6937\text{ (US)}}$. (2) $Q_2 = \mathbf{1440\text{ gpm}}$, $H_2 = \mathbf{230.4\text{ ft}}$, $\text{NPSH}_{R2} = \mathbf{25.92\text{ ft}\ (7.90\text{ m})}$. (3) $z_{s,\min} = \mathbf{+1.36\text{ m}}$ (flooded suction required; no lift). (4) Double-suction $\text{NPSH}_R = \mathbf{11.54\text{ ft}\ (3.52\text{ m})}$.

## 4. System head curves, operating point, and operating envelope

A pump curve $H_p(Q)$ tells you what head the pump **can supply** at each flow rate. The **system head curve** $H_{\text{sys}}(Q)$ tells you what head the piping network **demands** to push that flow rate from the source tank (station 1) to the destination tank (station 2). Writing the steady-flow energy equation from liquid surface 1 to liquid surface 2 (where both tank velocities are negligible):

$$H_{\text{sys}}(Q) = \underbrace{(z_2 - z_1) + \frac{P_2 - P_1}{\gamma}}_{H_{\text{static, tot}}} + \underbrace{\left(f\frac{L}{D} + \sum K_L\right)\frac{8}{\pi^2 g D^4}}_{K_{\text{sys}}}\,Q^2$$

Every system head curve has two physically distinct parts:
1. **Total static head ($H_{\text{static, tot}}$):** the elevation lift $(z_2 - z_1)$ plus any pressure-head difference $(P_2 - P_1)/\gamma$ when pumping into a pressurized boiler drum, hydro-pneumatic tank, or process vessel. It is independent of flow rate and sets the y-intercept at $Q = 0$.
2. **Dynamic (friction) head ($K_{\text{sys}} Q^2$):** pipe wall friction plus minor losses through valves, elbows, heat exchangers, and entrance/exit fittings. For turbulent flow where friction factor $f$ is nearly constant, this term rises as a parabola in $Q^2$.

### Steep vs. flat systems and the operating point

The pump and system must satisfy both curves at the same time: the pump delivers the exact flow rate $Q_{\text{op}}$ where the head it supplies equals the head the system demands ($H_p(Q_{\text{op}}) = H_{\text{sys}}(Q_{\text{op}})$). That intersection is the **operating point** (or duty point).

- A **friction-dominated (steep) system** (long pipelines, closed chilled-water loops where $z_2 = z_1$ and $P_2 = P_1$) has $H_{\text{static}} \approx 0$ and a large $K_{\text{sys}}$.
- A **static-dominated (flat) system** (lifting water up a high-rise riser through wide pipes, or feeding a high-pressure boiler drum) has a large $H_{\text{static}}$ and a small $K_{\text{sys}}$.

![[pump-cav-04-system-curve-operating-point.webp|540]]
*Figure 4. Pump $H$--$Q$ and efficiency curves overlaid with a design system curve (landing inside the Preferred Operating Region near BEP) and an unthrottled flat system curve (pushing the pump into the runout zone).*

A well-matched pump operates near its **Best Efficiency Point (BEP)**, ideally inside the Hydraulic Institute **Preferred Operating Region (POR)** of **70% to 120% of BEP flow**. Straying far to either side damages the machine:
- **Far left (near shutoff head $H_0$):** radial shaft loads spike in single-volute casings, internal recirculation heats the trapped liquid until it flashes into steam, and shaft deflection wears mechanical seals and bearings. Boiler feed pumps prevent dead-heading at low steam load by opening an automatic **minimum-flow recirculation line** back to the deaerator (see [[Condensers, Cooling Towers and Feedwater Pumps]]).
- **Far right (runout):** if actual system friction turns out lower than the over-conservative design estimate, the pump slides right along its curve to excess flow. Efficiency drops sharply, $\text{NPSH}_R$ rises steeply (triggering cavitation), and for radial centrifugal pumps whose brake power rises with $Q$, the motor overloads and trips.

> [!tip] Quick fact
> Pipe aging (scale buildup and corrosion) increases roughness, shrinks the effective diameter $D$, and raises $K_{\text{sys}}$. Over years of service, the system curve swings steeper and moves the operating point to the **left** (lower flow, higher head).

> [!example] Worked Example 4: Building a system head curve and finding the operating point
> A centrifugal pump transfers $20^\circ\text{C}$ water ($\gamma = 9.792\text{ kN/m}^3$) from an open sump ($z_1 = 0\text{ m}$, $P_1 = 0\text{ kPa gauge}$) into a pressurized process tank ($z_2 = 18.0\text{ m}$, $P_2 = 80.0\text{ kPa gauge}$) through $L = 220\text{ m}$ of $D = 150\text{ mm}$ steel pipe with friction factor $f = 0.020$ and minor loss sum $\sum K_L = 6.5$. The pump head curve is $H_p = 52.0 - 3800\,Q^2$ ($H_p$ in m, $Q$ in $\text{m}^3/\text{s}$), and pump efficiency at the duty point is $\eta_p = 78\%$. Find the system curve equation, operating flow rate $Q_{\text{op}}$, operating head $H_{\text{op}}$, water power $P_w$, and brake power $P_b$.
>
> **Solution.**
> Compute the total static head (elevation plus pressure head):
> $$H_{\text{static, tot}} = (z_2 - z_1) + \frac{P_2 - P_1}{\gamma} = 18.0 + \frac{80.0}{9.792} = 18.0 + 8.170 = 26.170\text{ m}$$
> Compute the total resistance factor and system coefficient $K_{\text{sys}}$:
> $$f\frac{L}{D} + \sum K_L = (0.020)\frac{220}{0.150} + 6.5 = 29.333 + 6.5 = 35.833$$
> $$K_{\text{sys}} = \left(f\frac{L}{D} + \sum K_L\right)\frac{8}{\pi^2 g D^4} = (35.833)\frac{8}{\pi^2 (9.81)(0.150)^4} = 5848.5\text{ s}^2/\text{m}^5$$
> So the system head curve is $H_{\text{sys}} = 26.170 + 5848.5\,Q^2$.
>
> Equate $H_p(Q) = H_{\text{sys}}(Q)$:
> $$52.0 - 3800\,Q^2 = 26.170 + 5848.5\,Q^2$$
> $$9648.5\,Q^2 = 25.830 \implies Q_{\text{op}} = \sqrt{\frac{25.830}{9648.5}} = 0.05174\text{ m}^3/\text{s} = 51.74\text{ L/s}$$
> Operating head:
> $$H_{\text{op}} = 52.0 - 3800(0.05174)^2 = 41.83\text{ m}$$
> Water power and brake power:
> $$P_w = \gamma Q_{\text{op}} H_{\text{op}} = (9.792)(0.05174)(41.827) = 21.19\text{ kW}$$
> $$P_b = \frac{P_w}{\eta_p} = \frac{21.192}{0.78} = 27.17\text{ kW}$$
>
> > [!success] Answer
> > $H_{\text{sys}} = \mathbf{26.17 + 5848.5\,Q^2}$, $Q_{\text{op}} = \mathbf{51.74\text{ L/s}}$, $H_{\text{op}} = \mathbf{41.83\text{ m}}$, $P_w = \mathbf{21.19\text{ kW}}$, and $P_b = \mathbf{27.17\text{ kW}}$.

## 5. Flow control: throttling, bypass, impeller trimming, and VFDs

Plant demand rarely stays fixed at design flow. Engineers have four standard ways to adjust pump output, and they differ sharply in energy waste:

| Control method | What moves on the $H$--$Q$ plot | Energy efficiency | Best use case |
|---|---|---|---|
| **Discharge throttling** | System curve gets steeper (adds $\Delta H_{\text{valve}}$) | Poor (head wasted across valve) | Cheap, intermittent adjustment; never throttle the suction valve |
| **Bypass (recirculation)** | Total pump flow increases while net process flow drops | Very poor (pump runs right on curve) | Minimum-flow protection or positive-displacement pumps |
| **Impeller trimming** | Pump curve drops permanently ($H \propto D^2$, $Q \propto D$) | High (permanent fix, no valve loss) | Oversized pump with steady lower demand |
| **Variable-frequency drive (VFD)** | Pump curve drops dynamically ($H \propto N^2$, $Q \propto N$) | Highest for variable flow | Variable-demand HVAC, cooling water, and process loops |

### VFD speed scaling when static head is nonzero

In a pure-friction loop ($H_{\text{static}} = 0$), slowing a pump by speed ratio $r = N_2 / N_1$ keeps the operating point on the exact same system parabola ($H \propto Q^2$), so the affinity laws hold directly: $Q \propto r$, $H \propto r^2$, and $P \propto r^3$. Cutting flow to 75% cuts power to $0.75^3 = 42.2\%$ (a 57.8% reduction).

When **static head is nonzero** ($H_{\text{static}} > 0$), the system curve does not pass through the origin. As you slow the pump down, the pump curve must still climb above $H_{\text{static}}$ to deliver any flow at all. Consequently, you cannot slow the motor as far as $0.75\,N_1$ to get $0.75\,Q_1$, and the power savings are smaller than the cube law predicts.

To find the exact VFD speed ratio $r = N_2 / N_1$ needed to reach a target flow $Q_2$ on a system with static head, scale the pump curve $H_p(Q) = A - B Q^2$ by similarity: at speed ratio $r$, shutoff head scales as $r^2 A$, while the $Q^2$ coefficient $B$ stays unchanged (because $H/Q^2 \propto r^2/r^2 = 1$):

$$H_{p,\text{VFD}}(Q) = r^2 A - B Q^2$$

Setting $H_{p,\text{VFD}}(Q_2) = H_{\text{sys}}(Q_2)$ solves directly for $r$:

$$r = \sqrt{\frac{H_{\text{sys}}(Q_2) + B Q_2^2}{A}}$$

![[pump-cav-05-throttling-vs-vfd.webp|540]]
*Figure 5. Reducing flow from $50\text{ L/s}$ to $37.5\text{ L/s}$ on a system with $12\text{ m}$ of static head (Worked Example 5). Discharge throttling burns $14.44\text{ m}$ of wasted head across the valve, whereas a VFD lowers the pump curve directly onto the original system curve.*

> [!example] Worked Example 5: Throttling vs. VFD at 75% flow with static head
> A centrifugal pump running at $N_1 = 1800\text{ rpm}$ has characteristic curve $H_p = 45.0 - 0.004\,Q^2$ ($H$ in m, $Q$ in L/s) and serves a cold-water system ($\gamma = 9.81\text{ kN/m}^3$) with $H_{\text{sys}} = 12.0 + 0.0092\,Q^2$.
> 1. Find the full-speed operating point $(Q_1, H_1)$ and brake power $P_{b1}$ if $\eta_1 = 80\%$.
> 2. If flow is reduced to 75% ($Q_2 = 0.75\,Q_1$) by throttling a discharge valve ($\eta_{\text{throt}} = 74\%$), find the valve head loss $\Delta H_{\text{valve}}$ and brake power $P_{b,\text{throt}}$.
> 3. If the same 75% flow is achieved with a VFD ($\eta_{\text{VFD}} = 77\%$), find the required pump speed $N_2$, brake power $P_{b,\text{VFD}}$, and power saved compared with throttling. Compare with the naive cube-law estimate.
>
> **Solution.**
> **Part 1 (Full speed):**
> $$45.0 - 0.004\,Q_1^2 = 12.0 + 0.0092\,Q_1^2 \implies 0.0132\,Q_1^2 = 33.0 \implies Q_1 = 50.00\text{ L/s}$$
> $$H_1 = 45.0 - 0.004(50.00)^2 = 35.00\text{ m}$$
> $$P_{b1} = \frac{\gamma Q_1 H_1}{\eta_1} = \frac{(9.81)(0.0500)(35.00)}{0.80} = 21.46\text{ kW}$$
>
> **Part 2 (Discharge throttling to $Q_2 = 0.75 \times 50.00 = 37.50\text{ L/s}$):**
> System head needed at $37.50\text{ L/s}$:
> $$H_{\text{sys}}(37.50) = 12.0 + 0.0092(37.50)^2 = 24.94\text{ m}$$
> Pump head produced at full speed at $37.50\text{ L/s}$:
> $$H_p(37.50) = 45.0 - 0.004(37.50)^2 = 39.38\text{ m}$$
> Head burned across the throttling valve:
> $$\Delta H_{\text{valve}} = 39.38 - 24.94 = 14.44\text{ m}$$
> Brake power (using the pump's actual head $39.38\text{ m}$, not $24.94\text{ m}$):
> $$P_{b,\text{throt}} = \frac{(9.81)(0.0375)(39.375)}{0.74} = 19.57\text{ kW}$$
>
> **Part 3 (VFD to $Q_2 = 37.50\text{ L/s}$):**
> The pump only needs to deliver $H_{\text{sys}}(37.50) = 24.94\text{ m}$. Solve for the speed ratio $r$:
> $$r = \sqrt{\frac{24.9375 + 0.004(37.50)^2}{45.0}} = \sqrt{\frac{30.5625}{45.0}} = 0.8241$$
> $$N_2 = 0.8241(1800) = 1483\text{ rpm}$$
> $$P_{b,\text{VFD}} = \frac{(9.81)(0.0375)(24.9375)}{0.77} = 11.91\text{ kW}$$
> Power saved vs. throttling: $19.57 - 11.91 = 7.66\text{ kW}$ ($39.1\%$ reduction vs. throttling, $44.5\%$ vs. full speed).
> By contrast, the naive cube law predicts $P_b = 21.46(0.75)^3 = 9.05\text{ kW}$, which underestimates true VFD power by $2.86\text{ kW}$ because the $12\text{ m}$ static head prevented speed from dropping to $0.75\,N_1$.
>
> > [!success] Answer
> > (1) $Q_1 = \mathbf{50.0\text{ L/s}}$, $H_1 = \mathbf{35.0\text{ m}}$, $P_{b1} = \mathbf{21.46\text{ kW}}$. (2) $\Delta H_{\text{valve}} = \mathbf{14.44\text{ m}}$, $P_{b,\text{throt}} = \mathbf{19.57\text{ kW}}$. (3) $N_2 = \mathbf{1483\text{ rpm}}$, $P_{b,\text{VFD}} = \mathbf{11.91\text{ kW}}$, a savings of $\mathbf{7.66\text{ kW}}$ ($39.1\%$) over throttling.

## 6. Pumps in series: identical and dissimilar units

When a single pump cannot develop enough head to overcome a high elevation lift or a steep high-friction pipeline, engineers connect two or more pumps **in series** (the discharge of Pump 1 feeds directly into the suction of Pump 2, which is also how a **multistage centrifugal pump** works internally).

Because the same liquid passes through every pump in sequence:

$$Q_{\text{series}} = Q_1 = Q_2, \qquad H_{\text{series}}(Q) = H_1(Q) + H_2(Q)$$

Graphically, you construct the combined series curve by **adding heads vertically at each common flow rate $Q$**. For $n$ identical pumps, $H_{\text{series}}(Q) = n\,H_1(Q)$.

### Practical limits in series operation

1. **You never double the flow rate.** Adding a second identical pump in series doubles the available head at a given $Q$, but because the system curve rises with $Q^2$, the new operating point lands at higher head and only moderately higher flow. On a **steep system**, series pumps deliver a major boost in head and flow; on a **flat system**, series pumps gain very little and may push past the pumps' runout limit.
2. **Dissimilar pumps are capped by the smaller-capacity pump.** As noted in [[Pumps]], the combined curve $H_A(Q) + H_B(Q)$ is only valid up to the zero-head flow limit $Q_{\max}$ of the smaller pump. Beyond that flow rate, the smaller pump becomes a hydraulic restriction (a throttling obstacle) rather than a booster.
3. **Casing pressure and NPSH sequencing.** The second pump receives high-pressure liquid from the first pump's discharge, so its casing and mechanical seal must be rated for the full combined discharge pressure (never put a low-pressure casing downstream). Conversely, **only the first pump** faces the raw suction tank conditions, so the pump with the lower $\text{NPSH}_R$ always goes first (upstream).

![[pump-cav-06-series-identical-dissimilar.webp|580]]
*Figure 6. (a) Two identical pumps in series add heads vertically at equal $Q$, which produces strong gains on a steep system. (b) Dissimilar pumps A and B in series (Worked Example 6), valid up to Pump A's maximum flow limit of $59.2\text{ L/s}$.*

> [!example] Worked Example 6: Dissimilar pumps in series
> Two dissimilar centrifugal pumps are connected in series to pump cold water ($\gamma = 9.81\text{ kN/m}^3$) against a steep system $H_{\text{sys}} = 26.0 + 0.014\,Q^2$ ($H$ in m, $Q$ in L/s):
> - Pump A (upstream): $H_A = 42.0 - 0.012\,Q^2$, $\eta_A = 78\%$
> - Pump B (downstream): $H_B = 30.0 - 0.008\,Q^2$, $\eta_B = 75\%$
>
> 1. Verify the valid flow range for series operation and find the combined operating point $(Q_s, H_s)$.
> 2. Compare $Q_s$ with Pump A running alone.
> 3. Compute the individual heads $H_A$, $H_B$ and total brake power $P_{b,\text{tot}}$ at the series operating point.
>
> **Solution.**
> **Part 1:** Find each pump's zero-head flow limit:
> $$Q_{\max, A} = \sqrt{\frac{42.0}{0.012}} = 59.16\text{ L/s}, \qquad Q_{\max, B} = \sqrt{\frac{30.0}{0.008}} = 61.24\text{ L/s}$$
> The smaller capacity ($59.16\text{ L/s}$) caps valid series operation. Add heads vertically at equal $Q$:
> $$H_{\text{series}}(Q) = H_A + H_B = (42.0 + 30.0) - (0.012 + 0.008)Q^2 = 72.0 - 0.020\,Q^2$$
> Intersect with $H_{\text{sys}} = 26.0 + 0.014\,Q^2$:
> $$72.0 - 0.020\,Q_s^2 = 26.0 + 0.014\,Q_s^2 \implies 0.034\,Q_s^2 = 46.0 \implies Q_s = \sqrt{\frac{46.0}{0.034}} = 36.78\text{ L/s}$$
> Since $36.78\text{ L/s} < 59.16\text{ L/s}$, both pumps contribute positive head.
> $$H_s = 72.0 - 0.020(36.78)^2 = 44.94\text{ m}$$
>
> **Part 2 (Pump A alone):**
> $$42.0 - 0.012\,Q^2 = 26.0 + 0.014\,Q^2 \implies 0.026\,Q^2 = 16.0 \implies Q_{\text{A alone}} = 24.81\text{ L/s}$$
> Adding Pump B in series raises system flow by $48.2\%$ (from $24.81$ to $36.78\text{ L/s}$).
>
> **Part 3 (Individual heads and total brake power):**
> $$H_A = 42.0 - 0.012(36.78)^2 = 25.76\text{ m}, \qquad H_B = 30.0 - 0.008(36.78)^2 = 19.18\text{ m}$$
> Check: $25.76 + 19.18 = 44.94\text{ m} = H_s$.
> $$P_{b,A} = \frac{(9.81)(0.03678)(25.76)}{0.78} = 11.92\text{ kW}, \qquad P_{b,B} = \frac{(9.81)(0.03678)(19.18)}{0.75} = 9.23\text{ kW}$$
> $$P_{b,\text{tot}} = 11.92 + 9.23 = 21.15\text{ kW}$$
>
> > [!success] Answer
> > (1) Valid for $Q \leq 59.16\text{ L/s}$; $Q_s = \mathbf{36.78\text{ L/s}}$, $H_s = \mathbf{44.94\text{ m}}$. (2) Pump A alone delivers $\mathbf{24.81\text{ L/s}}$. (3) $H_A = \mathbf{25.76\text{ m}}$, $H_B = \mathbf{19.18\text{ m}}$, $P_{b,\text{tot}} = \mathbf{21.15\text{ kW}}$.

## 7. Pumps in parallel: load sharing, runout, and dead-heading

When a system needs high flow capacity, or needs staged duty-standby operation as demand swings through the day, engineers connect pumps **in parallel** between a common suction header and a common discharge header, with a **check valve** on each pump's discharge.

Because every active pump discharges into the same header pressure against the same static head:

$$H_{\text{parallel}} = H_1 = H_2, \qquad Q_{\text{parallel}}(H) = Q_1(H) + Q_2(H)$$

Graphically, you construct the combined parallel curve by **adding flows horizontally at each common head $H$**. For $n$ identical pumps with single-pump curve $H_1(Q) = A - B Q^2$, each pump carries $Q_{\text{tot}} / n$, so the combined curve is:

$$H_{\text{parallel}}(Q_{\text{tot}}) = A - B \left(\frac{Q_{\text{tot}}}{n}\right)^2 = A - \frac{B}{n^2}\,Q_{\text{tot}}^2$$

### Three traps in parallel pumping

1. **Flat vs. steep systems.** Parallel pumps shine on **flat (static-dominated) systems**, where adding a second pump nearly doubles total flow. On a **steep (friction-dominated) system**, pushing more flow through the same pipe quadruples friction losses, so a second parallel pump adds very little extra flow while drawing full power.
2. **Single-pump runout when one pump trips.** Look at Figure 7(a): when two identical pumps run together, each pump operates at half the total flow ($Q_{\text{tot}}/2$) at the higher header pressure $H_{\text{op},2}$. If one pump trips off, total flow drops, pipe friction drops, header pressure falls to $H_{\text{op},1}$, and the **surviving pump slides right along its curve to a higher flow rate than it carried during two-pump operation**. Size the motor and check $\text{NPSH}_R$ at the **single-pump runout** flow rather than the two-pump duty point alone.
3. **Dead-heading with dissimilar pumps.** If Pump 1 has a higher shutoff head than Pump 2 ($H_{0,1} > H_{0,2}$), Pump 2 can only open its check valve and deliver flow when the header pressure drops below $H_{0,2}$. Whenever $H_{\text{op}} \geq H_{0,2}$, Pump 2 spins at zero flow (**dead-heads**) against its closed check valve, rapidly overheating the water in its casing. (Without a check valve, Pump 1 would force water backward through Pump 2!)

![[pump-cav-07-parallel-dissimilar-runout.webp|580]]
*Figure 7. (a) Two identical pumps in parallel showing how a second-pump trip pushes the remaining pump right into single-pump runout. (b) Dissimilar pumps in parallel (Worked Example 7): both contribute on the flat system, but throttling pushes header head above $H_{0,2} = 34\text{ m}$ and dead-heads Pump 2.*

> [!example] Worked Example 7: Dissimilar pumps in parallel and dead-head check
> Two dissimilar centrifugal pumps operate in parallel (each fitted with a discharge check valve):
> - Pump 1: $H_1 = 44.0 - 0.010\,Q_1^2$
> - Pump 2: $H_2 = 34.0 - 0.016\,Q_2^2$
>
> where $H$ is in m and $Q$ is in L/s.
> 1. They serve a flat system $H_{\text{sys}} = 16.0 + 0.0020\,Q^2$. Verify whether Pump 2 contributes, then find the parallel operating head $H_{\text{op}}$, individual flows $Q_1$ and $Q_2$, and total flow $Q_{\text{tot}}$.
> 2. If Pump 2 trips off, by what percentage does Pump 1's flow jump (runout)?
> 3. If a discharge valve throttles the system to $H_{\text{sys}} = 16.0 + 0.025\,Q^2$, what happens to Pump 2?
>
> **Solution.**
> **Part 1:** First check Pump 1 alone on the flat system to see whether header pressure is below $H_{0,2} = 34.0\text{ m}$:
> $$44.0 - 0.010\,Q^2 = 16.0 + 0.0020\,Q^2 \implies 0.012\,Q^2 = 28.0 \implies Q_{1,\text{alone}} = 48.30\text{ L/s}$$
> $$H_{1,\text{alone}} = 44.0 - 0.010(48.30)^2 = 20.67\text{ m}$$
> Because $20.67\text{ m} < 34.0\text{ m}$, Pump 2 opens its check valve and contributes.
>
> For $H < 34.0\text{ m}$, invert each pump curve to express $Q$ as a function of $H$:
> $$Q_1(H) = \sqrt{\frac{44.0 - H}{0.010}}, \qquad Q_2(H) = \sqrt{\frac{34.0 - H}{0.016}}, \qquad Q_{\text{sys}}(H) = \sqrt{\frac{H - 16.0}{0.0020}}$$
> Solve $Q_1(H) + Q_2(H) = Q_{\text{sys}}(H)$ (a quick 2-step trial or calculator solver starting near $H = 25\text{ m}$):
> - At $H = 25.00\text{ m}$: $Q_1 = \sqrt{1900} = 43.59\text{ L/s}$, $Q_2 = \sqrt{562.5} = 23.72\text{ L/s}$, sum $= 67.31\text{ L/s}$; $Q_{\text{sys}} = \sqrt{4500} = 67.08\text{ L/s}$ (sum slightly high, so raise $H$ slightly).
> - At $H = 25.04\text{ m}$: $Q_1 = 43.55\text{ L/s}$, $Q_2 = 23.67\text{ L/s}$, sum $= 67.22\text{ L/s}$; $Q_{\text{sys}} = \sqrt{9.04/0.0020} = 67.23\text{ L/s}$. Exact match.
>
> **Part 2 (Single-pump runout):**
> When Pump 2 trips, Pump 1 jumps from $43.55\text{ L/s}$ to $48.30\text{ L/s}$:
> $$\text{Runout jump} = \frac{48.30 - 43.55}{43.55} \times 100\% = +10.9\%$$
>
> **Part 3 (Throttled system $H_{\text{sys}} = 16.0 + 0.025\,Q^2$):**
> Check Pump 1 alone:
> $$44.0 - 0.010\,Q^2 = 16.0 + 0.025\,Q^2 \implies 0.035\,Q^2 = 28.0 \implies Q = 28.28\text{ L/s}$$
> $$H = 44.0 - 0.010(28.28)^2 = 36.00\text{ m}$$
> Because $36.00\text{ m} > H_{0,2} = 34.0\text{ m}$, Pump 2 cannot overcome the header pressure. Its check valve slams shut and Pump 2 **dead-heads** at zero flow while Pump 1 carries the entire $28.28\text{ L/s}$.
>
> > [!success] Answer
> > (1) Both contribute: $H_{\text{op}} = \mathbf{25.04\text{ m}}$, $Q_1 = \mathbf{43.55\text{ L/s}}$, $Q_2 = \mathbf{23.67\text{ L/s}}$, $Q_{\text{tot}} = \mathbf{67.22\text{ L/s}}$. (2) Pump 1 flow jumps by $\mathbf{+10.9\%}$ on trip. (3) At $H = \mathbf{36.0\text{ m}} > 34.0\text{ m}$, Pump 2 **dead-heads** ($Q_2 = 0$).

## 8. Self-checks

Work each question before opening the answer.

> [!question]- 1. Why does throttling a suction valve trigger cavitation, whereas throttling a discharge valve often stops it?
> > [!success]- Answer
> > Throttling a **suction** valve adds a large minor loss directly into $h_{f,s}$, which drops $\text{NPSH}_A$ immediately and can pull eye pressure below $P_v$. Throttling a **discharge** valve leaves $h_{f,s}$ untouched and shifts the operating point left to a lower flow rate $Q$, which simultaneously lowers $\text{NPSH}_R$ and reduces suction-pipe friction $h_{f,s}$ (raising $\text{NPSH}_A$).

> [!question]- 2. A pump lifts $20^\circ\text{C}$ water ($P_v = 2.34\text{ kPa}$, $\gamma = 9.792\text{ kN/m}^3$) from an open sea-level sump ($P_{\text{atm}} = 101.325\text{ kPa}$) with $h_{f,s} = 1.20\text{ m}$ and $\text{NPSH}_R = 3.50\text{ m}$. What is the maximum permissible suction lift $|z_s|$ with a $0.80\text{ m}$ safety margin?
> > [!success]- Answer
> > Required $\text{NPSH}_A = 3.50 + 0.80 = 4.30\text{ m}$. Available pressure head $(101.325 - 2.34)/9.792 = 10.109\text{ m}$. From $4.30 = 10.109 - |z_s| - 1.20$, $|z_s|_{\max} = \mathbf{4.61\text{ m}}$.

> [!question]- 3. A deaerator operates at $400\text{ kPa}$ absolute pressure containing saturated water. Does raising the deaerator steam pressure to $600\text{ kPa}$ (still saturated) increase $\text{NPSH}_A$ at the boiler feed pump?
> > [!success]- Answer
> > **No.** Because the water stays saturated, $P_v$ rises to match $P_0 = 600\text{ kPa}$, so $(P_0 - P_v)/\gamma$ remains zero. $\text{NPSH}_A$ still equals $z_s - h_{f,s}$ alone. (Only a rapid **drop** in deaerator pressure during a turbine trip threatens cavitation by flashing the hot water in the downcomer pipe.)

> [!question]- 4. A single-suction pump has $\text{NPSH}_R = 4.0\text{ m}$ at $1450\text{ rpm}$. If the motor is replaced with a $1750\text{ rpm}$ unit (same impeller), what is the new $\text{NPSH}_R$ at the homologous operating point?
> > [!success]- Answer
> > $\text{NPSH}_{R2} = 4.0 \times (1750 / 1450)^2 = 4.0 \times 1.4566 = \mathbf{5.83\text{ m}}$.

> [!question]- 5. A closed chilled-water loop has $H_{\text{static}} = 0$ and draws $30\text{ kW}$ at $100\%$ flow. A VFD reduces flow to $80\%$. What is the new shaft power (assuming constant efficiency)?
> > [!success]- Answer
> > Because $H_{\text{static}} = 0$, the exact affinity cube law holds: $P_2 = 30 \times (0.80)^3 = 30 \times 0.512 = \mathbf{15.36\text{ kW}}$ (a 48.8% savings).

> [!question]- 6. Two identical pumps ($H_1 = 50 - 0.02\,Q^2$, $Q$ in L/s) are connected in parallel to serve $H_{\text{sys}} = 10 + 0.015\,Q^2$. What is the combined total flow rate $Q_{\text{tot}}$?
> > [!success]- Answer
> > For two identical pumps in parallel, $H_{\text{par}} = 50 - (0.02 / 4)Q_{\text{tot}}^2 = 50 - 0.005\,Q_{\text{tot}}^2$. Equating to $10 + 0.015\,Q_{\text{tot}}^2$ gives $0.020\,Q_{\text{tot}}^2 = 40 \implies Q_{\text{tot}} = \sqrt{2000} = \mathbf{44.72\text{ L/s}}$ ($22.36\text{ L/s}$ per pump).

> [!question]- 7. A plant has a steep pipeline ($H_{\text{static}} = 5\text{ m}$, high friction loss) and a flat municipal booster system ($H_{\text{static}} = 30\text{ m}$, wide mains). Which arrangement (series or parallel) fits each system best when adding a second pump?
> > [!success]- Answer
> > Put pumps in **series** on the steep high-friction pipeline (extra head overcomes the steep friction rise). Put pumps in **parallel** on the flat static-dominated system (extra flow enters wide mains without a steep friction penalty).

## Board-Exam Solving Guide (Under 3 Minutes)

1. **Tank $\text{NPSH}_A$ or max suction lift:** Write $\text{NPSH}_A = (P_0 - P_v)/\gamma + z_s - h_{f,s}$. Check sign of $z_s$ ($+$ flooded, $-$ lift). For boiling/saturated tanks, cross out $(P_0 - P_v)/\gamma = 0$ immediately. Do not add $V_s^2/(2g)$.
2. **Suction-flange gauge $\text{NPSH}_A$:** Convert vacuum to negative gauge, add $P_{\text{atm}}$, add $\gamma \Delta z_g$ if gauge is above centerline, subtract $P_v$, divide by $\gamma$, and **add** $V_s^2/(2g)$.
3. **Speed change on $\text{NPSH}_R$ or double-suction conversion:** Scale $\text{NPSH}_R \propto N^2 D^2$. For $S = N\sqrt{Q_{\text{eye}}}/\text{NPSH}_R^{3/4}$, remember $Q_{\text{eye}} = Q/2$ for double-suction and use US units (rpm, gpm, ft) unless SI is stated.
4. **Operating point from quadratic curves:** Set $A - B Q^2 = H_{\text{static}} + K Q^2$ and solve directly: $Q_{\text{op}} = \sqrt{(A - H_{\text{static}})/(B + K)}$. Check units of $Q$ ($\text{m}^3/\text{s}$ vs. L/s) before computing $P_w = \gamma Q H$.
5. **VFD with nonzero static head:** Never use $P_2 = P_1 (Q_2/Q_1)^3$ when $H_{\text{static}} > 0$. Evaluate $H_{\text{sys}}(Q_2)$ first, then solve $r = \sqrt{(H_{\text{sys}}(Q_2) + B Q_2^2)/A}$, then compute $P_b = \gamma Q_2 H_{\text{sys}}(Q_2)/\eta$.
6. **Series vs. parallel algebra:**
   - Series (identical $n$): multiply both $A$ and $B$ by $n$ ($H = nA - nB Q^2$). Dissimilar: add $A_1 + A_2$ and $B_1 + B_2$, then check $Q \leq \min(Q_{\max,1}, Q_{\max,2})$.
   - Parallel (identical $n$): keep $A$, divide $B$ by $n^2$ ($H = A - (B/n^2)Q_{\text{tot}}^2$). Dissimilar: check whether $H_{\text{alone}} < H_{0,2}$; if not, Pump 2 dead-heads ($Q_2 = 0$).

## Appendix A. Formula sheet

| Quantity | Formula | Units / Notes |
|---|---|---|
| $\text{NPSH}_A$ (flange gauge) | $\text{NPSH}_A = \dfrac{P_{s,\text{abs}} - P_v}{\gamma} + \dfrac{V_s^2}{2g}$ | $P_{s,\text{abs}}$ corrected to pump centerline |
| $\text{NPSH}_A$ (source tank) | $\text{NPSH}_A = \dfrac{P_0 - P_v}{\gamma} + z_s - h_{f,s}$ | $z_s > 0$ flooded, $z_s < 0$ lift; $P_0 = P_v$ if saturated |
| $\text{NPSH}_A$ (reciprocating) | $\text{NPSH}_A = \dfrac{P_0 - P_v}{\gamma} + z_s - h_{f,s} - h_{a,s}$ | Includes suction acceleration head $h_{a,s}$ |
| Ideal max suction lift | $z_{\text{lift, max}} = \dfrac{P_{\text{atm}} - P_v}{\gamma}$ | Zero friction, zero $\text{NPSH}_R$ |
| $\text{NPSH}_R$ similarity | $\dfrac{\text{NPSH}_{R2}}{\text{NPSH}_{R1}} = \left(\dfrac{N_2}{N_1}\right)^2 \left(\dfrac{D_2}{D_1}\right)^2$ | Homologous operating points |
| Thoma cavitation number | $\sigma = \dfrac{\text{NPSH}_A}{H}, \quad \sigma_c = \dfrac{\text{NPSH}_R}{H}$ | Safe when $\sigma > \sigma_c$ |
| Suction specific speed | $S = \dfrac{N\sqrt{Q_{\text{eye}}}}{\text{NPSH}_R^{3/4}}$ | US: rpm, gpm/eye, ft ($Q_{\text{eye}} = Q/2$ double-suction) |
| System head curve | $H_{\text{sys}} = (z_2 - z_1) + \dfrac{P_2 - P_1}{\gamma} + K_{\text{sys}} Q^2$ | $K_{\text{sys}} = \left(f\dfrac{L}{D} + \sum K_L\right)\dfrac{8}{\pi^2 g D^4}$ |
| Quadratic operating point | $Q_{\text{op}} = \sqrt{\dfrac{A - H_{\text{static, tot}}}{B + K_{\text{sys}}}}$ | For $H_p = A - BQ^2$ |
| VFD speed ratio (with static head) | $r = \dfrac{N_2}{N_1} = \sqrt{\dfrac{H_{\text{sys}}(Q_2) + B Q_2^2}{A}}$ | For $H_p = A - BQ^2$ at $N_1$ |
| Series pumps ($n$ identical) | $Q_{\text{ser}} = Q_1, \quad H_{\text{ser}} = n(A - B Q^2)$ | Add heads vertically at equal $Q$ |
| Parallel pumps ($n$ identical) | $H_{\text{par}} = H_1, \quad H_{\text{par}} = A - \dfrac{B}{n^2} Q_{\text{tot}}^2$ | Add flows horizontally at equal $H$ |

## Appendix B. Board traps

1. **Adding $V_s^2/(2g)$ to the tank $\text{NPSH}_A$ formula.** The velocity head belongs only in the suction-flange gauge form; the tank form already accounts for acceleration from the tank surface.
2. **Wrong sign on $z_s$.** Flooded suction (tank above pump) is positive ($+z_s$); suction lift (tank below pump) is negative ($-|z_s|$).
3. **Using gauge pressure instead of absolute pressure in $\text{NPSH}_A$.** Always convert vacuum or gauge readings to absolute pressure ($P_{\text{abs}} = P_{\text{atm}} + P_{\text{gauge}}$) before subtracting $P_v$.
4. **Forgetting datum correction on a suction gauge.** If a water-filled gauge sits $\Delta z_g$ above the pump centerline, the centerline pressure is higher by $+\gamma \Delta z_g$.
5. **Using sea-level $101.325\text{ kPa}$ at high altitude.** Check the elevation; at $1200\text{ m}$ altitude, $P_{\text{atm}}$ drops to roughly $87.7\text{ kPa}$ (losing about $1.4\text{ m}$ of suction head).
6. **Plugging total $Q$ into $S$ for a double-suction pump.** Always divide $Q$ by 2 so $Q_{\text{eye}} = Q/2$.
7. **Forgetting pressure head $(P_2 - P_1)/\gamma$ in $H_{\text{static, tot}}$.** Pumping into a pressurized tank adds $(P_2 - P_1)/\gamma$ to the y-intercept of the system curve.
8. **Using $H_{\text{sys}}$ instead of $H_p$ for throttled brake power.** The pump still develops $H_p(Q_2)$ and burns $\Delta H_{\text{valve}}$ across the valve, so $P_{b,\text{throt}} = \gamma Q_2 H_p(Q_2)/\eta$.
9. **Applying the affinity cube law $P \propto Q^3$ when $H_{\text{static}} > 0$.** Nonzero static head breaks strict similarity along the system curve and yields less VFD power savings than $r^3$.
10. **Assuming two pumps in series double the head AND flow, or two in parallel double the flow.** The rising system curve ($K Q^2$) limits the actual gain in both cases.
11. **Dividing $B$ by $n$ instead of $n^2$ for $n$ identical pumps in parallel.** Because $Q_{\text{each}} = Q_{\text{tot}}/n$, squaring it produces $B/n^2$.
12. **Ignoring dead-heading in dissimilar parallel pumps.** Always check whether the single-pump operating head of the stronger pump exceeds the shutoff head $H_{0,2}$ of the weaker pump.

## Appendix C. Source index

### Reference packs and documents
- **[[Pumps]]** (Fluid Machineries): Baseline definitions of TDH, pump power, basic $H$--$Q$ and system curves (§4), and introductory $\text{NPSH}_A$ sign convention (§7).
- **[[Turbomachinery Fundamentals]]** (Fluid Machineries): Similarity scaling of $\text{NPSH}_R \propto N^2 D^2$, Thoma cavitation number $\sigma$, and suction specific speed $S$ (§10).
- **[[Positive Displacement Pumps]]** (Fluid Machineries): Suction acceleration head $h_{a,s}$ for reciprocating pumps and boiling-liquid suction (§8).
- **[[Condensers, Cooling Towers and Feedwater Pumps]]** (Power Plant Design): Saturated deaerator elevation and boiler feed pump minimum-flow recirculation.
- **`day-6-Industrial-Plant.pdf`** (PIPE Day 6 review notes, p. 1): Board definitions of pump, cavitation, and NPSH.
- **Cengel and Boles, *Thermodynamics: An Engineering Approach* (Table A-4, IAPWS-IF97):** Saturated water vapor pressures and densities from $0^\circ\text{C}$ to $100^\circ\text{C}$.

### Figure manifest
- `Images/pump-cav-01-pressure-profile-impeller.webp` (Section 1): Impeller pressure profile and 3% head-drop test ($\text{NPSH}_R$).
- `Images/pump-cav-02-npsh-suction-configs.webp` (Section 2): Suction lift, flooded suction, and saturated deaerator schematics.
- `Images/pump-cav-03-npsha-npshr-intersection.webp` (Section 3): $\text{NPSH}_A(Q)$ vs. $\text{NPSH}_R(Q)$ intersection and $N^2$ speed shift.
- `Images/pump-cav-04-system-curve-operating-point.webp` (Section 4): Pump curve, system curves, BEP, POR, and runout zone.
- `Images/pump-cav-05-throttling-vs-vfd.webp` (Section 5): Discharge throttling vs. VFD control on a system with static head (Worked Example 5).
- `Images/pump-cav-06-series-identical-dissimilar.webp` (Section 6): Identical and dissimilar pumps in series (Worked Example 6).
- `Images/pump-cav-07-parallel-dissimilar-runout.webp` (Section 7): Identical parallel runout and dissimilar parallel dead-heading (Worked Example 7).

[^1]: Adapted from the PIPE Day 6 Industrial Plant review notes (`day-6-Industrial-Plant.pdf`, p. 1), with the source's typographical error "foundation" corrected to "formation."
[^2]: Saturation pressures $P_v$ and liquid densities $\rho$ follow IAPWS-IF97 (Cengel and Boles, Table A-4), with $\gamma = \rho g$ evaluated at $g = 9.81\text{ m/s}^2$ and standard sea-level pressure $P_{\text{atm}} = 101.325\text{ kPa}$.
