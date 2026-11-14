# Fluid Machineries

A fluid machine trades work for head or head for work: pumps and fans push energy into a fluid, turbines pull it back out. The course covers the pump family — centrifugal and reciprocating, their heads, powers, efficiencies, and the cavitation limit that stalks every suction line — fans and blowers with their scaling laws, and the hydraulic turbines that convert falling water to shaft power.

The machines are old and the theory is one man's: Euler's turbomachine equation (1754) relates the torque on any rotor to the change of angular momentum of the fluid through it, and every centrifugal pump curve and turbine rating since is that equation with losses. The nineteenth century industrialized it — Francis's runner (1849), Pelton's bucket (1879), the multistage boiler-feed pumps of the new power stations — and the affinity laws gave operators the scaling rules still used to retune a pump by trimming an impeller or changing a sheave.

Board coverage sits in Industrial and Power Plant Engineering (35%), with the pump numericals among the most predictable points on the exam: water horsepower from flow and head, efficiency ladders, affinity-law rescaling, NPSH checks, and specific-speed selection — one governing formula each.

## Pumps

> [!summary]
> A pump's job is head: energy per newton of fluid, meters of its own liquid. Water power is $\gamma Q H$; everything else is efficiency bookkeeping and suction-side vigilance.

### Head, power and efficiency

**Total dynamic head** assembles static lift, friction losses, and the velocity-head difference:

$$H = h_{s} + h_{f} + \frac{V_d^2 - V_s^2}{2g} \quad (+\ \text{pressure-head difference when tanks are pressurized})$$

The power ladder:

$$P_{water} = \gamma\,Q\,H = 9.81\,Q\,H\ \text{kW} \qquad P_{brake} = \frac{P_{water}}{\eta_{pump}} \qquad P_{motor} = \frac{P_{brake}}{\eta_{motor}}$$

with $Q$ in m³/s and $H$ in meters of the pumped liquid — for other fluids, multiply by specific gravity.

> [!example] Motor size for a pump
> A pump lifts 0.05 m³/s of water through a total head of 32 m at 70% pump efficiency, driven by a 90%-efficient motor.
> $$P_{water} = 9.81 \times 0.05 \times 32 = 15.7\ \text{kW} \qquad P_{brake} = \frac{15.7}{0.70} = 22.4\ \text{kW} \qquad P_{motor} = \frac{22.4}{0.90} = 24.9\ \text{kW}$$
> Select the next standard motor (30 kW). The ladder — water, brake, motor — is the exam's favorite pump question in three rungs.

### Pump types and selection

**Dynamic**: centrifugal (radial), mixed-flow, axial (propeller) — continuous flow, rising head at falling flow, the default above small flows. **Positive-displacement**: reciprocating (piston, plunger, diaphragm) and rotary (gear, screw, vane, lobe) — fixed volume per cycle, pressure set by the system, metering and high-pressure duty. Selection runs on **specific speed** $N_s = \dfrac{N\sqrt{Q}}{H^{3/4}}$: low $N_s$ radial for high head-small flow, high $N_s$ axial for the reverse — the same organizing number turbines use in mirror image.

### Centrifugal pumps

The impeller flings the liquid; the volute or diffuser converts velocity to pressure. Characteristic curves plot head, efficiency, and power against flow; the pump operates where its curve crosses the **system curve** (static head plus friction rising with $Q^2$). The **affinity laws** rescale a given impeller with speed $N$ and diameter $D$:

$$Q \propto N D^3 \qquad H \propto N^2 D^2 \qquad P \propto N^3 D^5$$

— at fixed diameter: flow with speed, head with speed squared, power with speed cubed, which is why a 10% speed increase costs 33% more power. Pumps **in series add head; in parallel add flow** (at matched heads). Priming, wear rings, mechanical seals versus packing, and balancing of axial thrust fill the hardware questions; multistage pumps stack impellers for boiler-feed heads.

> [!example] Affinity rescaling
> A pump delivers 100 L/s at 40 m running 1,450 rpm. At 1,750 rpm:
> $$Q_2 = 100 \times \frac{1750}{1450} = 120.7\ \text{L/s} \qquad H_2 = 40\left(\frac{1750}{1450}\right)^2 = 58.3\ \text{m} \qquad \frac{P_2}{P_1} = \left(\frac{1750}{1450}\right)^3 = 1.76$$
> Ratios first, then powers of one, two, three — flow, head, power.

### NPSH, cavitation and suction

If pressure anywhere in the eye falls below vapor pressure, the liquid boils; the bubbles collapse violently downstream — **cavitation**: gravel noise, pitted impellers, collapsing performance. The bookkeeping compares what the installation offers with what the pump demands:

$$NPSH_{available} = \frac{p_{atm} - p_{vapor}}{\gamma} - h_{s,lift} - h_{f,suction} \ \geq\ NPSH_{required} + \text{margin}$$

Practical levers: lower the pump, shorten and fatten the suction line, cool the liquid, or accept a slower pump. Suction lift tops out well under the 10.33 m barometric ceiling — 6-7 m is honest practice for cold water at sea level.

### Reciprocating pumps

Displacement per cycle is geometry: $Q = \dfrac{\pi}{4}D^2 L\,N' \times \eta_{vol}$ (double-acting counts both faces, minus the rod's area on one). **Slip** is the shortfall between displacement and delivery, $\text{slip} = \dfrac{Q_{disp} - Q_{actual}}{Q_{disp}}$; negative slip appears when a long suction column keeps ramming past a lazy valve. Air chambers smooth the pulsating delivery; these pumps meter chemicals, feed old boilers, and demand relief valves because a blocked discharge simply breaks something.

## Fans and blowers

> [!summary]
> Fans are pumps for air, rated in pascals instead of meters, and scaled by the same three laws with the same cubic power penalty.

By pressure rise: **fans** (to ~3 kPa), **blowers** (3-300 kPa), **compressors** beyond. Centrifugal fans by blade shape — **backward-curved** (efficient, non-overloading power curve), radial (dust-tolerant), **forward-curved** (compact, quiet, but power climbs with flow) — and axial fans (propeller, tube-axial, vane-axial) for volume at low pressure. Air power and the fan laws:

$$P_{air} = Q\,\Delta p \qquad Q \propto N, \quad \Delta p \propto N^2, \quad P \propto N^3$$

with static versus total pressure distinguished by the velocity pressure $\frac{1}{2}\rho V^2$. Fan performance testing plots static and total pressure, power, and static efficiency $\eta_s = \dfrac{Q\,\Delta p_s}{P_{shaft}}$ against flow; the operating point is again the crossing with the system's resistance parabola, and dampers, inlet vanes, or variable speed move it — with variable speed collecting the cube-law savings that make VFDs pay for themselves on any fan that ever runs throttled.

> [!example] Fan rescaling with the laws
> A fan delivers 8 m³/s at 1.2 kPa static pressure, absorbing 14 kW at 900 rpm. Slowed to 750 rpm:
> $$Q = 8 \times \frac{750}{900} = 6.67\ \text{m}^3/\text{s} \qquad \Delta p = 1.2\left(\frac{750}{900}\right)^2 = 0.83\ \text{kPa} \qquad P = 14\left(\frac{750}{900}\right)^3 = 8.1\ \text{kW}$$
> A 17% speed cut shed 42% of the power — the cube law is the energy auditor's favorite arithmetic. Density matters where head does not: a fan is a constant-volume machine, so pressure and power scale with air density — hot-gas induced-draft fans are sized for the density they will actually breathe.

## Hydraulic turbines

> [!summary]
> Turbines run the pump story backward, and head decides the machine: Pelton buckets for mountains, Francis runners for the middle, Kaplan propellers for rivers.

### Head, power and specific speed

$$P = \eta\,\gamma\,Q\,H = 9.81\,\eta\,Q\,H\ \text{kW}$$

Turbine **specific speed** $N_s = \dfrac{N\sqrt{P}}{H^{5/4}}$ organizes selection: low (10-60, metric) for Pelton, middle (60-300) for Francis, high (300-1000) for Kaplan — rising as head falls, exactly the pump logic inverted. Synchronous speed ties the runner to the grid: $N = \dfrac{120f}{p}$ poles at 60 Hz.

### Pelton wheels

The impulse machine: nozzles convert the full head to a jet, $V = C_v\sqrt{2gH}$, and split buckets turn it nearly 180°. Peak efficiency lands at bucket speed near **0.46 of jet speed** — the momentum result. Governing deflects or needles the jet; a spear valve trims flow without water hammer. Multiple jets raise power without runner growth; the machine lives above ~200 m of head where its simplicity wins.

### Reaction turbines

**Francis** (mixed-flow, 20-300 m) and **Kaplan** (axial, adjustable blades, below ~30 m) run full of water inside a spiral casing, pressure dropping through both the guide vanes and the runner. Wicket gates govern flow; the **draft tube** recovers exit velocity and allows setting the runner above tailwater — limited by cavitation through Thoma's coefficient $\sigma$. Kaplan's double regulation (gates and blades together) holds efficiency across wide load swings, which is what a run-of-river plant needs. Runaway speed — the unloaded, gates-open limit the shafting must survive — and overspeed protection round out the practice items.

## Further study

Books, in the order a reviewer would reach for them:

- **Karassik, *Pump Handbook*** — the professional reference for pump selection, NPSH, and operation.
- **Stepanoff, *Centrifugal and Axial Flow Pumps*** — the classical theory behind the curves and affinity laws.
- **Giles, Evett and Liu (Schaum's *Fluid Mechanics and Hydraulics*)** — solved pump and turbine numericals in board style.
- **Capote and Mandawe, *Power Plant Engineering* reviewer** — the local phrasing of pump-turbine items.

Video, for topics that resist reading:

- **The Efficient Engineer** — centrifugal pump and turbine explainers with cutaway animation.
- **The Engineering Mindset** — pump types, curves, and NPSH visualized for technicians.
- **Practical Engineering** — hydropower and cavitation in the field.
- **Michel van Biezen** — worked pump-power and affinity-law problems.

*Curriculum source: CHED Memorandum Order No. 97, s. 2017 — BSME program.*
