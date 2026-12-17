---
type: reading-pack
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Basic Electronics
topic: "Switched-Mode Power Supplies and Inverter Topologies (optional)"
subtopic: "DC-DC Converters (Buck, Boost, Buck-Boost), Isolated SMPS, Single-Phase and Three-Phase Inverters, SPWM, and VFD Control"
concepts:
  - linear voltage regulators versus switched-mode power supplies (SMPS)
  - power MOSFET and IGBT conduction and hard-switching losses
  - inductor volt-second balance, capacitor charge balance, and small-ripple approximation
  - non-isolated buck, boost, and inverting buck-boost DC-DC converters in CCM
  - parasitic inductor resistance impact on boost voltage gain
  - discontinuous conduction mode (DCM), critical boundary inductance, and load-dependent gain
  - closed-loop PWM voltage regulation using op-amp error amplifiers and sawtooth comparators
  - transformer-isolated flyback, forward, push-pull, half-bridge, and full-bridge SMPS
  - active boost power factor correction (PFC) front ends
  - single-phase half-bridge and full-bridge square-wave and quasi-square-wave inverters
  - inverter Fourier harmonic analysis, total harmonic distortion (THD), and selective harmonic elimination
  - sinusoidal pulse-width modulation (SPWM), bipolar versus unipolar switching, and dead time
  - three-phase six-step and SPWM/SVPWM voltage-source inverters (VSI)
  - variable-frequency drive (VFD) constant V/f induction motor speed control and dynamic braking
sources:
  - "Daniel W. Hart, Power Electronics (McGraw-Hill, 2011), Ch. 1, 2, 6, 7, 8"
  - "Robert W. Erickson & Dragan Maksimovic, Fundamentals of Power Electronics (Springer, 3rd ed., 2020), Ch. 2, 3, 5, 6"
  - "Ned Mohan, Tore M. Undeland & William P. Robbins, Power Electronics: Converters, Applications, and Design (Wiley, 3rd ed., 2003), Ch. 7, 8, 10"
  - "Operational Amplifiers, Thyristors (SCR and TRIAC), and Digital Logic Gates (prerequisite reading pack)"
status: unread
board-subject: MESL
tags:
  - reading-pack
  - basic-electronics
  - mesl
  - optional
  - smps
  - dc-dc-converters
  - inverters
  - spwm
  - vfd
semester: 3rd Year - 1st Semester
needs:
  - "[[Operational Amplifiers, Thyristors (SCR and TRIAC), and Digital Logic Gates]]"
---

# Switched-Mode Power Supplies and Inverter Topologies (optional)

> [!abstract] Overview
> - **Section 1** contrasts linear voltage regulators with switched-mode power supplies (SMPS), compares power MOSFETs against IGBTs through conduction and switching loss equations, and establishes inductor volt-second balance and capacitor charge balance (Worked Example 1).
> - **Section 2** derives continuous conduction mode (CCM) voltage ratios, inductor current ripple, and capacitor voltage ripple for Buck, Boost, and inverting Buck-Boost converters, including the non-ideal inductor resistance limit in Boost stages (Worked Example 2).
> - **Section 3** defines the CCM/DCM boundary inductance, derives the load-dependent DCM Buck output equation, and shows how op-amp error amplifiers and comparators from the prerequisite pack form a closed-loop PWM regulator (Worked Example 3).
> - **Section 4** covers transformer-isolated SMPS architectures (Flyback, Forward, Push-Pull, Half-Bridge, and Full-Bridge), core flux reset requirements, and active Boost Power Factor Correction (PFC) front ends (Worked Example 4).
> - **Section 5** develops single-phase DC-AC half-bridge and full-bridge inverters in square-wave and quasi-square-wave modes, using Fourier series and Total Harmonic Distortion (THD) to eliminate the third harmonic (Worked Example 5).
> - **Section 6** introduces Sinusoidal Pulse-Width Modulation (SPWM), contrasting bipolar and unipolar switching spectra and explaining shoot-through dead-time insertion (Worked Example 6).
> - **Section 7** extends inverters to three-phase six-step and SPWM/SVPWM voltage-source inverters (VSI) driving industrial Variable-Frequency Drives (VFDs) under constant $V/f$ induction motor control (Worked Example 7).
> - **Section 8** provides seven folded self-checks, followed by the **Board-Exam Solving Guide (Under 3 Minutes)** and Appendices A through C.

**Sources.** Daniel W. Hart, *Power Electronics* (McGraw-Hill, 2011), Chapters 1, 2, 6, 7, and 8, cited as *(Hart Ch. n, p. x)*; Robert W. Erickson and Dragan Maksimovic, *Fundamentals of Power Electronics* (Springer, 3rd ed., 2020), Chapters 2, 3, 5, and 6, cited as *(Erickson & Maksimovic Ch. n)*; and Ned Mohan, Tore M. Undeland, and William P. Robbins, *Power Electronics: Converters, Applications, and Design* (Wiley, 3rd ed., 2003), Chapters 7, 8, and 10, cited as *(Mohan et al. Ch. n)*.

**How to read this pack.** Sections 1 through 4 develop DC-to-DC switched-mode power conversion from fundamental switching physics and balance laws up to mains-isolated industrial power supplies. Sections 5 through 7 develop DC-to-AC inverter topologies from single-phase square-wave bridges up to three-phase SPWM Variable-Frequency Drives used on plant pumps, fans, and compressors. Complete the folded self-checks in Section 8 before consulting the under-three-minute solving guide and the appendices.

**Assumed background.** This optional pack builds directly on op-amp negative-feedback error amplifiers, open-loop comparators, and line-commutated thyristors (SCR and TRIAC) from [[Operational Amplifiers, Thyristors (SCR and TRIAC), and Digital Logic Gates]], as well as diode rectifiers, BJT/MOSFET fundamentals, and $RC$ filtering from [[Semiconductor Diodes, Rectifiers, Power Supplies, and Transistors (BJT and FET)]]. For motor-side electromechanical load behavior and plant drives, pair Section 7 with [[Actuators, power electronics & drives]].

## 1. Linear versus switched-mode conversion, power switches, and steady-state balance laws

Open the control cabinet of a modern automated packaging line or CNC machine and you will find a compact DIN-rail 24 V DC power supply delivering 10 A (240 W) with only a small stamped aluminum case and natural convection vents. A linear power supply rated for the same output from a rectified DC bus would require a massive 60 Hz laminated steel transformer and a finned heatsink weighing several kilograms. The difference lies in how the regulating transistor handles voltage drop.

A **linear voltage regulator** places a pass transistor in series with the load and biases it in its active (linear) region so that it behaves like an automatically adjusted variable resistor *(Hart Ch. 6, p. 196)*. Because load current $I_o$ passes directly through the transistor while it supports the voltage difference $V_s - V_o$, the pass transistor converts that voltage drop directly into heat:

$$P_{\text{loss,lin}} = (V_s - V_o)\,I_o, \qquad \eta_{\text{lin}} = \frac{V_o I_o}{V_s I_o} = \frac{V_o}{V_s}$$

Whenever $V_o$ is much lower than $V_s$, a linear regulator wastes most of the input energy as heat. Stepping 48 V DC down to 12 V DC limits a linear regulator to a theoretical maximum efficiency of $25\%$; the remaining $75\%$ of input power becomes waste heat in a heatsink.

A **switched-mode power supply (SMPS)** avoids active-region dissipation by driving its power transistor strictly between two extreme states at a high switching frequency $f_s$ (typically $20\text{ kHz}$ to $500\text{ kHz}$): fully **ON** (saturation or ohmic region, where voltage across the switch is near zero) and fully **OFF** (cutoff, where current through the switch is zero) *(Hart Ch. 1, pp. 3-5; Ch. 6, p. 197)*. In either ideal state, the instantaneous power product $p(t) = v(t)i(t)$ is zero. Chopping the DC source into a rectangular pulse train of duty cycle $D = t_{\text{on}} / T_s$ sets the average (DC) voltage, and a low-loss $LC$ low-pass filter strips out the switching ripple so smooth DC reaches the load.

> [!info] Duty cycle ($D$) and switching period ($T_s$)
> **Duty cycle** is the fraction of one switching period $T_s = 1/f_s$ during which the active power switch conducts.
>
> Increasing $D$ transfers more energy per cycle from the source to the output filter; decreasing $D$ transfers less.
>
> Formula: $D = \frac{t_{\text{on}}}{T_s} = t_{\text{on}} f_s$, where $0 \le D \le 1$.
>
> Units: dimensionless (often written as a percentage, e.g., $D = 0.25$ or $25\%$).
>
> *(Hart Ch. 6, p. 197)*

### 1.1 Power semiconductor switches: MOSFETs, IGBTs, and thyristors

In [[Operational Amplifiers, Thyristors (SCR and TRIAC), and Digital Logic Gates]], SCRs and TRIACs controlled 60 Hz AC power by delaying their turn-on angle $\alpha$ and waiting for the AC line current to cross zero for natural commutation. High-frequency SMPS and DC-bus inverters have no AC zero crossings, so they require **fully controllable switches** that turn both ON and OFF on gate command *(Hart Ch. 1, pp. 5-12; Erickson & Maksimovic Ch. 4)*:

| Switch Device | Typical Voltage / Power Range | Typical Switching Frequency $f_s$ | On-State Conduction Model | Primary Industrial Use |
|---|---|---|---|---|
| **Power MOSFET** | $20\text{ V}$ to $600\text{ V}$ (up to $1.2\text{ kV}$ SiC); $< 5\text{ kW}$ | $50\text{ kHz}$ to $1\text{ MHz}$ | Resistive channel $R_{DS(\text{on})}$ ($P_{\text{cond}} = I_{\text{rms}}^2 R_{DS(\text{on})}$) | DC-DC converters, PLC supplies, server SMPS, battery inverters |
| **IGBT** | $600\text{ V}$ to $6.5\text{ kV}$; $5\text{ kW}$ to several MW | $2\text{ kHz}$ to $30\text{ kHz}$ | Fixed collector-emitter saturation drop $V_{CE(\text{sat})} \approx 1.5\text{--}2.5\text{ V}$ | Industrial VFDs, solar inverters, EV traction drives, welding |
| **SCR / TRIAC** | $600\text{ V}$ to $10\text{ kV}$; line frequency | $50\text{ Hz}$ or $60\text{ Hz}$ | Fixed forward drop $V_T \approx 1.2\text{--}2.0\text{ V}$ | Controlled rectifiers, AC soft-starters, heater phase control |

Because real MOSFETs and IGBTs take finite rise time $t_r$ and fall time $t_f$ to swing between blocking voltage $V_s$ and load current $I_o$, voltage and current overlap briefly during every transition. Approximating both edges as linear ramps produces two triangular power pulses per switching period. Integrating those triangles gives the **hard-switching loss** equation *(Mohan et al. Ch. 2; Erickson & Maksimovic Ch. 4)*:

$$P_{\text{sw}} = \frac{1}{2}\,V_s\,I_o\,(t_r + t_f)\,f_s$$

Total semiconductor loss is the sum of conduction loss ($P_{\text{cond}}$) and switching loss ($P_{\text{sw}}$). Raising $f_s$ shrinks the inductor and capacitor proportionally, which cuts converter size and cost, but $P_{\text{sw}}$ grows linearly with $f_s$ and imposes a thermal ceiling.

> [!tip] Quick fact
> A linear regulator's efficiency cannot exceed $V_o/V_s$ regardless of heatsink size. In an SMPS, raising $f_s$ shrinks the $L$ and $C$ filter components but increases hard-switching loss $P_{\text{sw}} = \frac{1}{2} V_s I_o (t_r + t_f) f_s$ proportionally.

### 1.2 The three steady-state analytical laws

Every DC-DC converter conversion ratio in this pack follows from two exact conservation laws plus one engineering approximation *(Erickson & Maksimovic Ch. 2; Hart Ch. 6, pp. 198-200)*:

1. **Inductor Volt-Second Balance (IVSB):** Because $v_L(t) = L\,\frac{di_L}{dt}$, integrating over one full switching period $T_s$ gives $i_L(T_s) - i_L(0) = \frac{1}{L}\int_0^{T_s} v_L(t)\,dt$. In periodic steady state, the inductor current must return to its starting value ($i_L(T_s) = i_L(0)$), so the average voltage across any inductor over one period must be zero:
   $$\langle v_L \rangle = \frac{1}{T_s}\int_0^{T_s} v_L(t)\,dt = 0$$
   Graphically, the positive volt-second area during the ON interval must equal the negative volt-second area during the OFF interval. If a nonzero average voltage persisted, the inductor current would ramp toward infinity until the core saturated or the switch failed.
2. **Capacitor Charge Balance (CCB):** Because $i_C(t) = C\,\frac{dv_C}{dt}$, periodic steady state ($v_C(T_s) = v_C(0)$) forces the average current through any capacitor over one switching period to be zero:
   $$\langle i_C \rangle = \frac{1}{T_s}\int_0^{T_s} i_C(t)\,dt = 0$$
3. **Small-Ripple Approximation (SRA):** In a well-designed converter, the output filter capacitor is large enough that peak-to-peak voltage ripple $\Delta v_o$ is much smaller than the DC output $V_o$ (typically $< 1\%$). Treating $v_o(t) \approx V_o$ as constant during the ON and OFF subintervals turns differential equations into simple linear algebra.

![[be-smps-01-linear-vs-switching-and-losses.webp|480]]
*Figure 1. (a) Efficiency comparison between a linear regulator ($\eta = V_o/V_s$) and a typical Buck SMPS across step-down ratios. (b) Idealized hard-switching MOSFET voltage $v_{DS}(t)$, current $i_D(t)$, and overlap power pulses during turn-on ($t_r$) and turn-off ($t_f$). Based on Hart Ch. 6, pp. 196-198 and Mohan et al. Ch. 2.*

> [!example] Worked Example 1: Linear Regulator Heat Dissipation versus SMPS Switch Losses
> *(Board-format synthesis based on Hart Ch. 6, pp. 196-198 and Erickson & Maksimovic Ch. 4)*
>
> An industrial PLC panel requires a regulated $V_o = 12\text{ V}$ DC rail at $I_o = 10\text{ A}$ ($P_o = 120\text{ W}$) supplied from a $V_s = 48\text{ V}$ DC battery bus.
> **(a)** Find the power dissipated as heat and the efficiency if a linear voltage regulator is used.
> **(b)** Replace the linear regulator with a $f_s = 100\text{ kHz}$ Buck SMPS operating at $D = V_o/V_s = 0.25$. The MOSFET has $R_{DS(\text{on})} = 25\text{ m}\Omega$, $t_r = 35\text{ ns}$, and $t_f = 45\text{ ns}$; the freewheeling Schottky diode has a constant forward drop $V_f = 0.55\text{ V}$. Neglecting inductor current ripple and magnetic core loss, compute the MOSFET conduction loss, MOSFET switching loss, diode conduction loss, total semiconductor loss, and converter efficiency.
>
> **Basis.** Ideal pass-element model for part (a); flat-top current approximation ($I_{\text{sw,rms}} = I_o\sqrt{D}$) and linear switching-transition overlap model for part (b).
>
> **Step 1. Linear regulator dissipation and efficiency (part a)**
> $$P_{\text{loss,lin}} = (V_s - V_o)\,I_o = (48\text{ V} - 12\text{ V})(10\text{ A}) = 360.00\text{ W}$$
> $$\eta_{\text{lin}} = \frac{P_o}{P_o + P_{\text{loss,lin}}} \times 100\% = \frac{120\text{ W}}{120\text{ W} + 360\text{ W}} \times 100\% = 25.00\%$$
>
> **Step 2. SMPS MOSFET conduction and switching losses (part b)**
> The MOSFET carries $10\text{ A}$ for fraction $D = 0.25$ of each period, so $I_{\text{sw,rms}}^2 = I_o^2 D$:
> $$P_{\text{cond}} = I_o^2\,D\,R_{DS(\text{on})} = (10\text{ A})^2(0.25)(0.025\ \Omega) = 0.625\text{ W}$$
> $$P_{\text{sw}} = \frac{1}{2}\,V_s\,I_o\,(t_r + t_f)\,f_s = \frac{1}{2}(48\text{ V})(10\text{ A})(35\times 10^{-9}\text{ s} + 45\times 10^{-9}\text{ s})(100\times 10^3\text{ Hz}) = 1.920\text{ W}$$
>
> **Step 3. Freewheeling Schottky diode conduction loss**
> The diode carries $I_o = 10\text{ A}$ during the remaining fraction $(1 - D) = 0.75$ of each period:
> $$P_{\text{diode}} = V_f\,I_o\,(1 - D) = (0.55\text{ V})(10\text{ A})(0.75) = 4.125\text{ W}$$
>
> **Step 4. Total SMPS semiconductor loss and efficiency**
> $$P_{\text{tot,loss}} = P_{\text{cond}} + P_{\text{sw}} + P_{\text{diode}} = 0.625\text{ W} + 1.920\text{ W} + 4.125\text{ W} = 6.670\text{ W}$$
> $$\eta_{\text{smps}} = \frac{P_o}{P_o + P_{\text{tot,loss}}} \times 100\% = \frac{120\text{ W}}{120\text{ W} + 6.670\text{ W}} \times 100\% = 94.73\%$$
> Note that the Schottky diode accounts for over $60\%$ of the SMPS loss; replacing it with a second low-$R_{DS(\text{on})}$ MOSFET (**synchronous rectification**) would push efficiency above $97\%$.
>
> > [!success] Answer
> > **(a)** Linear regulator: $P_{\text{loss,lin}} = 360.0\text{ W}$, $\eta_{\text{lin}} = 25.0\%$.
> > **(b)** Buck SMPS: $P_{\text{cond}} = 0.625\text{ W}$, $P_{\text{sw}} = 1.920\text{ W}$, $P_{\text{diode}} = 4.125\text{ W}$, $P_{\text{tot,loss}} = 6.67\text{ W}$, $\eta_{\text{smps}} = 94.73\%$ (cutting heat waste by a factor of $54$).

## 2. Non-isolated DC-DC converters in continuous conduction mode (Buck, Boost, and Buck-Boost)

Inside an electric forklift, solar charge controller, or automotive 48 V-to-12 V bus, non-isolated DC-DC converters shift one DC voltage level to another without a bulky transformer. All three fundamental topologies use the exact same four power parts: one controllable switch (MOSFET), one diode, one inductor $L$, and one output filter capacitor $C$. Rearranging how those four components connect produces step-down, step-up, or inverting conversion *(Hart Ch. 6, pp. 198-225; Erickson & Maksimovic Ch. 2)*.

In **Continuous Conduction Mode (CCM)**, the inductor current $i_L(t)$ stays strictly positive throughout the entire switching period ($i_L(t) > 0$ for all $t$). Applying inductor volt-second balance and capacitor charge balance yields the steady-state equations of all three converters in minutes.

### 2.1 Buck (step-down) converter

In a Buck converter, the switch sits in series between the input $V_s$ and the inductor $L$, while the freewheeling diode shunts the switch-inductor node to ground *(Hart Ch. 6, pp. 198-206)*:

- **Switch ON ($0 < t < D T_s$):** The diode is reverse-biased by $V_s$. The inductor sees $v_L = V_s - V_o > 0$, so $i_L$ ramps linearly upward while storing magnetic energy and feeding the load.
- **Switch OFF ($D T_s < t < T_s$):** An inductor resists an instantaneous drop in current, so its polarity flips to keep current flowing forward, forward-biasing the freewheeling diode. Now $v_L = -V_o$, and $i_L$ ramps linearly downward while delivering stored energy to the load.

Setting the net volt-seconds over $T_s$ to zero gives the ideal Buck conversion ratio:

$$(V_s - V_o)\,D T_s + (-V_o)(1 - D)T_s = 0 \implies V_o = D\,V_s$$

Because the inductor connects directly to the output node, average inductor current equals average load current ($I_L = I_o = V_o / R$). Peak-to-peak inductor current ripple $\Delta i_L$ follows from the OFF-interval slope ($|v_L| = V_o$ for duration $(1-D)T_s$):

$$\Delta i_L = \frac{V_o(1 - D)}{L f_s} = \frac{V_s D(1 - D)}{L f_s}$$

Since the AC component of $i_L$ (a triangular wave of peak $\Delta i_L / 2$) flows entirely into the output capacitor, integrating the positive triangle of charge over half a period ($\Delta Q = \frac{1}{2}\cdot\frac{T_s}{2}\cdot\frac{\Delta i_L}{2} = \frac{\Delta i_L T_s}{8}$) yields the ideal output voltage ripple:

$$\Delta v_o = \frac{\Delta Q}{C} = \frac{\Delta i_L}{8 C f_s} \implies \frac{\Delta v_o}{V_o} = \frac{1 - D}{8 L C f_s^2}$$

### 2.2 Boost (step-up) converter and the inductor-resistance ceiling

In a Boost converter, the inductor connects directly to the input source $V_s$, the switch shunts the inductor output to ground, and the diode feeds the output capacitor and load *(Hart Ch. 6, pp. 211-220)*:

- **Switch ON ($0 < t < D T_s$):** The switch grounds the right side of the inductor ($v_L = V_s$) and charges the inductor from the source. The diode is reverse-biased by $V_o$, so the output capacitor alone supplies load current $I_o$.
- **Switch OFF ($D T_s < t < T_s$):** The collapsing magnetic field puts the inductor in series with $V_s$, pushing voltage above $V_s$ to forward-bias the diode ($v_L = V_s - V_o < 0$) and recharge the output capacitor.

Applying inductor volt-second balance gives the ideal Boost voltage ratio:

$$V_s\,D T_s + (V_s - V_o)(1 - D)T_s = 0 \implies V_o = \frac{V_s}{1 - D}$$

Power conservation ($V_s I_L = V_o I_o$) reveals a critical stress factor for Boost sizing: because the source feeds the inductor continuously, the average inductor current is larger than the load current by $1/(1-D)$:

$$I_L = \frac{I_o}{1 - D} = \frac{V_o}{(1 - D)R}, \qquad \Delta i_L = \frac{V_s D}{L f_s}$$

During the ON interval ($D T_s$), the capacitor discharges at constant current $I_o$, giving the Boost output voltage ripple directly from $\Delta Q = I_o D T_s = C \Delta v_o$:

$$\frac{\Delta v_o}{V_o} = \frac{D}{R C f_s}$$

In a real Boost converter, the inductor copper winding has series resistance $r_L$. Because $I_L = I_o / (1-D)$ grows rapidly as $D \to 1$, the copper drop $I_L r_L$ consumes the available voltage and reduces the output gain *(Hart Ch. 6, pp. 218-220; Erickson & Maksimovic Ch. 3)*:

$$\frac{V_o}{V_s} = \frac{1}{1 - D} \cdot \frac{1}{1 + \dfrac{r_L}{R(1 - D)^2}}$$

As $D \to 1$, $(1-D)^2 \to 0$ and the real Boost gain plunges to zero instead of rising to infinity. Practical Boost converters rarely exceed a step-up ratio of 4 to 5 ($D \le 0.80$) without switching to a transformer-isolated topology.

### 2.3 Inverting Buck-Boost converter (and Cuk / SEPIC variants)

Placing the switch in series with $V_s$, shunting the inductor to ground, and pointing the diode back toward the switch-inductor node creates the **inverting Buck-Boost converter** *(Hart Ch. 6, pp. 221-225)*. When the switch is ON, $v_L = V_s$; when the switch is OFF, the inductor current flows up through the diode, pulling the output terminal negative ($v_L = V_o < 0$, or with magnitude $|V_o|$ written explicitly, $v_L = -|V_o|$). Volt-second balance gives:

$$V_s\,D T_s + V_o(1 - D)T_s = 0 \implies V_o = -V_s\frac{D}{1 - D}$$

The magnitude steps down for $D < 0.5$ and steps up for $D > 0.5$, while inverting polarity. Both input and output currents are pulsating, so ripple matches the Boost capacitor form ($\Delta v_o / |V_o| = D / (R C f_s)$). Where a non-inverting buck-boost output or continuous input current is required, engineers use the **Cuk** converter (inverting, continuous input and output currents) or the **SEPIC** (Single-Ended Primary-Inductor Converter, non-inverting $V_o = +V_s \frac{D}{1-D}$) *(Hart Ch. 6, pp. 226-235)*.

> [!tip] Quick fact
> In CCM, all three basic converter gain formulas come from one rule: $v_{L,\text{on}} D + v_{L,\text{off}}(1-D) = 0$. Buck has continuous output current ($I_L = I_o$); Boost has continuous input current ($I_L = I_o/(1-D)$); Buck-Boost has pulsating current at both ports ($I_L = I_o/(1-D)$).

| Converter Topology (Ideal CCM) | Voltage Ratio $M(D) = V_o/V_s$ | Average Inductor Current $I_L$ | Inductor Ripple $\Delta i_L$ | Output Voltage Ripple $\Delta v_o / |V_o|$ |
|---|---|---|---|---|
| **Buck** | $D$ | $I_o$ | $\dfrac{V_o(1-D)}{L f_s}$ | $\dfrac{1 - D}{8 L C f_s^2}$ |
| **Boost** | $\dfrac{1}{1 - D}$ | $\dfrac{I_o}{1 - D}$ | $\dfrac{V_s D}{L f_s}$ | $\dfrac{D}{R C f_s}$ |
| **Buck-Boost** | $-\dfrac{D}{1 - D}$ | $\dfrac{I_o}{1 - D}$ | $\dfrac{V_s D}{L f_s}$ | $\dfrac{D}{R C f_s}$ |

![[be-smps-02-buck-boost-waveforms-and-gain.webp|480]]
*Figure 2. (a) Ideal CCM voltage conversion ratios for Buck, Boost, and Buck-Boost converters alongside the non-ideal Boost gain drop caused by inductor winding resistance ($r_L/R = 0.025$). (b) CCM Buck inductor voltage $v_L(t)$ showing equal volt-second areas ($+A = -A$) and triangular inductor current $i_L(t)$. Based on Hart Ch. 6, pp. 198-221.*

> [!example] Worked Example 2: CCM Buck Converter Sizing and Non-Ideal Boost Voltage Drop
> *(Adapted from Hart Ch. 6, pp. 205-207 and pp. 218-220)*
>
> **(a)** Design an ideal CCM Buck converter with $V_s = 48\text{ V}$, $V_o = 12\text{ V}$, $P_o = 60\text{ W}$, and $f_s = 50\text{ kHz}$. Determine the duty cycle $D$, load resistance $R$, required inductance $L$ to limit peak-to-peak inductor current ripple to $20\%$ of average load current, peak and minimum inductor currents ($I_{L,\max}$, $I_{L,\min}$), and minimum output capacitance $C$ to keep output voltage ripple $\Delta v_o / V_o \le 0.5\%$.
> **(b)** A Boost converter steps $V_s = 12\text{ V}$ up at $D = 0.75$ into a load $R = 20\ \Omega$. If the inductor has winding resistance $r_L = 0.5\ \Omega$ (all other components ideal), find the ideal output voltage, actual output voltage $V_o$, average inductor current $I_L$, and efficiency $\eta$.
>
> **Basis.** Ideal CCM small-ripple equations for part (a); steady-state equivalent circuit model with series inductor resistance $r_L$ for part (b).
>
> **Step 1. Buck duty cycle, load current, and ripple target (part a)**
> $$D = \frac{V_o}{V_s} = \frac{12\text{ V}}{48\text{ V}} = 0.250$$
> $$I_o = \frac{P_o}{V_o} = \frac{60\text{ W}}{12\text{ V}} = 5.00\text{ A}, \qquad R = \frac{V_o}{I_o} = \frac{12\text{ V}}{5.00\text{ A}} = 2.40\ \Omega$$
> $$\Delta i_L = 0.20\,I_o = 0.20(5.00\text{ A}) = 1.00\text{ A}$$
>
> **Step 2. Buck inductance, peak/minimum current, and capacitance (part a)**
> $$L = \frac{V_o(1 - D)}{\Delta i_L f_s} = \frac{(12\text{ V})(1 - 0.250)}{(1.00\text{ A})(50\times 10^3\text{ Hz})} = 1.80\times 10^{-4}\text{ H} = 180\ \mu\text{H}$$
> $$I_{L,\max} = I_o + \frac{\Delta i_L}{2} = 5.00\text{ A} + 0.50\text{ A} = 5.50\text{ A}, \qquad I_{L,\min} = I_o - \frac{\Delta i_L}{2} = 4.50\text{ A} > 0\text{ (CCM verified)}$$
> $$C = \frac{1 - D}{8 L f_s^2 (\Delta v_o / V_o)} = \frac{1 - 0.250}{8(180\times 10^{-6}\text{ H})(50\times 10^3\text{ Hz})^2(0.005)} = 41.67\ \mu\text{F}$$
>
> **Step 3. Boost ideal versus non-ideal output voltage (part b)**
> $$V_{o,\text{ideal}} = \frac{V_s}{1 - D} = \frac{12\text{ V}}{1 - 0.75} = 48.00\text{ V}$$
> With $r_L = 0.5\ \Omega$ and $R = 20\ \Omega$:
> $$V_o = \frac{V_s}{1 - D}\cdot\frac{1}{1 + \dfrac{r_L}{R(1 - D)^2}} = \frac{12\text{ V}}{0.25}\cdot\frac{1}{1 + \dfrac{0.5\ \Omega}{(20\ \Omega)(0.25)^2}} = \frac{48.00\text{ V}}{1 + 0.40} = 34.29\text{ V}$$
>
> **Step 4. Boost inductor current and efficiency (part b)**
> $$I_o = \frac{V_o}{R} = \frac{34.29\text{ V}}{20\ \Omega} = 1.714\text{ A}, \qquad I_L = \frac{I_o}{1 - D} = \frac{1.714\text{ A}}{0.25} = 6.857\text{ A}$$
> $$\eta = \frac{P_o}{P_{\text{in}}} = \frac{V_o I_o}{V_s I_L} = \frac{(34.29\text{ V})(1.714\text{ A})}{(12\text{ V})(6.857\text{ A})} \times 100\% = 71.43\%$$
> Even a modest $0.5\ \Omega$ winding resistance cuts the Boost output from $48\text{ V}$ down to $34.29\text{ V}$ and drops efficiency to $71.4\%$ because the inductor carries four times the load current.
>
> > [!success] Answer
> > **(a)** Buck converter: $D = 0.250$, $L = 180\ \mu\text{H}$, $C = 41.7\ \mu\text{F}$, $I_{L,\max} = 5.50\text{ A}$, $I_{L,\min} = 4.50\text{ A}$.
> > **(b)** Boost converter: $V_{o,\text{ideal}} = 48.00\text{ V}$, actual $V_o = 34.29\text{ V}$, $I_L = 6.86\text{ A}$, $\eta = 71.43\%$.

## 3. Discontinuous conduction mode (DCM), boundary inductance, and closed-loop PWM regulation

Consider what happens to the Buck converter in Worked Example 2 when the plant machinery goes into standby and the load current drops from $5.0\text{ A}$ down to $0.3\text{ A}$. Because the peak-to-peak inductor ripple $\Delta i_L = 1.0\text{ A}$ depends only on $V_o$, $D$, $L$, and $f_s$ (not on the load), the triangular current waveform shifts downward as $I_o$ falls until its valley touches zero. Once $i_L$ reaches zero, the unidirectional freewheeling diode turns OFF and blocks negative current and holds $i_L = 0$ for the rest of the switching cycle *(Hart Ch. 6, pp. 241-246; Erickson & Maksimovic Ch. 5)*.

### 3.1 Boundary conduction mode (BCM) and critical inductance

The converter sits at the exact **CCM/DCM boundary (Boundary Conduction Mode)** when $I_{L,\min} = 0$, which means the average inductor current equals half the peak-to-peak ripple:

$$I_L = \frac{\Delta i_L}{2}$$

Substituting $I_L$ and $\Delta i_L$ for each converter yields the **minimum (critical) inductance** $L_{\text{min}}$ required to remain in CCM at load resistance $R$, or equivalently the **critical load resistance** $R_{\text{crit}}$ above which a fixed inductor enters DCM *(Hart Ch. 6, pp. 201, 213, 223)*:

- **Buck converter boundary:**
  $$\frac{V_o}{R} = \frac{V_o(1 - D)}{2 L f_s} \implies L_{\text{min,buck}} = \frac{(1 - D)R}{2 f_s}, \qquad R_{\text{crit,buck}} = \frac{2 L f_s}{1 - D}$$
- **Boost converter boundary:**
  $$\frac{V_o}{(1 - D)R} = \frac{V_s D}{2 L f_s} = \frac{V_o(1 - D)D}{2 L f_s} \implies L_{\text{min,boost}} = \frac{D(1 - D)^2 R}{2 f_s}$$
- **Buck-Boost converter boundary:**
  $$L_{\text{min,bb}} = \frac{(1 - D)^2 R}{2 f_s}$$

Notice that entering DCM happens at **light load** (large $R$, small $I_o$). If a synchronous Buck converter replaces the freewheeling diode with a MOSFET kept turned on during $(1-D)T_s$, negative inductor current can flow and the converter stays in forced CCM down to zero load.

### 3.2 Why output voltage rises in DCM

In DCM, the switching period splits into three subintervals: the switch conducts for $D_1 T_s$ (where $D_1 = D$), the diode conducts for $D_2 T_s$ until $i_L$ hits zero, and both switches are OFF ($i_L = 0$, $v_L = 0$) for the dead interval $D_3 T_s = (1 - D_1 - D_2)T_s$. Applying volt-second balance to a Buck converter over the two active intervals gives $(V_s - V_o)D_1 = V_o D_2$. Combining this with the average load current $I_o = \frac{V_o}{R} = \frac{1}{2} I_{\text{pk}}(D_1 + D_2)$ and defining the dimensionless parameter $K = \frac{2 L f_s}{R}$ yields the exact **DCM Buck conversion ratio** *(Erickson & Maksimovic Ch. 5; Hart Ch. 6, p. 243)*:

$$M_{\text{DCM,buck}} = \frac{V_o}{V_s} = \frac{2}{1 + \sqrt{1 + \dfrac{4 K}{D^2}}}, \qquad K = \frac{2 L f_s}{R}$$

At open-circuit load ($R \to \infty$), $K \to 0$ and $V_o \to V_s$ regardless of $D$. Unlike CCM where $V_o = D V_s$ is independent of load, a DCM converter's open-loop voltage depends heavily on $R$, so closed-loop feedback must immediately reduce $D$ whenever load drops.

### 3.3 Closed-loop PWM regulation using op-amps and comparators

In [[Operational Amplifiers, Thyristors (SCR and TRIAC), and Digital Logic Gates]] (Sections 1 and 2), you built negative-feedback op-amp amplifiers and open-loop comparators. An SMPS controller combines those exact two circuits into a **closed-loop pulse-width modulation (PWM)** regulator *(Hart Ch. 7, p. 302; Mohan et al. Ch. 10)*:

1. **Voltage sensing and error amplifier:** A resistive divider scales $V_o$ down to match a stable bandgap reference $V_{\text{ref}}$ (commonly $1.25\text{ V}$ or $2.5\text{ V}$). An op-amp error amplifier with $RC$ compensation amplifies $(V_{\text{ref}} - V_{\text{sense}})$ to produce a smooth control voltage $v_c$.
2. **PWM comparator:** An open-loop comparator compares $v_c$ against a fixed-frequency sawtooth ramp $v_{\text{ramp}}(t)$ of peak amplitude $V_{\text{ramp,pk}}$ running at $f_s$. Whenever $v_c > v_{\text{ramp}}$, the comparator outputs logic HIGH; when $v_{\text{ramp}}$ exceeds $v_c$, it snaps LOW. By similar triangles, the resulting duty cycle is linear in $v_c$:
   $$D = \frac{v_c}{V_{\text{ramp,pk}}}$$
3. **Gate driver:** A high-current push-pull MOSFET driver rapidly charges and discharges the power MOSFET's gate capacitance ($C_{\text{iss}}$) to keep $t_r$ and $t_f$ in the tens-of-nanoseconds range.

If a sudden load increase pulls $V_o$ slightly down, the error amplifier raises $v_c$, widening the PWM gate pulse $D$ on the very next switching cycle until $V_o$ returns to setpoint. This architecture is **voltage-mode control**; industrial supplies frequently add an inner inductor-current sensing loop (**peak current-mode control**) for inherent cycle-by-cycle overcurrent protection and faster line-transient rejection.

> [!tip] Quick fact
> A converter enters DCM when load resistance exceeds $R_{\text{crit}}$ (light load) so $i_L$ hits zero before $T_s$ ends. In open-loop DCM, $V_o$ rises above its CCM value as $R$ increases; closed-loop PWM feedback prevents overvoltage by shrinking $D$.

![[be-smps-03-ccm-dcm-and-pwm-loop.webp|480]]
*Figure 3. (a) Inductor current waveforms in CCM, Boundary Conduction Mode (BCM, $I_L = \Delta i_L / 2$), and DCM showing the zero-current interval $D_3 T_s$. (b) Closed-loop PWM comparator slicing a fixed-frequency sawtooth carrier $v_{\text{ramp}}$ with error-amplifier voltage $v_c$ to generate gate pulses of width $D T_s$. Based on Hart Ch. 6, pp. 241-245 and Ch. 7, p. 302.*

> [!example] Worked Example 3: Buck CCM/DCM Boundary and Open-Loop DCM Voltage Rise
> *(Adapted from Hart Ch. 6, pp. 242-244 and Erickson & Maksimovic Ch. 5)*
>
> The Buck converter designed in Worked Example 2(a) has $V_s = 48\text{ V}$, $L = 180\ \mu\text{H}$, $f_s = 50\text{ kHz}$, and operates open-loop at fixed duty cycle $D = 0.25$.
> **(a)** Find the critical load resistance $R_{\text{crit}}$ and minimum load current $I_{o,\text{crit}}$ at the CCM/DCM boundary.
> **(b)** If the load resistance increases to $R = 60\ \Omega$ while $D$ remains fixed at $0.25$, verify that the converter is in DCM and compute the new output voltage $V_o$, the diode conduction fraction $D_2$, and the peak inductor current $I_{\text{pk}}$.
>
> **Basis.** Ideal Buck boundary relation for part (a); exact DCM Buck conversion ratio and volt-second balance for part (b).
>
> **Step 1. Critical resistance and boundary current (part a)**
> $$R_{\text{crit}} = \frac{2 L f_s}{1 - D} = \frac{2(180\times 10^{-6}\text{ H})(50\times 10^3\text{ Hz})}{1 - 0.25} = \frac{18.0\ \Omega}{0.75} = 24.00\ \Omega$$
> At the boundary, CCM still holds ($V_o = D V_s = 12.00\text{ V}$):
> $$I_{o,\text{crit}} = \frac{V_o}{R_{\text{crit}}} = \frac{12.00\text{ V}}{24.00\ \Omega} = 0.500\text{ A}$$
> Check: $\Delta i_L / 2 = 1.00\text{ A} / 2 = 0.500\text{ A}$, matching $I_{o,\text{crit}}$.
>
> **Step 2. Mode check and DCM output voltage at $R = 60\ \Omega$ (part b)**
> Because $R = 60\ \Omega > R_{\text{crit}} = 24.00\ \Omega$, the converter operates in **DCM**. Compute $K$:
> $$K = \frac{2 L f_s}{R} = \frac{2(180\times 10^{-6}\text{ H})(50\times 10^3\text{ Hz})}{60\ \Omega} = 0.3000$$
> $$M_{\text{DCM}} = \frac{2}{1 + \sqrt{1 + \dfrac{4 K}{D^2}}} = \frac{2}{1 + \sqrt{1 + \dfrac{4(0.3000)}{(0.25)^2}}} = \frac{2}{1 + \sqrt{20.20}} = 0.3640$$
> $$V_o = M_{\text{DCM}}\,V_s = (0.3640)(48\text{ V}) = 17.47\text{ V}$$
>
> **Step 3. Diode conduction fraction $D_2$, peak current, and load-current check**
> From volt-second balance $(V_s - V_o)D = V_o D_2$:
> $$D_2 = D\,\frac{V_s - V_o}{V_o} = (0.25)\frac{48\text{ V} - 17.47\text{ V}}{17.47\text{ V}} = 0.4368$$
> Notice $D + D_2 = 0.25 + 0.4368 = 0.6868 < 1$, confirming the zero-current dead interval $D_3 = 0.3132$.
> $$I_{\text{pk}} = \frac{(V_s - V_o)D}{L f_s} = \frac{(48\text{ V} - 17.47\text{ V})(0.25)}{(180\times 10^{-6}\text{ H})(50\times 10^3\text{ Hz})} = 0.848\text{ A}$$
> Sanity check on average load current: $I_o = \frac{1}{2} I_{\text{pk}}(D + D_2) = 0.5(0.848\text{ A})(0.6868) = 0.291\text{ A}$, matching $V_o / R = 17.47\text{ V} / 60\ \Omega = 0.291\text{ A}$.
>
> > [!success] Answer
> > **(a)** $R_{\text{crit}} = 24.0\ \Omega$, $I_{o,\text{crit}} = 0.500\text{ A}$.
> > **(b)** In DCM at $R = 60\ \Omega$: $V_o = 17.47\text{ V}$ (up from $12\text{ V}$), $D_2 = 0.437$, $I_{\text{pk}} = 0.848\text{ A}$.

## 4. Transformer-isolated SMPS topologies and active Power Factor Correction (PFC)

Every laptop charger, desktop ATX power supply, and industrial 230 V AC to 24 V DC PLC power supply connects directly to hazardous Philippine grid mains ($230\text{ V}_{\text{rms}}$, $60\text{ Hz}$, whose full-wave rectified peak DC bus sits near $230\sqrt{2} = 325\text{ V}$). A non-isolated Buck converter cannot safely feed a touchable 24 V control rail from 325 V DC for two physical reasons: first, a shorted MOSFET would place lethal 325 V directly on the 24 V terminals; second, stepping 325 V down to 5 V or 12 V requires an impractically tiny duty cycle ($D < 0.04$), which increases switching losses and noise sensitivity *(Hart Ch. 7, pp. 265-269; Mohan et al. Ch. 10)*.

Inserting a **high-frequency ferrite isolation transformer** solves both problems simultaneously. It provides reinforced **galvanic isolation** (typically rated $3\text{--}4\text{ kV}_{\text{rms}}$) between mains and output, and its turns ratio $N_2 / N_1$ handles the bulk of the voltage step-down so the MOSFET can switch comfortably near $D \approx 0.35\text{--}0.45$. By Faraday's law ($V_{\text{rms}} = 4.44\,f\,N\,A_c\,B_{\max}$), raising the transformer operating frequency from $60\text{ Hz}$ to $60\text{ kHz}$ shrinks the required magnetic core cross-sectional area $A_c$ by roughly two orders of magnitude (accounting for ferrite's lower saturation flux density $B_{\max} \approx 0.3\text{ T}$ versus silicon steel's $1.5\text{ T}$). To preserve isolation in the feedback loop, the error signal crosses back from the secondary side to the primary PWM controller through an **optocoupler** (LED + phototransistor).

### 4.1 Flyback converter (isolated Buck-Boost)

The **Flyback converter** is the simplest isolated SMPS and dominates applications from $5\text{ W}$ to $150\text{ W}$ (phone adapters, PLC auxiliary rails, standby supplies) *(Hart Ch. 7, pp. 270-277)*. Physically, its "transformer" is a **two-winding coupled inductor** wound on an air-gapped ferrite core. The primary and secondary winding dots are arranged in opposite polarity:

- **Switch ON ($D T_s$):** Current ramps up in the primary winding $N_1$ and stores energy $\frac{1}{2} L_m i_{\text{pk}}^2$ in the air gap. Reversed dot polarity reverse-biases the secondary diode, so no power transfers to the load during $D T_s$.
- **Switch OFF ($(1-D)T_s$):** Winding polarities reverse, forward-biasing the secondary diode and dumping the stored magnetic energy into the output capacitor and load.

Volt-second balance on the primary magnetizing inductance $L_m$ gives the ideal CCM Flyback voltage ratio and peak off-state MOSFET blocking voltage:

$$V_o = V_s\left(\frac{D}{1 - D}\right)\left(\frac{N_2}{N_1}\right), \qquad V_{DS,\max} = V_s + \frac{N_1}{N_2}V_o + V_{\text{spike}}$$

The reflected secondary voltage $\frac{N_1}{N_2}V_o$ adds directly on top of the DC input bus $V_s$ when the switch turns off, and primary leakage inductance creates an additional spike $V_{\text{spike}}$ that must be absorbed by an RCD clamp snubber. Consequently, a 230 V AC mains Flyback typically requires a $650\text{ V}$ to $800\text{ V}$ rated MOSFET.

### 4.2 Forward converter (isolated Buck) and core flux reset

For $50\text{ W}$ to $300\text{ W}$, the **Forward converter** replaces the coupled energy-storage inductor with a true transformer whose primary and secondary dots share the same polarity *(Hart Ch. 7, pp. 277-285)*. When the primary switch closes, energy transfers immediately through the transformer and a secondary diode into a Buck-style output $LC$ filter:

$$V_o = V_s\,D\left(\frac{N_2}{N_1}\right)$$

Because the Forward transformer is not meant to store energy, its magnetizing current still ramps up during $D T_s$ and must be reset to zero every cycle or the core walks into saturation. A classic single-switch Forward converter adds a **tertiary reset winding ($N_3$)** with a reset diode that returns magnetizing energy back to $V_s$ during $(1-D)T_s$. Volt-second balance across the core requires $V_s D T_s \le V_s (N_1 / N_3)(1 - D)T_s$, imposing a strict maximum duty cycle:

$$D_{\max} = \frac{1}{1 + N_3 / N_1}$$

When $N_3 = N_1$, $D$ must stay strictly below $0.50$, and the MOSFET off-state stress reaches $V_{DS,\max} = V_s(1 + N_1 / N_3) = 2 V_s$.

### 4.3 Push-Pull, Half-Bridge, and Full-Bridge isolated converters

Above $300\text{ W}$, unipolar topologies (Flyback and Forward) underutilize the magnetic core because flux swings in only one quadrant of the $B$-$H$ loop. **Push-Pull**, **Half-Bridge**, and **Full-Bridge** converters drive the transformer primary with alternating $+V$ and $-V$ pulses, exciting the core symmetrically across both first and third quadrants and doubling power density *(Hart Ch. 7, pp. 287-298)*:

| Isolated Topology | Power Range | Ideal CCM Output $V_o$ | Ideal Switch Stress $V_{DS,\max}$ | Core Excitation |
|---|---|---|---|---|
| **Flyback** (1 switch) | $5\text{--}150\text{ W}$ | $V_s\left(\dfrac{D}{1-D}\right)\dfrac{N_2}{N_1}$ | $V_s + \dfrac{N_1}{N_2}V_o$ (+ spike) | Unipolar (air-gapped energy storage) |
| **Forward** (1 switch) | $50\text{--}300\text{ W}$ | $V_s D\dfrac{N_2}{N_1}$ ($D < 0.5$ if $N_3 = N_1$) | $V_s\left(1 + \dfrac{N_1}{N_3}\right)$ | Unipolar (requires reset winding) |
| **Push-Pull** (2 switches) | $100\text{--}750\text{ W}$ | $2 V_s D\dfrac{N_2}{N_1}$ ($D < 0.5$) | $2 V_s$ | Bipolar (center-tapped primary) |
| **Half-Bridge** (2 switches) | $200\text{ W--}1.5\text{ kW}$ | $V_s D\dfrac{N_2}{N_1}$ ($D < 0.5$) | $V_s$ | Bipolar (split DC-bus capacitors) |
| **Full-Bridge** (4 switches) | $500\text{ W--}10\text{ kW}+$ | $2 V_s D\dfrac{N_2}{N_1}$ ($D < 0.5$) | $V_s$ | Bipolar (highest transformer utilization) |

### 4.4 Active Boost Power Factor Correction (PFC)

A standard diode bridge rectifier followed by a large electrolytic bulk capacitor draws current from the 230 V AC grid only during the narrow peaks of the sine wave when $|v_{\text{ac}}(t)| > V_{\text{cap}}$. Those narrow current spikes drop the input power factor to $\text{PF} \approx 0.55\text{--}0.65$ and inject heavy 3rd, 5th, and 7th current harmonics into facility wiring *(Hart Ch. 7, pp. 299-301)*. To meet IEC 61000-3-2 harmonic limits above $75\text{ W}$, modern SMPS place an **Active Boost PFC** stage directly between the bridge rectifier and the bulk capacitor. Switching at $50\text{--}100\text{ kHz}$, the Boost stage shapes the average input current to track the rectified AC voltage waveform cleanly. This raises input power factor above $0.98$ while holding a rock-steady $380\text{--}400\text{ V}$ DC bus for universal ($100\text{--}240\text{ V}_{\text{rms}}$) mains input.

> [!tip] Quick fact
> In a Flyback converter, the transformer is a coupled energy-storage inductor with reversed dot polarity; in a Forward converter, energy transfers during $D T_s$ and a reset winding limits $D < 0.5$ when $N_3 = N_1$. Half-Bridge and Full-Bridge switches block only $V_s$, so they are standard above $300\text{ W}$ on 230 V mains.

![[be-smps-04-isolated-smps-comparison.webp|480]]
*Figure 4. (a) Core energy-transfer contrast between Flyback (energy storage, reversed dots) and Forward (direct transfer, tertiary reset winding) converters. (b) Typical continuous output power ranges across the five standard transformer-isolated SMPS topologies. Based on Hart Ch. 7, pp. 270-298.*

> [!example] Worked Example 4: Mains-Fed 100 W Flyback SMPS Turns Ratio and Switch Stress
> *(Board-format design problem based on Hart Ch. 7, pp. 270-277)*
>
> A $100\text{ W}$, $V_o = 24\text{ V}$ DC industrial DIN-rail Flyback SMPS is powered from rectified $230\text{ V}_{\text{rms}}$, $60\text{ Hz}$ Philippine mains (peak rectified DC bus $V_{dc} = 230\sqrt{2} = 325.27\text{ V}$, neglecting ripple). The designer selects a transformer turns ratio $N_1 : N_2 = 10 : 1$.
> **(a)** Find the steady-state CCM duty cycle $D$.
> **(b)** Compute the reflected secondary voltage $V_{\text{reflected}}$, the ideal peak MOSFET off-state voltage $V_{DS,\text{ideal}}$, and the peak drain voltage $V_{DS,\text{pk}}$ assuming a $30\%$ leakage-inductance spike above $V_{\text{reflected}}$. Recommend a standard MOSFET voltage rating.
> **(c)** Assuming an overall converter efficiency of $88\%$, find the input power $P_{\text{in}}$ and average DC-bus input current $I_{\text{in,avg}}$.
>
> **Basis.** Ideal CCM Flyback transfer equation for part (a); reflected-voltage plus leakage-spike model for part (b); steady-state power balance for part (c).
>
> **Step 1. Steady-state CCM duty cycle (part a)**
> From $V_o = V_{dc}\left(\frac{D}{1-D}\right)\left(\frac{N_2}{N_1}\right)$:
> $$\frac{D}{1 - D} = \frac{V_o}{V_{dc}}\cdot\frac{N_1}{N_2} = \frac{24\text{ V}}{325.27\text{ V}}(10) = 0.7379$$
> $$D = \frac{0.7379}{1 + 0.7379} = 0.4246\quad (42.5\%)$$
>
> **Step 2. Reflected voltage and peak MOSFET drain stress (part b)**
> $$V_{\text{reflected}} = \frac{N_1}{N_2}\,V_o = (10)(24\text{ V}) = 240.0\text{ V}$$
> $$V_{DS,\text{ideal}} = V_{dc} + V_{\text{reflected}} = 325.27\text{ V} + 240.0\text{ V} = 565.3\text{ V}$$
> Adding a $30\%$ leakage-inductance spike ($0.30 \times 240.0\text{ V} = 72.0\text{ V}$):
> $$V_{DS,\text{pk}} = 565.3\text{ V} + 72.0\text{ V} = 637.3\text{ V}$$
> Accounting for $+10\%$ mains overvoltage tolerance ($V_{dc}$ up to $358\text{ V}$), a **$700\text{ V}$ or $800\text{ V}$ MOSFET** is required (a $600\text{ V}$ device would fail in avalanche breakdown).
>
> **Step 3. Input power and average DC-bus current (part c)**
> $$P_{\text{in}} = \frac{P_o}{\eta} = \frac{100\text{ W}}{0.88} = 113.64\text{ W}$$
> $$I_{\text{in,avg}} = \frac{P_{\text{in}}}{V_{dc}} = \frac{113.64\text{ W}}{325.27\text{ V}} = 0.349\text{ A}$$
>
> > [!success] Answer
> > **(a)** $D = 0.425$ ($42.5\%$).
> > **(b)** $V_{\text{reflected}} = 240.0\text{ V}$, $V_{DS,\text{ideal}} = 565.3\text{ V}$, $V_{DS,\text{pk}} = 637.3\text{ V}$ (select a $700\text{ V}$ or $800\text{ V}$ MOSFET).
> > **(c)** $P_{\text{in}} = 113.6\text{ W}$, $I_{\text{in,avg}} = 0.349\text{ A}$.

## 5. Single-phase DC-AC inverters: half-bridge, full-bridge, square-wave, and harmonic analysis

Open a solar off-grid inverter or a server-room Uninterruptible Power Supply (UPS) and you will see heavy battery cables entering an array of power MOSFETs or IGBTs bolted to a fan-cooled heatsink. The job of an **inverter** is the exact reverse of a rectifier: it takes a fixed DC bus voltage $V_{dc}$ and synthesizes an alternating AC output of controlled amplitude and frequency *(Hart Ch. 8, pp. 331-340; Mohan et al. Ch. 8)*.

Two single-phase **Voltage-Source Inverter (VSI)** circuits form the foundation of all AC power electronics:

1. **Full-Bridge (H-Bridge) Inverter:** Four switches ($S_1, S_2, S_3, S_4$) arranged in two vertical legs across $V_{dc}$, with the AC load bridged between the midpoints of Leg A and Leg B. Closing diagonal pair $(S_1, S_4)$ applies $+V_{dc}$ across the load; closing $(S_2, S_3)$ applies $-V_{dc}$; closing both top switches $(S_1, S_3)$ or both bottom switches $(S_2, S_4)$ clamps the load to $0\text{ V}$.
2. **Half-Bridge Inverter:** Uses only two switches ($S_1, S_2$) in one leg paired with two equal split DC-bus capacitors (each holding $V_{dc}/2$). Closing $S_1$ applies $+V_{dc}/2$ to the load; closing $S_2$ applies $-V_{dc}/2$. It halves the switch count at the cost of halving the output voltage amplitude *(Hart Ch. 8, pp. 347-349)*.

Every inverter switch MUST have an **anti-parallel freewheeling diode** wired across it. Mechanical plant loads (induction motors, solenoid valves, transformers) are inductive, so load current lags voltage. When the switches flip polarity, the inductive load current continues flowing in the old direction for part of the cycle; the anti-parallel diodes return that reactive energy safely back to the DC bus capacitor instead of letting the inductor generate a destructive voltage spike.

### 5.1 Square-wave Fourier series and Total Harmonic Distortion (THD)

Switching a full-bridge inverter alternately between $+V_{dc}$ ($0 \le \omega_1 t < \pi$) and $-V_{dc}$ ($\pi \le \omega_1 t < 2\pi$) produces a pure **square wave** with total RMS voltage $V_{o,\text{rms}} = V_{dc}$. Expanding this odd symmetric square wave into a Fourier series isolates the useful fundamental sinusoid ($n = 1$) from the unwanted odd harmonics ($n = 3, 5, 7, \dots$) *(Hart Ch. 8, pp. 337-340)*:

$$v_o(t) = \sum_{n=1,3,5,\dots}^{\infty} \frac{4 V_{dc}}{n\pi}\sin(n\omega_1 t)$$

The RMS amplitude of the $n$-th harmonic and the fundamental ($n = 1$) are:

$$V_{n,\text{rms}} = \frac{4 V_{dc}}{\sqrt{2}\,n\pi} = \frac{2\sqrt{2}\,V_{dc}}{n\pi}, \qquad V_{1,\text{rms}} = \frac{2\sqrt{2}}{\pi}\,V_{dc} \approx 0.9003\,V_{dc}$$

For a **half-bridge square-wave inverter** (swings $\pm V_{dc}/2$), every voltage expression is exactly half: $V_{o,\text{rms}} = 0.5 V_{dc}$ and $V_{1,\text{rms}} = \frac{\sqrt{2}}{\pi}V_{dc} \approx 0.4502 V_{dc}$.

> [!info] Total Harmonic Distortion ($\text{THD}_v$)
> **Total Harmonic Distortion** measures how closely an inverter's output waveform approaches a pure sinusoid by comparing the RMS sum of all harmonic components ($n \ge 2$) against the fundamental RMS amplitude $V_{1,\text{rms}}$.
>
> Lower THD means less stray iron-core heating, torque pulsation, and audible hum in AC motors and transformers.
>
> Formula: $\text{THD}_v = \frac{\sqrt{\sum_{n=2}^{\infty} V_{n,\text{rms}}^2}}{V_{1,\text{rms}}} = \frac{\sqrt{V_{o,\text{rms}}^2 - V_{1,\text{rms}}^2}}{V_{1,\text{rms}}}$
>
> Units: dimensionless ratio or percentage (pure sine wave has $\text{THD}_v = 0\%$; pure square wave has $\text{THD}_v = 48.34\%$).
>
> *(Hart Ch. 2, p. 45; Ch. 8, p. 339)*

### 5.2 Quasi-square-wave (modified sine wave) and third-harmonic elimination

In a full-bridge inverter, adding a **zero-voltage dwell angle $\alpha$** at the start and end of each half-cycle (so $v_o = +V_{dc}$ only for $\alpha \le \omega_1 t \le \pi - \alpha$, and $v_o = 0$ during the blanking intervals) creates a **quasi-square wave** (marketed commercially as a "modified sine wave" UPS) *(Hart Ch. 8, pp. 343-346)*. Its total RMS voltage and $n$-th harmonic RMS amplitude become:

$$V_{o,\text{rms}} = V_{dc}\sqrt{\frac{\pi - 2\alpha}{\pi}}, \qquad V_{n,\text{rms}} = \frac{2\sqrt{2}\,V_{dc}}{n\pi}\cos(n\alpha) \quad (n = 1, 3, 5, \dots)$$

Inspecting the $\cos(n\alpha)$ factor reveals a classic harmonic-control trick: setting $\alpha = 30^\circ$ ($\pi/6\text{ rad}$) makes $\cos(3 \times 30^\circ) = \cos(90^\circ) = 0$, which completely eliminates the large 3rd harmonic (and every odd multiple of 3: 9th, 15th, etc.) and drops $\text{THD}_v$ from $48.34\%$ down to $31.08\%$.

> [!tip] Quick fact
> A full-bridge square-wave inverter has $V_{o,\text{rms}} = V_{dc}$, $V_{1,\text{rms}} = 0.9003\,V_{dc}$, and $\text{THD}_v = 48.34\%$. Inserting a $30^\circ$ zero-voltage dwell angle ($\alpha = 30^\circ$) zeroes out the 3rd harmonic completely and cuts $\text{THD}_v$ to $31.08\%$.

![[be-smps-05-single-phase-inverter-harmonics.webp|480]]
*Figure 5. (a) Single-phase full-bridge square-wave ($\alpha = 0^\circ$) versus quasi-square-wave ($\alpha = 30^\circ$) output and its fundamental sinusoid. (b) Normalized odd-harmonic spectrum showing complete elimination of the 3rd and 9th harmonics at $\alpha = 30^\circ$. Based on Hart Ch. 8, pp. 337-346.*

> [!example] Worked Example 5: Full-Bridge Square-Wave versus Quasi-Square-Wave Harmonic Analysis
> *(Adapted from Hart Ch. 8, pp. 338-346)*
>
> A single-phase full-bridge backup UPS inverter runs from a $V_{dc} = 48\text{ V}$ battery bank.
> **(a)** In pure square-wave mode ($\alpha = 0^\circ$), compute the total RMS output voltage $V_{o,\text{rms}}$, fundamental RMS voltage $V_{1,\text{rms}}$, 3rd and 5th harmonic RMS voltages ($V_{3,\text{rms}}$, $V_{5,\text{rms}}$), and $\text{THD}_v$.
> **(b)** The controller switches to quasi-square-wave mode with dwell angle $\alpha = 30^\circ$. Recompute $V_{o,\text{rms}}$, $V_{1,\text{rms}}$, $V_{3,\text{rms}}$, $V_{5,\text{rms}}$, and $\text{THD}_v$.
>
> **Basis.** Exact Fourier series and Parseval RMS identity for odd half-wave-symmetric full-bridge waveforms.
>
> **Step 1. Pure square-wave mode ($\alpha = 0^\circ$, part a)**
> $$V_{o,\text{rms}} = V_{dc} = 48.00\text{ V}$$
> $$V_{1,\text{rms}} = \frac{2\sqrt{2}}{\pi}\,V_{dc} = (0.90032)(48.00\text{ V}) = 43.22\text{ V}$$
> $$V_{3,\text{rms}} = \frac{V_{1,\text{rms}}}{3} = \frac{43.22\text{ V}}{3} = 14.41\text{ V}, \qquad V_{5,\text{rms}} = \frac{V_{1,\text{rms}}}{5} = \frac{43.22\text{ V}}{5} = 8.64\text{ V}$$
> $$\text{THD}_v = \frac{\sqrt{V_{o,\text{rms}}^2 - V_{1,\text{rms}}^2}}{V_{1,\text{rms}}} \times 100\% = \frac{\sqrt{48.00^2 - 43.22^2}}{43.22} \times 100\% = 48.34\%$$
>
> **Step 2. Quasi-square-wave mode ($\alpha = 30^\circ = \pi/6\text{ rad}$, part b)**
> $$V_{o,\text{rms}} = V_{dc}\sqrt{\frac{\pi - 2(\pi/6)}{\pi}} = (48.00\text{ V})\sqrt{\frac{2}{3}} = 39.19\text{ V}$$
> $$V_{1,\text{rms}} = \frac{2\sqrt{2}}{\pi}\,V_{dc}\cos(30^\circ) = (43.22\text{ V})(0.86603) = 37.43\text{ V}$$
> $$V_{3,\text{rms}} = \frac{2\sqrt{2}}{3\pi}\,V_{dc}|\cos(90^\circ)| = 0.00\text{ V}$$
> $$V_{5,\text{rms}} = \frac{2\sqrt{2}}{5\pi}\,V_{dc}|\cos(150^\circ)| = (8.64\text{ V})(0.86603) = 7.49\text{ V}$$
> $$\text{THD}_v = \frac{\sqrt{39.19^2 - 37.43^2}}{37.43} \times 100\% = 31.08\%$$
>
> > [!success] Answer
> > **(a)** Pure square wave: $V_{o,\text{rms}} = 48.00\text{ V}$, $V_{1,\text{rms}} = 43.22\text{ V}$, $V_{3,\text{rms}} = 14.41\text{ V}$, $V_{5,\text{rms}} = 8.64\text{ V}$, $\text{THD}_v = 48.34\%$.
> > **(b)** Quasi-square wave ($\alpha = 30^\circ$): $V_{o,\text{rms}} = 39.19\text{ V}$, $V_{1,\text{rms}} = 37.43\text{ V}$, $V_{3,\text{rms}} = 0\text{ V}$, $V_{5,\text{rms}} = 7.49\text{ V}$, $\text{THD}_v = 31.08\%$.

## 6. Sinusoidal Pulse-Width Modulation (SPWM), bipolar versus unipolar switching, and dead time

Even with the 3rd harmonic eliminated, a $31.1\%$ THD quasi-square wave still carries a strong 5th harmonic ($300\text{ Hz}$) and 7th harmonic ($420\text{ Hz}$). Filtering out $300\text{ Hz}$ from a $60\text{ Hz}$ fundamental requires huge, expensive low-frequency inductors and capacitors. **Sinusoidal Pulse-Width Modulation (SPWM)** solves this cleanly: instead of switching the inverter bridge once per half-cycle, the controller switches it thousands of times per second so that the local average of the narrow and wide pulses traces a clean $60\text{ Hz}$ sine wave *(Hart Ch. 8, pp. 357-365; Mohan et al. Ch. 8)*.

### 6.1 Amplitude and frequency modulation indices

SPWM uses the same comparator principle from Section 3.3, replacing the DC error voltage with a sinusoidal **reference (modulating) signal** $v_{\text{ref}}(t) = V_{m,\text{ref}}\sin(\omega_1 t)$ at the desired AC output frequency $f_1$ (e.g., $60\text{ Hz}$) and comparing it against a high-frequency **triangular carrier** $v_{\text{tri}}(t)$ of peak amplitude $V_{m,\text{tri}}$ and frequency $f_c$ (typically $5\text{ kHz}$ to $20\text{ kHz}$). Two dimensionless ratios govern the output waveform:

$$m_a = \frac{V_{m,\text{ref}}}{V_{m,\text{tri}}} \quad (\text{amplitude modulation index}), \qquad m_f = \frac{f_c}{f_1} \quad (\text{frequency modulation ratio})$$

In the **linear modulation region** ($0 \le m_a \le 1$), the fundamental peak output of a full-bridge SPWM inverter scales linearly with $m_a$ and $V_{dc}$:

$$V_{1,m} = m_a\,V_{dc}, \qquad V_{1,\text{rms}} = \frac{m_a\,V_{dc}}{\sqrt{2}} \approx 0.7071\,m_a\,V_{dc} \qquad (0 \le m_a \le 1)$$

For a half-bridge SPWM inverter, $V_{1,m} = \frac{1}{2} m_a V_{dc}$. Pushing $m_a > 1$ enters **overmodulation**: the fundamental voltage continues rising toward the square-wave ceiling of $\frac{4}{\pi}V_{dc} \approx 1.273 V_{dc}$, but low-order harmonics ($n = 3, 5, 7$) reappear. Choosing $m_f$ to be an **odd integer** (synchronized PWM) guarantees half-wave symmetry and eliminates all even harmonics.

### 6.2 Bipolar versus unipolar SPWM

A full-bridge inverter can implement SPWM in two distinct switching patterns *(Hart Ch. 8, pp. 357-363)*:

1. **Bipolar SPWM:** Diagonal switch pairs $(S_1, S_4)$ and $(S_2, S_3)$ switch together from a single comparator ($v_{\text{ref}}$ vs. $v_{\text{tri}}$). The output jumps between $+V_{dc}$ and $-V_{dc}$ on every carrier cycle. The lowest dominant harmonic frequencies cluster around the carrier frequency: $f_h = m_f f_1$ and sidebands $(m_f \pm 2)f_1$.
2. **Unipolar SPWM:** Leg A compares $+v_{\text{ref}}$ against $v_{\text{tri}}$, while Leg B compares $-v_{\text{ref}}$ against the same $v_{\text{tri}}$. During the positive half-cycle, $v_o$ switches only between $+V_{dc}$ and $0\text{ V}$; during the negative half-cycle, it switches only between $0\text{ V}$ and $-V_{dc}$. The harmonics at $m_f$ cancel completely and shift the lowest dominant harmonic sidebands up to **$(2 m_f \pm 1)f_1$**. Doubling the effective ripple frequency while halving the voltage step ($\Delta V = V_{dc}$ instead of $2 V_{dc}$) cuts the required output filter size by roughly a factor of four.

### 6.3 Shoot-through protection and dead time ($t_d$)

If the top switch $S_1$ and bottom switch $S_2$ in the same inverter leg ever conduct simultaneously, even for a fraction of a microsecond during a transition, they create a direct low-impedance short circuit across the DC bus capacitor called **shoot-through**. Because MOSFETs and IGBTs turn off more slowly than they turn on, every gate driver inserts a deliberate blanking delay called **dead time ($t_d$)** (typically $0.5$ to $3\ \mu\text{s}$) between turning one switch OFF and commanding its complement ON. Dead time prevents direct leg failure at the cost of a small fundamental voltage drop ($\Delta V_1 \approx \frac{4}{\pi} f_c t_d V_{dc}$) and minor low-order waveform distortion at high $f_c$.

> [!tip] Quick fact
> In linear SPWM ($m_a \le 1$), a full-bridge inverter gives $V_{1,\text{rms}} = m_a V_{dc} / \sqrt{2}$ regardless of whether bipolar or unipolar switching is used. Unipolar switching pushes the lowest harmonic sidebands from $m_f \pm 2$ up to $2 m_f \pm 1$, which cuts the required output filter size.

![[be-smps-06-spwm-bipolar-unipolar.webp|480]]
*Figure 6. (a) Sinusoidal references ($\pm v_{\text{ref}}$, $m_a = 0.8$) compared against a triangular carrier ($m_f = 15$). (b) Bipolar SPWM output switching $\pm V_{dc}$. (c) Unipolar SPWM output switching $+V_{dc} \leftrightarrow 0 \leftrightarrow -V_{dc}$ at twice the effective ripple frequency. Based on Hart Ch. 8, pp. 357-362.*

> [!example] Worked Example 6: Single-Phase Full-Bridge SPWM Inverter Design for 230 V, 60 Hz Output
> *(Board-format design problem based on Hart Ch. 8, pp. 357-364)*
>
> A residential solar-hybrid full-bridge SPWM inverter powered by a regulated $V_{dc} = 400\text{ V}$ DC link must deliver a clean $V_{1,\text{rms}} = 230\text{ V}$, $f_1 = 60\text{ Hz}$ sinusoidal output (Philippine residential standard). The controller uses an odd frequency modulation ratio $m_f = 99$.
> **(a)** Calculate the required amplitude modulation index $m_a$ and verify that the inverter stays in the linear modulation region.
> **(b)** Find the triangular carrier frequency $f_c$.
> **(c)** Identify the lowest dominant harmonic frequencies present in the unfiltered output voltage under (i) bipolar SPWM and (ii) unipolar SPWM.
>
> **Basis.** Linear-region full-bridge SPWM fundamental relation ($m_a \le 1$) and synchronized odd-$m_f$ harmonic sideband rules.
>
> **Step 1. Amplitude modulation index $m_a$ (part a)**
> $$V_{1,m} = \sqrt{2}\,V_{1,\text{rms}} = \sqrt{2}(230\text{ V}) = 325.27\text{ V}$$
> $$m_a = \frac{V_{1,m}}{V_{dc}} = \frac{325.27\text{ V}}{400\text{ V}} = 0.8132$$
> Because $m_a = 0.8132 \le 1.0$, the inverter operates cleanly in the **linear modulation region** with headroom for battery sag or load voltage drop.
>
> **Step 2. Carrier frequency $f_c$ (part b)**
> $$f_c = m_f\,f_1 = (99)(60\text{ Hz}) = 5940\text{ Hz} = 5.94\text{ kHz}$$
>
> **Step 3. Lowest dominant harmonic frequencies (part c)**
> - **Bipolar SPWM** (centered at $m_f$ and $m_f \pm 2$):
>   $$f_{97} = 97(60\text{ Hz}) = 5820\text{ Hz}, \qquad f_{99} = 99(60\text{ Hz}) = 5940\text{ Hz}, \qquad f_{101} = 101(60\text{ Hz}) = 6060\text{ Hz}$$
> - **Unipolar SPWM** (carrier $m_f$ cancels; centered at $2 m_f \pm 1 = 197, 199$):
>   $$f_{197} = 197(60\text{ Hz}) = 11\,820\text{ Hz} = 11.82\text{ kHz}, \qquad f_{199} = 199(60\text{ Hz}) = 11\,940\text{ Hz} = 11.94\text{ kHz}$$
>
> > [!success] Answer
> > **(a)** $m_a = 0.813$ (linear region confirmed).
> > **(b)** $f_c = 5.94\text{ kHz}$.
> > **(c)** Lowest dominant harmonics: bipolar at $5.82, 5.94, 6.06\text{ kHz}$; unipolar at $11.82$ and $11.94\text{ kHz}$.

## 7. Three-phase voltage-source inverters (VSI) and Variable-Frequency Drives (VFDs) for mechanical systems

Walk into any modern industrial pump room, chilled-water HVAC plant, or cement kiln fan station and you will see wall-mounted **Variable-Frequency Drives (VFDs)** wired directly ahead of three-phase squirrel-cage induction motors. Before VFDs, mechanical engineers throttled centrifugal pumps and fans by partially closing discharge valves or dampers, which wasted shaft power as pressure drop. A VFD controls motor synchronous speed directly ($N_s = \frac{120 f_1}{P}$) by converting fixed $60\text{ Hz}$ plant AC into variable-frequency, variable-voltage three-phase AC. By the centrifugal **pump and fan affinity laws**, shaft power scales with the cube of speed ($P \propto N^3$), so slowing a pump from $60\text{ Hz}$ to $45\text{ Hz}$ ($75\%$ speed) cuts hydraulic power demand to $0.75^3 = 42.2\%$ ($57.8\%$ electrical energy savings).

Internally, a standard VFD consists of three stages: (1) a three-phase six-pulse diode bridge rectifier feeding (2) a large electrolytic **DC link capacitor** ($V_{dc} \approx 1.35\,V_{LL,\text{ac}}$ average, up to $\sqrt{2}\,V_{LL,\text{ac}}$ at light load), followed by (3) a **three-phase six-switch IGBT inverter** built from three half-bridge legs (Phases A, B, and C) switched $120^\circ$ apart *(Hart Ch. 8, pp. 371-382; Mohan et al. Ch. 8)*.

### 7.1 Six-step ($180^\circ$ conduction) three-phase VSI

When each of the six switches conducts for $180^\circ$ and the three legs switch $60^\circ$ apart, each line-to-line output voltage ($v_{ab}, v_{bc}, v_{ca}$) forms a quasi-square wave with $120^\circ$ conduction pulses and $60^\circ$ zero intervals (identical in shape to the $\alpha = 30^\circ$ wave of Section 5.2) *(Hart Ch. 8, pp. 371-377)*:

$$V_{LL,\text{rms}} = \sqrt{\frac{2}{3}}\,V_{dc} \approx 0.8165\,V_{dc}, \qquad V_{LL1,\text{rms}} = \frac{\sqrt{6}}{\pi}\,V_{dc} \approx 0.7797\,V_{dc}$$

Because all three phase legs share identical triplen harmonics ($n = 3, 9, 15, \dots$) in phase with one another, every triplen harmonic cancels automatically when subtracting phase voltages to form line-to-line voltages ($v_{ab} = v_{an} - v_{bn}$). Only harmonics of order $n = 6k \pm 1$ ($5, 7, 11, 13, \dots$) remain with $\text{THD}_{v,LL} = 31.08\%$.

### 7.2 Three-phase SPWM and Space-Vector PWM (SVPWM)

Comparing three $120^\circ$-displaced sinusoidal references ($v_{a,\text{ref}}, v_{b,\text{ref}}, v_{c,\text{ref}}$) against one shared triangular carrier yields **three-phase SPWM**. In the linear region ($0 \le m_a \le 1$), each phase-to-midpoint peak is $m_a (V_{dc}/2)$, so multiplying by $\sqrt{3}/\sqrt{2}$ gives the fundamental line-to-line RMS output *(Hart Ch. 8, p. 378)*:

$$V_{LL1,\text{rms}} = \frac{\sqrt{3}}{2\sqrt{2}}\,m_a\,V_{dc} \approx 0.6124\,m_a\,V_{dc} \qquad (\text{linear SPWM, } m_a \le 1)$$

Look closely at that $0.6124$ factor: on a $400\text{ V}$ three-phase Philippine industrial feeder, the rectified DC bus sits near $540\text{--}565\text{ V}$, which limits pure linear SPWM to $0.6124(565\text{ V}) = 346\text{ V}_{\text{rms}}$, which falls short of the motor's $400\text{ V}$ nameplate rating. Modern industrial VFDs fix this with **Space-Vector PWM (SVPWM)** (mathematically equivalent to injecting a $1/6$-amplitude 3rd harmonic into each phase reference, which cancels line-to-line while flattening the phase peaks). SVPWM raises the linear line-to-line ceiling by $\frac{2}{\sqrt{3}} = 1.1547$ ($+15.47\%$):

$$V_{LL1,\text{rms,max (SVPWM)}} = \frac{V_{dc}}{\sqrt{2}} \approx 0.7071\,V_{dc}$$

At $V_{dc} = 565.7\text{ V}$, SVPWM delivers the full $400\text{ V}_{\text{rms}}$ without overmodulation.

### 7.3 Constant $V/f$ speed control and dynamic braking

In an induction motor, air-gap magnetic flux is proportional to the ratio of stator voltage to frequency ($\Phi \propto V_{LL1}/f_1$). If a VFD lowered frequency $f_1$ while keeping voltage fixed at $400\text{ V}$, the stator core would saturate immediately and draw destructive magnetizing current; conversely, lowering voltage without lowering frequency starves the motor of torque. Therefore, below base frequency ($60\text{ Hz}$), the VFD maintains a **constant $V/f$ ratio** (constant-torque region) and ramps voltage linearly with frequency *(Hart Ch. 8, pp. 379-382)*. Above $60\text{ Hz}$, the inverter voltage hits its DC-bus ceiling ($400\text{ V}$), so flux weakens as $1/f_1$ and the motor enters the **field-weakening (constant-power) region**, where maximum torque falls inversely with speed.

When decelerating a high-inertia centrifugal fan or crane hoist, the induction motor briefly operates as an induction generator, pumping kinetic energy backward through the inverter's anti-parallel diodes into the DC link capacitor. Because a standard diode front-end rectifier cannot return power to the AC grid, the DC link voltage spikes rapidly until the VFD trips on overvoltage unless a **dynamic braking chopper** (an IGBT + power resistor across the DC bus) burns off the excess energy or an **Active Front End (AFE)** regenerates it back to the grid.

> [!tip] Quick fact
> For three-phase VSIs, remember three multipliers of $V_{dc}$ for fundamental line-to-line RMS voltage: linear SPWM is $0.6124\,m_a V_{dc}$, maximum linear SVPWM is $0.7071\,V_{dc}$ ($+15.47\%$), and six-step mode is $0.7797\,V_{dc}$ ($\text{THD} = 31.08\%$, no triplen harmonics).

![[be-smps-07-three-phase-vsi-and-vf-curve.webp|480]]
*Figure 7. (a) Three-phase six-step line-to-line output voltage $v_{ab}$ and its fundamental sinusoid ($V_{LL,\text{rms}} = 0.8165 V_{dc}$, $V_{LL1,\text{rms}} = 0.7797 V_{dc}$). (b) VFD constant-$V/f$ stator voltage profile and rated torque capability across base speed ($60\text{ Hz}$). Based on Hart Ch. 8, pp. 371-381.*

> [!example] Worked Example 7: Three-Phase VFD DC-Bus Sizing, Six-Step Output, and Constant $V/f$ Pump Control
> *(Board-format synthesis based on Hart Ch. 8, pp. 371-381)*
>
> A three-phase VFD drives a $400\text{ V}$, $60\text{ Hz}$, 4-pole centrifugal pump induction motor.
> **(a)** Find the minimum DC link voltage $V_{dc}$ required to produce $V_{LL1,\text{rms}} = 400\text{ V}$ under (i) linear SPWM at $m_a = 0.95$ and (ii) maximum linear SVPWM. Compare both values against the peak rectified DC bus of a $400\text{ V}_{\text{rms}}$ three-phase supply ($V_{dc,\text{pk}} = 400\sqrt{2} = 565.7\text{ V}$).
> **(b)** If the inverter operates in six-step ($180^\circ$ conduction) mode from $V_{dc} = 565\text{ V}$, find $V_{LL,\text{rms}}$, $V_{LL1,\text{rms}}$, and $\text{THD}_{v,LL}$.
> **(c)** Under constant $V/f$ control, determine the commanded line-to-line voltage, synchronous speed $N_s$, and theoretical affinity-law pump power percentage when the drive slows the motor to $f_1 = 45\text{ Hz}$.
>
> **Basis.** Ideal three-phase VSI voltage relations for parts (a) and (b); ideal constant-$V/f$ flux law and cubic pump affinity law ($P \propto N^3$) for part (c).
>
> **Step 1. Required DC link voltage under SPWM versus SVPWM (part a)**
> - Linear SPWM ($m_a = 0.95$):
>   $$V_{dc,\text{SPWM}} = \frac{V_{LL1,\text{rms}}}{0.6124\,m_a} = \frac{400\text{ V}}{(0.61237)(0.95)} = 687.6\text{ V}$$
> - Maximum linear SVPWM ($V_{LL1,\text{rms}} = V_{dc}/\sqrt{2}$):
>   $$V_{dc,\text{SVPWM}} = \sqrt{2}\,V_{LL1,\text{rms}} = \sqrt{2}(400\text{ V}) = 565.7\text{ V}$$
> Pure linear SPWM would require $687.6\text{ V}$ (unavailable from a passive $400\text{ V}$ rectifier without a boost stage), whereas SVPWM matches the $565.7\text{ V}$ peak rectified bus exactly.
>
> **Step 2. Six-step output voltages and THD at $V_{dc} = 565\text{ V}$ (part b)**
> $$V_{LL,\text{rms}} = \sqrt{\frac{2}{3}}\,V_{dc} = (0.81650)(565\text{ V}) = 461.3\text{ V}$$
> $$V_{LL1,\text{rms}} = \frac{\sqrt{6}}{\pi}\,V_{dc} = (0.77970)(565\text{ V}) = 440.5\text{ V}$$
> $$\text{THD}_{v,LL} = \frac{\sqrt{461.3^2 - 440.5^2}}{440.5} \times 100\% = 31.08\%$$
>
> **Step 3. Constant $V/f$ operation at $45\text{ Hz}$ (part c)**
> $$\frac{V}{f} = \frac{400\text{ V}}{60\text{ Hz}} = 6.667\text{ V/Hz} \implies V_{LL}(45\text{ Hz}) = (6.667\text{ V/Hz})(45\text{ Hz}) = 300.0\text{ V}$$
> $$N_{s,\text{base}} = \frac{120(60\text{ Hz})}{4} = 1800\text{ rpm}, \qquad N_s(45\text{ Hz}) = \frac{120(45\text{ Hz})}{4} = 1350\text{ rpm}$$
> $$\frac{P_{45}}{P_{60}} = \left(\frac{45\text{ Hz}}{60\text{ Hz}}\right)^3 = (0.75)^3 = 0.4219\quad (42.2\%\text{ of rated power, saving } 57.8\%)$$
>
> > [!success] Answer
> > **(a)** $V_{dc,\text{SPWM}} = 687.6\text{ V}$ (too high for a passive $400\text{ V}$ rectifier); $V_{dc,\text{SVPWM}} = 565.7\text{ V}$ (matches peak rectified bus).
> > **(b)** Six-step: $V_{LL,\text{rms}} = 461.3\text{ V}$, $V_{LL1,\text{rms}} = 440.5\text{ V}$, $\text{THD}_{v,LL} = 31.1\%$.
> > **(c)** At $45\text{ Hz}$: $V_{LL} = 300.0\text{ V}$, $N_s = 1350\text{ rpm}$, pump power drops to $42.2\%$ of rated ($57.8\%$ savings).

## 8. Self-checks

> [!question]- 1. Why does a linear regulator waste so much heat when stepping 48 V DC down to 5 V DC, and what limits the maximum switching frequency of the SMPS that replaces it?
> > [!success]- Answer
> > In a linear regulator, the series pass transistor conducts full load current $I_o$ while dropping $43\text{ V}$ in its active region, limiting efficiency to $V_o/V_s = 5/48 = 10.4\%$ and converting $89.6\%$ of input power to heat. An SMPS switches between low-loss ON and OFF states, but raising switching frequency $f_s$ increases hard-switching overlap losses linearly ($P_{\text{sw}} = \frac{1}{2} V_s I_o (t_r + t_f) f_s$) along with gate-drive and ferrite core losses, setting a thermal ceiling on $f_s$.

> [!question]- 2. An ideal CCM Boost converter steps $V_s = 24\text{ V}$ up to $V_o = 72\text{ V}$ at a load current of $I_o = 2.0\text{ A}$. Find the duty cycle $D$ and average inductor current $I_L$. Why must the inductor wire be sized for $I_L$ instead of $I_o$?
> > [!success]- Answer
> > From $V_o = V_s / (1-D)$, $1 - D = 24/72 = 1/3 \implies D = 0.6667$ ($66.7\%$). By power balance, $I_L = I_o / (1-D) = 2.0 / (1/3) = 6.00\text{ A}$. Because the inductor sits on the low-voltage input side, it carries three times the load current; sizing its wire or saturation rating for $2\text{ A}$ would overheat and saturate the core immediately.

> [!question]- 3. A Buck converter operating in CCM at full load is switched to a very light standby load while keeping $D$ constant. Does it move toward CCM or DCM, and which way does the open-loop output voltage move?
> > [!success]- Answer
> > It moves into **DCM** because $R$ increases above $R_{\text{crit}} = 2 L f_s / (1-D)$ and $I_o$ falls below $\Delta i_L / 2$. Once the diode blocks negative current, the open-loop output voltage **rises** above $D V_s$ toward $V_s$.

> [!question]- 4. A Forward converter has $N_1 : N_2 = 4 : 1$, a tertiary reset winding $N_3 = N_1$, and input $V_s = 300\text{ V}$. What is the maximum steady-state output voltage before the core fails to reset?
> > [!success]- Answer
> > With $N_3 = N_1$, flux reset requires $D < D_{\max} = \frac{1}{1 + N_3/N_1} = 0.50$. Thus $V_{o,\max} = V_s D_{\max} (N_2/N_1) = (300\text{ V})(0.50)(1/4) = 37.50\text{ V}$. Exceeding $D = 0.50$ causes net volt-seconds per cycle to become positive and drives the transformer core into saturation.

> [!question]- 5. Compare the fundamental RMS output voltage $V_{1,\text{rms}}$ of a half-bridge versus a full-bridge square-wave inverter supplied by the same $V_{dc} = 100\text{ V}$ bus.
> > [!success]- Answer
> > Half-bridge swings $\pm V_{dc}/2 = \pm 50\text{ V}$, giving $V_{1,\text{rms}} = \frac{\sqrt{2}}{\pi}(100\text{ V}) = 45.02\text{ V}$. Full-bridge swings $\pm V_{dc} = \pm 100\text{ V}$, giving $V_{1,\text{rms}} = \frac{2\sqrt{2}}{\pi}(100\text{ V}) = 90.03\text{ V}$ (exactly twice the voltage for the same DC bus).

> [!question]- 6. Why does every MOSFET or IGBT in an AC inverter bridge require an anti-parallel diode, and why must the gate driver insert dead time $t_d$ between upper and lower switches of the same leg?
> > [!success]- Answer
> > Inductive loads (motors, transformers) cause load current to lag voltage; the anti-parallel diodes provide a reverse path for inductive current back to the DC bus capacitor whenever the switches reverse polarity. Dead time ($t_d \approx 1\text{--}3\ \mu\text{s}$) guarantees the outgoing switch finishes turning off before its complementary switch turns on to prevent a DC-bus short circuit (**shoot-through**).

> [!question]- 7. Why does a standard three-phase VFD trip on "DC Bus Overvoltage" when trying to stop a heavy industrial blower too quickly, and how is that prevented?
> > [!success]- Answer
> > Rapid deceleration forces the induction motor to spin faster than the commanded synchronous speed, turning it into a generator that pumps rotational kinetic energy back through the anti-parallel diodes into the DC link capacitor. Because a passive diode front-end rectifier blocks reverse power flow to the grid, DC bus voltage climbs until the drive trips. Adding a **dynamic braking chopper resistor** (or using a regenerative Active Front End) dissipates or returns that energy safely.

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Non-Isolated DC-DC Converter Sizing (Buck, Boost, Buck-Boost)
- **Spot it:** Givens include $V_s$, $V_o$, $P_o$ (or $R$), $f_s$, and target ripple percentages ($\Delta i_L / I_L$, $\Delta v_o / V_o$).
- **3-Minute Steps:**
  1. Solve $D$ from volt-second balance: Buck $D = V_o/V_s$; Boost $D = 1 - V_s/V_o$; Buck-Boost $D = |V_o|/(V_s + |V_o|)$.
  2. Find $I_o = P_o/V_o$ and $R = V_o/I_o$. Compute average inductor current: Buck $I_L = I_o$; Boost or Buck-Boost $I_L = I_o/(1-D)$.
  3. Solve $L$ from $\Delta i_L$: Buck $L = V_o(1-D)/(\Delta i_L f_s)$; Boost/Buck-Boost $L = V_s D / (\Delta i_L f_s)$.
  4. Solve $C$ from $\Delta v_o / V_o$: Buck $C = (1-D)/(8 L f_s^2 (\Delta v_o/V_o))$; Boost/Buck-Boost $C = D/(R f_s (\Delta v_o/V_o))$.
- **Traps & conventions:** Never plug $I_o$ into $I_L$ for a Boost or Buck-Boost converter; always divide by $(1-D)$. Never use the Buck $8 L C f_s^2$ ripple formula for a Boost converter.
- **Sanity check:** Verify $I_{L,\min} = I_L - \Delta i_L/2 > 0$ (confirms CCM).

### Pattern 2: CCM/DCM Boundary and Critical Inductance
- **Spot it:** Asks for "minimum inductance for CCM," "critical load resistance," or "minimum load current before DCM."
- **3-Minute Steps:**
  1. Set $I_L = \Delta i_L / 2$.
  2. Apply the direct formula: Buck $L_{\min} = (1-D)R/(2f_s)$; Boost $L_{\min} = D(1-D)^2 R / (2f_s)$; Buck-Boost $L_{\min} = (1-D)^2 R / (2f_s)$.
  3. If asked for $R_{\text{crit}}$ given $L$, rearrange for $R$ and check $I_{o,\text{crit}} = V_o / R_{\text{crit}}$.
- **Traps & conventions:** Entering DCM occurs at light load ($R > R_{\text{crit}}$, small load current).
- **Sanity check:** Higher $f_s$ lowers $L_{\min}$ proportionally.

### Pattern 3: Isolated SMPS Turns Ratio and Switch Voltage Stress
- **Spot it:** Mentions "Flyback," "Forward," "Half-Bridge," "Full-Bridge," turns ratio $N_1:N_2$, or peak MOSFET voltage rating.
- **3-Minute Steps:**
  1. If mains AC is given ($230\text{ V}_{\text{rms}}$), convert to peak DC bus $V_{dc} = \sqrt{2}\,V_{\text{ac,rms}} \approx 325\text{ V}$ (or use $380\text{--}400\text{ V}$ if Active PFC is specified).
  2. Solve $D$ or $N_2/N_1$: Flyback $V_o = V_s \frac{D}{1-D}\frac{N_2}{N_1}$; Forward $V_o = V_s D \frac{N_2}{N_1}$ (check $D < 0.5$ if $N_3 = N_1$).
  3. Compute ideal switch stress: Flyback $V_{DS} = V_s + (N_1/N_2)V_o$; Forward ($N_3=N_1$) $V_{DS} = 2V_s$; Half/Full-Bridge $V_{DS} = V_s$.
- **Traps & conventions:** Do not invert $N_1/N_2$ when reflecting $V_o$ back to the primary in a Flyback ($V_{\text{reflected}} = (N_1/N_2)V_o$ is always larger than $V_o$ in a step-down supply).
- **Sanity check:** For a 230 V AC mains Flyback, $V_{DS,\text{ideal}}$ is typically $500\text{--}600\text{ V}$ before leakage spikes.

### Pattern 4: Single-Phase Inverter Harmonics and SPWM Modulation
- **Spot it:** Given $V_{dc}$ and asks for $V_{1,\text{rms}}$, $V_{n,\text{rms}}$, $\text{THD}_v$, dwell angle $\alpha$, or SPWM $m_a$ and harmonic sidebands.
- **3-Minute Steps:**
  1. Check bridge type: Full-bridge uses $V_{dc}$; Half-bridge uses $V_{dc}/2$.
  2. Square wave: $V_{o,\text{rms}} = V_{dc}$, $V_{1,\text{rms}} = 0.9003\,V_{dc}$, $\text{THD}_v = 48.34\%$. Quasi-square: multiply $V_{n,\text{rms}}$ by $\cos(n\alpha)$ and $V_{o,\text{rms}}$ by $\sqrt{(\pi - 2\alpha)/\pi}$.
  3. Linear SPWM ($m_a \le 1$): $m_a = \sqrt{2}\,V_{1,\text{rms}} / V_{dc}$. Bipolar lowest harmonics at $m_f, m_f \pm 2$; Unipolar at $2 m_f \pm 1$.
- **Traps & conventions:** Never confuse peak fundamental $V_{1,m} = m_a V_{dc}$ with RMS fundamental $V_{1,\text{rms}} = m_a V_{dc}/\sqrt{2}$.
- **Sanity check:** In linear SPWM, $V_{1,\text{rms}}$ cannot exceed $0.7071\,V_{dc}$ for a full-bridge.

### Pattern 5: Three-Phase VSI and VFD Constant $V/f$ Control
- **Spot it:** Three-phase inverter, VFD, 400 V / 460 V induction motor, speed in rpm, or pump/fan power savings.
- **3-Minute Steps:**
  1. Match the modulation mode to its $V_{dc}$ multiplier: linear SPWM $V_{LL1,\text{rms}} = 0.6124\,m_a V_{dc}$; SVPWM max linear $0.7071\,V_{dc}$; six-step $V_{LL1,\text{rms}} = 0.7797\,V_{dc}$ ($V_{LL,\text{rms}} = 0.8165\,V_{dc}$).
  2. For constant $V/f$ below base frequency: $V_{LL}(f) = V_{\text{rated}}(f / f_{\text{base}})$; synchronous speed $N_s = 120 f / P$.
  3. For centrifugal pump/fan power ratio: $P_2 / P_1 = (f_2 / f_1)^3$.
- **Traps & conventions:** Never use single-phase $0.7071 m_a V_{dc}$ for three-phase SPWM (which is $0.6124 m_a V_{dc}$). Above base frequency, voltage stays capped at $V_{\text{rated}}$.
- **Sanity check:** At $60\text{ Hz}$ for a 4-pole motor, $N_s = 1800\text{ rpm}$; at $45\text{ Hz}$, $N_s = 1350\text{ rpm}$ and $V_{LL}$ drops to $75\%$ of rated.

## Appendix A. Formula Sheet

### Power losses and balance laws

| Quantity | Formula | Symbols and SI Units |
|---|---|---|
| Linear regulator loss and efficiency | $P_{\text{loss,lin}} = (V_s - V_o)I_o$, $\quad \eta_{\text{lin}} = \dfrac{V_o}{V_s}$ | $V_s, V_o$ in $\text{V}$; $I_o$ in $\text{A}$; $P$ in $\text{W}$ |
| MOSFET conduction loss (CCM Buck) | $P_{\text{cond}} = I_o^2\,D\,R_{DS(\text{on})}$ | $D$ dimensionless; $R_{DS(\text{on})}$ in $\Omega$ |
| Hard-switching overlap loss | $P_{\text{sw}} = \dfrac{1}{2}\,V_s\,I_o\,(t_r + t_f)\,f_s$ | $t_r, t_f$ in $\text{s}$; $f_s$ in $\text{Hz}$ |
| Inductor volt-second balance | $\langle v_L \rangle = \dfrac{1}{T_s}\displaystyle\int_0^{T_s} v_L(t)\,dt = 0$ | $T_s = 1/f_s$ in $\text{s}$ |
| Capacitor charge balance | $\langle i_C \rangle = \dfrac{1}{T_s}\displaystyle\int_0^{T_s} i_C(t)\,dt = 0$ | $i_C$ in $\text{A}$ |

### Non-Isolated and Isolated DC-DC Converters

| Quantity | Formula | Symbols and SI Units |
|---|---|---|
| Buck (ideal CCM) | $V_o = D V_s$, $\quad \Delta i_L = \dfrac{V_o(1-D)}{L f_s}$, $\quad \dfrac{\Delta v_o}{V_o} = \dfrac{1-D}{8 L C f_s^2}$ | $L$ in $\text{H}$; $C$ in $\text{F}$ |
| Boost (ideal CCM) | $V_o = \dfrac{V_s}{1-D}$, $\quad I_L = \dfrac{I_o}{1-D}$, $\quad \dfrac{\Delta v_o}{V_o} = \dfrac{D}{R C f_s}$ | $R = V_o/I_o$ in $\Omega$ |
| Boost (with inductor resistance $r_L$) | $\dfrac{V_o}{V_s} = \dfrac{1}{1-D}\cdot\dfrac{1}{1 + r_L / [R(1-D)^2]}$ | $r_L$ in $\Omega$ |
| Buck-Boost (ideal CCM) | $V_o = -V_s\dfrac{D}{1-D}$, $\quad I_L = \dfrac{I_o}{1-D}$ | Negative output polarity |
| Buck CCM/DCM boundary and DCM gain | $L_{\min} = \dfrac{(1-D)R}{2f_s}$, $\quad M_{\text{DCM}} = \dfrac{2}{1 + \sqrt{1 + 4K/D^2}}$ | $K = \dfrac{2Lf_s}{R}$ |
| Boost CCM/DCM boundary | $L_{\min} = \dfrac{D(1-D)^2 R}{2f_s}$ | $L_{\min}$ in $\text{H}$ |
| Flyback (isolated Buck-Boost) | $V_o = V_s\left(\dfrac{D}{1-D}\right)\dfrac{N_2}{N_1}$, $\quad V_{DS,\text{ideal}} = V_s + \dfrac{N_1}{N_2}V_o$ | $N_1, N_2$ winding turns |
| Forward (isolated Buck) | $V_o = V_s D\dfrac{N_2}{N_1}$, $\quad D_{\max} = \dfrac{1}{1 + N_3/N_1}$ | $N_3$ reset winding turns |

### Single-phase and three-phase inverters

| Quantity | Formula | Symbols and SI Units |
|---|---|---|
| Full-bridge square wave | $V_{o,\text{rms}} = V_{dc}$, $\quad V_{n,\text{rms}} = \dfrac{2\sqrt{2}\,V_{dc}}{n\pi}$ ($n$ odd) | $V_{1,\text{rms}} = 0.9003\,V_{dc}$; $\text{THD}_v = 48.34\%$ |
| Full-bridge quasi-square wave (dwell $\alpha$) | $V_{o,\text{rms}} = V_{dc}\sqrt{\dfrac{\pi - 2\alpha}{\pi}}$, $\quad V_{n,\text{rms}} = \dfrac{2\sqrt{2}\,V_{dc}}{n\pi}\cos(n\alpha)$ | $\alpha = 30^\circ$ eliminates 3rd, 9th, ... |
| Total Harmonic Distortion | $\text{THD}_v = \dfrac{\sqrt{V_{o,\text{rms}}^2 - V_{1,\text{rms}}^2}}{V_{1,\text{rms}}}$ | Dimensionless or $\%$ |
| Single-phase full-bridge SPWM ($m_a \le 1$) | $V_{1,\text{rms}} = \dfrac{m_a V_{dc}}{\sqrt{2}} \approx 0.7071\,m_a V_{dc}$ | $m_a = V_{m,\text{ref}}/V_{m,\text{tri}}$, $m_f = f_c/f_1$ |
| Three-phase six-step VSI | $V_{LL,\text{rms}} = \sqrt{\dfrac{2}{3}}\,V_{dc} \approx 0.8165\,V_{dc}$, $\quad V_{LL1,\text{rms}} = \dfrac{\sqrt{6}}{\pi}V_{dc} \approx 0.7797\,V_{dc}$ | $\text{THD}_{v,LL} = 31.08\%$; $n = 6k\pm 1$ |
| Three-phase SPWM and SVPWM ($m_a \le 1$) | $V_{LL1,\text{rms}} = 0.6124\,m_a V_{dc}$ (SPWM); $\quad V_{LL1,\text{rms,max}} = 0.7071\,V_{dc}$ (SVPWM) | SVPWM gains $+15.47\%$ over SPWM |
| VFD synchronous speed and affinity law | $N_s = \dfrac{120 f_1}{P}$, $\quad \dfrac{P_2}{P_1} = \left(\dfrac{f_2}{f_1}\right)^3$ | $N_s$ in $\text{rpm}$; $P$ poles; $f_1$ in $\text{Hz}$ |

## Appendix B. Board Traps

1. **Assuming $I_L = I_o$ for all DC-DC converters.** That holds only for a Buck converter. In Boost and Buck-Boost stages, $I_L = I_o/(1-D)$, which is much larger than $I_o$ at high duty cycles.
2. **Using the Buck voltage ripple equation for a Boost or Buck-Boost converter.** A Buck's output current is continuous (triangular capacitor current, $\Delta v_o/V_o = (1-D)/(8LCf_s^2)$). In Boost and Buck-Boost converters, the capacitor supplies the entire load alone during $D T_s$, so $\Delta v_o/V_o = D/(RCf_s)$.
3. **Treating ideal Boost gain $1/(1-D)$ as achievable near $D = 0.95$.** Winding resistance $r_L$ reduces the gain via $1 + r_L / [R(1-D)^2]$ so efficiency and output voltage fall toward zero as $D \to 1$.
4. **Reversing the CCM/DCM load condition.** Converters enter DCM at **light load** (large $R$, small $I_o$).
5. **Forgetting that a Forward converter needs a core-reset limit.** Unlike a Flyback, a single-switch Forward converter with $N_3 = N_1$ saturates its transformer core if $D \ge 0.50$.
6. **Under-rating a Flyback MOSFET for $V_{dc}$ alone.** When the switch turns off, the reflected output voltage $(N_1/N_2)V_o$ plus leakage spikes add directly onto $V_{dc}$, typically demanding a $650\text{--}800\text{ V}$ MOSFET on $230\text{ V}$ AC mains.
7. **Confusing full-bridge and half-bridge inverter amplitudes.** A half-bridge swings $\pm V_{dc}/2$, so its $V_{o,\text{rms}}$ and $V_{1,\text{rms}}$ are always half of a full-bridge's for the same $V_{dc}$.
8. **Equating square-wave total RMS ($V_{dc}$) with fundamental RMS ($0.9003\,V_{dc}$).** Total RMS includes all harmonics; motor torque and AC fundamental power depend on $V_{1,\text{rms}}$.
9. **Using the wrong $V_{dc}$ multiplier for three-phase linear SPWM.** Single-phase full-bridge SPWM gives $V_{1,\text{rms}} = 0.7071\,m_a V_{dc}$, whereas three-phase line-to-line SPWM gives $V_{LL1,\text{rms}} = 0.6124\,m_a V_{dc}$ (SVPWM is needed to reach $0.7071\,V_{dc}$).
10. **Expecting triplen harmonics (3rd, 9th) in a balanced three-phase VSI line-to-line voltage.** Triplen harmonics are co-phasal across legs A, B, and C, so they cancel automatically in $v_{ab}, v_{bc}, v_{ca}$ so only $n = 6k \pm 1$ ($5, 7, 11, 13, \dots$) remain.
11. **Confusing bipolar and unipolar SPWM harmonic frequencies.** Bipolar switching puts its lowest harmonic sidebands around $m_f$ ($m_f \pm 2$); unipolar switching cancels $m_f$ and pushes the lowest sidebands to $2 m_f \pm 1$.
12. **Lowering VFD frequency without lowering stator voltage.** Running a $400\text{ V}$, $60\text{ Hz}$ motor at $30\text{ Hz}$ and $400\text{ V}$ doubles air-gap flux, saturating the iron core and tripping overcurrent protection; constant $V/f$ requires $200\text{ V}$ at $30\text{ Hz}$.

## Appendix C. Source Index and Figure Specifications

### Authoritative Engineering References

| Reference | Chapters / Pages Used | Pack Sections |
|---|---|---|
| Daniel W. Hart, *Power Electronics* (McGraw-Hill, 2011) | Ch. 1 (pp. 1-12); Ch. 2 (p. 45); Ch. 6 (pp. 196-246); Ch. 7 (pp. 265-302); Ch. 8 (pp. 331-382) | Sections 1 through 7, Worked Examples 1-7 |
| Robert W. Erickson & Dragan Maksimovic, *Fundamentals of Power Electronics* (Springer, 3rd ed., 2020) | Ch. 2 (steady-state balance laws); Ch. 3 (inductor resistance losses); Ch. 4 (switch losses); Ch. 5 (DCM analysis) | Sections 1, 2, 3, Worked Examples 1-3 |
| Ned Mohan, Tore M. Undeland & William P. Robbins, *Power Electronics: Converters, Applications, and Design* (Wiley, 3rd ed., 2003) | Ch. 2 (power switches); Ch. 7 (DC-DC converters); Ch. 8 (DC-AC inverters); Ch. 10 (isolated SMPS and control) | Sections 1, 3, 4, 5, 6, 7 |
| [[Operational Amplifiers, Thyristors (SCR and TRIAC), and Digital Logic Gates]] | Prerequisite reading pack (op-amp error amps, comparators, SCR/TRIAC phase control) | Sections 1, 3 |

### Figure Specifications (`Images/`)

| Figure | File (`.webp`) | Section | Content and Data Basis |
|---|---|---|---|
| Figure 1 | `be-smps-01-linear-vs-switching-and-losses.webp` | Section 1 | (a) Linear regulator vs. Buck SMPS efficiency across $V_o/V_s$ with Worked Ex. 1 point; (b) hard-switching $v_{DS}(t)$, $i_D(t)$, and overlap power pulses |
| Figure 2 | `be-smps-02-buck-boost-waveforms-and-gain.webp` | Section 2 | (a) Ideal CCM $M(D)$ for Buck, Boost, Buck-Boost plus non-ideal Boost ($r_L/R = 0.025$); (b) Buck CCM $v_L(t)$ volt-second balance and $i_L(t)$ ripple |
| Figure 3 | `be-smps-03-ccm-dcm-and-pwm-loop.webp` | Section 3 | (a) Inductor current waveforms in CCM, BCM, and DCM showing $D_3 T_s$; (b) closed-loop PWM comparator ($v_c$ vs. sawtooth $v_{\text{ramp}}$) |
| Figure 4 | `be-smps-04-isolated-smps-comparison.webp` | Section 4 | (a) Flyback vs. Forward core energy transfer and equations; (b) log-scale power selection ranges for isolated SMPS topologies |
| Figure 5 | `be-smps-05-single-phase-inverter-harmonics.webp` | Section 5 | (a) Full-bridge square-wave vs. quasi-square-wave ($\alpha = 30^\circ$) output; (b) normalized odd-harmonic spectrum showing 3rd/9th elimination |
| Figure 6 | `be-smps-06-spwm-bipolar-unipolar.webp` | Section 6 | (a) SPWM references ($\pm v_{\text{ref}}$, $m_a=0.8$) vs. triangular carrier ($m_f=15$); (b) bipolar SPWM output; (c) unipolar SPWM output |
| Figure 7 | `be-smps-07-three-phase-vsi-and-vf-curve.webp` | Section 7 | (a) Three-phase six-step line-to-line voltage $v_{ab}$ vs. fundamental; (b) VFD constant-$V/f$ voltage and torque capability profile across $60\text{ Hz}$ |
