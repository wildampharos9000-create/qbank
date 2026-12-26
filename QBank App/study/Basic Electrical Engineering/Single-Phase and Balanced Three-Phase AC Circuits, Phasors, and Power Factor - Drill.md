---
type: drill-set
generated: drill_to_md
drill: bee-single-phase-and-balanced-three
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Basic Electrical Engineering
semester: 2nd Year - 2nd Semester
topic: "Single-Phase and Balanced Three-Phase AC Circuits, Phasors, and Power Factor"
companion: "[[Single-Phase and Balanced Three-Phase AC Circuits, Phasors, and Power Factor - Reviewer]]"
tags:
  - drill
---
# Single-Phase and Balanced Three-Phase AC Circuits, Phasors, and Power Factor - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Single-Phase and Balanced Three-Phase AC Circuits, Phasors, and Power Factor - Reviewer]].

## Formulas from memory

> [!question]- AC1F1. RMS value, half-cycle average value, form factor $K_f$, and peak factor $K_p$ of a pure sine wave with peak $V_m$
> $$V_{\text{rms}} = \frac{V_m}{\sqrt{2}} \approx 0.7071\,V_m, \quad V_{\text{avg}} = \frac{2V_m}{\pi} \approx 0.6366\,V_m$$ $$K_f = \frac{V_{\text{rms}}}{V_{\text{avg}}} = \frac{\pi}{2\sqrt{2}} \approx 1.111, \quad K_p = \frac{V_m}{V_{\text{rms}}} = \sqrt{2} \approx 1.414$$

> [!question]- AC1F2. Total RMS current of a composite waveform $i(t) = I_{\text{DC}} + I_{m1}\sin(\omega t) + I_{m2}\sin(2\omega t) + \dots$
> $$I_{\text{rms}} = \sqrt{I_{\text{DC}}^2 + \frac{I_{m1}^2 + I_{m2}^2 + \dots}{2}}$$ The DC term is squared directly (never divided by $2$), while each sinusoidal peak amplitude squared is divided by $2$.

> [!question]- AC1F3. Inductive reactance $X_L$, capacitive reactance $X_C$, and series $RLC$ impedance magnitude $Z$ and phase angle $\theta$
> $$X_L = 2\pi f L, \quad X_C = \frac{1}{2\pi f C}, \quad \mathbf{Z} = R + j(X_L - X_C)$$ $$Z = \sqrt{R^2 + (X_L - X_C)^2}, \quad \theta = \tan^{-1}\!\left(\frac{X_L - X_C}{R}\right)$$ with $R, X, Z$ in $\Omega$, $f$ in $\text{Hz}$, $L$ in $\text{H}$, and $C$ in $\text{F}$.

> [!question]- AC1F4. Complex admittance $\mathbf{Y}$, conductance $G$, and susceptance $B$ of a series branch $\mathbf{Z} = R + jX$
> $$\mathbf{Y} = \frac{1}{\mathbf{Z}} = G + jB, \quad G = \frac{R}{R^2 + X^2} = \frac{R}{Z^2}, \quad B = \frac{-X}{R^2 + X^2} = \frac{-X}{Z^2}$$ in siemens ($\text{S}$). Inductive branches ($X > 0$) have $B < 0$; capacitive branches ($X < 0$) have $B > 0$.

> [!question]- AC1F5. Series $RLC$ resonant frequency $f_0$, quality factor $Q_0$, voltage magnification, and $-3\text{ dB}$ bandwidth $BW$
> $$f_0 = \frac{1}{2\pi\sqrt{LC}}, \quad Q_0 = \frac{\omega_0 L}{R} = \frac{1}{\omega_0 C R} = \frac{1}{R}\sqrt{\frac{L}{C}}, \quad V_{L0} = V_{C0} = Q_0 V$$ $$BW = f_2 - f_1 = \frac{R}{2\pi L} = \frac{f_0}{Q_0}$$ with $f_0, BW$ in $\text{Hz}$.

> [!question]- AC1F6. Unity-PF resonant frequency $f_r$, dynamic impedance $Z_D$, and minimum supply current $I_{\min}$ of a practical parallel tank (lossy coil $R, L$ in parallel with $C$)
> $$f_r = \frac{1}{2\pi}\sqrt{\frac{1}{LC} - \frac{R^2}{L^2}}, \quad Z_D = \frac{L}{CR}, \quad I_{\min} = \frac{V}{Z_D}$$ Parallel resonance exists only when $R < \sqrt{L/C}$.

> [!question]- AC1F7. AC Maximum Power Transfer conditions and $P_{\max}$ for (a) unconstrained complex load $\mathbf{Z}_L$ and (b) fixed load phase angle $\phi_L$
> Unconstrained complex load (conjugate match): $$\mathbf{Z}_L = \mathbf{Z}_{\text{th}}^* = R_{\text{th}} - jX_{\text{th}}, \quad P_{\max} = \frac{|V_{\text{th}}|^2}{4 R_{\text{th}}}$$ Fixed load phase angle (magnitude match): $$|\mathbf{Z}_L| = |\mathbf{Z}_{\text{th}}| = \sqrt{R_{\text{th}}^2 + X_{\text{th}}^2}$$

> [!question]- AC1F8. Single-phase complex power $\mathbf{S}$ (IEEE convention), active power $P$, reactive power $Q$, apparent power $S$, and power factor
> $$\mathbf{S} = \mathbf{V}\mathbf{I}^* = P + jQ, \quad P = VI\cos\theta\text{ (W)}, \quad Q = VI\sin\theta\text{ (VAR)}, \quad S = VI = \sqrt{P^2 + Q^2}\text{ (VA)}$$ $$\text{PF} = \frac{P}{S} = \cos\theta, \quad Q = P\tan\theta$$

> [!question]- AC1F9. Single-phase shunt capacitor sizing ($Q_C$ and $C$) to raise PF from $\text{PF}_1$ to $\text{PF}_2$, and fractional feeder $I^2R$ loss reduction
> $$Q_C = P(\tan\theta_1 - \tan\theta_2), \quad C = \frac{Q_C}{2\pi f V^2}$$ $$\text{Loss reduction} = 1 - \left(\frac{\text{PF}_1}{\text{PF}_2}\right)^2$$ with $Q_C$ in $\text{VAR}$, $C$ in $\text{F}$, and $V$ in $\text{V}$.

> [!question]- AC1F10. Balanced three-phase Wye ($Y$) and Delta ($\Delta$) line-to-phase voltage and current relations, plus impedance conversion $\mathbf{Z}_\Delta$ vs. $\mathbf{Z}_Y$
> Wye ($Y$): $V_L = \sqrt{3}\,V_{\text{ph}}$ ($V_L$ leads $V_{\text{ph}}$ by $30^\circ$ in $ABC$), $I_L = I_{\text{ph}}$. Delta ($\Delta$): $V_L = V_{\text{ph}}$, $I_L = \sqrt{3}\,I_{\text{ph}}$ ($I_L$ lags $I_{\text{ph}}$ by $30^\circ$ in $ABC$). Equivalent impedance: $\mathbf{Z}_\Delta = 3\mathbf{Z}_Y$.

> [!question]- AC1F11. Unified balanced three-phase power ($P, Q, S$) and three-phase capacitor bank capacitance per phase ($C_\Delta$ vs. $C_Y$)
> $$P = \sqrt{3}\,V_L I_L\cos\theta, \quad Q = \sqrt{3}\,V_L I_L\sin\theta, \quad S = \sqrt{3}\,V_L I_L$$ $$C_\Delta = \frac{Q_{C,\text{tot}}}{3\omega V_L^2}, \quad C_Y = \frac{Q_{C,\text{tot}}}{\omega V_L^2} = 3 C_\Delta$$ where $\theta$ is the phase impedance angle and $\omega = 2\pi f$.

> [!question]- AC1F12. Two-wattmeter method formulas for total active power $P$, reactive power $Q$, and $\tan\theta$ on a balanced 3-phase, 3-wire load
> $$P = W_1 + W_2, \quad Q = \sqrt{3}(W_1 - W_2), \quad \tan\theta = \sqrt{3}\left(\frac{W_1 - W_2}{W_1 + W_2}\right), \quad \text{PF} = \cos\theta$$ where $W_1 = V_L I_L\cos(30^\circ - \theta)$ and $W_2 = V_L I_L\cos(30^\circ + \theta)$ for a lagging load in $ABC$ sequence.


## Problems with fresh numbers

### AC1P1

The voltage across and current through a single-phase AC circuit are $v(t) = 120\sin(314t + (45^\circ))\text{ V}$ and $i(t) = 17\sin(314t + (60^\circ))\text{ A}$.

> [!question]- Part 1. Find the impedance magnitude $Z$ (in $\Omega$) and phase angle $\theta = \phi_v - \phi_i$ (in degrees; negative for capacitive).
> **Hint**
>
> $V_{\text{rms}} = V_m/\sqrt{2}$, $I_{\text{rms}} = I_m/\sqrt{2}$, $Z = V_{\text{rms}}/I_{\text{rms}}$, and $\theta = \phi_v - \phi_i$.
>
> **Work**
>
> $V_{\text{rms}} = 120/\sqrt{2} = 84.85\text{ V}$, $I_{\text{rms}} = 17/\sqrt{2} = 12.021\text{ A}$, $Z = 84.85/12.021 = 7.06\ \Omega$, $\theta = (45^\circ) - (60^\circ) = -15.0^\circ$.
>
> **Answer:** $Z = 7.059$ ohm; $theta = -15.00$ deg

> [!question]- Part 2. Find the series reactance $X = Z\sin\theta$ (in $\Omega$; negative if capacitive) and the active power $P$ (in $\text{W}$).
> **Hint**
>
> $X = Z\sin\theta$ and $P = V_{\text{rms}} I_{\text{rms}}\cos\theta$.
>
> **Work**
>
> $X = (7.06)\sin(-15.0^\circ) = -1.83\ \Omega$; $P = (84.85)(12.021)\cos(-15.0^\circ) = 985.2\text{ W}$.
>
> **Answer:** $X = -1.827$ ohm; $P = 985.2$ W

### AC1P2

A coil draws $7\text{ A}$ from a $12.0\text{ V}$ DC supply. When connected to a $46\text{ V}$, $30\text{ Hz}$ AC supply, it again draws $7\text{ A}$.

> [!question]- Part 1. Calculate the coil resistance $R$ (in $\Omega$) and inductance $L$ (in $\text{mH}$).
> **Hint**
>
> DC test gives $R = V_{\text{DC}}/I_{\text{DC}}$. AC test gives $Z_1 = V_1/I_1$, $X_{L1} = \sqrt{Z_1^2 - R^2}$, and $L = X_{L1}/(2\pi f_1)$.
>
> **Work**
>
> $R = 12.0/7 = 1.714\ \Omega$; $Z_1 = 46/7 = 6.571\ \Omega$; $X_{L1} = \sqrt{6.571^2 - 1.714^2} = 6.344\ \Omega$; $L = 6.344/(2\pi\cdot30) = 33.66\text{ mH}$.
>
> **Answer:** $R = 1.714$ ohm; $L = 33.66$ mH

> [!question]- Part 2. Find the current $I_2$ (in $\text{A}$) and active power $P_2$ (in $\text{W}$) when connected to a $70\text{ V}$, $50\text{ Hz}$ AC supply.
> **Hint**
>
> Scale $X_{L2} = 2\pi f_2 L$, compute $Z_2 = \sqrt{R^2 + X_{L2}^2}$, then $I_2 = V_2/Z_2$ and $P_2 = I_2^2 R$.
>
> **Work**
>
> $X_{L2} = 2\pi(50)(33.66\times 10^{-3}) = 10.573\ \Omega$; $Z_2 = \sqrt{1.714^2 + 10.573^2} = 10.711\ \Omega$; $I_2 = 70/10.711 = 6.54\text{ A}$; $P_2 = (6.54)^2(1.714) = 73.22\text{ W}$.
>
> **Answer:** $I_2 = 6.535$ A; $P_2 = 73.22$ W

### AC1P3

Two impedances $\mathbf{Z}_1 = 8 + j8\ \Omega$ (inductive) and $\mathbf{Z}_2 = 10 - j10\ \Omega$ (capacitive) are connected in parallel across an AC supply delivering a total current of $25\text{ A}$.

> [!question]- Part 1. Find the equivalent conductance $G_{\text{eq}}$ and net susceptance $B_{\text{eq}}$ (in $\text{S}$; negative if net inductive).
> **Hint**
>
> For each branch $\mathbf{Z} = R + jX$, $G = R/(R^2 + X^2)$ and $B = -X/(R^2 + X^2)$. Sum $G_{\text{eq}} = G_1 + G_2$ and $B_{\text{eq}} = B_1 + B_2$.
>
> **Work**
>
> $G_{\text{eq}} = \frac{8}{128} + \frac{10}{200} = 0.11250\text{ S}$; $B_{\text{eq}} = \frac{-8}{128} + \frac{10}{200} = -0.01250\text{ S}$.
>
> **Answer:** $G_eq = 0.11250$ S; $B_eq = -0.01250$ S

> [!question]- Part 2. Find the supply voltage magnitude $V$ (in $\text{V}$) and total active power $P_{\text{tot}}$ (in $\text{W}$).
> **Hint**
>
> $Y_{\text{eq}} = \sqrt{G_{\text{eq}}^2 + B_{\text{eq}}^2}$, $V = I_{\text{tot}}/Y_{\text{eq}}$, and $P_{\text{tot}} = V^2 G_{\text{eq}}$.
>
> **Work**
>
> $Y_{\text{eq}} = \sqrt{0.11250^2 + (-0.01250)^2} = 0.11319\text{ S}$; $V = 25/0.11319 = 220.86\text{ V}$; $P_{\text{tot}} = (220.86)^2(0.11250) = 5,487.8\text{ W}$.
>
> **Answer:** $V = 220.86$ V; $P_tot = 5,487.8$ W

### AC1P4

A series $RLC$ circuit with $R = 700\ \Omega$, $L = 140\text{ mH}$, and $C = 50\text{ pF}$ is connected across a $60\text{ V}$ variable-frequency AC supply.

> [!question]- Part 1. Find the resonant frequency $f_0$ (in $\text{kHz}$) and the quality factor $Q_0$.
> **Hint**
>
> $\omega_0 = 1/\sqrt{LC}$, $f_0 = \omega_0/(2\pi)$, and $Q_0 = \omega_0 L / R$.
>
> **Work**
>
> $\omega_0 = 1/\sqrt{(140\times 10^{-3})(50\times 10^{-12})} = 377,964\text{ rad/s}$; $f_0 = 60.15\text{ kHz}$; $Q_0 = \omega_0 L / 700 = 75.6$.
>
> **Answer:** $f_0 = 60.15$ kHz; $Q_0 = 75.59$

> [!question]- Part 2. Find the capacitor voltage at resonance $V_{C0}$ (in $\text{kV}$) and the $-3\text{ dB}$ bandwidth $BW$ (in $\text{kHz}$).
> **Hint**
>
> $V_{C0} = Q_0 V$ and $BW = f_0 / Q_0 = R / (2\pi L)$.
>
> **Work**
>
> $V_{C0} = (75.6)(60\text{ V}) = 4.54\text{ kV}$; $BW = 60.15/75.6 = 0.796\text{ kHz}$.
>
> **Answer:** $V_C0 = 4.536$ kV; $BW = 0.7958$ kHz

### AC1P5

A lossy coil of resistance $R = 12\ \Omega$ and inductance $L = 0.25\text{ H}$ is connected in parallel with a $200\ \mu\text{F}$ capacitor across a $230\text{ V}$ AC supply.

> [!question]- Part 1. Find the unity-PF parallel resonant frequency $f_r$ (in $\text{Hz}$).
> **Hint**
>
> $f_r = \frac{1}{2\pi}\sqrt{\frac{1}{LC} - \frac{R^2}{L^2}}$.
>
> **Work**
>
> $f_r = \frac{1}{2\pi}\sqrt{\frac{1}{(0.25)(200\times 10^{-6})} - \left(\frac{12}{0.25}\right)^2} = 21.17\text{ Hz}$.
>
> **Answer:** $f_r = 21.17$ Hz

> [!question]- Part 2. Find the dynamic impedance $Z_D$ (in $\Omega$) and minimum supply current $I_{\min}$ (in $\text{A}$) at resonance.
> **Hint**
>
> $Z_D = L/(CR)$ and $I_{\min} = V/Z_D$.
>
> **Work**
>
> $Z_D = \frac{0.25}{(200\times 10^{-6})(12)} = 104.2\ \Omega$; $I_{\min} = \frac{230}{104.2} = 2.21\text{ A}$.
>
> **Answer:** $Z_D = 104.2$ ohm; $I_min = 2.208$ A

### AC1P6

An AC network has a Thevenin equivalent of $\mathbf{V}_{\text{th}} = 180\angle 0^\circ\text{ V}$ and $\mathbf{Z}_{\text{th}} = 6 + j7\ \Omega$.

> [!question]- Part 1. Find the maximum power $P_{\max}$ (in $\text{W}$) delivered to a fully adjustable complex load $\mathbf{Z}_L = \mathbf{Z}_{\text{th}}^*$.
> **Hint**
>
> Conjugate match cancels reactance ($X_L = -X_{\text{th}}$, $R_L = R_{\text{th}}$), so $P_{\max} = |V_{\text{th}}|^2 / (4 R_{\text{th}})$.
>
> **Work**
>
> $P_{\max} = \frac{180^2}{4(6)} = 1,350.0\text{ W}$.
>
> **Answer:** $P_max = 1,350.0$ W

> [!question]- Part 2. If instead the load has a fixed power factor of $0.80$ lagging and only its magnitude $|\mathbf{Z}_L|$ can be adjusted, find the maximum load power $P_L$ (in $\text{W}$) and transmission efficiency $\eta$ (in $\%$).
> **Hint**
>
> Set $|\mathbf{Z}_L| = |\mathbf{Z}_{\text{th}}|$, resolve $R_L = |\mathbf{Z}_L|\cos\phi_L$ and $X_L = |\mathbf{Z}_L|\sin\phi_L$, then compute $I = V_{\text{th}}/|\mathbf{Z}_{\text{th}} + \mathbf{Z}_L|$, $P_L = I^2 R_L$, and $\eta = R_L/(R_{\text{th}} + R_L)$.
>
> **Work**
>
> $|\mathbf{Z}_L| = |\mathbf{Z}_{\text{th}}| = 9.220\ \Omega$; $R_L = 7.376\ \Omega$, $X_L = 5.532\ \Omega$; $|\mathbf{Z}_{\text{tot}}| = 18.329\ \Omega$; $I = 9.821\text{ A}$; $P_L = 711.3\text{ W}$; $\eta = 55.14\%$.
>
> **Answer:** $P_L = 711.3$ W; $eta = 55.14$ %

### AC1P7

A $400\text{ V}$, $50\text{ Hz}$, 3-phase induction motor delivers $55\text{ kW}$ mechanical shaft output at $89\%$ efficiency and $0.75$ lagging power factor. A 3-phase capacitor bank raises the power factor to $0.95$ lagging.

> [!question]- Part 1. Find the electrical input power $P_{\text{in}}$ (in $\text{kW}$) and total capacitor bank rating $Q_{C,\text{tot}}$ (in $\text{kVAR}$).
> **Hint**
>
> Divide shaft output by efficiency first ($P_{\text{in}} = P_{\text{out}}/\eta$), then $Q_{C,\text{tot}} = P_{\text{in}}(\tan\theta_1 - \tan\theta_2)$.
>
> **Work**
>
> $P_{\text{in}} = 55/(89/100) = 61.80\text{ kW}$; $Q_{C,\text{tot}} = 61.80(\tan(\cos^{-1}0.75) - \tan(\cos^{-1}0.95)) = 34.19\text{ kVAR}$.
>
> **Answer:** $P_in = 61.80$ kW; $Q_C = 34.19$ kVAR

> [!question]- Part 2. Find the required capacitance per phase if wired in Delta ($C_\Delta$, in $\mu\text{F}$) and the percentage reduction in feeder $I^2R$ copper loss.
> **Hint**
>
> $C_\Delta = Q_{C,\text{tot}}/(3\omega V_L^2)$ and $\text{Loss reduction} = [1 - (\text{PF}_1/\text{PF}_2)^2]\times 100\%$.
>
> **Work**
>
> $C_\Delta = \frac{34.19\times 10^3}{3(2\pi\cdot50)(400)^2} = 226.72\ \mu\text{F}$ (note $C_Y = 3 C_\Delta = 680.2\ \mu\text{F}$); loss reduction $= [1 - (0.75/0.95)^2]\times 100\% = 37.67\%$.
>
> **Answer:** $C_delta = 226.72$ uF; $Loss red. = 37.67$ %

### AC1P8

A balanced 3-phase inductive load draws $P = 35\text{ kW}$ at a lagging power factor of $0.85$. Its power is measured by the two-wattmeter method in $ABC$ sequence.

> [!question]- Part 1. Calculate the two wattmeter readings $W_1$ and $W_2$ (in $\text{kW}$; enter a negative value for $W_2$ if down-scale).
> **Hint**
>
> Solve $W_1 + W_2 = P$ and $W_1 - W_2 = (P\tan\theta)/\sqrt{3}$ where $\theta = \cos^{-1}(\text{PF})$.
>
> **Work**
>
> $W_1 + W_2 = 35\text{ kW}$ and $W_1 - W_2 = \frac{35\tan(\cos^{-1}0.85)}{\sqrt{3}} = 12.52\text{ kW}$, giving $W_1 = 23.76\text{ kW}$ and $W_2 = 11.24\text{ kW}$.
>
> **Answer:** $W_1 = 23.76$ kW; $W_2 = 11.24$ kW


## Terms

> [!question]- AC1T1. RMS (effective) value of an alternating current
> The steady DC current that produces the same average heat in a given resistor $R$ over one complete period $T$: $I_{\text{rms}} = \sqrt{\frac{1}{T}\int_0^T i(t)^2\,dt}$. Standard AC voltmeters, ammeters, and equipment nameplates report RMS.

> [!question]- AC1T2. Form factor ($K_f$) and peak (crest) factor ($K_p$)
> Form factor $K_f = V_{\text{rms}}/V_{\text{avg}}$ ($1.111$ for a pure sine wave) converts average-responding meter readings to RMS; peak factor $K_p = V_m/V_{\text{rms}}$ ($1.414$ for a pure sine wave) sets the peak voltage stress on dielectric insulation.

> [!question]- AC1T3. Phasor
> A stationary complex vector $\mathbf{V} = V\angle\phi$ representing a single-frequency sinusoid $v(t) = \sqrt{2}\,V\sin(\omega t + \phi)$ frozen at $t = 0$, which replaces steady-state time-domain calculus with complex algebra.

> [!question]- AC1T4. Complex impedance ($\mathbf{Z}$) and reactance ($X$)
> Impedance $\mathbf{Z} = \mathbf{V}/\mathbf{I} = R + jX$ ($\Omega$) is the total complex opposition to sinusoidal current; reactance $X = X_L - X_C$ is the frequency-dependent imaginary part that stores and returns energy without dissipating average power.

> [!question]- AC1T5. Admittance ($\mathbf{Y}$), conductance ($G$), and susceptance ($B$)
> Admittance $\mathbf{Y} = 1/\mathbf{Z} = G + jB$ (in siemens, $\text{S}$) simplifies parallel AC circuits by allowing direct addition ($\mathbf{Y}_{\text{eq}} = \sum \mathbf{Y}_k$). $G = R/Z^2$ is the real part and $B = -X/Z^2$ is the imaginary part.

> [!question]- AC1T6. Quality factor ($Q_0$) and half-power bandwidth ($BW$) of a series $RLC$ circuit
> $Q_0 = \omega_0 L / R$ is the dimensionless ratio of reactive energy stored to energy dissipated per cycle (also the voltage magnification factor $V_{L0}/V$ at resonance); $BW = f_2 - f_1 = f_0/Q_0$ is the frequency span between the $-3\text{ dB}$ ($I = 0.7071\,I_0$) points.

> [!question]- AC1T7. Dynamic impedance ($Z_D$) of a parallel tank circuit
> The purely resistive, maximum-like input impedance $Z_D = L/(CR)$ presented to the supply by a lossy coil in parallel with a capacitor at its unity-PF resonant frequency $f_r$, producing minimum line current $I_{\min} = V/Z_D$.

> [!question]- AC1T8. Active power ($P$), reactive power ($Q$), and apparent power ($S$)
> Active power $P = VI\cos\theta$ ($\text{W}$) is real energy converted to heat or work; reactive power $Q = VI\sin\theta$ ($\text{VAR}$) oscillates between source and fields; apparent power $S = VI = \sqrt{P^2 + Q^2}$ ($\text{VA}$) sets the volt-ampere loading on wires and transformers.

> [!question]- AC1T9. Power factor ($\text{PF}$), lagging vs. leading
> $\text{PF} = P/S = \cos\theta$ is the fraction of apparent power doing real work. Lagging PF means current lags voltage (inductive load, $Q > 0$ under IEEE convention); leading PF means current leads voltage (capacitive load, $Q < 0$).

> [!question]- AC1T10. Blondel's theorem and the two-wattmeter method
> Blondel's theorem states that an $N$-wire system requires at most $N - 1$ wattmeters to measure total active power. For a 3-phase, 3-wire system, two wattmeters always give $P = W_1 + W_2$ (balanced or unbalanced), and for balanced loads also yield $Q$ and $\text{PF}$.


## Theory check

> [!question]- AC1C1. Why is the DC component squared directly (not divided by $2$) when computing the RMS value of a composite DC plus AC waveform?
> A steady DC current $I_{\text{DC}}$ already has constant heating power $I_{\text{DC}}^2 R$, so its RMS value equals $I_{\text{DC}}$ itself; only sinusoidal peak amplitudes $I_{mk}$ require dividing $I_{mk}^2$ by $2$ to convert peak to RMS.

> [!question]- AC1C2. In a series $RLC$ circuit, how can $V_L$ and $V_C$ each be larger than the supply voltage $V$ without violating KVL?
> Because $\mathbf{V}_L$ ($+90^\circ$) and $\mathbf{V}_C$ ($-90^\circ$) are $180^\circ$ out of phase, they subtract in the phasor sum $V = \sqrt{V_R^2 + (V_L - V_C)^2}$; at resonance they cancel completely while reaching $V_{L0} = V_{C0} = Q_0 V$.

> [!question]- AC1C3. Why is writing $G = 1/R$ wrong when converting a series branch $\mathbf{Z} = R + jX$ into admittance $\mathbf{Y} = G + jB$?
> Rationalizing $1/(R + jX)$ gives $G = R/(R^2 + X^2)$ and $B = -X/(R^2 + X^2)$; $G = 1/R$ holds only when $R$ is a pure standalone parallel branch with $X = 0$.

> [!question]- AC1C4. How does series $RLC$ resonance (acceptor circuit) differ from parallel tank resonance (rejector circuit) in impedance and supply current?
> At series resonance, impedance is minimum ($Z_{\min} = R$) and line current is maximum ($I_0 = V/R$). At parallel tank resonance, input impedance is maximum-like ($Z_D = L/(CR)$) and line current is minimum ($I_{\min} = V/Z_D$), while large reactive current circulates internally.

> [!question]- AC1C5. When does AC Maximum Power Transfer require conjugate matching ($\mathbf{Z}_L = \mathbf{Z}_{\text{th}}^*$) versus magnitude matching ($|\mathbf{Z}_L| = |\mathbf{Z}_{\text{th}}|$)?
> Use conjugate matching when both $R_L$ and $X_L$ can be varied independently (canceling source reactance and giving $50\%$ efficiency). Use magnitude matching when only $|\mathbf{Z}_L|$ can vary at a fixed load phase angle (such as a purely resistive load $R_L$).

> [!question]- AC1C6. Why can you add active powers $P_k$ and reactive powers $Q_k$ algebraically across multiple loads (Boucherot's theorem), but NOT apparent powers $S_k$?
> Complex power $\mathbf{S} = P + jQ$ is a vector in the complex plane; components along the real ($P$) and imaginary ($Q$) axes add algebraically (with opposite signs for lag vs. lead), whereas magnitudes $S_k$ do not add directly unless all loads share the same phase angle.

> [!question]- AC1C7. What happens to line current and total power when three identical coils are reconnected from Wye ($Y$) to Delta ($\Delta$) on the same line voltage, and why is $C_\Delta = C_Y / 3$?
> Reconnecting from $Y$ to $\Delta$ raises each phase voltage by $\sqrt{3}$, tripling both line current ($I_{L,\Delta} = 3 I_{L,Y}$) and total power ($P_\Delta = 3 P_Y$). For a capacitor bank, because $Q_C = \omega C V_{\text{ph}}^2$, the $\sqrt{3}$ higher voltage per $\Delta$ capacitor delivers $3\times$ more VAR per $\mu\text{F}$, so $C_\Delta = C_Y / 3$.

> [!question]- AC1C8. For a balanced 3-phase lagging load measured by two wattmeters, what do $W_1$ and $W_2$ show at $\text{PF} = 1$, $\text{PF} = 0.5$, and $\text{PF} < 0.5$?
> At $\text{PF} = 1$ ($\theta = 0^\circ$), $W_1 = W_2 = P/2$. At $\text{PF} = 0.5$ ($\theta = 60^\circ$), $W_2 = 0$ and $W_1 = P$. Below $\text{PF} = 0.5$ ($\theta > 60^\circ$), $W_2$ kicks down-scale (negative) and must be subtracted in $P = W_1 + W_2$.
