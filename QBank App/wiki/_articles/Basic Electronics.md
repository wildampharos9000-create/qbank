# Basic Electronics

Electronics begins where electrical engineering hands control of current to the semiconductor: devices that conduct on command, amplify, rectify, sense, and — assembled by the billion on a chip — compute. The course surveys the device family the mechanical engineer will meet inside every modern machine: diodes and their rectifier circuits, transistors as switches and amplifiers, the operational amplifier, the sensor and instrumentation devices that translate physical quantities into signals, and the digital logic those signals feed.

The subject turned sixty-five years of vacuum-tube practice on its head in one decade: the transistor (Bell Labs, 1947) replaced the fragile hot glass bottle with a sliver of doped crystal, the integrated circuit (1958) packed circuits onto that sliver, and Moore's observation about density doubling every two years became the industry's metronome for half a century. For the plant engineer the consequence is that every motor drive, controller, and instrument now speaks semiconductor — and diagnosing a machine increasingly means reading its electronics before touching its mechanics.

Board items from this small territory are recognition-grade: identify the device from its function or symbol, name the rectifier configuration, place the transistor's terminals, and classify the sensor — one careful reading of the catalog covers them.

## Electronics and instrumentation devices

> [!summary]
> Doped silicon makes the diode (one-way current) and the transistor (controlled current); circuits assemble them into rectifiers, amplifiers, and logic; sensors put physical quantities into their language.

### Semiconductors and diodes

Pure silicon barely conducts; **doping** creates the carriers — donor atoms giving free electrons (**n-type**), acceptors giving holes (**p-type**) — and a junction of the two conducts one way: the **diode**, forward-biased at ~0.7 V for silicon (0.3 germanium), blocking in reverse until breakdown. The family by job:

- **rectifier diodes** — AC to DC conversion, the power supply's front door
- **Zener diodes** — operated deliberately in controlled reverse breakdown, holding a reference voltage
- **LEDs** — junction recombination emitting light; the indicator and now the lamp
- **photodiodes** — the reverse trade, light to current; the sensing half of every optical encoder and flame eye

**Rectifier circuits** grade by output smoothness: half-wave (one diode, one hump per cycle), **full-wave center-tap** (two diodes), and the **bridge** (four diodes, the standard — full-wave output without a center-tapped transformer), each smoothed by a filter capacitor holding the peaks and steadied by a regulator — Zener, linear three-terminal, or switching — into usable DC. Ripple frequency doubles in full-wave circuits (120 Hz from 60), the small computation this cluster owns.

> [!example] Identifying the bridge
> A supply schematic shows four diodes in a diamond between transformer and filter capacitor. Configuration: **full-wave bridge rectifier** — both half-cycles delivered, no center tap needed, output ripple at twice the line frequency. The four-diode diamond is the give-away the symbol questions test.

### Transistors and amplifiers

The **bipolar junction transistor (BJT)** — emitter, base, collector in NPN or PNP — lets a small base current govern a large collector current, the current gain $\beta = I_C/I_B$ running 50-300. Its two working lives: the **switch** (saturation on, cutoff off — the electromechanical relay's successor and all of logic's ancestor) and the **amplifier** (active region, the common-emitter configuration the default). The **field-effect transistor (FET/MOSFET)** governs by voltage instead of current — gate, source, drain — with near-zero input draw, and in power form it is the switching element inside variable-frequency drives, inverters, and switch-mode supplies: the power-electronics connection that makes this course mechanical engineering's business. The **SCR/thyristor** family (latched on by a gate pulse until current drops) runs controlled rectifiers and soft starters; the TRIAC dims AC by chopping each half-cycle at an adjustable firing angle — the lamp dimmer's whole trick, and the phase-control vocabulary drives inherit.

The **operational amplifier** — the integrated circuit's gift to instrumentation — amplifies the difference of its inputs with enormous gain, tamed by feedback into precise circuits: the inverting amplifier's gain $-R_f/R_{in}$, the non-inverting's $1 + R_f/R_{in}$, the voltage follower's buffering, and the comparator's threshold decisions. Signal-conditioning chains — sensor, amplifier, filter, converter — are op-amps in file.

> [!example] Op-amp gain by resistor ratio
> An inverting amplifier uses $R_{in} = 10\ \text{k}\Omega$ and $R_f = 220\ \text{k}\Omega$:
> $$A = -\frac{R_f}{R_{in}} = -\frac{220}{10} = -22$$
> A 50 mV thermocouple signal leaves at $-1.1$ V — sized for an analog-to-digital converter's range, which is precisely why the ratio, not the op-amp's raw gain, is the designed quantity.

### Sensors and instrumentation

The translation catalog — physical quantity to electrical signal — is the exam's matching quiz:

- **temperature**: thermocouple (dissimilar-metal junction voltage, the Seebeck effect), RTD (platinum resistance rising with temperature), thermistor (semiconductor, steeply falling)
- **strain and force**: strain gauge (resistance change with stretch, read by a Wheatstone bridge), load cells built from them
- **pressure**: bourdon tube to potentiometer historically, piezoresistive diaphragms now
- **displacement and speed**: LVDT (transformer coupling shifting with a core), optical and magnetic encoders, tachogenerators, proximity switches (inductive for metal, capacitive for anything)
- **light**: photodiode, phototransistor, LDR

The **Wheatstone bridge** — four resistances, balanced when $\dfrac{R_1}{R_2} = \dfrac{R_3}{R_4}$ — converts tiny resistance changes into measurable voltages and carries the strain-gauge, RTD, and thermistor readings alike; it is the instrumentation circuit the exam names most. Signal standards knit the plant together: **4-20 mA current loops** (live zero — a broken wire reads 0 mA and announces itself, the reason current transmission beat voltage for long instrument runs), 0-10 V where distance is short, and thermocouple types (K the general-purpose chromel-alumel, J iron-constantan, T copper-constantan for cold work) by letter, each with its color code and range.

### Measuring instruments

The meter cabinet completes the device tour, each instrument a movement plus a principle. The classic **d'Arsonval (PMMC) movement** — a coil swinging in a permanent magnet's field, deflection proportional to average current — underlies the analog **ammeter** (shunted to extend range), **voltmeter** (multiplied by series resistance, quality graded in ohms-per-volt), and **ohmmeter** (internal battery, scale reversed and nonlinear). Dynamometer movements read power directly as **wattmeters**; induction-disc movements integrate it in the spinning **kilowatt-hour meter**. The **multimeter** bundles the trio, its digital form resting on an ADC rather than a coil; the **oscilloscope** graphs voltage against time — amplitude, frequency, and waveshape at a glance, the instrument that turns invisible ripple and noise into pictures; **clamp ammeters** read current through induction without breaking the circuit; **megohmmeters (Meggers)** stress insulation at hundreds of volts to certify windings; and **frequency counters** and signal generators bracket the bench. Accuracy class, loading effect (a low-impedance voltmeter dragging down the very node it reads), and the series-versus-parallel connection rule carry the conceptual questions here, inherited intact from the electrical course.

### Digital fundamentals

Logic reduces decisions to gates: **AND, OR, NOT** as the basis, **NAND and NOR** as the universal pair (either alone builds everything), XOR for comparison, truth tables as the working notation for all of them. Binary numbering underlies it — the exam converts small numbers between binary, decimal, and hexadecimal — and flip-flops store the bits that gates compute, assembling into the counters, registers, and timers a PLC program manipulates by name. The **analog-digital frontier** is instrumentation's daily crossing: ADCs sampling sensors (resolution by bit count — 10 bits slicing a range into 1,024 steps), DACs driving actuators, and the microcontroller closing the loop — the programmable logic controller's silicon heart, met again from the software side in the computing course. PLC input and output modules are this frontier packaged for the plant floor: optically isolated, screw-terminated, and rated for the 24 V world.

> [!example] Resolution of an ADC
> A 10-bit converter spans 0-5 V:
> $$\text{step} = \frac{5}{2^{10}} = \frac{5}{1024} = 4.9\ \text{mV}$$
> Nothing smaller than a step registers — a thermocouple's microvolt drifts vanish unless amplified first, which is the entire justification for the signal-conditioning chain: gain before conversion, resolution afterward.

> [!warning] The device is not the circuit
> Symbol questions distinguish the component from its application: a Zener is a diode *used* in breakdown, a comparator is an op-amp *used* without feedback, a TRIAC is two SCRs *arranged* back-to-back. Answering the device when the circuit is asked — or the reverse — is this subject's characteristic slip, and the choices are written to invite it.

## Further study

Books, in the order a reviewer would reach for them:

- **Grob, *Basic Electronics*** — the trade-school classic; devices and circuits at exactly this depth.
- **Floyd, *Electronic Devices*** — the standard classroom text with clean diagrams.
- **Malvino, *Electronic Principles*** — the readable alternative generations learned from.
- **Rojas electronics reviewers** — the ME-exam slice in local phrasing.

Video, for topics that resist reading:

- **The Engineering Mindset** — diodes, transistors, and rectifiers animated plainly.
- **ElectroBOOM** — semiconductor behavior demonstrated unforgettably.
- **Ben Eater** — logic gates to computers, breadboard by breadboard.
- **RealPars** — sensors and 4-20 mA loops from the industrial side.

*Curriculum source: CHED Memorandum Order No. 97, s. 2017 — BSME program.*
