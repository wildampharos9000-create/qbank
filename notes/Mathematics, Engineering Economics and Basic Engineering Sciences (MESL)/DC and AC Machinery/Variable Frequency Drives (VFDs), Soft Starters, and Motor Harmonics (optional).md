---
type: reading-pack
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: DC and AC Machinery
topic: "Variable Frequency Drives (VFDs), Soft Starters, and Motor Harmonics (optional)"
subtopic:
  - "Solid-state soft starters, SCR phase-angle control & bypass contactors"
  - "PWM VFD power architecture, DC bus physics & regenerative braking"
  - "Scalar V/f, vector control (FOC/DTC), affinity laws & energy economics"
  - "Converter current harmonics, true power factor & IEEE Std 519-2022 limits"
  - "PWM reflected-wave overvoltage, NEMA MG 1 Part 31, bearing currents & thermal derating"
  - "Starter selection matrix & parallel harmonic resonance mitigation"
concepts:
  - antiparallel SCR phase-angle voltage ramping, pedestal voltage, kick-start and pump soft-stop
  - bypass contactor conduction-loss elimination and SCR thermal limits
  - six-pulse diode bridge rectifier, DC bus link voltage and pre-charge circuit
  - sinusoidal PWM (SPWM), amplitude modulation index, carrier frequency and space vector PWM (SVPWM)
  - regenerative braking, DC bus overvoltage clamp, dynamic braking chopper and Active Front End (AFE)
  - constant V/f flux control, low-speed IR voltage boost, field-weakening region and Field-Oriented Control (FOC)
  - centrifugal affinity laws under VFD speed control vs. valve/damper throttling and static-head limits
  - characteristic converter harmonics (h = kp +/- 1), THD, TDD and true vs. displacement power factor
  - IEEE Std 519-2022 PCC voltage and current distortion limits, line reactors, 12-pulse/18-pulse drives and active filters
  - IGBT switching rise time, transmission-line reflected waves, critical cable length and NEMA MG 1 Part 31 insulation
  - common-mode voltage, capacitive shaft currents, bearing EDM fluting and TEFC low-speed thermal derating
  - shunt capacitor parallel harmonic resonance and 7% detuning reactor sizing
sources:
  - "Ned Mohan, Tore M. Undeland & William P. Robbins, Power Electronics: Converters, Applications, and Design (3rd ed., Wiley), Ch. 5, 8, 14, and 18"
  - "Bimal K. Bose, Modern Power Electronics and AC Drives (Prentice Hall), Ch. 5, 7, and 8"
  - "Stephen J. Chapman, Electric Machinery Fundamentals (5th ed., McGraw-Hill), Ch. 6 (induction motor starting and speed control)"
  - "IEEE Std 519-2022, IEEE Standard for Harmonic Control in Electric Power Systems (Tables 1 and 2)"
  - "NEMA Standards Publication MG 1, Motors and Generators, Parts 30 and 31 (Definite-Purpose Inverter-Fed Polyphase Motors)"
  - "Prerequisite pack: [[Three-Phase Induction and Synchronous Machines, Motor Starting, and Selection]]"
status: unread
board-subject: MESL
tags:
  - dc-and-ac-machinery
  - vfd
  - soft-starters
  - motor-harmonics
  - power-quality
  - optional
  - reading-pack
semester: 3rd Year - 1st Semester
needs:
  - "[[Three-Phase Induction and Synchronous Machines, Motor Starting, and Selection]]"
---

# Variable Frequency Drives (VFDs), Soft Starters, and Motor Harmonics (optional)

> [!abstract] Overview
> - **Section 1** analyzes solid-state soft starters: antiparallel SCR phase-angle voltage ramping, pedestal voltage sizing, pump soft-stop, and bypass-contactor heat reduction (Worked Example 1).
> - **Section 2** breaks down the three-stage PWM VFD power circuit (6-pulse rectifier, DC bus link, and 6-IGBT inverter), sinusoidal and space-vector PWM modulation, and dynamic braking resistor sizing (Worked Example 2).
> - **Section 3** compares scalar $V/f$ control, field-oriented vector control (FOC), and direct torque control (DTC), then applies centrifugal affinity laws to quantify VFD energy savings against throttling (Worked Example 3).
> - **Section 4** develops nonlinear converter current harmonics ($h = kp \pm 1$), true versus displacement power factor, IEEE Std 519-2022 Point of Common Coupling (PCC) limits, and harmonic mitigation topologies (Worked Example 4).
> - **Section 5** examines motor-side VFD stresses: PWM reflected-wave overvoltage, critical cable length, NEMA MG 1 Part 31 insulation, bearing EDM fluting, and low-speed TEFC thermal derating (Worked Example 5).
> - **Section 6** provides a plant selection matrix comparing DOL, soft starters, and VFDs, and solves shunt-capacitor parallel harmonic resonance using detuning reactors (Worked Example 6).
> - **Section 7** offers seven folded self-checks, followed by the **Board-Exam Solving Guide (Under 3 Minutes)** and Appendices A through C.

**Sources.** Ned Mohan, Tore M. Undeland, & William P. Robbins, *Power Electronics: Converters, Applications, and Design* (3rd ed., Wiley), cited as *(Mohan Ch. n)*; Bimal K. Bose, *Modern Power Electronics and AC Drives* (Prentice Hall), cited as *(Bose Ch. n)*; Stephen J. Chapman, *Electric Machinery Fundamentals* (5th ed., McGraw-Hill), cited as *(Chapman Ch. 6)*; **IEEE Std 519-2022** (*IEEE Standard for Harmonic Control in Electric Power Systems*); and **NEMA MG 1** (Parts 30 and 31). This optional pack builds directly on the motor starting and equivalent-circuit framework established in [[Three-Phase Induction and Synchronous Machines, Motor Starting, and Selection]].

**How to read this pack.** Section 1 extends reduced-voltage starting from electromechanical contactors to solid-state SCR soft starters. Sections 2 and 3 open the Variable Frequency Drive from power hardware through motor control envelopes and pump/fan energy economics. Sections 4 and 5 address the two power-quality boundaries a mechanical plant engineer must manage when deploying VFDs: upstream grid harmonics (IEEE 519) and downstream motor insulation, bearing, and cooling stresses (NEMA MG 1). Section 6 integrates these constraints into starter selection and plant capacitor bank coordination.

**Assumed background.** Three-phase induction motor slip $s$, synchronous speed $N_s = 120f/P$, Thevenin torque-speed behavior, $V^2$ starting torque scaling, and DOL/Wye-Delta/autotransformer starters from [[Three-Phase Induction and Synchronous Machines, Motor Starting, and Selection]]; balanced three-phase complex power, power factor, and multi-harmonic RMS summation from [[Single-Phase and Balanced Three-Phase AC Circuits, Phasors, and Power Factor]]; transformer per-unit impedance from [[Single-Phase and Three-Phase Transformers - Equivalent Circuits, Regulation, and Efficiency]].

## 1. Solid-state soft starters: SCR phase-angle control, ramping, and thermal limits

In [[Three-Phase Induction and Synchronous Machines, Motor Starting, and Selection]], Section 3 established why large induction motors need reduced-voltage starting: direct-on-line (DOL) starting draws $5$ to $7$ times full-load current $I_{\text{FL}}$, sagging plant bus voltage and slamming gearboxes and couplings with sudden torque steps. Electromechanical Wye-Delta and autotransformer starters cut that inrush in discrete steps, which still produce mechanical and electrical switching transients whenever contactors open and close.

A **solid-state soft starter** eliminates mechanical step transitions by placing two **antiparallel silicon-controlled rectifiers (SCRs / thyristors)** in series with each of the three stator phases *(Mohan Ch. 6; Chapman Ch. 6)*. During every half-cycle of the $60\text{ Hz}$ grid waveform, an internal gate controller delays firing each SCR by a **firing angle** $\alpha$ (measured from the voltage zero-crossing). When $\alpha$ is large (early in the start), only the tail of each half-cycle conducts and the motor sees a low RMS voltage. As the motor accelerates over a programmed ramp time $t_{\text{acc}}$ (typically $5$ to $30\text{ s}$), the controller reduces $\alpha$ toward $0^\circ$ until motor terminal voltage reaches $100\%$.

### 1.1 Voltage pedestal, torque scaling, and soft-stop control

Because a soft starter leaves supply frequency fixed at $60\text{ Hz}$ and only reduces the fundamental RMS stator voltage to a fraction $x = V_{\text{st}} / V_{\text{rated}}$, its standstill electrical physics match a stepless primary-voltage starter *(Chapman Ch. 6)*:

$$I_{\text{line,st}} \approx x\, I_{\text{DOL}}, \qquad T_{\text{st}} \approx x^2\, T_{\text{DOL}}, \qquad \frac{T_{\text{DOL}}}{T_{\text{FL}}} = \left(\frac{I_{\text{DOL}}}{I_{\text{FL}}}\right)^2 s_{\text{FL}}$$

Setting the initial voltage to $0\%$ wastes ramp time because the motor cannot move until electromagnetic torque exceeds static breakaway friction. Engineers therefore program an **initial pedestal voltage** $V_0$ (typically $30\%$ to $50\%$ of rated voltage for centrifugal pumps and fans, or $50\%$ to $70\%$ for loaded conveyors). For loads with high static stiction (such as heavily loaded screw compressors or slurry pumps), a **kick-start** function applies a brief high-voltage pulse ($70\%$ to $85\%$ for $0.1$ to $1.0\text{ s}$) to break static friction before dropping back to the normal acceleration ramp.

On centrifugal pumps discharging against high static head, cutting power abruptly causes the fluid column to reverse and slam the discharge check valve shut. That sudden arrest creates destructive **water hammer** pressure spikes. A soft starter's **pump soft-stop** feature gradually increases $\alpha$ over $5$ to $30\text{ s}$ during shutdown, letting rotor slip grow slowly so pump flow tapers smoothly to zero before the check valve seats.

> [!tip] Quick fact
> A soft starter provides **smooth acceleration and deceleration only**; it cannot control continuous running speed. Once the motor reaches full speed, frequency stays locked at $60\text{ Hz}$. If a process needs continuous speed variation (such as a variable-flow chiller pump or HVAC fan), a VFD is required instead.

### 1.2 Bypass contactors and SCR thermal limits

Every conducting SCR drops roughly $V_T \approx 1.0\text{ to }1.5\text{ V}$ forward voltage regardless of load, plus a small on-state slope resistance $r_{\text{on}}$ *(Mohan Ch. 2)*. Because each phase carries sinusoidal full-load current $I_{\text{FL}}$, the rectified average current through an antiparallel SCR pair is $I_{\text{avg,abs}} = \frac{2\sqrt{2}}{\pi} I_{\text{FL}} \approx 0.900\,I_{\text{FL}}$, giving total three-phase steady-state SCR heat dissipation:

$$P_{\text{SCR,tot}} = 3 \left( V_T I_{\text{avg,abs}} + r_{\text{on}} I_{\text{FL}}^2 \right) \approx 3.0\text{ to }4.5\text{ W per ampere of } I_{\text{FL}}$$

For a $100\text{ hp}$ motor ($I_{\text{FL}} = 124\text{ A}$), leaving the SCRs in the circuit continuously dumps roughly $450\text{ to }550\text{ W}$ of waste heat inside the motor control center (MCC) enclosure. Modern industrial soft starters therefore close an internal or external **bypass contactor** as soon as the ramp finishes ($\alpha = 0^\circ$). The metallic contacts shunt full running current around the silicon junctions, which drops steady-state losses to the contactor coil power ($\sim 25\text{ to }50\text{ W}$), removes running harmonic distortion, and extends SCR life.

> [!info] Soft-starter duty rating and starts per hour
> During a $15\text{ s}$ current-limited start at $3.5\,I_{\text{FL}}$, SCR junction temperatures climb sharply. Manufacturers rate soft starters by **overload class** (IEC / NEMA Class 10, 20, or 30, indicating maximum trip time at $6\times I_{\text{FL}}$) and maximum **starts per hour** (typically $3$ to $6$ evenly spaced starts per hour for normal duty). Exceeding the start frequency or extending the ramp time without upsizing the starter frame triggers thermal overload trips or damages the thyristor stacks.

![[vfd-01-soft-starter-and-vfd-architecture.webp|480]]
*Figure 1.1: (a) Soft-starter antiparallel SCR phase-angle voltage chopping at firing angle $\alpha = 60^\circ$ compared with the full supply sine wave; (b) Three-stage PWM VFD power architecture showing the 6-pulse diode rectifier, DC bus link with braking chopper, and 6-IGBT PWM inverter. (Mohan Ch. 6, 8; Bose Ch. 5)*

> [!example] Worked Example 1. Soft-starter pedestal sizing and bypass-contactor energy savings
> **Problem.** A $460\text{ V}$, $60\text{ Hz}$, $100\text{ hp}$ three-phase squirrel-cage induction motor drives a centrifugal pump with $I_{\text{FL}} = 124.0\text{ A}$, $I_{\text{DOL}} = 6.0\,I_{\text{FL}}$, and $s_{\text{FL}} = 3.5\%$. The motor is equipped with an SCR soft starter whose antiparallel thyristors have $V_T = 1.20\text{ V}$ and $r_{\text{on}} = 0.002\ \Omega$ per phase. Determine: (a) the starting line current and starting torque (as a multiple of $T_{\text{FL}}$) at a $50\%$ initial pedestal voltage; (b) the minimum pedestal voltage fraction $x_{\min}$ and resulting line current if the pump requires $0.45\,T_{\text{FL}}$ breakaway torque; and (c) the steady-state SCR power loss without a bypass contactor, plus the annual energy saved (at $6000\text{ h/yr}$) if a bypass contactor drawing $35.0\text{ W}$ is engaged at full speed.
>
> **Basis.** Fixed $60\text{ Hz}$ supply during soft start ($I_{\text{st}} = x I_{\text{DOL}}$, $T_{\text{st}} = x^2 T_{\text{DOL}}$); sinusoidal full-load current at steady state.
>
> **Step 1. DOL baseline current and starting torque ratio.**
> $$I_{\text{DOL}} = 6.0(124.0\text{ A}) = 744.0\text{ A}$$
> $$\frac{T_{\text{DOL}}}{T_{\text{FL}}} = \left(\frac{I_{\text{DOL}}}{I_{\text{FL}}}\right)^2 s_{\text{FL}} = (6.0)^2(0.035) = 1.260$$
>
> **Step 2. Part (a) Starting current and torque at $x = 0.50$.**
> $$I_{\text{st},50} = (0.50)(744.0\text{ A}) = 372.0\text{ A} \quad (3.00\,I_{\text{FL}})$$
> $$\frac{T_{\text{st},50}}{T_{\text{FL}}} = (0.50)^2(1.260) = 0.315 \implies T_{\text{st},50} = 0.315\,T_{\text{FL}}$$
>
> **Step 3. Part (b) Minimum pedestal voltage for $T_{\text{req}} = 0.45\,T_{\text{FL}}$.**
> $$x_{\min}^2(1.260) = 0.45 \implies x_{\min} = \sqrt{\frac{0.45}{1.260}} = 0.5976 \quad (59.8\%\text{ of }V_{\text{rated}})$$
> $$I_{\text{st},\min} = (0.5976)(744.0\text{ A}) = 444.6\text{ A} \quad (3.59\,I_{\text{FL}})$$
>
> **Step 4. Part (c) Steady-state SCR losses vs. bypass contactor.**
> $$I_{\text{avg,abs}} = \frac{2\sqrt{2}}{\pi}(124.0\text{ A}) = 111.64\text{ A}$$
> $$P_{\text{SCR,ph}} = (1.20\text{ V})(111.64\text{ A}) + (0.002\ \Omega)(124.0\text{ A})^2 = 133.97 + 30.75 = 164.7\text{ W/phase}$$
> $$P_{\text{SCR,tot}} = 3(164.7\text{ W}) = 494.2\text{ W}$$
> $$E_{\text{saved}} = \frac{494.2 - 35.0}{1000}\text{ kW} \times 6000\text{ h/yr} = 2754.9\text{ kWh/yr}$$
>
> > [!success] Answer
> > (a) At $50\%$ pedestal: $I_{\text{st}} = 372.0\text{ A}$ ($3.00\,I_{\text{FL}}$) and $T_{\text{st}} = 0.315\,T_{\text{FL}}$; (b) Minimum pedestal for $0.45\,T_{\text{FL}}$ is $x_{\min} = 59.8\%$ drawing $444.6\text{ A}$ ($3.59\,I_{\text{FL}}$); (c) Unbypassed SCRs dissipate $494.2\text{ W}$ continuously; adding the bypass contactor saves $2755\text{ kWh/yr}$ and removes $459\text{ W}$ of panel heat.

## 2. VFD power architecture, DC bus physics, and PWM synthesis

Whereas a soft starter is locked to the utility's $60\text{ Hz}$ waveform, a **Variable Frequency Drive (VFD)** decouples motor frequency completely from grid frequency. Nearly all modern low-voltage industrial VFDs ($208\text{ V}$ to $690\text{ V}$) use a **Voltage-Source Inverter (VSI)** topology arranged in three power stages (Figure 1.1b) *(Mohan Ch. 8; Bose Ch. 5)*:

1. **Front-end rectifier (AC to DC):** A 6-pulse three-phase full-wave diode bridge converts fixed-frequency $60\text{ Hz}$ AC into pulsating DC. Under normal load, the average DC output of a 6-pulse bridge is:
   $$V_{\text{dc,load}} = \frac{3\sqrt{2}}{\pi} V_{LL} \approx 1.350\, V_{LL}$$
   At no load (when the DC capacitors charge to the line-to-line crest), the bus climbs to:
   $$V_{\text{dc,nl}} = \sqrt{2}\, V_{LL} \approx 1.414\, V_{LL}$$
   On a $460\text{ V}$ bus, $V_{\text{dc}}$ sits near $621\text{ V}$ under load and $651\text{ V}$ at no load; on a $480\text{ V}$ bus, those figures are $648\text{ V}$ and $679\text{ V}$.
2. **DC bus link (energy storage and filtering):** Large electrolytic capacitors smooth the rectifier's $360\text{ Hz}$ ripple (six pulses per $60\text{ Hz}$ cycle) into a stiff voltage source, while a series **DC link choke** (inductor) limits charging current peaks and trims upstream harmonic distortion. Because uncharged capacitors look like a dead short at power-up, a **pre-charge resistor** limits initial inrush current until $V_{\text{dc}}$ reaches roughly $80\%$, after which a pre-charge relay shorts the resistor out.
3. **Output inverter (DC to variable AC):** Six fast **Insulated-Gate Bipolar Transistors (IGBTs)** arranged in three half-bridge legs (each paired with an antiparallel freewheeling diode) switch the fixed DC bus voltage across the motor terminals at a **carrier (switching) frequency** $f_{\text{sw}}$ of $2\text{ kHz}$ to $16\text{ kHz}$.

### 2.1 Sinusoidal PWM (SPWM) and Space-Vector PWM (SVPWM)

How does a train of fixed-height rectangular voltage pulses ($\pm V_{\text{dc}}/2$) produce a smooth sinusoidal motor current? The motor's own stator and rotor leakage inductance ($X_1 + X_2'$ from [[Three-Phase Induction and Synchronous Machines, Motor Starting, and Selection]]) is a natural low-pass filter that smooths high-frequency switching pulses into a nearly sinusoidal current wave whose amplitude and frequency follow the **moving average** of the PWM pulse widths *(Mohan Ch. 8)*.

In **Sinusoidal Pulse-Width Modulation (SPWM)**, the controller compares a low-frequency sinusoidal reference wave (at desired motor frequency $f_1$) against a high-frequency triangular carrier wave (at $f_{\text{sw}}$) (Figure 2.1a). Two dimensionless ratios govern the waveform:

$$m_a = \frac{\hat{V}_{\text{control}}}{\hat{V}_{\text{tri}}}, \qquad m_f = \frac{f_{\text{sw}}}{f_1}$$

In the **linear modulation region** ($0 < m_a \le 1.0$), the fundamental line-to-line RMS voltage delivered to the motor scales linearly with $m_a$ *(Mohan Ch. 8, p. 227)*:

$$V_{LL,1} = \frac{\sqrt{3}}{2\sqrt{2}}\, m_a V_{\text{dc}} \approx 0.6124\, m_a V_{\text{dc}} \qquad (\text{SPWM, } m_a \le 1)$$

Notice a practical ceiling: even at $m_a = 1.0$, pure SPWM on a $621\text{ V}$ loaded DC bus only outputs $0.6124(621) = 380\text{ V}$, short of the $460\text{ V}$ motor nameplate. Modern drives therefore use **Space-Vector PWM (SVPWM)** (or third-harmonic injection), which injects a zero-sequence triplen signal that cancels completely in the line-to-line voltage while lifting the linear modulation ceiling by $2/\sqrt{3} = 1.1547$ ($+15.5\%$) *(Bose Ch. 5)*:

$$V_{LL,1,\max} = \frac{1}{\sqrt{2}}\, V_{\text{dc}} \approx 0.7071\, V_{\text{dc}} \qquad (\text{SVPWM linear limit})$$

On a $650\text{ V}$ DC bus, SVPWM reaches $0.7071(650) = 460\text{ V}$ cleanly without overmodulation distortion.

> [!tip] Quick fact
> Raising the VFD **carrier frequency** $f_{\text{sw}}$ (for instance, from $4\text{ kHz}$ to $12\text{ kHz}$) reduces audible motor whine and smooths motor current, at the cost of higher IGBT switching losses inside the drive (requiring VFD current derating) and steeper reflected-wave stress on long motor cables.

### 2.2 Regenerative braking, DC bus overvoltage, and braking resistors

When a high-inertia flywheel, centrifuge, or descending crane load forces the rotor to spin faster than the VFD's commanded synchronous speed ($N_r > N_s$, negative slip $s < 0$), the induction motor turns into an **induction generator**. Mechanical kinetic or gravitational potential energy flows backward through the inverter's antiparallel freewheeling diodes onto the DC bus capacitors *(Mohan Ch. 14; Bose Ch. 7)*.

Because a standard 6-pulse **diode rectifier** conducts only in one direction (grid to DC bus), that regenerated energy cannot return to the utility grid. Instead, it piles into the DC link capacitors, driving $V_{\text{dc}}$ rapidly upward until the drive trips on **DC bus overvoltage** (typically near $800\text{ to }820\text{ V}$ on a $460\text{ V}$ drive) and lets the load coast uncontrolled (Figure 2.1b).

Two hardware solutions handle regenerative loads:
- **Dynamic braking (chopper + resistor):** A dedicated braking IGBT turns on whenever $V_{\text{dc}}$ crosses a clamp threshold $V_{\text{dc,chop}}$ (typically $740\text{ to }780\text{ V}$ on a $460\text{ V}$ drive), dumping excess bus energy as heat into an external **braking resistor** $R_{\text{br}}$:
  $$R_{\text{br,max}} = \frac{V_{\text{dc,chop}}^2}{P_{\text{br,peak}}}, \qquad P_{\text{br,cont}} = D_{\text{br}}\, P_{\text{br,peak}}$$
  where $D_{\text{br}}$ is the braking duty cycle. Every drive also specifies a **minimum permissible resistance** $R_{\text{br,min}}$ so chopper peak current $I_{\text{br,pk}} = V_{\text{dc,chop}} / R_{\text{br}}$ never destroys the braking IGBT.
- **Active Front End (AFE) regenerative drive:** Replaces the front-end diode bridge with a second controlled 6-IGBT bridge that feeds regenerated power cleanly back into the utility grid at near-unity power factor and low harmonic distortion (cost-effective for continuous overhauling loads such as downhill conveyors, mine hoists, and dynamometers).

![[vfd-02-pwm-synthesis-and-dc-bus.webp|480]]
*Figure 2.1: (a) Sinusoidal PWM comparing a fundamental sine reference ($m_a = 0.85$) against a triangular carrier to synthesize pole-voltage pulses; (b) DC bus voltage trajectory during regenerative deceleration showing overvoltage trip without braking hardware versus clamping at $760\text{ V}$ with a dynamic braking chopper. (Mohan Ch. 8, 14)*

> [!example] Worked Example 2. VFD DC bus voltage, SPWM modulation index, and dynamic braking resistor sizing
> **Problem.** A $460\text{ V}$, $60\text{ Hz}$ three-phase PWM VFD feeds a $37\text{ kW}$ ($50\text{ hp}$) overhead crane hoist motor. (a) Calculate the nominal loaded DC bus voltage $V_{\text{dc,load}}$ and no-load peak DC bus voltage $V_{\text{dc,nl}}$. (b) If the motor operates at $45\text{ Hz}$ under constant-$V/f$ control ($460\text{ V}/60\text{ Hz}$), find the required line-to-line fundamental voltage and the SPWM amplitude modulation index $m_a$ at loaded DC bus voltage; also compare the linear maximum output voltage of SPWM versus SVPWM at $V_{\text{dc,load}}$. (c) While lowering a heavy load, the motor regenerates $P_{\text{br,peak}} = 25.0\text{ kW}$ intermittently at a $20\%$ duty cycle. If the dynamic braking chopper activates at $V_{\text{dc,chop}} = 760\text{ V}$, determine the maximum allowable braking resistance $R_{\text{br,max}}$, peak chopper current $I_{\text{br,pk}}$, and minimum continuous thermal rating $P_{\text{br,cont}}$ of the resistor bank.
>
> **Basis.** 6-pulse diode bridge rectifier ($V_{\text{dc,load}} = 1.350\,V_{LL}$); linear SPWM ($0.6124\,m_a V_{\text{dc}}$) and SVPWM ($0.7071\,V_{\text{dc}}$).
>
> **Step 1. Part (a) DC bus voltages.**
> $$V_{\text{dc,load}} = \frac{3\sqrt{2}}{\pi}(460\text{ V}) = 621.22\text{ V}$$
> $$V_{\text{dc,nl}} = \sqrt{2}(460\text{ V}) = 650.54\text{ V}$$
>
> **Step 2. Part (b) Required output voltage at $45\text{ Hz}$, SPWM $m_a$, and linear ceilings.**
> $$V_{LL,1} = 460\text{ V} \left(\frac{45\text{ Hz}}{60\text{ Hz}}\right) = 345.00\text{ V}$$
> $$m_a = \frac{V_{LL,1}}{0.61237\, V_{\text{dc,load}}} = \frac{345.00\text{ V}}{(0.61237)(621.22\text{ V})} = 0.9069$$
> $$V_{LL,\text{SPWM,max}} = (0.61237)(621.22\text{ V}) = 380.42\text{ V}, \qquad V_{LL,\text{SVPWM,max}} = \frac{621.22\text{ V}}{\sqrt{2}} = 439.27\text{ V}$$
>
> **Step 3. Part (c) Dynamic braking resistor sizing.**
> $$R_{\text{br,max}} = \frac{V_{\text{dc,chop}}^2}{P_{\text{br,peak}}} = \frac{(760\text{ V})^2}{25{,}000\text{ W}} = 23.10\ \Omega$$
> $$I_{\text{br,pk}} = \frac{760\text{ V}}{23.10\ \Omega} = 32.89\text{ A}$$
> $$P_{\text{br,cont}} = (0.20)(25.0\text{ kW}) = 5.00\text{ kW}$$
>
> > [!success] Answer
> > (a) $V_{\text{dc,load}} = 621.2\text{ V}$, $V_{\text{dc,nl}} = 650.5\text{ V}$; (b) $V_{LL,1} = 345.0\text{ V}$, SPWM $m_a = 0.907$; linear ceilings are $380.4\text{ V}$ (SPWM) vs. $439.3\text{ V}$ (SVPWM); (c) Select a braking resistor with $R_{\text{br}} \le 23.1\ \Omega$ (above drive $R_{\text{br,min}}$), carrying $32.9\text{ A}$ peak and rated for at least $5.0\text{ kW}$ continuous dissipation.

## 3. Motor control strategies, V/f envelopes, affinity laws, and energy economics

Section 3.2 of [[Three-Phase Induction and Synchronous Machines, Motor Starting, and Selection]] introduced the core flux law of AC machines: from Faraday's equation $E_1 = 4.44 f \Phi T_1 k_w$, air-gap flux scales with the voltage-to-frequency ratio ($\Phi \propto V/f$). Driving an induction motor at variable frequency requires matching stator voltage to frequency so the laminated iron core neither saturates (excessive $V/f$, causing high magnetizing current and overheating) nor loses torque capability (deficient $V/f$).

### 3.1 Constant-torque, field-weakening, and low-speed IR boost

Figure 3.1a plots the resulting torque-speed curve family across stator frequencies from $15\text{ Hz}$ to $90\text{ Hz}$ *(Bose Ch. 7; Chapman Ch. 6)*:
- **Constant-torque region ($0 < f \le f_{\text{base}}$):** Holding $V/f$ constant preserves rated air-gap flux $\Phi_{\text{rated}}$ and keeps breakdown torque $T_{\max}$ nearly constant across the speed range. Because the VFD ramps frequency up from $1\text{ to }2\text{ Hz}$, the rotor stays on the steep, low-slip linear segment of the curve throughout acceleration and delivers $100\%$ to $150\%$ rated torque at $1.0$ to $1.5\,I_{\text{FL}}$.
- **Low-speed IR boost ($f < 10\text{ Hz}$):** At very low frequencies, stator inductive reactance $X_1 = 2\pi f L_1$ shrinks while stator resistance $R_1$ stays constant. The ohmic voltage drop $I_1 R_1$ consumes a large share of the low applied voltage and starves the air gap of flux. Drives counter this by adding a small **voltage boost** $V_{\text{boost}}$ (typically $2\%$ to $6\%$ of $V_{\text{rated}}$ at $0\text{ Hz}$) to restore low-speed starting torque.
- **Field-weakening / constant-power region ($f > f_{\text{base}}$):** Above $60\text{ Hz}$, stator voltage is clamped at $V_{\text{rated}}$ by insulation and DC bus ceilings. Air-gap flux falls as $\Phi \propto 1/f$, rated continuous torque falls as $T_{\text{cont}} \propto 1/f$ (holding $P = T\omega$ constant), and breakdown torque drops even faster as $T_{\max} \propto (V/f)^2 \propto 1/f^2$, which limits safe overspeeding of general-purpose motors to roughly $90\text{ Hz}$ ($1.5\times$ base speed).

### 3.2 Scalar V/f versus vector control (SVC, FOC, and DTC)

Scalar $V/f$ control regulates only the *magnitudes* of voltage and frequency. It excels on centrifugal pumps, fans, and simple conveyors, where speed precision of $1\%$ to $3\%$ (due to load-dependent slip) is acceptable. When a mechanical process demands exact speed holding, rapid torque response, or $100\%$ holding torque at zero speed (cranes, hoists, extruders, winders, elevators), drives switch to **vector control** *(Bose Ch. 8)*:

| Control method | Feedback required | Speed regulation | Full torque at 0 rpm? | Typical mechanical applications |
|---|---|---|---|---|
| **Scalar $V/f$ (open-loop)** | None | $\pm 2\%$ to $3\%$ (slip varies) | No (usable down to $\sim 3\text{ Hz}$) | Centrifugal pumps, HVAC fans, multi-motor conveyors |
| **Sensorless Vector Control (SVC)** | Current sensors + motor model | $\pm 0.5\%$ | Short-term down to $\sim 0.5\text{ Hz}$ | Mixers, positive-displacement pumps, conveyors, compressors |
| **Closed-Loop Field-Oriented Control (FOC)** | Shaft encoder / resolver | $\pm 0.01\%$ | Yes ($100\%$ to $200\%$ continuous) | Cranes, hoists, elevators, paper/steel winders, CNC spindles |
| **Direct Torque Control (DTC)** | Current sensors + flux/torque estimator | $\pm 0.1\%$ to $0.5\%$ | Yes (with encoder) | High-dynamic industrial mills, marine thrusters, traction |

In **Field-Oriented Control (FOC)**, the drive's DSP transforms three-phase stator currents into a rotating $d$-$q$ reference frame locked to the rotor flux vector. Just like a separately excited DC motor, the direct-axis current $i_d$ independently regulates magnetic flux while the quadrature-axis current $i_q$ directly controls electromagnetic torque ($T_d \propto \Phi_r i_q$), delivering millisecond torque response without sacrificing flux stability *(Bose Ch. 8)*.

### 3.3 Centrifugal affinity laws and VFD energy economics

For variable-torque centrifugal machines (centrifugal pumps, blowers, and HVAC fans) operating on a **pure friction system** (zero static elevation head or constant pressure bias), flow rate $Q$, head $H$, and shaft power $P_{\text{sh}}$ obey the **Affinity Laws** *(Chapman Ch. 6)*:

$$\frac{Q_2}{Q_1} = \frac{N_2}{N_1}, \qquad \frac{H_2}{H_1} = \left(\frac{N_2}{N_1}\right)^2, \qquad \frac{P_{\text{sh},2}}{P_{\text{sh},1}} = \left(\frac{N_2}{N_1}\right)^3$$

Cutting fan speed by $20\%$ ($N_2/N_1 = 0.80$) reduces flow by $20\%$ while slashing shaft power to $0.80^3 = 0.512$ (a **$48.8\%$** reduction). By contrast, throttling the same fan with a discharge damper forces the fan to climb up its constant-speed head curve, burning roughly $82\%$ to $88\%$ of full-load power as wasted pressure drop across the damper (Figure 3.1b). Accounting for motor efficiency $\eta_m$ and VFD efficiency $\eta_{\text{vfd}}$ (typically $96\%$ to $98\%$ at rated load, dipping slightly at light load), electrical input power is:

$$P_{\text{elec,VFD}} = \frac{P_{\text{sh},2}}{\eta_m \eta_{\text{vfd}}}$$

> [!warning] The static-head caveat on centrifugal pumps
> The cube law ($P \propto N^3$) holds strictly only when system resistance is **100% friction head** (closed-loop chilled-water circulation or HVAC ducting). When a pump lifts fluid against a large **static elevation head** $H_{\text{stat}}$ (such as a boiler feed pump or cooling-tower riser), head drops as $N^2$ and flow stops completely once shutoff head equals $H_{\text{stat}}$. High static head restricts safe VFD speed turndown (often to $70\%$–$80\%$ of rated speed) and yields smaller power savings than the pure cube law predicts.

![[vfd-03-control-envelopes-and-affinity.webp|480]]
*Figure 3.1: (a) Multi-frequency VFD torque-speed family ($15\text{ Hz}$ to $90\text{ Hz}$) illustrating constant-$V/f$ torque preservation below $60\text{ Hz}$ and field-weakening above $60\text{ Hz}$; (b) Centrifugal fan/pump input power versus flow comparing discharge throttling against VFD cube-law control for Worked Example 3. (Bose Ch. 7; Chapman Ch. 6)*

> [!example] Worked Example 3. Centrifugal fan VFD energy savings and payback
> **Problem.** A $75.0\text{ kW}$ industrial induced-draft centrifugal fan operates in a closed-duct friction system for $5000\text{ h/yr}$ at an average flow of $75\%$ of rated capacity. Under existing outlet damper throttling at $75\%$ flow, the fan requires $82\%$ of rated shaft power at a motor efficiency of $\eta_{m,\text{throt}} = 94.0\%$. If retrofitted with a VFD ($\eta_{\text{vfd}} = 96.5\%$) running the fan at $75\%$ speed ($45\text{ Hz}$, where part-load motor efficiency is $\eta_{m,\text{vfd}} = 92.5\%$), calculate: (a) electrical input power under throttling versus VFD control; (b) annual electrical energy saved ($\text{kWh/yr}$); and (c) annual electricity cost savings and simple payback period at an industrial tariff of $\text{PHP }10.50/\text{kWh}$ and an installed VFD cost of $\text{PHP }420{,}000$.
>
> **Basis.** Pure friction duct system (ideal affinity cube law applies); constant operating point for $5000\text{ h/yr}$.
>
> **Step 1. Electrical input power under damper throttling.**
> $$P_{\text{sh,throt}} = 0.82(75.0\text{ kW}) = 61.50\text{ kW}$$
> $$P_{\text{elec,throt}} = \frac{61.50\text{ kW}}{0.940} = 65.43\text{ kW}$$
>
> **Step 2. Electrical input power under VFD speed control ($N_2/N_1 = 0.75$).**
> $$P_{\text{sh,vfd}} = (0.75)^3(75.0\text{ kW}) = (0.421875)(75.0\text{ kW}) = 31.64\text{ kW}$$
> $$P_{\text{elec,vfd}} = \frac{31.64\text{ kW}}{(0.925)(0.965)} = 35.45\text{ kW}$$
>
> **Step 3. Power reduction, annual energy saved, and simple payback.**
> $$\Delta P = 65.43 - 35.45 = 29.98\text{ kW}$$
> $$E_{\text{saved}} = (29.98\text{ kW})(5000\text{ h/yr}) = 149{,}894\text{ kWh/yr}$$
> $$\text{Annual savings} = (149{,}894\text{ kWh/yr})(\text{PHP }10.50/\text{kWh}) = \text{PHP }1{,}573{,}888/\text{yr}$$
> $$\text{Payback} = \frac{\text{PHP }420{,}000}{\text{PHP }1{,}573{,}888/\text{yr}} = 0.27\text{ yr} \quad (\approx 3.2\text{ months})$$
>
> > [!success] Answer
> > (a) Throttled input is $65.43\text{ kW}$ versus $35.45\text{ kW}$ on the VFD (saving $29.98\text{ kW}$, or $45.8\%$); (b) Annual energy saved is $149{,}894\text{ kWh/yr}$; (c) Annual savings are $\text{PHP }1.57\text{ million/yr}$, so the VFD installation pays back in $3.2\text{ months}$.

## 4. Harmonic distortion, true power factor, and IEEE Std 519-2022 compliance

While VFDs save substantial shaft energy, their front-end diode rectifiers are **nonlinear loads**. A diode in the 6-pulse bridge conducts only during the brief interval near each line-to-line voltage crest when grid voltage exceeds the DC bus capacitor voltage. Instead of drawing a smooth sine wave, each phase draws two sharp current pulses per half-cycle (the characteristic **double-humped** or "rabbit-ear" waveform in Figure 4.1a) *(Mohan Ch. 5; IEEE Std 519-2022)*.

By Fourier analysis, any balanced $p$-pulse converter injects **characteristic odd harmonic currents** at orders:

$$h = k p \pm 1 \qquad (k = 1, 2, 3, \dots)$$

- **6-pulse VFD ($p = 6$):** Generates $h = 5, 7, 11, 13, 17, 19, 23, 25, \dots$ (triplen harmonics $3, 9, 15$ cancel in balanced three-wire loads). For an ideal square-wave current with an infinite DC choke, $I_h = I_1 / h$ (giving $I_5 = 20\%$, $I_7 = 14.3\%$). Because real low-voltage VFDs use capacitive DC links with finite inductance, the current pulses narrow and **5th and 7th harmonics climb to $30\%$–$60\%$** of fundamental current unless line impedance is added.
- **12-pulse VFD ($p = 12$):** Uses a three-winding phase-shifting transformer ($\Delta$-Y and $\Delta$-$\Delta$ secondaries shifted $30^\circ$ apart) feeding two 6-pulse bridges. The 5th and 7th harmonics cancel in the primary winding; only orders $h = 11, 13, 23, 25, \dots$ remain.
- **18-pulse VFD ($p = 18$):** Uses three bridges shifted by $20^\circ$, which cancels orders up through the 13th harmonic so only $h = 17, 19, 35, 37, \dots$ remain.

### 4.1 RMS current, THD, TDD, and true power factor

From [[Single-Phase and Balanced Three-Phase AC Circuits, Phasors, and Power Factor]], orthogonal harmonics add in root-sum-of-squares. Total RMS phase current, **Current Total Harmonic Distortion ($\text{THD}_I$)**, and **Total Demand Distortion ($\text{TDD}$)** are defined as *(IEEE Std 519-2022)*:

$$I_{\text{rms}} = \sqrt{I_1^2 + \sum_{h=2}^{50} I_h^2}, \qquad \text{THD}_I = \frac{\sqrt{\sum_{h=2}^{50} I_h^2}}{I_1} \times 100\%, \qquad \text{TDD} = \frac{\sqrt{\sum_{h=2}^{50} I_h^2}}{I_L} \times 100\%$$

Here $I_1$ is the *instantaneous* fundamental current, whereas $I_L$ is the facility's **maximum demand load current** (typically averaged over 12 months at the utility metering point). At $100\%$ load, $\text{TDD} = \text{THD}_I$. At $10\%$ idle load, $\text{THD}_I$ can spike above $100\%$ even though actual harmonic amperes are tiny; IEEE Std 519 therefore regulates **TDD** so light-load distortion never triggers false compliance failures.

Harmonic currents also degrade **True Power Factor ($\text{PF}_{\text{true}}$)** even when the fundamental current sits nearly in phase with voltage. True power factor equals the product of **Displacement Power Factor** ($\text{DPF} = \cos\phi_1$, measured at $60\text{ Hz}$) and **Distortion Factor** ($\text{DF}$) *(Mohan Ch. 3)*:

$$\text{PF}_{\text{true}} = \text{DPF} \times \text{DF} = \cos\phi_1 \times \frac{I_1}{I_{\text{rms}}} = \frac{\cos\phi_1}{\sqrt{1 + (\text{THD}_I)^2}}$$

where $\text{THD}_I$ enters the denominator as a decimal (for example, $0.40$ for $40\%$). A bare 6-pulse VFD with $\text{DPF} = 0.96$ and $\text{THD}_I = 60\%$ ($0.60$) has a true power factor of only $0.96 / \sqrt{1 + 0.60^2} = 0.823$.

### 4.2 IEEE Std 519-2022 limits at the Point of Common Coupling (PCC)

**IEEE Std 519-2022** divides harmonic responsibility at the **Point of Common Coupling (PCC)**, the electrical junction between the utility and the customer (or between multiple customers): the utility limits **voltage distortion** (Table 1), while the customer limits **current distortion** (Table 2) based on grid stiffness $I_{\text{sc}} / I_L$, where $I_{\text{sc}}$ is the maximum available short-circuit current at the PCC *(IEEE Std 519-2022, Tables 1 & 2)*:

| Bus voltage $V$ at PCC (Table 1) | Max individual voltage harmonic (%) | Max voltage $\text{THD}_V$ (%) |
|---|---|---|
| $V \le 1.0\text{ kV}$ (e.g., $208\text{ V}$, $480\text{ V}$) | $5.0\%$ | $8.0\%$ |
| $1\text{ kV} < V \le 69\text{ kV}$ (e.g., $4.16\text{ kV}$, $13.8\text{ kV}$) | $3.0\%$ | $5.0\%$ |
| $69\text{ kV} < V \le 161\text{ kV}$ | $1.5\%$ | $2.5\%$ |
| $V > 161\text{ kV}$ | $1.0\%$ | $1.5\%$ |

| Short-circuit ratio $I_{\text{sc}} / I_L$ (Table 2, $120\text{ V}$ to $69\text{ kV}$) | $3 \le h < 11$ | $11 \le h < 17$ | $17 \le h < 23$ | $23 \le h < 35$ | $35 \le h \le 50$ | Max TDD (%) |
|---|---|---|---|---|---|---|
| $< 20$ (weak grid / generator) | $4.0\%$ | $2.0\%$ | $1.5\%$ | $0.6\%$ | $0.3\%$ | **$5.0\%$** |
| $20 < 50$ | $7.0\%$ | $3.5\%$ | $2.5\%$ | $1.0\%$ | $0.5\%$ | **$8.0\%$** |
| $50 < 100$ | $10.0\%$ | $4.5\%$ | $4.0\%$ | $1.5\%$ | $0.7\%$ | **$12.0\%$** |
| $100 < 1000$ | $12.0\%$ | $5.5\%$ | $5.0\%$ | $2.0\%$ | $1.0\%$ | **$15.0\%$** |
| $> 1000$ (very stiff grid) | $15.0\%$ | $7.0\%$ | $6.0\%$ | $2.5\%$ | $1.4\%$ | **$20.0\%$** |

> [!tip] Quick fact
> **IEEE 519 applies at the PCC, never at an individual VFD's input terminals.** If VFDs make up only $15\%$ of a plant's total load, a standard 6-pulse drive with a $3\%$ or $5\%$ AC line reactor (cutting drive $\text{THD}_I$ from $\sim 70\%$ down to $\sim 35\%$–$40\%$) easily passes IEEE 519 at the PCC. When VFDs exceed roughly $30\%$ to $50\%$ of plant demand (such as a chilled-water central plant or pumping station), 12-pulse/18-pulse drives, passive harmonic filters, or an Active Harmonic Filter (AHF) become necessary.

### 4.3 Harmonic mitigation hardware

| Mitigation option | Typical drive $\text{THD}_I$ | Mechanism and engineering trade-off |
|---|---|---|
| **3% or 5% AC line reactor / DC choke** | $35\%$ to $45\%$ | Adds series inductance to widen conduction pulses; lowest cost, also shields rectifier diodes from line voltage spikes |
| **Passive tuned trap filter** | $5\%$ to $10\%$ | Series $L$-$C$ branch shunts 5th/7th harmonics to ground; watch for leading kVAR at light load and upstream resonance |
| **12-pulse / 18-pulse rectifier** | $8\%$–$12\%$ / $4\%$–$6\%$ | Phase-shifting transformer cancels low-order harmonics internally; bulky, heavy, sensitive to supply voltage unbalance |
| **Active Harmonic Filter (AHF)** | $< 5\%$ (at bus) | Parallel IGBT inverter injects equal-and-opposite harmonic currents in real time; handles mixed plant loads dynamically |
| **Active Front End (AFE) VFD** | $< 3\%$ to $5\%$ | Controlled IGBT input bridge draws sinusoidal current at unity PF and supports full four-quadrant regeneration; highest cost |

![[vfd-04-harmonics-and-ieee519.webp|480]]
*Figure 4.1: (a) Distorted double-humped 6-pulse VFD input current waveform compared against its pure $60\text{ Hz}$ fundamental component; (b) Harmonic current spectrum comparing bare 6-pulse, $5\%$ AC line reactor, and 12-pulse drives against IEEE Std 519-2022 limits at $I_{\text{sc}}/I_L = 40$. (Mohan Ch. 5; IEEE Std 519-2022)*

> [!example] Worked Example 4. Harmonics, true power factor, and IEEE Std 519-2022 compliance check
> **Problem.** A $480\text{ V}$ industrial pumping station has an available short-circuit current of $I_{\text{sc}} = 18{,}000\text{ A}$ and a 12-month maximum demand load current of $I_L = 450\text{ A}$ at the utility PCC. At $80\%$ plant load, a power quality analyzer measures fundamental current $I_1 = 360.0\text{ A}$ (at displacement power factor $\text{DPF} = 0.96$ lagging) and harmonic currents $I_5 = 72.0\text{ A}$, $I_7 = 43.2\text{ A}$, $I_{11} = 18.0\text{ A}$, and $I_{13} = 12.6\text{ A}$ (higher orders negligible). Calculate: (a) total harmonic RMS current $I_{\text{harm}}$ and total true RMS current $I_{\text{rms}}$; (b) $\text{THD}_I$ and $\text{TDD}$; (c) distortion factor $\text{DF}$ and true power factor $\text{PF}_{\text{true}}$; and (d) evaluate IEEE Std 519-2022 compliance at the PCC.
>
> **Basis.** Orthogonal Fourier components; IEEE Std 519-2022 Table 2 ($120\text{ V}$ to $69\text{ kV}$).
>
> **Step 1. Part (a) Harmonic RMS and total RMS phase currents.**
> $$I_{\text{harm}} = \sqrt{72.0^2 + 43.2^2 + 18.0^2 + 12.6^2} = \sqrt{5184 + 1866.24 + 324 + 158.76} = \sqrt{7533.0} = 86.79\text{ A}$$
> $$I_{\text{rms}} = \sqrt{I_1^2 + I_{\text{harm}}^2} = \sqrt{360.0^2 + 86.79^2} = \sqrt{129{,}600 + 7533.0} = 370.31\text{ A}$$
>
> **Step 2. Part (b) Current $\text{THD}_I$ and $\text{TDD}$.**
> $$\text{THD}_I = \frac{86.79\text{ A}}{360.0\text{ A}} \times 100\% = 24.11\%$$
> $$\text{TDD} = \frac{86.79\text{ A}}{450.0\text{ A}} \times 100\% = 19.29\%$$
>
> **Step 3. Part (c) Distortion factor and true power factor.**
> $$\text{DF} = \frac{1}{\sqrt{1 + (0.2411)^2}} = \frac{360.0}{370.31} = 0.9721$$
> $$\text{PF}_{\text{true}} = \text{DPF} \times \text{DF} = (0.96)(0.9721) = 0.9333\text{ lagging}$$
>
> **Step 4. Part (d) IEEE Std 519-2022 compliance check.**
> $$\frac{I_{\text{sc}}}{I_L} = \frac{18{,}000\text{ A}}{450\text{ A}} = 40.0 \quad (20 \le I_{\text{sc}}/I_L < 50)$$
> From Table 2, the limits are: $\text{TDD} \le 8.0\%$, $h < 11 \le 7.0\%$, and $11 \le h < 17 \le 3.5\%$ (all as $\%$ of $I_L$). Checking each order:
> - $I_5 / I_L = 72.0 / 450 = 16.00\%$ (**FAILS** $7.0\%$ limit)
> - $I_7 / I_L = 43.2 / 450 = 9.60\%$ (**FAILS** $7.0\%$ limit)
> - $I_{11} / I_L = 18.0 / 450 = 4.00\%$ (**FAILS** $3.5\%$ limit)
> - $I_{13} / I_L = 12.6 / 450 = 2.80\%$ (passes $3.5\%$ limit)
> - $\text{TDD} = 19.29\%$ (**FAILS** $8.0\%$ limit)
>
> > [!success] Answer
> > (a) $I_{\text{harm}} = 86.79\text{ A}$, $I_{\text{rms}} = 370.31\text{ A}$; (b) $\text{THD}_I = 24.11\%$, $\text{TDD} = 19.29\%$; (c) $\text{DF} = 0.972$, $\text{PF}_{\text{true}} = 0.933$ lagging; (d) **Non-compliant** with IEEE Std 519-2022 at $I_{\text{sc}}/I_L = 40$ (5th, 7th, 11th, and overall TDD exceed Table 2 limits); install a passive harmonic filter, Active Harmonic Filter, or 12-pulse/AFE drives.

## 5. Motor-side VFD effects: reflected waves, insulation stress, bearing currents, and thermal derating

Connecting a standard sinusoidal induction motor to a PWM VFD exposes its stator insulation, bearings, and cooling system to three physical stresses that never appear on direct-on-line $60\text{ Hz}$ power *(NEMA MG 1 Part 31; Bose Ch. 7)*.

### 5.1 PWM reflected-wave overvoltage and NEMA MG 1 Part 31

Modern IGBTs switch from $0\text{ V}$ to full DC bus voltage ($650\text{ V}$) in a **rise time** $t_r$ of only $0.05\text{ to }0.20\ \mu\text{s}$, creating steep voltage fronts ($dV/dt \approx 3000\text{ to }10{,}000\text{ V}/\mu\text{s}$, compared with $0.17\text{ V}/\mu\text{s}$ on a $60\text{ Hz}$ sine wave). Each pulse travels down the motor feeder cable as an electromagnetic wave at propagation velocity $v_p \approx 150\text{ to }200\text{ m}/\mu\text{s}$ (roughly half the speed of light, depending on PVC or XLPE insulation).

Because the motor cable's characteristic surge impedance ($Z_0 \approx 50\text{ to }100\ \Omega$) is far lower than the motor winding's high-frequency surge impedance ($Z_m \approx 500\text{ to }5000\ \Omega$), the wave reflects off the motor terminals just like an ocean wave hitting a vertical seawall. The **voltage reflection coefficient** $\Gamma_L$ and resulting **peak motor terminal voltage** $V_{\text{peak}}$ are:

$$\Gamma_L = \frac{Z_m - Z_0}{Z_m + Z_0} \approx 0.80\text{ to }0.95, \qquad L_{\text{crit}} = \frac{v_p\, t_r}{2}$$

When cable length $L \ge L_{\text{crit}}$, the reflected wave adds fully on top of the incoming pulse before the rise edge finishes, nearly **doubling** the DC bus voltage at the motor's first-turn stator coils:

$$V_{\text{peak}} \approx (1 + \Gamma_L)\, V_{\text{dc}} \quad (L \ge L_{\text{crit}}), \qquad V_{\text{peak}} \approx V_{\text{dc}}\left(1 + \Gamma_L \frac{L}{L_{\text{crit}}}\right) \quad (L < L_{\text{crit}})$$

On a $480\text{ V}$ drive ($V_{\text{dc}} \approx 650\text{ V}$), $V_{\text{peak}}$ reaches $1200\text{ to }1350\text{ V}$ (and up to $1600\text{ V}$ with pulse-overlap ringing) on cable runs as short as $10\text{ to }15\text{ m}$. Worse, fast $dV/dt$ edges concentrate $60\%$ to $80\%$ of that surge across the **first few turns** of the stator winding, initiating corona (partial discharge) that erodes standard magnet-wire enamel in months.

> [!info] NEMA MG 1 Part 30 versus Part 31 insulation ratings
> - **NEMA MG 1 Part 30 (general-purpose motors on VFDs):** Standard insulation withstands roughly **$1000\text{ V}$ peak** (for $460\text{ V}$ motors) with rise times $t_r \ge 2.0\ \mu\text{s}$. Running a Part 30 motor on a fast IGBT VFD over long cables requires an output filter.
> - **NEMA MG 1 Part 31 (definite-purpose inverter-duty motors):** Uses corona-resistant magnet wire, upgraded phase-paper insulation, and vacuum-pressure impregnation (VPI) rated to withstand **$1600\text{ V}$ peak** at rise times down to **$t_r = 0.1\ \mu\text{s}$** on $460\text{ V}$ systems.

When motor cable runs exceed safe limits, engineers install output filtering between the VFD and motor:
- **Output load reactor ($3\%$ impedance):** Practical for medium cable lengths ($\sim 30\text{ to }90\text{ m}$); slows $t_r$ modestly.
- **$dV/dt$ filter ($R$-$L$-$C$ network):** Extends rise time to $1.0\text{ to }2.0\ \mu\text{s}$ (pushing $L_{\text{crit}}$ beyond $100\text{ m}$) and clamps $V_{\text{peak}} < 1000\text{ V}$ for runs up to $\sim 300\text{ m}$.
- **Sine-wave filter ($L$-$C$ low-pass):** Strips the carrier completely to deliver a smooth sinusoid to the motor; mandatory for very long runs ($> 300\text{ m}$, such as deep submersible borehole pumps) or step-up transformer VFD outputs.

### 5.2 Common-mode voltage and bearing EDM fluting

In a balanced three-phase sinusoidal supply, the instantaneous sum of the three phase voltages is identically zero ($v_a + v_b + v_c = 0$). In a two-level PWM inverter, every switch state sits at either $+V_{\text{dc}}/2$ or $-V_{\text{dc}}/2$, so the instantaneous sum is **never zero**, producing a high-frequency **common-mode voltage** $v_{\text{cm}} = (v_a + v_b + v_c)/3$ that jumps in steps of $\pm V_{\text{dc}}/6$ and $\pm V_{\text{dc}}/2$ at the carrier frequency.

This common-mode voltage couples through the parasitic stator-to-rotor air-gap capacitance and charges the rotating motor shaft to $10\text{ to }40\text{ V}$ peak. Whenever shaft voltage exceeds the dielectric breakdown strength of the thin ($0.2\text{ to }2\ \mu\text{m}$) bearing grease film, a microscopic arc discharges straight through the steel balls and races (**Electrical Discharge Machining, or EDM**). Millions of discharges carve washboard-like grooves (**fluting**) across the bearing races, causing loud bearing whine and premature mechanical failure within $6$ to $18\text{ months}$.

Standard mechanical-electrical defenses against VFD bearing currents:
1. Install a **shaft grounding ring** (conductive carbon-microfiber brush riding on the shaft) on the drive-end (DE) to bleed capacitive charge harmlessly to the motor frame.
2. For motors above roughly **$100\text{ hp}$ ($75\text{ kW}$, IEC frame 280+)**, also fit an **insulated (ceramic-coated or hybrid ceramic) bearing** on the non-drive end (NDE) to break high-frequency circulating shaft currents.
3. Use **shielded, symmetrical three-conductor VFD cable** with $360^\circ$ shield terminations at both VFD and motor frame to give common-mode currents a low-impedance return path straight back to the drive.

### 5.3 Low-speed TEFC thermal derating

As noted in [[Three-Phase Induction and Synchronous Machines, Motor Starting, and Selection]] (Section 6), a standard **TEFC** (Totally Enclosed Fan-Cooled) motor cools itself with a shaft-mounted fan. Fan airflow drops linearly with speed ($Q_{\text{air}} \propto N$), and cooling effectiveness falls sharply below $30\text{ Hz}$ ($50\%$ speed).
- **Variable-torque loads (centrifugal pumps and fans):** Because load torque falls as $N^2$, motor current and $I^2 R$ heat drop far faster than fan airflow drops (Figure 5.1b). A standard TEFC motor easily runs down to $20\%$–$30\%$ speed without overheating.
- **Constant-torque loads (conveyors, extruders, screw compressors):** Motor current stays near $100\%$ rated even at $15\text{ Hz}$, while shaft-fan airflow drops sharply. Continuous torque must either be **derated** (typically to $50\%$–$70\%$ below $20\text{ Hz}$), or the engineer must specify an inverter-duty **TEBC** (Totally Enclosed Blower-Cooled) motor equipped with an independent constant-speed electric cooling blower rated for continuous full torque down to zero speed (**1000:1 constant-torque turndown**).

![[vfd-05-reflected-wave-and-derating.webp|480]]
*Figure 5.1: (a) Motor terminal peak voltage versus cable length for unfiltered IGBT ($t_r = 0.10\ \mu\text{s}$), output reactor ($0.50\ \mu\text{s}$), and $dV/dt$ filter ($1.50\ \mu\text{s}$) against NEMA MG 1 Part 30 and Part 31 ceilings (Worked Example 5); (b) Continuous torque capability of self-cooled TEFC versus blower-cooled TEBC motors alongside a variable-torque pump load. (NEMA MG 1 Parts 30–31)*

> [!example] Worked Example 5. Reflected-wave cable length check and $dV/dt$ filter sizing
> **Problem.** A $480\text{ V}$ PWM VFD ($V_{\text{dc}} = 650\text{ V}$, IGBT rise time $t_r = 0.10\ \mu\text{s}$) feeds an existing general-purpose NEMA MG 1 Part 30 induction motor ($1000\text{ V}$ peak insulation ceiling) through $L = 45.0\text{ m}$ of shielded VFD cable ($v_p = 160\text{ m}/\mu\text{s}$, surge impedance $Z_0 = 80\ \Omega$). The motor's high-frequency surge impedance is $Z_m = 1200\ \Omega$. (a) Calculate the critical cable length $L_{\text{crit}}$, reflection coefficient $\Gamma_L$, and peak motor terminal voltage $V_{\text{peak}}$ without filtering; check against NEMA MG 1 Part 30 and Part 31 limits. (b) If a $dV/dt$ filter is added at the VFD output to slow the voltage rise time to $t_{r,\text{filt}} = 1.50\ \mu\text{s}$, compute the new $L_{\text{crit,filt}}$ and reduced terminal peak voltage at $L = 45.0\text{ m}$.
>
> **Basis.** Travelling-wave transmission-line reflection theory ($L_{\text{crit}} = v_p t_r / 2$); linear partial-reflection scaling for $L < L_{\text{crit}}$.
>
> **Step 1. Part (a) Unfiltered critical length, reflection coefficient, and peak voltage.**
> $$L_{\text{crit}} = \frac{v_p\, t_r}{2} = \frac{(160\text{ m}/\mu\text{s})(0.10\ \mu\text{s})}{2} = 8.00\text{ m}$$
> $$\Gamma_L = \frac{Z_m - Z_0}{Z_m + Z_0} = \frac{1200 - 80}{1200 + 80} = \frac{1120}{1280} = 0.8750$$
> Because $L = 45.0\text{ m} > L_{\text{crit}} = 8.00\text{ m}$, full wave reflection occurs:
> $$V_{\text{peak}} = (1 + \Gamma_L)\, V_{\text{dc}} = (1 + 0.8750)(650\text{ V}) = 1218.8\text{ V}$$
> This **exceeds** the NEMA MG 1 Part 30 ceiling ($1000\text{ V}$), risking premature winding breakdown, though a Part 31 inverter-duty motor ($1600\text{ V}$) would withstand it safely.
>
> **Step 2. Part (b) Effect of $dV/dt$ filter ($t_{r,\text{filt}} = 1.50\ \mu\text{s}$).**
> $$L_{\text{crit,filt}} = \frac{(160\text{ m}/\mu\text{s})(1.50\ \mu\text{s})}{2} = 120.0\text{ m}$$
> Since $L = 45.0\text{ m} < L_{\text{crit,filt}} = 120.0\text{ m}$, only partial reflection develops:
> $$V_{\text{peak,filt}} = V_{\text{dc}}\left(1 + \Gamma_L \frac{L}{L_{\text{crit,filt}}}\right) = 650\left(1 + 0.8750 \times \frac{45.0}{120.0}\right) = 650(1.3281) = 863.3\text{ V}$$
>
> > [!success] Answer
> > (a) $L_{\text{crit}} = 8.00\text{ m}$, $\Gamma_L = 0.875$, and unfiltered $V_{\text{peak}} = 1219\text{ V}$ (fails Part 30 $1000\text{ V}$ limit; passes Part 31 $1600\text{ V}$); (b) Adding the $dV/dt$ filter pushes $L_{\text{crit,filt}}$ to $120.0\text{ m}$ and lowers terminal peak voltage to $863\text{ V}$, which keeps the existing Part 30 motor within its $1000\text{ V}$ ceiling.

## 6. Practical selection guide: DOL vs. soft starter vs. VFD and harmonic resonance

Choosing between direct-on-line starting, electromechanical reduced-voltage starters, soft starters, and VFDs balances capital cost, mechanical torque demand, process flow variability, and plant power quality (Figure 6.1b):

| Criterion | DOL Starter | Wye-Delta / Autotransformer | Solid-State Soft Starter | Variable Frequency Drive (VFD) |
|---|---|---|---|---|
| **Relative capital cost** | $1\times$ (lowest) | $2\times$ to $3\times$ | $2.5\times$ to $4\times$ | $6\times$ to $12\times$ (highest) |
| **Starting line current** | $5$–$7\,I_{\text{FL}}$ | $2$–$4\,I_{\text{FL}}$ (stepped) | $2.5$–$4.5\,I_{\text{FL}}$ (smooth) | **$1.0$–$1.5\,I_{\text{FL}}$** (lowest) |
| **Starting torque capability** | $1.2$–$1.8\,T_{\text{FL}}$ | $0.33$–$0.64\,T_{\text{DOL}}$ | $0.25$–$0.60\,T_{\text{DOL}}$ ($V^2$ limit) | **$1.0$–$1.5\,T_{\text{FL}}$** (full flux) |
| **Continuous speed control** | No | No | No | **Yes** ($0$ to $120+\text{ Hz}$) |
| **Pump water-hammer control** | No | No | Yes (pump soft-stop) | Yes (controlled ramp) |
| **Running harmonics** | None | None | None (with bypass contactor) | Moderate to high (needs IEEE 519 check) |
| **Best mechanical fit** | Small motors ($< 7.5\text{ kW}$) | Fixed-speed light-start pumps/fans | Large fixed-speed pumps, fans, conveyors needing smooth start/stop | Variable-flow HVAC/pumps, cranes, extruders, process speed control |

### 6.1 Shunt capacitor parallel resonance and detuning reactors

A classic plant commissioning failure occurs when a facility adds **shunt power-factor correction capacitors** (sized as in [[Single-Phase and Balanced Three-Phase AC Circuits, Phasors, and Power Factor]]) onto a substation bus that also feeds large 6-pulse VFDs. Viewed from the harmonic current source, the supply transformer's inductive reactance ($X_s$) sits in **parallel** with the capacitor bank's capacitive reactance ($X_C$). They form a parallel $L$-$C$ resonant tank whose resonant harmonic order $h_r$ is *(IEEE Std 519-2022)*:

$$h_r = \sqrt{\frac{X_C}{X_s}} = \sqrt{\frac{\text{kVA}_{\text{sc}}}{\text{kVAR}_{\text{cap}}}}, \qquad \text{kVA}_{\text{sc}} = \frac{\text{kVA}_{\text{tx}}}{Z_{\text{pu}}}$$

If $h_r$ lands near a characteristic VFD harmonic ($h = 5, 7, 11,$ or $13$), bus impedance $|Z_{\text{bus}}(h)|$ spikes sharply (Figure 6.1a). Even a modest 5th or 7th harmonic current drives severe bus voltage distortion, tripping drives on overvoltage, overheating transformer windings, and blowing capacitor fuses or bulging capacitor cans.

To eliminate parallel resonance, engineers install a **detuned capacitor bank** by placing a series **detuning reactor** ($p = X_{L,\text{det}} / X_C$, commonly **$p = 7\%$** on $60\text{ Hz}$ systems with 5th/7th harmonics, or $14\%$ when 3rd harmonics dominate) directly in series with the capacitors. The bank's series resonant order sits strictly **below** the lowest VFD harmonic:

$$h_{\text{tune}} = \frac{1}{\sqrt{p}} \quad \implies \quad p = 0.07 \text{ gives } h_{\text{tune}} = 3.78 \ (f_{\text{tune}} = 227\text{ Hz} < 300\text{ Hz})$$

Above $227\text{ Hz}$, the detuned bank looks strictly **inductive** to the 5th, 7th, 11th, and 13th harmonics, making parallel resonance with the supply transformer mathematically impossible. Because the series reactor lifts the $60\text{ Hz}$ voltage across the capacitors to $V_C = V_{\text{bus}} / (1 - p)$, the capacitor cans must be specified with a higher voltage rating (for example, $525\text{ V}$ or $600\text{ V}$ cans on a $480\text{ V}$ bus).

> [!warning] Never put power-factor capacitors on the VFD output
> Shunt PF capacitors must **never** be connected between a VFD and its motor. The VFD's high-frequency PWM voltage pulses see near-zero capacitive reactance ($X_C = 1 / [2\pi f_{\text{sw}} C]$), drawing massive switching current spikes that immediately trip the drive on overcurrent or destroy the output IGBT module. Always disconnect existing motor-terminal PF capacitors before retrofitting a VFD.

![[vfd-06-parallel-resonance-and-selection.webp|480]]
*Figure 6.1: (a) Substation bus harmonic impedance $|Z_{\text{bus}}|$ showing severe 7th-harmonic parallel resonance with a bare $350\text{ kVAR}$ capacitor bank versus safe detuning to $h_{\text{tune}} = 3.78$ with a $7\%$ reactor (Worked Example 6); (b) Starting line current and starting torque multiples comparing DOL, soft starters, and VFDs. (IEEE Std 519-2022)*

> [!example] Worked Example 6. Substation parallel harmonic resonance check and detuning reactor sizing
> **Problem.** A $1000\text{ kVA}$, $13.8\text{ kV}/480\text{ V}$, $60\text{ Hz}$ plant substation transformer has a per-unit impedance of $Z_{\text{pu}} = 5.75\%$ (neglect upstream utility impedance). The $480\text{ V}$ bus supplies several 6-pulse VFDs alongside induction motors. Maintenance proposes adding a bare $Q_{\text{cap}} = 350\text{ kVAR}$ shunt capacitor bank to improve plant power factor. (a) Calculate the bus short-circuit capacity $\text{kVA}_{\text{sc}}$ and the resulting parallel resonant harmonic order $h_r$ and frequency $f_r$, and explain why this installation is hazardous. (b) If a **$7\%$ detuning reactor** ($p = 0.07$) is added in series with the capacitor bank, calculate the bank's series tuning order $h_{\text{tune}}$, tuning frequency $f_{\text{tune}}$, and the required continuous voltage rating $V_C$ across the capacitor cans.
>
> **Basis.** Balanced three-phase per-unit short-circuit model; $60\text{ Hz}$ nominal grid.
>
> **Step 1. Part (a) Short-circuit capacity and bare parallel resonant order.**
> $$\text{kVA}_{\text{sc}} = \frac{\text{kVA}_{\text{tx}}}{Z_{\text{pu}}} = \frac{1000\text{ kVA}}{0.0575} = 17{,}391.3\text{ kVA}$$
> $$h_r = \sqrt{\frac{\text{kVA}_{\text{sc}}}{Q_{\text{cap}}}} = \sqrt{\frac{17{,}391.3\text{ kVA}}{350\text{ kVAR}}} = \sqrt{49.689} = 7.05$$
> $$f_r = (7.05)(60\text{ Hz}) = 422.9\text{ Hz}$$
> Because $h_r = 7.05$ sits directly on the **7th characteristic harmonic** ($420\text{ Hz}$) injected by the 6-pulse VFDs, the bus will experience severe harmonic voltage amplification that overheats the capacitors and trips VFDs.
>
> **Step 2. Part (b) Detuned capacitor bank tuning frequency and capacitor voltage rise.**
> $$h_{\text{tune}} = \frac{1}{\sqrt{p}} = \frac{1}{\sqrt{0.07}} = 3.78, \qquad f_{\text{tune}} = (3.78)(60\text{ Hz}) = 226.8\text{ Hz}$$
> Because $f_{\text{tune}} = 226.8\text{ Hz}$ lies safely below the 5th harmonic ($300\text{ Hz}$), the detuned bank behaves inductively at all VFD characteristic harmonics ($h \ge 5$) and prevents parallel resonance.
> $$V_C = \frac{V_{\text{bus}}}{1 - p} = \frac{480\text{ V}}{1 - 0.07} = 516.1\text{ V}$$
> Specify standard **$525\text{ V}$ or $600\text{ V}$** rated capacitor cans (never standard $480\text{ V}$ cans).
>
> > [!success] Answer
> > (a) $\text{kVA}_{\text{sc}} = 17{,}391\text{ kVA}$ gives $h_r = 7.05$ ($422.9\text{ Hz}$), creating dangerous parallel resonance on the 7th VFD harmonic; (b) A $7\%$ detuning reactor tunes the bank to $h_{\text{tune}} = 3.78$ ($226.8\text{ Hz}$), which eliminates resonance and requires capacitor cans rated above $516.1\text{ V}$ (use $525\text{ V}$ or $600\text{ V}$ units).

## 7. Self-checks

> [!question]- 1. Why does a solid-state soft starter still lose starting torque as $V^2$, whereas a VFD delivers full rated torque at low starting current?
> > [!success]- Answer
> > A soft starter keeps supply frequency fixed at $60\text{ Hz}$ while lowering stator voltage, which weakens air-gap flux ($\Phi \propto V/f$) and cuts standstill torque as $V^2$. A VFD lowers voltage and frequency together (constant $V/f$), keeping air-gap flux at $100\%$ while operating at low slip, so the motor produces full rated torque at roughly $1.0$ to $1.5\,I_{\text{FL}}$.

> [!question]- 2. Why must a standard 6-pulse VFD have a dynamic braking resistor (or an Active Front End) to decelerate a high-inertia centrifuge rapidly?
> > [!success]- Answer
> > Rapid deceleration drives rotor speed above synchronous speed ($s < 0$), turning the motor into an induction generator that pumps kinetic energy backward onto the DC bus capacitors. Because a 6-pulse diode bridge cannot return power to the AC grid, DC bus voltage rises rapidly until the drive trips on overvoltage unless a braking chopper dumps that energy into a resistor or an AFE returns it to the grid.

> [!question]- 3. A centrifugal pump runs in a system where $60\%$ of the total head at rated flow is static elevation lift and only $40\%$ is pipe friction. Will cutting pump speed to $50\%$ via a VFD reduce shaft power to $(0.5)^3 = 12.5\%$?
> > [!success]- Answer
> > No. The cube law ($P \propto N^3$) applies only to pure friction systems ($H_{\text{stat}} = 0$). Because pump head falls as $N^2$, cutting speed to $50\%$ drops pump head to $25\%$ of rated, which is well below the $60\%$ static elevation head; the pump would reach dead-head (zero flow) and churn fluid into heat instead of delivering $50\%$ flow.

> [!question]- 4. How can a 6-pulse VFD show a displacement power factor of $0.97$ lagging yet have a true power factor of only $0.84$?
> > [!success]- Answer
> > True power factor equals $\text{DPF} \times \text{DF} = \cos\phi_1 / \sqrt{1 + \text{THD}_I^2}$. Although the 6-pulse diode bridge keeps the $60\text{ Hz}$ fundamental current closely aligned with line voltage ($\cos\phi_1 \approx 0.97$), its narrow double-humped current pulses carry high 5th and 7th harmonic distortion ($\text{THD}_I \approx 58\%$), which lowers the distortion factor to $0.865$ and pulls true power factor down to $0.84$.

> [!question]- 5. Why does IEEE Std 519-2022 specify current limits using Total Demand Distortion (TDD) rather than instantaneous $\text{THD}_I$?
> > [!success]- Answer
> > Instantaneous $\text{THD}_I$ divides harmonic current by the current fundamental $I_1$, so at light load (e.g., $10\%$ load) $\text{THD}_I$ can jump above $100\%$ even when harmonic amperes are too small to distort the utility bus or heat transformers. TDD divides by the facility's maximum demand current $I_L$, matching the actual worst-case thermal and voltage-distortion impact on the grid.

> [!question]- 6. A $480\text{ V}$ VFD drives a $200\text{ hp}$ motor on a $60\text{ m}$ cable run. What two distinct motor-side failure mechanisms threaten the motor if no mitigation is installed?
> > [!success]- Answer
> > First, fast IGBT edges ($t_r \approx 0.1\ \mu\text{s}$, $L_{\text{crit}} \approx 8\text{ m}$) undergo full transmission-line reflection at $60\text{ m}$, nearly doubling DC bus voltage to $\sim 1200\text{ to }1350\text{ V}$ peak and eroding stator turn-to-turn insulation (especially on Part 30 motors). Second, high-frequency PWM common-mode voltage induces capacitive and circulating shaft currents that cause EDM pitting and fluting in the bearings unless mitigated with a shaft grounding ring and an insulated NDE bearing.

> [!question]- 7. Why does adding a $7\%$ detuning reactor in series with a $480\text{ V}$ capacitor bank eliminate 5th- and 7th-harmonic parallel resonance?
> > [!success]- Answer
> > A $7\%$ reactor ($p = X_L / X_C = 0.07$) places the bank's series resonance at $h_{\text{tune}} = 1/\sqrt{0.07} = 3.78$ ($227\text{ Hz}$ on a $60\text{ Hz}$ bus), safely below the 5th harmonic ($300\text{ Hz}$). At every VFD harmonic order $h \ge 5$, the detuned bank has net inductive reactance and can no longer form a parallel resonant tank with the inductive supply transformer.

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Soft-starter voltage pedestal and bypass heat savings
- **Spot it:** Given $I_{\text{DOL}}/I_{\text{FL}}$, $s_{\text{FL}}$, soft-starter pedestal fraction $x$, required breakaway torque $T_{\text{req}}$, or SCR forward voltage drop $V_T$.
- **3-Minute Steps:**
  1. Compute baseline $T_{\text{DOL}}/T_{\text{FL}} = (I_{\text{DOL}}/I_{\text{FL}})^2 s_{\text{FL}}$.
  2. Apply primary-voltage scaling: $I_{\text{st}} = x I_{\text{DOL}}$ and $T_{\text{st}} = x^2 T_{\text{DOL}}$; solve $x_{\min} = \sqrt{T_{\text{req}}/T_{\text{DOL}}}$.
  3. For steady-state SCR heat: $P_{\text{SCR,tot}} = 3(V_T I_{\text{avg,abs}} + r_{\text{on}} I_{\text{FL}}^2)$ with $I_{\text{avg,abs}} = 0.9003\,I_{\text{FL}}$.
- **Traps & conventions:** Never apply $x^2$ to soft-starter line current (unlike an autotransformer, an SCR soft starter has no turns ratio, so $I_{\text{line}} = x I_{\text{DOL}}$).
- **Sanity check:** Unbypassed 3-phase SCR losses sit near $3.5\text{ to }4.5\text{ W}$ per ampere of $I_{\text{FL}}$.

### Pattern 2: VFD DC bus voltage, PWM modulation, and braking resistor
- **Spot it:** Given $V_{LL}$, operating frequency $f$, SPWM vs. SVPWM ceiling, or regenerative braking power $P_{\text{br}}$ and chopper voltage $V_{\text{dc,chop}}$.
- **3-Minute Steps:**
  1. Loaded 6-pulse DC bus: $V_{\text{dc,load}} = 1.350\,V_{LL}$; no-load crest: $V_{\text{dc,nl}} = 1.414\,V_{LL}$.
  2. Linear modulation: $V_{LL,1} = 0.6124\,m_a V_{\text{dc}}$ (SPWM) or max $0.7071\,V_{\text{dc}}$ (SVPWM).
  3. Braking resistor: $R_{\text{br,max}} = V_{\text{dc,chop}}^2 / P_{\text{br,peak}}$ and continuous power $P_{\text{br,cont}} = D_{\text{br}} P_{\text{br,peak}}$.
- **Traps & conventions:** Using $V_{\text{dc,chop}}$ instead of $V_{\text{dc,load}}$ in $R_{\text{br}}$ is mandatory; using $621\text{ V}$ instead of $760\text{ V}$ undersizes the resistance and overloads the chopper IGBT.
- **Sanity check:** On a $460\text{ V}$ VFD, $V_{\text{dc,load}} \approx 621\text{ V}$, chopper turns on near $750\text{--}780\text{ V}$, and overvoltage trip sits near $800\text{--}820\text{ V}$.

### Pattern 3: Centrifugal VFD affinity-law energy savings
- **Spot it:** Fan or pump running at reduced flow $Q_2/Q_1$ for $H$ hours/year, comparing damper/valve throttling against VFD speed control.
- **3-Minute Steps:**
  1. Scale shaft power by the cube law (pure friction): $P_{\text{sh,vfd}} = (Q_2/Q_1)^3 P_{\text{sh,rated}}$.
  2. Convert both cases to electrical input: $P_{\text{elec,throt}} = P_{\text{sh,throt}}/\eta_m$ and $P_{\text{elec,vfd}} = P_{\text{sh,vfd}}/(\eta_m \eta_{\text{vfd}})$.
  3. Multiply $(P_{\text{elec,throt}} - P_{\text{elec,vfd}})$ by annual hours and electricity rate for annual savings and payback.
- **Traps & conventions:** Never forget to divide VFD shaft power by *both* $\eta_m$ and $\eta_{\text{vfd}}$; check whether static head is zero before applying the pure cube law.
- **Sanity check:** At $75\%$ flow, cube-law shaft power is $42.2\%$ of rated ($0.75^3$); at $80\%$ flow, it is $51.2\%$ ($0.80^3$).

### Pattern 4: Harmonics, true power factor, and IEEE Std 519-2022 check
- **Spot it:** Given $I_1$ and harmonic currents $I_5, I_7, I_{11}, I_{13}$, displacement PF, plus PCC $I_{\text{sc}}$ and $I_L$.
- **3-Minute Steps:**
  1. Compute $I_{\text{harm}} = \sqrt{\sum I_h^2}$ and $I_{\text{rms}} = \sqrt{I_1^2 + I_{\text{harm}}^2}$.
  2. Compute $\text{THD}_I = I_{\text{harm}}/I_1$ and $\text{TDD} = I_{\text{harm}}/I_L$.
  3. Compute $\text{PF}_{\text{true}} = \text{DPF} \times (I_1 / I_{\text{rms}})$; look up $I_{\text{sc}}/I_L$ row in IEEE 519 Table 2 and check both TDD and individual orders ($I_h / I_L$).
- **Traps & conventions:** Never divide individual harmonics by $I_1$ when checking IEEE 519 Table 2; every column in Table 2 is expressed as a percentage of maximum demand current **$I_L$**.
- **Sanity check:** True PF is always strictly less than or equal to displacement PF ($\text{PF}_{\text{true}} \le \text{DPF}$).

### Pattern 5: Reflected-wave cable length and parallel harmonic resonance
- **Spot it:** Given IGBT rise time $t_r$, cable velocity $v_p$, cable length $L$, $Z_0$, $Z_m$; or transformer $\text{kVA}_{\text{tx}}$, $Z_{\text{pu}}$, and capacitor $\text{kVAR}_{\text{cap}}$.
- **3-Minute Steps:**
  1. Reflected wave: $L_{\text{crit}} = v_p t_r / 2$; $\Gamma_L = (Z_m - Z_0)/(Z_m + Z_0)$; if $L \ge L_{\text{crit}}$, $V_{\text{peak}} = (1 + \Gamma_L)V_{\text{dc}}$, else scale $\Gamma_L$ by $L/L_{\text{crit}}$.
  2. Parallel resonance: $\text{kVA}_{\text{sc}} = \text{kVA}_{\text{tx}} / Z_{\text{pu}}$ and $h_r = \sqrt{\text{kVA}_{\text{sc}} / \text{kVAR}_{\text{cap}}}$.
  3. Detuning reactor ($p = 0.07$): $h_{\text{tune}} = 1/\sqrt{p} = 3.78$ and capacitor voltage rating $V_C \ge V_{\text{bus}} / (1 - p)$.
- **Traps & conventions:** Keep units consistent in $L_{\text{crit}} = v_p t_r / 2$ ($\text{m}/\mu\text{s} \times \mu\text{s} = \text{m}$).
- **Sanity check:** For $t_r = 0.1\ \mu\text{s}$, $L_{\text{crit}}$ is roughly $7.5\text{ to }10\text{ m}$; any parallel $h_r$ within $\pm 0.5$ of $5, 7, 11,$ or $13$ on a VFD bus is hazardous.

## Appendix A. Formula Sheet

| Topic | Equation | Variables and SI Units |
| :--- | :--- | :--- |
| Soft-starter scaling | $I_{\text{st}} = x I_{\text{DOL}}$, $T_{\text{st}} = x^2 T_{\text{DOL}}$, $\frac{T_{\text{DOL}}}{T_{\text{FL}}} = \left(\frac{I_{\text{DOL}}}{I_{\text{FL}}}\right)^2 s_{\text{FL}}$ | $x = V_{\text{st}}/V_{\text{rated}} < 1$ |
| Steady-state SCR loss | $P_{\text{SCR,tot}} = 3\left(V_T \frac{2\sqrt{2}}{\pi} I_{\text{FL}} + r_{\text{on}} I_{\text{FL}}^2\right)$ | $V_T$ ($\text{V}$), $r_{\text{on}}$ ($\Omega$), $P$ ($\text{W}$) |
| 6-pulse VFD DC bus | $V_{\text{dc,load}} = \frac{3\sqrt{2}}{\pi} V_{LL} \approx 1.350\,V_{LL}$, $V_{\text{dc,nl}} = \sqrt{2}\,V_{LL}$ | $V_{LL}, V_{\text{dc}}$ ($\text{V}$) |
| SPWM & SVPWM output | $V_{LL,1} = 0.6124\,m_a V_{\text{dc}}$ (SPWM, $m_a \le 1$); $V_{LL,\max} = 0.7071\,V_{\text{dc}}$ (SVPWM) | $m_a = \hat{V}_{\text{ctrl}}/\hat{V}_{\text{tri}}$ |
| Dynamic braking resistor | $R_{\text{br,max}} = \frac{V_{\text{dc,chop}}^2}{P_{\text{br,peak}}}$, $P_{\text{br,cont}} = D_{\text{br}} P_{\text{br,peak}}$ | $R_{\text{br}}$ ($\Omega$), $P_{\text{br}}$ ($\text{W}$), $D_{\text{br}}$ (duty) |
| Centrifugal affinity laws | $\frac{Q_2}{Q_1} = \frac{N_2}{N_1}$, $\frac{H_2}{H_1} = \left(\frac{N_2}{N_1}\right)^2$, $\frac{P_{\text{sh},2}}{P_{\text{sh},1}} = \left(\frac{N_2}{N_1}\right)^3$ | Pure friction system ($H_{\text{stat}} = 0$) |
| Converter harmonics | $h = k p \pm 1$ ($k = 1, 2, 3, \dots$) | $p$ = rectifier pulse number ($6, 12, 18$) |
| RMS, $\text{THD}_I$ & $\text{TDD}$ | $I_{\text{rms}} = \sqrt{I_1^2 + \sum_{h=2}^{50} I_h^2}$, $\text{THD}_I = \frac{I_{\text{harm}}}{I_1}$, $\text{TDD} = \frac{I_{\text{harm}}}{I_L}$ | $I_L$ = max demand current ($\text{A}$) |
| True power factor | $\text{PF}_{\text{true}} = \text{DPF} \times \text{DF} = \frac{\cos\phi_1}{\sqrt{1 + \text{THD}_I^2}} = \cos\phi_1 \frac{I_1}{I_{\text{rms}}}$ | $\text{THD}_I$ as decimal |
| Reflected-wave cable limit | $L_{\text{crit}} = \frac{v_p t_r}{2}$, $\Gamma_L = \frac{Z_m - Z_0}{Z_m + Z_0}$, $V_{\text{peak}} = (1 + \Gamma_L) V_{\text{dc}}$ ($L \ge L_{\text{crit}}$) | $v_p$ ($\text{m}/\mu\text{s}$), $t_r$ ($\mu\text{s}$), $L$ ($\text{m}$) |
| Parallel harmonic resonance | $h_r = \sqrt{\frac{\text{kVA}_{\text{sc}}}{\text{kVAR}_{\text{cap}}}}$, $\text{kVA}_{\text{sc}} = \frac{\text{kVA}_{\text{tx}}}{Z_{\text{pu}}}$ | $h_r$ (harmonic order), $f_r = h_r f_1$ |
| Detuned capacitor bank | $h_{\text{tune}} = \frac{1}{\sqrt{p}}$, $V_C = \frac{V_{\text{bus}}}{1 - p}$ | $p = X_{L,\text{det}}/X_C$ (typically $0.07$) |

## Appendix B. Board and Field Traps

1. **Assuming a soft starter provides continuous speed control:** A soft starter only varies voltage during starting and stopping at fixed $60\text{ Hz}$; continuous speed adjustment requires a VFD.
2. **Applying $x^2$ to soft-starter line current:** Unlike an autotransformer (which cuts line current by $k^2$), an SCR soft starter passes motor current directly from the line ($I_{\text{line}} = x I_{\text{DOL}}$) while torque still drops as $x^2$.
3. **Omitting a bypass contactor on continuous-duty soft starters:** Leaving SCRs in series at full speed wastes $3.5\text{ to }4.5\text{ W/A}$, which overheats MCC cabinets and shortens semiconductor life.
4. **Assuming a standard VFD can brake an overhauling load without a resistor:** A 6-pulse diode bridge blocks reverse power flow; rapid deceleration or lowering loads will trip the drive on DC bus overvoltage without a braking chopper/resistor or an AFE.
5. **Applying the affinity cube law to a high-static-head pump:** Static elevation head does not scale with $N^2$; assuming $P \propto N^3$ wildly overestimates energy savings and risks dead-heading the pump.
6. **Forgetting drive efficiency $\eta_{\text{vfd}}$ in VFD energy audits:** Always divide shaft power by $\eta_m \eta_{\text{vfd}}$; at $100\%$ rated flow, a VFD actually uses $2\%$ to $4\%$ *more* electricity than a DOL starter because of converter losses.
7. **Confusing displacement power factor with true power factor on a VFD:** A VFD's high displacement PF ($\sim 0.96$) hides harmonic distortion that lowers true PF and increases feeder RMS heating.
8. **Evaluating IEEE Std 519 limits at the VFD terminals instead of the PCC:** IEEE 519 compliance is judged at the utility Point of Common Coupling using Total Demand Distortion (TDD referenced to $I_L$), never individual drive $\text{THD}_I$ at light load.
9. **Installing power-factor correction capacitors on the output side of a VFD:** High-frequency PWM pulses see near-zero capacitive reactance and causes immediate overcurrent trips or IGBT failure.
10. **Running a standard NEMA MG 1 Part 30 motor on a long VFD cable without filtering:** Full reflected-wave doubling occurs in under $10\text{ m}$ for fast IGBTs ($t_r = 0.1\ \mu\text{s}$), pushing terminal peaks past $1200\text{ V}$ and eroding non-inverter-duty winding insulation.
11. **Ignoring bearing EDM currents on VFD-fed motors:** High-frequency common-mode voltage flutes motor bearing races within months unless mitigated with a shaft grounding ring (and an insulated NDE bearing above $100\text{ hp}$).
12. **Adding un-detuned PF capacitors to a VFD substation bus:** Bare capacitors form a parallel resonant tank with the supply transformer ($h_r = \sqrt{\text{kVA}_{\text{sc}}/\text{kVAR}_{\text{cap}}}$) that amplifies 5th or 7th harmonics; always use $7\%$ detuning reactors with $525\text{ V}$/$600\text{ V}$ rated cans on $480\text{ V}$ buses.

## Appendix C. Source Index and Figure Specifications

### Source Index
- **Power electronics and AC drives textbooks:**
  - Ned Mohan, Tore M. Undeland, & William P. Robbins, *Power Electronics: Converters, Applications, and Design* (3rd ed., Wiley): Ch. 2–3 (power semiconductor losses, harmonic distortion, true power factor), Ch. 5–6 (6-pulse diode rectifiers and phase-controlled AC voltage controllers), Ch. 8 (SPWM/SVPWM voltage-source inverters), Ch. 14 & 18 (induction motor drives and regenerative braking).
  - Bimal K. Bose, *Modern Power Electronics and AC Drives* (Prentice Hall): Ch. 5 (PWM inverter topologies and SVPWM), Ch. 7 (scalar $V/f$ control, field weakening, and motor-side PWM effects), Ch. 8 (vector control / FOC and DTC).
  - Stephen J. Chapman, *Electric Machinery Fundamentals* (5th ed., McGraw-Hill): Ch. 6 (induction motor starting, solid-state soft starters, and VFD speed control).
- **Engineering standards:**
  - **IEEE Std 519-2022**, *IEEE Standard for Harmonic Control in Electric Power Systems*: Table 1 (PCC voltage distortion limits), Table 2 (PCC current TDD and individual harmonic limits for $120\text{ V}$ through $69\text{ kV}$), and parallel resonance / detuning guidelines.
  - **NEMA Standards Publication MG 1**, *Motors and Generators*: Part 30 (general-purpose motors on adjustable-speed drives) and Part 31 (definite-purpose inverter-duty motor $1600\text{ V}$ peak / $0.1\ \mu\text{s}$ rise-time insulation and thermal derating).
- **Coherent prerequisite and sibling packs:** [[Three-Phase Induction and Synchronous Machines, Motor Starting, and Selection]], [[Single-Phase and Balanced Three-Phase AC Circuits, Phasors, and Power Factor]], [[Single-Phase and Three-Phase Transformers - Equivalent Circuits, Regulation, and Efficiency]], and [[DC & AC machinery]].

### Figure Specifications
- `vfd-01-soft-starter-and-vfd-architecture.webp` (Section 1): Two-panel diagram showing (a) antiparallel SCR phase-angle voltage chopping at $\alpha = 60^\circ$ versus a full supply sine wave, and (b) the three-stage PWM VFD power topology (6-pulse rectifier, DC bus link with braking chopper, and 6-IGBT inverter).
- `vfd-02-pwm-synthesis-and-dc-bus.webp` (Section 2): Two-panel plot showing (a) SPWM carrier/reference comparison ($m_a = 0.85$) and synthesized PWM pole output, and (b) DC bus voltage rise during regenerative deceleration with overvoltage trip versus dynamic braking chopper clamping at $760\text{ V}$.
- `vfd-03-control-envelopes-and-affinity.webp` (Section 3): Two-panel plot showing (a) VFD multi-frequency torque-speed curves ($15\text{ Hz}$ to $90\text{ Hz}$) across constant-torque and field-weakening regions, and (b) centrifugal fan/pump input power versus flow comparing damper throttling against VFD cube-law control (Worked Example 3).
- `vfd-04-harmonics-and-ieee519.webp` (Section 4): Two-panel plot showing (a) 6-pulse VFD double-humped input current versus fundamental sine wave, and (b) harmonic current spectrum comparing bare 6-pulse, $5\%$ AC line reactor, and 12-pulse drives against IEEE Std 519-2022 limits at $I_{\text{sc}}/I_L = 40$.
- `vfd-05-reflected-wave-and-derating.webp` (Section 5): Two-panel plot showing (a) PWM reflected-wave peak motor voltage versus cable length for unfiltered ($0.10\ \mu\text{s}$), output reactor ($0.50\ \mu\text{s}$), and $dV/dt$ filter ($1.50\ \mu\text{s}$) against NEMA MG 1 Part 30 and Part 31 ceilings (Worked Example 5), and (b) self-cooled TEFC versus blower-cooled TEBC continuous torque derating curves.
- `vfd-06-parallel-resonance-and-selection.webp` (Section 6): Two-panel plot showing (a) bus impedance magnitude $|Z_{\text{bus}}|$ versus harmonic order for a bare $350\text{ kVAR}$ capacitor bank ($h_r = 7.05$) versus a $7\%$ detuned bank ($h_{\text{tune}} = 3.78$, Worked Example 6), and (b) starting line current and torque multiples across DOL, soft starters, and VFDs.
