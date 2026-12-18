---
type: reading-pack
area: Power and Industrial Plant Engineering
subject: Control Engineering
topic: "Process Instrumentation, Sensors, Transmitters, and Final Control Valves"
subtopic:
  - "PID tuning, instrumentation & final control elements"
  - "Process sensors, transmitters & control valves"
concepts:
  - ISA-5.1 P&ID tagging, mounting symbols, and signal-line conventions
  - static instrument metrics (range, span, turndown, accuracy, precision, hysteresis, deadband)
  - root-sum-square (RSS) loop uncertainty propagation and calibration errors (zero, span, linearity)
  - first-order sensor dynamic lag (time constant tau) and dead time (theta)
  - industrial thermocouples (Types J, K, E, T, S, R), Seebeck laws, and cold-junction compensation
  - 2-wire, 3-wire, and 4-wire Pt100 RTD bridge compensation and thermowell wake/lag trade-offs
  - industrial optical, radiation, and two-color pyrometers
  - gauge, absolute, vacuum, and differential pressure measurement (Bourdon, diaphragm, DP cells)
  - hydrostatic DP level measurement, dry-leg zero elevation, and wet-leg zero suppression
  - bubbler, displacer, ultrasonic, radar, and capacitance level instruments
  - differential-pressure flowmeters (orifice, Venturi, nozzle, Pitot), square-root extraction, and permanent pressure loss
  - electromagnetic, Coriolis mass, vortex-shedding, ultrasonic, thermal mass, and turbine flowmeters
  - 2-wire vs. 4-wire 4-20 mA DC loops, live zero, loop compliance resistance, and 3-15 psig I/P conversion
  - HART Bell 202 FSK digital-over-analog communication, Foundation Fieldbus, and intrinsic safety barriers
  - control valve bodies (globe, ball, butterfly, V-notch, diaphragm) and pneumatic/electric actuators
  - valve positioners, stem packing friction, bench set, split-range control, and fail-safe action (FC/FO/FL)
  - inherent vs. installed flow characteristics (linear, equal-percentage, quick-opening) and valve authority N
  - liquid control valve sizing (Cv and Kv), pressure recovery factor FL, cavitation, flashing, and choked flow
sources:
  - "Dale E. Seborg, Thomas F. Edgar, Duncan A. Mellichamp & Francis J. Doyle III, Process Dynamics and Control (4th ed., Wiley), Ch. 8-9"
  - "Bela G. Liptak (ed.), Instrument Engineers' Handbook: Process Measurement and Analysis & Process Control and Optimization (4th ed., CRC Press)"
  - "Curtis D. Johnson, Process Control Instrumentation Technology (8th ed., Pearson), Ch. 4-8"
  - "ANSI/ISA-5.1 (Instrumentation Symbols and Identification) & ANSI/ISA-75.01.01 / IEC 60534-2-1 (Control Valve Sizing Equations)"
  - "Katsuhiko Ogata, Modern Control Engineering (5th ed., Prentice Hall), Ch. 1-5"
  - "B.L. Theraja & A.K. Theraja, A Textbook of Electrical Technology, Vol. IV (23rd ed.), Ch. 73 (pp. 2696-2697)"
  - "CHED Memorandum Order No. 97, s. 2017 (BSME Control Engineering course syllabus)"
status: unread
board-subject: PIPE
tags:
  - control-engineering
  - process-instrumentation
  - sensors
  - transmitters
  - control-valves
  - pipe
  - reading-pack
needs:
  - "[[Electronics & instrumentation devices]]"
  - "[[Fluid Kinematics, Bernoulli, Energy and Momentum]]"
---

# Process Instrumentation, Sensors, Transmitters, and Final Control Valves

> [!abstract] What this reading covers
> This pack builds the physical hardware layer of a plant control loop from the pipe wall to the control room and back to the throttling valve. It extends the introductory transducer physics in [[Electronics & instrumentation devices]] and the fluid energy relations in [[Fluid Kinematics, Bernoulli, Energy and Momentum]] (and [[Open Channel Flow and Flow Measurement]]) into industrial plant engineering: ISA-5.1 tagging, static and dynamic sensor error, industrial temperature, pressure, level, and flow transmitters, 4-20 mA and HART loop design, pneumatic actuators and positioners, and control valve sizing ($C_v$, $K_v$, authority, cavitation, and choked flow). For loop transfer functions and PID tuning that sit on top of this hardware, see [[Control systems]] and [[Modeling, stability & PID controllers]]; for mechatronic encoders and ADC conditioning, see [[Sensors, encoders & signal conditioning]].

---

## 1. Process measurement architecture, ISA-5.1 tagging, and loop performance

Step onto the turbine floor of a geothermal or coal-fired power plant and trace a single temperature control loop on a shell-and-tube heat exchanger. Inside the outlet pipe sits a stainless-steel **thermowell** protecting a Pt100 resistance bulb (**TE-101**). A head-mounted **temperature transmitter** (**TT-101**) converts the resistance change into a $4\text{ to }20\text{ mA}$ DC signal that travels over a shielded twisted pair to a control-room **temperature indicating controller** (**TIC-101**) inside the Distributed Control System (DCS). The controller compares the reading against the operator's setpoint and sends a $4\text{ to }20\text{ mA}$ command back to the field, where a **current-to-pressure (I/P) transducer** (**TY-101**) turns the current into $3\text{ to }15\text{ psig}$ instrument air to stroke a **steam control valve** (**TV-101**). Every loop in a refinery, boiler house, or HVAC plant follows this same four-link physical chain: primary sensing element, transmitter, controller, and final control element *(Seborg et al. Ch. 9; Johnson Ch. 1; Theraja Vol. IV, Ch. 73, pp. 2696-2697)*.

> [!tip] Quick fact
> In Philippine ME board instrumentation terminology (and ANSI/ISA conventions), a **relay** is a device whose function is to pass on information in an unchanged form or in some modified form, while a **transmitter** converts the primary element's raw output into a standardized long-distance signal ($4\text{ to }20\text{ mA}$ DC or $3\text{ to }15\text{ psig}$) *(Johnson Ch. 1; [[Electronics & instrumentation devices]])*.

### 1.1 ISA-5.1 P&ID tagging and symbol conventions

A Piping and Instrumentation Diagram (P&ID) communicates every instrument's measured variable, function, physical location, and signal type using **ANSI/ISA-5.1** letter codes and bubble shapes *(ISA-5.1; Seborg et al. Ch. 9)*:

| Letter | First letter (Measured / Initiating variable) | Succeeding letter (Readout, Output, or Function) |
|---|---|---|
| **T** | Temperature | Transmitter (e.g., TT, PT, FT, LT) |
| **P** | Pressure or vacuum | Point (test connection) |
| **F** | Flow rate | Ratio (as modifier: FF = flow ratio) |
| **L** | Level | Light (pilot) / Low (alarm modifier: LAL) |
| **A** | Analysis (pH, $\text{O}_2$, conductivity) | Alarm (e.g., TAH, LALL) |
| **E** | Voltage (electrical) | Primary sensing element (e.g., TE, FE, PE) |
| **I** | Current (electrical) | Indicator (e.g., TI, PI, FI) |
| **C** | Conductivity (user-defined) | Controller (e.g., TIC, PIC, LIC, FIC) |
| **V** | Vibration or mechanical analysis | Valve, damper, or louver (e.g., TV, FCV, LCV) |
| **Y** | Event, state, or presence | Relay, transducer, compute, or I/P converter (e.g., TY, FY) |
| **S** | Speed or frequency | Switch (e.g., PSH, LSL) |
| **H** | Hand (manual) | High (alarm modifier: PAH, TAHH) |

Bubble mounting and line styles carry physical meaning at a glance:
- **Plain circle (no line across):** Field-mounted instrument located directly on the pipe or local rack (TE-101, TT-101, TY-101).
- **Circle with a single solid horizontal line:** Control-room panel-mounted instrument accessible to the operator.
- **Circle inside a square with a solid horizontal line:** Shared display / DCS or PLC software function accessible to the operator (TIC-101).
- **Signal lines:** Solid line = process piping or impulse tube; dashed line (`- - -`) = electrical signal ($4\text{ to }20\text{ mA}$); solid line with double diagonal cross-hatches (`//`) = pneumatic air signal ($3\text{ to }15\text{ psig}$); line with circles (`o-o-o`) = software or data link (Modbus, OPC, Foundation Fieldbus).

![[ce-inst-01-isa-loop-and-lag.webp|540]]
*Figure 1.1: (a) ANSI/ISA-5.1 P&ID for heat-exchanger temperature loop 101 showing field-mounted TE-101, TT-101, TY-101, DCS controller TIC-101, fail-closed steam valve TV-101, and electrical vs. pneumatic signal lines; (b) first-order sensor step response with dead time $\theta = 2\text{ s}$ and time constant $\tau = 8\text{ s}$ showing $1\tau$ through $5\tau$ settling milestones.*

### 1.2 Static performance metrics and loop uncertainty

Before trusting a reading on a control screen, engineers separate what the instrument can span from how faithfully it reports the truth *(Johnson Ch. 1; Liptak Vol. 1)*:

> [!info] Range, span, and turndown (rangeability)
> The **range** is the interval from the Lower Range Value (**LRV**) to the Upper Range Value (**URV**), written as $[\text{LRV}, \text{URV}]$. The **span** is the algebraic width of that interval:
>
> $$\text{Span} = \text{URV} - \text{LRV}$$
>
> **Turndown ratio** (or **rangeability**) is the ratio of maximum to minimum measurable value over which the instrument maintains its stated accuracy: $\text{Turndown} = Q_{\max} / Q_{\min}$.

- **Accuracy vs. precision:** **Accuracy** is closeness to the true physical value (typically specified as $\pm\%$ of span or $\pm\%$ of reading). **Precision** (repeatability) is how tightly repeated measurements of the same steady input cluster together. A miscalibrated gauge can be highly precise yet inaccurate.
- **Hysteresis and deadband:** **Hysteresis** is the maximum output difference for the same input approached upscale versus downscale (caused by mechanical backlash or spring/diaphragm friction). **Deadband** is the largest input change that produces zero detectable output change.
- **Calibration errors:** A **zero shift** adds a constant offset across the whole range; a **span error** tilts the slope of the calibration line; a **linearity error** bows the curve away from a straight line.
- **Loop uncertainty (RSS vs. worst-case):** When independent instruments sit in series (sensor, transmitter, PLC analog input), their errors combine statistically by **root-sum-square (RSS)**:

$$e_{\text{RSS}} = \sqrt{e_1^2 + e_2^2 + \dots + e_n^2}$$

The conservative **worst-case** bound simply sums the absolute errors: $e_{\text{wc}} = |e_1| + |e_2| + \dots + |e_n|$.

### 1.3 Dynamic response: first-order lag ($\tau$) and dead time ($\theta$)

A temperature sensor buried inside a thick steel thermowell does not jump instantaneously when process fluid heats up. Heat must conduct through the fluid boundary layer, the metal wall, and the internal air gap before the sensing tip warms up. Modeling that thermal capacitance $C_{\text{th}}$ and resistance $R_{\text{th}}$ gives a first-order lag with **time constant** $\tau = R_{\text{th}} C_{\text{th}}$ plus any transport **dead time** (time delay) $\theta$ *(Seborg et al. Ch. 5; Ogata Ch. 5)*:

> [!info] First-order sensor step response with dead time
> For a step change in true process variable from $T_0$ to $T_f$ occurring at $t = 0$, the indicated sensor output $T(t)$ for $t \ge \theta$ is:
>
> $$T(t) = T_0 + (T_f - T_0)\left(1 - e^{-(t - \theta)/\tau}\right)$$
>
> For $0 \le t < \theta$, the sensor remains flat at $T(t) = T_0$. After the dead time passes, the reading completes **$63.2\%$** of the step at $1\tau$, **$86.5\%$** at $2\tau$, **$95.0\%$** at $3\tau$, and **$99.3\%$** at $5\tau$.

> [!example] Example 1.1: Loop uncertainty and thermowell step response
> A heat-exchanger outlet temperature loop is calibrated for a range of $0\text{ to }200\ {}^\circ\text{C}$. Component accuracy specifications (all stated as $\%$ of span) are: Pt100 sensor $\pm 0.5\%$, head transmitter $\pm 0.2\%$, and PLC analog input card $\pm 0.1\%$. The sensor inside its thermowell has a transport dead time $\theta = 2.0\text{ s}$ and a first-order time constant $\tau = 8.0\text{ s}$.
> 1. Compute the overall RSS loop uncertainty and worst-case uncertainty in ${}^\circ\text{C}$.
> 2. If the fluid temperature steps suddenly from $60\ {}^\circ\text{C}$ to $140\ {}^\circ\text{C}$ at $t = 0$, find the indicated temperature at $t = 10.0\text{ s}$ and the time required for the reading to reach $136.0\ {}^\circ\text{C}$.
>
> **Solution:**
>
> **Step 1 (Static loop uncertainty):**
> The span is $\text{Span} = 200\ {}^\circ\text{C} - 0\ {}^\circ\text{C} = 200\ {}^\circ\text{C}$. Convert each component error to ${}^\circ\text{C}$:
>
> $$e_{\text{sensor}} = 0.005 \times 200\ {}^\circ\text{C} = 1.00\ {}^\circ\text{C}, \quad e_{\text{tx}} = 0.002 \times 200\ {}^\circ\text{C} = 0.40\ {}^\circ\text{C}, \quad e_{\text{PLC}} = 0.001 \times 200\ {}^\circ\text{C} = 0.20\ {}^\circ\text{C}$$
>
> Combine by RSS and worst-case sum:
>
> $$e_{\text{RSS}} = \sqrt{(1.00\ {}^\circ\text{C})^2 + (0.40\ {}^\circ\text{C})^2 + (0.20\ {}^\circ\text{C})^2} = \sqrt{1.20}\ {}^\circ\text{C} = 1.095\ {}^\circ\text{C}$$
>
> $$e_{\text{wc}} = 1.00\ {}^\circ\text{C} + 0.40\ {}^\circ\text{C} + 0.20\ {}^\circ\text{C} = 1.60\ {}^\circ\text{C}$$
>
> **Step 2 (Indicated temperature at $t = 10.0\text{ s}$):**
> Since $t = 10.0\text{ s} > \theta = 2.0\text{ s}$, the elapsed lag time is $t - \theta = 8.0\text{ s} = 1\tau$:
>
> $$T(10.0\text{ s}) = 60\ {}^\circ\text{C} + (140\ {}^\circ\text{C} - 60\ {}^\circ\text{C})\left(1 - e^{-(10.0\text{ s} - 2.0\text{ s})/8.0\text{ s}}\right) = 60\ {}^\circ\text{C} + 80\ {}^\circ\text{C}(1 - e^{-1}) = 110.57\ {}^\circ\text{C}$$
>
> **Step 3 (Time to reach $136.0\ {}^\circ\text{C}$):**
> Notice that $(136.0 - 60.0)/(140.0 - 60.0) = 76.0/80.0 = 0.950$ ($95\%$ of the step):
>
> $$t = \theta - \tau \ln\!\left(1 - \frac{136.0\ {}^\circ\text{C} - 60.0\ {}^\circ\text{C}}{140.0\ {}^\circ\text{C} - 60.0\ {}^\circ\text{C}}\right) = 2.0\text{ s} - (8.0\text{ s})\ln(0.05) = 2.0\text{ s} + 23.97\text{ s} = 25.97\text{ s}$$
>
> > [!success] Answer
> > 1. Loop uncertainty: **$\pm 1.10\ {}^\circ\text{C}$ (RSS, $0.55\%$ of span)** and **$\pm 1.60\ {}^\circ\text{C}$ (worst-case)**.
> > 2. At $t = 10.0\text{ s}$, the sensor reads **$110.6\ {}^\circ\text{C}$**; it reaches $136.0\ {}^\circ\text{C}$ at **$t = 26.0\text{ s}$**.

---

## 2. Industrial temperature measurement and thermowell engineering

In [[Electronics & instrumentation devices]], we established the physics of the Seebeck effect, platinum RTDs, NTC thermistors, and pyrometers. On an industrial plant floor, picking the right temperature sensor requires solving three practical problems that never show up in a benchtop lab: how to compensate for a fluctuating control-room terminal temperature on a thermocouple, how to cancel tens of meters of copper cable resistance on an RTD, and how to armor the probe against high-velocity steam without making the loop too sluggish to control *(Johnson Ch. 4; Liptak Vol. 1)*.

### 2.1 Industrial thermocouple types, laws, and cold-junction compensation

A thermocouple does not measure absolute hot-junction temperature $T_h$; it generates a millivolt EMF proportional to the temperature difference between the hot sensing junction ($T_h$) and the cold reference junction ($T_{\text{ref}}$) where the thermocouple wires land on copper transmitter terminals *(Johnson Ch. 4)*:

| ANSI Type | Alloy pair ($+$ / $-$) | Practical range (${}^\circ\text{C}$) | Typical sensitivity ($\mu\text{V}/{}^\circ\text{C}$) | Primary industrial application |
|---|---|---|---|---|
| **Type J** | Iron / Constantan | $0\text{ to }760$ | $\approx 52$ | General purpose, inert/reducing atmospheres; iron rusts in moist air |
| **Type K** | Chromel / Alumel | $-200\text{ to }1260$ | $\approx 41$ | Most common plant thermocouple; boilers, exhaust ducts, oxidizing gas |
| **Type E** | Chromel / Constantan | $-200\text{ to }900$ | $\approx 68$ | Highest EMF sensitivity among base-metal types; cryogenic and small $\Delta T$ |
| **Type T** | Copper / Constantan | $-200\text{ to }370$ | $\approx 43$ | Moisture-resistant; refrigeration, food plants, chilled-water lines |
| **Type S / R** | Pt-Rh ($10\%$ or $13\%$) / Pt | $0\text{ to }1600$ | $\approx 6\text{ to }12$ | Noble-metal types; high-temperature furnaces, glass kilns, lab standards |

Three empirical thermoelectric laws make industrial thermocouple wiring work:
1. **Law of Homogeneous Circuits:** Heat applied along a single uniform wire generates zero net EMF; only dissimilar-metal junctions at different temperatures produce voltage.
2. **Law of Intermediate Metals:** Inserting a third metal (copper terminals, solder, or a voltmeter) into the circuit introduces zero net error provided both ends of that third metal sit at the **same temperature**.
3. **Law of Intermediate Temperatures (Cold-Junction Compensation, CJC):** Standard NIST thermocouple tables are referenced to an ice bath at $0\ {}^\circ\text{C}$. Because real transmitter terminals sit at ambient temperature $T_{\text{ref}} \ne 0\ {}^\circ\text{C}$, the transmitter measures $T_{\text{ref}}$ with an onboard RTD or thermistor and adds the missing reference voltage:

$$E(T_h, 0\ {}^\circ\text{C}) = E_{\text{measured}}(T_h, T_{\text{ref}}) + E_{\text{table}}(T_{\text{ref}}, 0\ {}^\circ\text{C})$$

> [!tip] Quick fact
> Never run ordinary copper wire from a field thermocouple head back to a control-room cabinet. Doing so moves the cold junction out into the hot pipe rack where the transmitter cannot measure it. Always use **thermocouple extension-grade wire** matched to the thermocouple type (or mount a head transmitter right at the thermowell and run $4\text{ to }20\text{ mA}$ copper cable).

![[ce-inst-02-temp-sensors-and-rtd-bridge.webp|540]]
*Figure 2.1: (a) Seebeck EMF versus hot-junction temperature (referenced to $0\ {}^\circ\text{C}$) for standard industrial thermocouple types E, J, K, T, and S; (b) 3-wire Pt100 Wheatstone bridge wiring showing how equal lead resistances $R_{L1}$ and $R_{L2}$ sit in adjacent bridge arms to cancel cable-resistance error.*

### 2.2 Industrial RTDs: Callendar-Van Dusen and 2/3/4-wire compensation

For temperatures below $600\ {}^\circ\text{C}$ where accuracy, repeatability, and long-term drift stability matter (heat balances, boiler feedwater, HVAC chillers), engineers prefer a **Pt100 RTD** ($R_0 = 100.0\ \Omega$ at $0\ {}^\circ\text{C}$, IEC 60751 linear coefficient $\alpha = 0.00385\ /{}^\circ\text{C}$ and a slope of $0.385\ \Omega/{}^\circ\text{C}$). Over wide spans, exact transmitters apply the **Callendar-Van Dusen** polynomial ($R(T) = R_0[1 + AT + BT^2]$ for $T \ge 0\ {}^\circ\text{C}$), while hand calculations use the linear form $R(T) = R_0[1 + \alpha(T - T_0)]$.

Because a Pt100 changes by only $0.385\ \Omega$ per ${}^\circ\text{C}$, even $1.5\ \Omega$ of copper lead-wire resistance produces a $+4\ {}^\circ\text{C}$ error! Industrial plants solve this with three wiring topologies *(Johnson Ch. 4; Liptak Vol. 1)*:
- **2-wire RTD:** Both lead resistances ($2R_L$) add directly in series with $R_{\text{RTD}}$. Acceptable only for short local runs ($< 3\text{ m}$) or high-resistance Pt1000 sensors.
- **3-wire RTD (industrial standard):** Places two matched leads ($R_{L1}$ and $R_{L2}$) in **adjacent arms** of a Wheatstone bridge while the third lead ($R_{L3}$) carries excitation/sense return. Provided $R_{L1} = R_{L2}$, cable resistance cancels out completely at balance.
- **4-wire RTD (laboratory / custody transfer):** Two outer wires drive a known constant excitation current $I_{\text{ex}}$ through the Pt100 while two inner high-impedance voltmeter wires sense the voltage drop directly across the bulb with virtually zero current. That layout cancels lead resistance even if the wires are unequal.

### 2.3 Thermowells and industrial pyrometers

Almost every plant temperature probe sits inside a drilled bar-stock **thermowell** screwed or flanged into the pipe. A thermowell lets technicians replace a failed sensor without depressurizing the boiler or draining the line, but it adds thermal mass (increasing $\tau$ from $\approx 2\text{ s}$ bare to $10\text{ to }30\text{ s}$ in a heavy well) and exposes the stem to vortex-induced vibration. Under **ASME PTC 19.3 TW**, high-velocity steam thermowells are tapered or stepped so their natural structural frequency stays safely above the fluid's vortex-shedding wake frequency.

Above $1200\ {}^\circ\text{C}$, or on moving hot targets (rotary kilns, steel strips, boiler furnace flames), non-contact **pyrometers** infer temperature from thermal radiation ($E = \varepsilon \sigma T^4$). Single-wavelength infrared pyrometers require knowing surface **emissivity** $\varepsilon$ accurately and lose accuracy through dust or smoke. **Two-color (ratio) pyrometers** measure radiation at two closely spaced wavelengths and compute their ratio, which cancels out emissivity (for gray bodies) and partial sight-glass or smoke obscuration *(Liptak Vol. 1)*.

> [!example] Example 2.1: Thermocouple CJC and 2-wire vs. 3-wire Pt100 error
> 1. A Type K thermocouple inside a boiler superheater duct produces a measured voltage of $15.16\text{ mV}$ at a transmitter terminal block sitting at $30\ {}^\circ\text{C}$. From Type K reference tables, $E(30\ {}^\circ\text{C}, 0\ {}^\circ\text{C}) = 1.203\text{ mV}$. Estimate the true hot-junction temperature using an average Type K sensitivity of $41.0\ \mu\text{V}/{}^\circ\text{C}$.
> 2. A Pt100 RTD ($R_0 = 100.0\ \Omega$, $\alpha = 0.00385\ /{}^\circ\text{C}$) measures a feedwater line at $150.0\ {}^\circ\text{C}$ through a cable whose resistance is $R_L = 0.77\ \Omega$ per conductor. Calculate the temperature error if wired as a 2-wire circuit versus a balanced 3-wire circuit.
>
> **Solution:**
>
> **Step 1 (Cold-junction compensation):**
> Add the reference-junction EMF to recover the $0\ {}^\circ\text{C}$-referenced EMF:
>
> $$E(T_h, 0\ {}^\circ\text{C}) = 15.16\text{ mV} + 1.203\text{ mV} = 16.363\text{ mV}$$
>
> Divide by the linear sensitivity $S = 41.0\ \mu\text{V}/{}^\circ\text{C} = 0.0410\text{ mV}/{}^\circ\text{C}$:
>
> $$T_h \approx \frac{16.363\text{ mV}}{0.0410\text{ mV}/{}^\circ\text{C}} = 399.1\ {}^\circ\text{C}$$
>
> (Forgetting CJC would have misread $15.16/0.0410 = 369.8\ {}^\circ\text{C}$, nearly $30\ {}^\circ\text{C}$ too low!)
>
> **Step 2 (Pt100 2-wire vs. 3-wire error):**
> At $T_{\text{true}} = 150.0\ {}^\circ\text{C}$, the true RTD resistance is:
>
> $$R_{\text{true}} = 100.0\ \Omega\,[1 + (0.00385\ /{}^\circ\text{C})(150.0\ {}^\circ\text{C})] = 157.750\ \Omega$$
>
> In a 2-wire circuit, both leads add in series:
>
> $$R_{\text{2-wire}} = 157.750\ \Omega + 2(0.77\ \Omega) = 159.290\ \Omega$$
>
> Converting $R_{\text{2-wire}}$ back to indicated temperature:
>
> $$T_{\text{2-wire}} = \frac{(159.290\ \Omega / 100.0\ \Omega) - 1}{0.00385\ /{}^\circ\text{C}} = 154.00\ {}^\circ\text{C} \implies \Delta T_{\text{error}} = +4.00\ {}^\circ\text{C}$$
>
> In a balanced 3-wire bridge with identical leads ($R_{L1} = R_{L2} = 0.77\ \Omega$), the lead resistances cancel in adjacent arms. The lead-wire error is therefore **$\Delta T_{\text{error}} = 0.00\ {}^\circ\text{C}$**.
>
> > [!success] Answer
> > 1. Compensated hot-junction temperature: **$399.1\ {}^\circ\text{C}$** (from $E_{\text{total}} = 16.363\text{ mV}$).
> > 2. A 2-wire Pt100 reads **$154.0\ {}^\circ\text{C}$ ($+4.00\ {}^\circ\text{C}$ high)**; a balanced 3-wire bridge reduces the lead-wire error to **$0\ {}^\circ\text{C}$**.

---

## 3. Industrial pressure and hydrostatic level measurement

Walk past a deaerator tank or steam drum in a power plant and notice two thin stainless-steel impulse lines running down from the top and bottom of the vessel to a single palm-sized **differential pressure (DP) transmitter**. Pressure and liquid level are joined at the hip in process plants because hydrostatic pressure $P = \rho g h$ lets one rugged, externally mounted DP cell measure both pressure drop across filters/orifices and liquid inventory inside pressurized tanks *(Seborg et al. Ch. 9; Johnson Ch. 5)*.

### 3.1 Pressure references and industrial sensing elements

Every pressure transmitter measures a pressure difference relative to one of three references:
- **Gauge pressure ($P_g$):** Measured relative to local atmospheric pressure ($P_{\text{abs}} = P_g + P_{\text{atm}}$). Vacuum gauges measure negative gauge pressure below $P_{\text{atm}}$.
- **Absolute pressure ($P_{\text{abs}}$):** Measured relative to a sealed full-vacuum reference chamber (mandatory for condenser vacuum and distillation column tops so barometric weather swings do not corrupt the reading).
- **Differential pressure ($\Delta P = P_{\text{HP}} - P_{\text{LP}}$):** Measured across two process ports (high-pressure HP and low-pressure LP) for DP level, DP flow, and filter fouling monitoring.

Industrial pressure hardware converts force per unit area into either mechanical motion or an electronic signal *(Liptak Vol. 1; [[Electronics & instrumentation devices]])*:
- **Mechanical elastic elements:** **Bourdon tubes** (C-type, spiral, helical) for local gauges up to $100\text{ MPa}$ (always protected by a water-filled **pigtail siphon** on live steam lines so steam condenses before touching the brass/steel tube); **bellows** and **capsule diaphragms** for low-pressure draft and vacuum gauges.
- **Electronic DP transmitters (smart transmitters):** A thin stainless-steel isolating diaphragm transmits process pressure through incompressible silicone fill oil to a central sensing element: either a **piezoresistive silicon strain-gauge bridge** (Wheatstone bridge etched onto a silicon wafer) or a **capacitive differential cell** (a taut center diaphragm moves between two fixed capacitor plates so $\Delta C / C \propto \Delta P$). For corrosive slurries or sanitary food tanks, a flush **diaphragm seal (remote seal)** keeps process fluid out of the impulse tubing.

### 3.2 Hydrostatic DP level: dry leg, zero elevation, and wet leg

In an **open (vented) tank** with the DP transmitter mounted right at the bottom tap, the LP port vents to atmosphere and $\Delta P = \rho_w g\,SG_p\,h$, giving $\text{LRV} = 0$ at $h = 0$ and $\text{URV} = \rho_w g\,SG_p\,H$ at $h = H$.

In real industrial vessels, two complications arise *(Johnson Ch. 5; Liptak Vol. 1)*:

> [!info] Dry-leg zero elevation vs. wet-leg zero suppression
> 1. **Dry-leg pressurized tank with transmitter mounted distance $d$ below the bottom tap (Zero Elevation):** The LP port connects to the top vapor space ($P_{\text{gas}}$ cancels out), while the HP impulse line stays full of process liquid of height $d$. Therefore:
>
> $$\Delta P = P_{\text{HP}} - P_{\text{LP}} = \rho_w g\,SG_p\,(h + d)$$
>
> At $h = 0$, $\Delta P = +\rho_w g\,SG_p\,d > 0$. The transmitter's zero is **elevated** (shifted upward into positive $\Delta P$) so that $4\text{ mA}$ corresponds to $h = 0$.
>
> 2. **Wet-leg condensing tank such as a steam drum (Zero Suppression):** Steam entering the top LP impulse line would condense unevenly and ruin a dry leg. Instead, engineers install a **condensing pot** at the top tap and deliberately fill the LP reference leg to a constant height $H_{\text{wet}}$ with cool condensate ($SG_w$). With the transmitter at the bottom tap:
>
> $$\Delta P = P_{\text{HP}} - P_{\text{LP}} = \rho_w g\,(SG_p\,h - SG_w\,H_{\text{wet}})$$
>
> Because $SG_w\,H_{\text{wet}} > SG_p\,h$ even at $100\%$ level, $\Delta P$ is **negative** across the entire level range (most negative at $0\%$ level, least negative at $100\%$ level). The transmitter's zero is **suppressed** (shifted into negative $\Delta P$).

> [!tip] Quick fact
> Terminology check on exams: ISA/textbook definitions sometimes swap the words "elevation" and "suppression" depending on whether the speaker refers to the *applied pressure* or the *calibration adjustment*. Always verify the **sign of LRV and URV numerically** from $\Delta P = P_{\text{HP}} - P_{\text{LP}}$ first: a head on the HP side makes LRV **positive**; a taller wet leg on the LP side makes LRV **negative**.

![[ce-inst-03-dp-level-wet-vs-dry-leg.webp|540]]
*Figure 3.1: Hydrostatic DP level installations on pressurized vessels: (a) dry-leg system with transmitter mounted $d$ below the bottom tap producing positive LRV (zero elevation); (b) wet-leg boiler drum with condensing pot and full LP reference leg $H_{\text{wet}}$ producing negative $\Delta P$ across the span (zero suppression).*

### 3.3 Other industrial level instruments

When liquid density varies (making hydrostatic DP inaccurate) or fluids are viscous, foaming, or corrosive, plants select alternative level technologies *(Liptak Vol. 1)*:
- **Bubbler (air purge) system:** A small steady flow of compressed air or nitrogen bubbles out of a dip tube near the bottom of an open sump or slurry tank; backpressure in the tube equals $\rho g h$. All electronics stay outside the hot or corrosive liquid.
- **Displacer (torque-tube) transmitter:** Uses Archimedes' buoyancy principle ($F_b = \rho g A_{\text{disp}} h$) on a vertical weighted cylinder hung from a torque tube; ideal for liquid-liquid **interface level** (e.g., oil over water in a separator) as well as drum level.
- **Non-contact radar and ultrasonic:** Emit microwave pulses (radar, unaffected by vapor temperature, pressure, or steam) or acoustic pulses (ultrasonic, inexpensive for open water tanks, but blocked by heavy foam or vacuum) and measure time-of-flight $t_{\text{TOF}} = 2 d_{\text{ullage}} / c$.
- **Guided-wave radar (GWR) and RF capacitance:** Launch pulses or measure dielectric capacitance along a metal probe immersed in the tank; reliable in narrow stilling wells and agitated vessels.

> [!example] Example 3.1: Wet-leg DP level calibration on a pressurized steam drum
> A boiler steam drum has bottom and top level taps spaced $H = 1.50\text{ m}$ apart. At operating saturation temperature, the hot boiler water has specific gravity $SG_p = 0.85$. A condensing pot keeps the external LP wet leg permanently full of cool condensate ($SG_w = 1.00$) over a vertical height $H_{\text{wet}} = 1.80\text{ m}$ down to the DP transmitter located at the bottom tap elevation. Take $\rho_w = 1000\text{ kg/m}^3$ and $g = 9.81\text{ m/s}^2$.
> 1. Calculate the Lower Range Value (LRV at $h = 0$), Upper Range Value (URV at $h = 1.50\text{ m}$), and calibration span in $\text{kPa}$.
> 2. If the transmitter currently senses $\Delta P = -10.50\text{ kPa}$, determine the drum water level $h$, percentage level, and linear $4\text{ to }20\text{ mA}$ output.
>
> **Solution:**
>
> **Step 1 (LRV, URV, and span):**
> Drum steam pressure $P_{\text{drum}}$ acts equally on both HP and LP ports and cancels out:
>
> $$\Delta P(h) = P_{\text{HP}} - P_{\text{LP}} = \rho_w g\,(SG_p\,h - SG_w\,H_{\text{wet}})$$
>
> At $h = 0\text{ m}$ ($0\%$ level):
>
> $$\text{LRV} = (1000\text{ kg/m}^3)(9.81\text{ m/s}^2)\big[(0.85)(0\text{ m}) - (1.00)(1.80\text{ m})\big] = -17{,}658\text{ Pa} = -17.658\text{ kPa}$$
>
> At $h = 1.50\text{ m}$ ($100\%$ level):
>
> $$\text{URV} = (1000\text{ kg/m}^3)(9.81\text{ m/s}^2)\big[(0.85)(1.50\text{ m}) - (1.00)(1.80\text{ m})\big] = -5{,}150\text{ Pa} = -5.150\text{ kPa}$$
>
> $$\text{Span} = \text{URV} - \text{LRV} = (-5.150\text{ kPa}) - (-17.658\text{ kPa}) = 12.508\text{ kPa}$$
>
> **Step 2 (Level and mA output at $\Delta P = -10.50\text{ kPa}$):**
> Solve $\Delta P - \text{LRV} = \rho_w g\,SG_p\,h$:
>
> $$h = \frac{-10.50\text{ kPa} - (-17.658\text{ kPa})}{(1000\text{ kg/m}^3)(9.81\text{ m/s}^2)(0.85) / 1000\text{ Pa/kPa}} = \frac{7.158\text{ kPa}}{8.3385\text{ kPa/m}} = 0.858\text{ m}$$
>
> $$\text{Level \%} = \frac{0.858\text{ m}}{1.50\text{ m}} \times 100\% = 57.23\%$$
>
> $$I = 4\text{ mA} + 16\text{ mA}(0.5723) = 13.16\text{ mA}$$
>
> > [!success] Answer
> > 1. Calibration range: **$\text{LRV} = -17.66\text{ kPa}$**, **$\text{URV} = -5.15\text{ kPa}$**, **$\text{Span} = 12.51\text{ kPa}$**.
> > 2. At $\Delta P = -10.50\text{ kPa}$, the drum level is **$0.858\text{ m}$ ($57.2\%$)** and the transmitter outputs **$13.16\text{ mA}$**.

---

## 4. Industrial process flow measurement and square-root extraction

In [[Fluid Kinematics, Bernoulli, Energy and Momentum]] and [[Open Channel Flow and Flow Measurement]], Bernoulli's equation and continuity showed that forcing a fluid through a pipe constriction converts static pressure energy into kinetic energy. The resulting pressure drop is proportional to velocity squared. In a process plant, we turn that fluid-mechanics principle into a continuous $4\text{ to }20\text{ mA}$ flow transmitter, then weigh its pumping-energy penalty and turndown limits against modern non-intrusive flowmeters *(Seborg et al. Ch. 9; Liptak Vol. 1)*.

### 4.1 Differential-pressure (DP) flowmeters and square-root extraction

For an incompressible fluid of density $\rho$ passing through an orifice plate, flow nozzle, or Venturi tube of throat area $A_2$, diameter ratio $\beta = d/D$, and discharge coefficient $C_d$, the volumetric flow rate is:

$$Q = \frac{C_d\,A_2}{\sqrt{1 - \beta^4}}\sqrt{\frac{2\,\Delta P}{\rho}} = K\sqrt{\Delta P}$$

Because $Q$ is proportional to $\sqrt{\Delta P}$, the normalized transmitter equation is:

> [!info] Square-root scaling for DP flow transmitters
> $$\frac{Q}{Q_{\max}} = \sqrt{\frac{\Delta P}{\Delta P_{\max}}} \qquad \Longleftrightarrow \qquad \frac{\Delta P}{\Delta P_{\max}} = \left(\frac{Q}{Q_{\max}}\right)^2$$
>
> A **square-root extractor** (built into smart DP transmitters or programmed in the PLC/DCS) takes the square root of the normalized differential pressure so that the $4\text{ to }20\text{ mA}$ signal is **linear with volumetric flow $Q$** rather than with $\Delta P$.

This square-law relationship explains the classic limitation of every DP flowmeter: **poor low-flow turndown (typically $3:1$ to $4:1$)**. At $25\%$ of maximum flow, the differential pressure drops to $(0.25)^2 = 6.25\%$ of $\Delta P_{\max}$. At $10\%$ flow, $\Delta P$ is only $1\%$ of full scale, where transmitter zero drift and noise swamp the signal!

The choice among DP primary elements trades capital cost against **permanent (unrecoverable) pressure loss**:
- **Concentric sharp-edged orifice plate:** Lowest cost, easy to replace between pipe flanges, standard for clean liquids, gases, and steam, but creates abrupt downstream eddies that waste **$60\%\text{ to }70\%$** of the measured $\Delta P$ as permanent head loss.
- **Flow nozzle (ASME / ISA):** Contoured inlet tolerates high-velocity steam and resists erosion better than an orifice, with moderate permanent loss ($\approx 35\%\text{ to }50\%$).
- **Venturi tube:** Gradual converging cone and $7^\circ$ diverging diffuser recover almost all kinetic energy, cutting permanent pressure loss to **$10\%\text{ to }15\%$** and allowing suspended solids/slurries to pass without damming; ideal on large-diameter cooling-water mains where pumping power dominates life-cycle cost.
- **Averaging Pitot tube (Annubar):** Low permanent loss and hot-tappable into large ducts/pipes, best for clean gases and HVAC air ducts.

![[ce-inst-04-dp-flow-sqrt-and-pressure-recovery.webp|540]]
*Figure 4.1: (a) Square-root relationship between differential pressure and flow rate illustrating why DP flowmeters lose sensitivity below $25\%$ flow; (b) axial static pressure profile through an orifice plate versus a Venturi tube comparing vena contracta drop and permanent pressure loss.*

### 4.2 Modern industrial flowmeters: selection by fluid physics

When a plant needs wider turndown ($10:1$ to $100:1$), zero permanent pressure drop, or direct mass flow without density compensation, engineers step beyond DP elements *(Liptak Vol. 1; Johnson Ch. 5)*:

| Flowmeter type | Operating physical principle | Turndown | Best application | Key limitation / requirement |
|---|---|---|---|---|
| **Electromagnetic (Magmeter)** | Faraday's law: $E = B L v$ induced across conductive fluid | $20:1\text{ to }100:1$ | Water, wastewater, corrosive acids, slurries; zero pressure drop | Fluid must be electrically conductive ($\ge 5\ \mu\text{S/cm}$); fails on hydrocarbons, steam, and gases |
| **Coriolis mass** | Oscillating U-tube twists with phase shift $\Delta \phi \propto \dot{m}$ | $20:1\text{ to }100:1$ | Direct **mass flow** and density (fuel oil, chemical batching, custody transfer) | High capital cost; bulky above $150\text{ mm}$ pipe size; sensitive to entrained gas slugs |
| **Vortex shedding** | Bluff body sheds vortices at $f = St\,v / d$ (Strouhal number $St$) | $10:1\text{ to }20:1$ | Saturated/superheated **steam**, compressed air, clean liquids | Requires turbulent flow ($Re > 10{,}000$); sensitive to pipe vibration |
| **Ultrasonic (Transit-time)** | Downstream vs. upstream acoustic travel-time difference $\Delta t \propto v$ | $20:1\text{ to }50:1$ | Clean liquids and gases; clamp-on retrofits with zero pipe cutting | Bubbles or heavy solids attenuate transit-time beam (use **Doppler** ultrasonic for dirty slurries instead) |
| **Thermal mass** | Heated sensor cools faster as mass flux rises (King's law) | $50:1\text{ to }100:1$ | Low-pressure gases, flare gas, compressed air, combustion air | Calibration depends strongly on gas composition and moisture |
| **Turbine / Positive Displacement (PD)** | Rotor speed $\propto Q$ (turbine); trapped chambers $\propto V$ (PD) | $10:1\text{ to }30:1$ | Clean low-viscosity fuels (turbine); viscous lube oil/custody transfer (PD) | Moving bearings wear; requires upstream strainers and straight pipe runs |

> [!tip] Quick fact
> Board-exam selection shortcuts: need **direct mass flow** independent of fluid density and viscosity? Pick **Coriolis**. Measuring **dirty conductive slurry** with zero pressure drop? Pick **Electromagnetic (Magmeter)**. Measuring **high-temperature plant steam** with no moving parts and better turndown than an orifice? Pick **Vortex shedding**.

> [!example] Example 4.1: Orifice DP flow transmitter and square-root extraction
> An orifice-plate flowmeter on a boiler feedwater header is sized so that full-scale flow $Q_{\max} = 120.0\text{ m}^3/\text{h}$ produces a differential pressure $\Delta P_{\max} = 25.0\text{ kPa}$.
> 1. When the measured differential pressure is $\Delta P = 9.0\text{ kPa}$, calculate the actual volumetric flow rate $Q$.
> 2. Compare the transmitter's $4\text{ to }20\text{ mA}$ output if it transmits raw linear $\Delta P$ versus square-root-extracted linear flow $Q$.
> 3. What differential pressure occurs when the plant turns down to $25\%$ of maximum flow ($30.0\text{ m}^3/\text{h}$)?
>
> **Solution:**
>
> **Step 1 (Actual flow rate at $\Delta P = 9.0\text{ kPa}$):**
>
> $$Q = Q_{\max}\sqrt{\frac{\Delta P}{\Delta P_{\max}}} = (120.0\text{ m}^3/\text{h})\sqrt{\frac{9.0\text{ kPa}}{25.0\text{ kPa}}} = (120.0\text{ m}^3/\text{h})(0.600) = 72.0\text{ m}^3/\text{h}$$
>
> **Step 2 (Compare linear-DP vs. square-root-extracted mA outputs):**
> Without square-root extraction (transmitter linear with $\Delta P$, fraction $= 9.0/25.0 = 0.360$):
>
> $$I_{\text{DP-linear}} = 4.0\text{ mA} + (16.0\text{ mA})(0.360) = 9.76\text{ mA}$$
>
> With square-root extraction enabled (transmitter linear with $Q$, fraction $= 72.0/120.0 = 0.600$):
>
> $$I_{\text{flow-linear}} = 4.0\text{ mA} + (16.0\text{ mA})(0.600) = 13.60\text{ mA}$$
>
> (Note: never enable square-root extraction in *both* the transmitter and the PLC simultaneously, or the PLC will take the fourth root of $\Delta P$!)
>
> **Step 3 (Differential pressure at $25\%$ flow turndown):**
>
> $$\Delta P_{25\%} = \Delta P_{\max}\left(\frac{Q}{Q_{\max}}\right)^2 = (25.0\text{ kPa})(0.25)^2 = 1.563\text{ kPa}$$
>
> That is only $6.25\%$ of full-scale $\Delta P$. This small signal explains why orifice accuracy degrades rapidly below $4:1$ turndown.
>
> > [!success] Answer
> > 1. Flow rate at $\Delta P = 9.0\text{ kPa}$: **$72.0\text{ m}^3/\text{h}$ ($60.0\%$ of full scale)**.
> > 2. Transmitter output: **$9.76\text{ mA}$** (raw $\Delta P$-linear) vs. **$13.60\text{ mA}$** (square-root extracted).
> > 3. At $25\%$ flow, differential pressure drops to **$1.56\text{ kPa}$ ($6.25\%$ of $\Delta P_{\max}$)**.

---

## 5. Industrial transmitters, signal transmission, and smart loops

Once a sensor produces a millivolt, ohm, or pressure change out on the pipe rack, that weak signal must travel $100\text{ to }500\text{ m}$ through noisy motor-control trays back to the control room without losing accuracy. Voltage signals ($0\text{ to }10\text{ V}$) suffer $I R$ voltage drop along long cables and pick up electromagnetic noise. That physical problem is why the process industries standardized on the **2-wire $4\text{ to }20\text{ mA}$ DC current loop** *(Johnson Ch. 1, 8; Seborg et al. Ch. 9)*.

### 5.1 2-wire vs. 4-wire 4-20 mA loops and compliance resistance

In a series circuit, Kirchhoff's current law guarantees that the exact same current flows through the power supply, the cable, the PLC input resistor, and the field transmitter, regardless of cable length or contact resistance. Using **$4\text{ mA}$ as the "live zero"** serves two simultaneous engineering purposes:
1. **Fault detection:** A valid $0\%$ process reading draws $4.0\text{ mA}$, whereas a cut wire, blown fuse, or dead transmitter drops to $0\text{ mA}$ (under-range alarm). Under **NAMUR NE43**, smart transmitters drive $\le 3.6\text{ mA}$ or $\ge 21.0\text{ mA}$ to signal internal diagnostics faults.
2. **Loop power:** In a **2-wire (loop-powered) transmitter**, the transmitter itself runs its entire microprocessor and sensor excitation off less than $3.5\text{ mA}$ drawn from the same two wires that carry the $4\text{ to }20\text{ mA}$ signal. High-power devices like magnetic or Coriolis flowmeters require separate AC/DC power leads and therefore use a **4-wire (externally powered)** configuration.

Although cable resistance does not change the current directly, the loop power supply $V_s$ (typically $24\text{ V DC}$) must push $20\text{ mA}$ through all series resistances while leaving at least the transmitter's minimum operating terminal voltage $V_{\min}$ (typically $10\text{ to }12\text{ V}$):

> [!info] 2-wire loop compliance resistance budget
> $$R_{\text{loop,total}} = R_{\text{wire}} + R_{\text{PLC}} + R_{\text{other}} \le R_{\max} = \frac{V_s - V_{\min}}{0.020\text{ A}}$$
>
> At the PLC analog input card, a precision **$250\ \Omega$ shunt resistor** converts $4\text{ to }20\text{ mA}$ into a clean **$1.0\text{ to }5.0\text{ V DC}$** signal for the ADC.

![[ce-inst-05-4-20ma-loop-compliance.webp|540]]
*Figure 5.1: (a) Series 2-wire $4\text{ to }20\text{ mA}$ DC loop powered by $24\text{ V DC}$ with cable resistance, $250\ \Omega$ PLC/HART load resistor, and tapped HART modem; (b) loop compliance envelope showing $R_{\max}$ versus supply voltage $V_s$ and the $250\ \Omega$ HART minimum resistance line.*

### 5.2 Pneumatic 3-15 psig loops, HART, Fieldbus, and intrinsic safety

- **Pneumatic $3\text{ to }15\text{ psig}$ ($20\text{ to }100\text{ kPa}$):** Still universal on the final link from an **I/P transducer** to a pneumatic control valve actuator. Just like $4\text{ mA}$, the **$3\text{ psig}$ live zero** detects broken air tubing ($0\text{ psig}$), and compressed air is inherently explosion-proof in hazardous petrochemical zones. Linear scaling uses the same fraction: $P_{\text{air}} = 3\text{ psig} + 12\text{ psig}\cdot\text{fraction}$.
- **HART (Highway Addressable Remote Transducer):** Superimposes a digital **Bell 202 Frequency-Shift Keying (FSK)** signal ($1200\text{ Hz}$ for logic `1`, $2200\text{ Hz}$ for logic `0`, $\pm 0.5\text{ mA}$ sine wave) directly on top of the analog $4\text{ to }20\text{ mA}$ wire. Because a sine wave has zero average DC value, digital calibration, range changes, and valve diagnostics ride piggyback without disturbing the analog control loop. HART requires a minimum total loop resistance of **$250\ \Omega$** so the FSK current develops a readable AC voltage.
- **Digital fieldbuses (Foundation Fieldbus H1, Profibus PA):** Replace point-to-point analog wiring with an all-digital multidrop bus carrying power and multiple process variables per transmitter (e.g., Coriolis mass flow, density, and temperature on one pair).
- **Intrinsic Safety (IS):** In explosive gas areas (Class I, Division 1 / Zone 0-1), **Zener or galvanic IS barriers** installed in the safe control room limit voltage and current entering the hazardous area so even a short circuit cannot create a spark hot enough to ignite the atmosphere.

> [!example] Example 5.1: 2-wire 4-20 mA HART loop compliance and scaling
> A 2-wire smart pressure transmitter calibrated for $0\text{ to }1600\text{ kPa}$ requires a minimum terminal voltage $V_{\min} = 12.0\text{ V}$ and is powered by a $V_s = 24.0\text{ V DC}$ supply. The series loop contains two-way field cable resistance $R_{\text{wire}} = 45\ \Omega$, a PLC input resistor $R_{\text{PLC}} = 250\ \Omega$, and a local panel indicator with $R_{\text{ind}} = 150\ \Omega$.
> 1. Verify whether the loop satisfies both the maximum compliance resistance limit and the $250\ \Omega$ HART minimum, and find the transmitter terminal voltage at $20.0\text{ mA}$.
> 2. What process pressure corresponds to a measured loop current of $13.6\text{ mA}$?
>
> **Solution:**
>
> **Step 1 (Compliance resistance and terminal voltage):**
> Maximum allowable loop resistance at $I_{\max} = 20.0\text{ mA} = 0.020\text{ A}$:
>
> $$R_{\max} = \frac{V_s - V_{\min}}{I_{\max}} = \frac{24.0\text{ V} - 12.0\text{ V}}{0.020\text{ A}} = 600.0\ \Omega$$
>
> Actual total series loop resistance:
>
> $$R_{\text{total}} = 45\ \Omega + 250\ \Omega + 150\ \Omega = 445.0\ \Omega$$
>
> Since $250\ \Omega \le 445.0\ \Omega \le 600.0\ \Omega$, both HART communication and $20\text{ mA}$ compliance are satisfied with a $155.0\ \Omega$ margin. The transmitter terminal voltage at $20.0\text{ mA}$ is:
>
> $$V_{\text{tx}} = V_s - I_{\max} R_{\text{total}} = 24.0\text{ V} - (0.020\text{ A})(445.0\ \Omega) = 24.0\text{ V} - 8.90\text{ V} = 15.10\text{ V} \ge 12.0\text{ V}$$
>
> **Step 2 (Linear pressure scaling at $I = 13.6\text{ mA}$):**
>
> $$P = \text{LRV} + \frac{I - 4.0\text{ mA}}{16.0\text{ mA}}(\text{URV} - \text{LRV}) = 0\text{ kPa} + \frac{13.6\text{ mA} - 4.0\text{ mA}}{16.0\text{ mA}}(1600\text{ kPa} - 0\text{ kPa}) = (0.600)(1600\text{ kPa}) = 960.0\text{ kPa}$$
>
> > [!success] Answer
> > 1. The loop is compliant (**$R_{\text{total}} = 445\ \Omega \le R_{\max} = 600\ \Omega$**, HART minimum met); terminal voltage stays at **$V_{\text{tx}} = 15.10\text{ V}$** at $20\text{ mA}$.
> > 2. A loop current of $13.6\text{ mA}$ represents **$960.0\text{ kPa}$** ($60\%$ of span).

---

## 6. Control valve anatomy, actuators, positioners, and fail-safe action

Every measurement and PID calculation in the control room is worthless until a **final control element** physically throttles energy or mass entering the process. While variable-frequency drives (VFDs) save pumping power on centrifugal pumps and fans, the **sliding-stem or rotary control valve** remains the dominant final control element across steam, water, fuel, and chemical loops *(Seborg et al. Ch. 9; Liptak Vol. 2)*.

### 6.1 Control valve body styles

Selecting the valve body matches flow geometry, shutoff tightness, and fluid cleanliness *(Liptak Vol. 2)*:
- **Globe valve (sliding stem):** Workhorse of precision throttling. The fluid makes an S-turn through a machined seat ring, giving smooth plug shaping (linear or equal-percentage), tight shutoff, and easy trim replacement, at the cost of higher body pressure drop and weight.
- **Segmented V-notch ball valve (rotary):** High flow capacity, high rangeability ($> 100:1$), and shearing action that cuts through fibrous slurries and paper stock.
- **Butterfly valve (rotary):** Compact, lightweight, low-cost wafer body for large-diameter cooling water and air ducts; normally throttled only between $15^\circ$ and $65^\circ$ opening because torque and gain become erratic near closed and fully open.
- **Diaphragm and pinch valves:** Isolate corrosive chemicals, sterile pharmaceuticals, or abrasive slurries from moving metal stems via a flexible elastomer membrane or sleeve.

### 6.2 Actuators, valve positioners, bench set, and fail-safe action

A **pneumatic spring-and-diaphragm actuator** dominates plant service because it is fast, explosion-proof, and provides built-in mechanical **fail-safe action** via its heavy steel return spring. High-thrust applications (high-pressure boiler feedwater or large butterfly valves) use **pneumatic piston actuators** (operating on $60\text{ to }100\text{ psig}$ plant air) or **electro-hydraulic / electric motor actuators**.

Without feedback on the valve stem itself, tight **stem packing friction** (needed to stop steam or toxic fluid from leaking around the stem) and fluctuating fluid forces pushing on the plug cause severe deadband and sticking (**stiction**). Mounting a **valve positioner** on the actuator yoke solves this by turning the valve into its own fast inner feedback loop:

> [!info] Role of a valve positioner
> A **valve positioner** mechanically or magnetically senses the actual valve stem position, compares it against the controller's command signal, and supplies up to full instrument-air pressure ($20\text{ to }60\text{ psig}$) to the diaphragm until the stem reaches the exact commanded travel. Positioners overcome packing friction and hysteresis, speed up large actuators, allow **split-range control**, and let smart digital positioners customize flow characteristics or run online diagnostics.

As introduced in [[Modeling, stability & PID controllers]], **fail-safe action** is always the first design decision:
- **Fail-Closed (FC) / Air-to-Open (ATO):** Air pressure lifts the stem against the spring to open the valve; losing air or power lets the spring slam the plug shut. Mandatory for **fuel gas/oil, heating steam, and hazardous reagent feeds**.
- **Fail-Open (FO) / Air-to-Close (ATC):** Air pressure pushes the plug shut against the spring; losing air or power lets the spring open the valve fully. Mandatory for **reactor cooling water, condenser bypass, and emergency pressure relief**.
- **Fail-Last (FL):** Electric actuators or double-acting pistons with lock-up valves freeze at their last stroke on utility loss.

![[ce-inst-06-globe-valve-actuator-positioner.webp|540]]
*Figure 6.1: Cross-sectional schematic of a pneumatic spring-and-diaphragm globe control valve in Fail-Closed / Air-to-Open (FC/ATO) configuration, showing the I/P smart positioner, mechanical stem-position feedback linkage, stem packing, contoured plug, and seat ring.*

### 6.3 Bench set and split-range control

The **bench set** is the spring-range air pressure (for example, $3\text{ to }15\text{ psig}$) required to stroke an unloaded valve from $0\%$ to $100\%$ travel on a workshop bench. In **split-range control**, a single controller output ($4\text{ to }20\text{ mA}$, or $3\text{ to }15\text{ psig}$) drives **two valves in sequence** through calibrated positioner spans (e.g., heating steam and cooling water on a batch reactor jacket) so both valves never fight each other by opening at the same time.

> [!example] Example 6.1: Split-range reactor temperature control valves
> A batch reactor jacket is regulated by a single temperature controller (TIC-201) sending $4\text{ to }20\text{ mA}$ (converted to $3\text{ to }15\text{ psig}$) to two split-range valve positioners:
> - **Cooling water valve (FO / ATC):** $100\%$ open at $4\text{ mA}$ ($3\text{ psig}$), closing linearly to $0\%$ open at $12\text{ mA}$ ($9\text{ psig}$).
> - **Heating steam valve (FC / ATO):** $0\%$ open at $12\text{ mA}$ ($9\text{ psig}$), opening linearly to $100\%$ open at $20\text{ mA}$ ($15\text{ psig}$).
>
> Determine both valve openings at controller outputs of $7.0\text{ mA}$, $12.0\text{ mA}$, and $16.0\text{ mA}$, and verify what happens if plant instrument air fails ($0\text{ psig}$).
>
> **Solution:**
>
> **Step 1 (Convert controller current to pneumatic signal):**
>
> $$P_{\text{air}} = 3.0\text{ psig} + 12.0\text{ psig}\left(\frac{I - 4.0\text{ mA}}{16.0\text{ mA}}\right)$$
>
> - At $I = 7.0\text{ mA}$: $P_{\text{air}} = 3.0 + 12.0(3.0/16.0) = 5.25\text{ psig}$.
>   - Cooling valve (FO, $3\text{ to }9\text{ psig}$): $\text{Open} = \frac{9.0 - 5.25}{9.0 - 3.0} \times 100\% = 62.5\%$.
>   - Steam valve (FC, $9\text{ to }15\text{ psig}$): $5.25\text{ psig} < 9.0\text{ psig} \implies 0\%$ (fully closed).
> - At $I = 12.0\text{ mA}$: $P_{\text{air}} = 9.00\text{ psig}$.
>   - Cooling valve $= 0\%$ closed; Steam valve $= 0\%$ closed (neutral dead-center crossover, zero wasted energy).
> - At $I = 16.0\text{ mA}$: $P_{\text{air}} = 3.0 + 12.0(12.0/16.0) = 12.00\text{ psig}$.
>   - Cooling valve $= 0\%$ closed; Steam valve (FC): $\text{Open} = \frac{12.0 - 9.0}{15.0 - 9.0} \times 100\% = 50.0\%$.
>
> **Step 2 (Air-failure check at $0\text{ psig}$):**
> Because the cooling valve is FO and the steam valve is FC, losing air pressure drives the cooling valve to **$100\%$ open** and the steam valve to **$0\%$ closed**, safely quenching the reactor.
>
> > [!success] Answer
> > - **$7.0\text{ mA}$ ($5.25\text{ psig}$):** Cooling **$62.5\%$ open**, Steam **$0\%$ closed**.
> > - **$12.0\text{ mA}$ ($9.00\text{ psig}$):** Cooling **$0\%$ closed**, Steam **$0\%$ closed**.
> > - **$16.0\text{ mA}$ ($12.00\text{ psig}$):** Cooling **$0\%$ closed**, Steam **$50.0\%$ open**.
> > - **Air failure ($0\text{ psig}$):** Cooling fails **$100\%$ open** and Steam fails **$0\%$ closed**.

---

## 7. Control valve flow characteristics, sizing ($C_v$, $K_v$), authority, and cavitation

Picking the wrong valve size or plug contour breaks a control loop just as surely as bad PID tuning. An **oversized** control valve spends its life throttled at $5\%\text{ to }15\%$ lift, where tiny stem movements cause huge flow swings and high-velocity jetting erodes the seat (**wire drawing**). An **undersized** valve starves the plant at peak load. Good control-valve engineering sizes the valve so normal operating flow sits between **$50\%$ and $80\%$** of stroke (and maximum flow below $90\%$) while verifying that the trim will neither cavitate nor choke *(Seborg et al. Ch. 9; ANSI/ISA-75.01.01)*.

### 7.1 Liquid sizing ($C_v$ and $K_v$) and valve authority ($N$)

For non-choked, turbulent, incompressible liquid flow through a valve, the standard ANSI/ISA-75.01.01 sizing relations (introduced in [[Modeling, stability & PID controllers]]) are:

> [!info] Liquid control valve flow coefficients ($C_v$ and $K_v$)
> **US Customary ($Q$ in $\text{gpm}$, $\Delta P = P_1 - P_2$ in $\text{psi}$, $SG$ relative to water at $60\ {}^\circ\text{F}$):**
>
> $$Q = C_v\sqrt{\frac{\Delta P}{SG}} \qquad \Longleftrightarrow \qquad C_v = Q\sqrt{\frac{SG}{\Delta P}}$$
>
> **SI Metric ($Q$ in $\text{m}^3/\text{h}$, $\Delta P$ in $\text{bar}$):**
>
> $$Q = K_v\sqrt{\frac{\Delta P}{SG}} \qquad \text{with} \qquad K_v = 0.865\,C_v \quad (C_v = 1.156\,K_v)$$

In a real piping loop driven by a pump, total available pressure drop $\Delta P_{\text{total}}$ splits between the control valve ($\Delta P_v$) and the pipe/heat-exchanger friction ($\Delta P_{\text{line}} \propto Q^2$). **Valve authority** $N$ measures the valve's share of total system pressure drop at design (full) flow:

$$N = \frac{\Delta P_{v,\text{full}}}{\Delta P_{v,\text{full}} + \Delta P_{\text{line,full}}} = \frac{\Delta P_{v,\text{full}}}{\Delta P_{\text{total}}}$$

### 7.2 Inherent vs. installed flow characteristics

When a valve is tested on a lab bench at constant $\Delta P$ ($N = 1.0$), its fractional capacity $f(x) = C_v(x)/C_{v,\max}$ versus fractional lift $x \in [0,1]$ defines its **inherent characteristic**:
- **Quick-opening:** $f(x) \approx \sqrt{x}$ (on-off isolation and relief only).
- **Linear:** $f(x) = x$ (constant gain when $N \approx 1$).
- **Equal-percentage:** $f(x) = R^{x - 1}$ (rangeability $R = 30\text{ to }50$; each equal increment of lift produces an equal percentage increase in flow).

Once installed in a real piping network with $N < 1$, pipe friction steals pressure drop as flow rises, distorting the **installed flow characteristic** upward according to:

> [!info] Installed valve flow characteristic
> $$\frac{Q(x)}{Q_{\max}} = f_{\text{inst}}(x) = \frac{1}{\sqrt{1 + N\left(\frac{1}{f(x)^2} - 1\right)}}$$
>
> When valve authority is typical ($N \approx 0.20\text{ to }0.40$), a **linear** inherent valve bows upward into a quick-opening curve with erratic gain near closed, whereas an **equal-percentage** inherent valve bows upward into a nearly **straight linear installed curve**. Loop gain therefore stays steady across the operating range *(Seborg et al. Ch. 9)*.

![[ce-inst-07-valve-characteristics-and-cavitation.webp|540]]
*Figure 7.1: (a) Inherent versus installed flow characteristics at valve authority $N = 0.25$, showing why an equal-percentage trim linearizes installed flow in real piping; (b) static pressure profile through a control valve comparing normal flow, cavitation ($P_{vc} < P_v < P_2$), and flashing ($P_{vc} < P_2 < P_v$).*

### 7.3 Cavitation, flashing, choked liquid flow, and gas sizing basics

As liquid accelerates through the narrow **vena contracta** inside a valve trim, static pressure plunges to $P_{vc}$ before partially recovering downstream to $P_2$. That pressure recovery is quantified by the manufacturer's dimensionless **liquid pressure recovery factor $F_L$** ($F_L \approx 0.85\text{ to }0.90$ for low-recovery globe valves; $F_L \approx 0.50\text{ to }0.65$ for high-recovery ball and butterfly valves) *(ANSI/ISA-75.01.01; Liptak Vol. 2)*:

- **Normal flow ($P_{vc} > P_v$):** Liquid never boils; standard $C_v$ equation holds.
- **Cavitation ($P_{vc} < P_v < P_2$):** Vapor bubbles form at the vena contracta and then **implode violently** as downstream pressure recovers above vapor pressure $P_v$, pitting metal trim with shock waves and producing a loud gravel-in-the-pipe roar.
- **Flashing ($P_{vc} < P_2 < P_v$):** Downstream pressure stays below $P_v$, so bubbles never collapse; instead, a high-velocity two-phase liquid-vapor jet scours the downstream body and piping.

Once vapor chokes the vena contracta, lowering $P_2$ further cannot increase mass flow. Under **ANSI/ISA-75.01.01**, the maximum effective (choked) pressure drop is:

> [!info] Choked liquid pressure drop and critical pressure ratio factor
> $$\Delta P_{\text{choked}} = F_L^2\,(P_1 - F_F\,P_v) \qquad \text{where} \qquad F_F = 0.96 - 0.28\sqrt{\frac{P_v}{P_c}}$$
>
> Here $P_1$, $P_v$ (liquid vapor pressure), and $P_c$ (thermodynamic critical pressure, $3206\text{ psia}$ or $22.06\text{ MPa}$ for water) must all be in **absolute pressure units**. Whenever $\Delta P_{\text{actual}} = P_1 - P_2 \ge \Delta P_{\text{choked}}$, flow is **choked**, and sizing must substitute $\Delta P_{\text{choked}}$ into $Q_{\max} = C_v\sqrt{\Delta P_{\text{choked}} / SG}$.

For **compressible gas and steam valves**, flow chokes when velocity reaches Mach 1 at the throat. The ANSI/ISA gas choking threshold uses the pressure-drop ratio $x = \Delta P / P_1$ compared against $F_k\,x_T$ (where $F_k = k / 1.40$ is the specific-heat ratio factor and $x_T$ is the valve's critical pressure-drop ratio factor). To fight severe cavitation or aerodynamic noise ($> 85\text{ dBA}$), engineers specify **multi-stage anti-cavitation / drilled-hole cage trims** (splitting the pressure drop across several small stages so $P_{vc}$ stays above $P_v$), hardened Stellite/tungsten-carbide seats, or higher-$F_L$ globe bodies.

> [!example] Example 7.1: Liquid valve $C_v$, $K_v$, authority, and installed flow
> A chilled-water coil requires $Q = 180\text{ gpm}$ of water ($SG = 1.00$) at full load. The pump provides a total available differential pressure $\Delta P_{\text{total}} = 40.0\text{ psi}$ across the branch, of which $\Delta P_{\text{line}} = 28.0\text{ psi}$ is lost in the coil and piping at full load.
> 1. Calculate the pressure drop available across the control valve, the valve authority $N$, and the required $C_v$ and $K_v$.
> 2. If an equal-percentage valve ($R = 50$) is installed, find its inherent and installed fractional flow at $50\%$ stem lift ($x = 0.50$), and compare against a linear valve at the same lift.
>
> **Solution:**
>
> **Step 1 (Valve drop, authority, $C_v$, and $K_v$):**
>
> $$\Delta P_v = \Delta P_{\text{total}} - \Delta P_{\text{line}} = 40.0\text{ psi} - 28.0\text{ psi} = 12.0\text{ psi}$$
>
> $$N = \frac{\Delta P_v}{\Delta P_{\text{total}}} = \frac{12.0\text{ psi}}{40.0\text{ psi}} = 0.30$$
>
> (Good design: $N = 0.30$ sits cleanly in the recommended $0.25\text{ to }0.50$ window.)
>
> $$C_v = Q\sqrt{\frac{SG}{\Delta P_v}} = (180\text{ gpm})\sqrt{\frac{1.00}{12.0\text{ psi}}} = 51.96$$
>
> $$K_v = 0.865\,C_v = 0.865(51.96) = 44.95$$
>
> **Step 2 (Installed characteristic at $x = 0.50$ with $N = 0.30$):**
> For the equal-percentage trim ($R = 50$):
>
> $$f_{\text{inh}}(0.50) = 50^{0.50 - 1} = 50^{-0.50} = 0.1414$$
>
> $$f_{\text{inst}}(0.50) = \frac{1}{\sqrt{1 + 0.30\left(\frac{1}{0.1414^2} - 1\right)}} = \frac{1}{\sqrt{1 + 0.30(49.0)}} = \frac{1}{\sqrt{15.70}} = 0.252 \text{ (}25.2\%\text{)}$$
>
> For a linear trim ($f_{\text{inh}}(0.50) = 0.500$):
>
> $$f_{\text{inst,lin}}(0.50) = \frac{1}{\sqrt{1 + 0.30\left(\frac{1}{0.500^2} - 1\right)}} = \frac{1}{\sqrt{1 + 0.30(3.0)}} = 0.725 \text{ (}72.5\%\text{)}$$
>
> Notice how the linear valve already delivers $72.5\%$ of full flow at half-stroke. That leaves poor resolution in the upper half of its travel.
>
> > [!success] Answer
> > 1. $\Delta P_v = \mathbf{12.0\text{ psi}}$, valve authority $N = \mathbf{0.30}$, required **$C_v = 52.0$** (**$K_v = 45.0$**).
> > 2. At $50\%$ lift, the equal-percentage valve rises from $14.1\%$ inherent to **$25.2\%$ installed** flow (well-behaved), whereas a linear valve bows up to **$72.5\%$ installed** flow.

> [!example] Example 7.2: Boiler-feedwater cavitation and choked-flow check
> A hot boiler-feedwater control valve ($C_v = 45.0$, $F_L = 0.72$) throttles water ($SG = 0.92$, vapor pressure $P_v = 67.0\text{ psia}$, critical pressure $P_c = 3206\text{ psia}$) from $P_1 = 220.0\text{ psia}$ to $P_2 = 90.0\text{ psia}$.
> 1. Determine whether the valve is experiencing choked flow, and identify whether the regime is cavitation or flashing.
> 2. Calculate the actual maximum flow rate passing through the valve (in gpm), and compare it with the uncorrected $C_v$ calculation.
>
> **Solution:**
>
> **Step 1 (Critical pressure ratio factor and choked pressure drop):**
>
> $$F_F = 0.96 - 0.28\sqrt{\frac{P_v}{P_c}} = 0.96 - 0.28\sqrt{\frac{67.0\text{ psia}}{3206\text{ psia}}} = 0.96 - 0.0405 = 0.9195$$
>
> $$\Delta P_{\text{choked}} = F_L^2(P_1 - F_F P_v) = (0.72)^2\big[220.0\text{ psia} - (0.9195)(67.0\text{ psia})\big] = (0.5184)(158.39\text{ psia}) = 82.11\text{ psi}$$
>
> Compare with actual pressure drop $\Delta P_{\text{actual}} = 220.0\text{ psia} - 90.0\text{ psia} = 130.0\text{ psi}$.
> Since $\Delta P_{\text{actual}} = 130.0\text{ psi} > \Delta P_{\text{choked}} = 82.11\text{ psi}$, **the flow is choked**. Because downstream pressure $P_2 = 90.0\text{ psia}$ recovers above vapor pressure $P_v = 67.0\text{ psia}$, the vapor bubbles collapse inside the valve: this is severe **cavitation** (not flashing).
>
> **Step 2 (Actual choked flow vs. uncorrected calculation):**
> Using $\Delta P_{\text{choked}} = 82.11\text{ psi}$:
>
> $$Q_{\max} = C_v\sqrt{\frac{\Delta P_{\text{choked}}}{SG}} = 45.0\sqrt{\frac{82.11\text{ psi}}{0.92}} = 425.1\text{ gpm}$$
>
> Ignoring choking and plugging in $\Delta P_{\text{actual}} = 130.0\text{ psi}$ would falsely predict $Q = 45.0\sqrt{130.0/0.92} = 534.9\text{ gpm}$ (overestimating capacity by $26\%$).
>
> > [!success] Answer
> > 1. **Choked flow** ($\Delta P_{\text{actual}} = 130.0\text{ psi} > \Delta P_{\text{choked}} = 82.1\text{ psi}$) in the **cavitation** regime ($P_2 = 90\text{ psia} > P_v = 67\text{ psia}$).
> > 2. Actual choked flow is **$425.1\text{ gpm}$** (vs. $534.9\text{ gpm}$ if choking were ignored); specify a higher-$F_L$ multi-stage anti-cavitation trim.

---

## 8. Self-checks

> [!question]- Self-check 1: First-order sensor time constant
> A bare temperature sensor with negligible dead time and a time constant $\tau = 5.0\text{ s}$ is plunged from $20.0\ {}^\circ\text{C}$ water into a $120.0\ {}^\circ\text{C}$ oil bath at $t = 0$. What temperature does it indicate at $t = 5.0\text{ s}$ and at $t = 15.0\text{ s}$?
>
> > [!success]- Answer
> > At $t = 5.0\text{ s} = 1\tau$ ($63.2\%$ of the $100\ {}^\circ\text{C}$ step): $T(5\text{ s}) = 20 + 100(1 - e^{-1}) = \mathbf{83.2\ {}^\circ\text{C}}$.
> > At $t = 15.0\text{ s} = 3\tau$ ($95.0\%$ of the step): $T(15\text{ s}) = 20 + 100(1 - e^{-3}) = \mathbf{115.0\ {}^\circ\text{C}}$.

> [!question]- Self-check 2: Pt100 resistance calculation
> Calculate the nominal resistance of a standard IEC 60751 Pt100 RTD ($R_0 = 100.0\ \Omega$, $\alpha = 0.00385\ /{}^\circ\text{C}$) at $T = 200.0\ {}^\circ\text{C}$.
>
> > [!success]- Answer
> > $R(200\ {}^\circ\text{C}) = 100.0\ \Omega\,[1 + (0.00385\ /{}^\circ\text{C})(200.0\ {}^\circ\text{C})] = 100.0(1.770) = \mathbf{177.0\ \Omega}$.

> [!question]- Self-check 3: Dry-leg zero elevation on an open tank
> An open storage tank holds fuel oil ($SG = 0.90$) over a $2.50\text{ m}$ level span. The DP level transmitter is mounted $0.80\text{ m}$ below the bottom tank tap. Find the calibrated LRV and URV in $\text{kPa}$.
>
> > [!success]- Answer
> > At $h = 0$: $\text{LRV} = (1000)(9.81)(0.90)(0.80)/1000 = \mathbf{7.06\text{ kPa}}$ (zero elevation).
> > At $h = 2.50\text{ m}$: $\text{URV} = (1000)(9.81)(0.90)(2.50 + 0.80)/1000 = \mathbf{29.14\text{ kPa}}$.

> [!question]- Self-check 4: DP flowmeter square-root reading
> An orifice-plate DP flowmeter reads exactly $50\%$ of its full-scale differential pressure ($\Delta P / \Delta P_{\max} = 0.50$). What percentage of maximum volumetric flow is passing through the pipe?
>
> > [!success]- Answer
> > $Q / Q_{\max} = \sqrt{0.50} = 0.7071 = \mathbf{70.7\%}$ of maximum flow (not $50\%$!).

> [!question]- Self-check 5: 4-20 mA linear scaling with negative LRV
> A temperature transmitter is ranged from $-50.0\ {}^\circ\text{C}$ to $+150.0\ {}^\circ\text{C}$. What temperature corresponds to a $10.0\text{ mA}$ loop current?
>
> > [!success]- Answer
> > Span $= 150.0 - (-50.0) = 200.0\ {}^\circ\text{C}$. Fraction $= (10.0 - 4.0)/16.0 = 0.375$.
> > $T = -50.0\ {}^\circ\text{C} + 0.375(200.0\ {}^\circ\text{C}) = \mathbf{+25.0\ {}^\circ\text{C}}$.

> [!question]- Self-check 6: Control valve $C_v$ and $K_v$
> Size a liquid control valve ($C_v$ and $K_v$) to pass $90.0\text{ gpm}$ of water ($SG = 1.00$) with a $9.0\text{ psi}$ pressure drop across the valve.
>
> > [!success]- Answer
> > $C_v = 90.0\sqrt{1.00 / 9.0} = \mathbf{30.0}$; $K_v = 0.865(30.0) = \mathbf{25.95}$.

> [!question]- Self-check 7: Cavitation vs. flashing diagnosis
> Inside a throttling water valve, static pressure at the vena contracta drops below $P_v$, and the downstream outlet pressure $P_2$ also remains below $P_v$. Is the valve cavitating or flashing?
>
> > [!success]- Answer
> > **Flashing.** Because $P_2 < P_v$, the vapor bubbles never collapse back into liquid; they persist downstream as a high-velocity two-phase mixture.

---

## Board-Exam Solving Guide (Under 3 Minutes)

1. **Decode the instrument tag or signal first:** On ISA-5.1 questions, read the first letter for the measured variable (`T`, `P`, `F`, `L`, `A`) and the last letters for function (`E` element, `T` transmitter, `I` indicator, `C` controller, `Y` relay/I-P, `V` valve). On $4\text{ to }20\text{ mA}$ or $3\text{ to }15\text{ psig}$ problems, compute the normalized fraction $f = (I - 4)/16 = (P_{\text{air}} - 3)/12$ first, then apply $\text{PV} = \text{LRV} + f(\text{URV} - \text{LRV})$.
2. **Check the square root on DP flow:** If the problem gives differential pressure across an orifice, Venturi, or nozzle, immediately take $\sqrt{\Delta P / \Delta P_{\max}}$ to get flow fraction $Q / Q_{\max}$, and check whether the transmitter output is linear in $\Delta P$ or square-root extracted.
3. **Write $P_{\text{HP}} - P_{\text{LP}}$ explicitly for DP level:** Never guess the sign of zero elevation or zero suppression. Write $\Delta P = \rho_w g(SG_p h + \text{HP leg} - \text{LP wet leg})$, evaluate at $h = 0$ (LRV) and $h = H$ (URV), and let the algebra settle the sign.
4. **Apply safety-first fail-safe logic on valves:** Ask "if air and power die right now, what keeps the plant from exploding or overheating?" Fuel and steam -> **Fail-Closed (FC / ATO)**; cooling water and emergency vents -> **Fail-Open (FO / ATC)**.
5. **Run the choked-flow guard on liquid $C_v$ sizing:** Before trusting $Q = C_v\sqrt{\Delta P / SG}$ on hot water or high-$\Delta P$ liquid service, check $\Delta P_{\text{choked}} = F_L^2(P_1 - F_F P_v)$ in **absolute pressure**. If $\Delta P_{\text{actual}} \ge \Delta P_{\text{choked}}$, cap $\Delta P$ at $\Delta P_{\text{choked}}$ and flag cavitation ($P_2 > P_v$) or flashing ($P_2 < P_v$).

---

## Appendix A. Formula sheet

| Quantity / Relation | Formula | Key Units / Notes |
|---|---|---|
| Span & linear $4\text{ to }20\text{ mA}$ scaling | $X = \text{LRV} + \dfrac{I - 4}{16}(\text{URV} - \text{LRV})$ | $I$ in $\text{mA}$; live zero at $4\text{ mA}$ |
| Pneumatic $3\text{ to }15\text{ psig}$ scaling | $X = \text{LRV} + \dfrac{P_{\text{air}} - 3}{12}(\text{URV} - \text{LRV})$ | $P_{\text{air}}$ in $\text{psig}$ ($20\text{ to }100\text{ kPa}$) |
| Loop RSS uncertainty | $e_{\text{RSS}} = \sqrt{e_1^2 + e_2^2 + \dots + e_n^2}$ | Independent errors in same units |
| First-order sensor step response | $T(t) = T_0 + (T_f - T_0)\left(1 - e^{-(t - \theta)/\tau}\right)$ | $t \ge \theta$; $63.2\%$ at $1\tau$, $95\%$ at $3\tau$ |
| Thermocouple CJC | $E(T_h, 0^\circ\text{C}) = E_{\text{meas}}(T_h, T_{\text{ref}}) + E(T_{\text{ref}}, 0^\circ\text{C})$ | EMF in $\text{mV}$ |
| Linear Pt100 RTD | $R(T) = R_0\,[1 + \alpha(T - T_0)]$ | $R_0 = 100\ \Omega$, $\alpha = 0.00385\ /{}^\circ\text{C}$ |
| Dry-leg / wet-leg DP level | $\Delta P = \rho_w g\,(SG_p h + SG_p d - SG_w H_{\text{wet}})$ | $\text{Pa}$ ($\div 1000$ for $\text{kPa}$) |
| DP flow square-root law | $\dfrac{Q}{Q_{\max}} = \sqrt{\dfrac{\Delta P}{\Delta P_{\max}}}$ | Low sensitivity below $25\%$ flow ($6.25\%\ \Delta P$) |
| 2-wire loop compliance limit | $R_{\max} = \dfrac{V_s - V_{\min}}{0.020\text{ A}}$ | $\Omega$; HART requires $R_{\text{total}} \ge 250\ \Omega$ |
| Liquid control valve $C_v$ & $K_v$ | $C_v = Q\sqrt{\dfrac{SG}{\Delta P}}, \quad K_v = 0.865\,C_v$ | $C_v$: $\text{gpm}, \text{psi}$; $K_v$: $\text{m}^3/\text{h}, \text{bar}$ |
| Valve authority $N$ | $N = \dfrac{\Delta P_{v,\text{full}}}{\Delta P_{v,\text{full}} + \Delta P_{\text{line,full}}}$ | Target $0.25 \le N \le 0.50$ |
| Installed valve characteristic | $f_{\text{inst}}(x) = \dfrac{1}{\sqrt{1 + N\left(f(x)^{-2} - 1\right)}}$ | Equal-%: $f(x) = R^{x-1}$; Linear: $f(x) = x$ |
| Choked liquid pressure drop | $\Delta P_{\text{choked}} = F_L^2(P_1 - F_F P_v), \quad F_F = 0.96 - 0.28\sqrt{P_v / P_c}$ | All pressures in **absolute** units |

---

## Appendix B. Board traps

1. **Forgetting Cold-Junction Compensation (CJC):** Dividing a raw thermocouple millivolt reading directly by sensitivity assumes the terminal block is sitting in an ice bath at $0\ {}^\circ\text{C}$, under-reporting temperature by roughly the ambient room temperature ($25\text{ to }35\ {}^\circ\text{C}$).
2. **Double square-root extraction (or none at all):** Applying a square-root extractor in *both* the smart DP flow transmitter and the PLC input block takes the fourth root of $\Delta P$; forgetting it in both leaves the controller seeing $25\%$ signal at $50\%$ flow.
3. **Confusing gauge pressure with absolute pressure in choked-flow sizing:** Plugging psig into $P_1 - F_F P_v$ or $P_v / P_c$ corrupts both $F_F$ and $\Delta P_{\text{choked}}$. Always convert to psia or kPa(abs) first.
4. **Assuming an electromagnetic flowmeter works on oil or steam:** Magmeters rely on Faraday's law in a conductive liquid ($\ge 5\ \mu\text{S/cm}$). They produce zero signal on non-conductive hydrocarbons, distilled condensate, compressed air, or steam.
5. **Reversing fail-safe valve action on heating vs. cooling:** Steam and fuel valves must be **Fail-Closed (ATO)** so an air/power failure stops heat input; cooling-water valves on exothermic reactors must be **Fail-Open (ATC)** so an outage floods the jacket with cooling.
6. **Using 2-wire Pt100 over long plant cable runs:** A $100\text{ m}$ copper run adds enough lead resistance to shift a Pt100 by several degrees Celsius; always specify 3-wire (standard industrial) or 4-wire (precision) RTD wiring.
7. **Forgetting the $250\ \Omega$ HART minimum or exceeding $R_{\max}$:** A $24\text{ V}$ loop with $V_{\min} = 12\text{ V}$ saturates above $600\ \Omega$ at $20\text{ mA}$ (clipping the top of the range), while dropping below $250\ \Omega$ prevents a HART handheld communicator from reading the transmitter.

---

## Appendix C. Source index and figure specifications

### Source index

- **Seborg, Edgar, Mellichamp & Doyle**, *Process Dynamics and Control* (4th ed., Wiley): Ch. 5 (first-order lag and dead time), Ch. 8-9 (industrial sensors, transmitters, 4-20 mA loops, control valves, $C_v$, inherent vs. installed characteristics, fail-safe action).
- **Bela G. Liptak (ed.)**, *Instrument Engineers' Handbook*, Vol. 1 (*Process Measurement and Analysis*) & Vol. 2 (*Process Control and Optimization*) (4th ed., CRC Press): industrial temperature, pressure, hydrostatic DP level, modern flowmeters, valve bodies, positioners, cavitation and flashing.
- **Curtis D. Johnson**, *Process Control Instrumentation Technology* (8th ed., Pearson): Ch. 1 (static metrics, RSS uncertainty, 4-20 mA / 3-15 psig loops), Ch. 4 (thermocouples, CJC, RTD bridges), Ch. 5 (pressure, level, flow), Ch. 8 (pneumatic actuators and control valves).
- **ANSI/ISA-5.1** (*Instrumentation Symbols and Identification*) & **ANSI/ISA-75.01.01 / IEC 60534-2-1** (*Flow Equations for Sizing Control Valves*): P&ID tagging, liquid $C_v$/$K_v$, $F_L$, $F_F$, and choked-flow equations.
- **B.L. Theraja & A.K. Theraja**, *A Textbook of Electrical Technology*, Vol. IV (23rd ed.): Ch. 73 (pp. 2696-2697), industrial transducer stages and plant instrumentation bridge.
- **Related vault packs:** [[Electronics & instrumentation devices]] (Sec. 8), [[Fluid Kinematics, Bernoulli, Energy and Momentum]], [[Open Channel Flow and Flow Measurement]], [[Control systems]] (Sec. 1), [[Modeling, stability & PID controllers]] (Sec. 7), [[Sensors, encoders & signal conditioning]].

### Figure specifications

| Figure | File | Visual content |
|---|---|---|
| Figure 1.1 | `ce-inst-01-isa-loop-and-lag.webp` | Two-panel diagram: (a) ISA-5.1 P&ID temperature loop 101; (b) first-order sensor step response with dead time $\theta = 2\text{ s}$ and $\tau = 8\text{ s}$. |
| Figure 2.1 | `ce-inst-02-temp-sensors-and-rtd-bridge.webp` | Two-panel diagram: (a) Seebeck EMF curves for Types E, J, K, T, and S; (b) 3-wire Pt100 Wheatstone bridge lead-resistance cancellation. |
| Figure 3.1 | `ce-inst-03-dp-level-wet-vs-dry-leg.webp` | Two-panel schematic: (a) dry-leg DP level with zero elevation; (b) wet-leg boiler drum DP level with condensing pot and zero suppression. |
| Figure 4.1 | `ce-inst-04-dp-flow-sqrt-and-pressure-recovery.webp` | Two-panel plot: (a) DP flow square-root curve and low-sensitivity zone; (b) axial static pressure recovery for orifice plate vs. Venturi tube. |
| Figure 5.1 | `ce-inst-05-4-20ma-loop-compliance.webp` | Two-panel diagram: (a) 2-wire 4-20 mA DC loop with $250\ \Omega$ PLC/HART load; (b) loop compliance resistance envelope $R_{\max}(V_s)$. |
| Figure 6.1 | `ce-inst-06-globe-valve-actuator-positioner.webp` | Cross-sectional schematic of pneumatic spring-and-diaphragm globe control valve (FC/ATO) with I/P smart positioner and stem feedback. |
| Figure 7.1 | `ce-inst-07-valve-characteristics-and-cavitation.webp` | Two-panel plot: (a) inherent vs. installed valve characteristics at $N = 0.25$; (b) valve pressure profile for normal, cavitation, and flashing flow. |
