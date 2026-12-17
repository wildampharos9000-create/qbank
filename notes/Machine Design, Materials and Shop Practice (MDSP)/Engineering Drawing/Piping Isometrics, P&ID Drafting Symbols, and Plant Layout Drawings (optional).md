---
type: reading-pack
area: "Machine Design, Materials and Shop Practice"
subject: Engineering Drawing
topic: "Piping Isometrics, P&ID Drafting Symbols, and Plant Layout Drawings (optional)"
subtopic:
  - Process Flow Diagrams vs. P&IDs
  - ANSI/ISA-5.1 Instrumentation and Valve Symbols
  - Piping Orthographic and Isometric Conventions
  - Rolling Offsets and Spool Fabrication Math
  - Pipe Schedules, Flanges, and Fitting Take-Outs
  - Plant Layout, Plot Plans, and Pipe Rack Clearances
concepts:
  - BFD, PFD (ISO 10628-1), and P&ID document hierarchy
  - P&ID line number tagging (NPS, service, sequence, spec class, insulation, tracing)
  - ANSI/ISA-5.1 instrument bubbles, tag letters, and signal line conventions
  - P&ID valve body and actuator fail-safe symbols (FO, FC, FL)
  - piping isometric axes, north arrow, elevation EL vs BOP/TOP, shop vs field welds
  - concentric vs eccentric reducers (FOT and FOB) and spectacle blinds
  - 3D double rolling offset travel length, bend angles, and cut-length take-outs
  - ASME B36.10M nominal pipe size (NPS/DN), fixed OD rule, and schedule wall thickness
  - ASME B16.5 flange classes/facings and ASME B16.9 1.5D long-radius elbow take-out
  - unit plot plans, ISBL/OSBL battery limits, pipe rack bay sizing, and support symbols
sources:
  - "Giesecke et al., Technical Drawing with Engineering Graphics, 15th ed., Ch. 16 (Piping Drawings)"
  - "French, Vierck & Foster, Engineering Drawing and Graphic Technology, 14th ed., Ch. 17"
  - "ANSI/ISA-5.1-2009 (R2022) (Instrumentation Symbols and Identification)"
  - "ISO 10628-1 & ISO 10628-2 (Diagrams for the Chemical and Petrochemical Industry)"
  - "ASME Y32.2.3 & ISO 6412-1 / ISO 6412-2 (Graphical Symbols and Isometric Representation of Pipelines)"
  - "ASME B31.3, B36.10M, B16.5, and B16.9 (Process Piping, Pipe Dimensions, Flanges, and Butt-Weld Fittings)"
  - "Moran, Process Plant Layout and Piping Design (Plant Layout and Pipe Rack Clearances)"
status: unread
board-subject: MD
tags:
  - engineering-drawing
  - reading-pack
  - piping-isometrics
  - pid-symbols
  - plant-layout
  - optional
needs:
  - "[[Dimensioning Conventions, Welding-Fastener Symbols, and Assembly Working Drawings]]"
---

# Piping Isometrics, P&ID Drafting Symbols, and Plant Layout Drawings (optional)

> [!abstract] Overview
> - **Section 1 (PFDs vs. P&IDs):** distinguishes Block Flow Diagrams, Process Flow Diagrams (ISO 10628-1), and Piping and Instrumentation Diagrams, and decodes full P&ID line numbers.
> - **Section 2 (ANSI/ISA-5.1 instrumentation and valve symbols):** covers instrument mounting bubbles, first-letter and modifier codes, signal lines, valve body symbols, and fail-safe actuator designations.
> - **Section 3 (Piping orthographic vs. isometric drawings):** contrasts single-line and double-line orthographic plans with non-scaled piping isometrics (ASME Y32.2.3 / ISO 6412), elevation tags, weld markers, and eccentric reducer orientations.
> - **Section 4 (Rolling offsets and spool fabrication math):** derives 3D double rolling offset travel lengths, plan and elevation bend angles, and pipe cut lengths after subtracting elbow take-outs and root gaps.
> - **Section 5 (Pipe schedules, flanges, and fitting take-outs):** explains Nominal Pipe Size (NPS/DN), why OD stays fixed across schedules (ASME B36.10M), hoop-pressure wall checks, ASME B16.5 flange classes, and B16.9 elbow take-out dimensions.
> - **Section 6 (Plant layout and plot plans):** maps ISBL/OSBL battery limits, multi-tier pipe rack bay sizing, exchanger tube-pull and pump clearances, thermal expansion loops, and pipe support symbols.

**Sources.** Giesecke et al., *Technical Drawing with Engineering Graphics* (15th ed., Ch. 16); French, Vierck & Foster, *Engineering Drawing and Graphic Technology* (14th ed., Ch. 17); ANSI/ISA-5.1-2009 (R2022); ISO 10628-1 and ISO 10628-2; ASME Y32.2.3; ISO 6412-1 and ISO 6412-2; ASME B31.3, B36.10M, B16.5, and B16.9; Moran, *Process Plant Layout and Piping Design*.

**How to read this pack.** Sections 1, 2, and 3 focus on symbol decoding and drawing conventions tested across industrial plant and piping blueprints. Sections 4, 5, and 6 pair layout standards with short geometric and sizing calculations (rolling offsets, spool cut lengths, wall-thickness pressure checks, and pipe rack bay widths).

**Assumed background.** This optional extension builds on the working drawing, welding symbol, and assembly BOM conventions in [[Dimensioning Conventions, Welding-Fastener Symbols, and Assembly Working Drawings]], along with the isometric projection principles in [[Projections, sections & working drawings]] and general drafting standards in [[Engineering drawing & standards]].

---

## 1. Process Flow Diagrams vs. P&IDs

A chemical plant, refinery, or steam power station relies on thousands of interconnected pipes, pumps, heat exchangers, and control valves. An engineer cannot draw all of those parts on a single sheet without burying the process logic under mechanical detail. Process engineering splits plant documentation into three progressive levels: a **Block Flow Diagram (BFD)** for overall mass balance, a **Process Flow Diagram (PFD)** for thermodynamic conditions and major equipment sizing, and a **Piping and Instrumentation Diagram (P&ID)** for every pipe, valve, fitting, and control loop built in the field. *(ISO 10628-1; Moran, Ch. 2)*

### 1.1 BFD, PFD, and P&ID scope

Each diagram serves a distinct engineering discipline and project phase:

| Feature | Block Flow Diagram (BFD) | Process Flow Diagram (PFD) | Piping & Instrumentation Diagram (P&ID) |
|---|---|---|---|
| **Governing standard** | Company / ISO 10628-1 | ISO 10628-1 | ANSI/ISA-5.1, ISO 10628-2 |
| **Equipment shown** | Unit blocks (rectangles) | Major vessels, pumps, exchangers, columns | All major + minor equipment, spare pumps, drains |
| **Piping & valves** | Main stream arrows only | Primary process lines, major control valves | Every line, isolation valve, check valve, PSV, vent/drain |
| **Instrumentation** | None | Major process control loops only | Every sensor, transmitter, controller, switch, interlock |
| **Operating data** | Overall unit mass flow | Stream numbers tied to heat & material balance table | Line numbers, pipe spec classes, insulation, setpoints |
| **Spatial scale** | Not to scale | Not to scale (left-to-right flow) | Not to scale (functional connectivity only) |

> [!info] Process Flow Diagram (PFD) vs. P&ID
> A **PFD** documents the chemical or thermodynamic process: major equipment, primary process streams, operating temperatures and pressures, and a numbered stream summary table. A **P&ID** documents the mechanical and control hardware required to build and operate that process safely, including every pipe size, piping material class, manual block valve, relief device, and instrument loop.
>
> Neither drawing is drawn to physical scale or shows true geographic elevations. Physical coordinates and lengths belong to plot plans, piping orthographic plans, and piping isometrics.
>
> *(ISO 10628-1; ANSI/ISA-5.1)*

### 1.2 Equipment tags and P&ID line numbering

Every piece of equipment and every pipe run on a P&ID carries a unique identifier that links the schematic to the Equipment List, Line List, and Piping Isometrics.

- **Equipment prefixes:** `P-101A/B` denotes centrifugal or positive-displacement pumps (`A` running, `B` standby), `V-101` denotes pressure vessels or drums, `E-101` denotes heat exchangers, `C-101` or `K-101` denotes compressors, and `T-101` denotes distillation or absorption towers.
- **Line number string:** a typical process line tag reads `6"-P-1001-B1A-H-ST` (or `DN150-P-1001-B1A-H-ST` in metric projects):
  1. `6"`: Nominal Pipe Size (`NPS 6`, equivalent to `DN 150`).
  2. `P`: **Service code** (`P` = Process, `CW` = Cooling Water, `IA` = Instrument Air, `LPS` = Low-Pressure Steam, `CD` = Condensate).
  3. `1001`: **Sequence number** (often `10xx` for Unit 100).
  4. `B1A`: **Piping material specification class** (fixes pipe schedule, carbon vs. stainless steel, flange rating `150` or `300`, and corrosion allowance).
  5. `H`: **Insulation code** (`H` = Hot/Heat conservation, `PP` = Personnel protection, `C` = Cold, `N` = None).
  6. `ST`: **Tracing code** (`ST` = Steam traced, `ET` = Electric traced). *(ISO 10628-2; Moran, Ch. 3)*

![[ed-piping-01-pfd-vs-pid-hierarchy.webp|480]]
*Document progression from BFD to PFD (ISO 10628-1) and P&ID (ISA-5.1), alongside the six-field breakdown of a standard P&ID line number.*

> [!tip] Quick fact
> **P&ID scale rule:** Never scale pipe lengths or clearances off a PFD or P&ID. Both drawings show logical connectivity only; physical lengths and elevations come strictly from plot plans, piping General Arrangement (GA) drawings, and piping isometrics.

> [!example] Worked Example 1. Decoding a P&ID Line Tag and Verifying Branch Continuity
> **Problem.** On a plant P&ID, pump `P-101A` discharges `12.5 kg/s` of process water at $25\ ^\circ\text{C}$ ($\rho = 997\ \text{kg/m}^3$) into header `4"-P-1004-A1A-N`. Downstream, a bypass branch carries `2.5 kg/s` around heat exchanger `E-101`, while the main stream enters `E-101`. The `4"` Schedule 40 carbon steel header has an inside diameter of $102.26\text{ mm}$. (a) Decode each field of `4"-P-1004-A1A-N`. (b) Compute the mass flow entering `E-101` and the mean fluid velocity in the discharge header. *(Standard P&ID and continuity check based on ISO 10628-2 and ASME B36.10M)*
>
> **Basis.** Steady-state mass conservation $\dot{m}_{\text{total}} = \dot{m}_{\text{exchanger}} + \dot{m}_{\text{bypass}}$; pipe cross-sectional area $A = \pi D_i^2 / 4$; mean velocity $v = \dot{m}/(\rho A)$.
>
> **Step 1. Decode the line number `4"-P-1004-A1A-N`**
> - `4"`: Nominal Pipe Size `NPS 4` (`DN 100`).
> - `P`: Process fluid service.
> - `1004`: Line sequence number 1004.
> - `A1A`: Piping material class (typically Class 150 carbon steel under project spec).
> - `N`: Uninsulated (`No insulation`).
>
> **Step 2. Mass flow into heat exchanger `E-101`**
> $$\dot{m}_{\text{exchanger}} = 12.5\ \text{kg/s} - 2.5\ \text{kg/s} = 10.0\ \text{kg/s}$$
>
> **Step 3. Header internal cross-sectional area and velocity**
> $$A = \frac{\pi (0.10226\ \text{m})^2}{4} = 8.213 \times 10^{-3}\ \text{m}^2$$
> $$v = \frac{12.5\ \text{kg/s}}{(997\ \text{kg/m}^3)(8.213 \times 10^{-3}\ \text{m}^2)} = 1.527\ \text{m/s}$$
>
> > [!success] Answer
> > **(a)** `4"` = NPS 4, `P` = Process, `1004` = sequence number, `A1A` = piping spec class, `N` = no insulation. **(b)** Flow into `E-101` is $10.0\ \text{kg/s}$; header velocity is $1.53\ \text{m/s}$ (within normal $1\text{ m/s}$ to $3\text{ m/s}$ liquid pump-discharge practice).

---

## 2. ANSI/ISA-5.1 Instrumentation, Signal Lines, and Valve Symbols

Walk along any process header in a plant and you will find pressure gauges threaded into pipe bosses, orifice plates bolted between flanges, and diaphragm-actuated control valves regulating flow. A P&ID translates those physical devices into circular instrument bubbles, interconnecting signal lines, and standardized bowtie valve symbols under **ANSI/ISA-5.1**. *(ANSI/ISA-5.1-2009 R2022)*

### 2.1 Instrument bubbles and location rules

The border and horizontal centerline of an ISA-5.1 bubble tell a technician physically where to walk to find the device:

1. **Field-mounted instrument:** plain circle with **no horizontal line** inside. The device sits physically on the pipe or vessel in the plant (for example, `PI-204` local pressure gauge).
2. **Primary control-room / front-of-panel instrument:** circle with **one solid horizontal line** across the middle. Accessible to the operator in the main control room.
3. **Auxiliary / back-of-panel location:** circle with **one dashed horizontal line** across the middle. Mounted inside a cabinet or behind the main panel, out of the operator's normal view.
4. **Shared display / Distributed Control System (DCS):** circle inscribed inside a **square**, with a solid horizontal line if operator-accessible.
5. **Programmable Logic Controller (PLC) / safety logic:** **diamond** inside a square (used for interlocks and Emergency Shutdown Systems). *(ANSI/ISA-5.1)*

### 2.2 Tag lettering (`[First Letter][Modifiers]-[Loop Number]`)

Every ISA-5.1 tag splits into a **measured variable** (the first letter) followed by one or more **function or modifier letters**, then the loop number:

| Letter | First Letter (Measured Variable) | Succeeding Letter (Function / Modifier) |
|---|---|---|
| **A** | Analysis (composition, pH) | Alarm |
| **E** | Voltage | Primary element / sensor (e.g., orifice plate `FE`) |
| **F** | Flow rate | Ratio (modifier, e.g., `FFC`) |
| **H** | Hand (manual) | High (alarm/switch modifier, e.g., `PSH`) |
| **I** | Current (electrical) | Indicate (local or panel readout) |
| **L** | Level | Light / Low (modifier, e.g., `LSL`) |
| **P** | Pressure or vacuum | Point (test connection) |
| **S** | Speed or frequency | Switch / Safety (modifier, e.g., `PSV`) |
| **T** | Temperature | Transmit (sends 4 to 20 mA or fieldbus signal) |
| **V** | Vibration or mechanical analysis | Valve, damper, or louver (final control element) |
| **Y** | Event, state, or presence | Relay, compute, or solenoid converter (e.g., `FY` I/P transducer) |
| **Z** | Position or dimension | Driver, actuator, or unclassified final element |

Letters `B`, `C`, `D`, `G`, `M`, `N`, and `O` are **user's choice** when used as a first letter (commonly `C` = conductivity, `D` = density), while `C` as a succeeding letter always means **Control** (`TIC`, `FIC`, `PCV`). Double modifiers `HH` and `LL` mark **High-High** and **Low-Low** trip levels that trigger safety shutdowns (`LSHH`, `PSLL`). *(ANSI/ISA-5.1)*

### 2.3 Signal lines and valve fail-safe symbols

Connecting lines show how energy or data travels between bubbles and valves:
- **Solid thick line:** process piping or impulse tubing carrying the process fluid.
- **Line with double slashes (`//`):** **pneumatic** air signal (typically $20\text{ kPa}$ to $100\text{ kPa}$ or $3\text{ psi}$ to $15\text{ psi}$).
- **Dashed line (`- - -`):** **electric** signal (4 to 20 mA analog or 24 VDC discrete).
- **Line with `X` marks:** **capillary** thermal bulb tubing.
- **Line with open circles (`o-o-o`):** internal **software or data link** inside a DCS or PLC.

Valve symbols combine a body shape with an actuator symbol:
- **Gate valve:** two opposing open triangles meeting at a point (used for on-off isolation, never throttling).
- **Globe valve:** two opposing open triangles with a **solid black dot** at the center (used for throttling).
- **Ball valve:** two opposing triangles with an **open circle** in the center (quarter-turn shutoff).
- **Butterfly valve:** diagonal line across a central dot between two vertical end bars (compact large-diameter throttling or isolation).
- **Check valve:** diagonal arrow pointing in the allowed flow direction between two end bars (prevents backflow).
- **Control valve fail-safe action:** a half-moon diaphragm actuator above the valve body carries an arrow and tag showing where the spring pushes the plug if instrument air or power fails: **FC** (Fail Closed, arrow pointing down), **FO** (Fail Open, arrow pointing up), or **FL** (Fail Last / locked in place). *(ANSI/ISA-5.1; ISO 10628-2)*

![[ed-piping-02-isa51-bubbles-and-valves.webp|480]]
*(a) ANSI/ISA-5.1 instrument mounting bubbles, (b) signal line conventions, and (c) standard P&ID valve body and fail-safe actuator symbols.*

> [!tip] Quick fact
> **ISA-5.1 reading order:** The **first letter** always names what is being measured (`F` = Flow, `P` = Pressure, `L` = Level, `T` = Temperature), and the **succeeding letters** name what the device does (`E` = Element, `T` = Transmitter, `I` = Indicator, `C` = Controller, `V` = Valve). A solid horizontal bar inside a circle means **control room** rather than field-mounted.

> [!example] Worked Example 2. Decoding an ISA-5.1 Flow Control and Safety Loop
> **Problem.** A steam-heated reboiler feed line carries the following tags on a P&ID: `FE-204` (in-line), `FT-204` (plain circle, wired by dashed line to a square-enclosed circle labeled `FIC-204`), an `FY-204` I/P transducer receiving a dashed signal and sending a double-slashed `//` line to `FCV-204` (marked with a downward arrow and `FC`), and a separate `PSHH-204` diamond-in-square alarm/trip. Decode every tag, mounting location, signal type, and failure behavior if plant instrument air fails. *(Loop decoding based on ANSI/ISA-5.1-2009 R2022)*
>
> **Basis.** ISA-5.1 tag syntax (`[Variable][Functions]-[Loop]`), bubble geometry rules, and signal line conventions.
>
> **Step 1. Decode field measurement and transmission**
> - `FE-204`: **Flow Primary Element** (for example, an orifice plate or Venturi tube) mounted directly in the pipe.
> - `FT-204`: **Flow Transmitter**, field-mounted (plain circle), sending an **electric** signal (dashed line, 4 to 20 mA) to the control room.
>
> **Step 2. Decode control room and final element**
> - `FIC-204`: **Flow Indicating Controller** inside the **DCS / shared display** (circle inside square with solid horizontal line), accessible to the operator.
> - `FY-204`: **Flow Relay / Transducer** (I/P converter) turning the electric control signal into a **pneumatic** air signal (double-slashed line `//`).
> - `FCV-204`: **Flow Control Valve** with a pneumatic diaphragm actuator marked **FC (Fail Closed)**.
>
> **Step 3. Decode safety device and failure response**
> - `PSHH-204`: **Pressure Switch High-High** wired into a **PLC / safety logic system** (diamond inside square) for emergency overpressure shutdown.
> - **Loss of instrument air:** The spring inside `FCV-204` drives the valve plug closed (**Fail Closed**), shutting off feed flow safely.
>
> > [!success] Answer
> > Loop 204 measures flow via `FE-204`/`FT-204` (field), sends an electric signal to `FIC-204` (DCS), converts to pneumatic air at `FY-204`, and modulates `FCV-204` (which snaps **closed** on air failure). `PSHH-204` triggers a PLC high-high pressure trip.

---

## 3. Single-Line vs. Double-Line Piping Drawings and Piping Isometrics

Orthographic piping plans look down on a plant floor from above. The moment two pipes stack vertically at different elevations, or a pipe turns up a wall beside a vessel, the top view flattens them on top of each other. Pipe fabricators solve that overlap by converting orthographic plans into **piping isometrics**, where every horizontal and vertical run unfolds cleanly in three dimensions on a single sheet. *(Giesecke Ch. 16, pp. 580-595; ISO 6412-1 & -2)*

### 3.1 Single-line vs. double-line orthographic drawings

In orthographic plan and elevation views:
- **Single-line convention:** draws the pipe as one heavy solid centerline regardless of diameter, with fittings shown as standardized schematic ticks or symbols. Used almost universally for small-bore piping (`NPS < 12` / `DN 300`) and schematic routing because it draws fast and stays readable.
- **Double-line convention:** draws the true outside diameter walls of the pipe and fittings to scale. Used for large-diameter lines (`NPS >= 12` or `DN >= 300`), crowded pump rooms, or underground trenches where physical wall-to-wall clearance checks are critical. *(Giesecke Ch. 16; French Ch. 17)*

### 3.2 Piping isometric conventions (ASME Y32.2.3 / ISO 6412)

A piping isometric is a **single-line 3D schematic** generated for fabrication and erection of one pipeline (or line section). Every isometric follows five strict rules:
1. **Not drawn to scale:** pipe lengths are never measured with a scale ruler off the paper. Read the printed dimensions and elevation tags exclusively.
2. **Isometric axes and North arrow:** vertical pipes run vertically on the sheet; horizontal North-South and East-West pipes run at **$30^\circ$ above horizontal**. Always check the **North arrow** in the corner of the sheet before reading directions, because CAD templates rotate North to fit long runs cleanly.
3. **Elevations (`EL`) and coordinates (`N`, `E`):** elevations give height above plant datum (`EL +102500` in mm, or `EL 102'-6"`). Unless tagged **`BOP`** (Bottom of Pipe, common for rack pipes resting on steel beams) or **`TOP`** (Top of Pipe), `EL` refers to the **pipe centerline**.
4. **Shop welds vs. field welds:** a **solid black dot** on the line marks a **shop butt weld** completed in the fabrication shop. A **cross (`X`) or open triangle/circle labeled `FW`** marks a **field weld** made on site. **`FFW`** (Field Fit Weld) leaves an extra **$100\text{ mm}$ to $150\text{ mm}$ trim allowance** on the pipe spool so site crews can cut to exact structural fit.
5. **Concentric vs. eccentric reducers:** a **concentric reducer** shares a common centerline and installs in vertical runs or horizontal lines with no pocket constraints. An **eccentric reducer** keeps one side flat: install **Flat-on-Top (`FOT`)** on horizontal **pump suction** lines to prevent air/vapor pockets from accumulating and cavitating the impeller, and **Flat-on-Bottom (`FOB`)** on horizontal **pipe racks** and steam lines so the pipe rests flush on rack steel and drains condensate cleanly. *(ASME Y32.2.3; ISO 6412-2; Moran, Ch. 6)*

![[ed-piping-03-isometric-conventions-and-fittings.webp|480]]
*Piping isometric routing showing the 30-degree North arrow, centerline elevation tags (`EL`), shop butt-weld dots, a field weld (`FW`), and reducer/spectacle-blind symbols.*

> [!tip] Quick fact
> **Pump suction reducer rule:** Always orient an eccentric reducer **Flat-on-Top (`FOT`)** on a horizontal pump suction line so trapped gas bubbles cannot form an air pocket ahead of the impeller. On a flat pipe rack or steam header, orient eccentric reducers **Flat-on-Bottom (`FOB`)** to keep a uniform bottom-of-pipe elevation and allow drainage.

> [!example] Worked Example 3. Spool Cut Lengths from a Piping Isometric
> **Problem.** An `NPS 6` (`DN 150`) carbon steel line starts at Vessel Nozzle `N1` (weld-neck flange face at `EL +102500` mm), runs **North $1800\text{ mm}$** to Elbow 1, rises **vertically** to `EL +104900` mm at Elbow 2, and runs **East $2400\text{ mm}$** to a terminating weld-neck flange face. Both elbows are `NPS 6` $90^\circ$ long-radius (`LR`) elbows with center-to-end dimension $A = 229\text{ mm}$ (ASME B16.9), each weld-neck flange has length through hub $Y = 89\text{ mm}$ (ASME B16.5 Class 150), and every butt weld takes a $g = 3\text{ mm}$ root gap. Compute the exact cut pipe lengths $L_1$, $L_2$, and $L_3$ for the three straight pipe segments. *(Standard isometric spool take-off calculation based on ISO 6412-2, ASME B16.5, and ASME B16.9)*
>
> **Basis.** Vertical centerline run $= \text{EL}_2 - \text{EL}_1$. Cut pipe length between two fittings equals centerline-to-centerline (or face-to-centerline) span minus both fitting take-outs and two root gaps ($2g$).
>
> **Step 1. Vertical riser centerline length**
> $$\text{Rise} = 104\,900\ \text{mm} - 102\,500\ \text{mm} = 2400\ \text{mm}$$
>
> **Step 2. Cut length of Leg 1 (North horizontal, flange face to Elbow 1)**
> $$L_1 = 1800\ \text{mm} - Y - A - 2g = 1800\ \text{mm} - 89\ \text{mm} - 229\ \text{mm} - 2(3\ \text{mm}) = 1476\ \text{mm}$$
>
> **Step 3. Cut length of Leg 2 (Vertical riser, Elbow 1 to Elbow 2)**
> $$L_2 = 2400\ \text{mm} - 2A - 2g = 2400\ \text{mm} - 2(229\ \text{mm}) - 2(3\ \text{mm}) = 1936\ \text{mm}$$
>
> **Step 4. Cut length of Leg 3 (East horizontal, Elbow 2 to end flange face)**
> $$L_3 = 2400\ \text{mm} - A - Y - 2g = 2400\ \text{mm} - 229\ \text{mm} - 89\ \text{mm} - 2(3\ \text{mm}) = 2076\ \text{mm}$$
>
> > [!success] Answer
> > Vertical centerline rise $= 2400\ \text{mm}$. Cut pipe lengths are $L_1 = 1476\ \text{mm}$, $L_2 = 1936\ \text{mm}$, and $L_3 = 2076\ \text{mm}$ (total cut pipe $= 5488\ \text{mm}$ out of $6600\ \text{mm}$ centerline length).

---

## 4. Piping offsets, rolling offsets, and spool fabrication math

Pipes rarely run strictly along North, East, and Up axes from start to finish. When a line must dodge a structural column or angle directly into an off-axis nozzle, it leaves the standard $30^\circ$ isometric grid and cuts diagonally across a 2D plane or 3D box. On a single-line isometric, a skewed line without context looks identical to a horizontal or vertical error, so drafters draw a **hatched reference triangle or skew box** around every offset leg to show exactly which planes it crosses. *(ISO 6412-2; Giesecke Ch. 16)*

### 4.1 Simple offsets vs. 3D double rolling offsets

- **Simple offset (2D):** changes position in one plane only (either horizontal North-East or vertical North-Up). The true travel length is the 2D hypotenuse $T = \sqrt{\text{Run}^2 + \text{Set}^2}$. With standard $45^\circ$ elbows, $\text{Run} = \text{Set}$ and $T = 1.4142 \times \text{Set}$.
- **Double rolling offset (3D):** changes position along all three orthogonal axes at once: **Run** (along the primary horizontal axis), **Roll** (horizontal offset perpendicular to Run), and **Rise** (vertical elevation change).

> [!info] 3D Double Rolling Offset Equations
> Let $\text{Run}$ and $\text{Roll}$ be the two perpendicular horizontal legs and $\text{Rise}$ be the vertical elevation change.
>
> Horizontal diagonal: $H = \sqrt{\text{Run}^2 + \text{Roll}^2}$
>
> True 3D travel (centerline length): $T = \sqrt{\text{Run}^2 + \text{Roll}^2 + \text{Rise}^2} = \sqrt{H^2 + \text{Rise}^2}$
>
> Plan turn angle and elevation angle: $\theta_{\text{plan}} = \arctan\!\left(\frac{\text{Roll}}{\text{Run}}\right), \qquad \theta_{\text{elev}} = \arctan\!\left(\frac{\text{Rise}}{H}\right)$
>
> **Skew hatching convention:** **vertical** hatch lines inside the isometric triangle indicate a **vertical-plane** offset (changing elevation); **horizontal** hatch lines indicate a **horizontal-plane** offset (constant elevation). *(ISO 6412-2)*

![[ed-piping-04-rolling-offset-3d-geometry.webp|480]]
*3D double rolling offset inside an isometric bounding box showing Run, Roll, Rise, horizontal diagonal $H$, true travel $T$, and vertical-plane hatching.*

> [!tip] Quick fact
> **45-degree offset multiplier:** For any simple $45^\circ$ offset, true centerline travel equals $1.4142 \times \text{Offset}$, and pipe-to-pipe perpendicular clearance in parallel $45^\circ$ banks scales by the same $\sqrt{2}$ diagonal geometry.

> [!example] Worked Example 4. 3D Double Rolling Offset Travel and Cut Pipe Length
> **Problem.** An `NPS 4` (`DN 100`) process line must dodge a structural bay using a 3D double rolling offset with $\text{Run} = 1200\text{ mm}$ (East), $\text{Roll} = 900\text{ mm}$ (North), and $\text{Rise} = 1500\text{ mm}$ (Up). The offset uses two `NPS 4` $45^\circ$ long-radius elbows (ASME B16.9 center-to-end take-out $B = 64\text{ mm}$ each) and a $g = 3\text{ mm}$ root gap per butt weld. Compute (a) the horizontal diagonal $H$ and plan turn angle $\theta_{\text{plan}}$, (b) the true 3D travel length $T$ and elevation angle $\theta_{\text{elev}}$, and (c) the cut length of the skewed pipe segment $L_{\text{cut}}$. *(Rolling offset fabrication calculation based on ISO 6412-2 and ASME B16.9)*
>
> **Basis.** $H = \sqrt{\text{Run}^2 + \text{Roll}^2}$; $T = \sqrt{H^2 + \text{Rise}^2}$; $L_{\text{cut}} = T - 2B - 2g$.
>
> **Step 1. Horizontal diagonal and plan turn angle**
> $$H = \sqrt{(1200\ \text{mm})^2 + (900\ \text{mm})^2} = \sqrt{1\,440\,000 + 810\,000}\ \text{mm} = 1500.0\ \text{mm}$$
> $$\theta_{\text{plan}} = \arctan\!\left(\frac{900\ \text{mm}}{1200\ \text{mm}}\right) = 36.87^\circ$$
>
> **Step 2. True 3D travel length and elevation angle**
> $$T = \sqrt{(1500.0\ \text{mm})^2 + (1500\ \text{mm})^2} = 1500\sqrt{2}\ \text{mm} = 2121.3\ \text{mm}$$
> $$\theta_{\text{elev}} = \arctan\!\left(\frac{1500\ \text{mm}}{1500.0\ \text{mm}}\right) = 45.00^\circ$$
> Because $\theta_{\text{elev}} = 45.00^\circ$, standard $45^\circ$ butt-weld elbows connect the horizontal diagonal direction cleanly into the vertical-plane rise.
>
> **Step 3. Cut pipe length**
> $$L_{\text{cut}} = 2121.3\ \text{mm} - 2(64\ \text{mm}) - 2(3\ \text{mm}) = 2121.3 - 128 - 6 = 1987.3\ \text{mm}$$
>
> > [!success] Answer
> > **(a)** $H = 1500\ \text{mm}$, $\theta_{\text{plan}} = 36.87^\circ$. **(b)** True travel $T = 2121.3\ \text{mm}$, $\theta_{\text{elev}} = 45.00^\circ$. **(c)** Cut pipe length $L_{\text{cut}} = 1987.3\ \text{mm}$ (rounded to $1987\text{ mm}$ for shop cutting).

---

## 5. Pipe sizing, schedules, flanges, and material specifications

If you measure a "4-inch" steel pipe with calipers, neither its inside diameter nor its outside diameter equals $4.000\text{ in.}$ ($101.6\text{ mm}$). That mismatch exists because early 20th-century pipe makers standardized outer diameters so one set of threading dies and flange bolt patterns could serve every pressure rating. When higher pressure demands a thicker wall, the **outside diameter stays locked** and the extra steel grows inward and shrinks the bore. *(ASME B36.10M, Table 1; Giesecke Ch. 16, p. 583)*

### 5.1 Nominal Pipe Size (`NPS` / `DN`) and ASME pipe schedules

- **Up to `NPS 12` (`DN 300`):** the actual outside diameter (`OD`) is **strictly larger** than the nominal size in inches (`NPS 4` has $\text{OD} = 4.500\text{ in.} = 114.3\text{ mm}$; `NPS 6` has $\text{OD} = 6.625\text{ in.} = 168.3\text{ mm}$; `NPS 12` has $\text{OD} = 12.750\text{ in.} = 323.9\text{ mm}$).
- **`NPS 14` (`DN 350`) and larger:** the actual outside diameter in inches **equals the NPS number** (`NPS 14` has $\text{OD} = 14.000\text{ in.} = 355.6\text{ mm}$; `NPS 24` has $\text{OD} = 24.000\text{ in.} = 609.6\text{ mm}$).
- **Wall thickness schedules (ASME B36.10M / B36.19M):** common carbon-steel schedules include `10`, `20`, `40` (matches Standard Weight `STD` from `NPS 1/8` through `NPS 10`), `80` (matches Extra Strong `XS` from `NPS 1/8` through `NPS 8`), `120`, `160`, and `XXS`. Stainless steel pipe adds the `S` suffix (`Sch 10S`, `Sch 40S`, `Sch 80S`).

| NPS | DN (mm) | Fixed OD (mm / in.) | Sch 40 Wall $t$ (mm) | Sch 40 ID (mm) | Sch 80 Wall $t$ (mm) | Sch 80 ID (mm) |
|---|---|---|---|---|---|---|
| **2** | 50 | 60.3 (2.375) | 3.91 | 52.48 | 5.54 | 49.22 |
| **4** | 100 | 114.3 (4.500) | 6.02 | 102.26 | 8.56 | 97.18 |
| **6** | 150 | 168.3 (6.625) | 7.11 | 154.08 | 10.97 | 146.36 |
| **8** | 200 | 219.1 (8.625) | 8.18 | 202.74 | 12.70 | 193.70 |
| **12** | 300 | 323.9 (12.750) | 10.31 | 303.28 | 17.48 | 288.94 |
| **14** | 350 | 355.6 (14.000) | 11.13 | 333.34 | 19.05 | 317.50 |

*(ASME B36.10M; `ID = OD - 2t`)*

Under ASME B31.3, the approximate internal design pressure capacity of straight pipe is:
$$P = \frac{2 S E (t - c)}{D_o - 2 Y (t - c)}$$
where $S$ is allowable stress (MPa), $E$ is weld joint quality factor ($1.0$ for seamless), $t$ is nominal wall thickness (mm), $c$ is corrosion allowance (mm), $D_o$ is outside diameter (mm), and $Y = 0.4$ for ferritic steels below $482\ ^\circ\text{C}$. *(ASME B31.3, Clause 304.1.2, p. 22)*

### 5.2 Flanges (ASME B16.5) and butt-weld fitting take-outs (ASME B16.9)

Flanged joints allow pumps, control valves, and heat exchangers to be unbolted for maintenance:
- **Pressure classes:** `Class 150`, `300`, `600`, `900`, `1500`, and `2500` (these are class designations, not constant psi limits; allowable working pressure drops as temperature rises).
- **Flange types:** **Weld Neck (`WN`)** tapers smoothly into a butt weld for high-pressure or cyclic thermal service; **Slip-On (`SO`)** slides over the pipe and receives two fillet welds (lower cost, lower fatigue life); **Socket Weld (`SW`)** and **Threaded (`THD`)** serve small-bore lines (`NPS <= 2`); **Blind (`BL`)** caps a nozzle or header end.
- **Facings:** **Raised Face (`RF`)** concentrates bolt load on a $1.6\text{ mm}$ (`Class 150/300`) or $6.4\text{ mm}$ (`Class 600+`) raised gasket ring; **Flat Face (`FF`)** prevents cracking brittle cast-iron equipment flanges; **Ring-Type Joint (`RTJ`)** seats a solid metal oval or octagonal ring in a machined groove for high-pressure service.
- **ASME B16.9 elbow take-out:** a $90^\circ$ **Long-Radius (`LR`)** elbow has center-to-end dimension $A = 1.5 \times \text{NPS}$ (in inches), while a **Short-Radius (`SR`)** elbow has $A = 1.0 \times \text{NPS}$ (tight space only, higher pressure drop). A $45^\circ$ LR elbow has center-to-end $B = 1.5 \times \text{NPS} \times \tan(22.5^\circ) \approx 0.621 \times \text{NPS}$. *(ASME B16.5; ASME B16.9)*

![[ed-piping-05-pipe-schedule-and-flanges.webp|480]]
*(a) Fixed outside diameter of `NPS 4` pipe showing inward wall growth from Schedule 40 to Schedule 80; (b) ASME B16.5 Weld Neck flange length through hub ($Y$) and ASME B16.9 $90^\circ$ LR elbow take-out ($A = 1.5D$).*

> [!tip] Quick fact
> **Two pipe-sizing rules to memorize:** (1) Increasing pipe schedule **never changes the outside diameter**; it reduces the inside diameter. (2) `OD` equals `NPS` in inches starting at **`NPS 14` (`DN 350`)** and above; below `NPS 14`, `OD` is larger than `NPS`.

> [!example] Worked Example 5. Pipe Schedule Flow-Area Loss and Pressure Rating Gain
> **Problem.** An engineer considers switching an `NPS 4` (`OD = 114.3\text{ mm}`) seamless ASTM A106 Grade B line ($S = 138\text{ MPa}$, $E = 1.0$, $Y = 0.4$, corrosion allowance $c = 1.5\text{ mm}$) from **Schedule 40** ($t_{40} = 6.02\text{ mm}$) to **Schedule 80** ($t_{80} = 8.56\text{ mm}$). Compute (a) the percentage reduction in internal flow cross-sectional area, and (b) the allowable internal design pressure $P$ for both schedules using ASME B31.3. *(Pipe sizing comparison based on ASME B36.10M and ASME B31.3)*
>
> **Basis.** $\text{ID} = \text{OD} - 2t$; $A = \pi\,\text{ID}^2/4$; $P = 2 S E (t - c) / [D_o - 2 Y (t - c)]$.
>
> **Step 1. Internal diameters and flow area loss**
> $$\text{ID}_{40} = 114.3\ \text{mm} - 2(6.02\ \text{mm}) = 102.26\ \text{mm}, \qquad A_{40} = \frac{\pi(102.26\ \text{mm})^2}{4} = 8213.0\ \text{mm}^2$$
> $$\text{ID}_{80} = 114.3\ \text{mm} - 2(8.56\ \text{mm}) = 97.18\ \text{mm}, \qquad A_{80} = \frac{\pi(97.18\ \text{mm})^2}{4} = 7417.3\ \text{mm}^2$$
> $$\text{Area reduction} = \frac{8213.0 - 7417.3}{8213.0} \times 100\% = 9.69\%$$
>
> **Step 2. Allowable internal design pressure (Schedule 40 vs. Schedule 80)**
> $$t_{\text{eff},40} = 6.02 - 1.5 = 4.52\ \text{mm}: \qquad P_{40} = \frac{2(138)(1.0)(4.52)}{114.3 - 2(0.4)(4.52)} = \frac{1247.52}{110.684} = 11.27\ \text{MPa}$$
> $$t_{\text{eff},80} = 8.56 - 1.5 = 7.06\ \text{mm}: \qquad P_{80} = \frac{2(138)(1.0)(7.06)}{114.3 - 2(0.4)(7.06)} = \frac{1948.56}{108.652} = 17.93\ \text{MPa}$$
>
> > [!success] Answer
> > **(a)** Switching from Schedule 40 to Schedule 80 reduces internal flow area by **$9.69\%$**. **(b)** Allowable internal design pressure increases by $59\%$ from **$11.27\text{ MPa}$** (Sch 40) to **$17.93\text{ MPa}$** (Sch 80).

---

## 6. Plant Layout Drawings, Plot Plans, and Piping GA Drawings

A piping isometric cannot be drawn until the vessels, pumps, and heat exchangers have fixed coordinates on the site. **Plant layout drawings** position every piece of equipment, roadway, pipe rack, and structural bay so cranes can pull heat-exchanger tube bundles, operators can reach manual valves safely, and hot lines have room to expand without buckling nozzles. *(Moran, Ch. 1 & Ch. 5)*

### 6.1 Plot plans, battery limits, and equipment spacing

- **Overall Site Plot Plan vs. Unit Plot Plan:** the overall plot plan locates process units, tank farms, cooling towers, flare stacks, and roads relative to **True North** and **prevailing wind** (placing fired heaters and boilers upwind of hydrocarbon storage when feasible). A **Unit Plot Plan** zooms into one process unit inside its **ISBL** (Inside Battery Limits) boundary, leaving off-site utilities outside (**OSBL**), and aligns equipment along **Plant North** (orthogonal grid `N/S` and `E/W` axes).
- **Piping General Arrangement (GA) Drawing:** orthographic plans and elevations drawn to scale (commonly `1:33 1/3`, `1:50`, or `3/8" = 1'-0"`) showing structural steel, equipment outlines, nozzle coordinates, pipe centerlines, and support locations.
- **Key layout clearances (typical industrial practice):**
  - **Pipe rack headroom:** minimum **$4.6\text{ m}$ ($15\text{ ft}$)** clear over primary plant access roadways; **$2.2\text{ m}$ ($7\text{ ft}$)** minimum over pedestrian walkways.
  - **Multi-tier pipe rack order:** **Lower tier** carries **process lines** (nearest the equipment they feed); **middle tier** carries **utility and hot steam lines**; **top tier** carries **electrical and instrument cable trays** (protecting cables from process leaks and heat).
  - **Pump row and exchanger pull area:** align pumps in a neat row under or just outside the pipe rack edge with **$1.0\text{ m}$ to $1.5\text{ m}$** clear maintenance aisle between casings; leave an unobstructed **tube-bundle pull area** equal to the bundle length plus **$1.5\text{ m}$** in front of every shell-and-tube heat exchanger (`E-101`). *(Moran, Ch. 5 & Ch. 8)*

### 6.2 Thermal expansion loops and pipe support symbols

Hot steam and process lines lengthen as they heat up ($\Delta L = \alpha L \Delta T$). Instead of pushing directly against pump or turbine nozzles, hot headers route into **U-shaped expansion loops** or **Z-bends** (horizontal loops sit flat on pipe racks so they do not trap condensate).

Piping GA drawings and isometrics mark supports with standardized tags (`PS-12`):
- **Anchor (`ANC`):** locks all three translations and rotations to divide a long pipe run into controlled thermal expansion zones.
- **Guide (`G`):** allows axial thermal sliding along the pipe centerline while blocking lateral sway.
- **Sliding shoe / resting support:** lifts an insulated pipe $100\text{ mm}$ to $150\text{ mm}$ above the steel beam so insulation does not crush.
- **Variable / constant spring hanger:** carries vertical pipe weight while allowing vertical thermal movement at tall risers. *(ASME B31.3; Moran, Ch. 9)*

![[ed-piping-06-plant-plot-plan-and-pipe-rack.webp|480]]
*(a) ISBL unit plot plan showing pump row alignment, main pipe rack, knockout drum, and heat-exchanger tube-pull clearance; (b) multi-tier pipe rack elevation separating process lines, utility/steam lines, cable trays, and 25% future expansion space.*

> [!tip] Quick fact
> **Pipe rack tier rule:** Put **process lines** on the bottom tier, **utility/steam lines** on the middle tier, and **electrical/instrument cable trays** on the top tier. Reserve **$20\%$ to $25\%$** spare rack width for future plant additions and field tie-ins.

> [!example] Worked Example 6. Pipe Rack Bay Width Sizing
> **Problem.** A single-tier process pipe rack carries six parallel lines with the following center-to-center and edge clearances (already accounting for staggered flange diameters and insulation thickness): left column edge to Line 1 = $300\text{ mm}$; Line 1 to Line 2 = $450\text{ mm}$; Line 2 to Line 3 = $400\text{ mm}$; Line 3 to Line 4 = $350\text{ mm}$; Line 4 to Line 5 = $350\text{ mm}$; Line 5 to Line 6 = $300\text{ mm}$; Line 6 to right column edge = $300\text{ mm}$. Project standards require **$25\%$ spare width** for future lines, rounded up to the next $500\text{ mm}$ structural steel bay increment. Compute the occupied rack width, the required width with spare allowance, and the selected bay width. *(Pipe rack sizing based on Moran, Ch. 8)*
>
> **Basis.** Occupied width $W_{\text{occ}} = \sum s_i$; total design width $W_{\text{req}} = 1.25\,W_{\text{occ}}$.
>
> **Step 1. Occupied rack width**
> $$W_{\text{occ}} = 300 + 450 + 400 + 350 + 350 + 300 + 300 = 2450\ \text{mm}$$
>
> **Step 2. Add $25\%$ future expansion allowance**
> $$W_{\text{spare}} = 0.25 \times 2450\ \text{mm} = 612.5\ \text{mm}$$
> $$W_{\text{req}} = 2450\ \text{mm} + 612.5\ \text{mm} = 3062.5\ \text{mm}$$
>
> **Step 3. Round up to standard $500\text{ mm}$ bay increment**
> The next $500\text{ mm}$ increment above $3062.5\text{ mm}$ is **$3500\text{ mm}$ ($3.5\text{ m}$)**.
>
> > [!success] Answer
> > Occupied width $= 2450\ \text{mm}$; required width with $25\%$ spare space $= 3062.5\ \text{mm}$; select a **$3.5\text{ m}$ ($3500\text{ mm}$)** pipe rack bay width.

---

## 7. Self-checks

> [!question]- 1. Why are P&IDs never drawn to scale, and which drawing gives the fabricator actual pipe lengths and weld locations?
> > [!success]- Answer
> > A P&ID shows functional connectivity (pipes, valves, instruments, and control logic) rather than physical geometry; scaling it would make dense loops unreadable. Actual cut lengths, centerline elevations (`EL`), and shop vs. field weld locations (`FW` / `FFW`) come from **piping isometrics** and **piping GA drawings**.

> [!question]- 2. On an ISA-5.1 P&ID, what is the difference between `PT-301` in a plain circle and `PIC-301` in a square-enclosed circle with a solid horizontal bar?
> > [!success]- Answer
> > `PT-301` (plain circle) is a **field-mounted Pressure Transmitter** mounted on the pipe or vessel. `PIC-301` (circle inside a square with a solid horizontal bar) is a **Pressure Indicating Controller** inside the control room's **DCS / shared display**, accessible to the operator.

> [!question]- 3. Why must an eccentric reducer on a horizontal centrifugal pump suction line be installed Flat-on-Top (`FOT`) rather than Flat-on-Bottom (`FOB`)?
> > [!success]- Answer
> > Installing the flat side on top (`FOT`) eliminates the high-point pocket inside the reducer where dissolved air or vapor could collect, slug into the impeller, and cause cavitation or loss of prime.

> [!question]- 4. A piping isometric lists an elevation as `EL +105200 BOP` under a pipe rack. What does `BOP` mean, and how does it differ from a standard `EL +105200` tag?
> > [!success]- Answer
> > `BOP` stands for **Bottom of Pipe**, meaning the outer bottom wall (or shoe base) sits at $+105200\text{ mm}$ so pipes of different diameters align cleanly on the same rack beam. A plain `EL` tag without `BOP` or `TOP` always refers to the **pipe centerline**.

> [!question]- 5. If you replace an `NPS 6` Schedule 40 pipe with an `NPS 6` Schedule 80 pipe, does the pipe still bolt to the same `NPS 6` flange OD?
> > [!success]- Answer
> > **Yes.** Under ASME B36.10M, the outside diameter of `NPS 6` stays fixed at $168.3\text{ mm}$ ($6.625\text{ in.}$) across all schedules. Only the wall thickness increases (from $7.11\text{ mm}$ to $10.97\text{ mm}$), reducing the inside diameter.

> [!question]- 6. What does a hatched triangle on a piping isometric tell the fabricator, and how do vertical hatch lines differ from horizontal hatch lines?
> > [!success]- Answer
> > A hatched triangle marks a **skewed or rolling offset** leg that leaves the orthogonal isometric axes. **Vertical** hatch lines indicate the offset lies in a **vertical plane** (changing elevation), whereas **horizontal** hatch lines indicate a **horizontal plane** (constant elevation).

> [!question]- 7. Why are electrical and instrument cable trays placed on the top tier of a multi-tier pipe rack above process and steam lines?
> > [!success]- Answer
> > Placing cable trays on the top tier keeps electrical insulation away from corrosive liquid drips, flange leaks, and radiant heat from lower process and steam headers, while leaving bottom-tier process lines close to the equipment they serve.

---

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: ISA-5.1 Tag and Loop Decoding
- **Spot it:** Instrument tag (`FIT-101`, `PSHH-204`, `LCV-102`) or question asking mounting location, signal type, or valve fail-safe action.
- **3-Minute Steps:**
  1. Read **first letter** = measured variable (`F` Flow, `P` Pressure, `L` Level, `T` Temperature).
  2. Read **succeeding letters** = function (`E` Element, `T` Transmitter, `I` Indicator, `C` Controller, `V` Valve, `S` Switch, `HH`/`LL` High-High/Low-Low trip).
  3. Check bubble: plain circle = field; solid bar = control room; dashed bar = behind panel; square around circle = DCS.
  4. Check signal: `//` = pneumatic; dashed = electric; `X` = capillary.
- **Traps & conventions:** Confusing `C` as first letter (user-defined, often conductivity) with `C` as succeeding letter (always Controller). Reading `FC` as "Field Closed" instead of **Fail Closed**.
- **Sanity check:** Every control loop flows logically: Primary Element (`E`) $\rightarrow$ Transmitter (`T`) $\rightarrow$ Controller (`C`) $\rightarrow$ Final Valve (`V`).

### Pattern 2: Isometric Elevation & Spool Cut Length
- **Spot it:** Isometric sketch or coordinates giving `EL`, `N`, `E`, elbow take-out `A`, flange length `Y`, and weld root gap `g`.
- **3-Minute Steps:**
  1. Vertical leg centerline $= \text{EL}_{\text{high}} - \text{EL}_{\text{low}}$; horizontal leg $= |N_2 - N_1|$ or $|E_2 - E_1|$.
  2. For `NPS <= 12` LR $90^\circ$ elbow, $A = 1.5 \times \text{NPS}$ (in inches, $\times 25.4$ for mm) if not given.
  3. Subtract **both** end fitting take-outs and **two** root gaps ($2g$): $L_{\text{cut}} = L_{\text{CL}} - \text{takeout}_1 - \text{takeout}_2 - 2g$.
- **Traps & conventions:** Treating `BOP` elevation as centerline elevation (must add $OD/2$ to reach centerline). Measuring an isometric drawing with a scale ruler (isos are never to scale).
- **Sanity check:** Cut pipe length $L_{\text{cut}}$ must always be strictly shorter than centerline span $L_{\text{CL}}$ (unless an `FFW` trim allowance is explicitly added).

### Pattern 3: 3D Double Rolling Offset
- **Spot it:** Pipe changing direction in three orthogonal axes (`Run`, `Roll`, `Rise`) asking for travel length `T`, bend angle, or cut length.
- **3-Minute Steps:**
  1. Horizontal diagonal: $H = \sqrt{\text{Run}^2 + \text{Roll}^2}$.
  2. True 3D travel: $T = \sqrt{\text{Run}^2 + \text{Roll}^2 + \text{Rise}^2}$.
  3. Elevation angle: $\theta_{\text{elev}} = \arctan(\text{Rise}/H)$; plan angle: $\theta_{\text{plan}} = \arctan(\text{Roll}/\text{Run})$.
  4. Subtract elbow take-outs and root gaps: $L_{\text{cut}} = T - 2B - 2g$.
- **Traps & conventions:** Adding `Run + Roll + Rise` linearly instead of taking the 3D Euclidean norm. Using $\arctan(\text{Rise}/\text{Run})$ instead of dividing by the horizontal diagonal $H$.
- **Sanity check:** True travel $T$ must be strictly greater than the largest single leg (`Run`, `Roll`, or `Rise`) and strictly less than $\text{Run} + \text{Roll} + \text{Rise}$.

### Pattern 4: Pipe Schedule Dimensions & Pipe Rack Width
- **Spot it:** Comparing two pipe schedules (`Sch 40` vs. `Sch 80`) for flow area or design pressure, or sizing a pipe rack bay with future spare allowance.
- **3-Minute Steps:**
  1. Remember **OD is constant** for a given `NPS`: $\text{ID} = \text{OD} - 2t$.
  2. Area ratio: $A_2 / A_1 = (\text{ID}_2 / \text{ID}_1)^2$.
  3. Design pressure: $P = 2 S E (t - c) / [D_o - 2 Y (t - c)]$.
  4. Rack width: $W_{\text{req}} = (1 + f_{\text{spare}}) \sum s_i$, rounded up to standard steel bay spacing.
- **Traps & conventions:** Adding $2t$ to `NPS` instead of subtracting $2t$ from the standard `OD`. Forgetting that `OD = NPS` in inches only starts at **`NPS 14`**.
- **Sanity check:** Higher schedule number always gives smaller `ID`, smaller flow area, and higher allowable pressure $P$.

---

## Appendix A. Formula and Symbol Sheet

| Quantity / Rule | Formula or Convention | Symbols & Units |
|---|---|---|
| Horizontal diagonal (rolling offset) | $H = \sqrt{\text{Run}^2 + \text{Roll}^2}$ | $\text{Run}, \text{Roll}, H$ in mm (or ft) |
| True 3D travel length | $T = \sqrt{\text{Run}^2 + \text{Roll}^2 + \text{Rise}^2} = \sqrt{H^2 + \text{Rise}^2}$ | $T, \text{Rise}$ in mm (or ft) |
| Plan & elevation offset angles | $\theta_{\text{plan}} = \arctan(\text{Roll}/\text{Run})$, $\ \theta_{\text{elev}} = \arctan(\text{Rise}/H)$ | Angles in degrees |
| Simple $45^\circ$ offset travel | $T = \sqrt{2}\,\text{Set} \approx 1.4142\,\text{Set}$ | $\text{Set}$: perpendicular offset (mm) |
| Spool cut pipe length | $L_{\text{cut}} = L_{\text{CL}} - \text{takeout}_1 - \text{takeout}_2 - 2g$ | $g$: weld root gap (typically 3 mm) |
| $90^\circ$ LR elbow take-out (ASME B16.9) | $A = 1.5 \times \text{NPS}$ (in inches) | Multiply by 25.4 for mm |
| $45^\circ$ LR elbow take-out (ASME B16.9) | $B = 1.5 \times \text{NPS} \times \tan(22.5^\circ) \approx 0.621 \times \text{NPS}$ | Multiply by 25.4 for mm |
| Pipe inside diameter & area | $\text{ID} = \text{OD} - 2t$, $\ A = \pi\,\text{ID}^2/4$ | $\text{OD}, \text{ID}, t$ in mm |
| ASME B31.3 internal design pressure | $P = \frac{2 S E (t - c)}{D_o - 2 Y (t - c)}$ | $S, P$ in MPa; $Y = 0.4$ (ferritic $< 482^\circ\text{C}$) |
| Pipe rack width with spare allowance | $W_{\text{req}} = (1 + f_{\text{spare}}) \sum s_i$ | $f_{\text{spare}} = 0.20\text{ to }0.25$ |
| ISA-5.1 tag format | `[First Letter][Modifiers]-[Loop No.][Suffix]` | First = variable; rest = functions |
| Eccentric reducer rule | `FOT` = pump suction; `FOB` = pipe rack / steam drain | Prevents air pockets / traps |

---

## Appendix B. Board Traps

1. **Scaling lengths from a PFD, P&ID, or piping isometric:** All three drawings are schematic or non-scaled; read dimensions and `EL` tags only.
2. **Reading `EL` as Bottom of Pipe by default:** Plain `EL` always denotes the **pipe centerline** unless explicitly labeled `BOP` or `TOP`.
3. **Flipping `FOT` and `FOB` on eccentric reducers:** Pump suction requires **Flat-on-Top (`FOT`)** to vent gas bubbles; pipe racks and steam lines use **Flat-on-Bottom (`FOB`)** for beam support and drainage.
4. **Assuming `NPS 6` has an OD or ID of `6.000 in.`:** Up to `NPS 12`, actual OD exceeds NPS (`NPS 6` OD = $6.625\text{ in.} = 168.3\text{ mm}$); `OD = NPS` starts at **`NPS 14`**.
5. **Thinking Schedule 80 has a larger OD than Schedule 40:** Pipe OD is fixed per `NPS` so fittings and flanges match; heavier schedules add wall thickness **inward** and shrinks `ID`.
6. **Forgetting to double wall thickness when finding ID:** $\text{ID} = \text{OD} - 2t$, never $\text{OD} - t$.
7. **Dividing `Rise` by `Run` in a 3D rolling offset angle:** Elevation angle uses the horizontal diagonal $H = \sqrt{\text{Run}^2 + \text{Roll}^2}$ in the denominator, $\theta_{\text{elev}} = \arctan(\text{Rise}/H)$.
8. **Forgetting fitting take-outs and root gaps on spool cut lengths:** Subtract both end elbow/flange take-outs and weld root gaps ($2g$) from centerline dimensions before cutting pipe.
9. **Misreading ISA-5.1 bubble bars:** No bar = field-mounted; solid horizontal bar = control-room primary; dashed bar = auxiliary/back-of-panel.
10. **Misreading `FC` / `FO` on control valves:** `FC` means **Fail Closed** (goes closed on loss of air/power), not "Field Closed"; `FO` means **Fail Open**.
11. **Using `FF` and `RF` flanges interchangeably against cast iron:** Never bolt a Raised Face (`RF`) steel flange directly to a Flat Face (`FF`) cast-iron pump nozzle without full-face gasket support, or bolt torque can crack the cast-iron flange ear.
12. **Routing cable trays on the bottom tier of a pipe rack:** Cable trays belong on the **top tier** above process and steam lines to prevent liquid-drip and heat damage.

---

## Appendix C. Source Index and Figure Specifications

### Source Index

| Source | Chapters / Clauses | Pack Sections |
|---|---|---|
| Giesecke et al., *Technical Drawing with Engineering Graphics* (15th ed.) | Ch. 16 (Piping Drawings: single/double-line, isometrics, fittings) | Sections 3-5, Worked Examples 3-4 |
| French, Vierck & Foster, *Engineering Drawing and Graphic Technology* (14th ed.) | Ch. 17 (Piping Systems and Working Drawings) | Sections 3, 5 |
| ANSI/ISA-5.1-2009 (R2022) | Instrument bubbles, tag letters, signal lines, control valve symbols | Section 2, Worked Example 2 |
| ISO 10628-1 & ISO 10628-2 | BFD, PFD, and P&ID content hierarchy and graphical symbols | Section 1, Worked Example 1 |
| ASME Y32.2.3; ISO 6412-1 & ISO 6412-2 | Piping isometric axes, north arrow, elevation tags, skew hatching | Sections 3-4, Worked Examples 3-4 |
| ASME B31.3, B36.10M, B16.5, B16.9 | Pipe OD/wall schedules, pressure equation, flange classes, elbow take-outs | Sections 4-5, Worked Examples 4-5 |
| Moran, *Process Plant Layout and Piping Design* | Plot plans, ISBL/OSBL, pipe rack tiers, clearances, expansion loops | Section 6, Worked Example 6 |

### Figure Specifications (`Images/`)

All six figures are generated as `.webp` files in `Images/`:

| Filename | Section | Content & Drawing Specification |
|---|---|---|
| `ed-piping-01-pfd-vs-pid-hierarchy.webp` | Section 1.2 | Three-stage BFD, PFD, and P&ID hierarchy paired with six-field anatomy of P&ID line tag `6"-P-1001-B1A-H-ST` |
| `ed-piping-02-isa51-bubbles-and-valves.webp` | Section 2.3 | (a) ANSI/ISA-5.1 mounting bubbles (field, panel, auxiliary, DCS, PLC); (b) five signal line types; (c) gate, globe, ball, butterfly, check, FC control valve, and PSV symbols |
| `ed-piping-03-isometric-conventions-and-fittings.webp` | Section 3.2 | Piping isometric routing from Nozzle `N1` (`EL +102500`) to `EL +104900` with 30-degree North arrow, shop dots, field weld `FW`, concentric/eccentric (`FOB`) reducers, and spectacle blind |
| `ed-piping-04-rolling-offset-3d-geometry.webp` | Section 4.1 | 3D isometric bounding box for `Run = 1200 mm`, `Roll = 900 mm`, `Rise = 1500 mm`, horizontal diagonal $H = 1500\text{ mm}$, true travel $T = 2121\text{ mm}$, and vertical-plane hatching |
| `ed-piping-05-pipe-schedule-and-flanges.webp` | Section 5.2 | (a) Fixed `114.3 mm` OD cross-sections for `NPS 4` Sch 40 vs. Sch 80; (b) ASME B16.5 Weld Neck flange length $Y$ and ASME B16.9 $90^\circ$ LR elbow take-out $A = 1.5D$ |
| `ed-piping-06-plant-plot-plan-and-pipe-rack.webp` | Section 6.2 | (a) ISBL unit plot plan with main pipe rack, aligned pump row, knockout drum, and exchanger tube-pull clearance; (b) multi-tier pipe rack elevation showing 4.6 m roadway headroom, tier order, and 25% spare space |
