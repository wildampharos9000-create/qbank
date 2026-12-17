---
type: reading-pack
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Basic Electronics
topic: "Semiconductor Diodes, Rectifiers, Power Supplies, and Transistors (BJT and FET)"
subtopic: "Semiconductor Diodes, Rectifiers, DC Power Supplies, BJT, and FET"
concepts:
  - intrinsic and extrinsic semiconductors
  - p-n junction barrier potential and depletion region
  - diode piecewise-linear and dynamic resistance models
  - diode clippers and clampers
  - zener, LED, photodiode, Schottky, varactor, and tunnel diodes
  - half-wave, center-tap, bridge, and three-phase rectifiers
  - capacitor, LC, and pi power-supply filters
  - zener shunt, transistor series, and IC voltage regulators
  - BJT alpha, beta, leakage currents, and switching saturation
  - BJT DC load line, stability factor, and CE small-signal amplification
  - JFET Shockley transfer curve, self-bias, and E-MOSFET saturation
sources:
  - "B.L. Theraja & A.K. Theraja, A Textbook of Electrical Technology, Vol. IV (S. Chand, 23rd ed.), Ch. 51–59, 63"
  - "John Bird, Electrical and Electronic Principles and Technology (Newnes, 2nd ed., 2003), Ch. 11–12"
  - "Electrical fundamentals & circuits (prerequisite reading pack)"
status: unread
board-subject: MESL
tags:
  - reading-pack
  - basic-electronics
  - mesl
  - diodes
  - rectifiers
  - power-supplies
  - bjt
  - fet
semester: 3rd Year - 1st Semester
needs:
  - "[[Electrical fundamentals & circuits]]"
---

# Semiconductor Diodes, Rectifiers, Power Supplies, and Transistors (BJT and FET)

> [!abstract] Overview
> Industrial equipment runs on alternating current from the utility grid, yet almost every control board, sensor interface, and variable-frequency drive relies on regulated direct current and solid-state switching. This pack traces how doped silicon builds the p-n junction diode, how diodes rectify and shape AC waveforms into filtered and regulated DC power supplies, and how three-terminal bipolar (BJT) and field-effect (JFET and MOSFET) transistors switch loads and amplify small signals.

**Sources.** B.L. Theraja & A.K. Theraja, *A Textbook of Electrical Technology, Vol. IV: Electronic Devices and Circuits* (S. Chand, 23rd ed.), Chapters 51–59 and 63; John Bird, *Electrical and Electronic Principles and Technology* (Newnes, 2nd ed., 2003), Chapters 11–12.

**How to read this pack.** Read Sections 1 through 4 as a continuous chain from a single p-n junction to a complete regulated DC power supply. Sections 5 and 6 cover current-controlled bipolar transistors from physical regions through biasing and small-signal gain, and Section 7 covers voltage-controlled field-effect transistors alongside a direct BJT comparison. Work through the folded self-checks in Section 8 before reviewing the under-three-minute solving guide and the appendices.

**Assumed background.** This pack builds directly on KVL, KCL, Ohm's law, Thevenin equivalents, peak-to-rms sine wave relations ($V_m = \sqrt{2}\,V_{\text{rms}}$ at $60\text{ Hz}$), and RC time constants ($\tau = RC$) established in [[Electrical fundamentals & circuits]], as well as basic atomic bonding from [[Matter, Atomic Structure, Periodicity, and Chemical Bonding]]. For industrial transducers, signal conditioning, and broader instrumentation hardware, pair this pack with [[Electronics & instrumentation devices]]. Downstream control electronics continue in [[Operational Amplifiers, Thyristors (SCR and TRIAC), and Digital Logic Gates]].

## 1. Semiconductor physics, P-N junction diodes, and circuit models

Conductors such as copper have roughly one free conduction electron per atom, so current flows easily in either direction under a small electric field. Insulators such as glass bind their valence electrons tightly across a wide energy band gap ($E_g > 5\text{ eV}$). Almost no free carriers exist at room temperature. Pure (intrinsic) silicon and germanium sit between those extremes: silicon has four valence electrons arranged in a tetrahedral covalent crystal with a band gap of $E_g \approx 1.1\text{ eV}$ (germanium has $E_g \approx 0.72\text{ eV}$). At $300\text{ K}$, thermal agitation breaks a tiny fraction of covalent bonds, creating equal numbers of free electrons and positively charged vacancies called holes ($n_i = p_i$). Because raising temperature breaks more covalent bonds exponentially, intrinsic semiconductors have a negative temperature coefficient of resistance (their resistance drops as they heat up, the opposite of copper wire).

> [!tip] Quick fact
> Adding just one dopant atom per $10^6$ to $10^8$ silicon atoms raises conductivity by several orders of magnitude and lets the designer choose whether electrons or holes carry the bulk of the current.

To turn silicon into a useful circuit element, manufacturers introduce controlled trace impurities (doping) to create extrinsic semiconductors. Adding pentavalent donor atoms (group V: phosphorus, arsenic, or antimony) supplies a fifth weakly bound electron that detaches easily at room temperature, producing **n-type** silicon where electrons are majority carriers and thermally generated holes are minority carriers. Adding trivalent acceptor atoms (group III: boron, aluminum, gallium, or indium) leaves a covalent bond incomplete, creating mobile holes and producing **p-type** silicon where holes are majority carriers and electrons are minority carriers. Both n-type and p-type crystals remain electrically neutral overall because every free donor electron balances a fixed positive donor ion ($+$), and every acceptor hole balances a fixed negative acceptor ion ($-$).

When a single silicon crystal is doped p-type on one side and n-type on the other, a **p-n junction** forms. Immediately across the boundary, electrons diffuse from the n-side into the p-side and holes diffuse from the p-side into the n-side and recombine near the interface. That recombination uncovers immobile positive donor ions on the n-side and immobile negative acceptor ions on the p-side, creating a carrier-free **depletion region** and an internal electric field that opposes further diffusion. Equilibrium settles once the internal **barrier potential** (knee voltage $V_B$ or $V_\gamma$) reaches approximately $0.7\text{ V}$ for silicon and $0.3\text{ V}$ for germanium at $25\,^\circ\text{C}$.

Applying an external voltage changes the depletion width and gives the p-n junction its one-way valve behavior:

- **Forward bias** (anode p-side positive relative to cathode n-side): the external field opposes the built-in barrier, narrows the depletion region, and allows majority carriers to cross once $V_D$ exceeds $V_B$. Forward current then climbs exponentially.
- **Reverse bias** (cathode n-side positive relative to anode p-side): the external field reinforces the barrier, widens the depletion region, and blocks majority carriers. Only a tiny reverse saturation current $I_S$ (nanoamperes in silicon, microamperes in germanium) flows due to thermally generated minority carriers, until reverse voltage reaches the **breakdown voltage** $V_{BR}$.

> [!info] Shockley diode equation and dynamic resistance
> The terminal $V$-$I$ relationship of a p-n junction diode is:
> $$I_D = I_S \left(e^{V_D / (\eta V_T)} - 1\right)$$
> where $V_T = kT/q \approx 25\text{ mV}$ at $290\text{ K}$ ($25.85\text{ mV}$ at $300\text{ K}$, commonly taken as $25\text{ mV}$ or $26\text{ mV}$ in textbook calculations) is the thermal voltage and $\eta$ is the emission coefficient ($1$ for Ge, $1$ to $2$ for Si depending on current level).
>
> Under forward bias ($V_D \gg \eta V_T$), differentiating $I_D$ gives the small-signal **junction dynamic (AC) resistance**:
> $$r_j = \frac{dV_D}{dI_D} = \frac{\eta V_T}{I_D}$$
> Including the ohmic bulk resistance $r_B$ of the semiconductor body and contacts, the total AC resistance is $r_{\text{ac}} = r_j + r_B$. By contrast, the **static (DC) resistance** at any single operating point is simply $R_D = V_D / I_D$.

Board-exam circuit analysis rarely requires solving the exponential Shockley equation directly. Engineers pick one of three progressively refined piecewise-linear models depending on how close the source voltage is to $0.7\text{ V}$:

1. **Ideal diode model** ($V_B = 0\text{ V}$, $r_B = 0\,\Omega$): closed switch in forward bias, open switch in reverse bias. Useful when supply voltages exceed roughly $20\text{ V}$ and only quick estimates are needed.
2. **Constant-voltage-drop (second) model** ($V_B = 0.7\text{ V}$ for Si or $0.3\text{ V}$ for Ge, $r_B = 0\,\Omega$): closed switch in series with a fixed $0.7\text{ V}$ battery. This is the default choice for most DC and rectifier problems.
3. **Piecewise-linear (third) model** ($V_B$ in series with bulk resistance $r_B$): forward voltage obeys $V_D = V_B + I_D r_B$. Use this whenever forward resistance $r_f$ or $r_B$ is specified.

Temperature affects both forward and reverse diode behavior in predictable ways. For a silicon diode at constant forward current, the barrier potential drops by about $2\text{ mV}/^\circ\text{C}$ as temperature rises. Meanwhile, the reverse saturation current $I_S$ approximately doubles for every $10\,^\circ\text{C}$ rise in temperature, a sensitivity that explains why silicon replaced germanium in almost all power and industrial electronics.

![[be-sd-01-pn-junction-vi-and-models.webp|480]]
*Figure 1. Silicon vs. germanium $V$-$I$ curves showing knee voltages and reverse breakdown (left), and the three piecewise-linear diode circuit models compared against the exponential curve (right).*

> [!example] Worked Example 1: Static, Bulk, and Dynamic Resistance of Si and Ge Diodes
> *(Adapted from Theraja Vol. IV, Ch. 52, Examples 52.3 and 52.4, p. 2065)*
>
> **(a)** A silicon diode has a barrier potential $V_B = 0.7\text{ V}$. Under forward bias, it carries $I_F = 100\text{ mA}$ at $V_F = 1.2\text{ V}$. Under reverse bias, it carries $I_R = 1\ \mu\text{A}$ at $V_R = 10\text{ V}$. Find its bulk resistance $r_B$, its reverse DC resistance $R_R$, and its total AC dynamic resistance $r_{\text{ac}}$ at $I_D = 2.5\text{ mA}$ and at $I_D = 25\text{ mA}$ (taking $V_T = 25\text{ mV}$ and $\eta = 1$).[^eta-convention]
>
> **(b)** A germanium diode operates at $T = 290\text{ K}$ ($V_T \approx 25\text{ mV}$, $\eta = 1$). Find its junction dynamic resistance $r_j$ at forward currents of $10\ \mu\text{A}$ and $5\text{ mA}$.
>
> **Solution:**
>
> **(a)** From the piecewise-linear forward drop $V_F = V_B + I_F r_B$:
> $$r_B = \frac{V_F - V_B}{I_F} = \frac{1.2\text{ V} - 0.7\text{ V}}{0.100\text{ A}} = 5.00\,\Omega$$
> Reverse DC resistance is the ratio of reverse voltage to reverse current:
> $$R_R = \frac{V_R}{I_R} = \frac{10\text{ V}}{1 \times 10^{-6}\text{ A}} = 10.00\text{ M}\Omega$$
> At $I_D = 2.5\text{ mA}$:
> $$r_j = \frac{V_T}{I_D} = \frac{25\text{ mV}}{2.5\text{ mA}} = 10.00\,\Omega, \qquad r_{\text{ac}} = r_j + r_B = 10.00\,\Omega + 5.00\,\Omega = 15.00\,\Omega$$
> At $I_D = 25\text{ mA}$:
> $$r_j = \frac{25\text{ mV}}{25\text{ mA}} = 1.00\,\Omega, \qquad r_{\text{ac}} = 1.00\,\Omega + 5.00\,\Omega = 6.00\,\Omega$$
>
> **(b)** Using $V_T = kT/q = (1.380649 \times 10^{-23}\text{ J/K})(290\text{ K}) / (1.602176634 \times 10^{-19}\text{ C}) = 24.99\text{ mV} \approx 25\text{ mV}$:
> $$r_j(10\ \mu\text{A}) = \frac{25\text{ mV}}{0.010\text{ mA}} = 2500\,\Omega = 2.50\text{ k}\Omega$$
> $$r_j(5\text{ mA}) = \frac{25\text{ mV}}{5\text{ mA}} = 5.00\,\Omega$$
>
> > [!success] Answer
> > **(a)** $r_B = 5.00\,\Omega$, $R_R = 10.00\text{ M}\Omega$; at $2.5\text{ mA}$, $r_{\text{ac}} = 15.00\,\Omega$; at $25\text{ mA}$, $r_{\text{ac}} = 6.00\,\Omega$.
> > **(b)** $r_j = 2.50\text{ k}\Omega$ at $10\ \mu\text{A}$ and $r_j = 5.00\,\Omega$ at $5\text{ mA}$.

## 2. Diode wave-shaping circuits and special-purpose diodes

Before using diodes in high-power rectifiers, engineers use the same one-way conduction property in signal circuits to limit voltage peaks, shift DC levels, or protect sensitive inputs against overvoltage spikes. Two circuit families dominate board-exam signal questions: **clippers (limiters)** and **clampers (DC restorers)**.

A **clipper** contains a diode, a series resistor $R$, and optionally a DC reference battery $V_{\text{ref}}$, with no capacitor. It slices off the portion of an input waveform that exceeds a chosen threshold while passing the remaining portion unaltered. In a **shunt (parallel) positive clipper** biased with $V_{\text{ref}}$ in series with the diode (anode toward the output node), the diode stays open whenever $v_{\text{in}} < V_{\text{ref}} + V_B$, so $v_{\text{out}} = v_{\text{in}}$. As soon as $v_{\text{in}}$ rises above $V_{\text{ref}} + V_B$, the diode turns on and pins the output at $v_{\text{out}} = V_{\text{ref}} + V_B$ and drops the excess input voltage across the series resistor $R$.

A **clamper** adds a series capacitor $C$ in front of the shunt diode and load resistor $R_L$, with the time constant chosen large enough that $R_L C \gg T$ (at least $5T$ to $10T$, where $T$ is the signal period). Rather than slicing off part of the waveform, the clamper preserves the full peak-to-peak swing and shifts the entire waveform vertically by a fixed DC voltage stored on the capacitor. To analyze any clamper quickly, start on the half-cycle that **forward-biases** the diode: the capacitor charges rapidly through the low-resistance diode to $V_C = V_m - V_B$ (for an unbiased clamper). On the opposite half-cycle, the diode opens and the capacitor acts like a fixed battery in series with the input, so $v_{\text{out}} = v_{\text{in}} \pm V_C$.

> [!tip] Quick fact
> Spot the difference at a glance: a clipper has only diodes and resistors (changes the peak-to-peak amplitude), whereas a clamper always includes a series capacitor (preserves the peak-to-peak amplitude and shifts the DC baseline).

Beyond standard p-n rectifier diodes, several **special-purpose diodes** modify doping profiles, junction materials, or packaging to exploit specific physical effects (Theraja Ch. 53–54; Bird Ch. 11):

| Diode type | Normal bias | Defining physical mechanism | Primary engineering role |
| :--- | :--- | :--- | :--- |
| **Zener diode** | Reverse breakdown | Heavy doping produces a sharp, nondestructive breakdown at $V_Z$ ($< 5\text{ V}$ Zener tunneling; $> 6\text{ V}$ avalanche) | Shunt voltage regulation, overvoltage clamping, reference voltages |
| **Light-Emitting Diode (LED)** | Forward ($1.8\text{–}3.6\text{ V}$) | Direct-bandgap semiconductors (GaAs, GaP, GaN) release recombination energy as photons instead of heat | Panel indicators, opto-isolator emitters, industrial lighting |
| **Photodiode** | Reverse (or zero) | Incident photons generate electron-hole pairs inside the depletion region, creating photocurrent proportional to irradiance | Optical tachometers, flame detectors, fiber-optic receivers |
| **Schottky (hot-carrier) diode** | Forward ($0.2\text{–}0.4\text{ V}$) | Metal-to-n-type semiconductor junction conducts via majority electrons only (no minority-carrier storage delay) | High-frequency switching power supplies, low-loss polarity protection |
| **Varactor (varicap) diode** | Reverse | Depletion region is a voltage-controlled dielectric; higher $V_R$ widens the gap and lowers junction capacitance $C_j$ | Electronic RF tuning, phase-locked loops, FM modulators |
| **Tunnel (Esaki) diode** | Forward (low $V$) | Ultra-heavy doping lets electrons quantum-tunnel through a thin barrier, producing a negative-resistance region | High-frequency microwave oscillators and fast switching |

A practical trap with LEDs is forgetting the current-limiting resistor. Because an LED drops a nearly constant forward voltage $V_{\text{LED}}$ ($1.8\text{–}2.2\text{ V}$ for red/amber, $3.0\text{–}3.6\text{ V}$ for blue/white), connecting it directly across a $5\text{ V}$ or $12\text{ V}$ supply destroys the junction immediately. Size the series resistor by $R = (V_S - V_{\text{LED}}) / I_{\text{LED}}$, typically targeting $10\text{–}20\text{ mA}$ for indicator LEDs.

![[be-sd-02-clippers-clampers-waveforms.webp|480]]
*Figure 2. Input and output waveforms for the biased positive shunt clipper ($V_{\text{ref}} = 5\text{ V}$, peak clipped at $+5.7\text{ V}$, left) and the unbiased positive clamper ($V_C = 9.3\text{ V}$, $\pm 10\text{ V}$ shifted to $[-0.7, +19.3]\text{ V}$, right).*

> [!example] Worked Example 2: Piecewise-Linear DC Loop, Biased Clipper, and Positive Clamper
> *(Basis: Theraja Vol. IV, Ch. 52, pp. 2070–2084)*
>
> **(a) DC diode loop.** A $12\text{ V}$ DC source feeds a $470\,\Omega$ resistor in series with a silicon diode ($V_B = 0.7\text{ V}$, $r_B = 10\,\Omega$). Find the diode current $I_D$, terminal voltage $V_D$, and power dissipated in the diode $P_D$.
>
> **(b) Biased shunt clipper.** A sinusoidal signal $v_{\text{in}}(t) = 15\sin(\omega t)\text{ V}$ drives a series resistor into a shunt silicon diode ($V_B = 0.7\text{ V}$) whose cathode connects to a $+5\text{ V}$ DC reference supply (anode at $v_{\text{out}}$). Find the maximum and minimum values of $v_{\text{out}}$.
>
> **(c) Positive clamper.** A $\pm 10\text{ V}$ peak AC wave feeds a positive clamper (series capacitor $C$ followed by a shunt silicon diode with cathode at $v_{\text{out}}$ and anode grounded, with $R_L C \gg T$). Find the steady-state capacitor voltage $V_C$ and the output swing.
>
> **Solution:**
>
> **(a)** Applying KVL around the single loop using the piecewise-linear model $V_D = V_B + I_D r_B$:
> $$I_D = \frac{V_S - V_B}{R + r_B} = \frac{12\text{ V} - 0.7\text{ V}}{470\,\Omega + 10\,\Omega} = \frac{11.3\text{ V}}{480\,\Omega} = 0.02354\text{ A} = 23.54\text{ mA}$$
> $$V_D = V_B + I_D r_B = 0.7\text{ V} + (0.02354\text{ A})(10\,\Omega) = 0.935\text{ V}$$
> $$P_D = V_D I_D = (0.9354\text{ V})(0.02354\text{ A}) = 0.02202\text{ W} = 22.02\text{ mW}$$
>
> **(b)** The diode conducts when $v_{\text{in}} > V_{\text{ref}} + V_B = 5\text{ V} + 0.7\text{ V} = 5.7\text{ V}$. That clamps the positive peak at $v_{\text{out,max}} = +5.7\text{ V}$. During the negative half-cycle, the diode is reverse-biased (open circuit), so the entire negative peak passes to the output: $v_{\text{out,min}} = -15.0\text{ V}$.
>
> **(c)** Start on the negative half-cycle ($v_{\text{in}} = -10\text{ V}$), which forward-biases the diode (ground is higher than $-10\text{ V}$). KVL around the charging loop gives:
> $$V_C = V_m - V_B = 10\text{ V} - 0.7\text{ V} = 9.3\text{ V}$$
> with the right plate of $C$ positive. During the negative peak, the conducting diode holds $v_{\text{out,min}} = -0.7\text{ V}$. During the positive peak ($v_{\text{in}} = +10\text{ V}$), the diode is reverse-biased and the capacitor voltage adds in series with the input:
> $$v_{\text{out,max}} = +10\text{ V} + 9.3\text{ V} = +19.3\text{ V}$$
> The peak-to-peak swing remains $19.3 - (-0.7) = 20.0\text{ V}$, equal to the input.
>
> > [!success] Answer
> > **(a)** $I_D = 23.54\text{ mA}$, $V_D = 0.935\text{ V}$, $P_D = 22.02\text{ mW}$.
> > **(b)** $v_{\text{out,max}} = +5.7\text{ V}$, $v_{\text{out,min}} = -15.0\text{ V}$.
> > **(c)** $V_C = 9.3\text{ V}$; $v_{\text{out}}$ swings from $-0.7\text{ V}$ to $+19.3\text{ V}$.

## 3. Unfiltered rectifier circuits

Every linear DC power supply starts with a step-down transformer (providing voltage scaling and galvanic isolation from the $60\text{ Hz}$ mains) followed by a **rectifier** that converts bidirectional AC into pulsating unidirectional DC. Three single-phase topologies and one three-phase industrial topology appear repeatedly on board exams:

1. **Half-wave (HW) rectifier**: one diode in series with the load $R_L$. It conducts only during the positive half-cycle, wasting the negative half-cycle and producing a large ripple at fundamental frequency $f_r = f_{\text{in}}$.
2. **Full-wave (FW) center-tap rectifier**: two diodes connected to the opposite ends of a center-tapped secondary winding ($V_{\text{rms}}\text{-}0\text{-}V_{\text{rms}}$). One diode conducts on each half-cycle, sending current through $R_L$ in the same direction both times and doubling the ripple frequency to $f_r = 2f_{\text{in}}$. Because the non-conducting diode sees the full end-to-end secondary peak voltage across itself, its **Peak Inverse Voltage (PIV)** is $2V_{sm}$ (twice the half-winding peak).
3. **Full-wave (FW) bridge rectifier**: four diodes arranged in a diamond across an untapped secondary winding. Two diodes conduct in series on each half-cycle, so the forward drop is $2V_B$ ($\approx 1.4\text{ V}$ for silicon) instead of $V_B$. In return, the bridge eliminates the bulky center-tapped transformer, improves transformer utilization, and cuts the diode PIV rating in half to $V_{sm}$.
4. **Three-phase full-wave (six-pulse) bridge rectifier**: six diodes fed by a three-phase supply, standard in industrial DC busbars and variable-frequency drives (VFDs). Two diodes conduct at every instant, producing six smooth overlapping pulses per mains cycle ($f_r = 6f_{\text{in}} = 360\text{ Hz}$ on a $60\text{ Hz}$ grid), a high average output $V_{\text{dc}} = \frac{3\sqrt{2}}{\pi} V_{LL,\text{rms}} \approx 1.35\,V_{LL,\text{rms}}$, and a tiny unfiltered ripple factor of just $4.2\%$.

> [!info] Rectifier performance metrics (unfiltered resistive load)
> For any rectifier waveform with average (DC) load current $I_{\text{dc}}$ and root-mean-square load current $I_{\text{rms}}$:
> - **Ripple factor** $\gamma$ measures the AC content relative to the DC average:
> $$\gamma = \frac{I_{r(\text{rms})}}{I_{\text{dc}}} = \sqrt{\left(\frac{I_{\text{rms}}}{I_{\text{dc}}}\right)^2 - 1}$$
> - **Rectification efficiency** $\eta$ is the ratio of DC power delivered to $R_L$ to total AC power supplied by the transformer secondary:
> $$\eta = \frac{P_{\text{dc}}}{P_{\text{ac}}} = \frac{I_{\text{dc}}^2 R_L}{I_{\text{rms}}^2 (R_L + R_{\text{on}})}$$
> where $R_{\text{on}} = r_d$ (one diode + winding resistance) for HW and center-tap, or $2r_d$ for a bridge.

The table below collects the exact unfiltered formulas for resistive loads (ideal diodes with $r_d = 0$, peak secondary voltage $V_{sm} = \sqrt{2}\,V_{s,\text{rms}}$ per active winding, and $I_m = V_{sm}/(R_L + R_{\text{on}})$ when diode resistance is retained):

| Metric | Half-Wave (1 diode) | FW Center-Tap (2 diodes) | FW Bridge (4 diodes) | 3-Phase 6-Pulse Bridge |
| :--- | :--- | :--- | :--- | :--- |
| Average current $I_{\text{dc}}$ | $I_m / \pi \approx 0.318\,I_m$ | $2I_m / \pi \approx 0.637\,I_m$ | $2I_m / \pi \approx 0.637\,I_m$ | $0.955\,I_{m,LL}$ |
| RMS current $I_{\text{rms}}$ | $I_m / 2 = 0.500\,I_m$ | $I_m / \sqrt{2} \approx 0.707\,I_m$ | $I_m / \sqrt{2} \approx 0.707\,I_m$ | $0.956\,I_{m,LL}$ |
| Ideal DC voltage $V_{\text{dc}}$ | $V_{sm} / \pi \approx 0.318\,V_{sm}$ | $2V_{sm} / \pi \approx 0.637\,V_{sm}$ | $2V_{sm} / \pi \approx 0.637\,V_{sm}$ | $\frac{3}{\pi}V_{m,LL} \approx 1.35\,V_{LL,\text{rms}}$ |
| Ripple factor $\gamma$ | $1.211$ ($121.1\%$) | $0.483$ ($48.3\%$) | $0.483$ ($48.3\%$) | $0.042$ ($4.2\%$) |
| Max efficiency $\eta_{\max}$ | $40.53\%$ | $81.06\%$ | $81.06\%$ | $99.8\%$ |
| Ripple frequency $f_r$ | $f_{\text{in}}$ | $2f_{\text{in}}$ | $2f_{\text{in}}$ | $6f_{\text{in}}$ |
| Diode PIV (resistive load) | $V_{sm}$ | $2V_{sm}$ | $V_{sm}$ | $V_{m,LL} = \sqrt{2}\,V_{LL,\text{rms}}$ |
| Practical $V_m$ drop | $V_{sm} - V_B$ | $V_{sm} - V_B$ | $V_{sm} - 2V_B$ | $V_{m,LL} - 2V_B$ |

> [!tip] Quick fact
> When a shunt filter capacitor is added to a **half-wave** rectifier, the capacitor holds the cathode near $+V_{sm}$ while the transformer swings to $-V_{sm}$ on the negative peak. That doubles the half-wave diode PIV from $V_{sm}$ to $2V_{sm}$. Bridge PIV stays at $V_{sm}$ even with a capacitor filter.

![[be-sd-03-rectifier-waveforms-comparison.webp|480]]
*Figure 3. Side-by-side comparison of half-wave, single-phase full-wave, and three-phase six-pulse unfiltered rectifier load waveforms with their DC averages, ripple factors, and ripple frequencies.*

> [!example] Worked Example 3: Full-Wave Center-Tap Rectifier Complete Performance
> *(Adapted from Theraja Vol. IV, Ch. 55, Example 55.4, p. 2139)*
>
> A single-phase full-wave center-tap rectifier uses two diodes, each with a forward dynamic resistance $r_d = 25\,\Omega$. The transformer secondary is rated $300\text{-}0\text{-}300\text{ V}$ (rms) and supplies a purely resistive load $R_L = 1\text{ k}\Omega$. Neglecting the $0.7\text{ V}$ knee drop (small relative to $424\text{ V}$), calculate: (a) peak load current $I_{LM}$, (b) DC load current $I_{\text{dc}}$ and DC load voltage $V_{\text{dc}}$, (c) rms load current $I_{\text{rms}}$ and rms ripple voltage $V_{r(\text{rms})}$, (d) rectification efficiency $\eta$, and (e) required diode PIV.
>
> **Solution:**
>
> **(a)** Each half-winding has rms voltage $V_s = 300\text{ V}$, so its peak voltage is:
> $$V_{sm} = \sqrt{2}\,V_s = \sqrt{2}(300\text{ V}) = 424.26\text{ V}$$
> One diode conducts per half-cycle in series with $R_L$:
> $$I_{LM} = \frac{V_{sm}}{R_L + r_d} = \frac{424.26\text{ V}}{1000\,\Omega + 25\,\Omega} = 0.4139\text{ A} = 413.9\text{ mA}$$
>
> **(b)** Average DC current and voltage across $R_L$:
> $$I_{\text{dc}} = \frac{2I_{LM}}{\pi} = \frac{2(0.4139\text{ A})}{\pi} = 0.2635\text{ A} = 263.5\text{ mA}$$
> $$V_{\text{dc}} = I_{\text{dc}} R_L = (0.26351\text{ A})(1000\,\Omega) = 263.51\text{ V}$$
>
> **(c)** RMS load current and ripple voltage:
> $$I_{\text{rms}} = \frac{I_{LM}}{\sqrt{2}} = \frac{0.4139\text{ A}}{\sqrt{2}} = 0.2927\text{ A}$$
> Using the exact full-wave ripple factor $\gamma = \sqrt{(\pi/2\sqrt{2})^2 - 1} = 0.4834$:[^fw-ripple-rounding]
> $$V_{r(\text{rms})} = \gamma V_{\text{dc}} = (0.4834)(263.51\text{ V}) = 127.39\text{ V}$$
>
> **(d)** Rectification efficiency accounting for diode resistance:
> $$\eta = \frac{I_{\text{dc}}^2 R_L}{I_{\text{rms}}^2 (R_L + r_d)} = \frac{8}{\pi^2} \cdot \frac{R_L}{R_L + r_d} = 0.81057 \times \frac{1000\,\Omega}{1025\,\Omega} = 0.7908 = 79.08\%$$
>
> **(e)** For a center-tap full-wave rectifier, the off diode spans both half-windings:
> $$\text{PIV} = 2V_{sm} = 2(424.26\text{ V}) = 848.53\text{ V}$$
>
> > [!success] Answer
> > **(a)** $I_{LM} = 413.9\text{ mA}$; **(b)** $I_{\text{dc}} = 263.5\text{ mA}$, $V_{\text{dc}} = 263.51\text{ V}$; **(c)** $I_{\text{rms}} = 292.7\text{ mA}$, $V_{r(\text{rms})} = 127.39\text{ V}$; **(d)** $\eta = 79.08\%$; **(e)** $\text{PIV} = 848.53\text{ V}$.

## 4. Power-supply filtering and voltage regulation

An unfiltered full-wave output still carries $48.3\%$ ripple, which would inject an audible $120\text{ Hz}$ hum into audio circuits and trigger false resets on microcontrollers. Turning pulsating DC into clean, steady DC takes two downstream stages: a **filter** to smooth the peaks and valleys, and a **voltage regulator** to hold the output fixed despite AC line swings and load-current changes.

The simplest and most common filter places a large electrolytic **shunt capacitor** $C$ directly across the rectifier output. As the rectified sine wave rises toward its peak $V_m$, the diodes conduct briefly and charge $C$ up to $V_m$. Once the input voltage falls below the capacitor voltage, the diodes reverse-bias and $C$ supplies the load current $I_{\text{dc}}$ alone. Its voltage decays nearly linearly until the next rectified peak arrives. Assuming small ripple ($V_{r(\text{pp})} \ll V_m$) and constant load current $I_{\text{dc}}$, the discharge equation $\Delta Q = C\,\Delta V = I_{\text{dc}}\,\Delta t$ with $\Delta t \approx 1/f_r$ yields the standard triangular-ripple design equations:

> [!info] Shunt capacitor filter approximations (light-to-moderate ripple)
> $$V_{r(\text{pp})} \approx \frac{I_{\text{dc}}}{f_r C}, \qquad V_{\text{dc}} \approx V_m - \frac{V_{r(\text{pp})}}{2}, \qquad V_{r(\text{rms})} = \frac{V_{r(\text{pp})}}{2\sqrt{3}} \approx 0.289\,V_{r(\text{pp})}$$
> $$\text{Percent ripple} = \frac{V_{r(\text{rms})}}{V_{\text{dc}}} \times 100\%$$
> where $f_r = f_{\text{in}}$ for half-wave ($60\text{ Hz}$) and $f_r = 2f_{\text{in}}$ for full-wave ($120\text{ Hz}$).

When lower ripple or better high-current performance is needed, designers add a series inductor (choke) to form an **L-section (choke-input) LC filter** or a **$\pi$-section (CLC) filter**. Because an inductor opposes rapid current changes ($X_L = 2\pi f_r L$) while a capacitor shunts AC ripple to ground ($X_C = 1/(2\pi f_r C)$), an LC filter attenuates ripple by roughly $1 / (4\pi^2 f_r^2 L C)$ and reduces the sharp diode surge currents caused by capacitor-input filters. A **voltage doubler** (two diodes and two capacitors) can also double the peak DC output to $2V_m$ for low-current, high-voltage applications without a larger transformer.

Even with a large filter capacitor, the DC bus still sags whenever load current $I_L$ increases (because $V_{r(\text{pp})}$ grows and transformer winding resistance drops more voltage) or whenever mains voltage fluctuates. A **voltage regulator** absorbs those variations. Two figures of merit quantify regulator quality:

- **Load regulation** (percentage voltage regulation, $\%VR$):
$$\%VR = \frac{V_{\text{NL}} - V_{\text{FL}}}{V_{\text{FL}}} \times 100\%$$
- **Line regulation**: $\Delta V_{\text{out}} / \Delta V_{\text{in}}$ (or percent change in $V_{\text{out}}$ per volt change in $V_{\text{in}}$).

The simplest discrete regulator is the **Zener shunt regulator**: a series dropping resistor $R_S$ feeds the parallel combination of a reverse-biased Zener diode and the load $R_L$. By KCL at the output node, the total current through $R_S$ splits between the Zener and the load: $I_S = I_Z + I_L$. When the load draws less current, the Zener absorbs the surplus so that $I_S$ and the output voltage stay nearly constant. A practical Zener diode has a small dynamic impedance $r_z$, so its terminal voltage obeys $V_L = V_{Z0} + I_Z r_z$ (or $V_L = V_{Z,\text{test}} + (I_Z - I_{Z,\text{test}})r_z$). To keep the Zener safely inside regulation across all operating conditions, design $R_S$ so that:
1. At **minimum input voltage and maximum load current**, $I_Z$ stays above the knee current $I_{ZK}$ ($R_S \le (V_{\text{in,min}} - V_Z)/(I_{L,\max} + I_{ZK})$).
2. At **maximum input voltage and minimum (or zero) load current**, Zener power $P_Z = V_Z I_{Z,\max}$ stays below its rated maximum $P_{Z,\max}$.

> [!tip] Quick fact
> A Zener diode dissipates its **maximum** power at **no load** ($I_L = 0$), because every milliampere flowing through $R_S$ must then go through the Zener.

For higher load currents where a Zener shunt regulator wastes too much power, engineers add a pass transistor to build a **series transistor regulator** (emitter-follower pass stage driven by a Zener reference, giving $V_{\text{out}} = V_Z - V_{BE}$ with the Zener supplying only the small base current $I_L / \beta$) or use monolithic **three-terminal IC regulators**: fixed positive (`78xx`, e.g., `7805` for $+5\text{ V}$, `7812` for $+12\text{ V}$), fixed negative (`79xx`), and adjustable (`LM317`, where $V_{\text{out}} \approx 1.25\,(1 + R_2/R_1)$). Linear IC regulators require an input headroom (dropout voltage) of typically $2\text{–}3\text{ V}$ above $V_{\text{out}}$ and dissipate $(V_{\text{in}} - V_{\text{out}})I_L$ as heat. Where efficiency matters at higher powers, **switched-mode power supplies (SMPS)** chop DC at tens to hundreds of kilohertz using MOSFETs and inductors, achieving $80\text{–}95\%$ efficiency instead of the $40\text{–}60\%$ typical of linear regulators.

![[be-sd-04-filter-ripple-and-zener-regulator.webp|480]]
*Figure 4. Shunt-capacitor filter waveform showing the $1.25\text{ V}$ peak-to-peak ripple and $15.375\text{ V}$ DC average (left), and the practical Zener shunt regulator load characteristic from $I_L = 10\text{ mA}$ to $120\text{ mA}$ (right).*

> [!example] Worked Example 4: Capacitor Filter Ripple and Practical Zener Regulator
> *(Part B adapted from Theraja Vol. IV, Ch. 56, Example 56.1, p. 2169)*
>
> **(a) Shunt capacitor filter.** A $60\text{ Hz}$ full-wave bridge rectifier delivers a peak voltage $V_m = 16.0\text{ V}$ into a $C = 1000\ \mu\text{F}$ filter capacitor supplying a steady load current $I_{\text{dc}} = 150\text{ mA}$. Calculate $V_{r(\text{pp})}$, $V_{\text{dc}}$, $V_{r(\text{rms})}$, and percent ripple.
>
> **(b) Practical Zener shunt regulator.** A $6.8\text{ V}$ Zener diode is rated $V_Z = 6.8\text{ V}$ at $I_{Z,\text{test}} = 50\text{ mA}$ with dynamic resistance $r_z = 2\,\Omega$. The series supply feeds a constant total current $I_{\text{tot}} = I_Z + I_L = 150\text{ mA}$ into the parallel Zener-and-load combination. Find the load voltage $V_L$ at full load ($I_L = 120\text{ mA}$) and at light load ($I_L = 10\text{ mA}$), the percentage voltage regulation $\%VR$, and the maximum power dissipated by the Zener.
>
> **Solution:**
>
> **(a)** For a $60\text{ Hz}$ full-wave rectifier, $f_r = 2(60\text{ Hz}) = 120\text{ Hz}$:
> $$V_{r(\text{pp})} = \frac{I_{\text{dc}}}{f_r C} = \frac{0.150\text{ A}}{(120\text{ Hz})(1000 \times 10^{-6}\text{ F})} = 1.250\text{ V}$$
> $$V_{\text{dc}} = V_m - \frac{V_{r(\text{pp})}}{2} = 16.0\text{ V} - \frac{1.250\text{ V}}{2} = 15.375\text{ V}$$
> $$V_{r(\text{rms})} = \frac{V_{r(\text{pp})}}{2\sqrt{3}} = \frac{1.250\text{ V}}{2\sqrt{3}} = 0.361\text{ V}$$
> $$\text{Ripple} = \frac{0.361\text{ V}}{15.375\text{ V}} \times 100\% = 2.35\%$$
>
> **(b)** At full load ($I_L = 120\text{ mA}$), $I_Z = 150\text{ mA} - 120\text{ mA} = 30\text{ mA}$:
> $$V_{L,\text{FL}} = V_{Z,\text{test}} + (I_Z - I_{Z,\text{test}})r_z = 6.8\text{ V} + (0.030\text{ A} - 0.050\text{ A})(2\,\Omega) = 6.76\text{ V}$$
> At light load ($I_L = 10\text{ mA}$), $I_Z = 150\text{ mA} - 10\text{ mA} = 140\text{ mA}$:
> $$V_{L,\text{LL}} = 6.8\text{ V} + (0.140\text{ A} - 0.050\text{ A})(2\,\Omega) = 6.98\text{ V}$$
> Using the standard full-load denominator for percentage voltage regulation:[^vr-denom]
> $$\%VR = \frac{V_{L,\text{LL}} - V_{L,\text{FL}}}{V_{L,\text{FL}}} \times 100\% = \frac{6.98\text{ V} - 6.76\text{ V}}{6.76\text{ V}} \times 100\% = 3.25\%$$
> Maximum Zener dissipation occurs at the lightest load ($I_Z = 140\text{ mA}$):
> $$P_{Z,\max} = V_{L,\text{LL}} I_{Z,\max} = (6.98\text{ V})(0.140\text{ A}) = 0.9772\text{ W} = 977.2\text{ mW}$$
>
> > [!success] Answer
> > **(a)** $V_{r(\text{pp})} = 1.250\text{ V}$, $V_{\text{dc}} = 15.375\text{ V}$, $V_{r(\text{rms})} = 0.361\text{ V}$, ripple $= 2.35\%$.
> > **(b)** $V_{L,\text{FL}} = 6.76\text{ V}$, $V_{L,\text{LL}} = 6.98\text{ V}$, $\%VR = 3.25\%$ (standard $V_{\text{FL}}$ base), $P_{Z,\max} = 977.2\text{ mW}$.

## 5. Bipolar Junction Transistors (BJT): physics, regions, leakage, and switching

A **Bipolar Junction Transistor (BJT)** sandwiches an ultra-thin, lightly doped **base (B)** layer between a heavily doped **emitter (E)** and a moderately doped, physically larger **collector (C)** in either an **NPN** or **PNP** structure. Because both electrons and holes participate in conduction, the device is called *bipolar*. Physically, the emitter's job is to inject majority carriers into the base, the thin base lets roughly $98\text{–}99.5\%$ of those carriers diffuse across without recombining, and the reverse-biased collector-base junction sweeps them into the collector circuit. That geometric asymmetry explains why two back-to-back discrete diodes cannot form a transistor: without a sub-micron shared base, carriers recombine before reaching the second junction.

By KCL at the device as a whole, the three terminal currents always obey:
$$I_E = I_B + I_C$$
Because $I_B$ is typically less than $1\%$ of $I_C$, $I_C \approx I_E$ in active operation, yet small changes in $I_B$ control large changes in $I_C$.

> [!info] BJT current gains and leakage currents
> - **Common-base DC current gain ($\alpha$):** $\alpha = I_C / I_E$ (typically $0.95$ to $0.998$, always $< 1$).
> - **Common-emitter DC current gain ($\beta$ or $h_{FE}$):** $\beta = I_C / I_B$ (typically $20$ to $300$).
> - **Exact conversion identities:**
> $$\beta = \frac{\alpha}{1 - \alpha}, \qquad \alpha = \frac{\beta}{\beta + 1}$$
> - **Including reverse leakage currents:** When the emitter is open, a tiny thermally generated collector-base leakage current $I_{CBO}$ (also written $I_{CO}$) still crosses the reverse-biased CB junction:
> $$I_C = \alpha I_E + I_{CBO}$$
> In the common-emitter configuration, $I_{CBO}$ gets multiplied by $(\beta + 1)$ to produce the open-base collector-emitter leakage current $I_{CEO}$:
> $$I_C = \beta I_B + I_{CEO}, \qquad I_{CEO} = (\beta + 1)I_{CBO} = \frac{I_{CBO}}{1 - \alpha}$$

The combination of forward or reverse bias on the two junctions (BE and CB) places a BJT into one of four distinct operating regions:

| Operating region | BE junction | CB junction | Terminal behavior | Typical engineering use |
| :--- | :--- | :--- | :--- | :--- |
| **Cutoff** | Reverse | Reverse | $I_B \approx 0$, $I_C \approx I_{CEO} \approx 0$, $V_{CE} \approx V_{CC}$ | Open switch (OFF state) |
| **Active (linear)** | Forward ($V_{BE} \approx 0.7\text{ V}$) | Reverse | $I_C = \beta I_B$, collector acts as controlled current source | Linear signal amplification |
| **Saturation** | Forward ($V_{BE} \approx 0.7\text{ V}$) | Forward | $V_{CE} = V_{CE(\text{sat})} \approx 0.2\text{ V}$, $I_C < \beta I_B$ (set by external circuit) | Closed switch (ON state) |
| **Reverse-active** | Reverse | Forward | Very low $\beta_R$ (typically $1\text{–}5$) | Rare (specialized digital logic) |

A BJT can be wired in three configurations depending on which terminal is shared between input and output: **Common-Base (CB)** (low input impedance, high voltage gain, unity current gain, no phase inversion), **Common-Emitter (CE)** (moderate input impedance, high voltage and current gain, $180^\circ$ phase inversion, the workhorse amplifier), and **Common-Collector (CC, emitter follower)** (high input impedance, low output impedance, voltage gain $\approx 1$, high current gain, ideal for impedance buffering).

> [!tip] Quick fact
> When driving an inductive load such as a $24\text{ V}$ relay coil or solenoid valve with a BJT switch, always wire a **flyback (freewheeling) diode** in reverse-parallel across the coil. Without it, $v = L\,di/dt$ at turn-off generates a high-voltage spike that punches through the collector-emitter junction.

To design a reliable **BJT saturation switch** (for example, a $5\text{ V}$ PLC or microcontroller output energizing a $24\text{ V}$ relay), compute the collector saturation current $I_{C(\text{sat})} = (V_{CC} - V_{CE(\text{sat})}) / R_C$, find the minimum base current using the worst-case datasheet $\beta_{\min}$ ($I_{B(\min)} = I_{C(\text{sat})} / \beta_{\min}$), and then apply an **overdrive factor** of $2$ to $5$ ($I_B = 2\,I_{B(\min)}$) so the transistor stays firmly saturated across temperature and part-to-part $\beta$ variations. Because $V_{CE(\text{sat})} \approx 0.2\text{ V}$ is tiny, power dissipation $P_{\text{sat}} \approx V_{CE(\text{sat})} I_{C(\text{sat})}$ stays very low in both cutoff and saturation; dissipation peaks only if the transistor lingers in the active region.

![[be-sd-05-bjt-regions-and-loadline.webp|480]]
*Figure 5. Common-emitter NPN output characteristics ($I_C$ vs. $V_{CE}$) showing cutoff, active, and saturation regions alongside the DC load line from $V_{CE} = 24\text{ V}$ to $I_{C(\text{sat})} = 198.3\text{ mA}$.*

> [!example] Worked Example 5: BJT Leakage Amplification and Relay-Driver Switch Design
> *(Part A adapted from Theraja Vol. IV, Ch. 57, Example 57.5, p. 2196)*
>
> **(a) Current gains and leakage.** In a common-base test, a transistor measures $I_C = 2.98\text{ mA}$ and $I_E = 3.00\text{ mA}$ with reverse leakage $I_{CBO} = 0.01\text{ mA}$. Find $\alpha$, $\beta$, and $I_{CEO}$. Then find $I_C$ if the same transistor is reconnected in common-emitter mode with $I_B = 30\ \mu\text{A}$.
>
> **(b) NPN saturation switch.** Design a base resistor $R_B$ for an NPN transistor switching a $24\text{ V}$, $120\,\Omega$ relay coil from a $5.0\text{ V}$ logic output. Assume $\beta_{\min} = 50$, $V_{BE(\text{sat})} = 0.7\text{ V}$, $V_{CE(\text{sat})} = 0.2\text{ V}$, and an overdrive factor of $2$. Compute the transistor's saturation power dissipation.
>
> **Solution:**
>
> **(a)** From $I_C = \alpha I_E + I_{CBO}$:
> $$\alpha = \frac{I_C - I_{CBO}}{I_E} = \frac{2.98\text{ mA} - 0.01\text{ mA}}{3.00\text{ mA}} = \frac{2.97\text{ mA}}{3.00\text{ mA}} = 0.9900$$
> $$\beta = \frac{\alpha}{1 - \alpha} = \frac{0.9900}{1 - 0.9900} = 99.0$$
> $$I_{CEO} = (\beta + 1)I_{CBO} = \frac{0.01\text{ mA}}{1 - 0.9900} = 1.00\text{ mA}$$
> *(Note: Theraja's printed solution contains a typographical slip writing $1 - 0.09$ in the denominator while still computing $1 - 0.99 = 0.01$ to get $1.00\text{ mA}$.)*[^theraja-typo]
> In common-emitter mode with $I_B = 30\ \mu\text{A} = 0.030\text{ mA}$:
> $$I_C = \beta I_B + I_{CEO} = (99.0)(0.030\text{ mA}) + 1.00\text{ mA} = 2.97\text{ mA} + 1.00\text{ mA} = 3.97\text{ mA}$$
>
> **(b)** Saturation collector current through the $120\,\Omega$ coil:
> $$I_{C(\text{sat})} = \frac{V_{CC} - V_{CE(\text{sat})}}{R_C} = \frac{24.0\text{ V} - 0.2\text{ V}}{120\,\Omega} = 0.19833\text{ A} = 198.33\text{ mA}$$
> Minimum and overdriven design base currents:
> $$I_{B(\min)} = \frac{I_{C(\text{sat})}}{\beta_{\min}} = \frac{198.33\text{ mA}}{50} = 3.967\text{ mA}$$
> $$I_{B(\text{des})} = 2\,I_{B(\min)} = 7.933\text{ mA}$$
> Applying KVL on the input loop ($V_{\text{in}} - I_B R_B - V_{BE(\text{sat})} = 0$):
> $$R_B \le \frac{5.0\text{ V} - 0.7\text{ V}}{7.933 \times 10^{-3}\text{ A}} = 542.0\,\Omega \quad \Rightarrow \text{choose standard } 470\,\Omega$$
> Saturation power dissipation (collector-emitter term; base power adds $\sim 5.6\text{ mW}$):
> $$P_{\text{sat}} = V_{CE(\text{sat})} I_{C(\text{sat})} = (0.2\text{ V})(0.19833\text{ A}) = 0.0397\text{ W} = 39.7\text{ mW}$$
>
> > [!success] Answer
> > **(a)** $\alpha = 0.9900$, $\beta = 99.0$, $I_{CEO} = 1.00\text{ mA}$, $I_C = 3.97\text{ mA}$.
> > **(b)** $I_{C(\text{sat})} = 198.33\text{ mA}$, $I_{B(\text{des})} = 7.933\text{ mA}$, $R_B \le 542.0\,\Omega$ (use $470\,\Omega$), $P_{\text{sat}} = 39.7\text{ mW}$.

## 6. BJT DC biasing, thermal stability, load lines, and small-signal amplification

To amplify an AC sensor signal without clipping either the positive or negative peaks, a BJT must sit at a steady **quiescent operating point (Q-point)** $(V_{CEQ}, I_{CQ})$ near the middle of its **DC load line**:
$$V_{CE} = V_{CC} - I_C (R_C + R_E)$$
whose endpoints are cutoff $(V_{CC}, 0)$ and saturation $(0, V_{CC}/(R_C + R_E))$.

Holding that Q-point steady is harder than it looks. If ambient temperature rises, $I_{CBO}$ doubles every $10\,^\circ\text{C}$, $V_{BE}$ falls by $2\text{ mV}/^\circ\text{C}$, and $\beta$ climbs. All three shifts push $I_C$ upward, which raises power dissipation $P_C = V_{CE} I_C$ and heats the junction further. Without stabilizing negative feedback, this self-reinforcing loop causes **thermal runaway** and destroys the transistor.

Engineers quantify DC bias sensitivity using the **thermal stability factor** $S = \partial I_C / \partial I_{CBO}$. Its theoretical minimum (best possible stability) is $S = 1$, whereas its worst value for an unstabilized fixed-bias circuit is $S = \beta + 1$ (around $101$ for $\beta = 100$).

> [!info] Stability factor and common BJT biasing topologies
> For any emitter-stabilized bias network with Thevenin base resistance $R_B$ (or $R_{\text{Th}} = R_1 \parallel R_2$ in a voltage divider) and emitter resistor $R_E$:
> $$S = \frac{\beta + 1}{1 + \beta \left(\dfrac{R_E}{R_E + R_B}\right)}$$
> - **Fixed (base) bias** ($R_E = 0$): $S = \beta + 1$. Very poor stability; Q-point drifts heavily with $\beta$ and temperature.
> - **Collector-to-base feedback bias**: $R_B$ connects from collector to base so rising $I_C$ lowers $V_C$ and trims $I_B$. Moderate stability ($S < \beta + 1$).
> - **Emitter-feedback bias** (single $R_B$ to $V_{CC}$ plus $R_E$): improved over fixed bias, but still sensitive when $R_B \gg R_E$.
> - **Voltage-divider (universal) bias** ($R_1, R_2$ plus $R_E$): the industrial standard. Making the divider stiff ($R_{\text{Th}} \le 0.1\,\beta R_E$) keeps $S$ low (typically $3$ to $10$) and renders $I_{CQ} \approx (V_{\text{Th}} - V_{BE})/R_E$ almost independent of $\beta$.

Once DC biasing locks the Q-point in place, coupling capacitors $C_{\text{in}}$ and $C_{\text{out}}$ block DC while acting as short circuits to the AC signal. For small AC signals (a few millivolts at the base), the transistor behaves linearly and is modeled by the **$r'_e$ T-model** (or equivalently the hybrid-$h$ model, where $h_{ie} = \beta r'_e$ and $h_{fe} = \beta$):
$$r'_e = \frac{25\text{ mV}}{I_{EQ}} \approx \frac{25\text{ mV}}{I_{CQ}}$$
Under AC conditions, the DC supply $V_{CC}$ is an AC ground, so the collector sees an AC load resistance $r_L = R_C \parallel R_L$ (making the **AC load line** steeper than the DC load line, with slope $-1/r_L$ passing through the Q-point).

Adding an **emitter bypass capacitor** $C_E$ across $R_E$ creates a sharp engineering trade-off between gain and input impedance:

- **With $C_E$ (bypassed CE amplifier):** $R_E$ is shorted at signal frequencies, maximizing voltage gain $|A_v| = r_L / r'_e$, while input resistance drops to $r_{\text{in}} = R_B \parallel (\beta r'_e)$.
- **Without $C_E$ (unbypassed / degenerated CE amplifier):** $R_E$ stays in the AC path, providing AC negative feedback that stabilizes gain against $\beta$ and temperature shifts: $|A_v| = r_L / (r'_e + R_E) \approx r_L / R_E$. Voltage gain falls from hundreds to below unity, while input resistance climbs to $r_{\text{in}} = R_B \parallel [\beta(r'_e + R_E)]$.

> [!tip] Quick fact
> Memorize the bypass-capacitor trade-off: adding $C_E$ keeps DC thermal stability intact while unlocking full AC voltage gain $r_L / r'_e$, at the cost of lower input impedance and higher sensitivity to $I_{CQ}$ drift.

![[be-sd-06-bjt-stability-and-ce-tradeoff.webp|480]]
*Figure 6. Thermal stability factor $S$ vs. $R_B / R_E$ showing why stiff voltage-divider bias beats fixed bias (left), and the gain vs. input-impedance shift when removing emitter bypass capacitor $C_E$ (right).*

> [!example] Worked Example 6: CE Amplifier AC Analysis (Bypassed vs. Unbypassed) and Stability Factor
> *(Adapted from Theraja Vol. IV, Ch. 59, Example 59.5, pp. 2247–2248, with Ch. 58 stability check)*
>
> An emitter-feedback common-emitter amplifier has $V_{CC} = 30\text{ V}$, $R_B = 2\text{ M}\Omega$, $R_C = 10\text{ k}\Omega$, $R_E = 10\text{ k}\Omega$, load resistor $R_L = 20\text{ k}\Omega$ coupled via $C_{\text{out}}$, and $\beta = 100$. Following Theraja's first-order DC approximation ($V_{BE} \approx 0\text{ V}$ because $V_{CC} = 30\text{ V} \gg 0.7\text{ V}$ and $I_E \approx I_C$), find: (a) $I_B$, $I_C$, and $r'_e$, (b) AC input resistance $r_{\text{in}}$, voltage gain $|A_v|$, power gain $A_p$ (and in dB) **with** emitter bypass capacitor $C_E$ connected, (c) $r_{\text{in}}$ and $|A_v|$ **without** $C_E$, and (d) the thermal stability factor $S$.
>
> **Solution:**
>
> **(a)** Applying KVL around the base-emitter loop ($V_{CC} = I_B R_B + I_E R_E \approx I_B (R_B + \beta R_E)$):
> $$I_B = \frac{V_{CC}}{R_B + \beta R_E} = \frac{30\text{ V}}{2 \times 10^6\,\Omega + 100(10 \times 10^3\,\Omega)} = \frac{30\text{ V}}{3 \times 10^6\,\Omega} = 10.00\ \mu\text{A}$$
> $$I_C = \beta I_B = 100(10.00\ \mu\text{A}) = 1.000\text{ mA}$$
> *(Keeping $V_{BE} = 0.7\text{ V}$ and $(\beta + 1)R_E$ gives $I_B = 9.73\ \mu\text{A}$ and $I_C = 0.973\text{ mA}$, a $2.7\%$ refinement.)*
> $$r'_e = \frac{25\text{ mV}}{I_E} = \frac{25\text{ mV}}{1.000\text{ mA}} = 25.00\,\Omega$$
>
> **(b)** AC collector load resistance is $r_L = R_C \parallel R_L$:
> $$r_L = \frac{(10\text{ k}\Omega)(20\text{ k}\Omega)}{10\text{ k}\Omega + 20\text{ k}\Omega} = 6.667\text{ k}\Omega$$
> With $C_E$ bypassing $R_E$, base input resistance is $r_{\text{in(base)}} = \beta r'_e = 100(25.00\,\Omega) = 2500\,\Omega$:
> $$r_{\text{in}} = R_B \parallel (\beta r'_e) = (2\text{ M}\Omega) \parallel (2.50\text{ k}\Omega) = 2496.9\,\Omega \approx 2.50\text{ k}\Omega$$
> $$|A_v| = \frac{r_L}{r'_e} = \frac{6667\,\Omega}{25.00\,\Omega} = 266.7$$
> Since $R_B \gg \beta r'_e$, nearly all input current enters the base ($A_i \approx \beta = 100$), giving power gain:
> $$A_p = A_i |A_v| = (100)(266.67) = 26{,}667 \quad \Rightarrow \quad G_p = 10\log_{10}(26{,}667) = 44.26\text{ dB}$$
>
> **(c)** Removing $C_E$ leaves $R_E = 10\text{ k}\Omega$ in the AC emitter path, so $r_{\text{in(base)}} = \beta(r'_e + R_E) = 100(10{,}025\,\Omega) = 1.0025\text{ M}\Omega$:
> $$r_{\text{in}} = (2\text{ M}\Omega) \parallel (1.0025\text{ M}\Omega) = 672.2\text{ k}\Omega \quad (\approx 666.7\text{ k}\Omega\text{ if } r'_e \text{ neglected})$$
> $$|A_v| = \frac{r_L}{r'_e + R_E} = \frac{6667\,\Omega}{25.00\,\Omega + 10{,}000\,\Omega} = 0.665$$
>
> **(d)** Thermal stability factor for this emitter-feedback stage:
> $$S = \frac{\beta + 1}{1 + \beta \dfrac{R_E}{R_E + R_B}} = \frac{101}{1 + 100\left(\dfrac{10\text{ k}\Omega}{2010\text{ k}\Omega}\right)} = \frac{101}{1.4975} = 67.45$$
>
> > [!success] Answer
> > **(a)** $I_B = 10.00\ \mu\text{A}$, $I_C = 1.000\text{ mA}$, $r'_e = 25.00\,\Omega$.
> > **(b) Bypassed:** $r_{\text{in}} = 2.50\text{ k}\Omega$, $|A_v| = 266.7$, $A_p = 26{,}667$ ($44.26\text{ dB}$).
> > **(c) Unbypassed:** $r_{\text{in}} = 672.2\text{ k}\Omega$, $|A_v| = 0.665$.
> > **(d)** $S = 67.45$.

## 7. Field-Effect Transistors (JFET and MOSFET)

Unlike a BJT, which requires continuous base current to sustain collector current, a **Field-Effect Transistor (FET)** is a **unipolar, voltage-controlled** device. Only one carrier type flows through a semiconductor channel from **source (S)** to **drain (D)**, while an electric field from the **gate (G)** modulates the channel's cross-section and conductivity. Because the gate draws virtually zero DC current ($I_G \approx 0$), FETs offer enormous input impedance ($10^8\text{–}10^{14}\,\Omega$), making them ideal for high-impedance sensor interfaces, digital CMOS logic, and high-efficiency power switching.

Two main FET families govern electronics and power control:

1. **Junction FET (JFET)**: an n-channel (or p-channel) bar flanked by reverse-biased p-n gate junctions. With $V_{GS} = 0\text{ V}$, the channel is wide open and conducts its maximum saturation current $I_{DSS}$ once $V_{DS}$ exceeds the pinch-off voltage $|V_P|$. Making $V_{GS}$ more negative (for an n-channel JFET) widens the gate depletion regions, squeezing the channel until drain current drops to zero at $V_{GS} = V_{GS(\text{off})} = -|V_P|$. JFETs operate strictly in **depletion mode** (reverse-biased gate).
2. **Metal-Oxide-Semiconductor FET (MOSFET)**: replaces the p-n gate junction with a thin silicon dioxide ($\text{SiO}_2$) insulating layer that raises input resistance above $10^{12}\,\Omega$.
   - **Depletion MOSFET (D-MOSFET)** has a built-in channel and can operate in both depletion mode ($V_{GS} < 0$) and enhancement mode ($V_{GS} > 0$). It obeys the same Shockley curve as a JFET.
   - **Enhancement MOSFET (E-MOSFET)** has **no physical channel** at $V_{GS} = 0\text{ V}$ (normally OFF). Applying a positive gate voltage exceeding the **threshold voltage** $V_{GS(\text{th})}$ attracts electrons to the oxide interface and induces an n-channel so drain current flows. Virtually all modern microcontrollers, CMOS logic gates, and power MOSFET switches use E-MOSFETs.

> [!info] FET square-law transfer equations and transconductance
> - **JFET and D-MOSFET (Shockley equation, saturation/pinch-off region):**
> $$I_D = I_{DSS}\left(1 - \frac{V_{GS}}{V_{GS(\text{off})}}\right)^2, \qquad g_m = \frac{\Delta I_D}{\Delta V_{GS}} = g_{m0}\left(1 - \frac{V_{GS}}{V_{GS(\text{off})}}\right), \qquad g_{m0} = \frac{2 I_{DSS}}{|V_{GS(\text{off})}|}$$
> - **E-MOSFET (saturation region, valid when $V_{GS} > V_{GS(\text{th})}$ and $V_{DS} \ge V_{GS} - V_{GS(\text{th})}$):**
> $$I_D = k\left(V_{GS} - V_{GS(\text{th})}\right)^2, \qquad k = \frac{I_{D(\text{on})}}{\left(V_{GS(\text{on})} - V_{GS(\text{th})}\right)^2}, \qquad g_m = 2k\left(V_{GS} - V_{GS(\text{th})}\right)$$

Notice an important naming trap between BJTs and FETs. In a BJT, **saturation** means the transistor is driven hard ON like a closed switch ($V_{CE} \approx 0.2\text{ V}$). In a FET, **saturation (pinch-off)** is the flat constant-current plateau used for **linear amplification**, whereas the steep low-$V_{DS}$ switch-ON region is called the **ohmic (triode/linear) region** where the channel behaves like a small voltage-controlled resistor $R_{DS(\text{on})}$.

For a **JFET self-bias** circuit, a gate resistor $R_G$ ties the gate to ground ($V_G = 0\text{ V}$ since $I_G \approx 0$), while a source resistor $R_S$ lifts the source to $V_S = I_D R_S$. That automatically sets the required negative gate-source bias $V_{GS} = V_G - V_S = -I_D R_S$ without needing a second negative power supply.

| Characteristic | Bipolar Junction Transistor (BJT) | Field-Effect Transistor (JFET / MOSFET) |
| :--- | :--- | :--- |
| Control mechanism | Current-controlled ($I_C = \beta I_B$) | Voltage-controlled ($I_D = f(V_{GS})$) |
| Charge carriers | Bipolar (electrons and holes) | Unipolar (majority carriers only) |
| Input impedance | Low to moderate ($1\text{–}100\text{ k}\Omega$) | Very high ($10^8\,\Omega$ JFET; $>10^{12}\,\Omega$ MOSFET) |
| Thermal stability | Prone to thermal runaway ($I_C$ rises with $T$) | Positive $R_{DS(\text{on})}$ tempco in power MOSFETs aids current sharing |
| Gain & switching | Higher transconductance $g_m$; minority-carrier storage limits switching speed | Lower $g_m$; fast switching with zero storage time (dominant in SMPS & digital ICs) |

> [!tip] Quick fact
> Because power MOSFETs have a positive temperature coefficient of on-resistance $R_{DS(\text{on})}$, paralleling two MOSFETs is self-balancing: the hotter device increases its resistance and automatically sheds current to the cooler device.

![[be-sd-07-jfet-mosfet-characteristics.webp|480]]
*Figure 7. JFET Shockley transfer curve intersected by the $R_S = 500\,\Omega$ self-bias load line (left), and E-MOSFET parabolic transfer curve with $V_{GS(\text{th})} = 2\text{ V}$ and operating point at $V_{GS} = 6\text{ V}$ (right).*

> [!example] Worked Example 7: JFET Self-Bias Analysis and E-MOSFET Saturation Check
> *(Part A adapted from Theraja Vol. IV, Ch. 63, Example 63.2, p. 2371)*
>
> **(a) JFET self-bias.** An n-channel JFET self-bias amplifier operates from $V_{DD} = 12\text{ V}$ with drain resistor $R_D = 1.5\text{ k}\Omega$ and source resistor $R_S = 500\,\Omega$. If the measured drain current is $I_D = 4\text{ mA}$, find $V_S$, $V_D$, $V_{DS}$, and $V_{GS}$.
>
> **(b) E-MOSFET operating point.** An n-channel E-MOSFET has threshold voltage $V_{GS(\text{th})} = 2.0\text{ V}$ and datasheet rating $I_{D(\text{on})} = 6.0\text{ mA}$ at $V_{GS(\text{on})} = 5.0\text{ V}$. It is biased at $V_{GS} = 6.0\text{ V}$ with $V_{DD} = 15\text{ V}$, $R_D = 1.0\text{ k}\Omega$, and $R_S = 0\,\Omega$. Find the device constant $k$, drain current $I_D$, drain-source voltage $V_{DS}$, and verify whether the MOSFET is in saturation.
>
> **Solution:**
>
> **(a)** With negligible gate current ($I_G \approx 0$), $I_S = I_D = 4\text{ mA}$ and $V_G = 0\text{ V}$:
> $$V_S = I_D R_S = (0.004\text{ A})(500\,\Omega) = 2.00\text{ V}$$
> $$V_D = V_{DD} - I_D R_D = 12\text{ V} - (0.004\text{ A})(1500\,\Omega) = 6.00\text{ V}$$
> $$V_{DS} = V_D - V_S = 6.00\text{ V} - 2.00\text{ V} = 4.00\text{ V}$$
> $$V_{GS} = V_G - V_S = 0\text{ V} - 2.00\text{ V} = -2.00\text{ V}$$
>
> **(b)** Compute the conduction parameter $k$ from the datasheet point:
> $$k = \frac{I_{D(\text{on})}}{\left(V_{GS(\text{on})} - V_{GS(\text{th})}\right)^2} = \frac{6.0\text{ mA}}{(5.0\text{ V} - 2.0\text{ V})^2} = \frac{6.0\text{ mA}}{9.0\text{ V}^2} = 0.6667\text{ mA/V}^2$$
> Assuming saturation at $V_{GS} = 6.0\text{ V}$:
> $$I_D = k\left(V_{GS} - V_{GS(\text{th})}\right)^2 = (0.6667\text{ mA/V}^2)(6.0\text{ V} - 2.0\text{ V})^2 = 10.67\text{ mA}$$
> $$V_{DS} = V_{DD} - I_D R_D = 15\text{ V} - (0.01067\text{ A})(1000\,\Omega) = 4.33\text{ V}$$
> Check the saturation boundary $V_{DS(\text{sat})} = V_{GS} - V_{GS(\text{th})} = 6.0\text{ V} - 2.0\text{ V} = 4.00\text{ V}$. Since $V_{DS} = 4.33\text{ V} \ge 4.00\text{ V}$, the saturation assumption is confirmed.
>
> > [!success] Answer
> > **(a)** $V_S = 2.00\text{ V}$, $V_D = 6.00\text{ V}$, $V_{DS} = 4.00\text{ V}$, $V_{GS} = -2.00\text{ V}$.
> > **(b)** $k = 0.6667\text{ mA/V}^2$, $I_D = 10.67\text{ mA}$, $V_{DS} = 4.33\text{ V}$ (confirmed in saturation since $4.33\text{ V} \ge 4.00\text{ V}$).

## 8. Self-checks

> [!question]- Self-Check 1: Silicon diode dynamic resistance at $10\text{ mA}$
> A silicon diode with negligible bulk resistance ($r_B \approx 0\,\Omega$) conducts a forward DC current of $10\text{ mA}$ at room temperature ($V_T = 25\text{ mV}$, $\eta = 1$). What is its small-signal dynamic resistance $r_j$?
>
> > [!success]- Answer
> > $$r_j = \frac{V_T}{I_D} = \frac{25\text{ mV}}{10\text{ mA}} = 2.50\,\Omega$$

> [!question]- Self-Check 2: Center-tap vs. bridge PIV on a $24\text{ V}$ rms transformer
> A $24\text{ V}$ rms secondary feeds a bridge rectifier, whereas a $24\text{-}0\text{-}24\text{ V}$ rms center-tap secondary feeds a two-diode full-wave rectifier. What is the minimum diode PIV rating (resistive load) for each circuit?
>
> > [!success]- Answer
> > Peak half-winding voltage is $V_{sm} = \sqrt{2}(24\text{ V}) = 33.94\text{ V}$.
> > Bridge rectifier: $\text{PIV} = V_{sm} = 33.94\text{ V}$.
> > Center-tap rectifier: $\text{PIV} = 2V_{sm} = 67.88\text{ V}$.

> [!question]- Self-Check 3: Sizing a full-wave filter capacitor
> A $60\text{ Hz}$ full-wave rectifier supplies $I_{\text{dc}} = 200\text{ mA}$ and must keep peak-to-peak ripple at or below $2.0\text{ V}$. What minimum filter capacitance $C$ is required?
>
> > [!success]- Answer
> > With $f_r = 2(60\text{ Hz}) = 120\text{ Hz}$:
> > $$C \ge \frac{I_{\text{dc}}}{f_r V_{r(\text{pp})}} = \frac{0.200\text{ A}}{(120\text{ Hz})(2.0\text{ V})} = 833.3\ \mu\text{F} \quad (\text{choose } 1000\ \mu\text{F})$$

> [!question]- Self-Check 4: Worst-case Zener power condition
> In a Zener shunt regulator powered by an unregulated supply that varies from $18\text{ V}$ to $22\text{ V}$ with a load varying from $0\text{ mA}$ to $100\text{ mA}$, at what combination of input voltage and load current does the Zener dissipate maximum power?
>
> > [!success]- Answer
> > Maximum Zener dissipation occurs at **maximum input voltage ($22\text{ V}$)** and **minimum load current ($0\text{ mA}$, no load)**, because both conditions maximize $I_Z = (V_{\text{in}} - V_Z)/R_S - I_L$.

> [!question]- Self-Check 5: Converting $\alpha$ to $\beta$
> A BJT has $\alpha = 0.98$. Find $\beta$ and determine $I_B$ when $I_C = 4.9\text{ mA}$ (neglecting leakage).
>
> > [!success]- Answer
> > $$\beta = \frac{\alpha}{1 - \alpha} = \frac{0.98}{0.02} = 49, \qquad I_B = \frac{I_C}{\beta} = \frac{4.9\text{ mA}}{49} = 0.100\text{ mA} = 100\ \mu\text{A}$$

> [!question]- Self-Check 6: Effect of removing emitter bypass capacitor $C_E$
> If the emitter bypass capacitor $C_E$ in a common-emitter amplifier opens up (fails open), what happens to (a) the DC Q-point, (b) the AC voltage gain $|A_v|$, and (c) the AC input resistance $r_{\text{in}}$?
>
> > [!success]- Answer
> > **(a)** The DC Q-point does not change (capacitors are already open to DC). **(b)** AC voltage gain $|A_v|$ drops sharply from $r_L/r'_e$ to $r_L/(r'_e + R_E)$. **(c)** AC input resistance $r_{\text{in}}$ increases sharply from $R_B \parallel (\beta r'_e)$ to $R_B \parallel [\beta(r'_e + R_E)]$.

> [!question]- Self-Check 7: JFET drain current at half pinch-off
> An n-channel JFET has $I_{DSS} = 12\text{ mA}$ and $V_{GS(\text{off})} = -4\text{ V}$. What is $I_D$ when $V_{GS} = -2\text{ V}$?
>
> > [!success]- Answer
> > $$I_D = I_{DSS}\left(1 - \frac{V_{GS}}{V_{GS(\text{off})}}\right)^2 = (12\text{ mA})\left(1 - \frac{-2\text{ V}}{-4\text{ V}}\right)^2 = (12\text{ mA})(0.25) = 3.00\text{ mA}$$

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Rectifier DC output, ripple, efficiency, and PIV
- **Spot it:** Transformer secondary voltage ($V_{\text{rms}}$ or $V_m$), load resistor $R_L$, and rectifier type (half-wave, center-tap, bridge, or 3-phase).
- **3-Minute Steps:**
  1. Convert rms to peak immediately: $V_{sm} = \sqrt{2}\,V_{s,\text{rms}}$ (for center-tap $V\text{-}0\text{-}V$, use one half-winding $V$).
  2. Pick the right multiplier: $I_{\text{dc}} = I_m/\pi$ (HW) or $2I_m/\pi$ (FW); $I_{\text{rms}} = I_m/2$ (HW) or $I_m/\sqrt{2}$ (FW).
  3. Apply $\gamma = 1.211$ (HW), $0.483$ (FW), or $0.042$ (3-phase); scale ideal efficiency ($40.5\%$ or $81.1\%$) by $R_L / (R_L + R_{\text{on}})$.
- **Traps & conventions:** Never plug rms voltage directly into $V_{\text{dc}} = 2V_{sm}/\pi$. Subtract $2V_B$ ($1.4\text{ V}$) for a practical silicon bridge, only $V_B$ ($0.7\text{ V}$) for center-tap.
- **Sanity check:** For a resistive unfiltered single-phase FW rectifier, $V_{\text{dc}}$ must equal roughly $0.90\,V_{s,\text{rms}}$ (since $2\sqrt{2}/\pi \approx 0.9003$).

### Pattern 2: Capacitor filter ripple and Zener regulator sizing
- **Spot it:** Filter capacitance $C$ in $\mu\text{F}$, load current $I_{\text{dc}}$ or $I_L$, mains frequency ($60\text{ Hz}$ in the Philippines), or a Zener voltage $V_Z$ with series resistor $R_S$.
- **3-Minute Steps:**
  1. Set $f_r = f_{\text{in}}$ (HW) or $2f_{\text{in}}$ (FW) and compute $V_{r(\text{pp})} = I_{\text{dc}}/(f_r C)$.
  2. Get $V_{\text{dc}} = V_m - V_{r(\text{pp})}/2$ and $V_{r(\text{rms})} = V_{r(\text{pp})}/(2\sqrt{3})$.
  3. For Zener loops, write $I_S = (V_{\text{in}} - V_Z)/R_S = I_Z + I_L$ and check both extremes: min $V_{\text{in}}$ / max $I_L$ (regulation floor) and max $V_{\text{in}}$ / min $I_L$ (power ceiling).
- **Traps & conventions:** Using $f_{\text{in}} = 60\text{ Hz}$ instead of $f_r = 120\text{ Hz}$ for a full-wave filter doubles the calculated ripple. Check whether $V_{r(\text{pp})}$ or $V_{r(\text{rms})}$ is asked.
- **Sanity check:** $V_{\text{dc}}$ of a capacitor-filtered supply must sit slightly *below* $V_m$ and well *above* the unfiltered $0.637\,V_m$.

### Pattern 3: BJT current gains, leakage, and saturation switch
- **Spot it:** Given $\alpha$ or $\beta$, $I_{CBO}$, or a transistor driving a relay/LED/load from a logic voltage.
- **3-Minute Steps:**
  1. Convert $\beta = \alpha/(1-\alpha)$ and $I_{CEO} = (\beta + 1)I_{CBO}$; use $I_C = \beta I_B + I_{CEO}$.
  2. For a switch, find $I_{C(\text{sat})} = (V_{CC} - V_{CE(\text{sat})})/R_C$, divide by $\beta_{\min}$, multiply by the overdrive factor (typically $2$), and solve $R_B = (V_{\text{in}} - 0.7\text{ V})/I_{B(\text{des})}$.
- **Traps & conventions:** Do not apply $I_C = \beta I_B$ inside saturation; once saturated, $I_C$ is capped by the collector resistor $R_C$.
- **Sanity check:** $\alpha$ must always lie strictly below $1$, and $I_E = I_B + I_C$ must hold to the last digit.

### Pattern 4: BJT Q-point, stability factor, and CE small-signal gain
- **Spot it:** Bias network ($R_1, R_2, R_C, R_E$) with coupling/bypass capacitors asking for $I_{CQ}$, $V_{CEQ}$, $S$, $r_{\text{in}}$, or $A_v$.
- **3-Minute Steps:**
  1. Solve DC first (all capacitors open): reduce $R_1, R_2$ to $V_{\text{Th}}, R_{\text{Th}}$; find $I_B = (V_{\text{Th}} - 0.7)/(R_{\text{Th}} + (\beta+1)R_E)$, $I_C = \beta I_B$, and $V_{CE} = V_{CC} - I_C(R_C + R_E)$.
  2. Compute $r'_e = 25\text{ mV}/I_E$ and AC load $r_L = R_C \parallel R_L$.
  3. Check if $C_E$ is present: bypassed gives $|A_v| = r_L / r'_e$; unbypassed gives $|A_v| = r_L / (r'_e + R_E)$.
- **Traps & conventions:** Never include $R_L$ in the DC load line if a coupling capacitor blocks DC from $R_L$, and never drop $R_L$ from the AC load $r_L = R_C \parallel R_L$.
- **Sanity check:** For active-region amplification, $0.2\text{ V} < V_{CEQ} < V_{CC}$; if $V_{CEQ}$ calculates negative, the transistor is saturated.

### Pattern 5: JFET and E-MOSFET operating point
- **Spot it:** $I_{DSS}$ and $V_{GS(\text{off})}$ (JFET/D-MOSFET), or $V_{GS(\text{th})}$ and $I_{D(\text{on})}$ at $V_{GS(\text{on})}$ (E-MOSFET).
- **3-Minute Steps:**
  1. Remember $I_G = 0$, so $V_G$ comes straight from the gate voltage divider (or $0\text{ V}$ for self-bias) with zero loading error.
  2. Plug into the square-law equation: Shockley for JFET, $I_D = k(V_{GS} - V_{GS(\text{th})})^2$ for E-MOSFET.
  3. Solve $V_{DS} = V_{DD} - I_D(R_D + R_S)$ and verify $V_{DS} \ge V_{GS} - V_{GS(\text{th})}$ (E-MOSFET) or $V_{DS} \ge |V_P| + V_{GS}$ (JFET).
- **Traps & conventions:** Keep the sign of $V_{GS}$ consistent ($V_{GS} < 0$ for n-channel JFET; $V_{GS} > V_{GS(\text{th})} > 0$ for n-channel E-MOSFET).
- **Sanity check:** For a JFET, $I_D$ must lie between $0$ and $I_{DSS}$; if $V_{GS}$ is more negative than $V_{GS(\text{off})}$, the device is pinched off ($I_D = 0$).

## Appendix A. Formula Sheet

| Topic | Equation | Variables & Notes |
| :--- | :--- | :--- |
| Shockley diode law | $I_D = I_S\left(e^{V_D/(\eta V_T)} - 1\right)$ | $V_T = kT/q \approx 25\text{ mV}$ at $290\text{ K}$ ($26\text{ mV}$ at $300\text{ K}$) |
| Diode dynamic resistance | $r_j = \dfrac{\eta V_T}{I_D}, \quad r_{\text{ac}} = r_j + r_B$ | $r_B$: ohmic bulk resistance |
| Diode piecewise-linear loop | $I_D = \dfrac{V_S - V_B}{R + r_B}$ | $V_B \approx 0.7\text{ V}$ (Si), $0.3\text{ V}$ (Ge) |
| Rectifier DC & RMS (HW) | $I_{\text{dc}} = \dfrac{I_m}{\pi}, \quad I_{\text{rms}} = \dfrac{I_m}{2}$ | $\gamma = 1.211$, $\eta_{\max} = 40.53\%$, $f_r = f_{\text{in}}$ |
| Rectifier DC & RMS (FW) | $I_{\text{dc}} = \dfrac{2I_m}{\pi}, \quad I_{\text{rms}} = \dfrac{I_m}{\sqrt{2}}$ | $\gamma = 0.483$, $\eta_{\max} = 81.06\%$, $f_r = 2f_{\text{in}}$ |
| 3-phase 6-pulse rectifier | $V_{\text{dc}} = \dfrac{3\sqrt{2}}{\pi}V_{LL,\text{rms}} \approx 1.35\,V_{LL,\text{rms}}$ | $\gamma = 0.042$, $f_r = 6f_{\text{in}}$ |
| Shunt capacitor filter | $V_{r(\text{pp})} = \dfrac{I_{\text{dc}}}{f_r C}, \quad V_{\text{dc}} = V_m - \dfrac{V_{r(\text{pp})}}{2}$ | $V_{r(\text{rms})} = V_{r(\text{pp})}/(2\sqrt{3})$ |
| Voltage regulation | $\%VR = \dfrac{V_{\text{NL}} - V_{\text{FL}}}{V_{\text{FL}}} \times 100\%$ | Practical Zener: $V_L = V_{Z0} + I_Z r_z$ |
| BJT current relations | $I_E = I_B + I_C, \quad \beta = \dfrac{\alpha}{1-\alpha}, \quad \alpha = \dfrac{\beta}{\beta+1}$ | $I_{CEO} = (\beta + 1)I_{CBO}$, $I_C = \beta I_B + I_{CEO}$ |
| BJT DC load line | $V_{CE} = V_{CC} - I_C(R_C + R_E)$ | Cutoff: $(V_{CC}, 0)$; Sat: $(0, V_{CC}/(R_C+R_E))$ |
| BJT stability factor | $S = \dfrac{\beta + 1}{1 + \beta\left(\frac{R_E}{R_E + R_B}\right)}$ | Ideal $S = 1$; fixed bias $S = \beta + 1$ |
| CE small-signal model | $r'_e = \dfrac{25\text{ mV}}{I_E}, \quad r_L = R_C \parallel R_L$ | Bypassed: $|A_v| = r_L/r'_e$; Unbypassed: $r_L/(r'_e+R_E)$ |
| JFET Shockley equation | $I_D = I_{DSS}\left(1 - \dfrac{V_{GS}}{V_{GS(\text{off})}}\right)^2$ | $g_{m0} = 2I_{DSS}/|V_{GS(\text{off})}|$ |
| E-MOSFET saturation | $I_D = k\left(V_{GS} - V_{GS(\text{th})}\right)^2$ | Requires $V_{GS} > V_{GS(\text{th})}$ and $V_{DS} \ge V_{GS} - V_{GS(\text{th})}$ |

## Appendix B. Board Traps

1. **Using rms voltage instead of peak voltage in rectifier formulas:** $V_{\text{dc}} = 2V_{sm}/\pi$ requires peak voltage $V_{sm} = \sqrt{2}\,V_{s,\text{rms}}$ rather than the nameplate rms rating.
2. **Confusing center-tap and bridge PIV:** Center-tap full-wave diodes need $\text{PIV} = 2V_{sm}$, while bridge diodes need only $\text{PIV} = V_{sm}$.
3. **Forgetting the capacitor-filter PIV doubling in half-wave rectifiers:** A resistive half-wave rectifier has $\text{PIV} = V_{sm}$, whereas a capacitor-filtered half-wave rectifier exposes the diode to $2V_{sm}$.
4. **Using $60\text{ Hz}$ instead of $120\text{ Hz}$ in a full-wave filter:** Full-wave rectification doubles the ripple frequency to $f_r = 2f_{\text{in}} = 120\text{ Hz}$ on a $60\text{ Hz}$ grid.
5. **Subtracting only one $0.7\text{ V}$ drop in a silicon bridge rectifier:** Two diodes conduct in series on every half-cycle, so the peak output drops by $2V_B \approx 1.4\text{ V}$.
6. **Checking Zener power at full load instead of no load:** Zener current and dissipation peak when load current is *minimum* (or zero) and input voltage is *maximum*.
7. **Mixing up DC and AC diode resistance:** Static resistance is $R_D = V_D/I_D$ (large), whereas dynamic AC resistance is $r_j = \eta V_T/I_D$ (small, typically a few ohms).
8. **Treating $I_{CEO}$ as equal to $I_{CBO}$:** Common-emitter leakage is amplified by $(\beta + 1)$, so $I_{CEO}$ is roughly $100\times$ larger than $I_{CBO}$.
9. **Using $I_C = \beta I_B$ in BJT saturation:** Once $V_{CE}$ hits $V_{CE(\text{sat})} \approx 0.2\text{ V}$, $I_C$ is fixed by $(V_{CC} - 0.2)/R_C$ regardless of further increases in $I_B$.
10. **Confusing BJT saturation with FET saturation:** BJT saturation is the closed-switch region (low $V_{CE}$); FET saturation (pinch-off) is the constant-current amplifier region (high $V_{DS}$).
11. **Applying the JFET Shockley equation past cutoff:** If $V_{GS} < V_{GS(\text{off})}$ (more negative than pinch-off for an n-channel JFET), $I_D = 0$; squaring a negative number falsely predicts rising current.
12. **Omitting the flyback diode on inductive BJT loads:** Switching off a relay coil without a reverse-parallel clamping diode creates a high-voltage inductive spike that destroys the transistor.

## Appendix C. Source Index and Figure Specifications

### Source Index
- **B.L. Theraja & A.K. Theraja**, *A Textbook of Electrical Technology, Vol. IV: Electronic Devices and Circuits* (S. Chand, 23rd ed.):
  - Ch. 51: Semiconductor Physics (pp. 2017–2058): intrinsic/extrinsic semiconductors, doping, energy bands.
  - Ch. 52: P-N Junction Diode (pp. 2059–2086): barrier potential, Examples 52.3 & 52.4 (p. 2065), clippers and clampers (pp. 2070–2084).
  - Ch. 53: Optoelectronic Devices (pp. 2087–2110): LED, photodiode, phototransistor, solar cell.
  - Ch. 54: Special Diodes (pp. 2111–2128): Zener, Schottky, varactor, tunnel, PIN diodes.
  - Ch. 55: D.C. Power Supplies (pp. 2129–2166): HW, center-tap (Example 55.4, p. 2139), bridge, 3-phase rectifiers, capacitor/LC/$\pi$ filters.
  - Ch. 56: Regulated Power Supply (pp. 2167–2186): Zener shunt regulator (Example 56.1, p. 2169), transistor series regulators, 78xx/79xx/LM317 IC regulators.
  - Ch. 57: Bipolar Junction Transistor (pp. 2187–2218): $\alpha, \beta$, $I_{CBO}/I_{CEO}$ (Example 57.5, p. 2196), CB/CE/CC configurations, switching.
  - Ch. 58: Load Lines and DC Biased Circuits (pp. 2219–2236): DC/AC load lines, thermal runaway, stability factor $S$, voltage-divider bias.
  - Ch. 59: Transistor Equivalent Circuit and Models (pp. 2237–2276): $r'_e$ T-model, $h$-parameters, CE bypassed vs. unbypassed (Example 59.5, pp. 2247–2248).
  - Ch. 63: Field Effect Transistors (pp. 2363–2388): JFET Shockley equation, self-bias (Example 63.2, p. 2371), D-MOSFET and E-MOSFET.
- **John Bird**, *Electrical and Electronic Principles and Technology* (Newnes, 2nd ed., 2003):
  - Ch. 11: Semiconductor Diodes (pp. 127–135): junction characteristics, rectification, smoothing, Zener stabilization.
  - Ch. 12: Transistors (pp. 136–154): BJT action, characteristic curves, load lines, CE amplifier behavior.

### Figure Specifications
- `Images/be-sd-01-pn-junction-vi-and-models.webp`: Section 1: Si vs. Ge diode $V$-$I$ curves and piecewise-linear circuit models.
- `Images/be-sd-02-clippers-clampers-waveforms.webp`: Section 2: Biased positive shunt clipper and positive clamper waveforms.
- `Images/be-sd-03-rectifier-waveforms-comparison.webp`: Section 3: Half-wave, single-phase full-wave, and three-phase six-pulse unfiltered rectifier comparison.
- `Images/be-sd-04-filter-ripple-and-zener-regulator.webp`: Section 4: Shunt-capacitor filter ripple waveform and practical Zener load characteristic.
- `Images/be-sd-05-bjt-regions-and-loadline.webp`: Section 5: Common-emitter NPN output curves with operating regions and DC load line.
- `Images/be-sd-06-bjt-stability-and-ce-tradeoff.webp`: Section 6: Thermal stability factor $S$ vs. $R_B/R_E$ and CE bypass-capacitor gain vs. input-resistance trade-off.
- `Images/be-sd-07-jfet-mosfet-characteristics.webp`: Section 7: JFET Shockley curve with self-bias line and E-MOSFET transfer characteristic.

[^eta-convention]: Theraja Example 52.3 (p. 2065) takes $\eta = 1$ so $r_j = 25\text{ mV}/I_D$ for silicon; some modern texts use $\eta = 2$ at low silicon currents ($r_j = 50\text{ mV}/I_D$), which doubles $r_j$ at $2.5\text{ mA}$ to $20\,\Omega$. Always check which convention a course or exam adopts.
[^fw-ripple-rounding]: Theraja Example 55.4 (p. 2139) rounds the full-wave ripple factor to $0.482$ and $V_{\text{dc}}$ to $263\text{ V}$, which gives $V_{r(\text{rms})} = 126.8\text{ V}$ and $\eta = 79.2\%$ (from rounded $\eta_{\max} = 81.2\%$). The exact analytical values are $\gamma = \sqrt{\pi^2/8 - 1} = 0.4834$, $V_{r(\text{rms})} = 127.39\text{ V}$, and $\eta = 79.08\%$.
[^vr-denom]: Standard IEEE/textbook voltage regulation divides by full-load voltage: $(6.98 - 6.76)/6.76 = 3.25\%$. Theraja Example 56.1 (p. 2169) divides by maximum (light-load) voltage $6.98\text{ V}$ to report $3.15\%$; both are noted here so you can match either convention on an exam.
[^theraja-typo]: In Theraja Vol. IV, Example 57.5 (p. 2196), the printed text shows $I_{CEO} = 0.01/(1 - 0.09) = 1\text{ mA}$, a typographical slip for $1 - 0.99 = 0.01$; the numerical result $1.00\text{ mA}$ is correct.
