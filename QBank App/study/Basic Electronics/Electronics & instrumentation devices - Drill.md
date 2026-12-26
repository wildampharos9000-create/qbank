---
type: drill-set
generated: drill_to_md
drill: belec-electronics-and-instrumentation
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Basic Electronics
semester: 3rd Year - 1st Semester
topic: "Electronics & instrumentation devices"
companion: "[[Electronics & instrumentation devices - Reviewer]]"
tags:
  - drill
---
# Electronics & instrumentation devices - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Electronics & instrumentation devices - Reviewer]].

## Formulas from memory

> [!question]- EID1F1. Einstein's photoelectric maximum kinetic energy $K_{\max}$ and the semiconductor mass-action law
> $$K_{\max} = hf - \phi, \qquad n \cdot p = n_i^2$$ with $h = 6.626 \times 10^{-34}\text{ J}\cdot\text{s}$, $1\text{ eV} = 1.602 \times 10^{-19}\text{ J}$, and carrier concentrations $n, p, n_i$ in $\text{cm}^{-3}$.

> [!question]- EID1F2. Shockley p-n junction diode current equation and small-signal dynamic (AC) resistance $r_d$
> $$I_D = I_S\left(e^{V_D/(\eta V_T)} - 1\right), \qquad r_d \approx \frac{26\text{ mV}}{I_D}$$ where thermal voltage $V_T = kT/q \approx 26\text{ mV}$ at $300\text{ K}$.

> [!question]- EID1F3. Ideal half-wave and full-wave rectifier $V_{\text{dc}}$, $V_{\text{rms}}$, ripple factor $\gamma$, $\eta_{\max}$, and diode PIV
> Half-wave: $$V_{\text{dc}} = \frac{V_m}{\pi}, \quad V_{\text{rms}} = \frac{V_m}{2}, \quad \gamma = 1.21, \quad \eta_{\max} = 40.6\%, \quad \text{PIV} = V_{sm}$$ Full-wave: $$V_{\text{dc}} = \frac{2V_m}{\pi}, \quad V_{\text{rms}} = \frac{V_m}{\sqrt{2}}, \quad \gamma = 0.482, \quad \eta_{\max} = 81.2\%$$ with $\text{PIV} = 2V_{sm}$ (center-tapped) or $V_{sm}$ (bridge).

> [!question]- EID1F4. Practical full-wave bridge peak load current $I_{Lm}$ and full-wave capacitor filter peak-to-peak ripple voltage $V_{r(\text{pp})}$
> $$I_{Lm} = \frac{V_{sm} - 2V_B}{R_s + 2r_d + R_L}, \qquad V_{r(\text{pp})} \approx \frac{I_{\text{dc}}}{2 f C} = \frac{V_{\text{dc}}}{2 f R_L C}$$ with $V_B \approx 0.7\text{ V}$ (Si) or $0.3\text{ V}$ (Ge) and supply frequency $f$ in Hz.

> [!question]- EID1F5. Zener shunt voltage regulator current balance, Zener power $P_Z$, and percentage voltage regulation $\%\text{VR}$
> $$I_{\text{total}} = \frac{V_{\text{in}} - V_Z}{R_s} = I_Z + \frac{V_Z}{R_L}, \qquad P_Z = V_Z I_Z, \qquad \%\text{VR} = \frac{V_{\text{NL}} - V_{\text{FL}}}{V_{\text{FL}}} \times 100\%$$

> [!question]- EID1F6. BJT terminal current law and DC current gains $\alpha_{\text{dc}}$ and $\beta_{\text{dc}}$ (including conversion between them)
> $$I_E = I_B + I_C, \qquad \alpha_{\text{dc}} = \frac{I_C}{I_E} = \frac{\beta_{\text{dc}}}{1 + \beta_{\text{dc}}}, \qquad \beta_{\text{dc}} = \frac{I_C}{I_B} = \frac{\alpha_{\text{dc}}}{1 - \alpha_{\text{dc}}}$$

> [!question]- EID1F7. BJT voltage-divider bias Thevenin parameters ($V_{\text{th}}, R_{\text{th}}$), base current $I_B$, and DC load-line endpoints
> $$V_{\text{th}} = V_{CC}\frac{R_2}{R_1 + R_2}, \quad R_{\text{th}} = \frac{R_1 R_2}{R_1 + R_2}, \quad I_B = \frac{V_{\text{th}} - V_{BE}}{R_{\text{th}} + (\beta + 1)R_E}$$ Load-line intercepts: $V_{CE(\text{cutoff})} = V_{CC}$ and $I_{C(\text{sat})} = \frac{V_{CC}}{R_C + R_E}$.

> [!question]- EID1F8. JFET Shockley drain current $I_D$, maximum transconductance $g_{mo}$, and operating transconductance $g_m$
> $$I_D = I_{DSS}\left(1 - \frac{V_{GS}}{V_P}\right)^2, \qquad g_{mo} = -\frac{2I_{DSS}}{V_P}, \qquad g_m = g_{mo}\left(1 - \frac{V_{GS}}{V_P}\right)$$ with $I_D, I_{DSS}$ in mA and $g_{mo}, g_m$ in mS.

> [!question]- EID1F9. Wien bridge and RC phase-shift sinusoidal oscillator frequencies, plus 555 timer monostable width and astable frequency
> $$f_{0,\text{Wien}} = \frac{1}{2\pi R C}, \qquad f_{0,\text{RC}} = \frac{1}{2\pi R C \sqrt{6}}$$ 555 timer: monostable $T = 1.1RC$ and astable $f = \frac{1.44}{(R_A + 2R_B)C}$.

> [!question]- EID1F10. Ideal op-amp inverting, non-inverting, and inverting summing amplifier gains, plus CMRR in dB
> Inverting: $v_{\text{out}} = -\frac{R_f}{R_1}v_{\text{in}}$; non-inverting: $v_{\text{out}} = \left(1 + \frac{R_f}{R_1}\right)v_{\text{in}}$; summer: $v_{\text{out}} = -R_f\sum\frac{v_i}{R_i}$; $$\text{CMRR}_{\text{dB}} = 20\log_{10}\left(\frac{A_d}{A_{cm}}\right)$$

> [!question]- EID1F11. De Morgan's two Boolean algebra theorems
> $$\overline{A + B} = \overline{A} \cdot \overline{B}, \qquad \overline{A \cdot B} = \overline{A} + \overline{B}$$ Memory rule: break the bar and swap OR with AND.

> [!question]- EID1F12. PMMC ammeter shunt $R_{sh}$, voltmeter multiplier $R_{\text{mult}}$, sensitivity $S_v$, Wheatstone bridge null, and CRO Lissajous ratio
> $$R_{sh} = \frac{I_m R_m}{I - I_m}, \qquad R_{\text{mult}} = \frac{V - I_m R_m}{I_m}, \qquad S_v = \frac{1}{I_m}$$ Wheatstone bridge: $R_x = \frac{P}{Q}\cdot S$. Lissajous ratio: $\frac{f_y}{f_x} = \frac{N_h}{N_v}$.

> [!question]- EID1F13. Thermocouple Seebeck EMF, Pt100 RTD resistance-temperature equation, and linear 4-20 mA transmitter scaling
> $$E = S(T_1 - T_0), \qquad R_T = R_0[1 + \alpha(T - T_0)], \qquad X = X_{\min} + \frac{I - 4\text{ mA}}{16\text{ mA}}(X_{\max} - X_{\min})$$ For Pt100: $R_0 = 100\ \Omega$ at $0\,^\circ\text{C}$ and $\alpha = 0.00385\ /{}^\circ\text{C}$.


## Problems with fresh numbers

### EID1P1

A full-wave bridge rectifier is fed from a 48 $\text{V}_{\text{rms}}$, 50 Hz transformer secondary with winding resistance $R_s = 0.4\ \Omega$. Each of the four silicon diodes has $V_B = 0.7\text{ V}$ and forward resistance $r_d = 0.2\ \Omega$, supplying an unfiltered resistive load $R_L = 60\ \Omega$.

> [!question]- Part 1. Find the peak secondary voltage $V_{sm}$ (which also equals the diode PIV) in V and the peak load current $I_{Lm}$ in mA.
> **Hint**
>
> $V_{sm} = \sqrt{2}\,V_{\text{rms}}$ and $I_{Lm} = (V_{sm} - 2V_B)/(R_s + 2r_d + R_L)$.
>
> **Work**
>
> $V_{sm} = \sqrt{2}(48) = 67.88\text{ V}$; $I_{Lm} = \frac{ 67.88 - 2(0.7)}{ 0.4 + 2(0.2) + 60} = 1.0935\text{ A} = 1,093.5\text{ mA}$.
>
> **Answer:** $V_sm = 67.88$ V; $I_Lm = 1,093.5$ mA

> [!question]- Part 2. Find the DC (average) load current $I_{\text{dc}}$ in mA and DC load voltage $V_{\text{dc}}$ in V.
> **Hint**
>
> $I_{\text{dc}} = 2I_{Lm}/\pi$ and $V_{\text{dc}} = I_{\text{dc}} R_L$.
>
> **Work**
>
> $I_{\text{dc}} = \frac{2(1,093.5)}{\pi} = 696.1\text{ mA}$; $V_{\text{dc}} = (0.6961)(60) = 41.77\text{ V}$.
>
> **Answer:** $I_dc = 696.1$ mA; $V_dc = 41.77$ V

> [!question]- Part 3. Compute the rectification efficiency $\eta$ in % and the fundamental ripple frequency $f_r$ in Hz.
> **Hint**
>
> $\eta = \frac{I_{\text{dc}}^2 R_L}{I_{\text{rms}}^2 (R_s + 2r_d + R_L)} \times 100\%$ with $I_{\text{rms}} = I_{Lm}/\sqrt{2}$; $f_r = 2f$.
>
> **Work**
>
> $\eta = \frac{(0.6961)^2(60)}{(0.7732)^2(60.8)} \times 100\% = 79.99\%$; $f_r = 2(50) = 100\text{ Hz}$.
>
> **Answer:** $eta = 79.99$ %; $f_r = 100.0$ Hz

### EID1P2

A 10 V ideal Zener diode regulates the voltage across a load resistor $R_L = 350\ \Omega$ through a series resistor $R_s = 190\ \Omega$. The unregulated DC supply $V_{\text{in}}$ varies between 24 V and 30 V.

> [!question]- Part 1. Find the constant load current $I_L$ and the minimum Zener current $I_{Z,\min}$ (at $V_{\text{in}} = 24\text{ V}$), both in mA.
> **Hint**
>
> $I_L = V_Z/R_L$ and $I_{Z,\min} = (V_{\text{in,min}} - V_Z)/R_s - I_L$.
>
> **Work**
>
> $I_L = 10/350 = 28.6\text{ mA}$; $I_{\text{total,min}} = (24 - 10)/190 = 73.7\text{ mA}$; $I_{Z,\min} = 73.7 - 28.6 = 45.1\text{ mA}$.
>
> **Answer:** $I_L = 28.57$ mA; $I_Z,min = 45.11$ mA

> [!question]- Part 2. Find the maximum Zener current $I_{Z,\max}$ (in mA) and maximum Zener power dissipation $P_{Z,\max}$ (in mW) at $V_{\text{in}} = 30\text{ V}$.
> **Hint**
>
> $I_{Z,\max} = (V_{\text{in,max}} - V_Z)/R_s - I_L$ and $P_{Z,\max} = V_Z I_{Z,\max}$.
>
> **Work**
>
> $I_{\text{total,max}} = (30 - 10)/190 = 105.3\text{ mA}$; $I_{Z,\max} = 105.3 - 28.6 = 76.7\text{ mA}$; $P_{Z,\max} = (10)(76.7\text{ mA}) = 767\text{ mW}$.
>
> **Answer:** $I_Z,max = 76.69$ mA; $P_Z,max = 766.9$ mW

> [!question]- Part 3. Determine the minimum allowable load resistance $R_{L,\min}$ (in $\Omega$) before regulation drops out at $V_{\text{in}} = 24\text{ V}$.
> **Hint**
>
> At the verge of dropout, $I_Z = 0$, so $I_{L,\max} = I_{\text{total,min}}$ and $R_{L,\min} = V_Z / I_{L,\max}$.
>
> **Work**
>
> $R_{L,\min} = \frac{ 10}{ 73.7 \times 10^{-3}} = 135.7\ \Omega$.
>
> **Answer:** $R_L,min = 135.7$ Ohm

### EID1P3

A silicon NPN BJT ($\beta_{\text{dc}} = 120$, $V_{BE} = 0.7\text{ V}$) is biased with a voltage divider having $V_{CC} = 18\text{ V}$, $R_1 = 39\text{ k}\Omega$, $R_2 = 5.8\text{ k}\Omega$, $R_C = 5.5\text{ k}\Omega$, and $R_E = 780\ \Omega$.

> [!question]- Part 1. Using the exact Thevenin method, find the base current $I_B$ (in $\mu\text{A}$) and collector current $I_C$ (in mA).
> **Hint**
>
> $V_{\text{th}} = V_{CC}R_2/(R_1+R_2)$, $R_{\text{th}} = R_1 R_2/(R_1+R_2)$, $I_B = (V_{\text{th}} - V_{BE})/[R_{\text{th}} + (\beta+1)R_E]$, and $I_C = \beta I_B$.
>
> **Work**
>
> $V_{\text{th}} = 2.330\text{ V}$, $R_{\text{th}} = 5.049\text{ k}\Omega$; $I_B = \frac{ 2.330 - 0.7}{ 5,049 + (120+1)(780)} = 16.4\ \mu\text{A}$; $I_C = 120(16.4\ \mu\text{A}) = 1.97\text{ mA}$.
>
> **Answer:** $I_B = 16.40$ uA; $I_C = 1.968$ mA

> [!question]- Part 2. Find the quiescent collector-emitter voltage $V_{CE}$ in V.
> **Hint**
>
> $V_{CE} = V_{CC} - I_C R_C - I_E R_E$ with $I_E = (\beta + 1)I_B$.
>
> **Work**
>
> $I_E = 1.98\text{ mA}$; $V_{CE} = 18 - (1.968)(5.5) - (1.984)(780/1000) = 5.63\text{ V}$.
>
> **Answer:** $V_CE = 5.630$ V

> [!question]- Part 3. Find the DC load-line saturation current intercept $I_{C(\text{sat})}$ in mA.
> **Hint**
>
> $I_{C(\text{sat})} = V_{CC}/(R_C + R_E)$.
>
> **Work**
>
> $I_{C(\text{sat})} = \frac{ 18}{ 5.5 + 780/1000} = 2.87\text{ mA}$.
>
> **Answer:** $I_C(sat) = 2.866$ mA

### EID1P4

An $n$-channel JFET operating in the pinch-off region has $I_{DSS} = 8.3\text{ mA}$ and pinch-off voltage $V_P = -6.0\text{ V}$. It is biased at $V_{GS} = -3.25\text{ V}$.

> [!question]- Part 1. Find the drain current $I_D$ in mA.
> **Hint**
>
> Use Shockley's equation: $I_D = I_{DSS}(1 - V_{GS}/V_P)^2$.
>
> **Work**
>
> $1 - \frac{V_{GS}}{V_P} = 1 - \frac{ -3.25}{ -6.0} = 0.4583$; $I_D = (8.3)(0.4583)^2 = 1.74\text{ mA}$.
>
> **Answer:** $I_D = 1.744$ mA

> [!question]- Part 2. Find the maximum transconductance $g_{mo}$ (at $V_{GS} = 0$) and the operating transconductance $g_m$, both in mS.
> **Hint**
>
> $g_{mo} = -2I_{DSS}/V_P$ and $g_m = g_{mo}(1 - V_{GS}/V_P)$.
>
> **Work**
>
> $g_{mo} = -\frac{2(8.3)}{ -6.0} = 2.77\text{ mS}$; $g_m = (2.77)(0.4583) = 1.27\text{ mS}$.
>
> **Answer:** $g_mo = 2.767$ mS; $g_m = 1.268$ mS

### EID1P5

Evaluate four op-amp stages (ideal unless noted, supply rails $\pm 15\text{ V}$): (a) an inverting amplifier with $R_1 = 1\text{ k}\Omega$ and $R_f = 490\text{ k}\Omega$; (b) a three-input inverting summer with $R_f = 500\text{ k}\Omega$, $R_1 = 250\text{ k}\Omega$, $R_2 = 500\text{ k}\Omega$, $R_3 = 1000\text{ k}\Omega$, and inputs $v_1 = 4\text{ V}$, $v_2 = 4\text{ V}$, $v_3 = -2\text{ V}$; (c) a non-inverting amplifier with $R_1 = 4\text{ k}\Omega$, $R_f = 15\text{ k}\Omega$, and $v_{\text{in}} = 0.9\text{ V}$; (d) a practical instrumentation op-amp with $A_d = 20000$ and $A_{cm} = 0.40$.

> [!question]- Part 1. Find the inverting amplifier closed-loop gain $A_v$ and the inverting summer output voltage $v_{\text{out,sum}}$ (in V).
> **Hint**
>
> $A_v = -R_f/R_1$ and $v_{\text{out,sum}} = -R_f(v_1/R_1 + v_2/R_2 + v_3/R_3)$.
>
> **Work**
>
> $A_v = -490/1 = -490.0$; $v_{\text{out,sum}} = -500\left(\frac{ 4}{250} + \frac{ 4}{500} + \frac{ -2}{1000}\right) = -11.0\text{ V}$.
>
> **Answer:** $A_v = -490.0$; $v_out,sum = -11.00$ V

> [!question]- Part 2. Find the non-inverting amplifier output voltage $v_{\text{out,ni}}$ in V.
> **Hint**
>
> $v_{\text{out,ni}} = (1 + R_f/R_1)v_{\text{in}}$.
>
> **Work**
>
> $A_v = 1 + 15/4 = 4.75$; $v_{\text{out,ni}} = (4.75)(0.9) = 4.28\text{ V}$.
>
> **Answer:** $v_out,ni = 4.275$ V

> [!question]- Part 3. Compute the practical op-amp Common-Mode Rejection Ratio $\text{CMRR}_{\text{dB}}$ in dB.
> **Hint**
>
> $\text{CMRR}_{\text{dB}} = 20\log_{10}(A_d/A_{cm})$.
>
> **Work**
>
> $\text{CMRR} = 20000/0.40 = 50,000$; $\text{CMRR}_{\text{dB}} = 20\log_{10}(50,000) = 93.98\text{ dB}$.
>
> **Answer:** $CMRR_dB = 93.98$ dB

### EID1P6

A PMMC movement reaches full-scale deflection at $V_m = 100\text{ mV}$ and $I_m = 2\text{ mA}$. Separately, a balanced Wheatstone bridge has ratio arms $P = 200\ \Omega$, $Q = 1000\ \Omega$, and standard arm $S = 676\ \Omega$.

> [!question]- Part 1. Find the coil resistance $R_m$ (in $\Omega$) and the parallel shunt resistance $R_{sh}$ (in $\text{m}\Omega$) needed for a $0\text{-}1\text{ A}$ DC ammeter.
> **Hint**
>
> $R_m = V_m/I_m$ and $R_{sh} = I_m R_m/(I - I_m)$.
>
> **Work**
>
> $R_m = 100/2 = 50.0\ \Omega$; $R_{sh} = \frac{(0.002)(50.0)}{ 1 - 0.002} \times 1000 = 100.20\text{ m}\Omega$.
>
> **Answer:** $R_m = 50.00$ Ohm; $R_sh = 100.20$ mOhm

> [!question]- Part 2. Find the series multiplier resistance $R_{\text{mult}}$ (in $\text{k}\Omega$) for a $0\text{-}200\text{ V}$ DC voltmeter and its sensitivity $S_v$ (in $\Omega/\text{V}$).
> **Hint**
>
> $R_{\text{mult}} = (V - V_m)/I_m$ and $S_v = 1/I_m$.
>
> **Work**
>
> $R_{\text{mult}} = \frac{ 200 - 0.100}{ 0.002} = 99.950\text{ k}\Omega$; $S_v = \frac{1}{ 0.002} = 500\ \Omega/\text{V}$.
>
> **Answer:** $R_mult = 99.950$ kOhm; $S_v = 500.0$ Ohm/V

> [!question]- Part 3. Find the unknown resistance $R_x$ (in $\Omega$) at Wheatstone bridge null.
> **Hint**
>
> $R_x = (P/Q)\cdot S$.
>
> **Work**
>
> $R_x = \frac{ 200}{ 1000}(676) = 135.2\ \Omega$.
>
> **Answer:** $R_x = 135.2$ Ohm

### EID1P7

In a boiler flue-gas monitoring loop: (a) a thermocouple with mean Seebeck sensitivity $S = 41\ \mu\text{V}/{}^\circ\text{C}$ has its reference junction at $30\,^\circ\text{C}$ and hot junction at $495\,^\circ\text{C}$; (b) a Pt100 RTD ($R_0 = 100\ \Omega$ at $0\,^\circ\text{C}$, $\alpha = 0.00385\ /{}^\circ\text{C}$) reads $R_T = 190.00\ \Omega$; (c) a linear $4\text{-}20\text{ mA}$ temperature transmitter calibrated for $0$ to $400\,^\circ\text{C}$ outputs $8.0\text{ mA}$.

> [!question]- Part 1. Find the thermocouple Seebeck output EMF $E$ in mV.
> **Hint**
>
> $E = S(T_1 - T_0)$ (divide $\mu\text{V}$ by $1000$ for mV).
>
> **Work**
>
> $E = (41 \times 10^{-3}\text{ mV}/{}^\circ\text{C})(495 - 30) = 19.07\text{ mV}$.
>
> **Answer:** $E = 19.07$ mV

> [!question]- Part 2. Find the process temperature $T_{\text{RTD}}$ indicated by the Pt100 RTD in $^\circ\text{C}$.
> **Hint**
>
> $T = [(R_T/R_0) - 1]/\alpha$ with $R_0 = 100\ \Omega$ and $\alpha = 0.00385\ /{}^\circ\text{C}$.
>
> **Work**
>
> $T_{\text{RTD}} = \frac{(190.00/100) - 1}{0.00385} = 233.8\,^\circ\text{C}$.
>
> **Answer:** $T_RTD = 233.8$ degC

> [!question]- Part 3. Find the indicated temperature $T_{\text{tx}}$ from the $4\text{-}20\text{ mA}$ transmitter in $^\circ\text{C}$.
> **Hint**
>
> $T_{\text{tx}} = T_{\min} + \frac{I - 4}{16}(T_{\max} - T_{\min})$.
>
> **Work**
>
> $T_{\text{tx}} = 0 + \frac{ 8.0 - 4}{16}(400 - 0) = 100.0\,^\circ\text{C}$.
>
> **Answer:** $T_tx = 100.0$ degC


## Terms

> [!question]- EID1T1. Four atomic quantum numbers ($n, l, m_l, m_s$)
> Principal ($n$) sets shell and total energy; azimuthal ($l$) sets subshell shape and magnitude of orbital angular momentum; magnetic ($m_l$) sets spatial direction of orbital angular momentum; spin ($m_s$) sets electron spin angular momentum ($+1/2$ or $-1/2$).

> [!question]- EID1T2. Work function ($\phi$) and cold-cathode lamp
> The work function is the minimum discrete energy needed to liberate an electron from a solid surface into free space. A cold-cathode lamp (standard board example: neon lamp) produces glow discharge by high-field gas ionization without a heated filament.

> [!question]- EID1T3. Extrinsic $n$-type vs. $p$-type semiconductor
> Doping silicon with pentavalent donors (P, As, Sb) creates $n$-type material with electrons as majority carriers; doping with trivalent acceptors (B, Al, Ga) creates $p$-type material with holes as majority carriers. Both stay electrically neutral.

> [!question]- EID1T4. Depletion region and barrier potential ($V_B$)
> The thin space-charge zone of uncovered immobile ions at a p-n junction that opposes further carrier diffusion. Room-temperature barrier (knee) potential is about $0.7\text{ V}$ for silicon and $0.3\text{ V}$ for germanium.

> [!question]- EID1T5. Zener diode
> A heavily doped silicon p-n junction designed to operate continuously in reverse breakdown to clamp load voltage at a steady $V_Z$ (Zener effect below $\approx 5\text{ V}$, avalanche effect above $\approx 6\text{ V}$).

> [!question]- EID1T6. BJT vs. FET (JFET and MOSFET)
> A BJT is a current-controlled bipolar device (emitter, base, collector) where base current $I_B$ governs $I_C$. A FET is a voltage-controlled unipolar device (gate, drain, source) with very high input impedance ($10^8$ to $10^{14}\ \Omega$) where $V_{GS}$ controls channel current.

> [!question]- EID1T7. SCR, DIAC, TRIAC, and UJT
> An SCR is a unidirectional $p$-$n$-$p$-$n$ latching switch held ON until $I_A < I_H$; a DIAC is a two-terminal bidirectional breakover trigger; a TRIAC acts like two anti-parallel SCRs for full-wave AC power control; a UJT is a negative-resistance trigger device for relaxation oscillators.

> [!question]- EID1T8. Op-amp virtual short and slew rate (SR)
> With negative feedback, an ideal op-amp enforces $v_+ = v_-$ (virtual short, or virtual ground when $v_+ = 0$) with $i_+ = i_- = 0$. Slew rate is the maximum output rate of change $\text{SR} = (dv_{\text{out}}/dt)_{\max}$ in $\text{V}/\mu\text{s}$.

> [!question]- EID1T9. Universal logic gates and combinational vs. sequential circuits
> NAND and NOR are universal gates because either alone can build any Boolean function. Combinational circuits depend only on present inputs (no memory), whereas sequential circuits use clocked flip-flops whose next state depends on inputs and stored state.

> [!question]- EID1T10. PMMC (D'Arsonval) vs. Moving-Iron (MI) indicating movement
> PMMC responds to average current ($T_d \propto I$), reads DC only, has a linear scale, and uses eddy-current damping. Moving-iron responds to $I^2$ ($T_d \propto I^2$), reads true RMS on both DC and AC, has a cramped low-end scale, and uses air-friction damping.

> [!question]- EID1T11. Active vs. passive transducer and instrumentation relay
> Active transducers (thermocouple, piezoelectric) generate voltage without external power; passive transducers (RTD, thermistor, strain gauge) vary $R$, $L$, or $C$ and need excitation. In instrumentation, a relay is a device whose function is to pass on information in an unchanged or modified form.

> [!question]- EID1T12. Seebeck effect, optical pyrometer, hot-wire anemometer, and pneumercator
> The Seebeck effect generates EMF from a temperature difference between dissimilar-metal junctions (thermocouple). An optical pyrometer reads furnace temperature by matching visible luminosity; a hot-wire anemometer measures flow velocity via convective heat loss; a pneumercator measures liquid tank level via hydrostatic air pressure.


## Theory check

> [!question]- EID1C1. Why does heating an intrinsic silicon crystal lower its electrical resistance, whereas heating a copper wire raises its resistance?
> Copper already has a fixed high density of free electrons, so heating increases lattice scattering and raises resistance (PTC). Intrinsic silicon has few free carriers at room temperature, so heating breaks covalent bonds exponentially faster than scattering grows, increasing carrier density and lowering resistance (NTC).

> [!question]- EID1C2. Is an $n$-type silicon crystal negatively charged and a $p$-type crystal positively charged?
> No. Both $n$-type and $p$-type semiconductors remain electrically neutral overall because every donated free electron leaves behind a fixed positive donor ion, and every mobile hole matches a fixed negative acceptor ion.

> [!question]- EID1C3. Why does a two-diode center-tapped full-wave rectifier require twice the diode PIV of a four-diode bridge rectifier?
> In a center-tapped circuit, the conducting diode places the full peak voltage of one half-winding across the load while the other half-winding adds in series across the reverse-biased diode, giving $\text{PIV} = 2V_{sm}$. In a bridge, each non-conducting diode sees only $V_{sm}$.

> [!question]- EID1C4. What happens if a Zener diode is connected in forward bias instead of reverse bias, and when does a Zener shunt regulator lose regulation?
> Forward-biasing a Zener turns it into an ordinary $0.7\text{ V}$ silicon diode rather than a $V_Z$ clamp. In reverse bias, regulation is lost whenever load resistance drops too low (or $V_{\text{in}}$ drops too low) so that $I_{\text{total}} < V_Z/R_L$ and Zener current $I_Z$ falls to zero.

> [!question]- EID1C5. Compare Common-Base (CB), Common-Emitter (CE), and Common-Collector (CC) BJT amplifiers by phase inversion, power gain, and main role.
> Only CE produces a $180^\circ$ phase inversion and delivers the highest power gain (general-purpose amplifier). CB is $0^\circ$ in phase with very low input impedance (RF stages). CC (emitter follower) is $0^\circ$ in phase with unity voltage gain, high input impedance, and very low output impedance (impedance-matching buffer).

> [!question]- EID1C6. State the Barkhausen criterion for sustained sinusoidal oscillation, and explain how an SCR turns OFF after gate triggering.
> Barkhausen requires loop gain magnitude $|A\beta| = 1$ and total loop phase shift of $0^\circ$ or $360^\circ$ (positive feedback). Once triggered, an SCR gate loses control; it turns OFF only when anode current drops below the holding current $I_H$ (such as at an AC zero crossing).

> [!question]- EID1C7. What happens when an ideal linear op-amp gain formula predicts an output voltage larger than the DC power supply rails $\pm V_{CC}$?
> The op-amp saturates (clips) near the $\pm V_{CC}$ supply rail and leaves the linear region, so the virtual-short assumption no longer holds.

> [!question]- EID1C8. How does a JK flip-flop solve the limitation of an SR flip-flop, and why does that make it ideal for binary counters?
> In an SR flip-flop, $S = R = 1$ is invalid/forbidden. In a JK flip-flop, $J = K = 1$ cleanly toggles the output ($Q_{n+1} = \overline{Q}_n$) on every active clock edge, dividing the clock frequency by 2 per stage.

> [!question]- EID1C9. Why must a steam Bourdon-tube pressure gauge use a pigtail siphon loop, and why do industrial 4-20 mA loops use 4 mA instead of 0 mA for zero scale?
> The siphon loop traps condensed water as a thermal barrier so hot live steam does not anneal or distort the elastic Bourdon tube. Using $4\text{ mA}$ as a live zero lets the receiver immediately distinguish a valid zero-scale reading ($4\text{ mA}$) from a broken wire or dead transmitter ($0\text{ mA}$).
