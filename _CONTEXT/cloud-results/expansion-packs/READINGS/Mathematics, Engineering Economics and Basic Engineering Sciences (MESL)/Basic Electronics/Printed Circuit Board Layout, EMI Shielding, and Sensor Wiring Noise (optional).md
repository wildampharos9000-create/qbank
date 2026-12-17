---
type: reading-pack
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Basic Electronics
topic: "Printed Circuit Board Layout, EMI Shielding, and Sensor Wiring Noise (optional)"
needs:
  - "[[Electronics & instrumentation devices]]"
subtopic:
  - "PCB stackup, trace sizing and return paths"
  - "Transmission lines, decoupling and mixed-signal layout"
  - "EMI coupling mechanisms and shielding effectiveness"
  - "Grounding topologies, ground loops and sensor wiring noise"
concepts:
  - FR-4 PCB stackup, copper weight (oz/ft^2), IPC-2221B trace current capacity and voltage drop
  - DC least-resistance vs high-frequency least-inductance return current paths and split-plane slot antennas
  - critical trace length, IPC-2141 surface microstrip characteristic impedance and reflection control
  - decoupling capacitor RLC model, self-resonant frequency (SRF), parallel anti-resonance and inductive droop
  - mixed-signal PCB spatial partitioning on a unified solid ground plane
  - common-impedance, capacitive (E-field), inductive (H-field) and radiated (far-field) EMI coupling
  - skin depth, shielding effectiveness (absorption, reflection, multiple reflections) and aperture slot leakage
  - single-point vs multipoint grounding, ground loops, 360-degree EMC glands and pigtail inductance
  - twisted-pair magnetic flux cancellation, Johnson-Nyquist thermal noise, CMRR error and RC low-pass filtering
sources:
  - "Henry W. Ott, Electromagnetic Compatibility Engineering (Wiley, 2009), Ch. 1-3, 6, 10-12, 16-17"
  - "Paul Horowitz & Winfield Hill, The Art of Electronics (3rd ed., Cambridge, 2015), Ch. 8 (pp. 474-478, 579-587)"
  - "Clayton R. Paul, Introduction to Electromagnetic Compatibility (2nd ed., Wiley, 2006), Ch. 1, 9-10"
  - "IPC-2221B, Generic Standard on Printed Board Design (2012), Sec. 6.2; IPC-2141, Design Guide for High-Speed Controlled Impedance Circuit Boards (1996)"
  - "IEEE Std 518-1982, Guide for the Installation of Electrical Equipment to Minimize Electrical Noise Inputs to Controllers from External Sources, Sec. 3, 6"
status: unread
board-subject: MESL
tags:
  - basic-electronics
  - reading-pack
  - optional
---

# Printed Circuit Board Layout, EMI Shielding, and Sensor Wiring Noise (optional)

> [!abstract] Overview
> - **Section 1** covers printed circuit board (PCB) construction, standard 4-layer stackups, IPC-2221B trace current sizing, and high-frequency return-current paths.
> - **Section 2** treats microstrip characteristic impedance, decoupling capacitor self-resonance, inductive rail droop, and mixed-signal PCB partitioning.
> - **Section 3** develops the four physical electromagnetic interference (EMI) coupling paths: common-impedance, capacitive, inductive, and radiated far-field coupling.
> - **Section 4** derives skin depth, metallic shielding effectiveness (absorption plus reflection), and aperture slot leakage in equipment enclosures.
> - **Section 5** explains safety versus signal grounding, ground-loop currents, single-point versus multipoint shield bonding, and pigtail inductance.
> - **Section 6** connects plant instrumentation from [[Electronics & instrumentation devices]] to twisted-pair cancellation, thermal noise floors, $4\text{-}20\text{ mA}$ loop immunity, and analog RC noise filtering.
> - **Section 7** and the **Board-Exam Solving Guide** provide folded self-checks and rapid calculation procedures, followed by **Appendices A to C**.

**Sources.** Henry W. Ott, *Electromagnetic Compatibility Engineering* (Wiley, 2009, cited as *Ott*); Paul Horowitz & Winfield Hill, *The Art of Electronics* (3rd ed., 2015, cited as *Horowitz & Hill*); Clayton R. Paul, *Introduction to Electromagnetic Compatibility* (2nd ed., 2006, cited as *Paul*); IPC-2221B (2012) and IPC-2141 (1996); IEEE Std 518-1982.

**How to read this pack.** Sections 1 through 6 each open with the physical hardware picture, present the governing circuit or field equation, and close with a worked calculation. Sections 1, 2, and 6 are directly applicable to mechatronics and plant instrumentation panels; Sections 3, 4, and 5 explain why real installations fail in electrically noisy machine rooms.

**Assumed background.** Basic DC and AC circuit analysis, op-amp common-mode rejection ratio (CMRR), thermocouples, Pt100 RTDs, and $4\text{-}20\text{ mA}$ transmitters from [[Electronics & instrumentation devices]].

## 1. Anatomy of a printed circuit board and return-current physics

Open the control housing of a variable-frequency drive (VFD), a CNC motion controller, or a boiler PLC input card, and you will see a rigid green fiberglass-epoxy plate (FR-4) covered with flat copper strips, tiny rectangular surface-mount resistors, and multi-pin integrated circuits. Those flat copper strips (traces) carry both power and millivolt sensor signals between components, while plated copper holes (vias) jump signals from one horizontal copper layer to another. If a power trace is etched too narrow, resistive heating lifts the copper foil off the fiberglass substrate; if a signal trace crosses a gap in the underlying ground copper, the board radiates radio-frequency noise and corrupts nearby analog readings *(Ott Ch. 16, pp. 623-638)*.

### 1.1 Layer stackups, copper weight, and trace sizing

A standard **printed circuit board (PCB)** bonds sheets of woven fiberglass impregnated with epoxy resin (**FR-4**, relative permittivity $\varepsilon_r \approx 4.2\text{ to }4.5$) between thin sheets of electrodeposited copper foil. Rather than quoting foil thickness directly in millimeters, board fabricators specify **copper weight** in ounces of copper spread evenly over one square foot ($\text{oz/ft}^2$) *(IPC-2221B, Sec. 6.2)*.

> [!info] Copper weight and trace thickness
> **Copper weight** is the mass of copper foil per square foot of PCB area. Standard signal and control boards use **$1\text{ oz/ft}^2$ copper**, which has a nominal thickness of $t = 35\ \mu\text{m}$ ($0.035\text{ mm}$ or $1.378\text{ mil}$, where $1\text{ mil} = 0.001\text{ in.} = 25.4\ \mu\text{m}$). High-current motor-driver and power-supply boards commonly step up to **$2\text{ oz/ft}^2$ copper** ($70\ \mu\text{m}$ or $2.756\text{ mil}$) to cut resistive heating in half.

A two-layer PCB has copper only on the top and bottom faces and leaves little room for an unbroken ground sheet. Industrial mixed-signal controllers almost always use at least a **4-layer stackup** (total thickness $1.6\text{ mm}$):

1. **Layer 1 (Top):** Components and high-speed or sensitive signal traces.
2. **Layer 2 (Inner 1):** Solid, unbroken **ground (GND) reference plane** spaced closely ($H \approx 0.20\text{ mm}$) below Layer 1.
3. **Layer 3 (Inner 2):** Power distribution plane ($+V_{CC}$ rails).
4. **Layer 4 (Bottom):** Low-speed routing and secondary components.

Current flowing through a narrow copper trace generates Joule heat $P = I^2 R$. To keep the board below the glass-transition temperature of FR-4 ($T_g \approx 130\text{ to }170\,{}^\circ\text{C}$) and limit thermal drift, **IPC-2221B** gives an empirical relation between steady DC current $I$ (A), allowable temperature rise $\Delta T$ (${}^\circ\text{C}$ above ambient), and trace cross-sectional area $A$ ($\text{mil}^2$) *(IPC-2221B, Sec. 6.2)*:

$$I = k\,(\Delta T)^{b}\,A^{c} \implies A = \left(\frac{I}{k\,(\Delta T)^{b}}\right)^{1/c}$$

where $b = 0.44$, $c = 0.725$, and $k = 0.048$ for **external (outer) layers** exposed to air convection, while $k = 0.024$ for **internal layers** trapped inside thermally insulating FR-4. Because $k_{\text{int}}$ is half of $k_{\text{ext}}$, an internal trace requires $(2)^{1/0.725} \approx 2.60$ times the cross-sectional area of an external trace for the same current and temperature rise. Once $A$ is known in $\text{mil}^2$, the required trace width is:

$$W_{\text{mil}} = \frac{A}{t_{\text{mil}}}, \qquad W_{\text{mm}} = 0.0254\,W_{\text{mil}}$$

> [!tip] Quick fact
> **IPC-2221B trace constants:** External layers use $k = 0.048$; internal layers use $k = 0.024$; both use $b = 0.44$ and $c = 0.725$. Standard $1\text{ oz}$ copper is $35\ \mu\text{m}$ ($1.378\text{ mil}$) thick. For the same current and $\Delta T$, an internal trace must be about $2.6\times$ wider than an external trace.

### 1.2 Return-current physics: DC resistance vs. high-frequency inductance

Every signal current leaving a driver pin must complete a closed loop back to the driver's ground pin. Students often assume return current spreads evenly across the entire ground plane, or always takes the straightest geometric line. That picture holds only at **DC and very low frequencies** (below a few kilohertz), where inductive reactance $\omega L$ is negligible compared to copper resistance $R$, so current follows the path of **least resistance** *(Ott Ch. 16, pp. 626-633)*.

Above roughly $50\text{ to }100\text{ kHz}$ (which includes all digital clock edges, microcontroller SPI/I2C buses, and VFD PWM switching edges), inductive reactance $\omega L$ completely dominates copper resistance. Current then follows the path of **least impedance**, which is the path of **minimum loop inductance**. Because loop inductance scales directly with the enclosed cross-sectional area between the forward trace and its return path, the high-frequency return current crowds tightly into the strip of the Layer 2 ground plane **directly underneath the signal trace** *(Ott Ch. 16, pp. 628-631)*.

If a designer cuts a slot or split in the ground plane directly beneath that signal trace, the return current cannot jump the air gap. It must detour around the end of the slot and inflates the current loop area. Because radiated magnetic-field emissions are proportional to loop area $A_{\text{loop}}$, a trace crossing a ground-plane split turns the board into a **slot antenna** and adds series inductance that rings on every switching edge.

![[pcb-emi-01-stackup-and-return-current.webp|480]]
*(a) Standard 4-layer FR-4 PCB stackup with tight $0.20\text{ mm}$ prepreg spacing between Layer 1 signals and the Layer 2 solid ground plane. (b) High-frequency return current hugging the trace on a solid plane versus detouring around a split-plane slot. Based on Ott Ch. 16, pp. 628-636.*

> [!tip] Quick fact
> **Return-current rule:** DC return current follows the path of **least resistance** (shortest straight line); high-frequency AC return current follows the path of **least inductance** (directly underneath the forward signal trace on the adjacent reference plane). Never route a signal trace across a split in its reference plane.

> [!example] Worked Example 1. IPC-2221B PCB power trace sizing and voltage drop *(Applied PCB design problem)*
> A $24\text{ V}$ DC pneumatic solenoid driver on a PCB draws a steady current of $I = 3.0\text{ A}$ along a $L = 120\text{ mm}$ trace etched in $1\text{ oz/ft}^2$ copper ($t = 35\ \mu\text{m} = 1.378\text{ mil}$). The ambient enclosure temperature is $25\,{}^\circ\text{C}$ and the maximum allowable trace temperature rise is $\Delta T = 10\,{}^\circ\text{C}$. (a) Find the minimum trace width in mils and millimeters for an **external** layer and for an **internal** layer. (b) For the external trace at its operating temperature of $35\,{}^\circ\text{C}$, calculate the trace DC resistance, voltage drop, and power dissipation ($\rho_{20} = 1.72 \times 10^{-8}\ \Omega\cdot\text{m}$, $\alpha_{\text{Cu}} = 0.00393\ /{}^\circ\text{C}$).
>
> **Basis.** IPC-2221B curve-fit constants ($k_{\text{ext}} = 0.048$, $k_{\text{int}} = 0.024$, $b = 0.44$, $c = 0.725$); linear copper resistivity model.
>
> **Step 1. External-layer cross-sectional area and width (part a)**
> $$A_{\text{ext}} = \left(\frac{I}{k_{\text{ext}}\,(\Delta T)^{0.44}}\right)^{1/0.725} = \left(\frac{3.0\text{ A}}{0.048\,(10\,{}^\circ\text{C})^{0.44}}\right)^{1.3793} = \left(\frac{3.0}{0.13218}\right)^{1.3793} = 74.16\text{ mil}^2$$
> $$W_{\text{ext}} = \frac{A_{\text{ext}}}{t_{\text{mil}}} = \frac{74.16\text{ mil}^2}{1.378\text{ mil}} = 53.82\text{ mil} = (53.82\text{ mil})(0.0254\text{ mm/mil}) = 1.367\text{ mm}$$
>
> **Step 2. Internal-layer cross-sectional area and width (part a)**
> $$A_{\text{int}} = \left(\frac{3.0\text{ A}}{0.024\,(10\,{}^\circ\text{C})^{0.44}}\right)^{1/0.725} = \left(\frac{3.0}{0.06609}\right)^{1.3793} = 192.93\text{ mil}^2$$
> $$W_{\text{int}} = \frac{192.93\text{ mil}^2}{1.378\text{ mil}} = 140.01\text{ mil} = (140.01\text{ mil})(0.0254\text{ mm/mil}) = 3.556\text{ mm}$$
>
> **Step 3. Copper resistivity at $35\,{}^\circ\text{C}$ and trace resistance (part b)**
> $$\rho_{35} = \rho_{20}\left[1 + \alpha_{\text{Cu}}(T - 20\,{}^\circ\text{C})\right] = (1.72 \times 10^{-8}\ \Omega\cdot\text{m})\left[1 + (0.00393\ /{}^\circ\text{C})(15\,{}^\circ\text{C})\right] = 1.8214 \times 10^{-8}\ \Omega\cdot\text{m}$$
> $$A_{\text{ext,SI}} = W_{\text{ext}}\,t = (1.367 \times 10^{-3}\text{ m})(35 \times 10^{-6}\text{ m}) = 4.784 \times 10^{-8}\text{ m}^2$$
> $$R = \frac{\rho_{35}\,L}{A_{\text{ext,SI}}} = \frac{(1.8214 \times 10^{-8}\ \Omega\cdot\text{m})(0.120\text{ m})}{4.784 \times 10^{-8}\text{ m}^2} = 0.04568\ \Omega = 45.68\text{ m}\Omega$$
>
> **Step 4. Voltage drop and resistive heating (part b)**
> $$V_{\text{drop}} = I R = (3.0\text{ A})(0.04568\ \Omega) = 0.1370\text{ V} = 137.0\text{ mV}$$
> $$P_{\text{loss}} = I^2 R = (3.0\text{ A})^2(0.04568\ \Omega) = 0.4111\text{ W} = 411.1\text{ mW}$$
>
> > [!success] Answer
> > (a) External trace: $W_{\text{ext}} = 53.8\text{ mil}$ ($1.37\text{ mm}$); internal trace: $W_{\text{int}} = 140.0\text{ mil}$ ($3.56\text{ mm}$). (b) $R = 45.7\text{ m}\Omega$, $V_{\text{drop}} = 137.0\text{ mV}$, $P_{\text{loss}} = 0.411\text{ W}$.

## 2. Transmission lines, decoupling capacitors, and mixed-signal PCB layout

A microcontroller driving a $10\text{ MHz}$ SPI clock to an external ADC does not output a smooth sine wave; its CMOS output transistors switch from $0\text{ V}$ to $3.3\text{ V}$ in $t_r = 1\text{ to }2\text{ ns}$. During that brief nanosecond transition, the chip pulls a sharp burst of current from its power pin while launching a fast electromagnetic step down the copper trace. Without a local ceramic capacitor millimeters from the power pin, the inductance of the power trace starves the chip and dips the supply rail; if the signal trace is too long for its rise time without impedance matching, the wave bounces off the far end and double-clocks the receiver *(Ott Ch. 11, pp. 423-456; Horowitz & Hill Ch. 8, pp. 582-586)*.

### 2.1 Critical trace length and microstrip characteristic impedance

A PCB trace behaves as a simple lumped wire only when the signal's transition (rise time $t_r$) is much longer than the round-trip propagation time along the trace. The physical wave speed on a surface trace (**microstrip**, copper on Layer 1 over an FR-4 dielectric and Layer 2 ground plane) is slowed by the **effective relative permittivity** $\varepsilon_{\text{eff}}$ (lower than FR-4's $\varepsilon_r$ because part of the electric field travels in air above the trace):

$$\varepsilon_{\text{eff}} \approx \frac{\varepsilon_r + 1}{2} + \frac{\varepsilon_r - 1}{2\sqrt{1 + 12 H / W}}, \qquad v_p = \frac{c}{\sqrt{\varepsilon_{\text{eff}}}}$$

where $c = 3.0 \times 10^8\text{ m/s}$, $H$ is the dielectric thickness between the trace and ground plane, and $W$ is the trace width. A widely used engineering threshold (the **one-sixth rise-time rule**) states that a trace must be treated as a **transmission line** with controlled impedance whenever its physical length $L$ exceeds *(Paul Ch. 9, pp. 575-580)*:

$$L_{\text{crit}} = \frac{v_p\,t_r}{6}$$

For an outer-layer surface microstrip with $0.1 < W/H < 2.0$, **IPC-2141** estimates the **characteristic impedance** $Z_0$ ($\Omega$) from the trace geometry *(IPC-2141, Sec. 4.2)*:

$$Z_0 = \frac{87}{\sqrt{\varepsilon_r + 1.41}}\,\ln\!\left(\frac{5.98\,H}{0.8\,W + t}\right)$$

Most RF, clock, and high-speed single-ended digital interfaces target $Z_0 = 50\ \Omega$, which on standard FR-4 ($\varepsilon_r \approx 4.3$) occurs near $W / H \approx 1.7\text{ to }1.9$.

> [!info] Characteristic impedance ($Z_0$)
> **Characteristic impedance** is the ratio of voltage to current of a single traveling electromagnetic wave moving along a uniform transmission line, determined strictly by its cross-sectional geometry and dielectric permittivity ($Z_0 = \sqrt{L'/C'}$), not by its length. Matching the source or load impedance to $Z_0$ absorbs the arriving wave and eliminates signal reflections.

### 2.2 Decoupling capacitors, self-resonance, and inductive rail droop

A real surface-mount **multilayer ceramic capacitor (MLCC)** is not a pure capacitance $C$. Its metallic end-caps, internal plates, solder pads, and PCB vias add **equivalent series resistance (ESR)** and **equivalent series inductance (ESL)**. Together they form a series RLC network *(Ott Ch. 11, pp. 429-441)*:

$$Z(f) = \text{ESR} + j\left(2\pi f\,L_{\text{ESL}} - \frac{1}{2\pi f\,C}\right)$$

At low frequencies, the capacitive term dominates and $|Z|$ falls with frequency. At the **self-resonant frequency (SRF)**, the inductive and capacitive reactances cancel, leaving a minimum impedance equal to $\text{ESR}$:

$$f_{\text{SRF}} = \frac{1}{2\pi\sqrt{L_{\text{ESL}}\,C}}$$

Above $f_{\text{SRF}}$, the capacitor behaves as an **inductor**, and its impedance climbs with frequency. Connecting two dissimilar capacitors in parallel (such as $100\text{ nF}$ and $1\text{ nF}$) lowers impedance at high frequency, but creates a **parallel anti-resonance peak** between their two SRFs where the inductive branch of the larger capacitor resonates with the capacitive branch of the smaller capacitor.

During a digital switching edge of current step $\Delta I$ over rise time $\Delta t$, any unbypassed loop inductance $L_{\text{loop}}$ between the IC power pin and its decoupling capacitor produces a transient supply **voltage droop** (or **ground bounce** on the return pin):

$$\Delta V = L_{\text{loop}}\,\frac{\Delta I}{\Delta t}$$

Placing a $100\text{ nF}$ ceramic decoupling capacitor directly adjacent to each IC power pin with short, wide traces and vias straight to the Layer 2 ground plane keeps $L_{\text{loop}} \approx 1\text{ to }2\text{ nH}$, cutting rail bounce by an order of magnitude compared to a long routed power trace.

> [!tip] Quick fact
> **Decoupling placement rule:** A capacitor's effectiveness above $10\text{ MHz}$ is governed by its **loop inductance (ESL + via + trace)**, not by its microfarad rating. Put the $100\text{ nF}$ ceramic capacitor right at the IC power and ground pins with short vias to the solid planes.

### 2.3 Mixed-signal PCB partitioning and Kelvin sensing

Mechanical instrumentation boards almost always combine microvolt-level analog circuits (thermocouple amplifiers, Wheatstone strain bridges, and op-amp filters from [[Electronics & instrumentation devices]]) on the same PCB as noisy digital microcontrollers, switching regulators, and relay coil drivers. A persistent myth advises sawing the Layer 2 ground plane into separate "AGND" and "DGND" copper islands joined by a thin bridge or ferrite bead. Unless every single trace between the analog and digital halves crosses strictly over that bridge, splitting the plane creates the exact slot-antenna problem shown in Section 1.2 *(Ott Ch. 17, pp. 673-695)*.

The reliable method is **spatial partitioning over one unified solid ground plane**:

- Group all sensitive analog sensors, instrumentation amplifiers, and reference voltage chips on one side of the board, and place digital processors, crystals, switching DC-DC converters, and solenoid drivers on the opposite side.
- Place the mixed-signal **ADC** right on the boundary between the two zones, tying both its AGND and DGND pins directly to the single solid ground plane underneath.
- Never route a digital clock, PWM line, or switching power trace through the analog zone. Because high-frequency digital return currents stay directly under their own traces on the solid plane, they never wander into the analog section.
- For high-impedance op-amp inputs (such as photodiode or pH probes), surround the input node with a driven **guard ring** at the same potential to intercept surface leakage currents across the FR-4 solder mask. For low-resistance sensors (Pt100 RTDs or shunt resistors), use **4-wire Kelvin connections** so excitation current never shares the sense-voltage pads.

![[pcb-emi-02-decoupling-impedance-and-partitioning.webp|480]]
*(a) Impedance $|Z(f)|$ of real $100\text{ nF}$ and $1\text{ nF}$ MLCC decoupling capacitors showing self-resonant frequencies (SRF) and the parallel anti-resonance peak. (b) Mixed-signal PCB spatial partitioning over a single unbroken ground plane. Based on Ott Ch. 11, pp. 435-445 and Ch. 17, pp. 678-690.*

> [!example] Worked Example 2. Microstrip impedance, critical length, decoupling SRF, and rail droop *(Applied PCB signal-integrity problem)*
> A 4-layer FR-4 PCB ($\varepsilon_r = 4.3$) has a top-layer clock trace of width $W = 0.35\text{ mm}$ and $1\text{ oz}$ copper thickness $t = 0.035\text{ mm}$ routed $H = 0.20\text{ mm}$ above a solid ground plane. The driver rise time is $t_r = 1.5\text{ ns}$. (a) Estimate the microstrip characteristic impedance $Z_0$ and the critical transmission-line length $L_{\text{crit}}$. (b) A $100\text{ nF}$ decoupling capacitor with mounted inductance $L_{\text{ESL}} = 1.5\text{ nH}$ bypasses the driver; find its self-resonant frequency $f_{\text{SRF}}$. (c) If the driver draws a switching transient of $\Delta I = 0.8\text{ A}$ in $\Delta t = 2.0\text{ ns}$, compare the supply voltage droop for a tight local decoupling loop ($L_{\text{loop}} = 1.5\text{ nH}$) against a distant capacitor loop ($L_{\text{loop}} = 15\text{ nH}$).
>
> **Basis.** IPC-2141 surface microstrip approximation ($W/H = 0.35/0.20 = 1.75$, within $0.1 < W/H < 2.0$); $1/6$ rise-time rule; lumped inductive droop $\Delta V = L\,\Delta I / \Delta t$.
>
> **Step 1. Microstrip characteristic impedance $Z_0$ (part a)**
> $$Z_0 = \frac{87}{\sqrt{\varepsilon_r + 1.41}}\,\ln\!\left(\frac{5.98\,H}{0.8\,W + t}\right) = \frac{87}{\sqrt{4.3 + 1.41}}\,\ln\!\left(\frac{5.98(0.20\text{ mm})}{0.8(0.35\text{ mm}) + 0.035\text{ mm}}\right)$$
> $$Z_0 = \frac{87}{2.3896}\,\ln\!\left(\frac{1.196}{0.315}\right) = (36.408)\,\ln(3.7968) = (36.408)(1.3342) = 48.57\ \Omega$$
>
> **Step 2. Effective permittivity, wave speed, and critical length (part a)**
> $$\varepsilon_{\text{eff}} = \frac{4.3 + 1}{2} + \frac{4.3 - 1}{2\sqrt{1 + 12(0.20/0.35)}} = 2.65 + \frac{1.65}{\sqrt{7.8571}} = 2.65 + 0.5886 = 3.239$$
> $$v_p = \frac{3.0 \times 10^8\text{ m/s}}{\sqrt{3.239}} = 1.667 \times 10^8\text{ m/s}$$
> $$L_{\text{crit}} = \frac{v_p\,t_r}{6} = \frac{(1.667 \times 10^8\text{ m/s})(1.5 \times 10^{-9}\text{ s})}{6} = 0.04168\text{ m} = 41.7\text{ mm}$$
>
> **Step 3. Decoupling capacitor self-resonant frequency (part b)**
> $$f_{\text{SRF}} = \frac{1}{2\pi\sqrt{L_{\text{ESL}}\,C}} = \frac{1}{2\pi\sqrt{(1.5 \times 10^{-9}\text{ H})(100 \times 10^{-9}\text{ F})}} = \frac{1}{2\pi(1.2247 \times 10^{-8}\text{ s})} = 12.99\text{ MHz}$$
>
> **Step 4. Inductive rail droop comparison (part c)**
> $$\Delta V_{\text{tight}} = L_{\text{tight}}\,\frac{\Delta I}{\Delta t} = (1.5 \times 10^{-9}\text{ H})\left(\frac{0.8\text{ A}}{2.0 \times 10^{-9}\text{ s}}\right) = 0.600\text{ V}$$
> $$\Delta V_{\text{poor}} = L_{\text{poor}}\,\frac{\Delta I}{\Delta t} = (15 \times 10^{-9}\text{ H})\left(\frac{0.8\text{ A}}{2.0 \times 10^{-9}\text{ s}}\right) = 6.00\text{ V} \quad (\text{exceeds a }3.3\text{ V or }5\text{ V rail})$$
>
> > [!success] Answer
> > (a) $Z_0 = 48.6\ \Omega$ (within $3\%$ of $50\ \Omega$), $L_{\text{crit}} = 41.7\text{ mm}$; (b) $f_{\text{SRF}} = 13.0\text{ MHz}$; (c) $\Delta V_{\text{tight}} = 0.60\text{ V}$ versus $\Delta V_{\text{poor}} = 6.00\text{ V}$.

## 3. Electromagnetic interference (EMI) mechanisms and coupling paths

Step inside a plant electrical room where a $480\text{ V}$ variable-frequency drive (VFD) runs a chilled-water pump right beside a PLC instrumentation panel. Every time the VFD's IGBT bridge switches at $10\text{ kHz}$, sharp voltage steps ($dV/dt > 1000\text{ V}/\mu\text{s}$) and heavy motor current pulses ($dI/dt$) flood the surrounding space with electric and magnetic fields. Even with no broken wires, a nearby pressure transmitter or thermocouple reading begins to jump erratically because unwanted electromagnetic energy has found a coupling path into the sensor circuit *(Ott Ch. 1, pp. 1-15, Ch. 2, pp. 42-65; IEEE Std 518-1982, Sec. 3)*.

### 3.1 The three-element EMI model

> [!info] Electromagnetic Compatibility (EMC) and EMI
> **Electromagnetic interference (EMI)** is any unwanted electrical or electromagnetic disturbance that degrades the performance of a circuit or instrument. **Electromagnetic compatibility (EMC)** is the ability of equipment to operate reliably in its intended electromagnetic environment without emitting intolerable interference to other devices.

Every EMI problem requires exactly three elements: a **source** (aggressor: VFD, relay coil, brushed DC motor, switching power supply, electrostatic discharge), a **coupling path**, and a **victim** (receptor: thermocouple input, op-amp front end, microcontroller reset pin) *(Paul Ch. 1, pp. 5-12)*. Eliminating or attenuating any single element solves the problem. In practice, noise travels along four distinct physical coupling paths:

| Coupling mechanism | Driving physics | Governing noise equation | Primary mitigation |
|---|---|---|---|
| **Common-impedance (conductive)** | Shared return wire or ground bus impedance $Z_g$ | $V_N = I_{\text{noise}}\,Z_g$ | Separate power and signal returns; solid ground plane |
| **Capacitive (electric field)** | Mutual stray capacitance $C_{12}$ driven by high $dV/dt$ | $V_N = 2\pi f\,R\,C_{12}\,V_1$ (when $R \ll X_{C12}$) | Grounded electrostatic shield; lower victim $R$; increase spacing |
| **Inductive (magnetic field)** | Mutual inductance $M$ driven by high $dI/dt$ | $V_N = M\,\frac{dI_1}{dt} = 2\pi f\,M\,I_1 = \omega B A \cos\theta$ | Twisted-pair wire; shrink loop area $A$; increase spacing |
| **Radiated (far-field wave)** | Propagating EM wave at $r > \lambda / (2\pi)$ | $E / H = Z_0 = 377\ \Omega$ | Metallic enclosure shielding; cable filtering; ferrite chokes |

### 3.2 Capacitive vs. inductive coupling and the near-field boundary

**Capacitive coupling** acts like an invisible tiny capacitor $C_{12}$ (often $10\text{ to }100\text{ pF}$ per meter of parallel cable run) connecting a high-voltage aggressor wire ($V_1$) to a sensitive sensor wire of impedance $R$ to ground. In the common **low-impedance victim regime** where $R \ll \frac{1}{2\pi f(C_{12} + C_{2G})}$, the capacitive divider simplifies to *(Ott Ch. 2, pp. 44-49)*:

$$V_N = j\omega R C_{12} V_1 \implies |V_N| = 2\pi f\,R\,C_{12}\,V_1$$

Notice that capacitive pickup is directly proportional to **victim circuit resistance $R$**. High-impedance sensors (such as piezoelectric accelerometers or $100\text{ k}\Omega$ bridge circuits) are far more vulnerable to electric-field pickup than low-impedance thermocouples or $4\text{-}20\text{ mA}$ loops.

**Inductive coupling** follows Faraday's law: a time-varying current $I_1$ in a power cable produces an alternating magnetic flux $B$ that threads the loop area $A$ of a nearby sensor pair and induces a **series** noise voltage inside the signal loop *(Ott Ch. 2, pp. 50-56)*:

$$V_N = M\,\frac{dI_1}{dt} = 2\pi f\,M\,I_1 = 2\pi f\,B A \cos\theta$$

Unlike capacitive noise, inductive noise injects a voltage in series with the wire regardless of whether the victim impedance is high or low. A thin aluminum foil shield bonded at one end blocks electric fields completely, yet lets low-frequency ($60\text{ Hz}$) magnetic fields pass right through.

Whether a field is treated as separate electric ($E$) and magnetic ($H$) near fields or as a unified plane wave depends on the **near-field to far-field boundary**:

$$r_{\text{ff}} = \frac{\lambda}{2\pi} = \frac{c}{2\pi f}$$

- For $r < \lambda / (2\pi)$ (**near field**): a high-voltage, low-current source produces a high wave impedance ($Z_w = E/H \gg 377\ \Omega$, electric-field dominated), whereas a high-current, low-voltage loop produces a low wave impedance ($Z_w \ll 377\ \Omega$, magnetic-field dominated).
- For $r > \lambda / (2\pi)$ (**far field**): the wave impedance converges to the intrinsic impedance of free space, $Z_0 = \sqrt{\mu_0 / \varepsilon_0} \approx 377\ \Omega$ *(Ott Ch. 6, pp. 241-246)*.

![[pcb-emi-03-emi-coupling-mechanisms.webp|480]]
*The four EMI coupling mechanisms: (a) common-impedance shared ground $Z_g$, (b) capacitive coupling via $C_{12}$, (c) inductive magnetic-flux coupling via $M$, and (d) wave impedance $Z_w = E/H$ converging to $377\ \Omega$ past the near-field/far-field boundary $r = \lambda / (2\pi)$. Based on Ott Ch. 2, pp. 44-56 and Ch. 6, p. 243.*

> [!tip] Quick fact
> **Near-field vs. far-field boundary:** $r = \lambda / (2\pi) = c / (2\pi f)$. At $60\text{ Hz}$ or $10\text{ kHz}$ inside any building, every cable is deep inside the **near field**; at $100\text{ MHz}$ FM/digital harmonics, the far field begins at just $0.48\text{ m}$.

> [!example] Worked Example 3. Capacitive and inductive noise on an unshielded sensor wire *(Applied plant EMI problem)*
> An unshielded sensor wire with input impedance $R = 10\text{ k}\Omega$ to ground runs parallel to a motor feeder for $L = 5.0\text{ m}$ inside a cable tray. (a) A $10\text{ kHz}$ VFD switching component of $V_1 = 240\text{ V}_{\text{rms}}$ couples through a mutual capacitance of $C_{12} = 25\text{ pF}$; verify the low-impedance regime and compute the capacitively coupled noise voltage $V_{N,\text{cap}}$. (b) The feeder also carries $I_1 = 15\text{ A}_{\text{rms}}$ at $60\text{ Hz}$ with a mutual inductance of $0.8\ \mu\text{H/m}$ over the $5.0\text{ m}$ run; find the inductively coupled noise voltage $V_{N,\text{ind}}$. (c) Compute the near-field to far-field boundary $r_{\text{ff}}$ at $10\text{ kHz}$ and at $100\text{ MHz}$.
>
> **Basis.** Lumped near-field capacitive and inductive coupling models (Ott Ch. 2); $c = 3.0 \times 10^8\text{ m/s}$.
>
> **Step 1. Check low-impedance regime and compute capacitive noise (part a)**
> $$X_{C12} = \frac{1}{2\pi f\,C_{12}} = \frac{1}{2\pi(10 \times 10^3\text{ Hz})(25 \times 10^{-12}\text{ F})} = 636.6\text{ k}\Omega \gg R = 10\text{ k}\Omega$$
> Because $R \ll X_{C12}$, the linear approximation holds cleanly:
> $$V_{N,\text{cap}} = 2\pi f\,R\,C_{12}\,V_1 = 2\pi(10 \times 10^3\text{ Hz})(10 \times 10^3\ \Omega)(25 \times 10^{-12}\text{ F})(240\text{ V}) = 3.770\text{ V}_{\text{rms}}$$
>
> **Step 2. Inductive magnetic-field noise at $60\text{ Hz}$ (part b)**
> $$M_{\text{tot}} = (0.8\ \mu\text{H/m})(5.0\text{ m}) = 4.0\ \mu\text{H} = 4.0 \times 10^{-6}\text{ H}$$
> $$V_{N,\text{ind}} = 2\pi f\,M_{\text{tot}}\,I_1 = 2\pi(60\text{ Hz})(4.0 \times 10^{-6}\text{ H})(15\text{ A}) = 0.02262\text{ V}_{\text{rms}} = 22.62\text{ mV}_{\text{rms}}$$
>
> **Step 3. Near-field / far-field boundary (part c)**
> $$r_{\text{ff}}(10\text{ kHz}) = \frac{3.0 \times 10^8\text{ m/s}}{2\pi(10 \times 10^3\text{ Hz})} = 4775\text{ m} = 4.77\text{ km}$$
> $$r_{\text{ff}}(100\text{ MHz}) = \frac{3.0 \times 10^8\text{ m/s}}{2\pi(100 \times 10^6\text{ Hz})} = 0.477\text{ m}$$
>
> > [!success] Answer
> > (a) $V_{N,\text{cap}} = 3.77\text{ V}_{\text{rms}}$ (severe enough to saturate an instrumentation amplifier); (b) $V_{N,\text{ind}} = 22.6\text{ mV}_{\text{rms}}$ (comparable to a full-scale Type K thermocouple EMF); (c) $r_{\text{ff}} = 4.77\text{ km}$ at $10\text{ kHz}$ and $0.477\text{ m}$ at $100\text{ MHz}$.

## 4. EMI shielding theory, skin depth, and enclosure apertures

A stamped aluminum or galvanized-steel control cabinet surrounds sensitive electronics with a conductive metal shell to block external radio-frequency fields and contain internal switching noise. In theory, a solid $1\text{ mm}$ aluminum box provides hundreds of decibels of attenuation at megahertz frequencies. In practice, technicians drill cable holes, stamp long ventilation louvers, and leave painted hinge seams with no conductive gasket. A single unbonded $15\text{ cm}$ seam forms a slot antenna that leaks RF directly into the box, reducing a $400\text{ dB}$ metal wall to barely $20\text{ dB}$ of real shielding *(Ott Ch. 6, pp. 238-285; Paul Ch. 10, pp. 713-745)*.

### 4.1 Skin depth and metallic shielding effectiveness

When an alternating electromagnetic wave strikes a conductive barrier of thickness $t$, conductivity $\sigma$, and permeability $\mu = \mu_0 \mu_r$, induced eddy currents oppose the penetrating field and force both the current and the field to decay exponentially inside the metal. The characteristic decay distance is the **skin depth** $\delta$:

> [!info] Skin depth ($\delta$)
> **Skin depth** is the penetration depth inside a conductor at which an alternating current density or electromagnetic field falls to $1/e \approx 36.8\%$ of its surface value (a loss of $8.686\text{ dB}$).
>
> Formula: $\delta = \frac{1}{\sqrt{\pi f \mu \sigma}}$
>
> Units: meters ($\text{m}$), commonly expressed in $\text{mm}$ or $\mu\text{m}$.
>
> Example: For annealed copper ($\sigma = 5.8 \times 10^7\text{ S/m}$, $\mu_r = 1$), $\delta_{\text{Cu}} \approx 8.53\text{ mm}$ at $60\text{ Hz}$, $66.1\ \mu\text{m}$ at $1\text{ MHz}$, and $6.61\ \mu\text{m}$ at $100\text{ MHz}$.
>
> *(Ott Ch. 6, pp. 247-249; Paul Ch. 10, pp. 716-718)*

The total **shielding effectiveness (SE)** of a solid conductive barrier in decibels is the sum of three terms *(Ott Ch. 6, pp. 246-258; Paul Ch. 10, pp. 720-732)*:

$$\text{SE} = A + R + B \quad (\text{dB})$$

1. **Absorption loss ($A$):** Energy converted to heat as the wave decays through thickness $t$:
   $$A = 20\log_{10}\!\left(e^{t/\delta}\right) = 8.686\,\frac{t}{\delta} \quad (\text{dB})$$
   Equivalently, referencing relative conductivity $\sigma_r = \sigma / \sigma_{\text{Cu}}$ (copper $\sigma_r = 1.0$, aluminum $\sigma_r \approx 0.61$, mild steel $\sigma_r \approx 0.10$) with $t_{\text{mm}}$ in millimeters and $f_{\text{MHz}}$ in megahertz:
   $$A = 131.4\,t_{\text{mm}}\sqrt{f_{\text{MHz}}\,\mu_r\,\sigma_r} \quad (\text{dB})$$
2. **Reflection loss ($R$):** Energy reflected at the air-to-metal impedance mismatch. For a **far-field plane wave** ($Z_w = 377\ \Omega$) striking a conductor:
   $$R_p = 168 - 10\log_{10}\!\left(\frac{f_{\text{Hz}}\,\mu_r}{\sigma_r}\right) \quad (\text{dB})$$
   Electric near fields ($Z_w \gg 377\ \Omega$) experience even higher reflection loss because the mismatch to a low-impedance metal is huge. Low-frequency **magnetic near fields** ($Z_w \ll 377\ \Omega$) have very small reflection loss, so shielding $60\text{ Hz}$ transformers or busbars requires thick **ferromagnetic** material (cold-rolled steel, $\mu_r \approx 200\text{ to }1000$, or mu-metal, $\mu_r > 10\,000$) to boost absorption $A$ and divert flux through a low-reluctance path.
3. **Multiple-reflection correction ($B$):** Accounts for internal re-reflections inside electrically thin shields ($t < \delta$). Whenever $A \ge 15\text{ dB}$, the re-reflected wave is negligible and **$B \approx 0\text{ dB}$**.

> [!tip] Quick fact
> **Material choice for shielding:** High-conductivity **copper or aluminum** excels against electric fields and high-frequency RF (high reflection loss $R$). Low-frequency **magnetic fields** ($50/60\text{ Hz}$) have poor reflection loss and require **high-permeability steel or mu-metal** ($\mu_r \gg 1$).

### 4.2 Enclosure apertures, seams, and ventilation holes

In real cabinets, **apertures** (door seams, display cutouts, vent slots, unshielded cable penetrations) almost always limit shielding effectiveness long before the metal wall thickness does. Leakage through an opening depends on its **longest linear dimension $l$**, not its total open area. For a narrow slot of length $l \ll \lambda / 2$, the worst-case shielding effectiveness is *(Ott Ch. 6, pp. 270-276)*:

$$\text{SE}_{\text{slot}} \approx 20\log_{10}\!\left(\frac{\lambda}{2\,l}\right) \quad (\text{dB})$$

- At $l = \lambda / 2$, the slot resonates as a half-wave slot antenna and $\text{SE}_{\text{slot}} = 0\text{ dB}$ (zero shielding).
- Keeping $l \le \lambda / 20$ guarantees at least $20\log_{10}(10) = 20\text{ dB}$ of shielding across the seam.
- Replacing one long rectangular louver with a **honeycomb or perforated grid of $N$ small round holes** of diameter $d$ preserves airflow while raising shielding by tens of decibels (for $N$ holes, shielding degrades by only $20\log_{10}\sqrt{N} = 10\log_{10} N$ compared to a single tiny hole).
- Painted cabinet doors must have bare-metal contact strips or **conductive EMI gaskets** (beryllium-copper fingerstock or conductive elastomer) along the perimeter so fasteners and seams never form long unbonded slots.

![[pcb-emi-04-skin-depth-and-shielding-effectiveness.webp|480]]
*(a) Skin depth $\delta$ versus frequency for aluminum, copper, and mild steel showing how ferromagnetic permeability shrinks $\delta$ at low frequencies. (b) Plane-wave shielding effectiveness $\text{SE} = A + R_p$ for $1.0\text{ mm}$ aluminum and steel panels, marking Worked Example 4. Computed from Ott Ch. 6, pp. 247-255.*

> [!example] Worked Example 4. Skin depth, metallic shielding effectiveness, and maximum slot length *(Applied EMC enclosure problem)*
> An industrial controller sits inside a $t = 1.0\text{ mm}$ thick aluminum enclosure ($\sigma_{\text{Al}} = 3.54 \times 10^7\text{ S/m}$, $\sigma_r = 0.610$, $\mu_r = 1$). (a) Calculate the skin depth $\delta$, absorption loss $A$, plane-wave reflection loss $R_p$, and total shielding effectiveness $\text{SE}$ of the solid aluminum wall at $f = 10\text{ MHz}$. (b) If the enclosure must still provide at least $20\text{ dB}$ of shielding against $100\text{ MHz}$ radiated emissions, find the maximum allowable length $l_{\max}$ of any unbonded door seam or vent slot.
>
> **Basis.** Plane-wave shielding model (Ott Ch. 6, pp. 247-255); $\mu_0 = 4\pi \times 10^{-7}\text{ H/m}$, $c = 3.0 \times 10^8\text{ m/s}$.
>
> **Step 1. Skin depth of aluminum at $10\text{ MHz}$ (part a)**
> $$\delta = \frac{1}{\sqrt{\pi f \mu_0 \mu_r \sigma_{\text{Al}}}} = \frac{1}{\sqrt{\pi(10 \times 10^6\text{ Hz})(4\pi \times 10^{-7}\text{ H/m})(1)(3.54 \times 10^7\text{ S/m})}}$$
> $$\delta = \frac{1}{\sqrt{1.3974 \times 10^9\text{ m}^{-2}}} = 2.675 \times 10^{-5}\text{ m} = 26.75\ \mu\text{m}$$
>
> **Step 2. Absorption loss $A$ and reflection loss $R_p$ (part a)**
> $$A = 8.686\,\frac{t}{\delta} = 8.686\left(\frac{1.0 \times 10^{-3}\text{ m}}{2.675 \times 10^{-5}\text{ m}}\right) = 8.686(37.38) = 324.7\text{ dB}$$
> $$R_p = 168 - 10\log_{10}\!\left(\frac{f_{\text{Hz}}\,\mu_r}{\sigma_r}\right) = 168 - 10\log_{10}\!\left(\frac{(10 \times 10^6)(1)}{0.610}\right) = 168 - 10(7.2147) = 95.85\text{ dB}$$
>
> **Step 3. Total shielding effectiveness of the solid wall (part a)**
> Because $A = 324.7\text{ dB} \ge 15\text{ dB}$, the multiple-reflection term $B \approx 0\text{ dB}$:
> $$\text{SE} = A + R_p + B = 324.7\text{ dB} + 95.85\text{ dB} + 0 = 420.6\text{ dB}$$
>
> **Step 4. Maximum unbonded slot length at $100\text{ MHz}$ for $\text{SE}_{\text{slot}} \ge 20\text{ dB}$ (part b)**
> $$\lambda = \frac{c}{f} = \frac{3.0 \times 10^8\text{ m/s}}{100 \times 10^6\text{ Hz}} = 3.00\text{ m}$$
> $$20\log_{10}\!\left(\frac{\lambda}{2\,l_{\max}}\right) = 20\text{ dB} \implies \frac{\lambda}{2\,l_{\max}} = 10^{20/20} = 10 \implies l_{\max} = \frac{\lambda}{20} = \frac{3.00\text{ m}}{20} = 0.150\text{ m} = 150\text{ mm}$$
>
> > [!success] Answer
> > (a) $\delta = 26.8\ \mu\text{m}$, $A = 324.7\text{ dB}$, $R_p = 95.9\text{ dB}$, $\text{SE} = 420.6\text{ dB}$ (solid wall); (b) $l_{\max} = 150\text{ mm}$ ($15.0\text{ cm}$), illustrating that a single $15\text{ cm}$ gap overrides the $420\text{ dB}$ metal wall.

## 5. Grounding topologies, ground loops, and cable shield termination

Consider a Type K thermocouple mounted on a boiler economizer $30\text{ m}$ away from a control-room PLC rack. Both the boiler steel structure and the control-room panel are bonded to building earth for electrical safety. Because heavy plant motors and neutral return currents flow through the building steel and earth grid, the boiler ground and the control-room ground easily differ by $0.5\text{ to }2\text{ V}$ at $60\text{ Hz}$. If an installer ties the thermocouple cable shield to ground at **both** ends, that $1.2\text{ V}$ difference drives a $60\text{ Hz}$ **ground-loop current** right along the shield, inductively coupling hum straight into the millivolt sensor leads *(Ott Ch. 3, pp. 115-156; Horowitz & Hill Ch. 8, pp. 582-586)*.

### 5.1 Safety ground vs. signal ground and grounding topologies

Every plant engineer must distinguish two separate roles of "ground":

- **Protective Earth (PE / Safety Ground):** Low-impedance green or green-yellow bond connecting exposed metal frames and enclosures to earth so a live-wire fault trips the circuit breaker immediately rather than energizing the chassis. **Never disconnect or lift a safety ground (cheater plug) to fix an instrumentation noise problem.**
- **Signal Reference Ground (0 V common):** The return path and zero-volt reference for electronic circuits.

Three signal-grounding topologies match different frequency bands *(Ott Ch. 3, pp. 118-132)*:

1. **Single-point (star) grounding:** Every subsystem's ground return runs independently to one common reference point. No two circuits share a return impedance. That layout removes common-impedance coupling and low-frequency ground loops. Effective when all ground runs are electrically short ($L < \lambda / 20$, generally **$f < 1\text{ MHz}$**). Above $1\text{ MHz}$, long star wires become inductive antennas.
2. **Multipoint grounding:** Every circuit bonds via the shortest possible path to a low-impedance conductive ground plane or chassis. Required for **high-frequency digital and RF circuits ($f > 10\text{ MHz}$)** so return inductance stays minimal.
3. **Hybrid grounding:** Combines both regimes by bonding one end directly to ground and connecting the other end through a small capacitor ($10\text{ to }100\text{ nF}$), which blocks $60\text{ Hz}$ ground-loop hum as an open circuit while shunting RF noise to ground.

> [!tip] Quick fact
> **Frequency rule for grounding topology:** Use **single-point (star)** grounding below $1\text{ MHz}$ (analog sensors, audio, $60\text{ Hz}$ loops); use **multipoint** grounding to a solid plane above $10\text{ MHz}$ (digital PCBs, RF). Between $1\text{ and }10\text{ MHz}$, use multipoint if ground leads exceed $\lambda / 20$, or use **hybrid** capacitive bonding.

### 5.2 Cable shield termination and pigtail inductance

Where should a shielded cable's foil or braided shield connect to ground? The answer depends strictly on whether the threat is low-frequency hum or high-frequency RF *(Ott Ch. 2, pp. 66-85; IEEE Std 518-1982, Sec. 6.3)*:

- **Low-frequency analog sensor cables (thermocouples, RTDs, strain gauges, $4\text{-}20\text{ mA}$):** Bond the shield to ground at **one end only** (at the PLC/instrumentation cabinet end for a floating sensor, or at the sensor end if the sensor probe itself is grounded to the pipe). Insulate the floating end of the shield with heat-shrink tubing so it cannot accidentally touch the junction box and close a ground loop.
- **High-frequency / RF cables and VFD motor power cables:** Bond the braided shield at **both ends** directly to the metal enclosures using **$360^\circ$ circumferential EMC cable glands** or metal saddles. At megahertz frequencies, a shield grounded at only one end behaves like an open-ended quarter-wave stub antenna and fails completely.
- **Avoid shield pigtails at high frequency:** Twisting the cable braid into a thin $50\text{ mm}$ wire ("pigtail") to reach a terminal screw adds roughly $L \approx 1\text{ nH/mm} \times 50\text{ mm} = 50\text{ nH}$ of series inductance. At $100\text{ MHz}$, that short wire presents $X_L = 2\pi(100\text{ MHz})(50\text{ nH}) = 31.4\ \Omega$ of impedance and diverts RF noise into the cabinet instead of shunting it to the chassis.

![[pcb-emi-05-ground-loops-and-shield-termination.webp|480]]
*(a) Low-frequency analog sensor shield bonded at both ends (creating a $60\text{ Hz}$ ground loop) versus bonded at one end only (breaking the loop). (b) High-frequency shield termination comparing a high-inductance $50\text{ mm}$ pigtail against a $360^\circ$ EMC cable gland. Based on Ott Ch. 2, pp. 68-82 and IEEE Std 518-1982, Sec. 6.3.*

### 5.3 Quantifying ground-loop error through CMRR

From [[Electronics & instrumentation devices]] (Section 5.1), an instrumentation amplifier has differential gain $A_d$, common-mode gain $A_{cm}$, and **Common-Mode Rejection Ratio** $\text{CMRR} = A_d / A_{cm}$ (or $\text{CMRR}_{\text{dB}} = 20\log_{10}(A_d / A_{cm})$). When a ground-loop potential difference $V_{cm}$ appears on both input leads relative to the amplifier ground, the output error voltage and the equivalent **input-referred error voltage** are:

$$V_{\text{err,out}} = A_{cm}\,V_{cm} = \frac{A_d}{\text{CMRR}}\,V_{cm}, \qquad V_{\text{err,in}} = \frac{V_{\text{err,out}}}{A_d} = \frac{V_{cm}}{\text{CMRR}}$$

For a thermocouple of Seebeck sensitivity $S$ (from [[Electronics & instrumentation devices]], Section 8.2), that input-referred noise translates directly into a spurious temperature reading error $\Delta T_{\text{err}} = V_{\text{err,in}} / S$.

> [!example] Worked Example 5. Ground-loop temperature error on a Type K thermocouple *(Applied plant instrumentation problem, building on [[Electronics & instrumentation devices]])*
> A boiler-room Type K thermocouple (mean Seebeck sensitivity $S = 41\ \mu\text{V}/{}^\circ\text{C}$) feeds a control-room instrumentation amplifier set to differential gain $A_d = 100$ with $\text{CMRR}_{\text{dB}} = 80\text{ dB}$ at $60\text{ Hz}$. Because the cable shield and probe are inadvertently grounded at both ends, a $60\text{ Hz}$ ground potential difference of $V_{cm} = 1.2\text{ V}_{\text{rms}}$ appears at the amplifier inputs. (a) Calculate the linear CMRR, common-mode gain $A_{cm}$, output error voltage $V_{\text{err,out}}$, input-referred error voltage $V_{\text{err,in}}$, and resulting temperature reading error $\Delta T_{\text{err}}$. (b) If breaking the ground loop with single-point shield bonding reduces $V_{cm}$ to $20\text{ mV}_{\text{rms}}$, find the new temperature error.
>
> **Basis.** Instrumentation amplifier CMRR definition and Type K Seebeck sensitivity $S = 41\ \mu\text{V}/{}^\circ\text{C}$ from [[Electronics & instrumentation devices]], Sections 5.1 and 8.2.
>
> **Step 1. Linear CMRR and common-mode gain (part a)**
> $$\text{CMRR} = 10^{\text{CMRR}_{\text{dB}} / 20} = 10^{80 / 20} = 10^4 = 10\,000$$
> $$A_{cm} = \frac{A_d}{\text{CMRR}} = \frac{100}{10\,000} = 0.0100$$
>
> **Step 2. Output error, input-referred error, and temperature error (part a)**
> $$V_{\text{err,out}} = A_{cm}\,V_{cm} = (0.0100)(1.2\text{ V}_{\text{rms}}) = 0.0120\text{ V}_{\text{rms}} = 12.0\text{ mV}_{\text{rms}}$$
> $$V_{\text{err,in}} = \frac{V_{cm}}{\text{CMRR}} = \frac{1.2\text{ V}_{\text{rms}}}{10\,000} = 1.20 \times 10^{-4}\text{ V}_{\text{rms}} = 120.0\ \mu\text{V}_{\text{rms}}$$
> $$\Delta T_{\text{err}} = \frac{V_{\text{err,in}}}{S} = \frac{120.0\ \mu\text{V}}{41\ \mu\text{V}/{}^\circ\text{C}} = 2.93\,{}^\circ\text{C}$$
>
> **Step 3. Temperature error after breaking the ground loop (part b)**
> $$V_{\text{err,in,fixed}} = \frac{0.020\text{ V}_{\text{rms}}}{10\,000} = 2.00 \times 10^{-6}\text{ V}_{\text{rms}} = 2.00\ \mu\text{V}_{\text{rms}}$$
> $$\Delta T_{\text{err,fixed}} = \frac{2.00\ \mu\text{V}}{41\ \mu\text{V}/{}^\circ\text{C}} = 0.049\,{}^\circ\text{C}$$
>
> > [!success] Answer
> > (a) $\text{CMRR} = 10\,000$, $A_{cm} = 0.010$, $V_{\text{err,out}} = 12.0\text{ mV}_{\text{rms}}$, $V_{\text{err,in}} = 120\ \mu\text{V}_{\text{rms}}$, causing $\Delta T_{\text{err}} = 2.93\,{}^\circ\text{C}$ of $60\text{ Hz}$ temperature jitter. (b) Breaking the ground loop cuts the error to $\Delta T_{\text{err}} = 0.049\,{}^\circ\text{C}$.

## 6. Sensor wiring noise, twisted pairs, filtering, and industrial cable practices

Even after a PCB is well laid out and the control cabinet is properly shielded, field sensors still sit tens of meters away on hot pipes, pumps, and compressors. The cable run between the sensor and the PLC is the single longest antenna in the entire control loop. Keeping millivolt signals clean across a factory floor relies on four layered defenses: recognizing the physical thermal noise floor, twisting the signal pair, choosing differential or current-loop transmission, and placing an analog low-pass filter right ahead of the ADC *(Horowitz & Hill Ch. 8, pp. 474-478, 579-587; IEEE Std 518-1982, Sec. 6.4)*.

### 6.1 Intrinsic thermal noise vs. external interference

Even inside a perfectly shielded dark room with zero nearby motors, every resistor and resistive sensor generates random **Johnson-Nyquist thermal noise** caused by the thermal agitation of charge carriers *(Horowitz & Hill Ch. 8, pp. 474-475)*:

> [!info] Johnson-Nyquist thermal noise
> **Thermal (Johnson) noise** is the fundamental white noise voltage generated across any resistance $R$ at absolute temperature $T$ (K) over an effective measurement bandwidth $\Delta f$ (Hz).
>
> Formula: $v_{n,\text{rms}} = \sqrt{4\,k_B\,T\,R\,\Delta f}$
>
> Constants: Boltzmann constant $k_B = 1.380649 \times 10^{-23}\text{ J/K}$. At room temperature ($T = 300\text{ K}$), $4 k_B T = 1.657 \times 10^{-20}\text{ V}^2/(\Omega\cdot\text{Hz})$, so a $1\text{ k}\Omega$ resistor has a noise density of $4.07\text{ nV}/\sqrt{\text{Hz}}$.
>
> *(Horowitz & Hill Ch. 8, p. 474; Ott Ch. 8, pp. 329-332)*

Thermal noise sets the absolute floor of a sensor circuit (typically microvolts), whereas external plant interference ($60\text{ Hz}$ hum, VFD switching spikes, relay arcing) produces millivolts to volts. Narrowing the measurement bandwidth $\Delta f$ with a low-pass filter cuts both thermal noise (as $\sqrt{\Delta f}$) and out-of-band switching EMI simultaneously.

### 6.2 Twisted pairs, differential signaling, and 4-20 mA current loops

Twisting the signal wire and its return wire tightly together (**twisted pair**) is the simplest, most effective defense against low-frequency magnetic-field coupling. Because the two conductors trade positions every half-twist, a uniform external magnetic field $B$ induces equal and opposite voltages ($+e$ and $-e$) in adjacent loops so the net induced series EMF cancels *(Ott Ch. 2, pp. 54-56; IEEE Std 518-1982, Sec. 6.4)*.

Pairing a **twisted-pair cable** with a **differential receiver** (such as a 3-op-amp instrumentation amplifier) or a **$4\text{-}20\text{ mA}$ current-loop transmitter** (introduced in [[Electronics & instrumentation devices]], Section 8.1) adds a second layer of protection:

- **Differential signaling:** Any remaining electrostatic pickup couples nearly equally onto both twisted wires as a **common-mode voltage**, which the instrumentation amplifier rejects by its CMRR.
- **$4\text{-}20\text{ mA}$ current loop vs. $0\text{-}10\text{ V}$ voltage signal:** In a current loop, the transmitter regulates a fixed DC current regardless of cable series resistance, and the receiver reads the signal across a low-impedance burden resistor (typically $R_B = 250\ \Omega$, giving $1\text{-}5\text{ V}$). That low $250\ \Omega$ loop impedance cuts capacitive pickup by $40\times$ compared to a $10\text{ k}\Omega$ voltage input while preserving live-zero open-wire detection at $4\text{ mA}$.
- **Galvanic isolation:** When a sensor must sit at a hazardous or heavily fluctuating ground potential (such as a grounded thermocouple on a heated metal mold), an **isolated transmitter** or **optocoupler / transformer isolation amplifier** breaks the metallic DC path completely and withstands hundreds to thousands of volts of common-mode potential.

### 6.3 Analog RC filtering and IEEE Std 518 cable-tray separation

Process variables in mechanical engineering (boiler temperature, tank level, header pressure) change slowly, usually below $1\text{ to }10\text{ Hz}$. Placing a simple first-order **RC low-pass filter** directly at the instrumentation amplifier or ADC input passes the slow sensor signal untouched while severely attenuating $10\text{ to }20\text{ kHz}$ VFD switching noise and preventing high-frequency **aliasing** into the digital sample stream:

$$f_c = \frac{1}{2\pi R C}, \qquad |H(f)| = \frac{1}{\sqrt{1 + (f / f_c)^2}}, \qquad |H(f)|_{\text{dB}} = -20\log_{10}\!\sqrt{1 + (f / f_c)^2}$$

Above $f_c$, a first-order RC filter rolls off at **$-20\text{ dB/decade}$** (a factor of $10$ voltage reduction for every $10\times$ increase in frequency).

On the factory floor, **IEEE Std 518-1982** classifies plant wiring by noise susceptibility (Level 1 low-level analog sensors such as thermocouples and RTDs; Level 2 medium-level $4\text{-}20\text{ mA}$ and $24\text{ V}$ DC signals; Level 3 switching control circuits; Level 4 high-power $480\text{ V}$ AC motor feeders and VFD outputs) and enforces three physical installation rules *(IEEE Std 518-1982, Sec. 6.4)*:

1. **Never pull Level 1/2 sensor cables in the same conduit or tray compartment as Level 4 motor/VFD power feeders.** Maintain physical separation (typically $300\text{ mm}$ to $600\text{ mm}$ between open trays, or use grounded steel barrier dividers).
2. **Cross power cables at $90^\circ$:** When an instrumentation tray must cross a power feeder, cross strictly at right angles so $\cos 90^\circ = 0$ minimizes mutual magnetic flux linkage.
3. **Suppress inductive coils at the source:** Fit flyback diodes across DC relay/solenoid coils and RC snubbers or metal-oxide varistors (MOVs) across AC contactor coils so switching transients never enter the wiring harness in the first place *(Ott Ch. 7, pp. 302-318)*.

![[pcb-emi-06-twisted-pair-and-sensor-filtering.webp|480]]
*(a) Twisted-pair magnetic flux cancellation across alternating half-twists. (b) First-order RC low-pass filter magnitude response ($R = 10\text{ k}\Omega$, $C = 100\text{ nF}$, $f_c = 159.2\text{ Hz}$) passing a $5\text{ Hz}$ sensor signal while attenuating $20\text{ kHz}$ VFD noise by $42.0\text{ dB}$ (Worked Example 6).*

> [!tip] Quick fact
> **Plant wiring triage (IEEE Std 518):** (1) Twist sensor pairs to cancel magnetic fields; (2) shield and bond at one end only for low-frequency analog loops; (3) keep sensor trays separated from motor/VFD feeders and cross at **$90^\circ$**; (4) suppress relay and solenoid coils at the coil itself.

> [!example] Worked Example 6. Thermal noise floor and RC low-pass filter for VFD switching noise *(Applied sensor conditioning problem)*
> A precision temperature-bridge circuit has an equivalent source resistance of $R_{\text{src}} = 10\text{ k}\Omega$ at $T = 300\text{ K}$ ($27\,{}^\circ\text{C}$). (a) Compute its Johnson-Nyquist thermal noise spectral density (in $\text{nV}/\sqrt{\text{Hz}}$) and total rms thermal noise voltage over a $\Delta f = 10\text{ kHz}$ bandwidth. (b) A first-order RC low-pass filter with $R = 10\text{ k}\Omega$ and $C = 100\text{ nF}$ is placed ahead of the ADC. Find the $-3\text{ dB}$ cutoff frequency $f_c$, the signal attenuation at a $5\text{ Hz}$ process frequency, and the attenuation (in dB and linear ratio) of $20\text{ kHz}$ VFD switching interference.
>
> **Basis.** Johnson-Nyquist noise formula ($k_B = 1.380649 \times 10^{-23}\text{ J/K}$); first-order RC transfer magnitude $|H(f)| = 1 / \sqrt{1 + (f/f_c)^2}$.
>
> **Step 1. Thermal noise density and rms voltage over $10\text{ kHz}$ (part a)**
> $$e_n = \sqrt{4\,k_B\,T\,R_{\text{src}}} = \sqrt{4(1.380649 \times 10^{-23}\text{ J/K})(300\text{ K})(10 \times 10^3\ \Omega)} = 1.287 \times 10^{-8}\text{ V}/\sqrt{\text{Hz}} = 12.87\text{ nV}/\sqrt{\text{Hz}}$$
> $$v_{n,\text{rms}} = e_n\sqrt{\Delta f} = (12.87\text{ nV}/\sqrt{\text{Hz}})\sqrt{10 \times 10^3\text{ Hz}} = (12.87\text{ nV}/\sqrt{\text{Hz}})(100\ \sqrt{\text{Hz}}) = 1.287\ \mu\text{V}_{\text{rms}}$$
>
> **Step 2. RC filter cutoff frequency (part b)**
> $$f_c = \frac{1}{2\pi R C} = \frac{1}{2\pi(10 \times 10^3\ \Omega)(100 \times 10^{-9}\text{ F})} = 159.15\text{ Hz}$$
>
> **Step 3. Response at $5\text{ Hz}$ process signal and $20\text{ kHz}$ VFD noise (part b)**
> $$|H(5\text{ Hz})| = \frac{1}{\sqrt{1 + (5 / 159.15)^2}} = \frac{1}{\sqrt{1 + 0.000987}} = 0.99951 \quad (-0.0043\text{ dB}, \text{ only }0.05\%\text{ loss})$$
> $$|H(20\text{ kHz})| = \frac{1}{\sqrt{1 + (20\,000 / 159.15)^2}} = \frac{1}{\sqrt{1 + 15\,792}} = 0.007958$$
> $$|H(20\text{ kHz})|_{\text{dB}} = 20\log_{10}(0.007958) = -41.98\text{ dB} \quad \left(\frac{1}{0.007958} = 125.7\times\text{ voltage reduction}\right)$$
>
> > [!success] Answer
> > (a) $e_n = 12.9\text{ nV}/\sqrt{\text{Hz}}$, $v_{n,\text{rms}} = 1.29\ \mu\text{V}_{\text{rms}}$; (b) $f_c = 159.2\text{ Hz}$, passing $5\text{ Hz}$ with $0.05\%$ loss ($-0.004\text{ dB}$) while cutting $20\text{ kHz}$ VFD noise by $42.0\text{ dB}$ ($126\times$).

## 7. Self-checks

> [!question]- 1. Why must an internal PCB copper trace be roughly 2.6 times wider than an external trace carrying the exact same DC current for the same temperature rise?
> > [!success]- Answer
> > An external trace loses heat directly to ambient air by convection and radiation, whereas an internal trace is sandwiched inside thermally insulating FR-4 fiberglass. In IPC-2221B, this halves the thermal constant ($k_{\text{int}} = 0.024$ versus $k_{\text{ext}} = 0.048$), so required area scales by $(0.048 / 0.024)^{1/0.725} = 2^{1.379} \approx 2.60$.

> [!question]- 2. A designer splits the Layer 2 ground plane into separate "AGND" and "DGND" islands and routes an SPI clock trace directly across the gap. What physical problem does this create?
> > [!success]- Answer
> > At high frequencies, the SPI return current tries to stay directly beneath the clock trace to minimize loop inductance. The gap blocks it and forces the return current to detour around the ends of the slot. The enlarged loop area raises trace inductance (causing ringing) and turns the slot into an efficient RF radiator (slot antenna).

> [!question]- 3. Why does a $100\text{ nF}$ ceramic decoupling capacitor stop acting like a capacitor above its self-resonant frequency (around $10\text{ to }20\text{ MHz}$)?
> > [!success]- Answer
> > Every real capacitor has parasitic equivalent series inductance (ESL) from its package, pads, and PCB vias. Above $f_{\text{SRF}} = 1 / (2\pi\sqrt{L_{\text{ESL}} C})$, the inductive reactance $2\pi f L_{\text{ESL}}$ exceeds the capacitive reactance $1 / (2\pi f C)$, so the part's impedance increases with frequency just like an inductor.

> [!question]- 4. A $1\text{ mm}$ aluminum enclosure easily blocks $10\text{ MHz}$ radio interference, yet fails to shield a $60\text{ Hz}$ power transformer placed right next to it. Explain using skin depth and reflection loss.
> > [!success]- Answer
> > At $60\text{ Hz}$, the skin depth of aluminum is about $10.9\text{ mm}$, so a $1\text{ mm}$ wall has almost zero absorption loss ($A < 1\text{ dB}$). Worse, a $60\text{ Hz}$ transformer is a low-impedance magnetic near-field source, which suffers very little reflection loss off a non-magnetic metal ($\mu_r = 1$). Shielding $60\text{ Hz}$ magnetic fields requires thick high-permeability ferromagnetic steel or mu-metal.

> [!question]- 5. Two equipment cabinets have the same total ventilation area: Cabinet A uses one long $180\text{ mm} \times 10\text{ mm}$ rectangular louver, while Cabinet B uses a grid of $10\text{ mm}$ diameter circular holes. Which cabinet shields $100\text{ MHz}$ EMI better, and why?
> > [!success]- Answer
> > Cabinet B shields far better. Aperture leakage is governed by the longest linear dimension $l$ of an opening ($\text{SE}_{\text{slot}} \approx 20\log_{10}(\lambda / 2l)$), not by total open area. At $100\text{ MHz}$ ($\lambda = 3.0\text{ m}$), the $180\text{ mm}$ slot drops shielding below $20\text{ dB}$, whereas $10\text{ mm}$ circular holes keep $l \ll \lambda / 20$ and preserve much higher attenuation.

> [!question]- 6. Why do low-frequency thermocouple cables bond their shield at one end only, whereas VFD motor power cables bond their shield $360^\circ$ at both ends?
> > [!success]- Answer
> > Grounding a low-frequency analog cable shield at both ends closes a $60\text{ Hz}$ ground loop between two building earth potentials and induces hum directly into the millivolt sensor leads. Conversely, VFD motor cables carry megahertz PWM switching harmonics whose wavelengths are comparable to the cable length; a shield grounded at only one end becomes an ungrounded RF antenna, so $360^\circ$ low-inductance bonding at both ends is required to shunt high-frequency common-mode currents back to the drive chassis.

> [!question]- 7. How does switching a plant pressure sensor from a $0\text{-}10\text{ V}$ output (with $10\text{ k}\Omega$ input impedance) to a $4\text{-}20\text{ mA}$ current loop (with a $250\ \Omega$ burden resistor) reduce capacitive EMI pickup?
> > [!success]- Answer
> > In the low-impedance capacitive coupling regime, coupled noise voltage scales directly with receiver impedance ($V_N = 2\pi f R C_{12} V_1$). Dropping the circuit impedance from $10\text{ k}\Omega$ to $250\ \Omega$ cuts capacitively induced voltage noise by a factor of $10\,000 / 250 = 40$ ($32\text{ dB}$), in addition to eliminating DC wire-resistance drop errors.

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: IPC-2221B PCB trace width and resistance
- **Spot it:** Given steady DC current $I$ (A), allowable $\Delta T$ (${}^\circ\text{C}$), copper weight ($\text{oz/ft}^2$), and layer type (external or internal).
- **3-Minute Steps:**
  1. Select $k = 0.048$ (external) or $k = 0.024$ (internal); $b = 0.44$, $c = 0.725$.
  2. Compute area $A = [I / (k\,\Delta T^{0.44})]^{1/0.725}$ in $\text{mil}^2$.
  3. Divide by copper thickness ($1\text{ oz} = 1.378\text{ mil} = 35\ \mu\text{m}$) to get $W_{\text{mil}}$, then multiply by $0.0254$ for millimeters.
  4. For resistance, convert $W$ and $t$ to meters and evaluate $R = \rho(T) L / (W t)$.
- **Traps & conventions:** Mixing $\text{mm}^2$ into the IPC-2221B formula (it requires $\text{mil}^2$); forgetting to halve $k$ for internal layers.
- **Sanity check:** $1\text{ A}$ on $1\text{ oz}$ external copper with $\Delta T = 10\,{}^\circ\text{C}$ needs about $12\text{ mil}$ ($0.3\text{ mm}$); $3\text{ A}$ needs about $54\text{ mil}$ ($1.4\text{ mm}$).

### Pattern 2: Microstrip $Z_0$, decoupling SRF, and inductive droop
- **Spot it:** Given FR-4 $\varepsilon_r$, trace width $W$, dielectric height $H$, or capacitor $C$ with $L_{\text{ESL}}$ and current transient $\Delta I / \Delta t$.
- **3-Minute Steps:**
  1. Check $W/H$ (IPC-2141 valid for $0.1 < W/H < 2.0$), then plug consistent length units into $Z_0 = \frac{87}{\sqrt{\varepsilon_r + 1.41}}\ln\left(\frac{5.98 H}{0.8 W + t}\right)$.
  2. Compute $f_{\text{SRF}} = 1 / (2\pi\sqrt{L_{\text{ESL}} C})$ with $L$ in H and $C$ in F.
  3. Compute transient droop $\Delta V = L_{\text{loop}} (\Delta I / \Delta t)$.
- **Traps & conventions:** Using $\log_{10}$ instead of natural $\ln$ in $Z_0$; dropping $\text{nH}$ ($10^{-9}$) or $\text{ns}$ ($10^{-9}$) prefixes (notice $\text{nH} / \text{ns}$ cancels directly to $\Omega$, making $\Delta V$ fast to check).
- **Sanity check:** $50\ \Omega$ FR-4 microstrip has $W/H \approx 1.7\text{ to }1.9$; a $100\text{ nF}$ MLCC has $f_{\text{SRF}} \approx 10\text{ to }20\text{ MHz}$.

### Pattern 3: Capacitive and inductive near-field coupling
- **Spot it:** Parallel power and sensor wires with given $f$, $C_{12}$, $R$, $V_1$ or $M$, $I_1$.
- **3-Minute Steps:**
  1. For capacitive noise, verify $R \ll 1/(2\pi f C_{12})$, then compute $V_{N,\text{cap}} = 2\pi f R C_{12} V_1$.
  2. For inductive noise, multiply per-meter mutual inductance by parallel run length $L$ to get $M_{\text{tot}}$, then compute $V_{N,\text{ind}} = 2\pi f M_{\text{tot}} I_1$.
  3. Check near-field/far-field boundary via $r_{\text{ff}} = c / (2\pi f)$.
- **Traps & conventions:** Forgetting to multiply $M$ ($\mu\text{H/m}$) by cable length $L$; forgetting $2\pi$ when converting $f$ (Hz) to $\omega$ (rad/s).
- **Sanity check:** Doubling frequency or parallel run length doubles both capacitive and inductive noise.

### Pattern 4: Skin depth, shielding effectiveness, and slot leakage
- **Spot it:** Metal enclosure thickness $t$, material ($\text{Cu}$, $\text{Al}$, steel), frequency $f$, or maximum slot length $l$.
- **3-Minute Steps:**
  1. Compute skin depth $\delta = 1 / \sqrt{\pi f \mu_0 \mu_r \sigma}$ (SI units).
  2. Absorption loss $A = 8.686(t/\delta)\text{ dB}$; plane-wave reflection $R_p = 168 - 10\log_{10}(f_{\text{Hz}}\mu_r / \sigma_r)\text{ dB}$.
  3. If $A \ge 15\text{ dB}$, set $B = 0$ and add $\text{SE} = A + R_p$.
  4. For a slot of length $l$, compute $\lambda = c/f$ and $\text{SE}_{\text{slot}} = 20\log_{10}(\lambda / (2l))$ (or $l_{\max} = \lambda / 20$ for $20\text{ dB}$).
- **Traps & conventions:** Using $f$ in MHz inside $R_p$ (it takes $f_{\text{Hz}}$); confusing $8.686\text{ dB}$ per skin depth with $20\text{ dB}$.
- **Sanity check:** Copper skin depth is $8.5\text{ mm}$ at $60\text{ Hz}$ and $66\ \mu\text{m}$ at $1\text{ MHz}$ (scales as $1/\sqrt{f}$).

### Pattern 5: Ground-loop CMRR error, thermal noise, and RC filtering
- **Spot it:** Ground-loop $V_{cm}$ with $\text{CMRR}_{\text{dB}}$ and sensor sensitivity $S$, or resistor thermal noise and RC filter cutoff.
- **3-Minute Steps:**
  1. Convert $\text{CMRR} = 10^{\text{CMRR}_{\text{dB}}/20}$; find input-referred error $V_{\text{err,in}} = V_{cm} / \text{CMRR}$; divide by $S$ for temperature or strain error.
  2. Thermal noise: $v_{n,\text{rms}} = \sqrt{4 k_B T R \Delta f}$.
  3. RC filter: $f_c = 1 / (2\pi R C)$ and $|H(f)|_{\text{dB}} = -10\log_{10}[1 + (f/f_c)^2]$.
- **Traps & conventions:** Dividing $V_{cm}$ by $\text{CMRR}_{\text{dB}}$ directly instead of converting from dB to linear ratio first; forgetting the square root on $\Delta f$ in thermal noise.
- **Sanity check:** $80\text{ dB}$ CMRR is $10\,000:1$ ($1\text{ V}$ common-mode becomes $100\ \mu\text{V}$ at input); an RC filter $100\times$ above $f_c$ gives $-40\text{ dB}$ ($100\times$ voltage cut).

## Appendix A. Formula sheet

| Category | Equation | Symbols and units |
|---|---|---|
| **IPC-2221B trace area** | $A = \left(\frac{I}{k\,(\Delta T)^{0.44}}\right)^{1/0.725}$ | $A$ ($\text{mil}^2$), $I$ (A), $\Delta T$ (${}^\circ\text{C}$), $k = 0.048$ ext / $0.024$ int |
| **Copper thickness** | $1\text{ oz/ft}^2 = 35\ \mu\text{m} = 1.378\text{ mil}$ | $1\text{ mil} = 0.0254\text{ mm}$ |
| **Microstrip impedance (IPC-2141)** | $Z_0 = \frac{87}{\sqrt{\varepsilon_r + 1.41}}\ln\!\left(\frac{5.98 H}{0.8 W + t}\right)$ | $Z_0$ ($\Omega$), $0.1 < W/H < 2.0$, consistent length units |
| **Critical trace length** | $L_{\text{crit}} = \frac{v_p t_r}{6}$, $v_p = \frac{c}{\sqrt{\varepsilon_{\text{eff}}}}$ | $t_r$ (s), $c = 3.0 \times 10^8\text{ m/s}$ |
| **Decoupling SRF & rail droop** | $f_{\text{SRF}} = \frac{1}{2\pi\sqrt{L_{\text{ESL}} C}}$, $\Delta V = L_{\text{loop}}\frac{\Delta I}{\Delta t}$ | $L$ (H), $C$ (F), $\Delta V$ (V) |
| **Common-impedance noise** | $V_N = I_{\text{noise}}\,Z_g$ | Shared return impedance $Z_g$ ($\Omega$) |
| **Capacitive coupling ($R \ll X_{C12}$)** | $V_{N,\text{cap}} = 2\pi f\,R\,C_{12}\,V_1$ | $R$ ($\Omega$), $C_{12}$ (F), $V_1$ (V) |
| **Inductive coupling** | $V_{N,\text{ind}} = M\frac{dI_1}{dt} = 2\pi f\,M\,I_1 = \omega B A \cos\theta$ | $M$ (H), $B$ (T), $A$ ($\text{m}^2$) |
| **Near-field / far-field boundary** | $r_{\text{ff}} = \frac{\lambda}{2\pi} = \frac{c}{2\pi f}$ | Far-field wave impedance $Z_0 = 377\ \Omega$ |
| **Skin depth** | $\delta = \frac{1}{\sqrt{\pi f \mu_0 \mu_r \sigma}}$ | $\mu_0 = 4\pi \times 10^{-7}\text{ H/m}$, $\sigma_{\text{Cu}} = 5.8 \times 10^7\text{ S/m}$ |
| **Shielding effectiveness** | $\text{SE} = A + R + B$, $A = 8.686\frac{t}{\delta}$ | Plane wave: $R_p = 168 - 10\log_{10}\!\left(\frac{f_{\text{Hz}}\mu_r}{\sigma_r}\right)\text{ dB}$; $B \approx 0$ if $A \ge 15\text{ dB}$ |
| **Slot aperture leakage** | $\text{SE}_{\text{slot}} \approx 20\log_{10}\!\left(\frac{\lambda}{2l}\right)$ | $l$ = longest linear slot dimension (m); $l \le \lambda/20 \Rightarrow \ge 20\text{ dB}$ |
| **CMRR ground-loop error** | $V_{\text{err,in}} = \frac{V_{cm}}{\text{CMRR}}$, $\text{CMRR} = 10^{\text{CMRR}_{\text{dB}}/20}$ | Sensor error $\Delta X_{\text{err}} = V_{\text{err,in}} / S$ |
| **Johnson-Nyquist thermal noise** | $v_{n,\text{rms}} = \sqrt{4 k_B T R \Delta f}$ | $k_B = 1.380649 \times 10^{-23}\text{ J/K}$, $T$ (K), $\Delta f$ (Hz) |
| **RC low-pass filter** | $f_c = \frac{1}{2\pi R C}$, $|H(f)| = \frac{1}{\sqrt{1 + (f/f_c)^2}}$ | $-3.01\text{ dB}$ at $f_c$; $-20\text{ dB/decade}$ roll-off |

## Appendix B. Board traps

1. **Splitting the ground plane under mixed-signal traces.** Slicing Layer 2 into separate AGND and DGND islands and routing any signal across the cut creates a slot antenna and worsens noise. Use one solid ground plane and partition components spatially.
2. **Assuming high-frequency return current takes the shortest path.** Only DC follows least resistance; high-frequency return current follows least inductance directly beneath the forward trace.
3. **Sizing internal PCB traces with the external IPC-2221B constant.** Internal traces trapped in FR-4 use $k = 0.024$ (half of $0.048$) and require $2.6\times$ the width of external traces for the same $\Delta T$.
4. **Judging decoupling capacitors by microfarads alone.** Above $10\text{ MHz}$, ESL and via loop inductance dominate; a distant $10\ \mu\text{F}$ electrolytic cannot replace a local $100\text{ nF}$ MLCC placed right at the IC pins.
5. **Expecting a thin aluminum foil shield to stop $60\text{ Hz}$ magnetic fields.** Aluminum ($\mu_r = 1$) blocks electric fields well, but $60\text{ Hz}$ magnetic fields penetrate $\sim 11\text{ mm}$ of aluminum effortlessly; use twisted pairs or ferromagnetic steel.
6. **Grounding a low-frequency sensor shield at both ends.** Bonding both ends of a thermocouple or RTD shield creates a $60\text{ Hz}$ ground loop between building earth potentials; bond at one end only for low-frequency analog loops.
7. **Grounding a VFD motor cable shield at only one end or with a pigtail.** High-frequency PWM switching harmonics require $360^\circ$ circumferential EMC glands at **both** ends; a $50\text{ mm}$ pigtail adds $\sim 50\text{ nH}$ and ruins RF shielding.
8. **Lifting protective earth (PE) to silence hum.** Disconnecting a safety ground creates a lethal shock hazard. Break signal ground loops with single-point shield bonding, differential amplifiers, or galvanic isolators instead.
9. **Evaluating aperture leakage by total open area instead of maximum slot length.** One long $150\text{ mm}$ vent slot leaks far more RF than dozens of small $10\text{ mm}$ holes of identical airflow area.
10. **Dividing $V_{cm}$ by $\text{CMRR}_{\text{dB}}$ directly.** Always convert decibels to a linear ratio ($\text{CMRR} = 10^{\text{CMRR}_{\text{dB}}/20}$) before calculating input-referred error voltage.
11. **Forgetting to check $R \ll X_{C12}$ in capacitive coupling.** The linear formula $V_N = 2\pi f R C_{12} V_1$ overestimates pickup (and can exceed $V_1$) if the victim impedance $R$ approaches or exceeds $X_{C12}$.
12. **Routing sensor wires parallel to motor feeders in the same tray.** Always segregate Level 1/2 analog wiring from Level 4 power feeders (IEEE Std 518) and cross at $90^\circ$ whenever paths must intersect.

## Appendix C. Source index

### Reference mapping

| Source | Chapters / Sections | Pack sections |
|---|---|---|
| Henry W. Ott, *Electromagnetic Compatibility Engineering* (Wiley, 2009) | Ch. 1 (pp. 1-35), Ch. 2 (pp. 42-85), Ch. 3 (pp. 115-156), Ch. 6 (pp. 238-285), Ch. 7 (pp. 302-318), Ch. 8 (pp. 329-332), Ch. 11 (pp. 423-456), Ch. 16 (pp. 623-645), Ch. 17 (pp. 673-695) | Sections 1-6 |
| Paul Horowitz & Winfield Hill, *The Art of Electronics* (3rd ed., 2015) | Ch. 8, Sec. 8.1.1 (p. 474), Sec. 8.16 (pp. 579-587) | Sections 2, 5, 6 |
| Clayton R. Paul, *Introduction to Electromagnetic Compatibility* (2nd ed., 2006) | Ch. 1 (pp. 5-15), Ch. 9 (pp. 575-585), Ch. 10 (pp. 713-745) | Sections 2, 3, 4 |
| IPC-2221B (2012) & IPC-2141 (1996) | IPC-2221B Sec. 6.2 (trace current capacity); IPC-2141 Sec. 4.2 (microstrip $Z_0$) | Sections 1, 2 |
| IEEE Std 518-1982 | Sec. 3 (noise definitions), Sec. 6.2-6.4 (grounding, shielding, tray separation) | Sections 3, 5, 6 |
| Prerequisite vault pack: [[Electronics & instrumentation devices]] | Sec. 5.1 (op-amp CMRR), Sec. 8.1-8.2 ($4\text{-}20\text{ mA}$ loops, Type K thermocouple, Pt100 RTD) | Sections 5, 6 |

### Figure inventory

| Figure file (`.webp`) | Section | Description and data basis |
|---|---|---|
| `pcb-emi-01-stackup-and-return-current.webp` | Section 1 | 4-layer $1.6\text{ mm}$ FR-4 PCB stackup cross-section and high-frequency return current path on a solid vs. split ground plane (Ott Ch. 16). |
| `pcb-emi-02-decoupling-impedance-and-partitioning.webp` | Section 2 | Computed impedance $|Z(f)|$ of $100\text{ nF}$ and $1\text{ nF}$ MLCCs showing SRF and parallel anti-resonance + mixed-signal partitioning on a solid ground plane (Ott Ch. 11, 17). |
| `pcb-emi-03-emi-coupling-mechanisms.webp` | Section 3 | Four EMI coupling paths (common-impedance, capacitive $C_{12}$, inductive $M$, and near-field/far-field wave impedance transition at $r = \lambda / 2\pi$; Ott Ch. 2, 6). |
| `pcb-emi-04-skin-depth-and-shielding-effectiveness.webp` | Section 4 | Computed log-log skin depth $\delta(f)$ for Al, Cu, and mild steel + plane-wave $\text{SE} = A + R_p$ for $1.0\text{ mm}$ enclosures (Worked Example 4; Ott Ch. 6). |
| `pcb-emi-05-ground-loops-and-shield-termination.webp` | Section 5 | Low-frequency analog shield ground loop vs. single-point bond + high-frequency $50\text{ mm}$ pigtail vs. $360^\circ$ EMC cable gland (Ott Ch. 2; IEEE Std 518). |
| `pcb-emi-06-twisted-pair-and-sensor-filtering.webp` | Section 6 | Twisted-pair magnetic flux cancellation + computed RC low-pass filter Bode attenuation curve for Worked Example 6 ($f_c = 159.2\text{ Hz}$). |
