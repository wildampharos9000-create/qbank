---
type: reading-pack
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Basic Electronics
topic: "Operational Amplifiers, Thyristors (SCR and TRIAC), and Digital Logic Gates"
subtopic: "Operational Amplifiers, Thyristors (SCR, DIAC, TRIAC, UJT), and Digital Logic Gates"
concepts:
  - op-amp internal stages, open-loop differential gain, and negative feedback
  - ideal op-amp golden rules (zero input current and virtual short)
  - inverting, non-inverting, voltage follower, summing, and difference amplifiers
  - op-amp integrators, differentiators, and open-loop / Schmitt-trigger comparators
  - practical op-amp limits (CMRR, input offset voltage, bias current, slew rate, GBW)
  - four-layer PNPN thyristor structure and two-transistor regenerative latch model
  - SCR V-I characteristics, breakover voltage, latching current, holding current, and commutation
  - SCR half-wave and full-wave phase-angle control and UJT relaxation-oscillator triggering
  - DIAC breakover triggering and TRIAC bidirectional AC power control
  - TTL vs. CMOS logic voltage levels, noise margins, and basic/universal logic gates
  - Boolean algebra laws, De Morgan's theorems, SOP/POS canonical forms, and Karnaugh maps
  - combinational logic building blocks (half/full adders, multiplexers, decoders) and sequential flip-flops/counters
sources:
  - "B.L. Theraja & A.K. Theraja, A Textbook of Electrical Technology, Vol. IV (S. Chand, 23rd ed.), Ch. 64, 68-72"
  - "John Bird, Electrical and Electronic Principles and Technology (Newnes, 2nd ed., 2003), Ch. 19"
  - "T.L. Floyd, Digital Fundamentals (Pearson, 11th ed., 2015), Ch. 3-4, 6-7"
  - "Semiconductor Diodes, Rectifiers, Power Supplies, and Transistors (BJT and FET) (prerequisite reading pack)"
status: unread
board-subject: MESL
tags:
  - reading-pack
  - basic-electronics
  - mesl
  - op-amps
  - thyristors
  - scr
  - triac
  - digital-logic
semester: 3rd Year - 1st Semester
needs:
  - "[[Semiconductor Diodes, Rectifiers, Power Supplies, and Transistors (BJT and FET)]]"
---

# Operational Amplifiers, Thyristors (SCR and TRIAC), and Digital Logic Gates

> [!abstract] Overview
> - **Section 1** builds operational amplifier analysis from internal differential transistor stages to the ideal negative-feedback golden rules, deriving inverting, non-inverting, voltage-follower, and summing amplifiers (Worked Example 1).
> - **Section 2** extends op-amps to differential and three-op-amp instrumentation amplifiers, active integrators and differentiators, and positive-feedback Schmitt-trigger comparators (Worked Example 2).
> - **Section 3** quantifies practical op-amp limits that govern real industrial circuits: common-mode rejection ratio (CMRR), input offset voltage and bias currents, gain-bandwidth product (GBW), and slew-rate distortion (Worked Example 3).
> - **Section 4** develops four-layer thyristor physics and the two-transistor regenerative latch model for the Silicon-Controlled Rectifier (SCR), covering $V$-$I$ curves, latching versus holding current, gate triggering, and commutation (Worked Example 4).
> - **Section 5** applies thyristors to AC phase-angle power control, deriving half-wave SCR and full-wave TRIAC load voltage and power equations alongside UJT relaxation-oscillator and DIAC triggering (Worked Example 5).
> - **Section 6** establishes digital logic hardware from 5 V TTL and CMOS noise margins through all seven logic gates, NAND/NOR universality, Boolean algebra, De Morgan's theorems, and Karnaugh-map minimization (Worked Example 6).
> - **Section 7** covers combinational arithmetic and routing blocks (half/full adders, multiplexers, decoders) and sequential memory circuits (SR latches, edge-triggered JK/D/T flip-flops, and MOD-$N$ ripple counters) (Worked Example 7).
> - **Section 8** provides seven folded self-checks, followed by the **Board-Exam Solving Guide (Under 3 Minutes)** and Appendices A through C.

**Sources.** B.L. Theraja & A.K. Theraja, *A Textbook of Electrical Technology, Vol. IV: Electronic Devices and Circuits* (S. Chand, 23rd ed.), Chapters 64 and 68 through 72, cited as *(Theraja Ch. n, p. x)*; John Bird, *Electrical and Electronic Principles and Technology* (Newnes, 2nd ed., 2003), Chapter 19, cited as *(Bird Ch. 19, p. x)*; and T.L. Floyd, *Digital Fundamentals* (Pearson, 11th ed., 2015), Chapters 3, 4, 6, and 7, cited as *(Floyd Ch. n)*.

**How to read this pack.** Sections 1 through 3 treat analog signal conditioning with operational amplifiers, moving from ideal KCL gain derivations to real bandwidth and slew-rate constraints. Sections 4 and 5 shift to high-power solid-state switching with SCRs, UJTs, DIACs, and TRIACs. Sections 6 and 7 build discrete digital logic from gate truth tables and Karnaugh maps up to flip-flops and frequency-dividing counters. Work through the folded self-checks in Section 8 before reviewing the under-three-minute solving guide and the appendices.

**Assumed background.** This pack builds directly on p-n junction barrier potentials ($V_B \approx 0.7\text{ V}$), single-phase rectifier waveforms, BJT current gains ($\alpha, \beta$) and leakage current $I_{CBO}$, and FET high-input-impedance behavior established in [[Semiconductor Diodes, Rectifiers, Power Supplies, and Transistors (BJT and FET)]]. For broader plant measurement hardware and transducers, pair this pack with [[Electronics & instrumentation devices]]. Downstream topics continue in [[Switched-Mode Power Supplies and Inverter Topologies (optional)]], [[Digital logic, microcontrollers & PLCs]], and [[Actuators, power electronics & drives]].

## 1. Operational amplifier architecture, negative feedback, and ideal circuit models

Open an industrial temperature transmitter or vibration-monitoring card and you will find small black 8-pin integrated circuits (such as the classic LM741 or dual LM358) sitting directly behind the sensor terminals. Each **operational amplifier (op-amp)** packs roughly 20 matched BJTs or FETs onto one silicon die so that mechanical engineers do not have to bias discrete common-emitter stages from [[Semiconductor Diodes, Rectifiers, Power Supplies, and Transistors (BJT and FET)]] by hand *(Theraja Ch. 68, pp. 2504-2506)*. Internally, the chip contains three cascaded blocks: a high-impedance **differential input stage** (which amplifies the voltage difference $v_d = v_+ - v_-$ while rejecting shared noise), an intermediate **high-gain voltage stage** with internal frequency compensation, and a low-impedance **class-AB push-pull output stage** capable of sourcing or sinking load current up to its DC supply rails ($\pm V_{CC}$, typically $\pm 12\text{ V}$ or $\pm 15\text{ V}$).

Without external resistors, an op-amp runs **open-loop** with an enormous DC differential voltage gain $A_{OL}$ between $10^5$ and $10^6$:

$$v_{\text{out}} = A_{OL}(v_+ - v_-)$$

With $A_{OL} = 200\,000$ and $\pm 12\text{ V}$ supply rails (which limit actual output swing to roughly $\pm V_{\text{sat}} = \pm 10.5\text{ V}$ for a standard 741), a differential input of only $52.5\ \mu\text{V}$ slams the output hard into saturation. Moreover, $A_{OL}$ varies wildly with temperature and manufacturing lot. To build a stable linear amplifier, engineers connect a resistor network from the output back to the **inverting ($-$) terminal** (**negative feedback**).

If a fraction $\beta$ of the output voltage feeds back to subtract from the input, the exact closed-loop gain is:

$$A_{CL} = \frac{A_{OL}}{1 + A_{OL}\beta}$$

Whenever the loop gain $A_{OL}\beta \gg 1$, the $1$ in the denominator vanishes and $A_{CL} \approx 1/\beta$. Because $\beta$ depends only on precision external resistors, the amplifier gain becomes virtually immune to internal transistor $\beta$ drift, temperature changes, and aging *(Bird Ch. 19, pp. 265-267)*.

> [!info] Ideal op-amp golden rules (valid ONLY with negative feedback and unsaturated output)
> Treating an op-amp as ideal sets $A_{OL} \to \infty$, input resistance $R_{\text{in}} \to \infty$, and output resistance $R_{\text{out}} = 0$. Whenever negative feedback keeps $v_{\text{out}}$ strictly between $-V_{\text{sat}}$ and $+V_{\text{sat}}$, two rules govern every node equation:
> 1. **Zero input current:** $i_+ = i_- = 0$ (no current enters either input pin).
> 2. **Virtual short:** $v_+ = v_-$ (negative feedback forces the differential input $v_d = v_{\text{out}}/A_{OL} \to 0$).
>
> When the non-inverting pin is grounded ($v_+ = 0$), the inverting pin sits at $v_- = 0\text{ V}$ (**virtual ground**) even though no wire connects it to ground and no current leaks into the op-amp pin. *(Theraja Ch. 68, pp. 2506-2508)*

> [!tip] Quick fact
> Applying KCL at the inverting ($-$) node with $i_- = 0$ and $v_- = v_+$ derives every linear op-amp gain equation in two lines. Always check at the end that $|v_{\text{out}}| \le V_{\text{sat}}$; once the output clips at a rail, negative feedback breaks and the virtual short no longer holds.

Applying KCL at the inverting terminal yields the four foundational linear circuits *(Theraja Ch. 68, pp. 2507-2511; Bird Ch. 19, pp. 268-274)*:

1. **Inverting amplifier:** Ground the $+$ pin ($v_+ = 0 \implies v_- = 0$). Input $v_{\text{in}}$ connects through $R_1$ to the $-$ pin, and $R_f$ feeds back from $v_{\text{out}}$ to the $-$ pin. Because $i_- = 0$, the input current $i_1 = (v_{\text{in}} - 0)/R_1$ must flow entirely through $R_f$ to $v_{\text{out}}$:
   $$\frac{v_{\text{in}}}{R_1} + \frac{v_{\text{out}}}{R_f} = 0 \implies v_{\text{out}} = -\frac{R_f}{R_1}\,v_{\text{in}}, \qquad A_v = -\frac{R_f}{R_1}$$
   The minus sign indicates a $180^\circ$ phase inversion. Because the $-$ node sits at virtual ground, the source sees an input resistance equal to $R_{\text{in}} = R_1$.

2. **Non-inverting amplifier:** Apply $v_{\text{in}}$ directly to the $+$ pin ($v_- = v_+ = v_{\text{in}}$). Resistors $R_f$ and $R_1$ form an unloaded voltage divider from $v_{\text{out}}$ to ground:
   $$v_- = v_{\text{out}}\frac{R_1}{R_1 + R_f} = v_{\text{in}} \implies v_{\text{out}} = \left(1 + \frac{R_f}{R_1}\right)v_{\text{in}}, \qquad A_v = 1 + \frac{R_f}{R_1}$$
   Because $v_{\text{in}}$ enters the $+$ terminal directly ($i_+ = 0$), the ideal input resistance is infinite ($R_{\text{in}} \to \infty$), so the stage does not load high-impedance sensors.

3. **Voltage follower (unity-gain buffer):** Setting $R_f = 0$ (direct wire) and $R_1 \to \infty$ (open circuit) in the non-inverting amplifier gives $v_{\text{out}} = v_{\text{in}}$ ($A_v = +1$). Although voltage gain is unity, the buffer converts a high source impedance (such as a pH electrode or piezo transducer) into a near-zero output impedance so the downstream load does not pull down the sensor voltage.

4. **Inverting summing amplifier (weighted adder):** Connect multiple inputs $v_1, v_2, \dots, v_n$ through separate resistors $R_1, R_2, \dots, R_n$ into the same virtual-ground inverting node. Because each branch terminates at $0\text{ V}$, the inputs do not interact with one another, and KCL sums their currents through $R_f$:
   $$v_{\text{out}} = -R_f\left(\frac{v_1}{R_1} + \frac{v_2}{R_2} + \dots + \frac{v_n}{R_n}\right)$$
   Setting $R_1 = R_2 = \dots = R_n = R_f$ gives a pure inverting adder; setting $R_f = R/n$ yields an inverting averager.

![[be-otd-01-opamp-feedback-and-topologies.webp|480]]
*Figure 1. (a) Open-loop saturation versus negative-feedback closed-loop transfer curve showing rail clipping at $\pm V_{\text{sat}} = \pm 10.5\text{ V}$. (b) The four core negative-feedback op-amp topologies and their ideal equations. Based on Theraja Ch. 68, pp. 2507-2510 and Bird Ch. 19, pp. 268-273.*

> [!example] Worked Example 1: Inverting Gain Error, Saturation Check, and Weighted Summer
> *(Adapted from Theraja Ch. 68, pp. 2508-2510 and Bird Ch. 19, pp. 269-273)*
>
> All circuits use an op-amp powered by $\pm 12\text{ V}$ rails with output saturation limits $\pm V_{\text{sat}} = \pm 10.5\text{ V}$.
> **(a)** An inverting amplifier has $R_1 = 4.7\text{ k}\Omega$, $R_f = 47\text{ k}\Omega$, and $v_{\text{in}} = +0.85\text{ V}$. Find the ideal gain $A_v$, output voltage $v_{\text{out}}$, input resistance $R_{\text{in}}$, and the percentage gain error if the actual open-loop gain is $A_{OL} = 200\,000$.
> **(b)** A non-inverting amplifier has $R_1 = 5\text{ k}\Omega$, $R_f = 20\text{ k}\Omega$, and $v_{\text{in}} = +2.5\text{ V}$. Find the actual output voltage $v_{\text{out}}$.
> **(c)** A three-input inverting summing amplifier has $R_f = 100\text{ k}\Omega$, $R_1 = 20\text{ k}\Omega$ ($v_1 = +1.2\text{ V}$), $R_2 = 50\text{ k}\Omega$ ($v_2 = -2.0\text{ V}$), and $R_3 = 100\text{ k}\Omega$ ($v_3 = +0.5\text{ V}$). Find $v_{\text{out}}$ and the feedback current $i_f$.
>
> **Basis.** Ideal virtual-short model for parts (a)-(c), checked against $\pm 10.5\text{ V}$ rail limits; exact feedback loop equation for the finite-$A_{OL}$ error check in part (a).
>
> **Step 1. Inverting amplifier and finite-$A_{OL}$ error (part a)**
> $$A_{v,\text{ideal}} = -\frac{R_f}{R_1} = -\frac{47\text{ k}\Omega}{4.7\text{ k}\Omega} = -10.00$$
> $$v_{\text{out}} = A_{v,\text{ideal}}\,v_{\text{in}} = (-10.00)(+0.85\text{ V}) = -8.50\text{ V} \quad (\text{within } \pm 10.5\text{ V, linear})$$
> $$R_{\text{in}} = R_1 = 4.7\text{ k}\Omega$$
> The feedback factor from output to inverting node is $\beta = \frac{R_1}{R_1 + R_f} = \frac{4.7\text{ k}\Omega}{4.7\text{ k}\Omega + 47\text{ k}\Omega} = 0.09091$. With $A_{OL} = 200\,000$:
> $$A_{v,\text{actual}} = \frac{-R_f/R_1}{1 + \frac{1}{A_{OL}\beta}} = \frac{-10.00}{1 + \frac{1}{(200\,000)(0.09091)}} = -9.99945$$
> $$\text{Gain error} = \frac{|-9.99945 - (-10.00)|}{10.00} \times 100\% = 0.0055\%$$
>
> **Step 2. Non-inverting amplifier with rail check (part b)**
> $$A_v = 1 + \frac{R_f}{R_1} = 1 + \frac{20\text{ k}\Omega}{5\text{ k}\Omega} = +5.00$$
> $$v_{\text{out,ideal}} = (+5.00)(+2.5\text{ V}) = +12.50\text{ V}$$
> Because $+12.50\text{ V}$ exceeds $+V_{\text{sat}} = +10.5\text{ V}$, the output saturates (clips) at $+10.50\text{ V}$.
>
> **Step 3. Three-input inverting summer (part c)**
> $$i_f = \frac{v_1}{R_1} + \frac{v_2}{R_2} + \frac{v_3}{R_3} = \frac{1.2\text{ V}}{20\text{ k}\Omega} + \frac{-2.0\text{ V}}{50\text{ k}\Omega} + \frac{0.5\text{ V}}{100\text{ k}\Omega} = 60\ \mu\text{A} - 40\ \mu\text{A} + 5\ \mu\text{A} = 25.0\ \mu\text{A}$$
> $$v_{\text{out}} = -R_f\,i_f = -(100\text{ k}\Omega)(25.0\ \mu\text{A}) = -2.50\text{ V}$$
>
> > [!success] Answer
> > **(a)** $A_v = -10.00$, $v_{\text{out}} = -8.50\text{ V}$, $R_{\text{in}} = 4.7\text{ k}\Omega$, finite-$A_{OL}$ error $= 0.0055\%$; **(b)** clips at $v_{\text{out}} = +10.50\text{ V}$; **(c)** $v_{\text{out}} = -2.50\text{ V}$, $i_f = 25.0\ \mu\text{A}$.

## 2. Differential, instrumentation, calculus, and comparator op-amp circuits

Industrial measurements rarely appear as clean ground-referenced voltages. A strain-gauge Wheatstone bridge produces a millivolt difference sitting on top of several volts of DC excitation; an accelerometer signal must be integrated to yield vibration velocity; and a boiler over-temperature switch needs a crisp digital trip signal that does not chatter on sensor noise. Four op-amp circuits solve these tasks directly *(Theraja Ch. 68, pp. 2511-2515; Bird Ch. 19, pp. 274-279)*.

### 2.1 Difference amplifier and three-op-amp instrumentation amplifier

A **difference (subtractor) amplifier** feeds $v_1$ into the inverting input through $R_1$ (with feedback resistor $R_2$) and feeds $v_2$ into a voltage divider $R_3, R_4$ at the non-inverting input. Applying superposition gives:

$$v_{\text{out}} = -\frac{R_2}{R_1}\,v_1 + \left(1 + \frac{R_2}{R_1}\right)\left(\frac{R_4}{R_3 + R_4}\right)v_2$$

When the resistor ratios are matched ($R_2/R_1 = R_4/R_3$), the common-mode terms cancel completely and the output depends strictly on the difference:

$$v_{\text{out}} = \frac{R_2}{R_1}(v_2 - v_1)$$

A single-op-amp difference amplifier has two practical weaknesses: its input resistance is finite ($R_1$ and $R_3 + R_4$), which loads a Wheatstone bridge, and changing the gain requires adjusting two matched resistors simultaneously. Placing two non-inverting buffer-gain op-amps ahead of the subtractor creates the **three-op-amp instrumentation amplifier (INA)** (packaged in ICs such as the INA128 or AD620). The input stage delivers near-infinite input impedance on both leads, and a single external resistor $R_{\text{gain}}$ sets the overall differential gain:

$$A_v = \left(1 + \frac{2R_1}{R_{\text{gain}}}\right)\left(\frac{R_3}{R_2}\right)$$

where $R_1$ is the matched feedback resistor on each input buffer and $R_3/R_2$ is the subtractor stage ratio.

### 2.2 Active integrator and differentiator

Replacing either resistor in an inverting amplifier with a capacitor $C$ (whose current obeys $i_C = C\,dv_C/dt$) turns the op-amp into an analog calculus block *(Theraja Ch. 68, pp. 2512-2514)*:

- **Inverting integrator ($R_1$ at input, $C$ in feedback):** KCL at the virtual ground gives $v_{\text{in}}/R_1 + C\,dv_{\text{out}}/dt = 0$, so:
  $$v_{\text{out}}(t) = -\frac{1}{R_1 C}\int_0^t v_{\text{in}}(\tau)\,d\tau + v_{\text{out}}(0)$$
  A constant DC input produces a linear ramp with slope $-v_{\text{in}}/(R_1 C)$, and a symmetrical square wave integrates into a clean triangular wave. In real circuits, a tiny DC input offset voltage would integrate continuously until the output hit a supply rail, so practical integrators place a large bleeder resistor $R_p \ge 10 R_1$ in parallel with $C$ to cap DC gain at $-R_p/R_1$.
- **Inverting differentiator ($C$ at input, $R_f$ in feedback):** KCL at the virtual ground gives $C\,dv_{\text{in}}/dt + v_{\text{out}}/R_f = 0$, so:
  $$v_{\text{out}}(t) = -R_f C\,\frac{dv_{\text{in}}(t)}{dt}$$
  Because capacitive reactance $X_C = 1/(2\pi f C)$ drops at high frequency, an ideal differentiator amplifies high-frequency electrical noise sharply. Practical differentiators add a small series resistor $R_s$ in front of $C$ to cap high-frequency gain at $-R_f/R_s$.

### 2.3 Open-loop comparators and Schmitt-trigger hysteresis

Removing negative feedback turns the op-amp into a **comparator**: whenever $v_+ > v_-$, $v_{\text{out}}$ snaps to $+V_{\text{sat}}$; whenever $v_+ < v_-$, $v_{\text{out}}$ snaps to $-V_{\text{sat}}$. On a noisy plant signal crossing a fixed threshold $V_{\text{ref}}$, an open-loop comparator chatters rapidly back and forth between rails.

Adding **positive feedback** from $v_{\text{out}}$ to the **non-inverting ($+$) terminal** creates a **Schmitt trigger**, which splits the single threshold into two separated trip points: an **Upper Trigger Point ($V_{\text{UTP}}$)** for rising inputs and a **Lower Trigger Point ($V_{\text{LTP}}$)** for falling inputs.

> [!info] Schmitt-trigger thresholds and hysteresis
> - **Inverting Schmitt trigger** ($v_{\text{in}}$ to $-$ pin; voltage divider $R_1$ to ground and $R_2$ from $v_{\text{out}}$ to $+$ pin):
>   $$V_{\text{UTP}} = +\frac{R_1}{R_1 + R_2}V_{\text{sat}}, \qquad V_{\text{LTP}} = -\frac{R_1}{R_1 + R_2}V_{\text{sat}}$$
> - **Non-inverting Schmitt trigger** ($-$ pin grounded; $v_{\text{in}}$ through $R_1$ to $+$ pin and $R_2$ from $v_{\text{out}}$ to $+$ pin, with $R_2 > R_1$):
>   $$V_{\text{UTP}} = +\frac{R_1}{R_2}V_{\text{sat}}, \qquad V_{\text{LTP}} = -\frac{R_1}{R_2}V_{\text{sat}}$$
> In both circuits, the **hysteresis width** is $V_H = V_{\text{UTP}} - V_{\text{LTP}}$. Any noise peak smaller than $V_H$ cannot falsely re-trigger the output.

> [!tip] Quick fact
> Feedback to the **inverting ($-$)** pin gives linear amplification (virtual short holds). Feedback to the **non-inverting ($+$)** pin gives regenerative latching (Schmitt trigger; virtual short does NOT hold).

![[be-otd-02-opamp-integrator-schmitt.webp|480]]
*Figure 2. (a) Inverting integrator converting a $\pm 5\text{ V}$, $500\text{ Hz}$ square wave into a $\pm 2.5\text{ V}$ triangle wave (Worked Example 2b). (b) Non-inverting Schmitt trigger hysteresis loop showing $V_{\text{UTP}} = +3\text{ V}$, $V_{\text{LTP}} = -3\text{ V}$, and $V_H = 6\text{ V}$ (Worked Example 2c).*

> [!example] Worked Example 2: Instrumentation Amplifier, Active Integrator, and Schmitt Trigger
> *(Basis: Theraja Ch. 68, pp. 2512-2515 and industrial sensor-conditioning standards)*
>
> **(a) Instrumentation amplifier.** A three-op-amp instrumentation amplifier has input-stage resistors $R_1 = 25\text{ k}\Omega$ and $R_{\text{gain}} = 10\text{ k}\Omega$, followed by a matched subtractor with $R_2 = 10\text{ k}\Omega$ and $R_3 = 50\text{ k}\Omega$. Find the total differential voltage gain $A_v$ and the output voltage for a $12\text{ mV}$ strain-gauge bridge output.
> **(b) Active integrator.** An ideal inverting integrator uses $R_1 = 100\text{ k}\Omega$ and $C = 0.01\ \mu\text{F}$. A symmetrical $\pm 5\text{ V}$, $500\text{ Hz}$ square wave drives the input. Find the integration ramp slope and the steady-state peak-to-peak output voltage of the resulting triangular wave.
> **(c) Non-inverting Schmitt trigger.** An op-amp with $\pm V_{\text{sat}} = \pm 12\text{ V}$ has its inverting pin grounded, $R_1 = 10\text{ k}\Omega$ from $v_{\text{in}}$ to the $+$ pin, and $R_2 = 40\text{ k}\Omega$ from $v_{\text{out}}$ to the $+$ pin. Determine $V_{\text{UTP}}$, $V_{\text{LTP}}$, and the hysteresis width $V_H$.
>
> **Basis.** Ideal op-amp golden rules for parts (a) and (b); KCL at the $+$ node at the switching instant ($v_+ = 0$) for part (c).
>
> **Step 1. Instrumentation amplifier gain and output (part a)**
> $$A_{v1} = 1 + \frac{2R_1}{R_{\text{gain}}} = 1 + \frac{2(25\text{ k}\Omega)}{10\text{ k}\Omega} = 6.00$$
> $$A_{v2} = \frac{R_3}{R_2} = \frac{50\text{ k}\Omega}{10\text{ k}\Omega} = 5.00$$
> $$A_v = A_{v1} A_{v2} = (6.00)(5.00) = 30.00$$
> $$v_{\text{out}} = A_v\,v_d = (30.00)(12\text{ mV}) = 360\text{ mV} = 0.360\text{ V}$$
>
> **Step 2. Integrator slope and triangular peak-to-peak swing (part b)**
> $$R_1 C = (100 \times 10^3\,\Omega)(0.01 \times 10^{-6}\text{ F}) = 1.00 \times 10^{-3}\text{ s} = 1.00\text{ ms}$$
> During the positive half-cycle ($v_{\text{in}} = +5\text{ V}$), the half-period is $T/2 = \frac{1}{2(500\text{ Hz})} = 1.00\text{ ms}$:
> $$\frac{dv_{\text{out}}}{dt} = -\frac{v_{\text{in}}}{R_1 C} = -\frac{5\text{ V}}{1.00\text{ ms}} = -5.00\text{ V/ms} = -5000\text{ V/s}$$
> $$\Delta v_{\text{out}} = V_{\text{pp}} = \left|-5.00\text{ V/ms}\right|(1.00\text{ ms}) = 5.00\text{ V}_{\text{pp}} \quad (\text{swings } \pm 2.50\text{ V})$$
>
> **Step 3. Non-inverting Schmitt trigger thresholds (part c)**
> When $v_{\text{out}} = -V_{\text{sat}} = -12\text{ V}$, switching occurs as $v_{\text{in}}$ rises until $v_+ = 0\text{ V}$:
> $$\frac{V_{\text{UTP}} - 0}{R_1} + \frac{-V_{\text{sat}} - 0}{R_2} = 0 \implies V_{\text{UTP}} = \frac{R_1}{R_2}V_{\text{sat}} = \frac{10\text{ k}\Omega}{40\text{ k}\Omega}(12\text{ V}) = +3.00\text{ V}$$
> By symmetry, when $v_{\text{out}} = +12\text{ V}$, the output trips low at:
> $$V_{\text{LTP}} = -\frac{R_1}{R_2}V_{\text{sat}} = -3.00\text{ V}$$
> $$V_H = V_{\text{UTP}} - V_{\text{LTP}} = +3.00\text{ V} - (-3.00\text{ V}) = 6.00\text{ V}$$
>
> > [!success] Answer
> > **(a)** $A_v = 30.00$, $v_{\text{out}} = 0.360\text{ V}$; **(b)** ramp slope $= \pm 5.00\text{ V/ms}$, $V_{\text{pp}} = 5.00\text{ V}$ ($\pm 2.50\text{ V}$); **(c)** $V_{\text{UTP}} = +3.00\text{ V}$, $V_{\text{LTP}} = -3.00\text{ V}$, $V_H = 6.00\text{ V}$.

## 3. Practical op-amp limitations (CMRR, offset, slew rate, and bandwidth)

The ideal model predicts accurate DC gains at low frequencies, yet real op-amps introduce four measurable error mechanisms that appear directly on datasheets and board exams *(Theraja Ch. 68, pp. 2505-2506; Bird Ch. 19, p. 266)*:

1. **Common-Mode Rejection Ratio (CMRR):** Long sensor leads running beside $60\text{ Hz}$ motor cables pick up equal noise voltage $v_{cm}$ on both inputs. A real op-amp amplifies the wanted differential signal $v_d$ by $A_d$ and leaks a small common-mode component $A_{cm} v_{cm}$ into the output:
   $$v_{\text{out}} = A_d v_d + A_{cm} v_{cm}, \qquad \text{CMRR} = \frac{A_d}{A_{cm}}, \qquad \text{CMRR}_{\text{dB}} = 20\log_{10}\left(\frac{A_d}{A_{cm}}\right)$$
   Higher CMRR means stronger rejection of shared mains hum (a standard 741 has $\text{CMRR}_{\text{dB}} \approx 90\text{ dB}$, or $31\,623:1$).

2. **Input offset voltage ($V_{IO}$) and input bias currents ($I_B, I_{IO}$):** Slight mismatches between the two input-stage BJTs mean that even with both inputs shorted to ground, a small nonzero DC voltage appears at the output. **Input offset voltage $V_{IO}$** (typically $1\text{–}5\text{ mV}$ for a 741) is the equivalent input DC voltage needed to zero the output; it is amplified by the non-inverting noise gain $(1 + R_f/R_1)$ in both inverting and non-inverting circuits:
   $$V_{\text{out(offset)}} = \left(1 + \frac{R_f}{R_1}\right)V_{IO}$$
   Similarly, BJT input stages draw small DC base currents $I_{B1}$ and $I_{B2}$ (typically $80\text{ nA}$ for a 741; picoamperes for FET-input op-amps like the TL081). Their average is the **input bias current** $I_B = (I_{B1} + I_{B2})/2$ and their mismatch is the **input offset current** $I_{IO} = |I_{B1} - I_{B2}|$. Placing a compensating resistor $R_{\text{comp}} = R_1 \parallel R_f$ in series with the non-inverting input equalizes the DC resistance seen by both pins and cancels the bias-current offset error.

3. **Gain-Bandwidth Product (GBW / $f_T$):** To prevent high-frequency oscillation under negative feedback, general-purpose op-amps include an internal compensating capacitor that rolls off the open-loop gain at $-20\text{ dB/decade}$ starting around $10\text{ Hz}$ (for a 741) until gain hits unity ($0\text{ dB}$) at the **unity-gain frequency $f_T$** (about $1\text{ MHz}$). Along that constant $-20\text{ dB/decade}$ slope, the product of closed-loop voltage gain magnitude and $-3\text{ dB}$ bandwidth stays constant:
   $$|A_{CL}| \cdot f_{3\text{dB}} = \text{GBW} = f_T$$
   Doubling the closed-loop gain cuts the usable small-signal bandwidth exactly in half.

4. **Slew rate (SR) and full-power bandwidth:** Inside the op-amp, a finite tail current charges the internal compensating capacitor, imposing a hard speed limit on how fast $v_{\text{out}}$ can change:
   $$\text{SR} = \left.\frac{dv_{\text{out}}}{dt}\right|_{\max} \quad (\text{typically in V/}\mu\text{s; } 0.5\text{ V/}\mu\text{s for an LM741})$$
   For a sine wave $v_{\text{out}}(t) = V_p \sin(2\pi f t)$, the steepest slope occurs at the zero crossing and equals $2\pi f V_p$. To avoid **slew-rate distortion** (which flattens a sine wave into a triangular wave), the signal frequency must stay at or below the **full-power bandwidth**:
   $$f_{\max} = \frac{\text{SR}}{2\pi V_p}$$

> [!tip] Quick fact
> Small-signal bandwidth ($f_{3\text{dB}} = \text{GBW}/|A_{CL}|$) depends on **gain**, whereas large-signal slew-rate bandwidth ($f_{\max} = \text{SR}/(2\pi V_p)$) depends on **peak output amplitude $V_p$**. Always compute both and take the lower frequency as the true undistorted limit.

![[be-otd-03-opamp-bode-and-slewrate.webp|480]]
*Figure 3. (a) LM741 open-loop and closed-loop Bode magnitude plots illustrating constant gain-bandwidth product ($\text{GBW} = 1\text{ MHz}$). (b) Slew-rate distortion of an $8\text{ V}_{\text{pk}}$, $25\text{ kHz}$ sine wave exceeding the $9.95\text{ kHz}$ full-power bandwidth (Worked Example 3).*

> [!example] Worked Example 3: Bandwidth, Slew Rate, CMRR, and Offset Audit of an LM741 Stage
> *(Basis: Theraja Ch. 68, pp. 2505-2506; LM741 datasheet parameters)*
>
> A non-inverting amplifier built with an LM741 ($\text{GBW} = 1.0\text{ MHz}$, $\text{SR} = 0.5\text{ V}/\mu\text{s}$, $\text{CMRR}_{\text{dB}} = 90\text{ dB}$, $V_{IO} = 2\text{ mV}$) uses $R_1 = 1\text{ k}\Omega$ and $R_f = 24\text{ k}\Omega$ ($A_{CL} = 25$). Calculate: (a) the small-signal $-3\text{ dB}$ bandwidth $f_{3\text{dB}}$, (b) the maximum undistorted frequency $f_{\max}$ for a sinusoidal output of peak amplitude $V_p = 8.0\text{ V}$, (c) the output $60\text{ Hz}$ hum voltage produced by a $2.0\text{ V}_{\text{rms}}$ common-mode input noise, and (d) the worst-case DC output offset due to $V_{IO}$ plus the ideal bias-compensating resistor $R_{\text{comp}}$.
>
> **Basis.** Constant gain-bandwidth relation, sinusoidal slew-rate limit, dB-to-linear CMRR definition, and non-inverting noise gain.
>
> **Step 1. Small-signal $-3\text{ dB}$ bandwidth (part a)**
> $$f_{3\text{dB}} = \frac{\text{GBW}}{A_{CL}} = \frac{1.0 \times 10^6\text{ Hz}}{25} = 40.0\text{ kHz}$$
>
> **Step 2. Full-power bandwidth from slew rate (part b)**
> Convert $\text{SR} = 0.5\text{ V}/\mu\text{s} = 0.5 \times 10^6\text{ V/s}$:
> $$f_{\max} = \frac{\text{SR}}{2\pi V_p} = \frac{0.5 \times 10^6\text{ V/s}}{2\pi(8.0\text{ V})} = 9947\text{ Hz} \approx 9.95\text{ kHz}$$
> Even though small signals pass up to $40\text{ kHz}$, an $8\text{ V}_{\text{pk}}$ sine wave begins distorting above $9.95\text{ kHz}$.
>
> **Step 3. Common-mode noise leakage (part c)**
> $$\text{CMRR} = 10^{\text{CMRR}_{\text{dB}}/20} = 10^{90/20} = 10^{4.5} = 31\,623$$
> $$A_{cm} = \frac{A_d}{\text{CMRR}} = \frac{25}{31\,623} = 7.906 \times 10^{-4}$$
> $$v_{cm,\text{out}} = A_{cm}\,v_{cm,\text{in}} = (7.906 \times 10^{-4})(2.0\text{ V}_{\text{rms}}) = 1.58\text{ mV}_{\text{rms}}$$
>
> **Step 4. Output DC offset voltage and bias-compensation resistor (part d)**
> $$V_{\text{out(offset)}} = A_{CL}\,V_{IO} = (25)(2\text{ mV}) = 50.0\text{ mV}$$
> $$R_{\text{comp}} = R_1 \parallel R_f = \frac{(1\text{ k}\Omega)(24\text{ k}\Omega)}{1\text{ k}\Omega + 24\text{ k}\Omega} = \frac{24}{25}\text{ k}\Omega = 960\,\Omega$$
>
> > [!success] Answer
> > **(a)** $f_{3\text{dB}} = 40.0\text{ kHz}$; **(b)** $f_{\max} = 9.95\text{ kHz}$; **(c)** $v_{cm,\text{out}} = 1.58\text{ mV}_{\text{rms}}$; **(d)** $V_{\text{out(offset)}} = 50.0\text{ mV}$, $R_{\text{comp}} = 960\,\Omega$.

## 4. Thyristor physics and Silicon-Controlled Rectifier (SCR) operation

Step inside a plant motor-control center or battery-charger cabinet and you will see heavy stud-mounted or TO-220 **Silicon-Controlled Rectifiers (SCRs)** bolted onto finned aluminum heatsinks. A BJT or power MOSFET from [[Semiconductor Diodes, Rectifiers, Power Supplies, and Transistors (BJT and FET)]] requires continuous base or gate drive to stay conducting; remove the drive and it turns off. An **SCR** is the flagship member of the **thyristor** family: a four-layer ($p$-$n$-$p$-$n$), three-junction ($J_1, J_2, J_3$), three-terminal (**anode A**, **cathode K**, and **gate G**) unidirectional latching switch *(Theraja Ch. 64, pp. 2390-2399)*. One brief microsecond gate pulse latches the SCR into low-resistance conduction carrying tens to thousands of amperes, after which the gate loses control completely.

### 4.1 Two-transistor regenerative latch model

Why does a $p$-$n$-$p$-$n$ stack latch permanently after a tiny trigger pulse? Split the two middle layers diagonally into two cross-coupled BJTs: an upper **PNP transistor ($Q_1$)** with common-base current gain $\alpha_1$ and a lower **NPN transistor ($Q_2$)** with gain $\alpha_2$. The collector of $Q_1$ feeds the base of $Q_2$, and the collector of $Q_2$ feeds the base of $Q_1$. Using the BJT collector-current relation $I_C = \alpha I_E + I_{CBO}$ from [[Semiconductor Diodes, Rectifiers, Power Supplies, and Transistors (BJT and FET)]], summing currents at the middle junction yields:

$$I_A = \frac{\alpha_2 I_G + I_{CBO1} + I_{CBO2}}{1 - (\alpha_1 + \alpha_2)}$$

At very low leakage current, silicon BJT gains $\alpha_1$ and $\alpha_2$ are small, so $\alpha_1 + \alpha_2 \ll 1$ and $I_A$ remains tiny (microamperes). Injecting a positive gate current pulse $I_G$ into the base of $Q_2$ raises $I_{C2}$, which drives base current into $Q_1$, which raises $I_{C1}$ and feeds even more base current back into $Q_2$. Because $\alpha_1$ and $\alpha_2$ rise steeply with emitter current, the sum $\alpha_1 + \alpha_2$ races toward $1$. The denominator $1 - (\alpha_1 + \alpha_2)$ drops toward zero, internal regenerative feedback takes over, and both transistors slam into hard saturation. At that instant, anode current $I_A$ is limited solely by the external load resistance, and removing $I_G$ has no effect *(Theraja Ch. 64, pp. 2394-2396)*.

### 4.2 SCR $V$-$I$ characteristics, latching vs. holding current, and commutation

With anode positive relative to cathode ($V_{AK} > 0$), junctions $J_1$ and $J_3$ are forward-biased while the center junction $J_2$ is reverse-biased, creating three distinct operating regions:

1. **Forward blocking (OFF state):** $J_2$ blocks current flow until $V_{AK}$ reaches the **forward breakover voltage $V_{BO}$** (or until gate current $I_G$ is applied). Increasing $I_G$ lowers the effective breakover voltage; with normal rated gate current $I_{GT}$, the SCR fires cleanly at low forward voltage.
2. **Forward conduction (ON state):** Once triggered, $V_{AK}$ drops to a low on-state voltage of roughly $1.0\text{–}1.5\text{ V}$ while $I_A$ rises along a steep diode-like curve.
3. **Reverse blocking (OFF state, $V_{AK} < 0$):** Outer junctions $J_1$ and $J_3$ are reverse-biased, so the SCR blocks reverse voltage just like a rectifier diode until reverse breakdown $-V_{BR}$.

> [!info] Latching current ($I_L$) vs. Holding current ($I_H$)
> - **Latching current ($I_L$):** The minimum anode current required during **turn-on** so that the SCR stays latched ON immediately after the gate pulse is removed.
> - **Holding current ($I_H$):** The minimum anode current required during **conduction** to keep the SCR ON; dropping $I_A$ below $I_H$ causes the device to snap back to its OFF (blocking) state.
>
> For every physical SCR, **$I_L > I_H$** (typically $I_L \approx 2 I_H$ to $3 I_H$). *(Theraja Ch. 64, p. 2398)*

**Turn-on methods.** Gate current triggering is the only desirable method in normal design. Four unintended triggers can fire an SCR accidentally: exceeding $V_{BO}$ (overvoltage), excessive rate of voltage rise **$dv/dt$ triggering** (displacement current $i = C_{J2}\,dv/dt$ through the junction capacitance of $J_2$ acts like a gate pulse), excessive junction temperature (raising $I_{CBO}$), and light incident on the junction (exploited deliberately in a light-activated SCR, or LASCR). Designers connect a series **$RC$ snubber network** across the anode and cathode to limit $dv/dt$ and prevent false firing from inductive switching spikes.

**Turn-off (commutation).** Because the gate cannot turn an SCR off, the external circuit must drive $I_A$ below $I_H$ for at least the device turn-off time $t_q$ (typically $10\text{–}200\ \mu\text{s}$):
- **Natural (line) commutation:** In AC circuits, the mains voltage crosses zero and reverses every half-cycle, automatically driving $I_A \to 0$ and resetting the SCR.
- **Forced commutation:** In DC circuits, an external switch, shunt path, or pre-charged commutation capacitor must momentarily divert or reverse-bias the anode current below $I_H$.

> [!tip] Quick fact
> Memorize the inequality **$I_L > I_H$**: latching current is a **turn-on** requirement (higher), whereas holding current is a **turn-off** threshold (lower). On AC mains, natural zero-crossing turns the SCR off automatically every half-cycle.

![[be-otd-04-scr-structure-and-vi.webp|480]]
*Figure 4. (a) Four-layer $p$-$n$-$p$-$n$ SCR structure and its cross-coupled PNP/NPN two-transistor regenerative model. (b) SCR $V$-$I$ characteristic showing forward blocking, gate-controlled breakover ($I_{G2} > I_{G1} > 0$), latching current $I_L$, holding current $I_H$, and reverse breakdown. Based on Theraja Ch. 64, pp. 2394-2398.*

> [!example] Worked Example 4: SCR DC Latching Loop, Holding Limit, and Gate Resistor Sizing
> *(Basis: Theraja Ch. 64, pp. 2397-2399)*
>
> An SCR switches a DC resistive load $R_L = 120\,\Omega$ from a $V_S = 48\text{ V}$ DC supply. Datasheet parameters are: on-state drop $V_{AK(\text{on})} = 1.2\text{ V}$, latching current $I_L = 40\text{ mA}$, holding current $I_H = 15\text{ mA}$, gate trigger voltage $V_{GT} = 0.8\text{ V}$, and minimum gate trigger current $I_{GT} = 25\text{ mA}$.
> **(a)** After firing, find the steady-state anode current $I_A$, SCR power dissipation $P_{\text{SCR}}$, and load power $P_L$.
> **(b)** Find the maximum load resistance $R_{L,\max}$ that still permits initial latching after a short gate pulse, and the maximum resistance that still keeps an already-conducting SCR latched ON.
> **(c)** Size the series gate resistor $R_G$ for a $12\text{ V}$ trigger pulse using a $2\times$ gate-current overdrive ($I_G = 50\text{ mA}$).
>
> **Basis.** Series DC loop KVL in forward conduction; $I_A \ge I_L$ for latching and $I_A \ge I_H$ for holding.
>
> **Step 1. On-state anode current and power dissipation (part a)**
> $$I_A = \frac{V_S - V_{AK(\text{on})}}{R_L} = \frac{48\text{ V} - 1.2\text{ V}}{120\,\Omega} = \frac{46.8\text{ V}}{120\,\Omega} = 0.390\text{ A} = 390\text{ mA}$$
> Because $390\text{ mA} \gg I_L = 40\text{ mA}$, the SCR latches solidly.
> $$P_{\text{SCR}} = V_{AK(\text{on})}\,I_A = (1.2\text{ V})(0.390\text{ A}) = 0.468\text{ W}$$
> $$P_L = I_A^2 R_L = (0.390\text{ A})^2(120\,\Omega) = 18.25\text{ W}$$
>
> **Step 2. Maximum load resistance for latching and holding (part b)**
> To latch after a short gate pulse ($I_A \ge I_L = 40\text{ mA}$):
> $$R_{L,\max(\text{latch})} = \frac{V_S - V_{AK(\text{on})}}{I_L} = \frac{46.8\text{ V}}{0.040\text{ A}} = 1170\,\Omega = 1.17\text{ k}\Omega$$
> To remain ON once already latched ($I_A \ge I_H = 15\text{ mA}$):
> $$R_{L,\max(\text{hold})} = \frac{V_S - V_{AK(\text{on})}}{I_H} = \frac{46.8\text{ V}}{0.015\text{ A}} = 3120\,\Omega = 3.12\text{ k}\Omega$$
>
> **Step 3. Gate current-limiting resistor (part c)**
> $$R_G = \frac{V_{G,\text{src}} - V_{GT}}{I_G} = \frac{12\text{ V} - 0.8\text{ V}}{0.050\text{ A}} = \frac{11.2\text{ V}}{0.050\text{ A}} = 224\,\Omega \quad (\text{use standard } 220\,\Omega)$$
>
> > [!success] Answer
> > **(a)** $I_A = 390\text{ mA}$, $P_{\text{SCR}} = 0.468\text{ W}$, $P_L = 18.25\text{ W}$; **(b)** $R_{L,\max(\text{latch})} = 1.17\text{ k}\Omega$, $R_{L,\max(\text{hold})} = 3.12\text{ k}\Omega$; **(c)** $R_G = 224\,\Omega$ ($220\,\Omega$ standard).

## 5. SCR phase-angle control, UJT triggering, DIACs, and TRIAC AC power control

Controlling an industrial electric furnace, universal-motor drill, or lighting bank with a series rheostat wastes massive $I^2R$ heat inside the control resistor. **Phase-angle control** avoids that waste by using an SCR or TRIAC as a fast switch that blocks the start of each AC half-cycle and turns ON at a chosen **firing (delay) angle $\alpha$** ($0^\circ \le \alpha \le 180^\circ$). The device then conducts for the remaining **conduction angle $\theta = 180^\circ - \alpha$** until the AC waveform crosses zero and commutates the switch OFF *(Theraja Ch. 64, pp. 2399-2405)*.

### 5.1 Phase-controlled load voltage and power equations

Consider a sinusoidal AC source $v_s(\omega t) = V_m \sin(\omega t)$ (where $V_m = \sqrt{2}\,V_{\text{rms}}$) feeding a purely resistive load $R_L$ through an ideal thyristor fired at angle $\alpha$ (in radians inside integrals and formulas):

- **Single-phase half-wave SCR** (conducts from $\alpha$ to $\pi$ once per $2\pi$ cycle):
  $$V_{\text{dc}} = \frac{1}{2\pi}\int_{\alpha}^{\pi} V_m \sin(\omega t)\,d(\omega t) = \frac{V_m}{2\pi}(1 + \cos\alpha)$$
  $$V_{\text{rms}} = V_m\sqrt{\frac{1}{4\pi}\left[(\pi - \alpha) + \frac{\sin 2\alpha}{2}\right]}$$
- **Single-phase full-wave controlled rectifier (SCR bridge / center-tap)** or **symmetrical TRIAC AC controller** (conducts from $\alpha$ to $\pi$ in the positive half-cycle and from $\pi + \alpha$ to $2\pi$ in the negative half-cycle):
  - For a **full-wave controlled rectifier** (unidirectional DC load):
    $$V_{\text{dc}} = \frac{V_m}{\pi}(1 + \cos\alpha)$$
  - For a **TRIAC AC controller** (bidirectional AC load), the average DC voltage is $0\text{ V}$ by symmetry, while the **RMS load voltage** is identical to the full-wave controlled rectifier:
    $$V_{\text{rms}} = V_m\sqrt{\frac{1}{2\pi}\left[(\pi - \alpha) + \frac{\sin 2\alpha}{2}\right]}$$
  - Resistive load power in both cases is $P_L = V_{\text{rms}}^2 / R_L$. Notice the sanity-check limits: at $\alpha = 0^\circ$, $V_{\text{dc}}$ reduces to $V_m/\pi$ (half-wave) or $2V_m/\pi$ (full-wave) from [[Semiconductor Diodes, Rectifiers, Power Supplies, and Transistors (BJT and FET)]], and $V_{\text{rms}}$ equals $V_m/\sqrt{2} = V_{\text{rms,in}}$ for the TRIAC; at $\alpha = 90^\circ$, full-wave TRIAC power drops to exactly $50\%$ of full AC power; at $\alpha = 180^\circ$, output drops to zero.

### 5.2 UJT relaxation-oscillator triggering

Simple $RC$ phase-shift gate circuits drift with temperature and cannot trigger reliably beyond $\alpha = 90^\circ$. Industrial SCR panels instead use a **Unijunction Transistor (UJT)** (such as the 2N2646) in a relaxation oscillator to fire sharp, steep-edged current pulses into the SCR gate *(Theraja Ch. 64, pp. 2401-2403)*.

A UJT has a single p-n emitter junction alloyed onto a lightly doped n-type silicon bar between two ohmic base contacts, $B_1$ and $B_2$. The bar forms a voltage divider with **interbase resistance** $R_{BB} = R_{B1} + R_{B2}$ (typically $4\text{–}10\text{ k}\Omega$) and **intrinsic stand-off ratio**:

$$\eta = \frac{R_{B1}}{R_{B1} + R_{B2}} \quad (\text{typically } 0.5\text{ to } 0.8)$$

With supply voltage $V_{BB}$ across $B_2$-$B_1$, the emitter junction remains reverse-biased while timing capacitor $C$ charges through $R_E$ until $v_E$ reaches the **peak-point firing voltage**:

$$V_P = \eta V_{BB} + V_D \quad (V_D \approx 0.7\text{ V})$$

At $v_E = V_P$, holes flood the lower bar, collapsing $R_{B1}$ into a **negative-resistance region** and discharging $C$ rapidly through $B_1$ to generate a sharp trigger pulse across the SCR gate. The oscillation period (or first-pulse firing delay) is:

$$T \approx R_E C \ln\left(\frac{1}{1 - \eta}\right)$$

### 5.3 DIAC and TRIAC bidirectional AC power control

Because an SCR conducts in one direction only, controlling full AC power with SCRs requires two anti-parallel SCRs with isolated gate drivers. A **TRIAC** (Triode for Alternating Current) integrates two anti-parallel SCRs onto a single five-layer silicon die with three terminals: **Main Terminal 1 (MT1)**, **Main Terminal 2 (MT2)**, and **Gate (G)**. It conducts in both positive and negative half-cycles whenever triggered by a gate pulse relative to MT1 (four possible triggering quadrants, with Quadrants I and III being most sensitive and standard).

To fire a TRIAC symmetrically on both half-cycles without asymmetric DC offset in inductive loads, designers place a **DIAC** (Diode for Alternating Current) in series with the TRIAC gate. A DIAC is a two-terminal bidirectional breakover diode with no gate lead. It blocks current in both directions until the capacitor voltage across it reaches its breakover threshold ($V_{BO} \approx 28\text{–}36\text{ V}$, commonly $30\text{ V}$ for a DB3 DIAC), at which point it snaps into negative resistance and dumps a crisp symmetrical trigger pulse into the TRIAC gate on both positive and negative half-cycles *(Theraja Ch. 64, pp. 2403-2405)*.

| Feature | Power BJT | Power MOSFET | SCR | TRIAC |
| :--- | :--- | :--- | :--- | :--- |
| **Control mechanism** | Continuous base current | Continuous gate voltage | Brief gate current pulse (latches) | Brief gate current pulse (latches) |
| **Conduction direction** | Unidirectional | Unidirectional (body diode reverse) | Unidirectional (A to K) | Bidirectional (MT1 $\leftrightarrow$ MT2) |
| **Turn-off method** | Remove base current | Discharge gate capacitance | Natural AC zero or forced commutation | Natural AC zero crossing |
| **Switching speed** | Moderate (kHz) | Very fast (100 kHz–MHz) | Low (line frequency, $50/60\text{ Hz}$) | Low (line frequency, $50/60\text{ Hz}$) |
| **Typical plant role** | Legacy linear regulators | SMPS, PWM motor inverters | High-power DC drives, soft starters | AC heaters, dimmers, fan/drill speed |

> [!tip] Quick fact
> An **SCR** is unidirectional (DC drives, controlled rectifiers, high-power soft starters). A **TRIAC** is bidirectional (two anti-parallel SCRs in one package for AC heaters, light dimmers, and universal motors), usually triggered by a **DIAC** ($V_{BO} \approx 30\text{ V}$) for symmetrical firing.

![[be-otd-05-phase-control-and-triac.webp|480]]
*Figure 5. (a) Half-wave SCR versus bidirectional TRIAC load voltage waveforms at firing angle $\alpha = 60^\circ$ on a $220\text{ V}_{\text{rms}}$ supply (Worked Example 5). (b) Normalized DC output voltage and resistive load power versus firing angle $\alpha$.*

> [!example] Worked Example 5: Half-Wave SCR, TRIAC Phase Control, and UJT Timing on 220 V / 60 Hz Mains
> *(Basis: Theraja Ch. 64, pp. 2400-2404; Philippine 220 V / 60 Hz supply)*
>
> A resistive industrial heater ($R_L = 44\,\Omega$) connects to a $220\text{ V}_{\text{rms}}$, $60\text{ Hz}$ AC line through a phase-angle controller set to firing angle $\alpha = 60^\circ$.
> **(a)** Find the peak line voltage $V_m$, conduction angle $\theta$, and firing delay time $t_\alpha$ after each zero crossing.
> **(b)** If controlled by a **half-wave SCR**, calculate $V_{\text{dc}}$, $V_{\text{rms}}$, and average heater power $P_{\text{HW}}$.
> **(c)** If controlled by a **symmetrical TRIAC** (or full-wave controlled SCR bridge), calculate $V_{\text{rms}}$, average heater power $P_{\text{TRIAC}}$, and the percentage of full uncontrolled AC power delivered (plus $V_{\text{dc}}$ for a full-wave controlled rectifier).
> **(d)** A UJT relaxation oscillator driving the SCR has $V_{BB} = 20\text{ V}$, $\eta = 0.65$, $V_D = 0.7\text{ V}$, $R_E = 10\text{ k}\Omega$, and $C = 0.22\ \mu\text{F}$. Find the peak firing voltage $V_P$ and pulse period $T$.
>
> **Basis.** Ideal zero-drop thyristor switching on a purely resistive load; $\alpha = 60^\circ = \pi/3\text{ rad}$ ($\cos 60^\circ = 0.5$, $\sin 120^\circ = \sqrt{3}/2$).
>
> **Step 1. Peak voltage, conduction angle, and delay time (part a)**
> $$V_m = \sqrt{2}\,V_{\text{rms,in}} = \sqrt{2}(220\text{ V}) = 311.13\text{ V}$$
> $$\theta = 180^\circ - \alpha = 180^\circ - 60^\circ = 120^\circ$$
> $$t_\alpha = \frac{\alpha}{360^\circ} \cdot \frac{1}{f} = \frac{60^\circ}{360^\circ} \cdot \frac{1}{60\text{ Hz}} = 2.778 \times 10^{-3}\text{ s} = 2.78\text{ ms}$$
>
> **Step 2. Half-wave SCR output and power (part b)**
> $$V_{\text{dc,HW}} = \frac{V_m}{2\pi}(1 + \cos 60^\circ) = \frac{311.13\text{ V}}{2\pi}(1 + 0.5) = 74.28\text{ V}$$
> $$V_{\text{rms,HW}} = 311.13\text{ V}\sqrt{\frac{1}{4\pi}\left[\left(\pi - \frac{\pi}{3}\right) + \frac{\sin 120^\circ}{2}\right]} = 311.13\text{ V}\sqrt{\frac{2.0944 + 0.4330}{12.5664}} = 139.53\text{ V}$$
> $$P_{\text{HW}} = \frac{V_{\text{rms,HW}}^2}{R_L} = \frac{(139.53\text{ V})^2}{44\,\Omega} = 442.5\text{ W}$$
>
> **Step 3. Symmetrical TRIAC / full-wave controlled output and power (part c)**
> $$V_{\text{rms,TRIAC}} = 311.13\text{ V}\sqrt{\frac{1}{2\pi}\left[\frac{2\pi}{3} + \frac{\sqrt{3}}{4}\right]} = 197.33\text{ V} \quad (= \sqrt{2}\,V_{\text{rms,HW}})$$
> $$P_{\text{TRIAC}} = \frac{(197.33\text{ V})^2}{44\,\Omega} = 885.0\text{ W}$$
> Full uncontrolled AC heater power is $P_{\max} = (220\text{ V})^2 / 44\,\Omega = 1100.0\text{ W}$, so the fraction delivered at $\alpha = 60^\circ$ is $(885.0 / 1100.0) \times 100\% = 80.45\%$. (If wired as a full-wave controlled rectifier, $V_{\text{dc,FW}} = \frac{V_m}{\pi}(1 + \cos 60^\circ) = 148.55\text{ V}$.)
>
> **Step 4. UJT peak voltage and oscillation period (part d)**
> $$V_P = \eta V_{BB} + V_D = (0.65)(20\text{ V}) + 0.7\text{ V} = 13.70\text{ V}$$
> $$T = R_E C \ln\left(\frac{1}{1 - \eta}\right) = (10 \times 10^3\,\Omega)(0.22 \times 10^{-6}\text{ F})\ln\left(\frac{1}{1 - 0.65}\right) = (2.20\text{ ms})(1.0498) = 2.31\text{ ms}$$
>
> > [!success] Answer
> > **(a)** $V_m = 311.13\text{ V}$, $\theta = 120^\circ$, $t_\alpha = 2.78\text{ ms}$; **(b)** $V_{\text{dc,HW}} = 74.28\text{ V}$, $V_{\text{rms,HW}} = 139.53\text{ V}$, $P_{\text{HW}} = 442.5\text{ W}$; **(c)** $V_{\text{rms,TRIAC}} = 197.33\text{ V}$, $P_{\text{TRIAC}} = 885.0\text{ W}$ ($80.45\%$ of full power; $V_{\text{dc,FW}} = 148.55\text{ V}$); **(d)** $V_P = 13.70\text{ V}$, $T = 2.31\text{ ms}$.

## 6. Digital logic gates, logic families, Boolean algebra, and Karnaugh maps

An analog sensor line changes smoothly with pressure or temperature, so $0.3\text{ V}$ of motor-cable noise directly corrupts the reading. **Digital circuits** defeat noise by quantizing voltages into two wide, non-overlapping bands: **HIGH (logic 1)** and **LOW (logic 0)** *(Theraja Ch. 70-71, pp. 2556-2605; Floyd Ch. 3-4)*. Every PLC interlock, safety relay board, and microcontroller starts from discrete logic gates built out of saturated BJTs (**TTL**, Transistor-Transistor Logic) or complementary enhancement MOSFETs (**CMOS**, Complementary Metal-Oxide-Semiconductor).

### 6.1 Logic levels and noise margins (TTL vs. CMOS)

A logic gate guarantees that any HIGH output exceeds $V_{OH}$ and any LOW output stays below $V_{OL}$, while the receiving input recognizes anything above $V_{IH}$ as HIGH and anything below $V_{IL}$ as LOW. The gap between what a driver guarantees and what a receiver requires is the **noise margin**:

$$\text{NM}_H = V_{OH} - V_{IH}, \qquad \text{NM}_L = V_{IL} - V_{OL}$$

| Logic family (5 V supply) | $V_{OH(\min)}$ | $V_{IH(\min)}$ | $\text{NM}_H$ | $V_{IL(\max)}$ | $V_{OL(\max)}$ | $\text{NM}_L$ | Key electrical traits |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Standard TTL (74xx)** | $2.4\text{ V}$ | $2.0\text{ V}$ | $0.4\text{ V}$ | $0.8\text{ V}$ | $0.4\text{ V}$ | $0.4\text{ V}$ | BJT-based, higher static power, fan-out $\approx 10$ |
| **Standard CMOS (4000 / 74HC)** | $4.95\text{ V}$ | $3.5\text{ V}$ | $1.45\text{ V}$ | $1.5\text{ V}$ | $0.05\text{ V}$ | $1.45\text{ V}$ | MOSFET-based, near-zero static power, high noise immunity |

Any voltage lying inside the **indeterminate (forbidden) zone** between $V_{IL}$ and $V_{IH}$ produces unpredictable logic states and excessive shoot-through current.

### 6.2 The seven logic gates and NAND/NOR universality

Every combinational digital function reduces to seven elementary gates *(Theraja Ch. 70, pp. 2557-2572)*:

| Gate | Boolean expression | Truth rule (for inputs $A, B$) | Output for $(00, 01, 10, 11)$ |
| :--- | :--- | :--- | :--- |
| **NOT (Inverter)** | $Y = \overline{A}$ | Inverts single input | $(1, 0)$ for $A = (0, 1)$ |
| **AND** | $Y = A \cdot B$ | $1$ only if **all** inputs are $1$ | $0, 0, 0, 1$ |
| **OR** | $Y = A + B$ | $1$ if **at least one** input is $1$ | $0, 1, 1, 1$ |
| **NAND** | $Y = \overline{A \cdot B}$ | $0$ only if **all** inputs are $1$ | $1, 1, 1, 0$ |
| **NOR** | $Y = \overline{A + B}$ | $1$ only if **all** inputs are $0$ | $1, 0, 0, 0$ |
| **XOR (Exclusive-OR)** | $Y = A \oplus B = \overline{A}B + A\overline{B}$ | $1$ when inputs **differ** (odd parity) | $0, 1, 1, 0$ |
| **XNOR (Equivalence)** | $Y = \overline{A \oplus B} = AB + \overline{A}\,\overline{B}$ | $1$ when inputs **match** | $1, 0, 0, 1$ |

**Universal gates.** Both **NAND** and **NOR** are **universal gates**: a designer can build NOT, AND, and OR (and therefore any Boolean expression) using exclusively NAND gates or exclusively NOR gates. For NAND-only construction:
- **NOT:** Tie both NAND inputs together: $\overline{A \cdot A} = \overline{A}$.
- **AND:** Follow a NAND gate with a NAND inverter: $\overline{\overline{A \cdot B}} = A \cdot B$.
- **OR:** Invert each input with a NAND inverter, then feed into a NAND gate: $\overline{\overline{A} \cdot \overline{B}} = A + B$ (by De Morgan's theorem).

### 6.3 Boolean algebra, De Morgan's theorems, and Karnaugh maps

Before wiring a safety interlock on a PCB or programming a PLC, engineers minimize the Boolean expression to eliminate redundant gates, reduce cost, and cut propagation delay *(Theraja Ch. 71, pp. 2586-2605; Floyd Ch. 4)*:

| Law / Theorem | OR form | AND form |
| :--- | :--- | :--- |
| Identity | $A + 0 = A$ | $A \cdot 1 = A$ |
| Null (Dominance) | $A + 1 = 1$ | $A \cdot 0 = 0$ |
| Idempotent | $A + A = A$ | $A \cdot A = A$ |
| Complement | $A + \overline{A} = 1$ | $A \cdot \overline{A} = 0$ |
| Distributive | $A(B + C) = AB + AC$ | $A + BC = (A + B)(A + C)$ |
| Absorption | $A + AB = A$ | $A(A + B) = A$ |
| Redundancy | $A + \overline{A}B = A + B$ | $A(\overline{A} + B) = AB$ |
| **De Morgan's Theorems** | $\overline{A + B} = \overline{A} \cdot \overline{B}$ | $\overline{A \cdot B} = \overline{A} + \overline{B}$ |

Every truth table can be written directly in **Sum-of-Products (SOP)** canonical form by ORing every **minterm** (AND product of all variables) where the output equals $1$, or in **Product-of-Sums (POS)** form by ANDing every **maxterm** where the output equals $0$.

For 2, 3, or 4 variables, a **Karnaugh map (K-map)** performs algebraic minimization visually without missing a reduction step. Its rows and columns follow **Gray code order ($00, 01, 11, 10$)** so that any two adjacent cells (including cells that wrap around the left-right or top-bottom edges) differ in exactly one bit. Group adjacent $1$s into rectangular loops whose sizes are powers of two ($1, 2, 4, 8, 16$), making every loop as large as possible while covering every $1$ at least once. Each loop eliminates every variable that changes value inside it and produces one minimized product term.

> [!tip] Quick fact
> **De Morgan's rule** is "break the bar, change the sign." On a **Karnaugh map**, always order headers in Gray code (**$00, 01, 11, 10$**), never binary ($00, 01, 10, 11$), and remember that opposite edges wrap around as adjacent cells.

![[be-otd-06-logic-gates-and-kmap.webp|480]]
*Figure 6. (a) Standard 5 V TTL versus 5 V CMOS voltage thresholds and noise margins ($\text{NM}_H, \text{NM}_L$). (b) Three-variable Karnaugh map for the compressor safety interlock $F(A,B,C) = \sum m(1,3,5,6,7) = C + AB$ (Worked Example 6).*

> [!example] Worked Example 6: Compressor Safety Interlock Minimization (Boolean, K-Map, and NAND-Only)
> *(Basis: Theraja Ch. 71, pp. 2592-2604 and Floyd Ch. 4)*
>
> An air-compressor shutdown relay ($F = 1$ trips the motor) monitors three binary inputs: $A = 1$ (high discharge pressure), $B = 1$ (high oil temperature), and $C = 1$ (manual emergency stop pressed). The trip logic must assert $F = 1$ for minterms $F(A,B,C) = \sum m(1, 3, 5, 6, 7)$.
> **(a)** Write the canonical SOP expression from the minterms.
> **(b)** Minimize $F$ using Boolean algebra and verify using the 3-variable Karnaugh map in Figure 6(b).
> **(c)** Convert the minimized expression into a **NAND-only** circuit using De Morgan's theorem.
>
> **Basis.** Binary minterm weights ($A$ = MSB, $C$ = LSB); standard Boolean identities and De Morgan double-negation conversion.
>
> **Step 1. Canonical SOP expression from minterms (part a)**
> Map each decimal minterm index $(A B C)_2$ to its product term:
> - $m_1 = 001_2 \to \overline{A}\,\overline{B}\,C$
> - $m_3 = 011_2 \to \overline{A}\,B\,C$
> - $m_5 = 101_2 \to A\,\overline{B}\,C$
> - $m_6 = 110_2 \to A\,B\,\overline{C}$
> - $m_7 = 111_2 \to A\,B\,C$
> $$F = \overline{A}\,\overline{B}\,C + \overline{A}\,B\,C + A\,\overline{B}\,C + A\,B\,\overline{C} + A\,B\,C$$
>
> **Step 2. Boolean minimization and K-map check (part b)**
> Factor $C$ from the four terms where $C = 1$ ($m_1, m_3, m_5, m_7$), and keep $m_7$ shared with $m_6$ by idempotence ($A B C = A B C + A B C$):
> $$F = C(\overline{A}\,\overline{B} + \overline{A}\,B + A\,\overline{B} + A\,B) + A\,B(\overline{C} + C)$$
> $$F = C[\overline{A}(\overline{B}+B) + A(\overline{B}+B)] + A\,B(1) = C(\overline{A} + A) + AB = C + AB$$
> On the K-map in Figure 6(b), the blue 4-cell quad ($m_1, m_3, m_5, m_7$) drops both $A$ and $B$ to leave $C$, and the red 2-cell pair ($m_6, m_7$) drops $C$ to leave $AB$. Physically, the compressor trips whenever the E-stop is pressed ($C$) OR both high pressure and high temperature occur simultaneously ($AB$).
>
> **Step 3. NAND-only implementation via De Morgan's theorem (part c)**
> Apply double negation and break the inner bar:
> $$F = \overline{\overline{C + AB}} = \overline{\overline{C} \cdot \overline{AB}}$$
> This requires only **three 2-input NAND gates**: Gate 1 computes $\overline{C}$ (tied inputs), Gate 2 computes $\overline{AB}$, and Gate 3 NANDs those two outputs to produce $F = C + AB$.
>
> > [!success] Answer
> > **(a)** $F = \overline{A}\,\overline{B}\,C + \overline{A}\,B\,C + A\,\overline{B}\,C + A\,B\,\overline{C} + A\,B\,C$; **(b)** $F = C + AB$; **(c)** $F = \overline{\overline{C}\cdot\overline{AB}}$ (3 two-input NAND gates).

## 7. Combinational circuits and sequential logic (latches, flip-flops, and counters)

Combining basic gates yields two major hardware families: **combinational circuits**, whose outputs depend strictly on the present inputs with zero memory, and **sequential circuits**, which feed outputs back into inputs to store state across clock pulses *(Theraja Ch. 72, pp. 2632-2672; Floyd Ch. 6-7)*.

### 7.1 Combinational building blocks: adders, multiplexers, and decoders

- **Half Adder (HA):** Adds two single bits $A$ and $B$ (no carry-in), producing Sum $S$ and Carry $C$:
  $$S = A \oplus B, \qquad C = A \cdot B$$
- **Full Adder (FA):** Adds two bits $A, B$ plus a carry-in $C_{\text{in}}$ from a less-significant bit stage (built from two half adders and one OR gate):
  $$S = A \oplus B \oplus C_{\text{in}}, \qquad C_{\text{out}} = AB + C_{\text{in}}(A \oplus B)$$
  Cascading $n$ full adders builds an $n$-bit binary ripple-carry adder.
- **Multiplexer (MUX, data selector):** Routes one of $2^n$ data inputs to a single output line under the control of $n$ binary select lines (for example, an $8:1$ MUX uses $n = 3$ select bits).
- **Decoder:** Converts an $n$-bit binary code into $2^n$ mutually exclusive output lines (one-hot activation), used for memory address selection and BCD-to-7-segment display drivers.

### 7.2 Latches, edge-triggered flip-flops, and MOD-$N$ ripple counters

A **latch** is level-sensitive (its output responds whenever an enable input is active), whereas a **flip-flop** is **edge-triggered** (its output $Q$ updates only on the rising $\uparrow$ or falling $\downarrow$ transition of the clock signal $\text{CLK}$). Cross-coupling two NOR gates (active-high inputs) or two NAND gates (active-low inputs) creates an **SR latch**, widely used to eliminate contact bounce on mechanical pushbutton switches.

Four clocked flip-flop types appear across digital electronics and board exams *(Theraja Ch. 72, pp. 2642-2656)*:

| Flip-flop | Control inputs | Next state $Q_{n+1}$ on active clock edge | Defining feature & primary use |
| :--- | :--- | :--- | :--- |
| **SR** | $S$ (Set), $R$ (Reset) | $00 \to Q_n$ (Hold); $01 \to 0$ (Reset); $10 \to 1$ (Set); $11 \to$ **Invalid** | Basic clocked latch; $S=R=1$ causes race/ambiguous state |
| **JK** | $J$ (Set), $K$ (Reset) | $00 \to Q_n$; $01 \to 0$; $10 \to 1$; $11 \to \overline{Q}_n$ (**Toggle**) | Universal flip-flop; eliminates SR invalid state |
| **D (Data)** | $D$ | $Q_{n+1} = D$ | Captures one bit per clock edge; shift registers and buffers |
| **T (Toggle)** | $T$ | $T=0 \to Q_n$ (Hold); $T=1 \to \overline{Q}_n$ (Toggle) | Tied $J=K=T$; divides clock frequency by $2$ per stage |

**Binary ripple counters and frequency division.** Cascading $n$ flip-flops wired in toggle mode ($J = K = 1$ or $T = 1$), where each stage's $Q$ output clocks the next stage (on falling edges for an up-counter), forms an **asynchronous (ripple) binary counter** *(Theraja Ch. 72, pp. 2658-2666)*:

> [!info] Modulus ($MOD$-$N$) and frequency division of a binary counter
> - An $n$-flip-flop full binary counter cycles through **$2^n$ distinct states** ($0$ through $2^n - 1$), so its natural modulus is $\text{MOD} = 2^n$.
> - Each toggle stage divides its incoming clock frequency by $2$, so the final MSB output frequency is:
>   $$f_{\text{out}} = \frac{f_{\text{clk}}}{2^n}$$
> - To build a **truncated $MOD$-$N$ counter** (such as a MOD-10 decade counter or MOD-60 seconds counter where $N$ is not a power of 2), decode state $N$ with a NAND gate wired to the asynchronous active-low $\overline{\text{CLR}}$ pins to reset the counter to $0$. The minimum number of flip-flops required satisfies:
>   $$2^{n-1} < N \le 2^n \iff n = \lceil \log_2 N \rceil$$
>   and the recycled output frequency is $f_{\text{out}} = f_{\text{clk}} / N$.

> [!tip] Quick fact
> Two instant counter formulas: $n$ flip-flops give at most **$2^n$ states** (max decimal count **$2^n - 1$**), and a $MOD$-$N$ counter divides the input clock frequency by **$N$** ($f_{\text{out}} = f_{\text{clk}}/N$).

![[be-otd-07-adder-and-counter-timing.webp|480]]
*Figure 7. (a) Full-adder logic block and 3-bit asynchronous (MOD-8) binary ripple counter schematic. (b) Falling-edge timing waveforms showing $f/2$, $f/4$, and $f/8$ frequency division across states $000$ through $111$. Based on Theraja Ch. 72, pp. 2658-2664.*

> [!example] Worked Example 7: Full-Adder Verification, 4-Bit Ripple Counter, and MOD-60 Clock Divider
> *(Basis: Theraja Ch. 72, pp. 2658-2668 and Floyd Ch. 6-7)*
>
> **(a) Full adder.** Evaluate the Sum $S$ and Carry-out $C_{\text{out}}$ of a full adder when $A = 1$, $B = 1$, and $C_{\text{in}} = 1$, and check the result in base-10 arithmetic.
> **(b) 4-bit binary ripple counter.** A 4-bit asynchronous binary counter ($Q_3 Q_2 Q_1 Q_0$) is clocked at $f_{\text{clk}} = 16\text{ kHz}$. Find its modulus, maximum binary and decimal count, and the output frequency at the MSB ($Q_3$).
> **(c) MOD-60 seconds divider.** A digital plant timer derives a $1\text{ Hz}$ pulse directly from the $60\text{ Hz}$ Philippine AC mains using a truncated MOD-60 counter. Find the minimum number of flip-flops $n$ needed, the number of unused (skipped) states, and the binary state decoded to trigger the asynchronous reset.
>
> **Basis.** Full-adder Boolean relations; $2^n$ modulus and $f_{\text{out}} = f_{\text{clk}}/N$ counter relations.
>
> **Step 1. Full-adder evaluation (part a)**
> $$S = A \oplus B \oplus C_{\text{in}} = (1 \oplus 1) \oplus 1 = 0 \oplus 1 = 1$$
> $$C_{\text{out}} = AB + C_{\text{in}}(A \oplus B) = (1 \cdot 1) + 1(1 \oplus 1) = 1 + 0 = 1$$
> Arithmetic check: $1 + 1 + 1 = 3_{10} = 11_2$ ($C_{\text{out}} = 1, S = 1$).
>
> **Step 2. 4-bit ripple counter parameters (part b)**
> $$\text{Modulus} = 2^n = 2^4 = 16 \quad (\text{MOD-16})$$
> $$\text{Maximum count} = 2^4 - 1 = 15_{10} = 1111_2$$
> $$f(Q_3) = \frac{f_{\text{clk}}}{2^4} = \frac{16\text{ kHz}}{16} = 1.00\text{ kHz}$$
>
> **Step 3. MOD-60 counter sizing (part c)**
> Find the smallest integer $n$ such that $2^n \ge 60$:
> $$2^5 = 32 < 60, \qquad 2^6 = 64 \ge 60 \implies n = 6\text{ flip-flops}$$
> $$\text{Unused (skipped) states} = 64 - 60 = 4\text{ states } (60, 61, 62, 63)$$
> The counter counts from $0$ ($000000_2$) to $59$ ($111011_2$). On state $60_{10} = 111100_2$ ($Q_5 = Q_4 = Q_3 = Q_2 = 1$), a 4-input NAND gate drives $\overline{\text{CLR}}$ low to reset immediately to $000000_2$. The output frequency is $f_{\text{out}} = 60\text{ Hz} / 60 = 1.00\text{ Hz}$.
>
> > [!success] Answer
> > **(a)** $S = 1$, $C_{\text{out}} = 1$ ($11_2 = 3_{10}$); **(b)** MOD-16, max count $= 15$ ($1111_2$), $f(Q_3) = 1.00\text{ kHz}$; **(c)** $n = 6$ flip-flops, $4$ skipped states, reset decoded at $111100_2$ ($60_{10}$).

## 8. Self-checks

> [!question]- Self-Check 1: Non-inverting op-amp with negative input
> An ideal non-inverting amplifier powered by $\pm 15\text{ V}$ rails has $R_1 = 2\text{ k}\Omega$ and $R_f = 18\text{ k}\Omega$. What is $v_{\text{out}}$ when $v_{\text{in}} = -0.6\text{ V}$?
>
> > [!success]- Answer
> > $A_v = 1 + \frac{R_f}{R_1} = 1 + \frac{18\text{ k}\Omega}{2\text{ k}\Omega} = +10$. Because a non-inverting amplifier preserves input polarity, $v_{\text{out}} = (+10)(-0.6\text{ V}) = -6.0\text{ V}$.

> [!question]- Self-Check 2: Inverting summer output
> An ideal two-input inverting summing amplifier has $R_f = 10\text{ k}\Omega$, $R_1 = 10\text{ k}\Omega$ ($v_1 = +2.0\text{ V}$), and $R_2 = 5\text{ k}\Omega$ ($v_2 = +1.0\text{ V}$). Find $v_{\text{out}}$.
>
> > [!success]- Answer
> > $$v_{\text{out}} = -R_f\left(\frac{v_1}{R_1} + \frac{v_2}{R_2}\right) = -(10\text{ k}\Omega)\left(\frac{2.0\text{ V}}{10\text{ k}\Omega} + \frac{1.0\text{ V}}{5\text{ k}\Omega}\right) = -(2.0 + 2.0)\text{ V} = -4.0\text{ V}$$

> [!question]- Self-Check 3: Maximum undistorted output amplitude from slew rate
> An op-amp has a slew rate of $\text{SR} = 1.0\text{ V}/\mu\text{s}$. What is the largest undistorted sinusoidal peak output voltage $V_p$ it can deliver at $f = 50\text{ kHz}$?
>
> > [!success]- Answer
> > $$V_{p,\max} = \frac{\text{SR}}{2\pi f} = \frac{1.0 \times 10^6\text{ V/s}}{2\pi(50 \times 10^3\text{ Hz})} = 3.18\text{ V}$$

> [!question]- Self-Check 4: SCR gate removal in a DC circuit
> An SCR in a DC circuit conducts $250\text{ mA}$ after firing (its ratings are $I_L = 40\text{ mA}$ and $I_H = 15\text{ mA}$). If the gate drive is switched off (set to $0\text{ V}$), what happens to the load current?
>
> > [!success]- Answer
> > Nothing changes; the load current stays at $250\text{ mA}$. Once latched ON ($I_A > I_L$), the gate loses control completely until the external circuit forces $I_A$ below $I_H = 15\text{ mA}$.

> [!question]- Self-Check 5: Full-wave controlled SCR bridge at $\alpha = 90^\circ$
> A single-phase full-wave controlled SCR rectifier operates from a $120\text{ V}_{\text{rms}}$ AC supply at a firing angle of $\alpha = 90^\circ$ into a resistive load. Find the average DC output voltage $V_{\text{dc}}$.
>
> > [!success]- Answer
> > Peak voltage is $V_m = \sqrt{2}(120\text{ V}) = 169.71\text{ V}$. With $\cos 90^\circ = 0$:
> > $$V_{\text{dc}} = \frac{V_m}{\pi}(1 + \cos 90^\circ) = \frac{169.71\text{ V}}{\pi}(1 + 0) = 54.02\text{ V}$$

> [!question]- Self-Check 6: TTL logic noise margins
> Standard 5 V TTL specifies $V_{OH(\min)} = 2.4\text{ V}$, $V_{IH(\min)} = 2.0\text{ V}$, $V_{IL(\max)} = 0.8\text{ V}$, and $V_{OL(\max)} = 0.4\text{ V}$. Compute both $\text{NM}_H$ and $\text{NM}_L$.
>
> > [!success]- Answer
> > $$\text{NM}_H = V_{OH} - V_{IH} = 2.4\text{ V} - 2.0\text{ V} = 0.4\text{ V}, \qquad \text{NM}_L = V_{IL} - V_{OL} = 0.8\text{ V} - 0.4\text{ V} = 0.4\text{ V}$$

> [!question]- Self-Check 7: Decade (MOD-10) counter sizing and frequency
> A MOD-10 (decade) counter is driven by a $100\text{ kHz}$ clock. How many flip-flops are required, and what is the frequency at the counter's output?
>
> > [!success]- Answer
> > Since $2^3 = 8 < 10 \le 16 = 2^4$, it requires **$n = 4$ flip-flops**. The output frequency is $f_{\text{out}} = 100\text{ kHz} / 10 = 10.0\text{ kHz}$.

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Op-amp closed-loop gain, summing, and saturation check
- **Spot it:** Op-amp triangle with feedback resistor $R_f$ to the inverting ($-$) pin, input resistor(s) $R_1, R_2, \dots$, and optional $\pm V_{CC}$ supply rails.
- **3-Minute Steps:**
  1. Confirm negative feedback (output returns to $-$ pin). Apply $v_- = v_+$ and $i_- = 0$.
  2. Pick the gain: $-R_f/R_1$ (inverting), $1 + R_f/R_1$ (non-inverting), $+1$ (follower), or $-R_f\sum(v_i/R_i)$ (summer).
  3. Multiply by $v_{\text{in}}$ and compare $|v_{\text{out}}|$ against $V_{\text{sat}}$ (or $\pm V_{CC}$ if $V_{\text{sat}}$ is not separately given).
- **Traps & conventions:** Never forget the $+1$ in the non-inverting gain $1 + R_f/R_1$, and never apply virtual short if feedback goes to the $+$ pin (Schmitt trigger).
- **Sanity check:** An inverting amplifier reverses input sign; a non-inverting amplifier always has gain $\ge +1$.

### Pattern 2: Practical op-amp limits (GBW, slew rate, CMRR)
- **Spot it:** Keywords `GBW`, `unity-gain frequency`, `slew rate` ($\text{V}/\mu\text{s}$), or `CMRR` (in dB or ratio).
- **3-Minute Steps:**
  1. Small-signal bandwidth: $f_{3\text{dB}} = \text{GBW} / |A_{CL}|$.
  2. Large-signal slew-rate limit: convert $\text{SR}$ from $\text{V}/\mu\text{s}$ to $\text{V/s}$ ($\times 10^6$), then $f_{\max} = \text{SR}/(2\pi V_p)$.
  3. CMRR in dB: use $20\log_{10}(A_d/A_{cm})$ (voltage ratio uses $20$, not $10$).
- **Traps & conventions:** Mixing peak voltage $V_p$ with peak-to-peak $V_{\text{pp}}$ or rms $V_{\text{rms}}$ inside $f_{\max} = \text{SR}/(2\pi V_p)$ produces a factor-of-2 or $\sqrt{2}$ error.
- **Sanity check:** $90\text{ dB}$ corresponds to $31\,623$, $80\text{ dB}$ to $10\,000$, and $60\text{ dB}$ to $1000$.

### Pattern 3: SCR / TRIAC phase-angle control and UJT firing
- **Spot it:** AC rms supply ($120\text{ V}$ or $220\text{ V}$), firing angle $\alpha$ (or conduction angle $\theta$), SCR/TRIAC, or UJT intrinsic stand-off ratio $\eta$.
- **3-Minute Steps:**
  1. Convert rms to peak first: $V_m = \sqrt{2}\,V_{\text{rms}}$; if conduction angle $\theta$ is given, find $\alpha = 180^\circ - \theta$.
  2. Compute $V_{\text{dc}} = \frac{V_m}{2\pi}(1+\cos\alpha)$ (half-wave SCR) or $\frac{V_m}{\pi}(1+\cos\alpha)$ (full-wave controlled rectifier).
  3. For UJT, compute $V_P = \eta V_{BB} + 0.7\text{ V}$ and $T = R_E C \ln(1/(1-\eta))$.
- **Traps & conventions:** Always use **radians** for $(\pi - \alpha)$ inside the $V_{\text{rms}}$ radical, and never confuse $\alpha$ (delay angle) with $\theta$ (conduction angle).
- **Sanity check:** At $\alpha = 0^\circ$, half-wave $V_{\text{dc}} = 0.318\,V_m$ and full-wave $V_{\text{dc}} = 0.637\,V_m$; at $\alpha = 90^\circ$, both drop to exactly half their $\alpha = 0^\circ$ values.

### Pattern 4: Boolean simplification and 3-variable / 4-variable K-maps
- **Spot it:** Logic gate diagram, Boolean expression with overbars, minterm list $\sum m(\dots)$, or "implement using NAND gates only."
- **3-Minute Steps:**
  1. For overbars spanning multiple variables, apply De Morgan's theorem immediately ("break the bar, change the sign").
  2. For 3 or 4 variables, plot the $1$s on a K-map with Gray-code headers ($00, 01, 11, 10$) and draw the largest power-of-2 loops ($8, 4, 2, 1$).
  3. For NAND-only conversion of an SOP expression, apply double negation $\overline{\overline{X+Y}} = \overline{\overline{X}\cdot\overline{Y}}$.
- **Traps & conventions:** Writing column headers as $00, 01, 10, 11$ breaks adjacency and produces wrong reductions.
- **Sanity check:** Test 2 or 3 input combinations in both the original expression and the simplified result; they must match on every row.

### Pattern 5: Flip-flops and MOD-$N$ counters
- **Spot it:** Clock frequency $f_{\text{clk}}$, modulus $N$ (e.g., MOD-10, MOD-12, MOD-60), or number of flip-flops $n$.
- **3-Minute Steps:**
  1. Minimum flip-flops: pick the smallest $n$ where $2^n \ge N$.
  2. Skipped states $= 2^n - N$; output frequency $f_{\text{out}} = f_{\text{clk}} / N$ (or $f_{\text{clk}} / 2^n$ for a natural binary counter).
  3. Active-low reset gate decodes the binary representation of $N$ itself (not $N-1$).
- **Traps & conventions:** Maximum decimal count of an $n$-bit counter is $2^n - 1$, not $2^n$ (because state $0$ is counted).
- **Sanity check:** Every additional flip-flop doubles the maximum modulus and halves the MSB output frequency.

## Appendix A. Formula Sheet

| Topic | Equation | Variables & Notes |
| :--- | :--- | :--- |
| Op-amp open-loop & feedback | $v_{\text{out}} = A_{OL}(v_+ - v_-), \quad A_{CL} = \dfrac{A_{OL}}{1 + A_{OL}\beta}$ | Ideal: $A_{OL}\to\infty$, $i_+ = i_- = 0$, $v_+ = v_-$ |
| Inverting amplifier | $v_{\text{out}} = -\dfrac{R_f}{R_1}\,v_{\text{in}}, \quad R_{\text{in}} = R_1$ | $180^\circ$ phase inversion; virtual ground at $-$ pin |
| Non-inverting & follower | $v_{\text{out}} = \left(1 + \dfrac{R_f}{R_1}\right)v_{\text{in}}, \quad R_{\text{in}} \to \infty$ | Follower: $R_f = 0, R_1 \to \infty \implies A_v = +1$ |
| Inverting summer | $v_{\text{out}} = -R_f\left(\dfrac{v_1}{R_1} + \dfrac{v_2}{R_2} + \dots + \dfrac{v_n}{R_n}\right)$ | Inputs isolated by virtual ground |
| Difference & INA | $v_{\text{out}} = \dfrac{R_2}{R_1}(v_2 - v_1); \quad A_{\text{INA}} = \left(1 + \dfrac{2R_1}{R_{\text{gain}}}\right)\dfrac{R_3}{R_2}$ | Matched subtractor ratios ($R_2/R_1 = R_4/R_3$) |
| Integrator & differentiator | $v_{\text{out}} = -\dfrac{1}{R_1 C}\int v_{\text{in}}\,dt; \quad v_{\text{out}} = -R_f C\dfrac{dv_{\text{in}}}{dt}$ | Practical: parallel $R_p$ on integrator, series $R_s$ on differentiator |
| Schmitt trigger hysteresis | $V_H = V_{\text{UTP}} - V_{\text{LTP}}$ | Inv: $\pm\frac{R_1}{R_1+R_2}V_{\text{sat}}$; Non-inv: $\pm\frac{R_1}{R_2}V_{\text{sat}}$ |
| CMRR | $\text{CMRR} = \dfrac{A_d}{A_{cm}}, \quad \text{CMRR}_{\text{dB}} = 20\log_{10}\left(\dfrac{A_d}{A_{cm}}\right)$ | Voltage gain ratio uses $20\log_{10}$ |
| GBW & slew rate | $|A_{CL}|\cdot f_{3\text{dB}} = \text{GBW}, \quad f_{\max} = \dfrac{\text{SR}}{2\pi V_p}$ | $\text{SR}$ in $\text{V/s}$, $V_p$ = peak output voltage |
| Offset & bias compensation | $V_{\text{out(offset)}} = \left(1 + \dfrac{R_f}{R_1}\right)V_{IO}, \quad R_{\text{comp}} = R_1 \parallel R_f$ | $I_B = (I_{B1}+I_{B2})/2$, $I_{IO} = |I_{B1}-I_{B2}|$ |
| SCR two-transistor current | $I_A = \dfrac{\alpha_2 I_G + I_{CBO1} + I_{CBO2}}{1 - (\alpha_1 + \alpha_2)}$ | Latches ON when $\alpha_1 + \alpha_2 \to 1$; $I_L > I_H$ |
| SCR phase-angle DC output | $V_{\text{dc,HW}} = \dfrac{V_m}{2\pi}(1+\cos\alpha), \quad V_{\text{dc,FW}} = \dfrac{V_m}{\pi}(1+\cos\alpha)$ | $V_m = \sqrt{2}\,V_{\text{rms}}$, $\theta = 180^\circ - \alpha$ |
| TRIAC / FW phase RMS | $V_{\text{rms}} = V_m\sqrt{\dfrac{1}{2\pi}\left[(\pi - \alpha) + \dfrac{\sin 2\alpha}{2}\right]}$ | $\alpha$ in radians; half-wave uses $1/(4\pi)$ |
| UJT relaxation oscillator | $\eta = \dfrac{R_{B1}}{R_{B1}+R_{B2}}, \quad V_P = \eta V_{BB} + V_D, \quad T \approx R_E C \ln\left(\dfrac{1}{1-\eta}\right)$ | Typical $\eta = 0.5\text{–}0.8$, $V_D \approx 0.7\text{ V}$ |
| Logic noise margins | $\text{NM}_H = V_{OH} - V_{IH}, \quad \text{NM}_L = V_{IL} - V_{OL}$ | 5 V TTL: $0.4\text{ V}$; 5 V CMOS: $\approx 1.45\text{ V}$ |
| De Morgan & XOR | $\overline{A+B} = \overline{A}\cdot\overline{B}, \quad \overline{A\cdot B} = \overline{A}+\overline{B}$ | $A\oplus B = \overline{A}B + A\overline{B}$ |
| Full adder | $S = A \oplus B \oplus C_{\text{in}}, \quad C_{\text{out}} = AB + C_{\text{in}}(A \oplus B)$ | Half adder sets $C_{\text{in}} = 0$ |
| MOD-$N$ binary counter | $n = \lceil\log_2 N\rceil, \quad f_{\text{out}} = \dfrac{f_{\text{clk}}}{N}$ | Natural $n$-bit counter: $\text{MOD} = 2^n$, max count $= 2^n - 1$ |

## Appendix B. Board Traps

1. **Applying the virtual-short rule to a Schmitt trigger or comparator:** The virtual short ($v_+ = v_-$) holds only under **negative** feedback in the linear region. Positive feedback or rail saturation breaks it immediately.
2. **Forgetting to check rail clipping ($\pm V_{\text{sat}}$):** An ideal gain calculation yielding $+14\text{ V}$ on $\pm 12\text{ V}$ rails is physically impossible; the output clips at $+V_{\text{sat}}$ (typically $1\text{–}2\text{ V}$ inside the rail for non-rail-to-rail op-amps).
3. **Dropping the $+1$ from non-inverting op-amp gain:** Inverting gain is $-R_f/R_1$, whereas non-inverting gain is $1 + R_f/R_1$ (never less than $+1$).
4. **Using $10\log_{10}$ instead of $20\log_{10}$ for CMRR:** CMRR is a ratio of voltage gains ($A_d/A_{cm}$), so decibels require $20\log_{10}(\text{CMRR})$.
5. **Plugging $V_{\text{pp}}$ or $V_{\text{rms}}$ into the slew-rate formula:** $f_{\max} = \text{SR}/(2\pi V_p)$ requires **peak** output voltage $V_p$, and $\text{SR}$ must be converted from $\text{V}/\mu\text{s}$ to $\text{V/s}$.
6. **Assuming an SCR turns off when the gate signal is removed:** Removing gate current never turns off a latched SCR; anode current must drop below the holding current $I_H$.
7. **Reversing latching current $I_L$ and holding current $I_H$:** Latching current (turn-on) is always larger than holding current (turn-off): $I_L > I_H$.
8. **Confusing firing angle $\alpha$ with conduction angle $\theta$:** $\alpha$ is the delay before turn-on, while $\theta = 180^\circ - \alpha$ is the active conduction duration per half-cycle.
9. **Using degrees instead of radians in the phase-control RMS formula:** Inside $(\pi - \alpha) + \frac{1}{2}\sin(2\alpha)$, the standalone angle $\alpha$ must be in radians.
10. **Assuming a single SCR controls both AC half-cycles:** An SCR is unidirectional; bidirectional single-device AC control requires a **TRIAC** (usually triggered by a DIAC).
11. **Ordering Karnaugh map headers in binary ($00, 01, 10, 11$):** K-map rows and columns must use Gray code ($00, 01, 11, 10$) so adjacent cells differ by only one variable.
12. **Forgetting that NAND and NOR are the only two universal gates:** AND, OR, XOR, and XNOR are not individually universal; NAND alone or NOR alone can construct any logic function.
13. **Confusing the $S=R=1$ state of an SR flip-flop with $J=K=1$ of a JK flip-flop:** $S=R=1$ is forbidden (ambiguous), whereas $J=K=1$ is the valid **toggle** state ($Q_{n+1} = \overline{Q}_n$).
14. **Decoding state $N-1$ instead of state $N$ to reset a MOD-$N$ counter:** Decoding $N-1$ resets the counter before it can display $N-1$, so a MOD-10 counter becomes a MOD-9 counter.

## Appendix C. Source Index and Figure Specifications

### Source Index
- **B.L. Theraja & A.K. Theraja**, *A Textbook of Electrical Technology, Vol. IV: Electronic Devices and Circuits* (S. Chand, 23rd ed.):
  - Ch. 64: Thyristors (pp. 2390–2407): SCR $p$-$n$-$p$-$n$ structure, two-transistor analogy, $V$-$I$ curves, $I_L/I_H$, phase-angle control, UJT relaxation oscillator, DIAC, and TRIAC (Sections 4–5).
  - Ch. 68: Operational Amplifiers (pp. 2504–2517): internal stages, ideal model, CMRR, slew rate, inverting, non-inverting, follower, summing, difference, integrator, and differentiator circuits (Sections 1–3).
  - Ch. 69: Number Systems and Codes (pp. 2526–2540): binary foundations cross-referenced with [[Electronics & instrumentation devices]] (Section 6).
  - Ch. 70: Logic Gates (pp. 2556–2575): NOT, AND, OR, NAND, NOR, XOR, XNOR, and NAND/NOR universality (Section 6).
  - Ch. 71: Boolean Algebra and Karnaugh Maps (pp. 2586–2610): Boolean identities, De Morgan's theorems, SOP/POS, and K-map minimization (Section 6).
  - Ch. 72: Combinational and Sequential Logic Circuits (pp. 2632–2672): half/full adders, multiplexers, decoders, SR/JK/D/T flip-flops, and ripple counters (Section 7).
- **John Bird**, *Electrical and Electronic Principles and Technology* (Newnes, 2nd ed., 2003):
  - Ch. 19: Operational Amplifiers (pp. 264–279): negative feedback, virtual earth, CMRR, slew rate, inverting/non-inverting/summing/integrator/differentiator stages (Sections 1–3).
- **T.L. Floyd**, *Digital Fundamentals* (Pearson, 11th ed., 2015):
  - Ch. 3–4: Logic gates, TTL/CMOS noise margins, Boolean algebra, De Morgan's theorems, and Karnaugh maps (Section 6).
  - Ch. 6–7: Adders, multiplexers, decoders, edge-triggered flip-flops, and MOD-$N$ counters (Section 7).

### Figure Specifications
- `Images/be-otd-01-opamp-feedback-and-topologies.webp`: Section 1: Open-loop versus negative-feedback transfer characteristic ($\pm V_{\text{sat}}$ clipping) and four core linear op-amp topologies.
- `Images/be-otd-02-opamp-integrator-schmitt.webp`: Section 2: Inverting integrator square-to-triangle waveform (Worked Example 2b) and non-inverting Schmitt trigger hysteresis loop (Worked Example 2c).
- `Images/be-otd-03-opamp-bode-and-slewrate.webp`: Section 3: LM741 open-loop and closed-loop Bode magnitude plots ($\text{GBW} = 1\text{ MHz}$) and slew-rate distortion above full-power bandwidth (Worked Example 3).
- `Images/be-otd-04-scr-structure-and-vi.webp`: Section 4: Four-layer $p$-$n$-$p$-$n$ SCR structure, two-transistor regenerative latch model, and SCR $V$-$I$ characteristic curve ($V_{BO}, I_G, I_L, I_H, -V_{BR}$).
- `Images/be-otd-05-phase-control-and-triac.webp`: Section 5: Half-wave SCR versus bidirectional TRIAC load waveforms at $\alpha = 60^\circ$ (Worked Example 5) and normalized DC voltage and RMS power versus firing angle $\alpha$.
- `Images/be-otd-06-logic-gates-and-kmap.webp`: Section 6: Standard 5 V TTL versus 5 V CMOS voltage thresholds and noise margins, and the 3-variable Karnaugh map for $F(A,B,C) = \sum m(1,3,5,6,7) = C + AB$ (Worked Example 6).
- `Images/be-otd-07-adder-and-counter-timing.webp`: Section 7: Full-adder logic block, 3-bit asynchronous MOD-8 ripple counter schematic, and falling-edge timing waveforms ($f/2, f/4, f/8$).
