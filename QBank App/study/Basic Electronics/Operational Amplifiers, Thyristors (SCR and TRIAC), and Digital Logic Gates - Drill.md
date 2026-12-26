---
type: drill-set
generated: drill_to_md
drill: belec-operational-amplifiers-thyristors
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Basic Electronics
semester: 3rd Year - 1st Semester
topic: "Operational Amplifiers, Thyristors (SCR and TRIAC), and Digital Logic Gates"
companion: "[[Operational Amplifiers, Thyristors (SCR and TRIAC), and Digital Logic Gates - Reviewer]]"
tags:
  - drill
---
# Operational Amplifiers, Thyristors (SCR and TRIAC), and Digital Logic Gates - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Operational Amplifiers, Thyristors (SCR and TRIAC), and Digital Logic Gates - Reviewer]].

## Formulas from memory

> [!question]- OTD1F1. Exact closed-loop voltage gain $A_{CL}$ of a negative-feedback op-amp with open-loop gain $A_{OL}$ and feedback factor $\beta$
> $$A_{CL} = \frac{A_{OL}}{1 + A_{OL}\beta}$$ When $A_{OL}\beta \gg 1$, this simplifies to $A_{CL} \approx 1/\beta$.

> [!question]- OTD1F2. Ideal inverting amplifier voltage gain $A_v$, output voltage $v_{\text{out}}$, and input resistance $R_{\text{in}}$
> $$A_v = -\frac{R_f}{R_1}, \qquad v_{\text{out}} = -\frac{R_f}{R_1}\,v_{\text{in}}, \qquad R_{\text{in}} = R_1$$ The minus sign indicates a $180^\circ$ phase inversion.

> [!question]- OTD1F3. Ideal non-inverting amplifier voltage gain $A_v$, input resistance $R_{\text{in}}$, and voltage follower output
> $$A_v = 1 + \frac{R_f}{R_1}, \qquad R_{\text{in}} \to \infty$$ Setting $R_f = 0$ and $R_1 \to \infty$ gives the unity-gain voltage follower $v_{\text{out}} = v_{\text{in}}$ ($A_v = +1$).

> [!question]- OTD1F4. Inverting summing amplifier output voltage and matched difference amplifier output voltage
> Summer: $$v_{\text{out}} = -R_f\left(\frac{v_1}{R_1} + \frac{v_2}{R_2} + \dots + \frac{v_n}{R_n}\right)$$ Matched difference amplifier ($R_2/R_1 = R_4/R_3$): $$v_{\text{out}} = \frac{R_2}{R_1}(v_2 - v_1)$$

> [!question]- OTD1F5. Overall differential voltage gain $A_v$ of a three-op-amp instrumentation amplifier (INA)
> $$A_v = \left(1 + \frac{2R_1}{R_{\text{gain}}}\right)\left(\frac{R_3}{R_2}\right)$$ where $R_1$ is the matched input-stage feedback resistor, $R_{\text{gain}}$ sets the gain, and $R_3/R_2$ is the subtractor ratio.

> [!question]- OTD1F6. Ideal inverting op-amp integrator and inverting differentiator output voltage equations
> Integrator: $$v_{\text{out}}(t) = -\frac{1}{R_1 C}\int_0^t v_{\text{in}}(\tau)\,d\tau + v_{\text{out}}(0)$$ Differentiator: $$v_{\text{out}}(t) = -R_f C\,\frac{dv_{\text{in}}(t)}{dt}$$

> [!question]- OTD1F7. Symmetric Schmitt trigger thresholds ($V_{\text{UTP}}, V_{\text{LTP}}$) and hysteresis width ($V_H$) for inverting and non-inverting forms
> Inverting: $$V_{\text{UTP}} = +\frac{R_1}{R_1 + R_2}V_{\text{sat}}, \qquad V_{\text{LTP}} = -V_{\text{UTP}}$$ Non-inverting ($R_2 > R_1$): $$V_{\text{UTP}} = +\frac{R_1}{R_2}V_{\text{sat}}, \qquad V_{\text{LTP}} = -V_{\text{UTP}}$$ Hysteresis width in both: $V_H = V_{\text{UTP}} - V_{\text{LTP}}$.

> [!question]- OTD1F8. Practical op-amp CMRR (linear and dB), gain-bandwidth product (GBW), and slew-rate full-power bandwidth ($f_{\max}$)
> $$\text{CMRR} = \frac{A_d}{A_{cm}}, \qquad \text{CMRR}_{\text{dB}} = 20\log_{10}\left(\frac{A_d}{A_{cm}}\right)$$ $$|A_{CL}|\cdot f_{3\text{dB}} = \text{GBW}, \qquad f_{\max} = \frac{\text{SR}}{2\pi V_p}$$ with $\text{SR}$ in $\text{V/s}$ and $V_p$ as peak output voltage.

> [!question]- OTD1F9. Op-amp DC output offset voltage due to $V_{IO}$ and ideal bias-compensation resistor $R_{\text{comp}}$
> $$V_{\text{out(offset)}} = \left(1 + \frac{R_f}{R_1}\right)V_{IO}, \qquad R_{\text{comp}} = R_1 \parallel R_f = \frac{R_1 R_f}{R_1 + R_f}$$

> [!question]- OTD1F10. SCR two-transistor anode current equation and the regenerative latching condition
> $$I_A = \frac{\alpha_2 I_G + I_{CBO1} + I_{CBO2}}{1 - (\alpha_1 + \alpha_2)}$$ The SCR latches ON regeneratively as $\alpha_1 + \alpha_2 \to 1$, and physically $I_L > I_H$.

> [!question]- OTD1F11. Half-wave SCR and full-wave/TRIAC phase-controlled $V_{\text{dc}}$ and $V_{\text{rms}}$ equations for firing angle $\alpha$
> Half-wave SCR: $$V_{\text{dc,HW}} = \frac{V_m}{2\pi}(1 + \cos\alpha), \qquad V_{\text{rms,HW}} = V_m\sqrt{\frac{1}{4\pi}\left[(\pi - \alpha) + \frac{\sin 2\alpha}{2}\right]}$$ Full-wave SCR / TRIAC: $$V_{\text{dc,FW}} = \frac{V_m}{\pi}(1 + \cos\alpha), \qquad V_{\text{rms,FW}} = V_m\sqrt{\frac{1}{2\pi}\left[(\pi - \alpha) + \frac{\sin 2\alpha}{2}\right]}$$ with $V_m = \sqrt{2}V_{\text{rms,in}}$ and $\alpha$ in radians inside $(\pi - \alpha)$.

> [!question]- OTD1F12. UJT intrinsic stand-off ratio ($\eta$), peak firing voltage ($V_P$), and relaxation oscillator period ($T$)
> $$\eta = \frac{R_{B1}}{R_{B1} + R_{B2}}, \qquad V_P = \eta V_{BB} + V_D, \qquad T \approx R_E C \ln\left(\frac{1}{1 - \eta}\right)$$ with $V_D \approx 0.7\text{ V}$.

> [!question]- OTD1F13. Digital logic noise margins, De Morgan's theorems, and MOD-$N$ counter flip-flop count and output frequency
> Noise margins: $\text{NM}_H = V_{OH} - V_{IH}$ and $\text{NM}_L = V_{IL} - V_{OL}$. De Morgan: $\overline{A + B} = \overline{A}\cdot\overline{B}$ and $\overline{A\cdot B} = \overline{A} + \overline{B}$. Counter: $2^{n-1} < N \le 2^n$ (so $n = \lceil\log_2 N\rceil$) and $f_{\text{out}} = f_{\text{clk}}/N$.


## Problems with fresh numbers

### OTD1P1

An ideal op-amp operates from $\pm 12\text{ V}$ rails with saturation limits $\pm V_{\text{sat}} = \pm 10.5\text{ V}$. First, it is wired as an inverting amplifier with $R_1 = 5.0\text{ k}\Omega$, $R_f = 25.0\text{ k}\Omega$, and $v_{\text{in}} = +0.40\text{ V}$. Second, a separate three-input inverting summing amplifier uses $R_f = 50\text{ k}\Omega$ with $R_1 = 20\text{ k}\Omega$ ($v_1 = 1.8\text{ V}$), $R_2 = 50\text{ k}\Omega$ ($v_2 = -2.2\text{ V}$), and $R_3 = 100\text{ k}\Omega$ ($v_3 = 1.2\text{ V}$).

> [!question]- Part 1. Find the ideal inverting voltage gain $A_v$ and output voltage $v_{\text{out}}$ (in V) of the first amplifier.
> **Hint**
>
> $A_v = -R_f/R_1$ and $v_{\text{out}} = A_v v_{\text{in}}$; confirm $|v_{\text{out}}| \le 10.5\text{ V}$.
>
> **Work**
>
> $A_v = -25.0/5.0 = -5.00$; $v_{\text{out}} = (-5.00)(0.40) = -2.00\text{ V}$ (within $\pm 10.5\text{ V}$).
>
> **Answer:** $Av = -5.000$; $vout = -2.000$ V

> [!question]- Part 2. Find the feedback current $i_f$ (in $\mu\text{A}$) and output voltage $v_{\text{out,sum}}$ (in V) of the three-input summing amplifier.
> **Hint**
>
> $i_f = v_1/R_1 + v_2/R_2 + v_3/R_3$ and $v_{\text{out,sum}} = -R_f i_f$.
>
> **Work**
>
> $i_f = \frac{ 1.8 }{20\text{ k}\Omega} + \frac{ -2.2 }{50\text{ k}\Omega} + \frac{ 1.2 }{100\text{ k}\Omega} = 58.0\ \mu\text{A}$; $v_{\text{out,sum}} = -(50\text{ k}\Omega)(58.0\ \mu\text{A}) = -2.90\text{ V}$.
>
> **Answer:** $if = 58.00$ uA; $vout_sum = -2.900$ V

### OTD1P2

A three-op-amp instrumentation amplifier has input-stage resistors $R_1 = 15\text{ k}\Omega$ and $R_{\text{gain}} = 15\text{ k}\Omega$, followed by a matched subtractor with $R_2 = 10\text{ k}\Omega$ and $R_3 = 40\text{ k}\Omega$, amplifying a $v_d = 6\text{ mV}$ bridge signal. Separately, a non-inverting Schmitt trigger with $\pm V_{\text{sat}} = \pm 13.5\text{ V}$ uses $R_1 = 10\text{ k}\Omega$ from $v_{\text{in}}$ to the $+$ pin and $R_2 = 30\text{ k}\Omega$ from $v_{\text{out}}$ to the $+$ pin (with the $-$ pin grounded).

> [!question]- Part 1. Find the instrumentation amplifier differential gain $A_v$ and output voltage $v_{\text{out}}$ (in V).
> **Hint**
>
> $A_v = (1 + 2R_1/R_{\text{gain}})(R_3/R_2)$ and $v_{\text{out}} = A_v v_d$.
>
> **Work**
>
> $A_v = (1 + 2(15)/15)(40/10) = 12.00$; $v_{\text{out}} = (12.00)(6\times 10^{-3}) = 0.072\text{ V}$.
>
> **Answer:** $Av = 12.00$; $vout = 0.07200$ V

> [!question]- Part 2. Find the Schmitt trigger upper trigger point $V_{\text{UTP}}$ (in V) and hysteresis width $V_H$ (in V).
> **Hint**
>
> For a non-inverting Schmitt trigger, $V_{\text{UTP}} = (R_1/R_2)V_{\text{sat}}$ and $V_H = 2 V_{\text{UTP}}$.
>
> **Work**
>
> $V_{\text{UTP}} = (10/30)(13.5) = 4.50\text{ V}$; $V_H = 2(4.50) = 9.00\text{ V}$.
>
> **Answer:** $V_UTP = 4.500$ V; $V_H = 9.000$ V

### OTD1P3

A non-inverting amplifier uses $R_1 = 2.0\text{ k}\Omega$ and $R_f = 48.0\text{ k}\Omega$ with an op-amp rated at $\text{GBW} = 1.5\text{ MHz}$, $\text{SR} = 3.0\text{ V}/\mu\text{s}$, $\text{CMRR}_{\text{dB}} = 96\text{ dB}$, and input offset voltage $V_{IO} = 3.5\text{ mV}$. The output drives a sinusoidal signal of peak amplitude $V_p = 9.0\text{ V}$, and $60\text{ Hz}$ common-mode noise of $v_{cm,\text{in}} = 2.5\text{ V}_{\text{rms}}$ appears on both inputs.

> [!question]- Part 1. Find the small-signal $-3\text{ dB}$ bandwidth $f_{3\text{dB}}$ (in kHz) and the slew-rate full-power bandwidth $f_{\max}$ (in kHz).
> **Hint**
>
> $A_{CL} = 1 + R_f/R_1$, $f_{3\text{dB}} = \text{GBW}/A_{CL}$, and $f_{\max} = \text{SR}/(2\pi V_p)$.
>
> **Work**
>
> $A_{CL} = 1 + 48.0/2.0 = 25.00$; $f_{3\text{dB}} = 1.5\times 10^3 / 25.00 = 60.00\text{ kHz}$; $f_{\max} = (3.0\times 10^6)/(2\pi \cdot 9.0) = 53.05\text{ kHz}$.
>
> **Answer:** $f_3dB = 60.00$ kHz; $f_max = 53.05$ kHz

> [!question]- Part 2. Find the common-mode output hum voltage $v_{cm,\text{out}}$ (in $\text{mV}_{\text{rms}}$) and worst-case DC output offset $V_{\text{out(offset)}}$ (in mV).
> **Hint**
>
> $\text{CMRR} = 10^{\text{CMRR}_{\text{dB}}/20}$, $v_{cm,\text{out}} = (A_{CL}/\text{CMRR})v_{cm,\text{in}}$, and $V_{\text{out(offset)}} = A_{CL} V_{IO}$.
>
> **Work**
>
> $\text{CMRR} = 10^{ 96/20 } = 63,095.7$; $v_{cm,\text{out}} = (25.00/63,095.7)(2.5\times 10^3) = 0.99\text{ mV}_{\text{rms}}$; $V_{\text{out(offset)}} = (25.00)(3.5) = 87.5\text{ mV}$.
>
> **Answer:** $v_cm,out = 0.9906$ mV_rms; $V_out(offset) = 87.50$ mV

### OTD1P4

An SCR switches a DC resistive load $R_L = 150\,\Omega$ from a $V_S = 48\text{ V}$ DC supply. Its ratings are on-state drop $V_{AK(\text{on})} = 1.5\text{ V}$, latching current $I_L = 40\text{ mA}$, holding current $I_H = 20\text{ mA}$, and gate trigger voltage $V_{GT} = 1.0\text{ V}$. A $V_{G,\text{src}} = 10\text{ V}$ trigger pulse drives a gate current of $I_G = 40\text{ mA}$.

> [!question]- Part 1. After firing, find the steady-state anode current $I_A$ (in mA) and load power $P_L$ (in W).
> **Hint**
>
> $I_A = (V_S - V_{AK(\text{on})})/R_L$ and $P_L = I_A^2 R_L$.
>
> **Work**
>
> $I_A = (48 - 1.5)/150 = 0.310\text{ A} = 310.0\text{ mA}$; $P_L = (0.310)^2(150) = 14.42\text{ W}$.
>
> **Answer:** $I_A = 310.0$ mA; $P_L = 14.42$ W

> [!question]- Part 2. Find the maximum load resistance $R_{L,\max(\text{latch})}$ (in $\Omega$) that still permits latching, and the required series gate resistor $R_G$ (in $\Omega$).
> **Hint**
>
> $R_{L,\max(\text{latch})} = (V_S - V_{AK(\text{on})})/I_L$ and $R_G = (V_{G,\text{src}} - V_{GT})/I_G$.
>
> **Work**
>
> $R_{L,\max(\text{latch})} = (48 - 1.5)/(40\times 10^{-3}) = 1,162.5\,\Omega$; $R_G = (10 - 1.0)/(40\times 10^{-3}) = 225.0\,\Omega$.
>
> **Answer:** $R_L,max(latch) = 1,162.5$ ohm; $R_G = 225.0$ ohm

### OTD1P5

A resistive industrial heater ($R_L = 50\,\Omega$) connects to a $240\text{ V}_{\text{rms}}$, $60\text{ Hz}$ AC mains supply through an ideal phase-angle controller set to firing angle $\alpha = 105^\circ$.

> [!question]- Part 1. If controlled by a half-wave SCR, find the average DC load voltage $V_{\text{dc,HW}}$ (in V) and RMS load voltage $V_{\text{rms,HW}}$ (in V).
> **Hint**
>
> $V_m = \sqrt{2}V_{\text{rms,in}}$, $V_{\text{dc,HW}} = \frac{V_m}{2\pi}(1+\cos\alpha)$, and $V_{\text{rms,HW}} = V_m\sqrt{\frac{1}{4\pi}[(\pi - \alpha) + \frac{1}{2}\sin 2\alpha]}$ with $\alpha$ in radians.
>
> **Work**
>
> $V_m = \sqrt{2}(240) = 339.41\text{ V}$; $V_{\text{dc,HW}} = 40.04\text{ V}$; $V_{\text{rms,HW}} = 98.53\text{ V}$.
>
> **Answer:** $V_dc,HW = 40.04$ V; $V_rms,HW = 98.53$ V

> [!question]- Part 2. If controlled by a symmetrical TRIAC, find the RMS load voltage $V_{\text{rms,TRIAC}}$ (in V) and average heater power $P_{\text{TRIAC}}$ (in W).
> **Hint**
>
> $V_{\text{rms,TRIAC}} = \sqrt{2}\,V_{\text{rms,HW}}$ and $P_{\text{TRIAC}} = V_{\text{rms,TRIAC}}^2 / R_L$.
>
> **Work**
>
> $V_{\text{rms,TRIAC}} = 139.34\text{ V}$; $P_{\text{TRIAC}} = (139.34)^2/50 = 388.3\text{ W}$.
>
> **Answer:** $V_rms,TRIAC = 139.34$ V; $P_TRIAC = 388.3$ W

### OTD1P6

A UJT relaxation oscillator used to fire an SCR gate operates from $V_{BB} = 18\text{ V}$ with intrinsic stand-off ratio $\eta = 0.75$, emitter diode drop $V_D = 0.7\text{ V}$, timing resistor $R_E = 10.0\text{ k}\Omega$, and timing capacitor $C = 0.47\ \mu\text{F}$.

> [!question]- Part 1. Find the peak-point firing voltage $V_P$ (in V).
> **Hint**
>
> $V_P = \eta V_{BB} + V_D$.
>
> **Work**
>
> $V_P = (0.75)(18) + 0.7 = 14.20\text{ V}$.
>
> **Answer:** $V_P = 14.20$ V

> [!question]- Part 2. Find the relaxation-oscillator pulse period $T$ (in ms) and firing frequency $f$ (in Hz).
> **Hint**
>
> $T \approx R_E C \ln(1/(1-\eta))$ and $f = 1/T$.
>
> **Work**
>
> $T = (10.0\text{ k}\Omega)(0.47\ \mu\text{F})\ln(1/(1-0.75)) = 6.52\text{ ms}$; $f = 1000/6.52 = 153.5\text{ Hz}$.
>
> **Answer:** $T = 6.516$ ms; $f = 153.5$ Hz

### OTD1P7

An asynchronous binary ripple counter with $n = 4$ edge-triggered toggle flip-flops is driven by a clock frequency $f_{\text{clk}} = 48\text{ kHz}$. In a second configuration, an asynchronous NAND reset truncates the same $n$-flip-flop counter into a MOD-$10$ frequency divider.

> [!question]- Part 1. For the natural $4$-bit binary counter, find the modulus, maximum decimal count, and MSB output frequency $f_{\text{MSB}}$ (in kHz).
> **Hint**
>
> $\text{MOD} = 2^n$, max count $= 2^n - 1$, and $f_{\text{MSB}} = f_{\text{clk}}/2^n$.
>
> **Work**
>
> $\text{MOD} = 2^{ 4 } = 16$; max count $= 16 - 1 = 15$; $f_{\text{MSB}} = 48/16 = 3.000\text{ kHz}$.
>
> **Answer:** $MOD = 16.00$; $Max count = 15.00$; $f_MSB = 3.000$ kHz

> [!question]- Part 2. For the truncated MOD-$10$ counter, find the number of unused (skipped) states and the output frequency $f_{\text{out}}$ (in kHz).
> **Hint**
>
> Skipped states $= 2^n - N$ and $f_{\text{out}} = f_{\text{clk}}/N$.
>
> **Work**
>
> Skipped states $= 16 - 10 = 6$; $f_{\text{out}} = 48/10 = 4.800\text{ kHz}$.
>
> **Answer:** $Skipped states = 6.000$; $f_out = 4.800$ kHz


## Terms

> [!question]- OTD1T1. Operational amplifier (op-amp)
> A high-gain differential integrated-circuit amplifier containing a differential input stage, an intermediate high-gain voltage stage, and a low-impedance class-AB push-pull output stage.

> [!question]- OTD1T2. Virtual short and virtual ground
> Under negative feedback in the linear region ($|v_{\text{out}}| < V_{\text{sat}}$), $v_+ = v_-$ and $i_+ = i_- = 0$. When the $+$ pin is grounded ($v_+ = 0$), the $-$ pin sits at $0\text{ V}$ (virtual ground) without drawing pin current.

> [!question]- OTD1T3. Voltage follower (unity-gain buffer)
> A non-inverting op-amp with $A_v = +1$ ($v_{\text{out}} = v_{\text{in}}$) that converts a high source impedance into a near-zero output impedance so the load does not pull down the sensor voltage.

> [!question]- OTD1T4. Schmitt trigger
> A comparator with positive feedback to the non-inverting ($+$) pin that splits the switching threshold into $V_{\text{UTP}}$ and $V_{\text{LTP}}$ (hysteresis $V_H$) to prevent output chatter on noisy signals.

> [!question]- OTD1T5. Common-Mode Rejection Ratio (CMRR)
> The ratio of differential voltage gain $A_d$ to common-mode gain $A_{cm}$, measuring how strongly an op-amp rejects noise shared equally by both inputs.

> [!question]- OTD1T6. Slew rate (SR)
> The maximum rate of change of an op-amp output voltage ($dv_{\text{out}}/dt|_{\max}$, typically in $\text{V}/\mu\text{s}$), imposed by the internal current charging the compensating capacitor.

> [!question]- OTD1T7. Silicon-Controlled Rectifier (SCR)
> A four-layer ($p$-$n$-$p$-$n$), three-junction, unidirectional latching thyristor (Anode, Cathode, Gate) triggered ON by a brief gate pulse and turned OFF only when external commutation drops $I_A < I_H$.

> [!question]- OTD1T8. Latching current ($I_L$) vs. holding current ($I_H$)
> $I_L$ is the minimum anode current needed during turn-on to stay latched after the gate pulse ends; $I_H$ is the minimum anode current needed during conduction to stay ON. Always $I_L > I_H$.

> [!question]- OTD1T9. Commutation (natural vs. forced)
> Turning a conducting SCR OFF by forcing $I_A < I_H$ for at least turn-off time $t_q$: natural (line) commutation happens automatically at AC zero crossings, whereas DC circuits require forced commutation.

> [!question]- OTD1T10. Unijunction Transistor (UJT)
> A single-junction, three-terminal ($E, B_1, B_2$) negative-resistance trigger device used in relaxation oscillators to fire sharp, steep-edged pulses into an SCR gate.

> [!question]- OTD1T11. DIAC and TRIAC
> A DIAC is a two-terminal bidirectional breakover diode ($V_{BO} \approx 28\text{ to }36\text{ V}$) with no gate lead; a TRIAC is a three-terminal bidirectional AC switch (MT1, MT2, G) equivalent to two anti-parallel SCRs.

> [!question]- OTD1T12. Flip-flop vs. latch
> A latch is level-sensitive (output responds whenever enable is active), whereas a flip-flop is edge-triggered (output $Q$ updates only on the rising or falling clock transition).


## Theory check

> [!question]- OTD1C1. Why does the ideal op-amp virtual-short rule ($v_+ = v_-$) fail in a Schmitt trigger or a rail-clipped amplifier?
> Virtual short relies on active negative feedback keeping $v_{\text{out}}$ between $\pm V_{\text{sat}}$. Positive feedback (Schmitt trigger) drives regenerative latching to the rails, and saturation breaks the feedback loop.

> [!question]- OTD1C2. Why is a three-op-amp instrumentation amplifier preferred over a single-op-amp difference amplifier for a Wheatstone bridge?
> Its two input buffer-gain op-amps provide near-infinite input impedance on both bridge leads (preventing bridge loading), and a single resistor $R_{\text{gain}}$ adjusts differential gain without re-matching multiple resistors.

> [!question]- OTD1C3. Why do practical op-amp integrators add a large parallel resistor $R_p$ across $C$, while practical differentiators add a small series resistor $R_s$ in front of $C$?
> Parallel $R_p$ caps DC gain so tiny input offset voltages do not integrate the output into rail saturation. Series $R_s$ caps high-frequency gain so high-frequency electrical noise is not amplified sharply.

> [!question]- OTD1C4. If an op-amp stage has $f_{3\text{dB}} = 40\text{ kHz}$ and slew-rate limit $f_{\max} = 9.95\text{ kHz}$ at $V_p = 8\text{ V}$, what happens to an $8\text{ V}_{\text{pk}}$, $25\text{ kHz}$ sine wave?
> It suffers slew-rate distortion and flattens toward a triangular wave. The true undistorted frequency limit is always the lower of $f_{3\text{dB}}$ (gain-limited) and $f_{\max}$ (amplitude-limited).

> [!question]- OTD1C5. What happens if gate current is removed from a latched DC SCR, and what circuit prevents false $dv/dt$ firing?
> Removing gate current has no effect; the SCR stays ON until external commutation drops $I_A < I_H$. A series $RC$ snubber network connected across anode and cathode limits $dv/dt$ to prevent false firing.

> [!question]- OTD1C6. Why is a DIAC placed in series with a TRIAC gate in AC dimmer and heater controls?
> A DIAC breaks over symmetrically at about $\pm 30\text{ V}$ on both positive and negative AC half-cycles, firing equal gate pulses in both directions and preventing asymmetric DC offset in inductive loads.

> [!question]- OTD1C7. How do 5 V TTL and 5 V CMOS compare in noise margin and static power consumption?
> Standard 5 V CMOS has much wider noise margins ($1.45\text{ V}$ vs. $0.4\text{ V}$ for TTL) and near-zero static power because its complementary MOSFETs draw negligible steady-state DC current.

> [!question]- OTD1C8. Which logic gates are universal, and why must Karnaugh map headers follow Gray code ($00, 01, 11, 10$)?
> Only NAND and NOR are individually universal gates. Gray-code headers ensure any two physically adjacent K-map cells (including wrap-around edges) differ in exactly one variable so grouping eliminates that variable.

> [!question]- OTD1C9. How does $J=K=1$ in a JK flip-flop differ from $S=R=1$ in an SR flip-flop, and which state is decoded to reset a MOD-$N$ counter?
> $S=R=1$ is invalid (ambiguous) in an SR flip-flop, whereas $J=K=1$ is a valid toggle state ($Q_{n+1} = \overline{Q}_n$) in a JK flip-flop. A truncated MOD-$N$ counter decodes state $N$ (not $N-1$) to reset immediately after displaying $0$ through $N-1$.
