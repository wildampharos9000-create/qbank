---
type: reading-pack
area: "Machine Design, Materials and Shop Practice"
subject: Mechatronics Engineering
topic: "Pneumatic and Hydraulic Fluid Power Circuits and Electro-Pneumatic Actuation"
subtopic:
  - "Hydraulic power units, pressure control & flow circuits"
  - "Regenerative circuits, accumulators & line sizing"
  - "Pneumatic air preparation, logic valves & electro-pneumatic sequencing"
concepts:
  - hydraulic power unit (HPU) layout, vented reservoir baffle, suction strainer, micron return filter, and oil cooler sizing
  - positive-displacement pump volumetric, mechanical, and overall efficiencies and steady-state thermal balance
  - direct-acting and pilot-operated pressure relief valves, unloading (hi-lo) circuits, pressure-reducing valves, sequence valves, and counterbalance valves
  - meter-in, meter-out, and bleed-off flow control circuits, pressure-compensated flow control, and rod-end pressure intensification
  - regenerative (differential) cylinder extension, equal-speed area ratio, and cylinder synchronization methods
  - gas-charged bladder and piston hydraulic accumulators, precharge rules, and isothermal vs. adiabatic sizing
  - hydraulic suction, return, and pressure line velocity limits, laminar Darcy-Weisbach friction drop, and valve Cv/Kv flow coefficients
  - compressed-air generation, aftercooler, air receiver tank sizing, sloped ring main, and point-of-use FRL conditioning
  - pneumatic logic valves (shuttle OR, dual-pressure AND), quick-exhaust valves, time-delay valves, and ISO 6358 choked sonic flow
  - electro-pneumatic 5/2 monostable and bistable solenoid valves, magnetic reed switches, indirect relay latching, and flyback diode/Zener suppression
  - displacement-step diagrams, trapped-signal conflicts, cascade group partitioning, and PLC step-counter (SFC) multi-actuator sequencing
sources:
  - "A. Esposito, Fluid Power with Applications (7th ed., Pearson, 2009), Ch. 4, 5, 6, 8, 9, 10, 11, 13, and 14"
  - "W. Bolton, Mechatronics: Electronic Control Systems in Mechanical and Electrical Engineering (7th ed., Pearson, 2019), Ch. 7 and 20"
  - "A. Parr, Hydraulics and Pneumatics: A Technician's and Engineer's Guide (3rd ed., Butterworth-Heinemann, 2011), Ch. 2, 4, 5, 6, and 8"
  - "P. Croser & F. Ebel, Pneumatics: Basic Level (Festo Didactic, 2002), Ch. 4, 6, and 7"
  - "F.D. Petruzella, Programmable Logic Controllers (5th ed., McGraw-Hill, 2017), Ch. 6, 7, and 8"
  - "ISO 1219-1 (Fluid power systems and components - Graphical symbols) and ISO 6358 (Pneumatic fluid power - Flow-rate characteristics)"
  - "CHED Memorandum Order No. 97, Series of 2017 (Policies, Standards and Guidelines for the BSME Program)"
status: unread
board-subject: MD
tags:
  - mechatronics-engineering
  - fluid-power
  - hydraulics
  - pneumatics
  - electro-pneumatics
  - plc-sequencing
  - reading-pack
semester: 4th Year - 1st Semester
needs:
  - "[[Actuators, power electronics & drives]]"
  - "[[Pipe Flow, Losses and Networks]]"
  - "[[Digital logic, microcontrollers & PLCs]]"
---

# Pneumatic and Hydraulic Fluid Power Circuits and Electro-Pneumatic Actuation

> [!abstract] Overview
> - **Section 1** builds the hydraulic power unit (HPU) from reservoir to cooler, derives positive-displacement pump volumetric, mechanical, and overall efficiencies, and establishes the steady-state oil thermal balance (Worked Example 1).
> - **Section 2** examines hydraulic pressure-control valves (relief, unloading, reducing, sequence, and counterbalance) and compares meter-in, meter-out, and bleed-off flow circuits, including rod-end pressure intensification (Worked Example 2).
> - **Section 3** develops regenerative (differential) cylinder circuits, multi-cylinder synchronization methods, and gas-charged hydraulic accumulator sizing under isothermal and adiabatic gas laws (Worked Example 3).
> - **Section 4** applies the pipe-loss machinery of [[Pipe Flow, Losses and Networks]] to hydraulic suction, return, and pressure line sizing, laminar oil Darcy-Weisbach friction drop, and valve $C_v$ / $K_v$ flow factors (Worked Example 4).
> - **Section 5** covers compressed-air generation, air receiver tank sizing, sloped ring mains, point-of-use FRL conditioning, pneumatic logic valves (OR, AND, quick-exhaust, time-delay), and ISO 6358 choked sonic flow (Worked Example 5).
> - **Section 6** connects pneumatic power stages to electrical control via $24\text{ V}$ DC monostable and bistable solenoid valves, magnetic reed switches, indirect relay latching, flyback diode/Zener suppression, and fail-safe PLC interfacing (Worked Example 6).
> - **Section 7** develops systematic multi-actuator sequence design using displacement-step diagrams, trapped-signal identification, cascade group partitioning, and PLC step-counter (SFC) ladder logic (Worked Example 7).
> - **Section 8** provides seven folded self-checks, followed by the **Board-Exam Solving Guide (Under 3 Minutes)** and Appendices A through C.

**Sources.** A. Esposito, *Fluid Power with Applications* (7th ed., Pearson, 2009), Ch. 4 to 6, 8 to 11, 13, and 14, cited as *(Esposito Ch. n)*; W. Bolton, *Mechatronics* (7th ed., Pearson, 2019), Ch. 7 and 20, cited as *(Bolton Ch. n)*; A. Parr, *Hydraulics and Pneumatics* (3rd ed., Butterworth-Heinemann, 2011), cited as *(Parr Ch. n)*; P. Croser & F. Ebel, *Pneumatics: Basic Level* (Festo Didactic, 2002), cited as *(Festo Ch. n)*; F.D. Petruzella, *Programmable Logic Controllers* (5th ed., McGraw-Hill, 2017), cited as *(Petruzella Ch. n)*; and ISO 1219-1 / ISO 6358 standards. Worked examples are board-format problems built on these governing relations and verified in Python.

**How to read this pack.** Sections 1 through 4 cover closed-loop hydraulic circuit engineering (power packs, valve circuits, accumulators, and pressure-drop sizing). Sections 5 through 7 shift to compressed-air distribution, pneumatic logic, and electro-pneumatic relay/PLC sequencing. Every quantitative pattern is condensed into the Board-Exam Solving Guide before Appendix A.

**Assumed background.** Double-acting cylinder areas ($A_{\text{cap}}$, $A_{\text{rod}}$), basic extension/retraction force and speed equations, basic free air delivery (FAD), and ISO 1219 directional control valve notation (3/2, 4/2, 4/3, 5/2) from Section 6 of [[Actuators, power electronics & drives]]; Reynolds number, Hagen-Poiseuille laminar friction ($f = 64/Re$), Darcy-Weisbach head loss, and minor loss coefficients $K$ from [[Pipe Flow, Losses and Networks]]; and PLC scan cycles, fail-safe NC wiring, XIC/XIO/OTE ladder logic, TON/TOF timers, and CTU counters from Sections 5 and 6 of [[Digital logic, microcontrollers & PLCs]].

## 1. Hydraulic power units, positive-displacement pumps, and reservoir thermal balance

Stand beside a hydraulic press or injection molder and follow the steel braided hoses back to their source. They terminate at a floor-mounted **hydraulic power unit (HPU)**: a welded steel oil tank topped by an electric induction motor coupled to a compact positive-displacement pump, a cast-iron pressure relief block, a pressure gauge, an air-blast or shell-and-tube oil cooler, and a canister return filter. Every watt of mechanical force delivered at the cylinder starts at this unit, and almost every watt lost to friction or throttling ends up back in the tank as heat *(Esposito Ch. 4, 5; Parr Ch. 2)*.

### 1.1 HPU components and reservoir design

A hydraulic reservoir does far more than hold spare oil. Inside the tank, a vertical steel **baffle plate** separates the return pipe from the pump suction pipe. Hot, aerated oil returning from the actuators enters the settling bay, travels slowly around the baffle to release entrained air bubbles and drop metal wear particles to the bottom, and radiates heat through the tank walls before reaching the suction strainer *(Esposito Ch. 4; Parr Ch. 2)*.

> [!info] Hydraulic Power Unit (HPU)
> A **hydraulic power unit (HPU)** is the self-contained prime-mover and conditioning assembly that draws oil from a vented reservoir, delivers pressurized flow via a positive-displacement pump, limits maximum pressure with a relief valve, and cools and filters the return stream.
>
> Standard industrial sizing sets reservoir capacity at $V_{\text{res}} = 3\text{ to }5$ times the pump flow rate in liters per minute (so the entire tank volume turns over once every 3 to 5 minutes, giving air bubbles time to rise and oil time to cool).
>
> *(Esposito Ch. 4, 10)*

Two protective details prevent premature pump failure:
- **Suction strainer versus return filter:** The pump intake carries only a coarse mesh strainer ($100\text{ to }150\ \mu\text{m}$), never a fine micron filter. A fine filter on the suction side creates excessive vacuum drop and triggers **pump cavitation** (dissolved air and oil vapor flashing into bubbles that implode against pump gears or pistons). Fine filtration ($5\text{ to }25\ \mu\text{m}$) belongs on the return line or a dedicated pressure-line housing *(Esposito Ch. 10)*.
- **Mandatory relief valve immediately after the pump:** Because positive-displacement pumps (gear, vane, and axial-piston designs) force a fixed volume of oil per shaft revolution regardless of downstream resistance, dead-heading a closed valve without a relief valve bursts hoses or shears the drive shaft within milliseconds *(Esposito Ch. 5, 8)*.

> [!tip] Quick fact
> A positive-displacement hydraulic pump produces **flow**, not pressure. System pressure rises only to the level required to overcome external load resistance, line friction, or the relief valve setting *(Esposito Ch. 5)*.

### 1.2 Pump volumetric, mechanical, and overall efficiencies

A positive-displacement pump of geometric displacement $V_d$ ($\text{m}^3\text{/rev}$ or $\text{cm}^3\text{/rev}$) spinning at shaft speed $N$ ($\text{rpm}$) has a theoretical volumetric flow rate:

$$Q_{\text{th}} = V_d \cdot \frac{N}{60}$$

where $Q_{\text{th}}$ is in $\text{m}^3\text{/s}$ when $V_d$ is in $\text{m}^3\text{/rev}$. In a real pump, high discharge pressure $P$ forces a small fraction of oil backward through internal clearances (gear tips, vane edges, piston sleeves) back to the suction side. This internal leakage (slip) increases nearly linearly with pressure and lowers the **volumetric efficiency** $\eta_v$:

$$\eta_v = \frac{Q_{\text{act}}}{Q_{\text{th}}}$$

Similarly, mechanical friction in bearings, shaft seals, and sliding shoes plus fluid churning demand an actual input shaft torque $T_{\text{act}}$ larger than the ideal pressure-displacement torque $T_{\text{th}}$:

$$T_{\text{th}} = \frac{P\,V_d}{2\pi}, \qquad \eta_m = \frac{T_{\text{th}}}{T_{\text{act}}}$$

Multiplying both efficiencies yields the **overall pump efficiency** $\eta_o$, which equals the ratio of delivered hydraulic power $P_{\text{hyd}}$ to input shaft power $P_{\text{shaft}}$ *(Esposito Ch. 5)*:

$$\eta_o = \eta_v\,\eta_m = \frac{P_{\text{hyd}}}{P_{\text{shaft}}} = \frac{P\,Q_{\text{act}}}{T_{\text{act}}\,\omega}, \qquad \omega = \frac{2\pi N}{60}$$

| Pump Type | Typical Max Pressure (bar) | Typical $\eta_v$ (%) | Typical $\eta_o$ (%) | Displacement Control | Primary Industrial Role |
|---|---|---|---|---|---|
| External gear pump | $150\text{ to }250$ | $80\text{ to }90$ | $75\text{ to }85$ | Fixed only | Low-cost mobile equipment, lubrication, clamping |
| Vane pump (balanced) | $140\text{ to }210$ | $85\text{ to }92$ | $80\text{ to }88$ | Fixed or variable | Machine tools, quiet factory power packs |
| Axial-piston (swashplate) | $250\text{ to }420$ | $92\text{ to }97$ | $85\text{ to }92$ | Fixed or variable (pressure-compensated) | High-pressure presses, excavators, CNC servohydraulics |

### 1.3 Steady-state thermal balance and oil cooling

By conservation of energy, every watt of input shaft power that does not leave the hydraulic circuit as useful mechanical work at an actuator is converted directly into heat inside the oil *(Esposito Ch. 10)*:

$$\dot{Q}_{\text{heat}} = P_{\text{shaft}} - P_{\text{useful}} = \dot{Q}_{\text{pump}} + \sum (\Delta P_i\,Q_i)$$

where $\dot{Q}_{\text{pump}} = P_{\text{shaft}}(1 - \eta_o)$ is pump inefficiency heat and $\sum(\Delta P_i\,Q_i)$ sums every pressure drop across relief valves, throttling needles, directional valves, and tubing. If the reservoir surface alone cannot dissipate $\dot{Q}_{\text{heat}}$ to ambient air while holding oil temperature within the safe window ($45\text{ to }60\ ^\circ\text{C}$; above $65\ ^\circ\text{C}$, mineral oil oxidizes rapidly and drops in viscosity), a dedicated air-cooled or water-cooled heat exchanger must remove the difference.

![[fp-01-hpu-pump-efficiencies.webp|480]]
*Left: ISO 1219 hydraulic power unit schematic showing vented baffled reservoir, suction strainer, motor-driven pump, safety relief valve, oil cooler, and return micron filter. Right: Typical positive-displacement pump volumetric, mechanical, and overall efficiency curves versus discharge pressure, with Worked Example 1 marked at 180 bar. Based on Esposito Ch. 4 and 5.*

> [!example] Worked Example 1. Axial-Piston Pump Efficiencies, Shaft Power, and Oil Cooler Load *(Board-format worked example)*
> An axial-piston hydraulic pump has a geometric displacement $V_d = 45\text{ cm}^3\text{/rev}$ and runs at $N = 1450\text{ rpm}$. At a steady discharge pressure $P = 180\text{ bar}$ ($18.0\text{ MPa}$), the pump delivers $Q_{\text{act}} = 60.0\text{ L/min}$ while drawing an input shaft torque $T_{\text{act}} = 145\text{ N}\cdot\text{m}$. The hydraulic actuators on the machine perform $P_{\text{useful}} = 14.5\text{ kW}$ of average useful mechanical work. Determine: (a) volumetric, mechanical, and overall pump efficiencies; (b) hydraulic output power and input shaft power; (c) total heat load $\dot{Q}_{\text{heat}}$ entering the oil; and (d) the recommended reservoir volume range.
>
> **Basis.** Incompressible mineral oil; atmospheric suction pressure ($P_{\text{in}} \approx 0$ gauge); steady-state operation.
>
> **Step 1. Theoretical flow rate and volumetric efficiency**
> $$V_d = 45\text{ cm}^3\text{/rev} = 45 \times 10^{-6}\text{ m}^3\text{/rev}$$
> $$Q_{\text{th}} = V_d \cdot \frac{N}{60} = (45 \times 10^{-6}\text{ m}^3\text{/rev})\left(\frac{1450\text{ rev/min}}{60\text{ s/min}}\right) = 1.0875 \times 10^{-3}\text{ m}^3\text{/s} = 65.25\text{ L/min}$$
> $$\eta_v = \frac{Q_{\text{act}}}{Q_{\text{th}}} = \frac{60.0\text{ L/min}}{65.25\text{ L/min}} = 0.9195 \quad (91.95\%)$$
>
> **Step 2. Theoretical torque, mechanical efficiency, and overall efficiency**
> $$T_{\text{th}} = \frac{P\,V_d}{2\pi} = \frac{(18.0 \times 10^6\text{ N/m}^2)(45 \times 10^{-6}\text{ m}^3\text{/rev})}{2\pi} = 128.92\text{ N}\cdot\text{m}$$
> $$\eta_m = \frac{T_{\text{th}}}{T_{\text{act}}} = \frac{128.92\text{ N}\cdot\text{m}}{145\text{ N}\cdot\text{m}} = 0.8891 \quad (88.91\%)$$
> $$\eta_o = \eta_v\,\eta_m = (0.9195)(0.8891) = 0.8175 \quad (81.75\%)$$
>
> **Step 3. Hydraulic power, shaft power, heat load, and reservoir volume**
> $$Q_{\text{act}} = \frac{60.0\text{ L/min}}{60{,}000\text{ L/(min}\cdot\text{m}^3\text{/s)}} = 1.000 \times 10^{-3}\text{ m}^3\text{/s}$$
> $$P_{\text{hyd}} = P\,Q_{\text{act}} = (18.0 \times 10^6\text{ Pa})(1.000 \times 10^{-3}\text{ m}^3\text{/s}) = 18{,}000\text{ W} = 18.00\text{ kW}$$
> $$P_{\text{shaft}} = \frac{P_{\text{hyd}}}{\eta_o} = \frac{18.00\text{ kW}}{0.8175} = 22.02\text{ kW}$$
> $$\dot{Q}_{\text{heat}} = P_{\text{shaft}} - P_{\text{useful}} = 22.02\text{ kW} - 14.50\text{ kW} = 7.52\text{ kW}$$
> $$V_{\text{res}} = (3\text{ to }5) \times 60.0\text{ L/min} = 180\text{ to }300\text{ L}$$
>
> > [!success] Answer
> > (a) $\eta_v = 91.95\%$, $\eta_m = 88.91\%$, $\eta_o = 81.75\%$; (b) $P_{\text{hyd}} = 18.00\text{ kW}$, $P_{\text{shaft}} = 22.02\text{ kW}$; (c) $\dot{Q}_{\text{heat}} = 7.52\text{ kW}$ (of which $4.02\text{ kW}$ comes from pump inefficiency and $3.50\text{ kW}$ from valves and lines); (d) $V_{\text{res}} = 180\text{ to }300\text{ L}$.

## 2. Hydraulic pressure-control and flow-control circuits

A directional control valve decides *which way* a cylinder moves, as introduced in Section 6.3 of [[Actuators, power electronics & drives]]. To control *how hard* an actuator pushes, *in what order* two cylinders fire, and *how fast* a load moves without overheating the oil, hydraulic manifolds add two families of specialized spool valves: pressure-control valves and flow-control valves *(Esposito Ch. 8, 9; Parr Ch. 4)*.

### 2.1 Pressure-control valve family

All five standard pressure-control valves balance hydraulic pilot pressure against an adjustable spring, yet each differs in its normal state (closed vs. open), where its pilot signal comes from (internal vs. external), and where its spring chamber drains *(Esposito Ch. 8)*:

| Valve Type | Normal State | Pilot Source | Spring Drain | Engineering Job |
|---|---|---|---|---|
| **Pressure relief valve** | Normally closed | Internal (inlet $P$) | Internal (to tank $T$) | Limits maximum system pressure by dumping excess pump flow to tank |
| **Unloading valve** | Normally closed | External (remote line) | Internal (to tank $T$) | Dumps a high-flow pump to tank at near-zero pressure during high-pressure holding (hi-lo circuit) |
| **Pressure-reducing valve** | **Normally open** | Internal (downstream outlet) | **External** (separate drain to $T$) | Maintains a lower, constant pressure in a secondary branch (e.g., delicate clamp) |
| **Sequence valve** | Normally closed | Internal (upstream branch) | **External** (separate drain to $T$) | Blocks flow to Cylinder 2 until Cylinder 1 reaches its clamping pressure |
| **Counterbalance valve** | Normally closed | Internal (load port) + optional external assist | Internal (to tank $T$) | Creates controlled back-pressure under a vertical load so gravity cannot pull the piston down |

Two practical details explain why valves fail when misapplied:
- **Direct-acting versus pilot-operated relief valves:** A simple direct-acting poppet relief valve cracks open at its **cracking pressure** (say $100\text{ bar}$), but as flow increases, compressing the stiff spring further forces pressure to climb by $15\text{ to }30\%$ (**pressure override**) before passing full pump flow. A **pilot-operated (compound) relief valve** uses a tiny pilot poppet to vent the back of a balanced main spool, shrinking pressure override to $3\text{ to }5\%$ and eliminating high-flow chatter *(Esposito Ch. 8)*.
- **Why sequence and pressure-reducing valves require an external drain:** In a relief valve, the outlet is already at tank pressure ($0\text{ bar}$), so the spring chamber can drain internally into the outlet port. In a sequence valve or pressure-reducing valve, the **outlet port is pressurized** whenever the secondary cylinder works! If the spring chamber were drained internally into the pressurized outlet, outlet back-pressure would add directly to the spring force and lock the valve shut *(Esposito Ch. 8)*.
- **Counterbalance setting rule:** A counterbalance valve supporting a hanging vertical load $W$ on the rod-end area $A_{\text{rod}}$ is typically set to $1.3 \times (W / A_{\text{rod}})$ so the load stays locked statically, and an external pilot line from the cap-end lowering port assists opening during controlled descent.

> [!tip] Quick fact
> **Pressure-reducing valves** are the only **normally open** valves in the standard hydraulic pressure-control family; relief, unloading, sequence, and counterbalance valves are all normally closed. Both sequence valves and pressure-reducing valves require an **external drain** straight to the reservoir *(Esposito Ch. 8)*.

### 2.2 Flow-control circuits and rod-end pressure intensification

Section 6.3 of [[Actuators, power electronics & drives]] introduced the directional check-plus-needle flow control valve and the basic distinction between meter-in and meter-out. At the circuit level, three speed-control architectures trade load stiffness against energy efficiency *(Esposito Ch. 9; Parr Ch. 5)*:

1. **Meter-in (throttling fluid entering the cylinder):** The fixed-displacement pump runs continuously at the relief-valve setting $P_{\text{relief}}$ while excess pump flow $Q_{\text{spill}} = Q_{\text{pump}} - Q_{\text{cap}}$ dumps over the relief valve as heat. Meter-in handles resistive pushing loads well, but loses control completely under an overrunning (pulling) load because nothing restricts the exiting oil.
2. **Meter-out (throttling fluid leaving the cylinder):** Again, the pump runs at $P_{\text{relief}}$ and spills excess flow across the relief valve, so efficiency is identical to meter-in. However, the trapped oil on the rod side creates positive back-pressure $P_{\text{rod}}$ that holds overrunning loads smoothly and prevents stick-slip.
   - **Pressure intensification hazard:** Write the steady-state force balance on the piston during meter-out extension (neglecting friction):
     $$P_{\text{relief}}\,A_{\text{cap}} = F_{\text{load}} + P_{\text{rod}}\,A_{\text{rod}} \implies P_{\text{rod}} = \frac{P_{\text{relief}}\,A_{\text{cap}} - F_{\text{load}}}{A_{\text{rod}}}$$
     If the external load suddenly drops to zero ($F_{\text{load}} = 0$, such as a drill bit breaking through a steel plate), rod-end pressure spikes to:
     $$P_{\text{rod,max}} = P_{\text{relief}} \left(\frac{A_{\text{cap}}}{A_{\text{rod}}}\right) > P_{\text{relief}}$$
     With a heavy $2:1$ rod area ratio, rod-side pressure doubles the relief setting and can blow rod seals or burst hoses rated only for $P_{\text{relief}}$ *(Esposito Ch. 9)*.
3. **Bleed-off (bypassing excess flow to tank before the cylinder):** The flow-control needle sits in a parallel branch off the main pressure line, bleeding excess flow $Q_{\text{bleed}} = Q_{\text{pump}} - Q_{\text{cap}}$ directly to tank at the *load-induced* pressure $P_{\text{load}} = F_{\text{load}}/A_{\text{cap}}$ rather than at $P_{\text{relief}}$. Because pump pressure drops from $P_{\text{relief}}$ down to $P_{\text{load}}$, bleed-off slashes power consumption and oil heating. Its drawbacks are that it cannot hold overrunning loads, and speed accuracy suffers slightly because pump volumetric slip varies with load pressure.

When load pressure fluctuates widely, a plain needle orifice lets flow vary as $Q \propto \sqrt{\Delta P}$. A **pressure-compensated flow control valve** adds a hydrostat spool that maintains a constant $\Delta P$ across the metering orifice regardless of load swings, holding cylinder speed constant *(Esposito Ch. 9)*.

![[fp-02-pressure-flow-circuits.webp|480]]
*Left: (a) Sequence-valve circuit clamping Cylinder 1 before advancing Cylinder 2 (with external drain and bypass check); (b) Counterbalance valve holding a vertical overrunning load with cap-line pilot assist. Right: Worked Example 2 power split comparing meter-out throttling loss against bleed-off efficiency at a 40 kN load. Based on Esposito Ch. 8 and 9.*

> [!example] Worked Example 2. Meter-Out Pressure Intensification versus Bleed-Off Power Efficiency *(Board-format worked example)*
> A double-acting hydraulic cylinder with bore $D_p = 100\text{ mm}$ and rod diameter $d_r = 60\text{ mm}$ extends at a controlled speed $v = 40\text{ mm/s}$ against a resistive load $F_{\text{load}} = 40\text{ kN}$. A fixed-displacement pump supplies $Q_{\text{pump}} = 30.0\text{ L/min}$ with its pressure relief valve set at $P_{\text{relief}} = 12.0\text{ MPa}$ ($120\text{ bar}$). Neglecting seal friction and line losses, determine: (a) required cap-end flow, rod-end exit flow, and excess flow; (b) for a **meter-out** circuit, the rod-end pressure $P_{\text{rod}}$ under the $40\text{ kN}$ load and the peak intensified pressure if the load suddenly drops to zero; and (c) the pump hydraulic input power, heat generated, and circuit efficiency for **meter-out** versus **bleed-off** speed control.
>
> **Basis.** Fixed-displacement pump ($Q_{\text{pump}} = 30.0\text{ L/min} = 5.00 \times 10^{-4}\text{ m}^3\text{/s}$); frictionless piston; tank pressure $= 0\text{ MPa}$ gauge.
>
> **Step 1. Cylinder areas and flow rates**
> $$A_{\text{cap}} = \frac{\pi}{4}(0.100\text{ m})^2 = 7.854 \times 10^{-3}\text{ m}^2 = 78.54\text{ cm}^2$$
> $$A_{\text{rod}} = \frac{\pi}{4}\left[(0.100\text{ m})^2 - (0.060\text{ m})^2\right] = 5.027 \times 10^{-3}\text{ m}^2 = 50.27\text{ cm}^2$$
> $$Q_{\text{cap}} = A_{\text{cap}}\,v = (7.854 \times 10^{-3}\text{ m}^2)(0.040\text{ m/s}) = 3.142 \times 10^{-4}\text{ m}^3\text{/s} = 18.85\text{ L/min}$$
> $$Q_{\text{rod}} = A_{\text{rod}}\,v = (5.027 \times 10^{-3}\text{ m}^2)(0.040\text{ m/s}) = 2.011 \times 10^{-4}\text{ m}^3\text{/s} = 12.06\text{ L/min}$$
> $$Q_{\text{excess}} = Q_{\text{pump}} - Q_{\text{cap}} = 30.0 - 18.85 = 11.15\text{ L/min}$$
>
> **Step 2. Meter-out rod-end pressure (loaded and no-load intensification)**
> Because $11.15\text{ L/min}$ spills over the relief valve, cap-end pressure is fixed at $P_{\text{cap}} = P_{\text{relief}} = 12.0\text{ MPa}$:
> $$P_{\text{rod,loaded}} = \frac{P_{\text{relief}}\,A_{\text{cap}} - F_{\text{load}}}{A_{\text{rod}}} = \frac{(12.0 \times 10^6\text{ Pa})(7.854 \times 10^{-3}\text{ m}^2) - 40{,}000\text{ N}}{5.027 \times 10^{-3}\text{ m}^2} = 10.79\text{ MPa}\ (107.9\text{ bar})$$
> If $F_{\text{load}}$ drops suddenly to $0$:
> $$P_{\text{rod,max}} = P_{\text{relief}}\left(\frac{A_{\text{cap}}}{A_{\text{rod}}}\right) = (12.0\text{ MPa})\left(\frac{78.54}{50.27}\right) = 18.75\text{ MPa}\ (187.5\text{ bar})$$
>
> **Step 3. Power, heat loss, and efficiency: meter-out versus bleed-off**
> $$P_{\text{useful}} = F_{\text{load}}\,v = (40{,}000\text{ N})(0.040\text{ m/s}) = 1600\text{ W} = 1.60\text{ kW}$$
> - **Meter-out:**
> $$P_{\text{in,MO}} = P_{\text{relief}}\,Q_{\text{pump}} = (12.0 \times 10^6\text{ Pa})(5.00 \times 10^{-4}\text{ m}^3\text{/s}) = 6.00\text{ kW}$$
> $$\dot{Q}_{\text{heat,MO}} = 6.00 - 1.60 = 4.40\text{ kW}, \qquad \eta_{\text{MO}} = \frac{1.60}{6.00} = 26.7\%$$
> - **Bleed-off** (rod end vented to tank, $P_{\text{rod}} = 0$):
> $$P_{\text{cap,BO}} = \frac{F_{\text{load}}}{A_{\text{cap}}} = \frac{40{,}000\text{ N}}{7.854 \times 10^{-3}\text{ m}^2} = 5.093\text{ MPa}\ (50.9\text{ bar})$$
> $$P_{\text{in,BO}} = P_{\text{cap,BO}}\,Q_{\text{pump}} = (5.093 \times 10^6\text{ Pa})(5.00 \times 10^{-4}\text{ m}^3\text{/s}) = 2.55\text{ kW}$$
> $$\dot{Q}_{\text{heat,BO}} = 2.55 - 1.60 = 0.95\text{ kW}, \qquad \eta_{\text{BO}} = \frac{1.60}{2.55} = 62.8\%$$
>
> > [!success] Answer
> > (a) $Q_{\text{cap}} = 18.85\text{ L/min}$, $Q_{\text{rod}} = 12.06\text{ L/min}$, $Q_{\text{excess}} = 11.15\text{ L/min}$; (b) $P_{\text{rod}} = 10.79\text{ MPa}$ loaded, spiking to $18.75\text{ MPa}$ ($1.56 \times P_{\text{relief}}$) at zero load; (c) Meter-out draws $6.00\text{ kW}$ ($4.40\text{ kW}$ heat, $\eta = 26.7\%$), whereas bleed-off draws $2.55\text{ kW}$ ($0.95\text{ kW}$ heat, $\eta = 62.8\%$).

## 3. Regenerative circuits, synchronization, and hydraulic accumulators

Presses, log splitters, and injection molders spend much of their cycle closing rapidly under light load before applying full tonnage for a brief instant. Sizing a single fixed pump for both fast approach and peak force wastes motor horsepower and requires a massive reservoir. Hydraulic designers solve this with three classic circuit techniques: regenerative extension, synchronized motion, and gas-charged accumulators *(Esposito Ch. 9, 10)*.

### 3.1 Regenerative (differential) cylinder circuit

In a **regenerative hydraulic circuit**, the directional valve connects **both** the cap-end port and the rod-end port to the pump pressure line $P$ during extension. Why does the cylinder still extend if both sides see the exact same pressure $P$? Because the cap-end area $A_{\text{cap}}$ is larger than the rod-end annular area $A_{\text{rod}}$ by exactly the cross-sectional area of the steel piston rod $A_{\text{rod,bar}} = \frac{\pi}{4}d_r^2$!

The net extending force equals the difference between the two opposing fluid forces *(Esposito Ch. 9)*:

$$F_{\text{ext,reg}} = P\,A_{\text{cap}} - P\,A_{\text{rod}} = P\,(A_{\text{cap}} - A_{\text{rod}}) = P\,A_{\text{rod,bar}}$$

As the piston moves forward at speed $v_{\text{ext,reg}}$, oil displaced out of the rod end ($Q_{\text{rod}} = A_{\text{rod}}\,v_{\text{ext,reg}}$) cannot return to tank; it recirculates back into the supply tee and adds to the pump flow $Q_p$:

$$Q_{\text{cap}} = Q_p + Q_{\text{rod}} \implies A_{\text{cap}}\,v_{\text{ext,reg}} = Q_p + A_{\text{rod}}\,v_{\text{ext,reg}}$$

Solving for the regenerative extension speed gives:

$$v_{\text{ext,reg}} = \frac{Q_p}{A_{\text{cap}} - A_{\text{rod}}} = \frac{Q_p}{A_{\text{rod,bar}}}$$

Because $A_{\text{rod,bar}} < A_{\text{cap}}$, regenerative mode trades force for speed at constant hydraulic power ($F_{\text{ext,reg}}\,v_{\text{ext,reg}} = P\,Q_p$). Setting $v_{\text{ext,reg}} = v_{\text{ret}}$ gives the **equal-speed condition**:

$$\frac{Q_p}{A_{\text{rod,bar}}} = \frac{Q_p}{A_{\text{rod}}} \implies A_{\text{rod,bar}} = A_{\text{rod}} \implies A_{\text{cap}} = 2\,A_{\text{rod}} \implies D_p = \sqrt{2}\,d_r \approx 1.414\,d_r$$

> [!tip] Quick fact
> In a regenerative circuit, **both** extension speed and extension force are governed by the **piston rod cross-sectional area** $A_{\text{rod,bar}} = \frac{\pi}{4}d_r^2$, not the bore area. When $A_{\text{cap}} = 2\,A_{\text{rod}}$ ($D_p = \sqrt{2}\,d_r$), regenerative extension speed equals standard retraction speed *(Esposito Ch. 9)*.

### 3.2 Cylinder synchronization

Connecting two identical hydraulic cylinders in parallel to one pump will **not** make them move at the same speed. Pressurized oil always follows the path of least resistance: the cylinder carrying the lighter load (or lower seal friction) strokes completely to its end stop before pressure builds enough to start the heavier cylinder. Four engineering methods synchronize multiple cylinders *(Esposito Ch. 9)*:
- **Mechanical tie-bar or rack-and-pinion:** Rigidly couples the two rods; simplest and exact if the frame can handle torsional racking moments.
- **Series connection (master-slave):** The rod-end exhaust of Cylinder 1 feeds the cap-end inlet of Cylinder 2. For equal strokes and speeds, the rod-end annular area of Cylinder 1 must equal the cap-end bore area of Cylinder 2 ($A_{\text{rod},1} = A_{\text{cap},2}$), and pump pressure must overcome the sum of both loads.
- **Rotary gear flow divider:** Two mechanically coupled hydraulic gear motors split pump flow into equal streams regardless of load imbalance (within $\pm 2\text{ to }3\%$ volumetric slip).
- **Closed-loop electrohydraulic synchronization:** Linear position transducers (LVDT or magnetostrictive rods) feed a PLC or motion controller driving individual proportional valves on each cylinder (achieving sub-millimeter accuracy).

### 3.3 Gas-charged hydraulic accumulators

A **hydraulic accumulator** is a forged steel pressure vessel storing pressurized oil against a compressible nitrogen ($\text{N}_2$) gas bladder, piston, or diaphragm. (Never charge a hydraulic accumulator with compressed air or oxygen: oil mist plus high-pressure oxygen causes a violent diesel-like explosion.) Accumulators serve three roles: supplying short bursts of high flow so a smaller pump can be used, absorbing hydraulic shock (water hammer) and pump pressure ripple, and compensating for thermal oil expansion or internal leakage during long clamping holds *(Esposito Ch. 10; Parr Ch. 6)*.

> [!info] Accumulator Precharge Pressure ($P_0$)
> **Precharge pressure** $P_0$ is the dry nitrogen pressure charged into the empty accumulator before any hydraulic oil enters ($V = V_0$, the total gas volume of the shell).
>
> For energy-storage applications, standard practice sets $P_0 = 0.85\text{ to }0.90\,P_{\min}$ (below minimum working pressure $P_2$) so the bladder never bottoms out harshly against the bottom poppet during discharge. All gas-law calculations must use **absolute pressure** ($P_{\text{abs}} = P_{\text{gauge}} + P_{\text{atm}}$).
>
> *(Esposito Ch. 10)*

Let the nitrogen gas occupy total volume $V_0$ at precharge $P_0$, compress to $V_3$ at maximum working pressure $P_3$, and expand to $V_2$ at minimum working pressure $P_2$. The usable oil volume delivered between $P_3$ and $P_2$ is $\Delta V = V_2 - V_3$. Applying the polytropic gas law $P V^n = \text{const}$:

- **Isothermal charging and discharging ($n = 1.0$, slow cycles $> 3\text{ min}$ where gas stays at ambient temperature):**
  $$P_0 V_0 = P_2 V_2 = P_3 V_3 \implies \Delta V = V_0\left(\frac{P_0}{P_2} - \frac{P_0}{P_3}\right) \implies V_0 = \frac{\Delta V}{(P_0/P_2) - (P_0/P_3)}$$
- **Slow isothermal charging ($P_0 \to P_3$, $n = 1.0$) followed by rapid adiabatic discharging ($P_3 \to P_2$, $n = 1.4$ for $\text{N}_2$):**
  $$V_3 = V_0\frac{P_0}{P_3}, \qquad V_2 = V_3\left(\frac{P_3}{P_2}\right)^{1/n} \implies V_0 = \frac{\Delta V}{(P_0/P_3)\left[(P_3/P_2)^{1/n} - 1\right]}$$

Because adiabatic expansion cools the nitrogen gas, its pressure drops faster than an isothermal expansion, requiring a **larger** accumulator shell $V_0$ to deliver the same usable oil volume $\Delta V$ *(Esposito Ch. 10)*.

![[fp-03-regen-accumulator.webp|480]]
*Left: Regenerative hydraulic extension recirculating rod-end oil into the cap-end supply port so net force and speed depend on the rod cross-section $A_{\text{rod,bar}}$. Right: Nitrogen gas $P$-$V$ states for Worked Example 3 comparing isothermal slow charge ($n = 1.0$) against rapid adiabatic discharge ($n = 1.4$) delivering $\Delta V = 4.0\text{ L}$. Based on Esposito Ch. 9 and 10.*

> [!example] Worked Example 3. Regenerative Cylinder Sizing and Bladder Accumulator Volume *(Board-format worked example)*
> **(Part A, Regenerative Circuit):** A double-acting hydraulic cylinder has bore $D_p = 80\text{ mm}$ and standard ISO rod diameter $d_r = 56\text{ mm}$. A pump supplies $Q_p = 24.0\text{ L/min}$ at $P = 10.0\text{ MPa}$ ($100\text{ bar}$). Neglecting losses, compute: (a) standard extension speed and force; (b) regenerative extension speed, force, and total cap-end flow rate; and (c) standard retraction speed.
> **(Part B, Accumulator Sizing):** A nitrogen-charged bladder accumulator must deliver $\Delta V = 4.0\text{ L}$ of usable oil between maximum system pressure $P_3 = 210\text{ bar abs}$ and minimum working pressure $P_2 = 140\text{ bar abs}$, with precharge $P_0 = 0.90\,P_2 = 126\text{ bar abs}$. Calculate the required nominal gas volume $V_0$ for: (a) slow isothermal discharge ($n = 1.0$), and (b) slow isothermal charge followed by rapid adiabatic discharge ($n = 1.4$).
>
> **Basis.** Incompressible oil in Part A ($Q_p = 24.0\text{ L/min} = 4.00 \times 10^{-4}\text{ m}^3\text{/s}$); ideal-gas nitrogen ($k = 1.4$) with absolute pressures in Part B.
>
> **Step 1. Cylinder areas (Part A)**
> $$A_{\text{cap}} = \frac{\pi}{4}(0.080\text{ m})^2 = 5.027 \times 10^{-3}\text{ m}^2 = 50.27\text{ cm}^2$$
> $$A_{\text{rod,bar}} = \frac{\pi}{4}(0.056\text{ m})^2 = 2.463 \times 10^{-3}\text{ m}^2 = 24.63\text{ cm}^2$$
> $$A_{\text{rod}} = A_{\text{cap}} - A_{\text{rod,bar}} = 50.27 - 24.63 = 25.64\text{ cm}^2 = 2.564 \times 10^{-3}\text{ m}^2$$
>
> **Step 2. Standard extension, regenerative extension, and retraction (Part A)**
> $$v_{\text{ext,std}} = \frac{Q_p}{A_{\text{cap}}} = \frac{4.00 \times 10^{-4}\text{ m}^3\text{/s}}{5.027 \times 10^{-3}\text{ m}^2} = 0.0796\text{ m/s} = 79.6\text{ mm/s}$$
> $$F_{\text{ext,std}} = P\,A_{\text{cap}} = (10.0 \times 10^6\text{ Pa})(5.027 \times 10^{-3}\text{ m}^2) = 50.27\text{ kN}$$
> $$v_{\text{ext,reg}} = \frac{Q_p}{A_{\text{rod,bar}}} = \frac{4.00 \times 10^{-4}\text{ m}^3\text{/s}}{2.463 \times 10^{-3}\text{ m}^2} = 0.1624\text{ m/s} = 162.4\text{ mm/s}$$
> $$F_{\text{ext,reg}} = P\,A_{\text{rod,bar}} = (10.0 \times 10^6\text{ Pa})(2.463 \times 10^{-3}\text{ m}^2) = 24.63\text{ kN}$$
> $$Q_{\text{cap,reg}} = A_{\text{cap}}\,v_{\text{ext,reg}} = (5.027 \times 10^{-3}\text{ m}^2)(0.1624\text{ m/s}) = 8.163 \times 10^{-4}\text{ m}^3\text{/s} = 48.98\text{ L/min}$$
> (Notice that the cap port and regenerative DCV must be sized for $49.0\text{ L/min}$, more than double the $24.0\text{ L/min}$ pump!)
> $$v_{\text{ret}} = \frac{Q_p}{A_{\text{rod}}} = \frac{4.00 \times 10^{-4}\text{ m}^3\text{/s}}{2.564 \times 10^{-3}\text{ m}^2} = 0.1560\text{ m/s} = 156.0\text{ mm/s}$$
>
> **Step 3. Accumulator sizing under isothermal versus rapid adiabatic discharge (Part B)**
> - Isothermal ($n = 1.0$):
> $$V_{0,\text{iso}} = \frac{\Delta V}{(P_0/P_2) - (P_0/P_3)} = \frac{4.0\text{ L}}{(126/140) - (126/210)} = \frac{4.0\text{ L}}{0.9000 - 0.6000} = 13.33\text{ L}$$
> - Slow isothermal charge ($P_0 \to P_3$), rapid adiabatic discharge ($P_3 \to P_2$, $n = 1.4$):
> $$V_{0,\text{ad}} = \frac{\Delta V}{(P_0/P_3)\left[(P_3/P_2)^{1/1.4} - 1\right]} = \frac{4.0\text{ L}}{(126/210)\left[(210/140)^{0.7143} - 1\right]} = \frac{4.0\text{ L}}{(0.6000)(1.3359 - 1)} = 19.85\text{ L}$$
>
> > [!success] Answer
> > **Part A:** (a) $v_{\text{ext,std}} = 79.6\text{ mm/s}$, $F_{\text{ext,std}} = 50.27\text{ kN}$; (b) $v_{\text{ext,reg}} = 162.4\text{ mm/s}$, $F_{\text{ext,reg}} = 24.63\text{ kN}$, $Q_{\text{cap,reg}} = 48.98\text{ L/min}$; (c) $v_{\text{ret}} = 156.0\text{ mm/s}$. **Part B:** $V_{0,\text{iso}} = 13.33\text{ L}$ (slow cycle) and $V_{0,\text{ad}} = 19.85\text{ L}$ (rapid discharge; select a standard $20\text{ L}$ bladder accumulator).

## 4. Hydraulic line sizing, valve flow coefficients ($C_v$), and pressure-drop analysis

Every meter of steel hydraulic tubing, every $90^\circ$ elbow, and every directional control valve spool extracts pressure from the oil stream and turns it into heat. Here, the pipe-flow relations of [[Pipe Flow, Losses and Networks]] apply directly, with one essential physical twist: mineral hydraulic oil (ISO VG 32 or VG 46) has a kinematic viscosity $30\text{ to }50$ times higher than water, so hydraulic pressure lines frequently operate in **laminar flow** ($Re < 2300$) even at velocities of $3\text{ to }5\text{ m/s}$ *(Esposito Ch. 4; Parr Ch. 6)*.

### 4.1 Recommended hydraulic fluid velocities and tubing sizing

Selecting tube inside diameter $D$ balances two competing penalties: an undersized tube drives pressure drop up sharply (proportional to $D^{-4}$ in laminar flow and $D^{-5}$ in turbulent flow), whereas an oversized tube adds heavy wall thickness, cost, and stiff routing. Industry guidelines fix allowable fluid velocity $V = Q / (\frac{\pi}{4}D^2)$ by line function *(Esposito Ch. 4, 10)*:

| Hydraulic Line Type | Recommended Velocity $V$ | Minimum Inside Diameter $D_{\min}$ | Physical Reason for Limit |
|---|---|---|---|
| **Pump suction line** | $0.6\text{ to }1.2\text{ m/s}$ | $\sqrt{\dfrac{4Q}{\pi V_{\max}}}$ | Prevents vacuum drop below oil vapor pressure (avoids pump cavitation) |
| **Return line** | $1.5\text{ to }3.0\text{ m/s}$ | $\sqrt{\dfrac{4Q}{\pi V_{\max}}}$ | Keeps back-pressure low on cylinder rod seals and valve drains |
| **Pressure line** | $3.0\text{ to }6.0\text{ m/s}$ | $\sqrt{\dfrac{4Q}{\pi V_{\max}}}$ | Limits friction heat loss and transient pressure surges (water hammer) |

Once a standard tube ID $D$ is chosen, compute velocity $V$, Reynolds number $Re = VD/\nu$, and pressure drop using Darcy-Weisbach and minor-loss coefficients $K$ from [[Pipe Flow, Losses and Networks]]:

$$\Delta P_f = f\left(\frac{L}{D}\right)\frac{\rho V^2}{2}, \qquad \Delta P_{\text{minor}} = \left(\sum K\right)\frac{\rho V^2}{2}$$

When $Re < 2300$, flow is laminar and $f = 64/Re$ (Hagen-Poiseuille exact result, independent of pipe wall roughness!). When $Re > 4000$, flow is turbulent and $f$ comes from the Moody chart or Colebrook-White / Swamee-Jain equation.

### 4.2 Valve flow coefficients ($C_v$ and $K_v$)

Internal passages inside spool valves and poppet cartridges are too twisted for a single geometric orifice diameter. Manufacturers instead publish a single tested capacity rating: the **flow coefficient $C_v$** (US customary) or **metric flow factor $K_v$** (SI) *(Esposito Ch. 4, 8)*:

> [!info] Valve Flow Coefficient ($C_v$) and Metric Flow Factor ($K_v$)
> **$C_v$** is the volumetric flow rate of water ($SG = 1.0$) in US gallons per minute ($\text{gpm}$) that passes through a fully open valve with a $1\text{ psi}$ pressure drop. **$K_v$** is the metric equivalent in $\text{m}^3\text{/h}$ of water at a $1\text{ bar}$ pressure drop.
>
> Liquid flow relations:
> $$Q_{\text{gpm}} = C_v\sqrt{\frac{\Delta P_{\text{psi}}}{SG}}, \qquad Q_{\text{m}^3\text{/h}} = K_v\sqrt{\frac{\Delta P_{\text{bar}}}{SG}}, \qquad K_v = 0.865\,C_v$$
>
> Rearranged for valve pressure drop: $\Delta P_{\text{bar}} = SG \left(\dfrac{Q_{\text{m}^3\text{/h}}}{K_v}\right)^2$.
>
> *(Esposito Ch. 4, 8; ISO 6358)*

For a sharp-edged hydraulic metering orifice of cross-sectional area $A_o$ and discharge coefficient $C_d$ (typically $0.60\text{ to }0.65$), the fundamental SI orifice equation is:

$$Q = C_d\,A_o\sqrt{\frac{2\,\Delta P}{\rho}}$$

> [!tip] Quick fact
> In laminar hydraulic oil flow ($Re < 2300$), Darcy-Weisbach pressure drop scales inversely with the **fourth power** of internal diameter ($\Delta P_f \propto 1/D^4$). Cutting a hydraulic tube ID in half increases its friction pressure drop by a factor of $16$!

![[fp-04-line-sizing-cv.webp|480]]
*Left: Component-by-component pressure-drop breakdown for Worked Example 4 at $Q = 45\text{ L/min}$ (ISO VG 46 oil). Right: Laminar Darcy-Weisbach friction drop versus internal tube diameter showing the $D^{-4}$ steep rise below the recommended $3\text{ to }6\text{ m/s}$ velocity band. Based on Esposito Ch. 4 and Pipe Flow, Losses and Networks.*

> [!example] Worked Example 4. Hydraulic Tube Sizing, Laminar Friction Drop, and Valve $K_v$ Loss *(Board-format worked example)*
> A hydraulic power pack pumps $Q = 45.0\text{ L/min}$ of ISO VG 46 mineral oil ($\rho = 870\text{ kg/m}^3$, $SG = 0.87$, kinematic viscosity $\nu = 46\text{ cSt} = 46 \times 10^{-6}\text{ m}^2\text{/s}$ at $40\ ^\circ\text{C}$) through a $L = 12.0\text{ m}$ steel pressure line containing four $90^\circ$ elbows ($K = 0.9$ each), one in-line check valve ($K = 2.0$), and a 4/3 directional control valve rated at $K_v = 3.0\text{ m}^3\text{/h}$ ($C_v = 3.47$). Determine: (a) minimum required suction tube ID ($V_{\max} = 1.0\text{ m/s}$) and pressure tube ID ($V_{\max} = 4.5\text{ m/s}$); (b) actual velocity, Reynolds number, and flow regime in a selected $16\text{ mm}$ ID pressure tube; (c) straight-tube friction drop $\Delta P_f$, minor fitting drop $\Delta P_{\text{minor}}$, and DCV pressure drop $\Delta P_{\text{valve}}$; and (d) total pressure drop and wasted hydraulic power.
>
> **Basis.** Steady, isothermal oil flow at $40\ ^\circ\text{C}$; $Q = 45.0\text{ L/min} = 7.50 \times 10^{-4}\text{ m}^3\text{/s} = 2.70\text{ m}^3\text{/h}$.
>
> **Step 1. Minimum suction and pressure line inside diameters**
> $$D_{\min,\text{suction}} = \sqrt{\frac{4Q}{\pi V_{\max}}} = \sqrt{\frac{4(7.50 \times 10^{-4}\text{ m}^3\text{/s})}{\pi(1.0\text{ m/s})}} = 0.03090\text{ m} = 30.9\text{ mm} \quad (\text{select } 32\text{ mm ID})$$
> $$D_{\min,\text{press}} = \sqrt{\frac{4(7.50 \times 10^{-4}\text{ m}^3\text{/s})}{\pi(4.5\text{ m/s})}} = 0.01457\text{ m} = 14.6\text{ mm} \quad (\text{select } 16\text{ mm ID})$$
>
> **Step 2. Velocity, Reynolds number, and laminar friction factor in $D = 16\text{ mm}$ tube**
> $$V = \frac{Q}{\frac{\pi}{4}D^2} = \frac{7.50 \times 10^{-4}\text{ m}^3\text{/s}}{\frac{\pi}{4}(0.016\text{ m})^2} = 3.730\text{ m/s}$$
> $$Re = \frac{V D}{\nu} = \frac{(3.730\text{ m/s})(0.016\text{ m})}{46 \times 10^{-6}\text{ m}^2\text{/s}} = 1297.5 < 2300 \quad (\text{laminar flow})$$
> $$f = \frac{64}{Re} = \frac{64}{1297.5} = 0.04933$$
>
> **Step 3. Friction, minor, and DCV pressure drops**
> $$\frac{\rho V^2}{2} = \frac{(870\text{ kg/m}^3)(3.730\text{ m/s})^2}{2} = 6052\text{ Pa}$$
> $$\Delta P_f = f\left(\frac{L}{D}\right)\frac{\rho V^2}{2} = (0.04933)\left(\frac{12.0\text{ m}}{0.016\text{ m}}\right)(6052\text{ Pa}) = 223{,}920\text{ Pa} = 2.24\text{ bar}$$
> $$\sum K = 4(0.9) + 2.0 = 5.6 \implies \Delta P_{\text{minor}} = (5.6)(6052\text{ Pa}) = 33{,}900\text{ Pa} = 0.34\text{ bar}$$
> $$\Delta P_{\text{valve}} = SG\left(\frac{Q_{\text{m}^3\text{/h}}}{K_v}\right)^2 = (0.87)\left(\frac{2.70\text{ m}^3\text{/h}}{3.0\text{ m}^3\text{/h}}\right)^2 = 0.705\text{ bar} = 70.5\text{ kPa}$$
>
> **Step 4. Total pressure drop and power loss**
> $$\Delta P_{\text{total}} = 2.239 + 0.339 + 0.705 = 3.283\text{ bar} = 328.3\text{ kPa}$$
> $$P_{\text{loss}} = \Delta P_{\text{total}}\,Q = (328{,}300\text{ Pa})(7.50 \times 10^{-4}\text{ m}^3\text{/s}) = 246.2\text{ W}$$
>
> > [!success] Answer
> > (a) $D_{\min,\text{suction}} = 30.9\text{ mm}$ ($32\text{ mm}$ nominal), $D_{\min,\text{press}} = 14.6\text{ mm}$ ($16\text{ mm}$ nominal); (b) $V = 3.73\text{ m/s}$, $Re = 1298$ (laminar); (c) $\Delta P_f = 2.24\text{ bar}$, $\Delta P_{\text{minor}} = 0.34\text{ bar}$, $\Delta P_{\text{valve}} = 0.71\text{ bar}$; (d) $\Delta P_{\text{total}} = 3.28\text{ bar}$, $P_{\text{loss}} = 246.2\text{ W}$.

## 5. Pneumatic systems: air preparation, logic valves, and compressible flow

Hydraulic oil behaves almost like a rigid liquid rod, so a pump can push against a load with millimeter stiffness and pressures above $200\text{ bar}$. Compressed air is the opposite: it is light, clean, fast, and exhausts straight to the room without return piping, but it compresses like a spring. Operating pressure in industrial pneumatic plants is standardized around $6\text{ to }7\text{ bar}$ gauge (rarely above $10\text{ bar}$) because the energy cost of compressing air rises sharply with pressure ratio and leakage through tiny fittings scales linearly with supply pressure.

### 5.1 Air generation, receiver sizing, and the FRL unit

A plant air system starts at the compressor (reciprocating piston or rotary screw), passes through an aftercooler and moisture separator, and fills a steel **air receiver** tank before entering the distribution ring main. The receiver does three physical jobs: it damps compressor pulsations, cools the air so water condenses out at the bottom drain, and stores a finite mass of air to carry short demand surges that exceed the compressor's continuous free-air delivery (FAD).

Because air mass inside a constant-volume receiver of volume $V_r$ at nearly constant ambient temperature follows Boyle's law ($m \propto P V_r$), the free-air volume released when tank pressure falls from $P_{\max}$ to $P_{\min}$ is:

$$V_{\text{released, FAD}} = V_r \frac{P_{\max} - P_{\min}}{P_{\text{atm}}}$$

Setting that released volume equal to the deficit $(Q_{\text{demand}} - Q_{\text{comp}})t$ over a surge duration $t$ gives the standard **receiver sizing equation**:

$$V_r = \frac{t\,(Q_{\text{demand}} - Q_{\text{comp}})\,P_{\text{atm}}}{P_{\max} - P_{\min}}$$

Here $Q_{\text{demand}}$ and $Q_{\text{comp}}$ are both in **free-air delivery (FAD)** units (typically $\text{L/min}$ or $\text{m}^3\text{/min}$ referred to standard atmospheric pressure $P_{\text{atm}} = 1.013\text{ bar abs}$). Notice that the denominator $P_{\max} - P_{\min}$ is a pressure difference, so gauge bars and absolute bars give the exact same number, whereas $P_{\text{atm}}$ in the numerator is always $1.013\text{ bar}$.

At every machine drop, plant air passes through an **FRL service unit** in strict order:

1. **Filter (F):** Centrifugal deflector spins out liquid condensate and rust scale, and a sintered bronze or pleated element (typically $5\text{ to }40\ \mu\text{m}$) traps solid grit.
2. **Regulator (R):** A spring-loaded diaphragm valve steps fluctuating header pressure (say $7.5\text{ to }8.5\text{ bar}$) down to a steady working pressure (say $6.0\text{ bar}$) so actuator force stays repeatable. Most pneumatic regulators are **relieving**, meaning they vent downstream overpressure to atmosphere if an external load pushes back on a cylinder.
3. **Lubricator (L):** Venturi oil-mist injector used only when downstream air motors or legacy spool valves need oil mist. Modern pre-lubricated cylinders and clean-room or food-grade lines omit the lubricator because once oil enters a valve, it washes out factory grease and commits the circuit to continuous oiling.

### 5.2 Pneumatic logic and auxiliary valves

Before PLCs became cheap, factories built combinational logic directly out of air valves. Even in modern electro-pneumatic machines, four auxiliary pneumatic valves still appear everywhere because they are faster or safer than routing signals through software:

- **Shuttle valve (OR gate):** A free ball or poppet inside a tee body with two inputs ($X$, $Y$) and one output ($A$). Pressurizing either $X$ or $Y$ shifts the ball to seal the unpressurized port and passes air to $A$. Used when two independent start stations or manual/auto paths must fire the same pilot line.
- **Dual-pressure valve (AND gate):** A stepped spool with two inputs ($X$, $Y$) and one output ($A$). If only $X$ is pressurized, the spool slides right and seals off $X$, so output $A$ stays dead. Only when **both** $X$ and $Y$ are pressurized simultaneously does the lower-pressure signal pass through to $A$. Used in two-hand safety press controls (paired with a synchronous time limit so an operator cannot tape one button down).
- **Quick-exhaust valve (QEV):** Mounted directly on a cylinder port. During supply, air pushes a flexible diaphragm down to seal the exhaust port and enters the cylinder. The instant the main 5/2 valve shifts to exhaust, back-pressure lifts the diaphragm and dumps cylinder air straight to atmosphere through a wide silencer right at the cylinder, so cylinder exhaust bypasses the long tubing and 5/2 valve restriction and speeds up the stroke.
- **Pneumatic time-delay valve:** Combines a one-way flow restrictor, a small air reservoir chamber, and a spring-return 3/2 pilot valve. Air trickles through the needle orifice into the chamber; only after chamber pressure crosses the pilot threshold does the 3/2 valve shift.

### 5.3 Compressible flow and ISO 6358 choked orifice rating

Hydraulic valves use an incompressible $K_v$ or $C_v$ equation because oil density does not change across a spool. Air expands as pressure drops, so the incompressible formula fails once the downstream-to-upstream absolute pressure ratio drops below the **critical pressure ratio** $b_{\text{crit}}$:

$$\left(\frac{P_2}{P_1}\right)_{\text{crit}} = \left(\frac{2}{k + 1}\right)^{\frac{k}{k - 1}} = \left(\frac{2}{2.4}\right)^{3.5} = 0.5283 \quad (\text{ideal air, } k = 1.4)$$

When $P_{2,\text{abs}} / P_{1,\text{abs}} \le b$ (real valves have an experimentally measured critical pressure ratio $b \approx 0.25\text{ to }0.50$, while an ideal frictionless nozzle has $b = 0.5283$), the air velocity in the valve throat reaches the local speed of sound (Mach 1). Flow is then **choked (sonic)**: lowering downstream pressure $P_2$ any further does not pull a single extra liter per second through the valve. Under ISO 6358, a pneumatic valve is rated by its **sonic conductance** $C$ (in $\text{L/(s}\cdot\text{bar)}$) and critical ratio $b$:

$$Q_{\text{FAD}} = C\,P_{1,\text{abs}} \quad \text{for } \frac{P_{2,\text{abs}}}{P_{1,\text{abs}}} \le b \quad (\text{choked flow})$$

$$Q_{\text{FAD}} = C\,P_{1,\text{abs}}\sqrt{1 - \left(\frac{P_{2,\text{abs}}/P_{1,\text{abs}} - b}{1 - b}\right)^2} \quad \text{for } \frac{P_{2,\text{abs}}}{P_{1,\text{abs}}} > b \quad (\text{subsonic flow})$$

In both equations, $P_{1,\text{abs}}$ and $P_{2,\text{abs}}$ must be **absolute** pressures ($P_{\text{abs}} = P_{\text{gauge}} + 1.013\text{ bar}$). Using gauge pressure in the ratio $P_2/P_1$ is one of the most frequent pneumatic calculation errors on board exams.

> [!tip] Quick fact
> For air ($k = 1.4$), an ideal orifice chokes at $P_{2,\text{abs}} / P_{1,\text{abs}} \le 0.5283$. Because a $6\text{ bar}$ gauge supply venting to atmosphere has $P_{2,\text{abs}}/P_{1,\text{abs}} = 1.013 / 7.013 = 0.144 \ll 0.5283$, almost every pneumatic exhaust valve runs in choked sonic flow during most of its stroke.

![[fp-05-pneumatic-frl-logic.webp|480]]
*Left: Pneumatic FRL conditioning train (filter, regulator, optional lubricator) feeding a shuttle (OR) and dual-pressure (AND) logic stage into a 5/2 valve. Right: ISO 6358 normalized flow curve showing the subsonic ellipse transitioning to a flat choked plateau below the critical pressure ratio. Based on Bolton Ch. 7, Parr Ch. 4, and ISO 6358.*

> [!example] Worked Example 5. Air Receiver Sizing and ISO 6358 Choked Flow Check *(Board-format worked example)*
> A packaging line has a rotary screw compressor rated at $Q_{\text{comp}} = 350\text{ L/min}$ (FAD). During a $t = 2.0\text{ min}$ peak cycle, actuator consumption surges to $Q_{\text{demand}} = 600\text{ L/min}$ (FAD), and receiver pressure is allowed to drop from $P_{\max} = 8.0\text{ bar}$ gauge to $P_{\min} = 6.5\text{ bar}$ gauge ($P_{\text{atm}} = 1.013\text{ bar}$). Downstream, a 5/2 pneumatic directional valve with ISO 6358 sonic conductance $C = 1.8\text{ L/(s}\cdot\text{bar)}$ feeds a cylinder at $P_1 = 6.0\text{ bar}$ gauge inlet and $P_2 = 2.0\text{ bar}$ gauge back-pressure. Determine: (a) the minimum required air receiver volume $V_r$; (b) whether the valve flow is choked or subsonic (using ideal air $k = 1.4$); and (c) the free-air flow rate $Q_{\text{FAD}}$ through the valve in $\text{L/s}$ and $\text{L/min}$.
>
> **Basis.** Isothermal receiver blowdown at $P_{\text{atm}} = 1.013\text{ bar}$; ideal air critical pressure ratio $b_{\text{crit}} = 0.5283$.
>
> **Step 1. Minimum air receiver volume**
> $$V_r = \frac{t\,(Q_{\text{demand}} - Q_{\text{comp}})\,P_{\text{atm}}}{P_{\max} - P_{\min}} = \frac{(2.0\text{ min})(600 - 350\text{ L/min})(1.013\text{ bar})}{8.0 - 6.5\text{ bar}}$$
> $$V_r = \frac{(2.0)(250)(1.013)}{1.5} = 337.7\text{ L}$$
> Select the next standard industrial tank size, $400\text{ L}$ or $500\text{ L}$.
>
> **Step 2. Absolute pressure ratio and choked-flow check**
> $$P_{1,\text{abs}} = 6.0 + 1.013 = 7.013\text{ bar abs}$$
> $$P_{2,\text{abs}} = 2.0 + 1.013 = 3.013\text{ bar abs}$$
> $$\frac{P_{2,\text{abs}}}{P_{1,\text{abs}}} = \frac{3.013\text{ bar}}{7.013\text{ bar}} = 0.4296 \le 0.5283 \implies \text{Choked (sonic) flow}$$
>
> **Step 3. Valve free-air flow rate under ISO 6358 choked condition**
> $$Q_{\text{FAD}} = C\,P_{1,\text{abs}} = \left(1.8\ \frac{\text{L}}{\text{s}\cdot\text{bar}}\right)(7.013\text{ bar}) = 12.62\text{ L/s}$$
> $$Q_{\text{FAD}} = (12.62\text{ L/s})(60\text{ s/min}) = 757.4\text{ L/min}$$
>
> > [!success] Answer
> > (a) $V_r = 337.7\text{ L}$ (specify a $400\text{ L}$ or $500\text{ L}$ receiver); (b) $P_{2,\text{abs}}/P_{1,\text{abs}} = 0.4296 \le 0.5283$, so flow is choked (sonic); (c) $Q_{\text{FAD}} = 12.62\text{ L/s}$ ($757.4\text{ L/min}$).

---

## 6. Electro-pneumatic actuation, solenoids, and relay/PLC interfacing

Pure pneumatic control works well for simple two-cylinder fixtures, but long pilot air tubes introduce acoustic lag (air pressure waves travel at roughly $340\text{ m/s}$, and tube capacitance adds $50\text{ to }200\text{ ms}$ of delay), and troubleshooting a cabinet full of plastic hoses is slow. **Electro-pneumatics** splits the machine into two cleanly separated domains: a **$24\text{ V DC}$ electrical control circuit** (pushbuttons, magnetic reed switches, relays, or a PLC from [[Digital logic, microcontrollers & PLCs]]) and a **$6\text{ bar}$ pneumatic power circuit** (cylinders and flow controls). The bridge between the two domains is the **solenoid-actuated directional control valve**.

### 6.1 Monostable vs. bistable solenoid valves and fail-safe behavior

Most industrial electro-pneumatic cylinders are driven by **5/2 solenoid valves** (5 ports, 2 positions, ISO 1219-1 numbering: port $1$ = supply, ports $2, 4$ = working outputs to cylinder, ports $3, 5$ = exhausts). Most valves above $M5$ port size are **pilot-operated**: the small $2\text{ to }5\text{ W}$ solenoid coil only opens a tiny internal pilot orifice, and line air pressure does the heavy mechanical work of sliding the main spool.

The choice between a single-solenoid (**monostable**) and double-solenoid (**bistable**) valve is a safety decision first and a programming decision second:

| Feature | 5/2 Single-Solenoid (Monostable, Spring Return) | 5/2 Double-Solenoid (Bistable, Detented) |
|---|---|---|
| **Coil count** | 1 coil ($Y_1$) + return spring | 2 coils ($Y_1$ extend, $Y_2$ retract) |
| **Control signal** | Must remain energized continuously to hold extended position | Momentary pulse ($> 30\text{ ms}$) shifts spool; spool holds state magnetically/mechanically |
| **Behavior on power loss** | **Returns automatically to home** via spring | **Freezes in last position** (memory valve) |
| **Signal conflict risk** | None | Energizing $Y_1$ and $Y_2$ at the same time stalls the spool in its prior position and wastes power |
| **Typical use** | Press guards, reject pushers, unclamping on E-stop | Overhead grippers or clamps that must not drop a workpiece during a blackout |

### 6.2 Position sensing and indirect relay latching

To confirm that a cylinder actually reached its end of stroke rather than jamming halfway, an aluminum cylinder barrel carries a permanent magnet ring on the piston and **magnetic reed switches** (or solid-state Hall-effect sensors) strapped to the outside tie rods ($a_0$ at retracted home, $a_1$ at full extension). Reed switches are compact and cheap, but their thin glass-encapsulated contacts typically carry less than $0.5\text{ A}$ and weld shut if exposed to inductive solenoid arcs.

For that reason, industrial relay circuits use **indirect actuation**: the start pushbutton ($S_1$) and limit/reed switches energize a low-current control relay coil ($K_1$), and a rugged normally open contact of $K_1$ switches the solenoid coil ($Y_1$). To make a monostable 5/2 valve stay extended after the operator releases $S_1$, an auxiliary contact $K_1$ is wired in parallel with $S_1$ (**seal-in / latch**), and the normally closed stop button ($S_2$) or end-of-stroke reed switch ($a_1$) is wired in series to break the latch. In a hard-wired E-stop or PLC safety circuit, stop buttons and over-travel limits are always wired **normally closed (NC)** so a broken wire or loose terminal triggers a safe stop instead of disabling the stop button without warning (matching the fail-safe PLC input rule in [[Digital logic, microcontrollers & PLCs]]).

### 6.3 Solenoid coil electrical sizing and inductive flyback suppression

A $24\text{ V DC}$ solenoid coil is an $RL$ series load with DC resistance $R$ and inductance $L$ (as introduced for inductive actuator coils in [[Actuators, power electronics & drives]]). At steady state, coil current and continuous heat dissipation are:

$$I_{\text{ss}} = \frac{V_{\text{DC}}}{R}, \qquad P_{\text{coil}} = V_{\text{DC}}\,I_{\text{ss}} = \frac{V_{\text{DC}}^2}{R}, \qquad E_{\text{mag}} = \frac{1}{2}L\,I_{\text{ss}}^2$$

When a transistor PLC output or relay contact snaps open, the magnetic field decays rapidly and forces $v_L = L\,\frac{di}{dt}$ to spike to hundreds of volts negative, which can destroy unprotected MOSFET outputs and pit relay contacts. A **flyback (freewheeling) diode** wired anti-parallel across the coil gives the inductive current a closed loop to circulate and decay harmlessly.

However, a bare silicon diode clamps the reverse voltage to only $V_f \approx 0.7\text{ V}$, which makes the current decay slowly and delays the mechanical valve drop-out by $15\text{ to }30\text{ ms}$. Adding a **Zener diode** (rated $V_Z$, typically $24\text{ V}$) in series opposing the freewheeling diode raises the clamp voltage to $V_{\text{clamp}} = V_f + V_Z$, pulling energy out of the magnetic field far faster without exceeding the transistor's voltage rating. Solving $L\frac{di}{dt} + iR = -V_{\text{clamp}}$ from $i(0) = I_{\text{ss}}$ to $i(t_{\text{off}}) = 0$ gives the exact current decay time:

$$t_{\text{off}} = \frac{L}{R}\ln\!\left(1 + \frac{I_{\text{ss}}\,R}{V_{\text{clamp}}}\right) = \tau\ln\!\left(1 + \frac{V_{\text{DC}}}{V_{\text{clamp}}}\right)$$

where $\tau = L/R$ is the natural $RL$ time constant. When sizing the $24\text{ V DC}$ power supply for a multi-valve manifold, sum the steady-state currents of the **maximum number of coils energized simultaneously** (not necessarily all coils on the manifold if bistable pairs are interlocked) and add a $20\%\text{ to }25\%$ headroom margin for PLC I/O and sensor loads.

> [!tip] Quick fact
> A simple freewheeling diode protects a PLC transistor output from inductive flyback spikes, but it slows solenoid drop-out because the coil decays against only $0.7\text{ V}$. Adding a $24\text{ V}$ Zener diode in series with the flyback diode cuts current decay time by roughly **5x** while keeping the turn-off voltage safely below $50\text{ V}$.

![[fp-06-electropneumatic-ladder.webp|480]]
*Left: Electro-pneumatic 5/2 spring-return power circuit with reed switches $a_0, a_1$ and a 24 V DC indirect latching ladder diagram featuring a freewheeling diode plus Zener flyback suppressor across coil $Y_1$. Right: Solenoid current decay curves for Worked Example 6 comparing diode-only ($17.82\text{ ms}$) versus diode + 24 V Zener ($3.39\text{ ms}$). Based on Bolton Ch. 7, Festo Didactic, and Actuators, power electronics & drives.*

> [!example] Worked Example 6. Solenoid Coil Sizing, Flyback Decay Time, and Manifold Power Supply *(Board-format worked example)*
> A $24.0\text{ V DC}$ pneumatic manifold uses 5/2 solenoid coils each having DC resistance $R = 120\ \Omega$ and inductance $L = 0.60\text{ H}$ ($600\text{ mH}$). Determine: (a) steady-state coil current $I_{\text{ss}}$, power dissipation $P_{\text{coil}}$, stored magnetic energy $E_{\text{mag}}$, and natural time constant $\tau$; (b) exact current decay time $t_{\text{off}}$ to zero current using (i) a bare freewheeling diode ($V_f = 0.7\text{ V}$) and (ii) a freewheeling diode plus $24.0\text{ V}$ Zener diode ($V_{\text{clamp}} = 24.7\text{ V}$); and (c) the minimum $24\text{ V}$ power supply current and wattage rating for an 8-valve manifold where at most 6 coils are energized simultaneously, including a $25\%$ design margin.
>
> **Basis.** Constant $L$ and $R$ during turn-off; ideal switch opening at $t = 0$.
>
> **Step 1. Steady-state coil electrical quantities**
> $$I_{\text{ss}} = \frac{V_{\text{DC}}}{R} = \frac{24.0\text{ V}}{120\ \Omega} = 0.200\text{ A} = 200\text{ mA}$$
> $$P_{\text{coil}} = V_{\text{DC}}\,I_{\text{ss}} = (24.0\text{ V})(0.200\text{ A}) = 4.80\text{ W}$$
> $$E_{\text{mag}} = \frac{1}{2}L\,I_{\text{ss}}^2 = \frac{1}{2}(0.60\text{ H})(0.200\text{ A})^2 = 0.0120\text{ J} = 12.00\text{ mJ}$$
> $$\tau = \frac{L}{R} = \frac{0.60\text{ H}}{120\ \Omega} = 0.00500\text{ s} = 5.00\text{ ms}$$
>
> **Step 2. Flyback current decay times**
> With bare freewheeling diode ($V_{\text{clamp}} = 0.7\text{ V}$):
> $$t_{\text{off, diode}} = \tau\ln\!\left(1 + \frac{V_{\text{DC}}}{V_{\text{clamp}}}\right) = (5.00\text{ ms})\ln\!\left(1 + \frac{24.0}{0.7}\right) = (5.00\text{ ms})\ln(35.29) = 17.82\text{ ms}$$
> With freewheeling diode + $24.0\text{ V}$ Zener ($V_{\text{clamp}} = 0.7 + 24.0 = 24.7\text{ V}$):
> $$t_{\text{off, Zener}} = (5.00\text{ ms})\ln\!\left(1 + \frac{24.0}{24.7}\right) = (5.00\text{ ms})\ln(1.9717) = 3.39\text{ ms}$$
>
> **Step 3. Manifold power supply sizing (6 simultaneous coils, 25% margin)**
> $$I_6 = 6(0.200\text{ A}) = 1.20\text{ A}, \qquad P_6 = 6(4.80\text{ W}) = 28.8\text{ W}$$
> $$I_{\text{PSU}} = 1.25(1.20\text{ A}) = 1.50\text{ A}, \qquad P_{\text{PSU}} = 1.25(28.8\text{ W}) = 36.0\text{ W}$$
>
> > [!success] Answer
> > (a) $I_{\text{ss}} = 0.200\text{ A}$, $P_{\text{coil}} = 4.80\text{ W}$, $E_{\text{mag}} = 12.00\text{ mJ}$, $\tau = 5.00\text{ ms}$; (b) $t_{\text{off}} = 17.82\text{ ms}$ (diode only) vs. $3.39\text{ ms}$ (diode + $24\text{ V}$ Zener); (c) minimum $24\text{ V}$ supply rating is $1.50\text{ A}$ ($36.0\text{ W}$; select a standard $2.0\text{ A} / 48\text{ W}$ DIN-rail unit).

---

## 7. Multi-actuator sequence design: cascade method and PLC step control

Single-cylinder circuits are easy to trace by eye. Once a machine coordinates two or three cylinders in a repeating cycle, such as a clamp-and-punch press with sequence **$A+ B+ B- A-$** (cylinder A clamps the sheet, cylinder B punches the hole, cylinder B retracts, cylinder A releases), naive wiring fails immediately due to **trapped (opposing) signals**.

### 7.1 Displacement-step diagrams and the trapped-signal problem

A **displacement-step diagram** plots each cylinder's stroke position ($0$ = retracted, $1$ = extended) on the vertical axis against sequential step numbers ($1, 2, 3, \dots$) on the horizontal axis. Sloped lines show motion ($A+$, $B+$), flat lines show dwell or holding states, and vertical arrows connect the end-of-stroke limit switch that triggers the next motion.

Trace what goes wrong if you wire $A+ B+ B- A-$ directly to two bistable 5/2 valves without memory groups:

1. At the start of Step 1, $A$ is retracted ($a_0 = 1$) and $B$ is retracted ($b_0 = 1$). Pressing Start fires $A+$.
2. When $A$ reaches full extension, limit switch $a_1$ closes and fires $B+$.
3. When $B$ reaches full extension, limit switch $b_1$ closes and tries to fire $B-$ on the opposite pilot port of valve B.
4. **Conflict:** Cylinder $A$ is still sitting on $a_1$! So $a_1$ is still sending a live $B+$ signal to the left pilot of valve B at the exact same instant $b_1$ sends a $B-$ signal to the right pilot. The bistable spool locks up and the cycle stalls.

### 7.2 The cascade method (pneumatic or relay group partitioning)

The **cascade method** eliminates every trapped signal systematically by partitioning the sequence into the minimum number of **groups** such that **no cylinder letter appears twice in the same group** (whether $+$ or $-$). Only one group supply line (or one group relay coil) is energized at a time, so any limit switch belonging to a previous group loses power the instant the sequence crosses a group boundary.

Follow four deterministic rules for any sequence:

1. **Partition into groups:** Scan left to right and insert a slash `/` just before any letter would repeat.
   - For $A+ B+ B- A-$: $B$ repeats at $B-$, so split into **2 groups**:
     $$\underbrace{A+\ B+}_{\text{Group I}} \;\Big/\; \underbrace{B-\ A-}_{\text{Group II}}$$
   - For $A+ B+ A- B-$: $A$ repeats at $A-$, so split into **2 groups**: $A+\ B+ / A-\ B-$.
   - For $A+ B+ B- C+ C- A-$: $B$ repeats at $B-$, and $C$ repeats at $C-$, which yields **3 groups**: $A+\ B+ / B-\ C+ / C-\ A-$.
2. **Count group memory valves (or relays):** An $n$-group cascade requires **$n - 1$** bistable 5/2 reversing valves (connected in series so only one of the $n$ manifold bus lines is pressurized at a time), or **$n$** latched relay/PLC step coils.
3. **Assign the first motion of each group:** The first cylinder movement in every group is connected **directly** to that group's bus line (no limit switch in series, because entering the group IS the trigger).
   - Group I bus directly drives $A+$.
   - Group II bus directly drives $B-$.
4. **Assign intra-group and group-changeover limit switches:**
   - Every limit switch that triggers another motion inside the **same** group is powered by that group's bus ($a_1$ on Group I bus triggers $B+$; $b_0$ on Group II bus triggers $A-$).
   - The **last** limit switch of a group triggers the **changeover** to the next group ($b_1$ switches from Group I to Group II; $a_0$ AND Start switches from Group II back to Group I).

Check the conflict now: the moment $b_1$ switches the cascade from Group I to Group II, Group I loses air/power, so $a_1$ immediately goes dead and $B-$ shifts cleanly without opposition.

### 7.3 Modern PLC step-counter (SFC / GRAFCET) implementation

In a PLC (as covered in [[Digital logic, microcontrollers & PLCs]]), the cascade concept generalizes cleanly into a **Sequential Function Chart (SFC)** or **step-flag ladder** using internal memory bits $M_0, M_1, M_2, M_3, M_4$ (one bit per step, mutually exclusive):

- **Step 0 ($M_0$, Idle):** Wait for `Start AND a0 AND b0`. When true, set $M_1$ and reset $M_0$.
- **Step 1 ($M_1$, Clamp $A+$):** Energize solenoid $Y_{A+}$. When `a1` closes, set $M_2$ and reset $M_1$.
- **Step 2 ($M_2$, Punch $B+$):** Energize solenoid $Y_{B+}$. When `b1` closes, start on-delay timer `TON` ($t_{\text{dwell}}$). When `TON.DN` goes high, set $M_3$ and reset $M_2$.
- **Step 3 ($M_3$, Retract $B-$):** Energize solenoid $Y_{B-}$ (or de-energize $Y_{B+}$ if monostable). When `b0` closes, set $M_4$ and reset $M_3$.
- **Step 4 ($M_4$, Unclamp $A-$):** Energize solenoid $Y_{A-}$. When `a0` closes, set $M_0$ and reset $M_4$.

Because each output coil is driven only by its active step bit(s) (and reset automatically when the transition fires), opposing solenoid commands cannot occur because only one step bit can be active at a time, and adding a dwell timer, cycle counter, or single-cycle/continuous selector takes one extra rung instead of rewiring a manifold.

### 7.4 Cycle time and production throughput

Total machine cycle time $t_{\text{cyc}}$ is the sum of every sequential cylinder stroke time ($t = L/v$), any programmed dwell time $t_{\text{dwell}}$, and the valve/sensor switching overhead $t_{\text{sw}}$ per transition:

$$t_{\text{cyc}} = \sum_i \frac{L_i}{v_i} + \sum t_{\text{dwell}} + N_{\text{sw}}\,t_{\text{sw}}$$

Hourly production rate (parts per hour) is then:

$$\dot{N}_{\text{parts/h}} = \frac{3600\text{ s/h}}{t_{\text{cyc}}\text{ (s/part)}}$$

> [!tip] Quick fact
> In the cascade method, the golden rule is **no cylinder letter appears twice in the same group**. An $n$-group sequence always needs exactly $n - 1$ bistable 5/2 group-reversing valves in pure pneumatics, and every trapped-signal conflict vanishes at the group boundaries.

![[fp-07-sequence-cascade-plc.webp|480]]
*Top: Displacement-step diagram for the $A+ B+ B- A-$ clamp-and-punch cycle showing the Group I / Group II cascade boundary where the $a_1$ vs. $b_1$ trapped signal is broken. Bottom: Equivalent PLC step-flag (SFC) state machine and cycle-time breakdown for Worked Example 7 ($t_{\text{cyc}} = 2.30\text{ s}$, $1565\text{ parts/h}$). Based on Bolton Ch. 7, Petruzella Ch. 11, and Festo Didactic.*

> [!example] Worked Example 7. Cascade Partitioning, PLC Sequence, and Throughput for $A+ B+ B- A-$ *(Board-format worked example)*
> An automated clamp-and-punch station executes the sequence $A+ B+ (\text{dwell } 0.40\text{ s}) B- A-$ using two double-acting cylinders driven by 5/2 bistable solenoid valves and magnetic reed switches ($a_0, a_1, b_0, b_1$). Cylinder A (clamp) has stroke $L_A = 120\text{ mm}$, extension speed $v_{A+} = 240\text{ mm/s}$, and retraction speed $v_{A-} = 300\text{ mm/s}$. Cylinder B (punch) has stroke $L_B = 80\text{ mm}$, extension speed $v_{B+} = 160\text{ mm/s}$, and retraction speed $v_{B-} = 320\text{ mm/s}$. Each of the 5 state transitions (Start $\to A+$, $a_1 \to B+$, dwell $\to B-$, $b_0 \to A-$, $a_0 \to \text{Ready}$) adds $t_{\text{sw}} = 0.05\text{ s}$ of valve and sensor switching delay. Determine: (a) the cascade group partition, number of pneumatic reversing valves required if built pneumatically, and which signal conflict is eliminated; (b) the total cycle time $t_{\text{cyc}}$; and (c) the theoretical production throughput in parts/min and parts/h.
>
> **Basis.** Strictly sequential motion (no overlapping strokes); constant average stroke velocities set by meter-out flow controls.
>
> **Step 1. Cascade group partitioning**
> Scan $A+ B+ B- A-$ from left to right. Letter $B$ repeats at $B-$, so place the group boundary between $B+$ and $B-$:
> $$\text{Group I} = \{A+,\ B+\}, \qquad \text{Group II} = \{B-,\ A-\}$$
> Number of groups $n = 2$, so a pure pneumatic cascade requires $n - 1 = 1$ bistable 5/2 reversing valve. Breaking between $B+$ and $B-$ removes the trapped signal where $a_1$ (still held closed while $A$ clamps the part) would otherwise oppose $b_1$ trying to fire $B-$.
>
> **Step 2. Individual motion, dwell, and switching times**
> $$t_{A+} = \frac{120\text{ mm}}{240\text{ mm/s}} = 0.50\text{ s}, \qquad t_{A-} = \frac{120\text{ mm}}{300\text{ mm/s}} = 0.40\text{ s}$$
> $$t_{B+} = \frac{80\text{ mm}}{160\text{ mm/s}} = 0.50\text{ s}, \qquad t_{B-} = \frac{80\text{ mm}}{320\text{ mm/s}} = 0.25\text{ s}$$
> $$t_{\text{dwell}} = 0.40\text{ s}, \qquad t_{\text{sw, total}} = 5(0.05\text{ s}) = 0.25\text{ s}$$
>
> **Step 3. Total cycle time and throughput**
> $$t_{\text{cyc}} = 0.50 + 0.50 + 0.40 + 0.25 + 0.40 + 0.25 = 2.30\text{ s/part}$$
> $$\dot{N}_{\text{parts/min}} = \frac{60\text{ s/min}}{2.30\text{ s/part}} = 26.09\text{ parts/min}$$
> $$\dot{N}_{\text{parts/h}} = \frac{3600\text{ s/h}}{2.30\text{ s/part}} = 1565.2\text{ parts/h}$$
>
> > [!success] Answer
> > (a) Two groups: Group I = $\{A+, B+\}$ and Group II = $\{B-, A-\}$, requiring $n - 1 = 1$ reversing valve and eliminating the $a_1$/$b_1$ trapped signal on valve B; (b) $t_{\text{cyc}} = 2.30\text{ s}$; (c) $26.09\text{ parts/min}$ ($1565\text{ parts/h}$).

---

## 8. Self-checks

Try each question on scratch paper before opening the answer.

> [!question]- 1. A hydraulic pump delivers $Q_a = 36\text{ L/min}$ at $P = 180\text{ bar}$ with overall efficiency $\eta_o = 0.81$. What shaft input power is required?
> > [!success]- Answer
> > Hydraulic output power is $P_h = \frac{P\,Q_a}{600} = \frac{(180)(36)}{600} = 10.80\text{ kW}$. Dividing by overall efficiency gives $P_{\text{in}} = 10.80 / 0.81 = 13.33\text{ kW}$.

> [!question]- 2. A vertical hydraulic cylinder lowers a $40\text{ kN}$ load. Should you install the one-way flow control valve as meter-in or meter-out, and why?
> > [!success]- Answer
> > **Meter-out.** A lowering load is an overrunning (aiding) load that pulls the piston forward faster than pump flow. Meter-in leaves the rod-side exhaust unrestricted, so the load drops uncontrollably and pulls vacuum (cavitation) in the cap chamber; meter-out throttles the exiting oil to create a stabilizing back-pressure cushion.

> [!question]- 3. A double-acting cylinder has bore $D = 80\text{ mm}$ and rod diameter $d = 56.6\text{ mm}$ ($A_p / A_r = 2.0$) wired in a regenerative circuit with pump flow $Q_p = 30\text{ L/min}$ at $P = 100\text{ bar}$. How do its regenerative extension speed and force compare to normal extension?
> > [!success]- Answer
> > Since $A_r = A_p / 2$, the rod area equals half the piston area. In regeneration, $v_{\text{regen}} = Q_p / A_r = 2(Q_p / A_p)$, so extension speed **doubles** (matching retraction speed), while net extension force drops to $F_{\text{regen}} = P A_r = \frac{1}{2} P A_p$ (**half** the normal extension force).

> [!question]- 4. A hydraulic pressure line operating in laminar flow ($Re = 1400$) has its internal diameter reduced from $20\text{ mm}$ to $10\text{ mm}$ at the same flow rate and oil viscosity. By what factor does the straight-pipe friction pressure drop $\Delta P_f$ increase?
> > [!success]- Answer
> > By a factor of **$16$** (assuming flow stays laminar, or even higher if $Re$ crosses into turbulence). In Hagen-Poiseuille laminar flow, $\Delta P_f = \frac{128 \mu L Q}{\pi D^4} \propto D^{-4}$, so halving $D$ multiplies $\Delta P_f$ by $2^4 = 16$.

> [!question]- 5. Compressed air enters a pneumatic valve at $P_1 = 5.0\text{ bar}$ gauge and exits to $P_2 = 1.5\text{ bar}$ gauge ($P_{\text{atm}} = 1.013\text{ bar}$). Is the flow choked for ideal air ($k = 1.4$)?
> > [!success]- Answer
> > Convert to absolute pressure first: $P_{1,\text{abs}} = 6.013\text{ bar}$ and $P_{2,\text{abs}} = 2.513\text{ bar}$. The ratio is $2.513 / 6.013 = 0.418 \le 0.5283$, so the flow is **choked (sonic)**.

> [!question]- 6. Why must a pneumatic E-stop or end-of-travel safety limit switch be wired as a normally closed (NC) contact to a PLC input instead of normally open (NO)?
> > [!success]- Answer
> > Fail-safe detection: with an NC contact, healthy operation holds the input high ($24\text{ V}$). If a wire breaks, a terminal vibrates loose, or sensor power fails, the input drops to $0\text{ V}$ and immediately triggers a safe stop, whereas a broken wire on an NO stop switch would silently disable the stop function.

> [!question]- 7. Partition the pneumatic sequence $A+ B+ C+ C- B- A-$ into cascade groups and state how many pneumatic group-reversing valves are needed.
> > [!success]- Answer
> > Scan left to right until a letter repeats ($C$ repeats at $C-$): Group I = $\{A+, B+, C+\}$ and Group II = $\{C-, B-, A-\}$. Because there are $n = 2$ groups, a pure pneumatic cascade requires $n - 1 = 1$ bistable 5/2 reversing valve.

---

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1. Pump Flow, Torque, Power, and Efficiencies
- **Spot it:** Given pump displacement $V_d$ ($\text{cm}^3\text{/rev}$), speed $N$ ($\text{rpm}$), pressure $P$ ($\text{bar}$ or $\text{MPa}$), and any two of $\eta_v, \eta_m, \eta_o$.
- **3-Minute Steps:**
  1. Compute $Q_t = V_d N / 1000$ ($\text{L/min}$) and $Q_a = \eta_v Q_t$.
  2. Compute hydraulic power $P_h = P_{\text{bar}} Q_{a,\text{L/min}} / 600$ ($\text{kW}$).
  3. Compute $\eta_o = \eta_v \eta_m$ and shaft power $P_{\text{in}} = P_h / \eta_o$.
  4. Compute shaft torque $T_a = P_{\text{in}} / \omega$ (with $\omega = 2\pi N / 60$), or $T_a = \frac{P_{\text{bar}} V_{d,\text{cc}}}{20\pi\,\eta_m}$.
- **Traps & conventions:** Never divide $P_h$ by $\eta_m$ alone to get $P_{\text{in}}$ (that misses volumetric leakage loss); never use $Q_a$ in the ideal torque formula $T_t = \Delta P V_d / (2\pi)$.
- **Sanity check:** $P_{\text{in}} > P_h$, $Q_a < Q_t$, and $T_a > T_t$ for a pump (all three inequalities reverse for a hydraulic motor).

### Pattern 2. Cylinder Force, Speed, and Back-Pressure Intensification
- **Spot it:** Double-acting cylinder with bore $D$, rod $d$, pump flow $Q$, and either normal or meter-out / regenerative piping.
- **3-Minute Steps:**
  1. Compute $A_p = \frac{\pi}{4}D^2$, $A_r = \frac{\pi}{4}d^2$, and $A_a = A_p - A_r$.
  2. Normal extension: $v_{\text{ext}} = Q / A_p$, $F_{\text{ext}} = P A_p$. Normal retraction: $v_{\text{ret}} = Q / A_a$, $F_{\text{ret}} = P A_a$.
  3. Regenerative extension: $v_{\text{regen}} = Q / A_r$, $F_{\text{regen}} = P A_r$.
  4. Meter-out rod-side pressure at zero load: $P_{\text{rod}} = P_{\text{relief}} (A_p / A_a)$.
- **Traps & conventions:** Always verify whether $D$ and $d$ are in $\text{mm}$ (convert to $\text{m}$ before multiplying by $\text{Pa}$, or use $1\text{ MPa}\cdot\text{mm}^2 = 1\text{ N}$).
- **Sanity check:** Retraction is always faster and weaker than normal extension; regenerative speed is faster than normal extension and equals retraction speed when $A_p = 2 A_r$.

### Pattern 3. Gas-Charged Accumulator Sizing
- **Spot it:** Bladder or piston accumulator given pre-charge $P_1$, working limits $P_2, P_3$, discharge volume $\Delta V$, and process type (isothermal vs. adiabatic/polytropic).
- **3-Minute Steps:**
  1. Convert **every** pressure to absolute ($P_{\text{abs}} = P_{\text{gauge}} + 1.013\text{ bar}$).
  2. Pick $n$: $n = 1.0$ (isothermal, slow $> 3\text{ min}$), $n = 1.4$ (adiabatic $\text{N}_2$, fast $< 1\text{ min}$).
  3. Apply $V_1 = \frac{\Delta V}{(P_1/P_2)^{1/n} - (P_1/P_3)^{1/n}}$.
- **Traps & conventions:** Using gauge pressure in $P_1/P_2$ or swapping $P_2$ and $P_3$ (which gives a negative volume). Check that $P_1 < P_2 < P_3$.
- **Sanity check:** Adiabatic $V_1$ is always larger than isothermal $V_1$ for the same $\Delta V$ because rapid expansion cools the gas and drops pressure faster.

### Pattern 4. Hydraulic Line Sizing and Valve $K_v$ / $C_v$ Loss
- **Spot it:** Flow rate $Q$, oil viscosity $\nu$, tube length $L$, fittings $K$, and valve $K_v$ or $C_v$.
- **3-Minute Steps:**
  1. Size ID from $D = \sqrt{4Q / (\pi V_{\max})}$ using $V_{\max} \le 1.2\text{ m/s}$ (suction) or $3\text{ to }6\text{ m/s}$ (pressure).
  2. Compute $Re = VD/\nu$. If $Re < 2300$, use $f = 64/Re$; otherwise use Moody/Haaland.
  3. Sum $\Delta P_f = f(L/D)\frac{\rho V^2}{2}$, $\Delta P_{\text{minor}} = (\sum K)\frac{\rho V^2}{2}$, and $\Delta P_{\text{valve}} = SG(Q_{\text{m}^3\text{/h}}/K_v)^2$ (in bar).
- **Traps & conventions:** Mixing $\text{L/min}$ into $K_v$ (needs $\text{m}^3\text{/h}$) or $C_v$ (needs $\text{gpm}$ and $\text{psi}$). Remember $C_v = 1.156 K_v$.
- **Sanity check:** Total pressure drop in a well-sized pressure line should be a small fraction (typically $< 5\%$) of working pressure.

### Pattern 5. Air Receiver Sizing and Choked Pneumatic Flow
- **Spot it:** Compressor FAD, peak demand FAD, allowable pressure droop, or valve sonic conductance $C$ with inlet/outlet gauge pressures.
- **3-Minute Steps:**
  1. Receiver: $V_r = \frac{t(Q_{\text{demand}} - Q_{\text{comp}})P_{\text{atm}}}{P_{\max} - P_{\min}}$ with $P_{\text{atm}} = 1.013\text{ bar}$.
  2. Choked check: convert $P_1, P_2$ to absolute and compare $P_{2,\text{abs}}/P_{1,\text{abs}}$ against $0.5283$ (or valve $b$).
  3. If choked, $Q_{\text{FAD}} = C P_{1,\text{abs}}$; if subsonic, multiply by the ISO 6358 ellipse factor.
- **Traps & conventions:** Forgetting to add $1.013\text{ bar}$ to $P_1$ and $P_2$ before taking the ratio or multiplying by $C$.
- **Sanity check:** Choked flow depends only on upstream absolute pressure $P_{1,\text{abs}}$, never on $P_2$.

### Pattern 6. Cascade Group Partitioning and Cycle Throughput
- **Spot it:** Multi-cylinder sequence string (such as $A+ B+ B- A-$) with stroke lengths and speeds.
- **3-Minute Steps:**
  1. Split left to right before any letter repeats to form $n$ groups.
  2. Pneumatic reversing valves = $n - 1$; first move of each group wires directly to its group bus.
  3. Sum $t_{\text{cyc}} = \sum (L_i / v_i) + \sum t_{\text{dwell}} + N_{\text{sw}} t_{\text{sw}}$ and compute $\dot{N} = 3600 / t_{\text{cyc}}$.
- **Traps & conventions:** Putting $A+$ and $A-$ in the same group (creates an unbreakable trapped signal) or forgetting that a dwell occurs in series with the strokes.
- **Sanity check:** Every group has unique letters, and total cycle time is strictly greater than the sum of cylinder stroke times alone.

---

## Appendix A. Formula Sheet

| Quantity | Formula | Units / Notes |
|---|---|---|
| Theoretical pump flow | $Q_t = \frac{V_d\,N}{1000}$ | $Q_t$ in $\text{L/min}$, $V_d$ in $\text{cm}^3\text{/rev}$, $N$ in $\text{rpm}$ |
| Pump efficiencies | $\eta_v = \frac{Q_a}{Q_t}$, $\ \eta_m = \frac{T_t}{T_a}$, $\ \eta_o = \eta_v\,\eta_m = \frac{P_h}{P_{\text{in}}}$ | Dimensionless (reverse $Q_a/Q_t$ and $T_a/T_t$ for motors) |
| Hydraulic power | $P_h = \Delta P\,Q = \frac{P_{\text{bar}}\,Q_{\text{L/min}}}{600}$ | $\text{W}$ (SI) or $\text{kW}$ (practical bar-L/min) |
| Theoretical pump torque | $T_t = \frac{\Delta P\,V_d}{2\pi} = \frac{P_{\text{bar}}\,V_{d,\text{cc}}}{20\pi}$ | $\text{N}\cdot\text{m}$ |
| Cylinder forces (normal) | $F_{\text{ext}} = P A_p$, $\ F_{\text{ret}} = P(A_p - A_r)$ | $A_p = \frac{\pi}{4}D^2$, $A_r = \frac{\pi}{4}d^2$ |
| Regenerative extension | $v_{\text{regen}} = \frac{Q_p}{A_r}$, $\ F_{\text{regen}} = P A_r$ | Cap and rod ports tied together |
| Meter-out intensification | $P_{\text{rod, max}} = P_{\text{relief}}\frac{A_p}{A_a}$ | Zero external load, full relief pressure at cap |
| Accumulator sizing | $V_1 = \frac{\Delta V}{(P_1/P_2)^{1/n} - (P_1/P_3)^{1/n}}$ | $P_1, P_2, P_3$ in **absolute** pressure; $n=1.0$ or $1.4$ |
| Darcy-Weisbach & laminar $f$ | $\Delta P_f = f\frac{L}{D}\frac{\rho V^2}{2}$, $\ f = \frac{64}{Re}$ ($Re < 2300$) | $\text{Pa}$; $Re = VD/\nu$ |
| Valve $K_v$ / $C_v$ drop | $\Delta P_{\text{bar}} = SG\!\left(\frac{Q_{\text{m}^3\text{/h}}}{K_v}\right)^2$, $\ C_v = 1.156\,K_v$ | Liquids only |
| Air receiver volume | $V_r = \frac{t\,(Q_{\text{demand}} - Q_{\text{comp}})\,P_{\text{atm}}}{P_{\max} - P_{\min}}$ | $Q$ in FAD; $P_{\text{atm}} = 1.013\text{ bar}$ |
| Critical pressure ratio (air) | $\left(\frac{P_{2,\text{abs}}}{P_{1,\text{abs}}}\right)_{\text{crit}} = \left(\frac{2}{k+1}\right)^{\frac{k}{k-1}} = 0.5283$ | Ideal air ($k = 1.4$); use absolute pressures |
| ISO 6358 choked air flow | $Q_{\text{FAD}} = C\,P_{1,\text{abs}}$ | $P_{2,\text{abs}}/P_{1,\text{abs}} \le b$; $C$ in $\text{L/(s}\cdot\text{bar)}$ |
| Solenoid flyback decay | $t_{\text{off}} = \frac{L}{R}\ln\!\left(1 + \frac{V_{\text{DC}}}{V_{\text{clamp}}}\right)$ | $\tau = L/R$; $V_{\text{clamp}} = V_f$ or $V_f + V_Z$ |
| Cascade valve count | $N_{\text{rev}} = n_{\text{groups}} - 1$ | Pure pneumatic 5/2 reversing valves |

---

## Appendix B. Board Traps

1. **Treating a pump as a pressure generator:** A positive-displacement pump generates flow; system load resistance creates pressure. Dead-heading a pump without a relief valve bursts the casing or stalls the motor.
2. **Swapping pump and motor efficiency ratios:** For a pump, $\eta_v = Q_a / Q_t$ and $\eta_m = T_t / T_a$. For a hydraulic motor, leakage means it consumes *more* flow than ideal ($\eta_v = Q_t / Q_a$) and delivers *less* torque ($\eta_m = T_a / T_t$).
3. **Using gauge pressure in accumulator or choked-air equations:** Both Boyle's/polytropic gas laws ($P_1 V_1^n = P_2 V_2^n$) and ISO 6358 ($P_2/P_1 \le 0.5283$, $Q = C P_1$) strictly require **absolute** pressure ($P_{\text{gauge}} + 1.013\text{ bar}$).
4. **Meter-in on an overrunning (lowering) load:** Meter-in only throttles incoming oil; a vertical load pulls the piston down freely and cavitates the cap end. Always specify meter-out or a counterbalance valve for aiding loads.
5. **Ignoring meter-out pressure intensification:** A $2:1$ bore-to-annulus cylinder running at $150\text{ bar}$ relief pressure develops $300\text{ bar}$ on the rod side at zero load, which exceeds standard $210\text{ bar}$ rod seal ratings.
6. **Charging a hydraulic accumulator with compressed air or oxygen:** Never use air or $\text{O}_2$ with mineral hydraulic oil (diesel-ignition explosion hazard). Always specify dry **nitrogen ($\text{N}_2$)**.
7. **Confusing $K_v$ and $C_v$ units:** $K_v$ uses $\text{m}^3\text{/h}$ and $\text{bar}$; $C_v$ uses $\text{US gpm}$ and $\text{psi}$, with $C_v = 1.156 K_v$. Dropping $\text{L/min}$ straight into $K_v$ creates a $60^2 = 3600\times$ error in $\Delta P$.
8. **Assuming hydraulic oil flow is turbulent without checking $Re$:** High-viscosity ISO VG 46 or VG 68 oil frequently flows in the laminar regime ($Re < 2300$) even at $3\text{ to }5\text{ m/s}$, where $f = 64/Re$ and $\Delta P_f \propto 1/D^4$.
9. **Forgetting the regenerative area rule:** In a regenerative circuit, net extending force is $P A_r$ (rod area), not $P A_p$, and extension speed is $Q_p / A_r$.
10. **Using a bare freewheeling diode on a high-speed solenoid without checking drop-out lag:** A $0.7\text{ V}$ diode clamp protects the PLC transistor but can stretch solenoid release time by $5\times$ compared to a diode + Zener clamp.
11. **Wiring an E-stop or over-travel limit as normally open (NO):** A broken wire on an NO safety input fails dangerously silent. Safety stops must be NC so a wire break trips the machine.
12. **Putting two moves of the same cylinder in one cascade group:** If $B+$ and $B-$ sit in the same group, the prior limit switch remains active and stalls the bistable valve. Always split before any letter repeats.

---

## Appendix C. Source Index and Figure Specifications

### Source Index
- **Esposito, A. (2009).** *Fluid Power with Applications* (7th ed.), Pearson. Chapters 3 to 11, pp. 75-430 (hydraulic pumps, cylinders, valves, circuits, accumulators, line sizing, pneumatics).
- **Bolton, W. (2015).** *Mechatronics: Electronic Control Systems in Mechanical and Electrical Engineering* (6th ed.), Pearson. Chapters 7 to 8, pp. 167-215 (pneumatic/hydraulic actuation, FRL, logic valves, electro-pneumatics, cascade sequencing).
- **Parr, A. (2011).** *Hydraulics and Pneumatics: A Technician's and Engineer's Guide* (3rd ed.), Butterworth-Heinemann. Chapters 1 to 6, pp. 1-168.
- **Petruzella, F. D. (2017).** *Programmable Logic Controllers* (5th ed.), McGraw-Hill. Chapter 11, pp. 236-265 (sequencer and SFC ladder logic).
- **Festo Didactic.** *Pneumatics & Electro-Pneumatics Basic/Advanced Level* workbooks; **ISO 1219-1:2012** (fluid power graphic symbols) and **ISO 6358** (pneumatic sonic conductance $C$ and critical pressure ratio $b$).
- **Vault Prerequisites:** [[Actuators, power electronics & drives]], [[Pipe Flow, Losses and Networks]], [[Digital logic, microcontrollers & PLCs]].

### Figure Specifications

| File | Section | Description |
|---|---|---|
| `Images/fp-01-hpu-pump-efficiencies.webp` | Section 1 | Hydraulic power unit (HPU) ISO 1219-1 schematic paired with pump efficiency curves ($\eta_v, \eta_m, \eta_o$) vs. pressure. |
| `Images/fp-02-pressure-flow-circuits.webp` | Section 2 | Meter-in vs. meter-out flow-control circuit schematics and rod-side pressure intensification curve. |
| `Images/fp-03-regen-accumulator.webp` | Section 3 | Regenerative cylinder flow-splitting schematic paired with isothermal vs. adiabatic nitrogen accumulator $P$-$V$ curves. |
| `Images/fp-04-line-sizing-cv.webp` | Section 4 | Hydraulic line pressure-drop breakdown (Worked Example 4) and laminar $D^{-4}$ friction drop curve vs. tube ID. |
| `Images/fp-05-pneumatic-frl-logic.webp` | Section 5 | Pneumatic FRL train with shuttle (OR) and dual-pressure (AND) logic stage paired with ISO 6358 subsonic/choked flow curve. |
| `Images/fp-06-electropneumatic-ladder.webp` | Section 6 | 5/2 electro-pneumatic circuit, 24 V DC indirect latching ladder diagram with flyback suppressor, and coil current decay curves. |
| `Images/fp-07-sequence-cascade-plc.webp` | Section 7 | $A+ B+ B- A-$ displacement-step diagram with Group I/II cascade boundary, PLC SFC state machine, and cycle-time breakdown. |
