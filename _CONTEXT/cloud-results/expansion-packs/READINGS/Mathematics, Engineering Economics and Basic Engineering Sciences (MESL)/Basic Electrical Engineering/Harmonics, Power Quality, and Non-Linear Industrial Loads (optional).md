---
type: reading-pack
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Basic Electrical Engineering
topic: "Electrical fundamentals & circuits"
subtopic:
  - "AC circuits & phasors"
  - "AC power, power factor & three-phase systems"
  - "Electrical power & energy"
concepts:
  - linear vs. non-linear industrial loads and p-pulse converter characteristic harmonics
  - Fourier harmonic decomposition, composite RMS current, crest factor, THD and TDD
  - IEEE 1459 non-sinusoidal apparent power, distortion power and 3D power box
  - displacement power factor, distortion factor and true power factor ceiling
  - three-phase positive, negative and zero-sequence (triplen) harmonic rotation
  - balanced 4-wire Wye neutral overloading and Delta-Wye transformer triplen trapping
  - IEEE C57.110 harmonic loss factor F_HL, K-factor and transformer derating
  - IEEE 1159 power quality disturbance classification and voltage unbalance
  - IEEE 519-2022 voltage THD and current TDD limits at the Point of Common Coupling
  - parallel harmonic resonance between supply transformers and PF capacitor banks
  - AC line reactors, detuned capacitor banks, passive notch filters, multi-pulse VFDs and active filters
sources:
  - "IEEE Std 519-2022, IEEE Standard for Harmonic Control in Electric Power Systems"
  - "IEEE Std 1459-2010 / 2025, IEEE Standard Definitions for the Measurement of Electric Power Quantities Under Sinusoidal, Nonsinusoidal, Balanced, or Unbalanced Conditions"
  - "IEEE Std 1159-2019, IEEE Recommended Practice for Monitoring Electric Power Quality"
  - "IEEE Std C57.110-2018, IEEE Recommended Practice for Establishing Liquid-Filled and Dry-Type Power and Distribution Transformer Capability When Supplying Nonsinusoidal Load Currents"
  - "R. C. Dugan, M. F. McGranaghan, S. Santoso & H. W. Beaty, Electrical Power Systems Quality (McGraw-Hill, 3rd ed., 2012)"
  - "C. Sankaran, Power Quality (CRC Press, 2002)"
  - "Philippine Distribution Code (PDC), Power Quality Standards"
  - "Prerequisite pack: [[Single-Phase and Balanced Three-Phase AC Circuits, Phasors, and Power Factor]]"
status: unread
board-subject: MESL
tags:
  - basic-electrical-engineering
  - reading-pack
  - optional
  - power-quality
semester: 2nd Year - 2nd Semester
needs:
  - "[[Single-Phase and Balanced Three-Phase AC Circuits, Phasors, and Power Factor]]"
---
# Harmonics, Power Quality, and Non-Linear Industrial Loads (optional)

> [!abstract] Overview
> - **Section 1** explains how diode rectifiers and variable-frequency drives (VFDs) draw pulsed non-sinusoidal currents, develops characteristic converter harmonic orders ($h = kp \pm 1$), and distinguishes Total Harmonic Distortion ($\text{THD}$) from Total Demand Distortion ($\text{TDD}$) and crest factor (Worked Example 1).
> - **Section 2** extends the AC power triangle into the IEEE 1459 three-dimensional power relation ($S^2 = P^2 + Q_1^2 + D^2$), separates Displacement Power Factor ($\text{DPF}$) from True Power Factor ($\text{PF}_{\text{true}}$), and establishes why shunt capacitors cannot eliminate distortion power (Worked Example 2).
> - **Section 3** maps three-phase harmonics into positive, negative, and zero sequences, derives triplen neutral overloading in 4-wire Wye feeders, explains $\Delta$-$Y$ triplen trapping, and computes transformer harmonic derating via IEEE Std C57.110 $F_{\text{HL}}$ and $K$-factor (Worked Example 3).
> - **Section 4** classifies industrial power quality disturbances under IEEE Std 1159-2019, states IEEE Std 519-2022 voltage and current limits at the Point of Common Coupling (PCC), and derives parallel harmonic resonance between supply transformers and capacitor banks (Worked Example 4).
> - **Section 5** compares industrial harmonic mitigation methods (AC line reactors, detuned capacitor banks, passive notch filters, multi-pulse converters, and active harmonic filters) and sizes a $7\%$ detuned capacitor bank (Worked Example 5).
> - **Section 6** provides seven folded self-checks, followed by the **Board-Exam Solving Guide (Under 3 Minutes)** and Appendices A through C.

**Sources.** IEEE Std 519-2022 (*Harmonic Control in Electric Power Systems*), IEEE Std 1459-2010/2025 (*Measurement of Electric Power Quantities*), IEEE Std 1159-2019 (*Monitoring Electric Power Quality*), and IEEE Std C57.110-2018 (*Transformer Capability Under Nonsinusoidal Load Currents*), supported by R. C. Dugan, M. F. McGranaghan, S. Santoso, and H. W. Beaty, *Electrical Power Systems Quality* (McGraw-Hill, 3rd ed., 2012), cited as *(Dugan et al. Ch. n)*, C. Sankaran, *Power Quality* (CRC Press, 2002), and the Philippine Distribution Code (PDC). This optional pack builds directly on [[Single-Phase and Balanced Three-Phase AC Circuits, Phasors, and Power Factor]].

**How to read this pack.** Sections 1 and 2 expand sinusoidal RMS and power-triangle math to handle non-linear rectifier loads. Section 3 examines physical thermal damage inside 3-phase neutrals, transformers, and motors. Section 4 links power quality events and IEEE 519 compliance to capacitor-bank resonance. Section 5 translates that physics into plant mitigation hardware. Read the sections in sequence because the IEEE 519 resonance check in Section 4 and the detuned bank design in Section 5 rely directly on the harmonic spectra and distortion equations from Sections 1 and 2.

**Assumed background.** Sinusoidal waveforms, composite multi-harmonic RMS summation ($I_{\text{rms}} = \sqrt{I_{\text{DC}}^2 + I_1^2 + I_2^2 + \dots}$), complex impedance, series and parallel resonance, complex power ($\mathbf{S} = \mathbf{V}\mathbf{I}^* = P + jQ$), shunt-capacitor sizing, and balanced three-phase $Y$/$\Delta$ relations from [[Single-Phase and Balanced Three-Phase AC Circuits, Phasors, and Power Factor]].

---

## 1. Non-linear loads, harmonic spectra, and distortion indices

In a linear industrial load such as a resistance heater or an unloaded induction motor operating below magnetic saturation, applying a sinusoidal utility voltage $v(t) = \sqrt{2}\,V_1 \sin(\omega t)$ draws a proportional sinusoidal current at the same fundamental frequency ($f_1 = 60\text{ Hz}$ in the Philippines, or $50\text{ Hz}$ in Europe and parts of Asia). Modern mechanical plants, however, run variable-frequency drives (VFDs) on centrifugal pumps, cooling-tower fans, and chillers, alongside switched-mode power supplies (SMPS) and uninterruptible power supplies (UPS). A typical VFD rectifies incoming AC through a 6-pulse diode bridge to charge a large DC-bus capacitor. Because the diodes conduct only near the peaks of the AC line voltage when the supply voltage exceeds the DC-bus capacitor voltage, the drive draws current in sharp, double-humped pulses rather than a smooth sine wave. *(Dugan et al., Ch. 5, pp. 167-215)*

Those pulsed harmonic currents ($I_h$) flow back upstream through the finite impedance of the plant transformer and utility feeder ($\mathbf{Z}_{s,h} = R_s + jhX_{s1}$). By Ohm's law applied at each harmonic frequency $h f_1$, each harmonic current produces a harmonic voltage drop $V_h = I_h Z_{s,h}$ at the bus, flattening the peaks of the bus voltage waveform and passing voltage distortion to every linear motor and controller sharing that feeder.

> [!tip] Quick fact
> - **Harmonic frequency:** $f_h = h f_1$, where $h$ is an integer harmonic order ($h = 1$ is the fundamental; $h = 5$ is $300\text{ Hz}$ on a $60\text{ Hz}$ grid).
> - **Characteristic harmonics of a $p$-pulse rectifier:** $h = k p \pm 1$ ($k = 1, 2, 3, \dots$). A 6-pulse VFD generates orders $5, 7, 11, 13, 17, 19, \dots$; a 12-pulse drive eliminates the $5$th and $7$th and starts at $11, 13$.
> - **$\text{THD}_I$ vs. $\text{TDD}$:** $\text{THD}_I$ divides total harmonic current $I_H$ by the instantaneous fundamental current $I_1$. $\text{TDD}$ divides $I_H$ by the facility's fixed maximum demand load current $I_L$. At $100\%$ demand ($I_1 = I_L$), $\text{THD}_I = \text{TDD}$; at light load, $\text{THD}_I$ can exceed $80\%$ while $\text{TDD}$ remains small.

### Fourier decomposition and converter harmonic orders

By Fourier's theorem, any periodic distorted waveform $i(t)$ with fundamental period $T = 1/f_1$ decomposes into a DC component plus a sum of pure sinusoids at integer multiples of $f_1$:
$$i(t) = I_{\text{DC}} + \sum_{h=1}^{\infty} \sqrt{2}\,I_h \sin(h\omega_1 t + \phi_h)$$
Because positive and negative half-cycles of symmetrical AC industrial loads have identical shapes with opposite polarity ($i(t + T/2) = -i(t)$, known as half-wave symmetry), **even harmonics ($h = 2, 4, 6, \dots$) vanish** under normal balanced operation. Even harmonics appear only when a load introduces waveform asymmetry or a DC offset, such as half-wave rectifiers, arc furnaces during erratic striking, or geomagnetically saturated transformers. *(IEEE Std 519-2022, p. 17; Dugan et al., Ch. 5, pp. 173-180)*

For an idealized $p$-pulse controlled or uncontrolled rectifier with large DC-side inductance (rectangular current pulses), Fourier analysis yields only the **characteristic harmonics** of order:
$$h = k p \pm 1, \qquad k = 1, 2, 3, \dots$$
In the theoretical square-wave limit, the magnitude of each characteristic harmonic decays inversely with harmonic order ($I_h \approx I_1 / h$, so the $5$th harmonic approaches $20\%$ of $I_1$ and the $7$th approaches $14.3\%$). Practical 6-pulse VFDs with capacitive DC links and low AC line inductance draw narrower, taller current pulses whose $5$th harmonic can reach $30\%$ to $65\%$ of $I_1$.

| Load type | Dominant harmonic orders | Typical $\text{THD}_I$ at full load | Physical mechanism |
| :--- | :--- | :---: | :--- |
| Linear motor / heater | Fundamental ($h = 1$) only | $< 2\%$ | Continuous sinusoidal conduction |
| Single-phase SMPS / LED driver | $3, 5, 7, 9, 11$ (odd + triplens) | $60\%\text{–}120\%$ | Single-phase diode bridge charging DC capacitor |
| 6-pulse VFD (no reactor) | $5, 7, 11, 13, 17, 19$ | $70\%\text{–}100\%$ | 3-phase bridge with narrow double-hump pulses |
| 6-pulse VFD + $3\%$ AC reactor | $5, 7, 11, 13, 17, 19$ | $35\%\text{–}45\%$ | Line inductance widens diode conduction angle |
| 12-pulse VFD | $11, 13, 23, 25$ | $10\%\text{–}15\%$ | Two 6-pulse bridges shifted $30^\circ$ cancel $5, 7$ |
| Active Front End (AFE) VFD | High-frequency PWM switching | $< 5\%$ | IGBT bridge shapes input current into a sine wave |

### Composite RMS, crest factor, $\text{THD}$, and $\text{TDD}$

Extending the orthogonal RMS summation from [[Single-Phase and Balanced Three-Phase AC Circuits, Phasors, and Power Factor]], the total harmonic current magnitude $I_H$ and total RMS current $I_{\text{rms}}$ (assuming $I_{\text{DC}} = 0$) are:
$$I_H = \sqrt{\sum_{h=2}^{50} I_h^2}, \qquad I_{\text{rms}} = \sqrt{I_1^2 + I_H^2} = I_1\sqrt{1 + \text{THD}_I^2}$$

> [!info] Definition: Total Harmonic Distortion ($\text{THD}$) and Total Demand Distortion ($\text{TDD}$)
> **Total Harmonic Distortion ($\text{THD}$)** is the ratio of the RMS value of all harmonic components ($h \ge 2$, up to $h = 50$ per IEEE Std 519-2022) to the RMS value of the fundamental component at that instant:
> $$\text{THD}_V = \frac{\sqrt{\sum_{h=2}^{50} V_h^2}}{V_1} \times 100\%, \qquad \text{THD}_I = \frac{\sqrt{\sum_{h=2}^{50} I_h^2}}{I_1} \times 100\%$$
> **Total Demand Distortion ($\text{TDD}$)** normalizes the RMS harmonic current against the facility's **maximum demand load current ($I_L$)** (fundamental component, averaged over the peak 15- or 30-minute monthly demands for 12 months at the PCC):
> $$\text{TDD} = \frac{\sqrt{\sum_{h=2}^{50} I_h^2}}{I_L} \times 100\% = \text{THD}_I \left(\frac{I_1}{I_L}\right)$$
> *(IEEE Std 519-2022, Clauses 3 & 5, pp. 15-19)*

Because pulsed rectifier currents concentrate charge transfer into narrow windows, their peak value rises sharply relative to their RMS value. As defined in [[Single-Phase and Balanced Three-Phase AC Circuits, Phasors, and Power Factor]], the **crest factor** (peak factor) is $K_p = I_{\text{peak}} / I_{\text{rms}}$. A pure sine wave has $K_p = \sqrt{2} = 1.414$; industrial VFDs and office SMPS loads exhibit crest factors of $1.8$ to $3.0$. High crest factors cause nuisance trips on peak-sensing electronic circuit breakers and cause older **average-responding** clamp ammeters (calibrated by multiplying rectified average by $1.111$) to under-read true RMS current by $15\%$ to $40\%$. Always use a **true-RMS** meter on non-linear feeders. *(Sankaran, Ch. 4, pp. 75-102)*

![[harm-pq-01-vfd-waveform-spectrum.webp|480]]
*Figure 1.1: (a) Distorted double-humped input current waveform of the 6-pulse VFD in Worked Example 1 compared against its $80\text{ A}$ fundamental sine wave (peak current $160.4\text{ A}$, crest factor $1.88$). (b) Corresponding harmonic current spectrum illustrating why $\text{TDD} = 24.4\%$ is lower than $\text{THD}_I = 36.6\%$ at partial load.*

> [!example] Worked Example 1: Composite RMS Current, Crest Factor, $\text{THD}_I$, and $\text{TDD}$ of a 6-Pulse VFD Feeder
> *(Board-format synthesis based on IEEE Std 519-2022 and Dugan et al. Ch. 5)*
>
> A 6-pulse VFD feeding a chilled-water pump has a 12-month maximum fundamental demand current of $I_L = 120.0\text{ A}$. During partial-load operation, a power quality analyzer records the following RMS phase-current harmonic components: $I_1 = 80.0\text{ A}$, $I_5 = 24.0\text{ A}$, $I_7 = 14.0\text{ A}$, $I_{11} = 7.2\text{ A}$, and $I_{13} = 5.6\text{ A}$, with an instantaneous waveform peak of $I_{\text{peak}} = 160.4\text{ A}$. Calculate (a) the total harmonic current $I_H$ and total true-RMS current $I_{\text{rms}}$, (b) the current Total Harmonic Distortion $\text{THD}_I$, (c) the Total Demand Distortion $\text{TDD}$, and (d) the crest factor $K_p$.
>
> **Basis:** DC component and non-characteristic harmonics are negligible; IEEE Std 519-2022 definitions apply.
>
> **Solution:**
> 1. **Total harmonic current $I_H$ and true-RMS current $I_{\text{rms}}$:**
>    $$I_H = \sqrt{I_5^2 + I_7^2 + I_{11}^2 + I_{13}^2} = \sqrt{(24.0\text{ A})^2 + (14.0\text{ A})^2 + (7.2\text{ A})^2 + (5.6\text{ A})^2}$$
>    $$I_H = \sqrt{576.00 + 196.00 + 51.84 + 31.36}\text{ A} = \sqrt{855.20}\text{ A} = 29.24\text{ A}$$
>    $$I_{\text{rms}} = \sqrt{I_1^2 + I_H^2} = \sqrt{(80.0\text{ A})^2 + (29.24\text{ A})^2} = \sqrt{6400.0 + 855.2}\text{ A} = 85.18\text{ A}$$
> 2. **Current Total Harmonic Distortion ($\text{THD}_I$):**
>    $$\text{THD}_I = \frac{I_H}{I_1} \times 100\% = \frac{29.24\text{ A}}{80.0\text{ A}} \times 100\% = 36.55\%$$
>    *(Quick check: $I_{\text{rms}} = I_1\sqrt{1 + 0.3655^2} = 80.0(1.0647) = 85.18\text{ A}$.)*
> 3. **Total Demand Distortion ($\text{TDD}$):**
>    $$\text{TDD} = \frac{I_H}{I_L} \times 100\% = \frac{29.24\text{ A}}{120.0\text{ A}} \times 100\% = 24.37\%$$
>    *(Notice that $\text{TDD} = \text{THD}_I \times (80.0 / 120.0) = 36.55\% \times 0.6667 = 24.37\%$. At $100\%$ load where $I_1 = I_L = 120\text{ A}$, $\text{TDD}$ would equal $\text{THD}_I$.)*
> 4. **Crest factor ($K_p$):**
>    $$K_p = \frac{I_{\text{peak}}}{I_{\text{rms}}} = \frac{160.4\text{ A}}{85.18\text{ A}} = 1.883$$
>    *(Compare against $1.414$ for a pure sine wave.)*
>
> > [!success] Answer
> > **(a)** $I_H = 29.24\text{ A}$, $I_{\text{rms}} = 85.18\text{ A}$.
> > **(b)** $\text{THD}_I = 36.55\%$.
> > **(c)** $\text{TDD} = 24.37\%$.
> > **(d)** $K_p = 1.883$.

---

## 2. Non-sinusoidal power (IEEE 1459) and true power factor

In [[Single-Phase and Balanced Three-Phase AC Circuits, Phasors, and Power Factor]], active power $P$, reactive power $Q$, and apparent power $S$ formed a flat right triangle ($S = \sqrt{P^2 + Q^2}$), and power factor equaled $\cos\theta$. That two-dimensional geometry holds **only** when both voltage and current are pure sinusoids at the same frequency. When a non-linear load draws harmonic currents from a nearly sinusoidal utility bus, the 2D triangle breaks down.

Integrating instantaneous power $p(t) = v(t)i(t)$ over one fundamental period $T$ reveals why: by trigonometric orthogonality, the product of a fundamental voltage $\sin(\omega_1 t)$ and any harmonic current $\sin(h\omega_1 t + \phi_h)$ with $h \neq 1$ integrates to **zero** over a cycle. Only voltages and currents of the **exact same harmonic order** transfer net average power:
$$P = \sum_{h=1}^{\infty} V_h I_h \cos\theta_h = P_1 + P_H$$
When bus voltage distortion is small ($\text{THD}_V < 5\%$, as required by IEEE 519), harmonic active power $P_H$ is negligible compared to fundamental active power $P_1 = V_1 I_1 \cos\theta_1$. Yet the harmonic currents $I_H$ still travel through the transformer and cables, raising total $I_{\text{rms}}$ and total apparent power $S = V_{\text{rms}} I_{\text{rms}}$. Because $S$ exceeds $\sqrt{P_1^2 + Q_1^2}$, a third orthogonal dimension is needed to account for the extra volt-amperes. *(IEEE Std 1459-2010, pp. 8-14; Dugan et al., Ch. 5, pp. 181-188)*

> [!tip] Quick fact
> - **3D power relation (sinusoidal voltage, distorted current):** $S^2 = P^2 + Q_1^2 + D^2$, where $D = V_1 I_H$ (or $\sqrt{3}\,V_{L1} I_H$ for balanced 3-phase) is **distortion power** in $\text{VAD}$ or $\text{kVAD}$.
> - **True Power Factor factorization:** $\text{PF}_{\text{true}} = \frac{P}{S} = \text{DPF} \times k_d = \cos\theta_1 \times \frac{1}{\sqrt{1 + \text{THD}_I^2}}$ (for sinusoidal voltage).
> - **Capacitor ceiling:** A shunt capacitor can push $\text{DPF} = \cos\theta_1$ all the way to $1.00$, but it **cannot** raise $\text{PF}_{\text{true}}$ above the distortion factor $k_d = 1/\sqrt{1 + \text{THD}_I^2}$.

### IEEE 1459 power decomposition and the 3D power box

Under IEEE Std 1459, total apparent power $S = V_{\text{rms}} I_{\text{rms}}$ is separated into **fundamental apparent power** $S_1$ and **non-fundamental apparent power** $S_N$:
$$S^2 = S_1^2 + S_N^2, \qquad S_1 = \sqrt{P_1^2 + Q_1^2}$$
For the standard industrial case where bus voltage is nearly sinusoidal ($V_{\text{rms}} \approx V_1$, $V_H \approx 0$), non-fundamental apparent power reduces directly to **current distortion power** $D = V_1 I_H$ (single-phase) or $D = \sqrt{3}\,V_{L1} I_H$ (balanced 3-phase), giving the orthogonal 3D power box:
$$S = \sqrt{P_1^2 + Q_1^2 + D^2}$$
When both voltage and current are distorted, $S_N^2 = D_I^2 + D_V^2 + S_H^2$, where $D_I = V_1 I_H$ is current distortion power, $D_V = V_H I_1$ is voltage distortion power, and $S_H = V_H I_H$ is harmonic apparent power. *(IEEE Std 1459-2010, Clause 3.1.2, pp. 10-12)*

### Displacement power factor vs. true power factor

> [!info] Definition: Displacement Power Factor ($\text{DPF}$) and True Power Factor ($\text{PF}_{\text{true}}$)
> **Displacement Power Factor ($\text{DPF}$)** is the cosine of the phase angle $\theta_1$ between the fundamental voltage and fundamental current:
> $$\text{DPF} = \cos\theta_1 = \frac{P_1}{S_1}$$
> **Distortion Factor ($k_d$)** is the ratio of fundamental RMS current to total RMS current:
> $$k_d = \frac{I_1}{I_{\text{rms}}} = \frac{1}{\sqrt{1 + \text{THD}_I^2}}$$
> **True Power Factor ($\text{PF}_{\text{true}}$)** is the ratio of total active power to total apparent power. For sinusoidal voltage:
> $$\text{PF}_{\text{true}} = \frac{P}{S} = \frac{V_1 I_1 \cos\theta_1}{V_1 I_{\text{rms}}} = \text{DPF} \times k_d = \frac{\cos\theta_1}{\sqrt{1 + \text{THD}_I^2}}$$
> *(IEEE Std 1459-2010, p. 13; Sankaran, Ch. 4, pp. 82-86)*

This factorization explains a recurring surprise in industrial plants. A diode-bridge VFD typically exhibits a very high **displacement** power factor ($\text{DPF} \approx 0.95$ to $0.98$ lagging) because the diodes switch in phase with the line voltage peaks. However, if the drive operates without a line reactor at $\text{THD}_I = 80\%$, its distortion factor drops to $k_d = 1/\sqrt{1 + 0.80^2} = 0.781$, which pulls its **true power factor** down to $0.96 \times 0.781 = 0.750$. Utility revenue meters bill on true power factor (or kVA demand), so the plant still pays a power factor penalty. Installing a conventional shunt capacitor bank from [[Single-Phase and Balanced Three-Phase AC Circuits, Phasors, and Power Factor]] does not cure this penalty: at best it raises $\text{DPF}$ to $1.00$, so $\text{PF}_{\text{true}}$ remains capped at $0.781$ while the bank risks harmonic resonance (Section 4). To raise $\text{PF}_{\text{true}}$ past $k_d$, the plant must reduce $\text{THD}_I$ using harmonic mitigation (Section 5).

![[harm-pq-02-power-tetrahedron-pf.webp|480]]
*Figure 2.1: (a) Three-dimensional orthogonal power box for Worked Example 2 ($P = 79.0\text{ kW}$, $Q_1 = 26.0\text{ kVAR}$, $D = 33.3\text{ kVAD}$, $S = 89.5\text{ kVA}$). (b) True power factor vs. $\text{THD}_I$ showing how $k_d = 1/\sqrt{1 + \text{THD}_I^2}$ caps achievable power factor even when a capacitor bank pushes $\text{DPF}$ to $1.00$.*

> [!example] Worked Example 2: Non-Sinusoidal Power Box and True Power Factor Ceiling
> *(Board-format synthesis based on IEEE Std 1459-2010 and Dugan et al. Ch. 5)*
>
> A balanced $480\text{ V}$ (line-to-line), $60\text{ Hz}$ industrial bus with sinusoidal voltage ($\text{THD}_V \approx 0$) feeds a bank of VFDs drawing a fundamental line current of $I_1 = 100.0\text{ A}$ at a displacement power factor of $\text{DPF} = 0.950$ lagging and a current distortion of $\text{THD}_I = 40.0\%$. Calculate (a) harmonic current $I_H$ and total RMS line current $I_{\text{rms}}$, (b) active power $P$, fundamental reactive power $Q_1$, fundamental apparent power $S_1$, distortion power $D$, and total apparent power $S$, and (c) the current true power factor $\text{PF}_{\text{true}}$ and the maximum true power factor achievable using only shunt capacitors (without harmonic filtering).
>
> **Basis:** Balanced 3-phase system with sinusoidal bus voltage ($V_{L,\text{rms}} = V_{L1} = 480\text{ V}$); IEEE sign convention ($Q_1 > 0$ lagging).
>
> **Solution:**
> 1. **Harmonic current and total RMS line current:**
>    $$I_H = \text{THD}_I \times I_1 = (0.400)(100.0\text{ A}) = 40.00\text{ A}$$
>    $$I_{\text{rms}} = \sqrt{I_1^2 + I_H^2} = \sqrt{(100.0\text{ A})^2 + (40.00\text{ A})^2} = 107.70\text{ A}$$
> 2. **Fundamental powers ($P$, $Q_1$, $S_1$), distortion power ($D$), and total apparent power ($S$):**
>    $$\theta_1 = \cos^{-1}(0.950) = 18.19^\circ \implies \sin\theta_1 = 0.3122$$
>    $$P = \sqrt{3}\,V_{L1} I_1 \cos\theta_1 = \sqrt{3}(480\text{ V})(100.0\text{ A})(0.950) = 78{,}982\text{ W} = 78.98\text{ kW}$$
>    $$Q_1 = \sqrt{3}\,V_{L1} I_1 \sin\theta_1 = \sqrt{3}(480\text{ V})(100.0\text{ A})(0.3122) = 25{,}959\text{ VAR} = 25.96\text{ kVAR}$$
>    $$S_1 = \sqrt{3}\,V_{L1} I_1 = \sqrt{3}(480\text{ V})(100.0\text{ A}) = 83{,}138\text{ VA} = 83.14\text{ kVA}$$
>    $$D = \sqrt{3}\,V_{L1} I_H = \sqrt{3}(480\text{ V})(40.00\text{ A}) = 33{,}255\text{ VAD} = 33.26\text{ kVAD}$$
>    $$S = \sqrt{P^2 + Q_1^2 + D^2} = \sqrt{(78.98)^2 + (25.96)^2 + (33.26)^2}\text{ kVA} = 89.54\text{ kVA}$$
>    *(Cross-check: $S = \sqrt{3}\,V_{L1} I_{\text{rms}} = \sqrt{3}(480\text{ V})(107.70\text{ A}) = 89.54\text{ kVA}$.)*
> 3. **Distortion factor, true power factor, and capacitor-only ceiling:**
>    $$k_d = \frac{1}{\sqrt{1 + \text{THD}_I^2}} = \frac{1}{\sqrt{1 + 0.400^2}} = 0.9285$$
>    $$\text{PF}_{\text{true}} = \text{DPF} \times k_d = (0.950)(0.9285) = 0.8821 \quad \left(\text{check: } \frac{78.98\text{ kW}}{89.54\text{ kVA}} = 0.8821\right)$$
>    If a shunt capacitor completely cancels $Q_1 = 25.96\text{ kVAR}$ ($\text{DPF} \to 1.00$), distortion power $D = 33.26\text{ kVAD}$ remains unchanged, capping true power factor at:
>    $$\text{PF}_{\text{true,max}} = (1.00)(0.9285) = 0.9285$$
>
> > [!success] Answer
> > **(a)** $I_H = 40.00\text{ A}$, $I_{\text{rms}} = 107.70\text{ A}$.
> > **(b)** $P = 78.98\text{ kW}$, $Q_1 = 25.96\text{ kVAR}$, $S_1 = 83.14\text{ kVA}$, $D = 33.26\text{ kVAD}$, $S = 89.54\text{ kVA}$.
> > **(c)** $\text{PF}_{\text{true}} = 0.8821$; shunt capacitors alone cannot raise it above $0.9285$.

---

## 3. Three-phase harmonic sequences, triplen neutral currents, and transformer derating

In a balanced 3-phase, 4-wire Wye ($Y$) distribution panel serving linear loads, the three fundamental phase currents sit $120^\circ$ apart and cancel completely in the neutral conductor ($I_N = 0$), as established in [[Single-Phase and Balanced Three-Phase AC Circuits, Phasors, and Power Factor]]. When that same panel serves balanced single-phase non-linear loads (computers, LED lighting, electronic ballasts, and single-phase UPS units), electricians measure neutral currents **larger than the phase currents**, which can overheat neutral buses and melt undersized neutral conductors. Meanwhile, distribution transformers and induction motors on harmonic-heavy buses run well above their nameplate temperature rise even while carrying less than rated kVA. Both failures follow directly from how harmonic order $h$ scales the $120^\circ$ phase shift between phases $a$, $b$, and $c$. *(Dugan et al., Ch. 5, pp. 189-196; IEEE Std C57.110-2018, pp. 12-18)*

> [!tip] Quick fact
> - **Harmonic phase sequences (balanced 3-phase):**
>   - **Positive sequence ($+$, $ABC$, forward torque):** $h = 3k + 1 = 1, 7, 13, 19, \dots$
>   - **Negative sequence ($-$, $ACB$, backward braking torque):** $h = 3k - 1 = 5, 11, 17, 23, \dots$
>   - **Zero sequence ($0$, triplen, in-phase across all phases):** $h = 3k = 3, 9, 15, 21, \dots$
> - **4-wire Wye neutral current (balanced load):** $I_N = 3\sqrt{I_3^2 + I_9^2 + I_{15}^2 + \dots}$, which can reach up to $\sqrt{3} \approx 1.732$ times the phase RMS current.
> - **$\Delta$-$Y$ transformer trap:** Zero-sequence triplen currents from a $Y$-grounded secondary circulate inside the $\Delta$ primary winding and do **not** appear on the upstream 3-wire utility lines, but they add $I^2R$ and eddy-current heat inside the $\Delta$ coils.

### How balanced harmonics rotate in three-phase systems

In a balanced positive-sequence ($ABC$) three-phase system, phase $b$ lags phase $a$ by $120^\circ$ and phase $c$ lags phase $a$ by $240^\circ$ at the fundamental frequency. At harmonic order $h$, the phase shifts multiply by $h$:
$$i_{ah}(t) = \sqrt{2}\,I_h \sin(h\omega_1 t), \qquad i_{bh}(t) = \sqrt{2}\,I_h \sin(h\omega_1 t - h\cdot 120^\circ), \qquad i_{ch}(t) = \sqrt{2}\,I_h \sin(h\omega_1 t - h\cdot 240^\circ)$$
Evaluating $h \cdot 120^\circ \pmod{360^\circ}$ partitions every odd harmonic into three repeating physical behaviors:

| Harmonic orders $h$ | Phase shift ($a \to b \to c$) | Sequence | Physical effect on 3-phase equipment |
| :--- | :--- | :--- | :--- |
| $1, 7, 13, 19, \dots$ ($3k+1$) | $0^\circ, -120^\circ, -240^\circ$ | Positive ($+$) | Forward-rotating air-gap field; adds minor forward torque and rotor heating |
| $5, 11, 17, 23, \dots$ ($3k-1$) | $0^\circ, +120^\circ, -120^\circ$ | Negative ($-$) | Reverse-rotating field; creates braking torque, $6f_1$ rotor currents, and severe rotor heating |
| $3, 9, 15, 21, \dots$ ($3k$) | $0^\circ, 0^\circ, 0^\circ$ | Zero ($0$, triplen) | Identical in phase across $a, b, c$; adds arithmetically ($3\times$) in neutral; trapped in $\Delta$ windings |

Because positive- and negative-sequence harmonics sum to zero at the Wye neutral node, **only triplen harmonics ($h = 3, 9, 15, \dots$)** flow in the neutral of a balanced 4-wire $Y$ system:
$$i_N(t) = i_a(t) + i_b(t) + i_c(t) = 3\left[i_{a3}(t) + i_{a9}(t) + i_{a15}(t) + \dots\right]$$
Taking the RMS value across orthogonal triplen frequencies gives:
$$I_N = 3\sqrt{I_3^2 + I_9^2 + I_{15}^2 + \dots}$$
Whenever the 3rd-harmonic current exceeds $33.3\%$ of the fundamental phase current, neutral current exceeds the fundamental phase current. For non-overlapping single-phase rectifier pulses occupying less than $120^\circ$ per half-cycle, $I_N$ approaches the theoretical upper bound of $\sqrt{3}\,I_{\text{ph,rms}} \approx 1.732\,I_{\text{ph,rms}}$. Modern commercial and industrial codes therefore specify **double-sized ($200\%$ ampacity) neutral conductors** or dedicated neutrals per phase on heavy SMPS panels. *(Dugan et al., Ch. 5, pp. 190-194; Sankaran, Ch. 4, pp. 88-96)*

### Transformer harmonic heating, $F_{\text{HL}}$, and $K$-factor (IEEE C57.110)

Harmonic currents heat transformers and cables far faster than their RMS value alone predicts because of two frequency-dependent mechanisms:
1. **Skin and proximity effects:** Higher-frequency currents crowd toward the outer surface of copper conductors as skin depth $\delta = 1/\sqrt{\pi f \mu \sigma}$ shrinks with $1/\sqrt{h}$ and increases effective AC resistance.
2. **Winding eddy-current losses ($P_{\text{EC}}$):** Leakage magnetic flux cutting across transformer windings induces local eddy currents whose losses scale with the **square of both current and harmonic frequency**:
$$P_{\text{EC}} = P_{\text{EC-R}} \sum_{h=1}^{h_{\max}} h^2 \left(\frac{I_h}{I_R}\right)^2$$
where $P_{\text{EC-R}}$ is the winding eddy-current loss at rated sinusoidal current $I_R$. A $10\%$ current at the $11$th harmonic produces $11^2 \times (0.10)^2 = 1.21$ times as much eddy-current heating as the entire rated fundamental current! *(IEEE Std C57.110-2018, pp. 12-18)*

> [!info] Definition: Harmonic Loss Factor ($F_{\text{HL}}$) and UL/IEEE $K$-Factor
> **Harmonic Loss Factor ($F_{\text{HL}}$)** is the effective multiplier on winding eddy-current losses normalized to the actual RMS load current $I_{\text{rms}} = \sqrt{\sum I_h^2}$:
> $$F_{\text{HL}} = \frac{\sum_{h=1}^{h_{\max}} h^2 I_h^2}{\sum_{h=1}^{h_{\max}} I_h^2} = \frac{\sum_{h=1}^{h_{\max}} h^2 (I_h / I_1)^2}{\sum_{h=1}^{h_{\max}} (I_h / I_1)^2}$$
> **$K$-Factor** (UL 1561 / IEEE C57.110) weights the same $h^2$ sum against the transformer's **rated** RMS current $I_R$:
> $$K = \sum_{h=1}^{h_{\max}} h^2 \left(\frac{I_h}{I_R}\right)^2 = F_{\text{HL}} \left(\frac{I_{\text{rms}}}{I_R}\right)^2$$
> When the transformer runs at full rated RMS current ($I_{\text{rms}} = I_R$), **$K = F_{\text{HL}}$**. Standard $K$-rated transformers are manufactured in ratings of $K\text{-}1$ (linear), $K\text{-}4$, $K\text{-}13$, and $K\text{-}20$, built with transposed small-strand conductors, oversized cores, and $200\%$ neutral terminals. *(IEEE Std C57.110-2018, pp. 12-18)*

For an existing standard dry-type transformer (where other stray losses $P_{\text{OSL-R}} \approx 0$) with rated per-unit winding eddy-current loss $P_{\text{EC-R,pu}}$ (typically $0.05$ to $0.15\text{ pu}$), the maximum permissible per-unit RMS load current without exceeding rated winding hot-spot temperature is:
$$I_{\max,\text{pu}} = \sqrt{\frac{1 + P_{\text{EC-R,pu}}}{1 + F_{\text{HL}}\,P_{\text{EC-R,pu}}}}$$
*(For liquid-filled transformers, other stray losses $P_{\text{OSL-R,pu}}$ scaled by $F_{\text{HL-STR}}$ with exponent $h^{0.8}$ appear in both numerator and denominator and produce a slightly milder derating.)*

### Induction motor harmonic heating and torque ripple

When distorted voltage feeds a 3-phase squirrel-cage induction motor, the $5$th harmonic (negative sequence) creates a magnetic field rotating backwards at $5\times$ synchronous speed, while the $7$th harmonic (positive sequence) rotates forward at $7\times$ synchronous speed. Relative to the rotor spinning near $1\times$ synchronous speed, both the $5$th and $7$th harmonics cut the rotor bars at $6 f_1$ ($360\text{ Hz}$ on a $60\text{ Hz}$ grid), inducing deep-bar skin-effect copper losses and a **$6 f_1$ pulsating shaft torque** that excites mechanical vibration and bearing noise. NEMA MG 1 specifies motor derating whenever the Harmonic Voltage Factor ($\text{HVF} = \sqrt{\sum_{h=5,7,11,\dots} V_{h,\text{pu}}^2 / h}$) exceeds $0.02$. *(Dugan et al., Ch. 5, pp. 167-215)*

![[harm-pq-03-triplen-neutral-kfactor.webp|480]]
*Figure 3.1: (a) Identical in-phase 3rd-harmonic phase currents ($45\text{ A}$ RMS each) summing constructively to $135\text{ A}$ RMS in a balanced 4-wire Wye neutral (Worked Example 3). (b) IEEE C57.110 dry-type transformer derating curves vs. $F_{\text{HL}}$ for three eddy-current loss levels (Worked Example 3 is marked at $F_{\text{HL}} = 5.18$ and $I_{\max} = 85.1\%$).*

> [!example] Worked Example 3: Balanced 4-Wire Neutral Overloading and IEEE C57.110 Transformer Derating
> *(Board-format synthesis based on IEEE Std C57.110-2018 and Dugan et al. Ch. 5)*
>
> A balanced 3-phase, 4-wire $400Y/230\text{ V}$ distribution feeder supplied by a standard $100\text{ kVA}$ dry-type transformer ($P_{\text{EC-R,pu}} = 0.10\text{ pu}$) carries the following identical RMS harmonic current spectrum in each phase: $I_1 = 100.0\text{ A}$, $I_3 = 45.0\text{ A}$, $I_5 = 25.0\text{ A}$, $I_7 = 15.0\text{ A}$, $I_9 = 10.0\text{ A}$, and $I_{11} = 6.0\text{ A}$. Calculate (a) the total RMS phase current $I_{\text{ph,rms}}$ and the neutral current $I_N$ (plus the ratio $I_N / I_{\text{ph,rms}}$), (b) the Harmonic Loss Factor $F_{\text{HL}}$, and (c) the transformer's derated current percentage $I_{\max,\text{pu}}$ and maximum permissible kVA under this load profile.
>
> **Basis:** Balanced 3-phase load (only triplen orders $h = 3, 9$ enter the neutral); dry-type transformer with $P_{\text{OSL-R}} = 0$.
>
> **Solution:**
> 1. **Phase RMS current and neutral current:**
>    $$I_{\text{ph,rms}} = \sqrt{100.0^2 + 45.0^2 + 25.0^2 + 15.0^2 + 10.0^2 + 6.0^2}\text{ A}$$
>    $$I_{\text{ph,rms}} = \sqrt{10{,}000 + 2025 + 625 + 225 + 100 + 36}\text{ A} = \sqrt{13{,}011}\text{ A} = 114.07\text{ A}$$
>    Only the triplen harmonics ($h = 3$ and $h = 9$) add in the neutral:
>    $$I_N = 3\sqrt{I_3^2 + I_9^2} = 3\sqrt{(45.0\text{ A})^2 + (10.0\text{ A})^2} = 3\sqrt{2125}\text{ A} = 138.29\text{ A}$$
>    $$\frac{I_N}{I_{\text{ph,rms}}} = \frac{138.29\text{ A}}{114.07\text{ A}} = 1.212 \quad (121.2\%\text{ of phase current})$$
> 2. **Harmonic Loss Factor ($F_{\text{HL}}$):**
>    $$\sum h^2 I_h^2 = 1^2(100.0)^2 + 3^2(45.0)^2 + 5^2(25.0)^2 + 7^2(15.0)^2 + 9^2(10.0)^2 + 11^2(6.0)^2$$
>    $$\sum h^2 I_h^2 = 10{,}000 + 18{,}225 + 15{,}625 + 11{,}025 + 8{,}100 + 4{,}356 = 67{,}331\text{ A}^2$$
>    $$F_{\text{HL}} = \frac{\sum h^2 I_h^2}{\sum I_h^2} = \frac{67{,}331\text{ A}^2}{13{,}011\text{ A}^2} = 5.175$$
>    *(Notice how $I_9 = 10\text{ A}$ and $I_{11} = 6\text{ A}$, tiny in RMS amps, contribute $12{,}456\text{ A}^2$ to the eddy-current numerator because of the $h^2$ weight.)*
> 3. **Transformer derating ($P_{\text{EC-R,pu}} = 0.10$):**
>    $$I_{\max,\text{pu}} = \sqrt{\frac{1 + 0.10}{1 + (5.175)(0.10)}} = \sqrt{\frac{1.10}{1.5175}} = 0.8514 \quad (85.14\%\text{ of rated current})$$
>    $$S_{\text{derated}} = (100\text{ kVA})(0.8514) = 85.14\text{ kVA}$$
>    *(At $400\text{ V}$, rated current is $I_R = 144.34\text{ A}$, so the maximum safe RMS phase current is $0.8514 \times 144.34 = 122.9\text{ A}$. The current load of $114.07\text{ A}$ is still below the derated ceiling, with an operating $K$-factor of $5.175 \times (114.07/144.34)^2 = 3.23$, so a $K\text{-}4$ or $K\text{-}13$ transformer is appropriate if load grows to $100\text{ kVA}$.)*
>
> > [!success] Answer
> > **(a)** $I_{\text{ph,rms}} = 114.07\text{ A}$, $I_N = 138.29\text{ A}$ ($121.2\%$ of phase current).
> > **(b)** $F_{\text{HL}} = 5.175$.
> > **(c)** $I_{\max,\text{pu}} = 85.14\%$, $S_{\text{derated}} = 85.14\text{ kVA}$.

---

## 4. Power quality disturbances (IEEE 1159), IEEE 519-2022 limits, and harmonic resonance

Harmonics are steady-state waveform distortions, but industrial equipment trips more often from brief voltage disturbances lasting milliseconds to a few seconds. A lightning strike or a short circuit two feeders away on the utility network drops the plant bus voltage to $65\%$ for $0.2\text{ s}$; magnetic motor contactors drop out and VFDs trip on DC-bus undervoltage, halting an entire production line even though the power never went completely out. Conversely, installing a standard power-factor capacitor bank from [[Single-Phase and Balanced Three-Phase AC Circuits, Phasors, and Power Factor]] on a VFD bus can create a parallel $LC$ resonant circuit with the plant transformer, amplifying a modest $5$th or $7$th harmonic current into destructive bus voltages and blown capacitor fuses. *(IEEE Std 1159-2019, p. 14; IEEE Std 519-2022, pp. 17-19; Dugan et al., Ch. 2 & 5, pp. 13-32, 198-206)*

> [!tip] Quick fact
> - **Voltage sag (dip) vs. undervoltage (IEEE 1159):** A **sag** drops RMS voltage to $0.1\text{–}0.9\text{ pu}$ for **$0.5\text{ cycles to } 1\text{ minute}$**; a drop below $0.9\text{ pu}$ lasting **$> 1\text{ minute}$** is a long-duration **undervoltage**.
> - **IEEE 519-2022 PCC voltage THD limits:** $\le 1.0\text{ kV}$: **$8.0\%$** ($5.0\%$ individual); $1\text{ kV} < V \le 69\text{ kV}$: **$5.0\%$** ($3.0\%$ individual). The Philippine Distribution Code adopts the $5.0\%$ $\text{THD}_V$ benchmark at MV distribution PCCs.
> - **Parallel resonance shortcut:** $h_r = \sqrt{\frac{\text{kVA}_{\text{sc}}}{\text{kVAR}_C}} = \sqrt{\frac{\text{kVA}_{\text{tx}}}{Z_{\text{pu}} \cdot \text{kVAR}_C}}$. If $h_r$ lands near $5, 7, 11$, or $13$, do **not** install an unfiltered capacitor bank.

### IEEE Std 1159-2019 power quality disturbance categories

IEEE Std 1159-2019 classifies electromagnetic power quality phenomena by duration and magnitude so plant engineers can diagnose root causes from power-quality recorder logs:

| Category | Sub-category | Typical duration | Typical magnitude | Common industrial cause |
| :--- | :--- | :--- | :--- | :--- |
| **Transients** | Impulsive | $< 50\text{ ns}$ to $> 1\text{ ms}$ | High peak spike | Lightning strikes, electrostatic discharge |
| **Transients** | Oscillatory | $5\ \mu\text{s}$ to $50\text{ ms}$ | $0\text{–}4\text{ pu}$ (up to $8\text{ pu}$) | Utility capacitor-bank switching, cable energization |
| **Short-duration RMS** | Sag (dip) | $0.5\text{ cycles}$ to $1\text{ min}$ | $0.1\text{–}0.9\text{ pu}$ | Remote utility faults, direct-on-line large motor starting |
| **Short-duration RMS** | Swell | $0.5\text{ cycles}$ to $1\text{ min}$ | $1.1\text{–}1.8\text{ pu}$ | Single-line-to-ground faults on unfaulted phases, large load rejection |
| **Short-duration RMS** | Interruption | $0.5\text{ cycles}$ to $1\text{ min}$ | $< 0.1\text{ pu}$ | Recloser operation, fuse clearing |
| **Long-duration RMS** | Under- / Overvoltage | $> 1\text{ min}$ | $0.8\text{–}0.9\text{ pu}$ / $1.1\text{–}1.2\text{ pu}$ | Feeder overloading, wrong transformer tap setting |
| **Long-duration RMS** | Sustained interruption | $> 1\text{ min}$ | $0.0\text{ pu}$ | Permanent feeder fault, utility outage |
| **Voltage unbalance** | Steady-state | Steady-state | $0.5\%\text{–}2\%$ limit | Unequal single-phase loading, blown fuse on 1-ph bank |
| **Waveform distortion** | Harmonics / Notching | Steady-state | $\text{THD}_V < 5\%\text{–}8\%$ | VFDs, rectifiers, arc furnaces, SCR commutation |
| **Voltage fluctuations** | Flicker | Intermittent | $< 7\%$ ($\Delta V/V$) | Arc furnaces, spot welders, reciprocating compressors |

> [!info] Definition: Voltage Unbalance (NEMA / IEEE Convention)
> **Percent Voltage Unbalance** is the maximum deviation of any line-to-line voltage from the three-phase average, divided by that average:
> $$\text{Unbalance } (\%) = \frac{\max(|V_{ab} - V_{\text{avg}}|, |V_{bc} - V_{\text{avg}}|, |V_{ca} - V_{\text{avg}}|)}{V_{\text{avg}}} \times 100\%$$
> Because an induction motor's negative-sequence impedance is only about $1/6$ to $1/8$ of its positive-sequence impedance, a $2\%$ voltage unbalance can produce $12\%$ to $16\%$ current unbalance and an $8\%$ temperature rise. NEMA MG 1 requires motor derating above $1\%$ unbalance and prohibits operation above $5\%$. *(Dugan et al., Ch. 2, pp. 26-29)*

To evaluate whether sensitive controllers, PLCs, and VFD electronics will ride through a voltage sag or swell without tripping, engineers plot measured events against the **ITIC (formerly CBEMA) curve**, which defines the voltage-duration envelope tolerated by standard $120\text{ V}/60\text{ Hz}$ IT and control hardware (for example, $0\text{ V}$ for up to $20\text{ ms}$, $70\%$ voltage for up to $0.5\text{ s}$, and steady-state operation within $\pm 10\%$).

### IEEE Std 519-2022 harmonic limits at the Point of Common Coupling (PCC)

IEEE Std 519-2022 splits harmonic control at the **Point of Common Coupling (PCC)**, the metering point where the utility connects to the customer and can serve neighboring customers (not at the terminals of an individual VFD inside the plant):
- **Utility responsibility:** Keep bus voltage distortion below Table 1 limits.
- **Customer responsibility:** Keep injected harmonic currents (measured as **TDD**, percentage of maximum demand current $I_L$) below Table 2 limits, which tighten as the supply becomes weaker (lower **Short-Circuit Ratio** $I_{\text{SC}} / I_L$).

**IEEE Std 519-2022 Table 1: Voltage distortion limits at PCC** *(unchanged from 2014)*

| Bus voltage $V$ at PCC | Individual harmonic limit (%) | Total Harmonic Distortion $\text{THD}_V$ (%) |
| :--- | :---: | :---: |
| $V \le 1.0\text{ kV}$ | $5.0$ | $8.0$ |
| $1\text{ kV} < V \le 69\text{ kV}$ | $3.0$ | $5.0$ |
| $69\text{ kV} < V \le 161\text{ kV}$ | $1.5$ | $2.5$ |
| $V > 161\text{ kV}$ | $1.0$ | $1.5$ |

**IEEE Std 519-2022 Table 2: Current distortion limits for systems rated $120\text{ V}$ through $69\text{ kV}$ (% of $I_L$)**

| Short-Circuit Ratio $I_{\text{SC}} / I_L$ | $3 \le h < 11$ | $11 \le h < 17$ | $17 \le h < 23$ | $23 \le h < 35$ | $35 \le h \le 50$ | **TDD Limit (%)** |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| $< 20$ (weak grid / generators) | $4.0$ | $2.0$ | $1.5$ | $0.6$ | $0.3$ | **$5.0$** |
| $20 < 50$ | $7.0$ | $3.5$ | $2.5$ | $1.0$ | $0.5$ | **$8.0$** |
| $50 < 100$ | $10.0$ | $4.5$ | $4.0$ | $1.5$ | $0.7$ | **$12.0$** |
| $100 < 1000$ | $12.0$ | $5.5$ | $5.0$ | $2.0$ | $1.0$ | **$15.0$** |
| $> 1000$ (very stiff grid) | $15.0$ | $7.0$ | $6.0$ | $2.5$ | $1.4$ | **$20.0$** |

*Note on IEEE 519-2022 update:* Under the 2014 edition, all even harmonics were restricted to $25\%$ of the odd-harmonic limits above. IEEE Std 519-2022 relaxed even harmonics for $h \le 6$ ($h = 2, 4, 6$) to **$50\%$** of the table values and even harmonics above $h = 6$ to **$100\%$** of the table values, while keeping all DC-offset-producing distortions prohibited. *(IEEE Std 519-2022, Table 2, p. 19)*

### Parallel harmonic resonance with PF capacitor banks

From the perspective of a non-linear load injecting harmonic current $I_h$ into a plant bus, the upstream supply transformer (inductive reactance $X_s$ at $f_1$) sits **in parallel** with any shunt PF capacitor bank (capacitive reactance $X_C$ at $f_1$). At harmonic order $h$, inductive reactance scales up to $h X_s$ while capacitive reactance drops to $X_C / h$. Parallel resonance occurs at the exact harmonic order $h_r$ where $h_r X_s = X_C / h_r$, as in the parallel tank circuit of [[Single-Phase and Balanced Three-Phase AC Circuits, Phasors, and Power Factor]]:
$$h_r = \sqrt{\frac{X_C}{X_s}} = \sqrt{\frac{V_L^2 / Q_C}{V_L^2 / S_{\text{sc}}}} = \sqrt{\frac{S_{\text{sc}}}{Q_C}} = \sqrt{\frac{\text{kVA}_{\text{sc}}}{\text{kVAR}_C}}$$
When the supply transformer dominates the upstream short-circuit impedance, $\text{kVA}_{\text{sc}} \approx \text{kVA}_{\text{tx}} / Z_{\text{pu}}$ (where $Z_{\text{pu}} = \%Z_{\text{tx}} / 100$). At $h = h_r$, the bus impedance $|Z_{\text{bus}}(h_r)|$ spikes sharply (limited only by small resistive damping on the bus). If $h_r$ falls near a characteristic VFD harmonic ($5, 7, 11$, or $13$), even a modest harmonic current $I_h$ multiplies into a huge harmonic voltage $V_h = I_h |Z_{\text{bus}}(h_r)|$ and circulates destructive currents between the transformer and the capacitor bank. *(Dugan et al., Ch. 5, pp. 167-215)*

![[harm-pq-04-parallel-resonance-impedance.webp|480]]
*Figure 4.1: (a) Bus impedance magnitude $|Z_{\text{bus}}(h)|$ for Worked Example 4 showing a severe parallel resonance spike right at the $7$th harmonic ($h_r = 7.07$) with an unfiltered $400\text{ kVAR}$ bank, contrasted against the flat response of a $7\%$ detuned bank. (b) IEEE 519-2022 current TDD limits across short-circuit ratios; Worked Example 4's $8.65\%$ TDD sits above its $8.0\%$ limit.*

> [!example] Worked Example 4: Parallel Harmonic Resonance and IEEE 519-2022 Compliance Check
> *(Board-format synthesis based on IEEE Std 519-2022 and Dugan et al. Ch. 5)*
>
> An industrial plant is supplied by a $1000\text{ kVA}$, $13.8\text{ kV}/480\text{ V}$ transformer with $\%Z = 5.0\%$ (neglect upstream utility impedance). The plant's maximum fundamental demand current at the $480\text{ V}$ PCC is $I_L = 960\text{ A}$.
> **(a)** The maintenance team proposes installing an unfiltered $400\text{ kVAR}$ shunt capacitor bank on the $480\text{ V}$ bus. Calculate the available short-circuit capacity $S_{\text{sc}}$, the parallel resonant harmonic order $h_r$, and the resonant frequency $f_r$ (on a $60\text{ Hz}$ grid). Is this bank safe on a 6-pulse VFD bus?
> **(b)** Harmonic measurements at the $480\text{ V}$ PCC show $I_5 = 62.0\text{ A}$, $I_7 = 48.0\text{ A}$, $I_{11} = 22.0\text{ A}$, and $I_{13} = 16.0\text{ A}$. Determine the short-circuit ratio $I_{\text{SC}}/I_L$, the individual harmonic percentages, and the $\text{TDD}$, and check compliance with IEEE Std 519-2022.
>
> **Basis:** Balanced 3-phase $480\text{ V}$, $60\text{ Hz}$ system; transformer impedance dominates $S_{\text{sc}}$.
>
> **Solution (a):**
> 1. **Available short-circuit capacity:**
>    $$S_{\text{sc}} = \frac{S_{\text{tx}}}{Z_{\text{pu}}} = \frac{1000\text{ kVA}}{0.050} = 20{,}000\text{ kVA}$$
> 2. **Parallel resonant order and frequency:**
>    $$h_r = \sqrt{\frac{S_{\text{sc}}}{Q_C}} = \sqrt{\frac{20{,}000\text{ kVA}}{400\text{ kVAR}}} = \sqrt{50} = 7.071$$
>    $$f_r = h_r f_1 = (7.071)(60\text{ Hz}) = 424.3\text{ Hz}$$
>    Because $h_r = 7.07$ sits directly on top of the **7th characteristic harmonic** of 6-pulse VFDs, an unfiltered $400\text{ kVAR}$ bank is **unsafe** and will trigger severe 7th-harmonic voltage amplification and capacitor failure.
>
> **Solution (b):**
> 1. **Short-circuit current and Short-Circuit Ratio ($I_{\text{SC}}/I_L$):**
>    $$I_{\text{SC}} = \frac{S_{\text{sc}}}{\sqrt{3}\,V_L} = \frac{20{,}000{,}000\text{ VA}}{\sqrt{3}(480\text{ V})} = 24{,}056\text{ A}$$
>    $$\frac{I_{\text{SC}}}{I_L} = \frac{24{,}056\text{ A}}{960\text{ A}} = 25.06$$
>    This falls in the $20 \le I_{\text{SC}}/I_L < 50$ bracket of IEEE 519-2022 Table 2, which sets limits of $7.0\%$ for $3 \le h < 11$, $3.5\%$ for $11 \le h < 17$, and **$8.0\%$ for TDD**.
> 2. **Individual harmonic percentages and TDD (normalized to $I_L = 960\text{ A}$):**
>    $$\frac{I_5}{I_L} = \frac{62.0}{960} = 6.46\%\ (\le 7.0\%,\text{ pass}), \qquad \frac{I_7}{I_L} = \frac{48.0}{960} = 5.00\%\ (\le 7.0\%,\text{ pass})$$
>    $$\frac{I_{11}}{I_L} = \frac{22.0}{960} = 2.29\%\ (\le 3.5\%,\text{ pass}), \qquad \frac{I_{13}}{I_L} = \frac{16.0}{960} = 1.67\%\ (\le 3.5\%,\text{ pass})$$
>    $$I_H = \sqrt{62.0^2 + 48.0^2 + 22.0^2 + 16.0^2}\text{ A} = \sqrt{6888}\text{ A} = 82.99\text{ A}$$
>    $$\text{TDD} = \frac{I_H}{I_L} \times 100\% = \frac{82.99\text{ A}}{960\text{ A}} \times 100\% = 8.65\%$$
>    Even though every individual harmonic passes its row limit, $\text{TDD} = 8.65\%$ exceeds the $8.0\%$ limit, so the plant **fails IEEE 519-2022 compliance** and requires harmonic mitigation.
>
> > [!success] Answer
> > **(a)** $S_{\text{sc}} = 20{,}000\text{ kVA}$, $h_r = 7.07$ ($f_r = 424.3\text{ Hz}$); **unsafe** (resonates with 7th harmonic).
> > **(b)** $I_{\text{SC}}/I_L = 25.06$ (TDD limit $8.0\%$); individual orders pass, but $\text{TDD} = 8.65\%$ **fails** IEEE 519-2022.

---

## 5. Harmonic mitigation and industrial power quality engineering

Once a plant audit flags high $\text{TDD}$, transformer overheating, or capacitor resonance, the engineer selects mitigation hardware based on cost, bus voltage, and how much harmonic current must be removed. Rather than treating every drive with an expensive active filter, industrial facilities combine impedance shaping at individual drives, detuned reactive compensation on the main bus, and phase-shifting or active filtering on high-horsepower chillers and pumps. *(Dugan et al., Ch. 5, pp. 190-194; Sankaran, Ch. 4, pp. 88-96)*

> [!tip] Quick fact
> - **AC line reactor ($3\%$ to $5\%$ impedance):** The cheapest first defense on a 6-pulse VFD. It broadens the diode conduction pulse, cuts $\text{THD}_I$ roughly in half (from $\sim 80\%$ down to $35\%\text{–}45\%$), and shields the drive from capacitor-switching transients.
> - **Detuned capacitor bank ($p = X_L / X_C$):** Adding a $7\%$ series reactor tunes the bank to $h_{\text{tune}} = 1/\sqrt{0.07} = 3.78$ ($227\text{ Hz}$ at $60\text{ Hz}$), making the branch purely **inductive** at $h = 5, 7, 11, 13$ so parallel resonance with the transformer becomes physically impossible.
> - **Capacitor voltage rise in a detuned bank:** Because the series inductor and capacitor voltages oppose each other at $f_1$, the capacitor sees a higher operating voltage $V_{\text{cap}} = \frac{V_{\text{sys}}}{1 - p}$ (for $480\text{ V}$ and $p = 7\%$, $V_{\text{cap}} = 516.1\text{ V}$, so $525\text{ V}$-rated capacitor cans are needed).

### Five industrial mitigation strategies compared

1. **AC line reactors ($3\%$–$5\%$) and DC-link chokes:** Adding inductance in series with a 6-pulse rectifier slows $di/dt$, widens the current pulse, and reduces peak current and $\text{THD}_I$ from $\sim 80\%$ down to $\sim 35\%\text{–}40\%$ while causing only a $1\%\text{–}2\%$ fundamental voltage drop.
2. **Detuned capacitor banks ($p = 5.67\%, 7\%$, or $14\%$):** Placing a series reactor with fundamental reactance $X_L = p X_C$ ahead of the PF capacitor bank creates a series resonant frequency at:
   $$h_{\text{tune}} = \frac{1}{\sqrt{p}}, \qquad f_{\text{tune}} = \frac{f_1}{\sqrt{p}}$$
   Above $f_{\text{tune}}$, the branch reactance $h X_L - X_C / h$ is strictly positive (inductive). A $7\%$ reactor ($h_{\text{tune}} = 3.78$) sits safely below the $5$th harmonic and above the $3$rd; on panels with heavy $3$rd-harmonic currents, engineers select a $14\%$ reactor ($h_{\text{tune}} = 2.67$) so the bank stays inductive even at the $3$rd harmonic.
3. **Tuned passive $LC$ notch filters:** A series $LC$ shunt branch tuned just below a dominant harmonic (typically $h_{\text{tune}} = 4.7$ for a $5$th-harmonic trap, allowing for capacitor aging and manufacturing tolerances) provides a near-zero impedance sink for that harmonic while still delivering leading kVAR at $f_1$. Engineers must check that the passive filter does not absorb background harmonics from the utility grid and overload.
4. **Multi-pulse rectifiers (12-pulse and 18-pulse):** Feeding two matched 6-pulse bridges through a three-winding phase-shifting transformer ($\Delta$-$Y$ and $\Delta$-$\Delta$ secondaries shifted by $30^\circ$) puts the $5$th and $7$th harmonics $180^\circ$ out of phase on the primary side so they cancel and lower $\text{THD}_I$ to $10\%\text{–}15\%$. An 18-pulse topology ($20^\circ$ phase shifts) cancels up through the $13$th harmonic and achieves $\text{THD}_I \approx 5\%\text{–}7\%$.
5. **Active Harmonic Filters (AHF) and Active Front End (AFE) drives:** Power-electronic IGBT inverters sample the distorted load current via current transformers and inject equal-and-opposite harmonic currents ($-I_h$) within milliseconds. Because an AHF is a controlled current source rather than a passive capacitor, it cannot resonate with the utility grid and holds $\text{TDD} < 5\%$ across varying loads.

| Mitigation method | Typical full-load $\text{THD}_I$ | Resonance risk | Relative cost | Best industrial fit |
| :--- | :---: | :--- | :---: | :--- |
| $3\%$–$5\%$ AC line reactor | $35\%\text{–}45\%$ | None | Low | Small/medium VFDs, transient protection |
| $7\%$ Detuned capacitor bank | Prevents amplification | Eliminates $h \ge 5$ resonance | Low–Medium | Any PF correction bank on a VFD bus |
| Tuned passive $LC$ trap ($h = 4.7$) | $8\%\text{–}15\%$ | Must check upstream grid | Medium | Large constant-load 6-pulse drives |
| 12-pulse / 18-pulse VFD | $10\%\text{–}15\%$ / $5\%\text{–}7\%$ | None | Medium–High | Large chillers, fans, and pumps ($> 100\text{ hp}$) |
| Active Harmonic Filter / AFE | $< 5\%$ | None | High | Strict IEEE 519 compliance, variable mixed loads |

### Sizing equations for a detuned capacitor bank

To deliver a target **effective** three-phase reactive power $Q_{\text{eff}}$ at bus line-to-line voltage $V_{\text{sys}}$ and fundamental frequency $\omega_1 = 2\pi f_1$ with detuning factor $p = X_L / X_C$:
1. **Net fundamental capacitive reactance per equivalent-Wye phase:**
   $$X_{\text{net}} = X_C - X_L = X_C(1 - p) = \frac{V_{\text{sys}}^2}{Q_{\text{eff}}}$$
2. **Individual capacitor and reactor reactances:**
   $$X_C = \frac{X_{\text{net}}}{1 - p}, \qquad X_L = p X_C$$
   From which $C_Y = \frac{1}{\omega_1 X_C}$ (or $C_\Delta = C_Y / 3$ if the capacitors are wired in Delta) and $L = \frac{X_L}{\omega_1}$.
3. **Continuous operating voltage across the capacitor cans:**
   $$V_{\text{cap}} = \frac{V_{\text{sys}}}{1 - p}$$
   Because the capacitor operates above $V_{\text{sys}}$, its rated voltage must be chosen above $V_{\text{cap}}$ (for example, $525\text{ V}$ or $600\text{ V}$ cans on a $480\text{ V}$ bus), and its actual reactive power at $V_{\text{cap}}$ is $Q_{C,\text{op}} = Q_{\text{eff}} / (1 - p)$.

![[harm-pq-05-mitigation-detuned-filter.webp|480]]
*Figure 5.1: (a) Per-phase branch impedance $|Z(h)|$ for Worked Example 5's $7\%$ detuned bank ($h_{\text{tune}} = 3.78$, inductive at the $5$th harmonic) compared against a $5$th-harmonic passive trap ($h_{\text{tune}} = 4.70$). (b) Typical full-load $\text{THD}_I$ across industrial VFD mitigation technologies relative to IEEE 519-2022 TDD targets.*

> [!example] Worked Example 5: Sizing a $7\%$ Detuned Capacitor Bank on a $480\text{ V}$, $60\text{ Hz}$ Bus
> *(Board-format synthesis based on IEEE Std 519-2022 and Dugan et al. Ch. 5)*
>
> Design a 3-phase, $7\%$ detuned capacitor bank ($p = 0.07$) to deliver an effective reactive compensation of $Q_{\text{eff}} = 300\text{ kVAR}$ on a $480\text{ V}$ (line-to-line), $60\text{ Hz}$ industrial bus. Calculate (a) the series tuning harmonic order $h_{\text{tune}}$ and frequency $f_{\text{tune}}$, (b) the required per-phase reactances $X_C$ and $X_L$ (equivalent-Wye basis), inductance $L$, and capacitance ($C_Y$ and $C_\Delta$), and (c) the continuous line-to-line operating voltage $V_{\text{cap}}$ across the capacitor bank and the required capacitor nameplate kVAR if standard $525\text{ V}$-rated cans are selected.
>
> **Basis:** Balanced 3-phase $480\text{ V}$, $60\text{ Hz}$ bus ($\omega_1 = 2\pi(60) = 376.99\text{ rad/s}$); neglect reactor winding resistance.
>
> **Solution:**
> 1. **Tuning harmonic order and frequency:**
>    $$h_{\text{tune}} = \frac{1}{\sqrt{p}} = \frac{1}{\sqrt{0.07}} = 3.780$$
>    $$f_{\text{tune}} = h_{\text{tune}} f_1 = (3.780)(60\text{ Hz}) = 226.8\text{ Hz}$$
>    *(Safely below the $5$th harmonic at $300\text{ Hz}$ and above the $3$rd harmonic at $180\text{ Hz}$.)*
> 2. **Per-phase reactances, capacitance, and inductance:**
>    $$X_{\text{net}} = \frac{V_{\text{sys}}^2}{Q_{\text{eff}}} = \frac{(480\text{ V})^2}{300{,}000\text{ VAR}} = 0.7680\ \Omega$$
>    $$X_C = \frac{X_{\text{net}}}{1 - p} = \frac{0.7680\ \Omega}{1 - 0.07} = 0.8258\ \Omega$$
>    $$X_L = p X_C = (0.07)(0.8258\ \Omega) = 0.05781\ \Omega$$
>    $$C_Y = \frac{1}{\omega_1 X_C} = \frac{1}{(376.99\text{ rad/s})(0.8258\ \Omega)} = 3.212 \times 10^{-3}\text{ F} = 3212\ \mu\text{F}$$
>    $$C_\Delta = \frac{C_Y}{3} = \frac{3212\ \mu\text{F}}{3} = 1071\ \mu\text{F}$$
>    $$L = \frac{X_L}{\omega_1} = \frac{0.05781\ \Omega}{376.99\text{ rad/s}} = 1.533 \times 10^{-4}\text{ H} = 0.153\text{ mH}$$
> 3. **Capacitor operating voltage and nameplate kVAR rating at $525\text{ V}$:**
>    $$V_{\text{cap}} = \frac{V_{\text{sys}}}{1 - p} = \frac{480\text{ V}}{0.93} = 516.1\text{ V}$$
>    Because $516.1\text{ V}$ exceeds a standard $480\text{ V}$ rating, $525\text{ V}$-rated capacitor cans are required. At $V_{\text{cap}} = 516.1\text{ V}$, the capacitors supply $Q_{C,\text{op}} = 300\text{ kVAR} / 0.93 = 322.6\text{ kVAR}$ (while the reactor absorbs $22.6\text{ kVAR}$ for a net output of $300.0\text{ kVAR}$). Scaling that same capacitance $C$ to its $525\text{ V}$ nameplate rating gives:
>    $$Q_{C,\text{rated}} = \frac{(525\text{ V})^2}{X_C} = \frac{275{,}625\text{ V}^2}{0.8258\ \Omega} = 333{,}764\text{ VAR} = 333.8\text{ kVAR}$$
>
> > [!success] Answer
> > **(a)** $h_{\text{tune}} = 3.78$, $f_{\text{tune}} = 226.8\text{ Hz}$.
> > **(b)** $X_C = 0.8258\ \Omega$, $X_L = 0.0578\ \Omega$; $C_Y = 3212\ \mu\text{F}$ ($C_\Delta = 1071\ \mu\text{F}$), $L = 0.153\text{ mH}$.
> > **(c)** $V_{\text{cap}} = 516.1\text{ V}$; select $525\text{ V}$-rated capacitors with a $333.8\text{ kVAR}$ nameplate rating.

---

## 6. Self-checks

> [!question]- Self-Check 1: True-RMS Current and $\text{THD}_I$
> A VFD feeder carries a fundamental current $I_1 = 50.0\text{ A}$, a $5$th harmonic $I_5 = 15.0\text{ A}$, and a $7$th harmonic $I_7 = 10.0\text{ A}$. Compute $I_H$, $I_{\text{rms}}$, and $\text{THD}_I$.
>
> > [!success]- Answer
> > $$I_H = \sqrt{(15.0\text{ A})^2 + (10.0\text{ A})^2} = 18.03\text{ A}$$
> > $$I_{\text{rms}} = \sqrt{(50.0\text{ A})^2 + (18.03\text{ A})^2} = 53.15\text{ A}$$
> > $$\text{THD}_I = \frac{18.03\text{ A}}{50.0\text{ A}} \times 100\% = 36.06\%$$

> [!question]- Self-Check 2: True Power Factor Under Distortion
> A rectifier load on a sinusoidal bus has $\text{DPF} = 0.96$ lagging and $\text{THD}_I = 50\%$. Find its distortion factor $k_d$ and true power factor $\text{PF}_{\text{true}}$.
>
> > [!success]- Answer
> > $$k_d = \frac{1}{\sqrt{1 + 0.50^2}} = \frac{1}{\sqrt{1.25}} = 0.8944$$
> > $$\text{PF}_{\text{true}} = (0.96)(0.8944) = 0.8587$$

> [!question]- Self-Check 3: 12-Pulse Characteristic Harmonics
> Which lowest four characteristic harmonic orders are produced by an ideal 12-pulse VFD, and which orders of a 6-pulse drive are cancelled?
>
> > [!success]- Answer
> > Using $h = kp \pm 1$ with $p = 12$ gives **$h = 11, 13, 23, 25$** (for $k = 1, 2$). The $5$th, $7$th, $17$th, and $19$th harmonics of a 6-pulse drive are cancelled by the $30^\circ$ phase-shifting transformer.

> [!question]- Self-Check 4: Balanced 4-Wire Wye Neutral Current
> Each phase of a balanced 3-phase, 4-wire lighting panel draws $I_1 = 60.0\text{ A}$, $I_3 = 30.0\text{ A}$, and $I_5 = 12.0\text{ A}$. Find the phase RMS current $I_{\text{ph}}$ and neutral current $I_N$.
>
> > [!success]- Answer
> > $$I_{\text{ph}} = \sqrt{60.0^2 + 30.0^2 + 12.0^2}\text{ A} = 68.15\text{ A}$$
> > Only the 3rd harmonic is triplen, so $I_N = 3 I_3 = 3(30.0\text{ A}) = 90.0\text{ A}$ ($132.1\%$ of phase current).

> [!question]- Self-Check 5: Parallel Resonance Screening
> A $2000\text{ kVA}$ transformer with $\%Z = 6.0\%$ supplies a $60\text{ Hz}$ bus where a $600\text{ kVAR}$ unfiltered capacitor bank is connected. Find the parallel resonant harmonic order $h_r$ and resonant frequency $f_r$.
>
> > [!success]- Answer
> > $$S_{\text{sc}} = \frac{2000\text{ kVA}}{0.060} = 33{,}333\text{ kVA}$$
> > $$h_r = \sqrt{\frac{33{,}333\text{ kVA}}{600\text{ kVAR}}} = 7.45, \qquad f_r = (7.45)(60\text{ Hz}) = 447.2\text{ Hz}$$
> > This sits dangerously close to the $7$th harmonic ($420\text{ Hz}$) and requires detuning.

> [!question]- Self-Check 6: Transformer Harmonic Derating
> A dry-type transformer has $P_{\text{EC-R,pu}} = 0.08\text{ pu}$ and serves a non-linear load with $F_{\text{HL}} = 6.0$. What percentage of its rated current can it safely carry?
>
> > [!success]- Answer
> > $$I_{\max,\text{pu}} = \sqrt{\frac{1 + 0.08}{1 + (6.0)(0.08)}} = \sqrt{\frac{1.08}{1.48}} = 0.8542 = 85.42\%$$

> [!question]- Self-Check 7: NEMA Voltage Unbalance
> Line-to-line voltages at a 3-phase motor terminal box measure $472\text{ V}$, $484\text{ V}$, and $487\text{ V}$. Calculate the percent voltage unbalance.
>
> > [!success]- Answer
> > $$V_{\text{avg}} = \frac{472 + 484 + 487}{3} = 481.00\text{ V}$$
> > $$\max\text{ deviation} = |472 - 481.00| = 9.00\text{ V}$$
> > $$\text{Unbalance} = \frac{9.00\text{ V}}{481.00\text{ V}} \times 100\% = 1.87\%$$

---

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Harmonic RMS, $\text{THD}_I$, and $\text{TDD}$
- **Spot it:** Given fundamental $I_1$, individual harmonics $I_5, I_7, \dots$, and optionally maximum demand current $I_L$.
- **3-Minute Steps:**
  1. Compute $I_H = \sqrt{I_2^2 + I_3^2 + \dots}$ (exclude $I_1$).
  2. Compute $I_{\text{rms}} = \sqrt{I_1^2 + I_H^2}$.
  3. Divide $I_H$ by $I_1$ for $\text{THD}_I$, or divide $I_H$ by $I_L$ for $\text{TDD}$.
- **Traps & conventions:** Never include $I_1$ inside the numerator of $\text{THD}_I$. Remember IEEE 519 current compliance uses $\text{TDD}$ (denominator $I_L$), not $\text{THD}_I$.
- **Sanity check:** $I_{\text{rms}}$ is always slightly larger than $I_1$, and at partial load ($I_1 < I_L$), $\text{TDD}$ is always strictly smaller than $\text{THD}_I$.

### Pattern 2: Non-Sinusoidal Power and True Power Factor
- **Spot it:** Given sinusoidal bus voltage, $\text{DPF}$ (or $\theta_1$), and $\text{THD}_I$; asked for $D$, $S$, or $\text{PF}_{\text{true}}$.
- **3-Minute Steps:**
  1. Compute $k_d = 1/\sqrt{1 + \text{THD}_I^2}$ (convert $\text{THD}_I$ to decimal first).
  2. Multiply $\text{PF}_{\text{true}} = \text{DPF} \times k_d$.
  3. Compute $P$ and $Q_1$ from $I_1$, $D$ from $I_H = \text{THD}_I \cdot I_1$, and $S = \sqrt{P^2 + Q_1^2 + D^2}$.
- **Traps & conventions:** Do not use $S = \sqrt{P^2 + Q_1^2}$ when harmonics are present, and do not claim a shunt capacitor can achieve unity true PF on a distorted load.
- **Sanity check:** $\text{PF}_{\text{true}} \le k_d \le 1.0$, and $S$ must equal $\sqrt{3}\,V_L I_{\text{rms}}$ (3-phase) or $V I_{\text{rms}}$ (1-phase).

### Pattern 3: Triplen Neutral Current and $F_{\text{HL}}$ Transformer Derating
- **Spot it:** Balanced 4-wire Wye system with $3$rd/$9$th harmonics, or dry-type transformer with $P_{\text{EC-R}}$ and harmonic current spectrum.
- **3-Minute Steps:**
  1. Identify triplen orders ($h = 3, 9, 15, \dots$) and compute $I_N = 3\sqrt{I_3^2 + I_9^2 + \dots}$.
  2. Sum $\sum h^2 I_h^2$ and $\sum I_h^2$, then divide to get $F_{\text{HL}}$.
  3. Substitute into $I_{\max,\text{pu}} = \sqrt{(1 + P_{\text{EC-R,pu}}) / (1 + F_{\text{HL}} P_{\text{EC-R,pu}})}$.
- **Traps & conventions:** Never include $5$th or $7$th harmonics in balanced neutral current. Always square $h$ in the $F_{\text{HL}}$ numerator ($h^2 I_h^2$, not $h I_h^2$).
- **Sanity check:** For any distorted load, $F_{\text{HL}} > 1$ and $I_{\max,\text{pu}} < 1.0$; neutral current cannot exceed $\sqrt{3}\,I_{\text{ph,rms}}$ for balanced loads.

### Pattern 4: Parallel Resonance and IEEE 519 Screening
- **Spot it:** Given transformer kVA and $\%Z$, PF capacitor bank kVAR, and PCC load/harmonic currents.
- **3-Minute Steps:**
  1. Compute $S_{\text{sc}} = S_{\text{tx}} / Z_{\text{pu}}$ (convert $\%Z$ to decimal).
  2. Compute $h_r = \sqrt{S_{\text{sc}} / Q_C}$ and $f_r = h_r f_1$.
  3. For IEEE 519, find $I_{\text{SC}} = S_{\text{sc}} / (\sqrt{3} V_L)$, compute $I_{\text{SC}}/I_L$, and match the TDD row ($5\%, 8\%, 12\%, 15\%, 20\%$).
- **Traps & conventions:** Keep $S_{\text{sc}}$ and $Q_C$ in matching units (both kVA/kVAR or both MVA/MVAR). Check both individual orders and overall TDD.
- **Sanity check:** Typical industrial $h_r$ values lie between $4$ and $15$; if $h_r$ lands within $\pm 0.5$ of $5, 7, 11$, or $13$, flag resonance risk.

### Pattern 5: Detuned Capacitor Bank Sizing
- **Spot it:** Given target $Q_{\text{eff}}$, bus voltage $V_{\text{sys}}$, frequency $f_1$, and detuning factor $p$ (e.g., $7\%$ or $14\%$).
- **3-Minute Steps:**
  1. Compute $h_{\text{tune}} = 1/\sqrt{p}$ and $f_{\text{tune}} = h_{\text{tune}} f_1$.
  2. Compute $X_{\text{net}} = V_{\text{sys}}^2 / Q_{\text{eff}}$, then $X_C = X_{\text{net}} / (1 - p)$ and $X_L = p X_C$.
  3. Compute $V_{\text{cap}} = V_{\text{sys}} / (1 - p)$ to pick the capacitor voltage class.
- **Traps & conventions:** Forgetting the $(1 - p)$ factor undersizes $X_C$ and underestimates the capacitor's operating voltage $V_{\text{cap}}$.
- **Sanity check:** $p = 7\%$ always tunes to $h_{\text{tune}} = 3.78$ ($226.8\text{ Hz}$ at $60\text{ Hz}$), and $V_{\text{cap}}$ is always higher than $V_{\text{sys}}$ by $1/(1-p) \approx 7.5\%$.

---

## Appendix A. Formula Sheet

| Topic | Equation | Variables and SI Units |
| :--- | :--- | :--- |
| Characteristic harmonics | $h = kp \pm 1 \quad (k = 1, 2, 3, \dots)$, $f_h = h f_1$ | $p =$ pulse number, $h =$ harmonic order, $f_1$ ($\text{Hz}$) |
| Composite RMS & $\text{THD}_I$ | $I_H = \sqrt{\sum_{h=2}^{50} I_h^2}$, $I_{\text{rms}} = \sqrt{I_1^2 + I_H^2}$, $\text{THD}_I = \frac{I_H}{I_1}$ | $I_1, I_h, I_H, I_{\text{rms}}$ ($\text{A}$) |
| Total Demand Distortion | $\text{TDD} = \frac{I_H}{I_L} = \text{THD}_I\left(\frac{I_1}{I_L}\right)$ | $I_L =$ max fundamental demand current ($\text{A}$) |
| Crest factor | $K_p = \frac{I_{\text{peak}}}{I_{\text{rms}}}$ ($\sqrt{2} = 1.414$ for pure sine) | $I_{\text{peak}}, I_{\text{rms}}$ ($\text{A}$) |
| Non-sinusoidal power (sin. $V$) | $S^2 = P^2 + Q_1^2 + D^2$, $D = \sqrt{3}\,V_{L1} I_H$ (3-ph) | $P$ ($\text{W}$), $Q_1$ ($\text{VAR}$), $D$ ($\text{VAD}$), $S$ ($\text{VA}$) |
| True Power Factor | $k_d = \frac{1}{\sqrt{1 + \text{THD}_I^2}}$, $\text{PF}_{\text{true}} = \text{DPF} \times k_d = \frac{\cos\theta_1}{\sqrt{1 + \text{THD}_I^2}}$ | Dimensionless ($0$ to $1$) |
| Balanced 4-wire neutral | $I_N = 3\sqrt{I_3^2 + I_9^2 + I_{15}^2 + \dots}$ | $I_N, I_{3k}$ ($\text{A}$) |
| Harmonic Loss & $K$-Factor | $F_{\text{HL}} = \frac{\sum h^2 I_h^2}{\sum I_h^2}$, $K = F_{\text{HL}}\left(\frac{I_{\text{rms}}}{I_R}\right)^2$ | Dimensionless; $I_R =$ rated current ($\text{A}$) |
| Dry-type Tx derating | $I_{\max,\text{pu}} = \sqrt{\frac{1 + P_{\text{EC-R,pu}}}{1 + F_{\text{HL}}\,P_{\text{EC-R,pu}}}}$ | $P_{\text{EC-R,pu}} =$ rated eddy-current loss ($\text{pu}$) |
| Voltage unbalance | $\text{Unbalance} = \frac{\max |V_{L} - V_{\text{avg}}|}{V_{\text{avg}}} \times 100\%$ | $V_L, V_{\text{avg}}$ ($\text{V}$) |
| Parallel resonance | $S_{\text{sc}} = \frac{S_{\text{tx}}}{Z_{\text{pu}}}$, $h_r = \sqrt{\frac{S_{\text{sc}}}{Q_C}}$, $f_r = h_r f_1$ | $S_{\text{sc}}, S_{\text{tx}}$ ($\text{kVA}$), $Q_C$ ($\text{kVAR}$) |
| Detuned capacitor bank | $h_{\text{tune}} = \frac{1}{\sqrt{p}}$, $X_C = \frac{V_{\text{sys}}^2}{Q_{\text{eff}}(1 - p)}$, $X_L = p X_C$, $V_{\text{cap}} = \frac{V_{\text{sys}}}{1 - p}$ | $p = X_L/X_C$, $V_{\text{sys}}, V_{\text{cap}}$ ($\text{V}$) |

---

## Appendix B. Board Traps

1. **Confusing $\text{THD}_I$ with $\text{TDD}$ at light load:** Evaluating IEEE 519 current compliance with $\text{THD}_I$ at $25\%$ load fails healthy drives because $I_1$ in the denominator is small. Always divide $I_H$ by the 12-month maximum demand current $I_L$ for $\text{TDD}$.
2. **Applying IEEE 519 limits at individual VFD terminals:** IEEE 519 limits apply at the **Point of Common Coupling (PCC)**, not at a single drive's input lugs. A plant can run several bare 6-pulse VFDs and still pass IEEE 519 if linear loads dominate $I_L$ at the PCC.
3. **Assuming $\text{PF} = \cos\theta_1$ on non-linear loads:** $\cos\theta_1$ is only the displacement power factor ($\text{DPF}$). True power factor is lower by the distortion factor $k_d = 1/\sqrt{1 + \text{THD}_I^2}$.
4. **Sizing shunt capacitors to fix low true PF caused by harmonics:** Shunt capacitors only cancel $Q_1$; they leave distortion power $D$ untouched and cannot push $\text{PF}_{\text{true}}$ past $k_d$. Worse, they can trigger parallel resonance.
5. **Assuming balanced 3-phase loads always have $I_N = 0$:** That holds only for fundamental and non-triplen harmonics. Balanced triplen harmonics ($h = 3, 9, 15, \dots$) are in phase across all three phases and add up to $3 I_{3k}$ in the neutral.
6. **Using an average-responding clamp meter on a VFD or SMPS feeder:** Average-responding meters multiply rectified average current by $1.111$ (valid only for pure sine waves) and severely under-read high-crest-factor pulsed currents. Always specify a true-RMS meter.
7. **Forgetting to square $h$ in $F_{\text{HL}}$ and $K$-factor:** Winding eddy-current losses scale with $h^2 I_h^2$, not $h I_h^2$. Omitting the square grossly underestimates transformer heating from $7$th, $11$th, and $13$th harmonics.
8. **Confusing $F_{\text{HL}}$ with $K$-factor at partial load:** $F_{\text{HL}}$ depends only on the harmonic spectrum shape; $K$-factor scales $F_{\text{HL}}$ by $(I_{\text{rms}}/I_R)^2$. The two quantities match only at full rated current ($I_{\text{rms}} = I_R$).
9. **Using $\%Z$ as a percentage instead of decimal in $S_{\text{sc}} = S_{\text{tx}} / Z_{\text{pu}}$:** Dividing $1000\text{ kVA}$ by $5.0$ instead of $0.050$ shrinks $S_{\text{sc}}$ by $100\times$ and drops $h_r$ by $10\times$.
10. **Calling a 5-second voltage drop an undervoltage:** Under IEEE 1159-2019, a drop to $0.1\text{–}0.9\text{ pu}$ lasting from $0.5\text{ cycles}$ up to $1\text{ minute}$ is a **sag (dip)**; it becomes a long-duration undervoltage only beyond $1\text{ minute}$.
11. **Buying $480\text{ V}$-rated capacitors for a $7\%$ detuned bank on a $480\text{ V}$ bus:** The series reactor lifts the continuous fundamental voltage across the capacitor to $480 / (1 - 0.07) = 516.1\text{ V}$, which will rapidly degrade $480\text{ V}$ dielectric insulation. Select $525\text{ V}$ or higher rated cans.
12. **Assuming 6-pulse VFDs inject 3rd-harmonic currents into the utility:** A balanced 3-phase, 3-wire 6-pulse rectifier draws orders $5, 7, 11, 13, \dots$ and generates negligible triplen harmonics unless the supply voltage is badly unbalanced. Triplen currents come primarily from single-phase line-to-neutral non-linear loads.

---

## Appendix C. Source Index and Figure Specifications

### Source Index

| Reference | Scope Used in This Pack | Sections |
| :--- | :--- | :--- |
| **IEEE Std 519-2022** (*Harmonic Control in Electric Power Systems*) | $\text{THD}$, $\text{TDD}$, PCC definitions, Table 1 voltage limits, Table 2 current limits ($120\text{ V}$–$69\text{ kV}$), 2022 even-harmonic revision | Sections 1, 4, 5; Worked Ex. 1, 4, 5 |
| **IEEE Std 1459-2010 / 2025** (*Measurement of Electric Power Quantities*) | Non-sinusoidal apparent power $S$, $S_1$, $S_N$, distortion power $D$, $\text{DPF}$, $k_d$, $\text{PF}_{\text{true}}$ | Section 2; Worked Ex. 2 |
| **IEEE Std C57.110-2018** (*Transformer Capability Under Nonsinusoidal Load Currents*) | Eddy-current $h^2$ loss scaling, $F_{\text{HL}}$, $K$-factor, dry-type derating equation $I_{\max,\text{pu}}$ | Section 3; Worked Ex. 3 |
| **IEEE Std 1159-2019** (*Monitoring Electric Power Quality*) | Table 2 disturbance taxonomy (transients, sags, swells, interruptions, unbalance, flicker), ITIC/CBEMA context | Section 4 |
| **Dugan, McGranaghan, Santoso & Beaty**, *Electrical Power Systems Quality* (McGraw-Hill, 3rd ed., 2012) | Ch. 2 (PQ terms, NEMA voltage unbalance), Ch. 5 (harmonic sources, triplen neutral currents, parallel resonance, mitigation) | Sections 1–5; Worked Ex. 1–5 |
| **C. Sankaran**, *Power Quality* (CRC Press, 2002) | Ch. 4 (crest factor, true-RMS vs. average-responding meters, displacement vs. true PF, harmonic filters) | Sections 1, 2, 3, 5 |
| **Philippine Distribution Code (PDC)** | MV distribution PCC voltage $\text{THD}_V \le 5.0\%$ alignment with IEEE 519 | Section 4 |
| **Prerequisite pack:** [[Single-Phase and Balanced Three-Phase AC Circuits, Phasors, and Power Factor]] | Composite RMS, phasors, parallel resonance, IEEE reactive power convention, 3-phase $Y$/$\Delta$ relations | All sections |

### Figure Specifications

- `harm-pq-01-vfd-waveform-spectrum.webp` (Section 1): Two-panel plot of Worked Example 1 showing (a) the distorted 6-pulse VFD input current waveform ($I_{\text{peak}} = 160.4\text{ A}$, $\text{CF} = 1.88$) overlaid on its $80\text{ A}$ fundamental sine wave, and (b) the harmonic current spectrum contrasting partial-load $\text{THD}_I = 36.6\%$ with $\text{TDD} = 24.4\%$.
- `harm-pq-02-power-tetrahedron-pf.webp` (Section 2): Two-panel plot of Worked Example 2 showing (a) the 3D orthogonal power box ($P = 79.0\text{ kW}$, $Q_1 = 26.0\text{ kVAR}$, $D = 33.3\text{ kVAD}$, $S = 89.5\text{ kVA}$), and (b) True Power Factor vs. $\text{THD}_I$ illustrating the capacitor-only ceiling $k_d = 1/\sqrt{1 + \text{THD}_I^2}$.
- `harm-pq-03-triplen-neutral-kfactor.webp` (Section 3): Two-panel plot of Worked Example 3 showing (a) in-phase 3rd-harmonic phase currents ($45\text{ A}$ RMS each) summing to $135\text{ A}$ RMS in a balanced 4-wire Wye neutral, and (b) IEEE C57.110 dry-type transformer derating curves ($I_{\max}$ vs. $F_{\text{HL}}$) for $P_{\text{EC-R}} = 0.05, 0.10, 0.15\text{ pu}$.
- `harm-pq-04-parallel-resonance-impedance.webp` (Section 4): Two-panel plot of Worked Example 4 showing (a) bus impedance $|Z_{\text{bus}}(h)|$ peaking at $h_r = 7.07$ for an unfiltered $400\text{ kVAR}$ bank vs. the flat response of a $7\%$ detuned bank, and (b) IEEE 519-2022 current TDD limits across $I_{\text{SC}}/I_L$ brackets with the $8.65\%$ non-compliant measurement flagged.
- `harm-pq-05-mitigation-detuned-filter.webp` (Section 5): Two-panel plot showing (a) per-phase branch impedance $|Z(h)|$ of Worked Example 5's $7\%$ detuned bank ($h_{\text{tune}} = 3.78$) vs. a $5$th-harmonic passive trap ($h_{\text{tune}} = 4.70$), and (b) typical full-load $\text{THD}_I$ across VFD mitigation technologies against IEEE 519 TDD targets.
