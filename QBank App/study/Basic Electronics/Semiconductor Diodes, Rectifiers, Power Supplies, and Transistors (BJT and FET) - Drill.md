---
type: drill-set
generated: drill_to_md
drill: belec-semiconductor-diodes-rectifiers
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Basic Electronics
semester: 3rd Year - 1st Semester
topic: "Semiconductor Diodes, Rectifiers, Power Supplies, and Transistors (BJT and FET)"
companion: "[[Semiconductor Diodes, Rectifiers, Power Supplies, and Transistors (BJT and FET) - Reviewer]]"
tags:
  - drill
---
# Semiconductor Diodes, Rectifiers, Power Supplies, and Transistors (BJT and FET) - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Semiconductor Diodes, Rectifiers, Power Supplies, and Transistors (BJT and FET) - Reviewer]].

## Formulas from memory

> [!question]- SDR1F1. Shockley p-n junction diode current equation with thermal voltage $V_T$ and emission coefficient $\eta$
> $$I_D = I_S\left(e^{V_D/(\eta V_T)} - 1\right)$$ where $V_T = kT/q \approx 25\text{ mV}$ at $290\text{ K}$ ($26\text{ mV}$ at $300\text{ K}$).

> [!question]- SDR1F2. Diode small-signal junction dynamic resistance $r_j$, total AC resistance $r_{\text{ac}}$, and static DC resistance $R_D$
> $$r_j = \frac{\eta V_T}{I_D}, \qquad r_{\text{ac}} = r_j + r_B, \qquad R_D = \frac{V_D}{I_D}$$ where $r_B$ is the ohmic bulk resistance of the semiconductor body and contacts.

> [!question]- SDR1F3. Piecewise-linear DC diode loop current $I_D$, terminal voltage $V_D$, and LED series current-limiting resistor $R$
> $$I_D = \frac{V_S - V_B}{R + r_B}, \qquad V_D = V_B + I_D r_B, \qquad R = \frac{V_S - V_{\text{LED}}}{I_{\text{LED}}}$$ with $V_B \approx 0.7\text{ V}$ (Si) or $0.3\text{ V}$ (Ge).

> [!question]- SDR1F4. Unfiltered rectifier ripple factor $\gamma$ and rectification efficiency $\eta$ in terms of $I_{\text{dc}}$, $I_{\text{rms}}$, $R_L$, and $R_{\text{on}}$
> $$\gamma = \frac{I_{r(\text{rms})}}{I_{\text{dc}}} = \sqrt{\left(\frac{I_{\text{rms}}}{I_{\text{dc}}}\right)^2 - 1}, \qquad \eta = \frac{P_{\text{dc}}}{P_{\text{ac}}} = \frac{I_{\text{dc}}^2 R_L}{I_{\text{rms}}^2 (R_L + R_{\text{on}})}$$

> [!question]- SDR1F5. Unfiltered half-wave (HW) and single-phase full-wave (FW) rectifier $I_{\text{dc}}$, $I_{\text{rms}}$, $\gamma$, $\eta_{\max}$, and ripple frequency $f_r$
> Half-wave: $$I_{\text{dc}} = \frac{I_m}{\pi}, \quad I_{\text{rms}} = \frac{I_m}{2}, \quad \gamma = 1.211, \quad \eta_{\max} = 40.53\%, \quad f_r = f_{\text{in}}$$ Full-wave: $$I_{\text{dc}} = \frac{2I_m}{\pi}, \quad I_{\text{rms}} = \frac{I_m}{\sqrt{2}}, \quad \gamma = 0.483, \quad \eta_{\max} = 81.06\%, \quad f_r = 2f_{\text{in}}$$

> [!question]- SDR1F6. Three-phase six-pulse bridge rectifier ideal DC output voltage $V_{\text{dc}}$, ripple factor $\gamma$, ripple frequency $f_r$, and diode PIV
> $$V_{\text{dc}} = \frac{3\sqrt{2}}{\pi}V_{LL,\text{rms}} \approx 1.35\,V_{LL,\text{rms}}, \qquad \gamma = 0.042\ (4.2\%), \qquad f_r = 6f_{\text{in}}, \qquad \text{PIV} = \sqrt{2}\,V_{LL,\text{rms}}$$

> [!question]- SDR1F7. Shunt-capacitor filter triangular-ripple approximations for $V_{r(\text{pp})}$, $V_{\text{dc}}$, $V_{r(\text{rms})}$, and percent ripple
> $$V_{r(\text{pp})} \approx \frac{I_{\text{dc}}}{f_r C}, \qquad V_{\text{dc}} \approx V_m - \frac{V_{r(\text{pp})}}{2}, \qquad V_{r(\text{rms})} = \frac{V_{r(\text{pp})}}{2\sqrt{3}}, \qquad \text{\% Ripple} = \frac{V_{r(\text{rms})}}{V_{\text{dc}}} \times 100\%$$

> [!question]- SDR1F8. Percentage voltage regulation ($\%VR$) and practical Zener diode load voltage with dynamic resistance $r_z$
> $$\%VR = \frac{V_{\text{NL}} - V_{\text{FL}}}{V_{\text{FL}}} \times 100\%, \qquad V_L = V_{Z,\text{test}} + (I_Z - I_{Z,\text{test}})r_z$$ with KCL node current $I_S = I_Z + I_L$.

> [!question]- SDR1F9. BJT terminal KCL, $\alpha$-$\beta$ conversion identities, and common-emitter collector current including leakage ($I_{CBO}$, $I_{CEO}$)
> $$I_E = I_B + I_C, \qquad \beta = \frac{\alpha}{1 - \alpha}, \qquad \alpha = \frac{\beta}{\beta + 1}$$ $$I_{CEO} = (\beta + 1)I_{CBO} = \frac{I_{CBO}}{1 - \alpha}, \qquad I_C = \beta I_B + I_{CEO}$$

> [!question]- SDR1F10. BJT saturation switch collector current $I_{C(\text{sat})}$, DC load line equation, and thermal stability factor $S$
> $$I_{C(\text{sat})} = \frac{V_{CC} - V_{CE(\text{sat})}}{R_C}, \qquad V_{CE} = V_{CC} - I_C(R_C + R_E), \qquad S = \frac{\beta + 1}{1 + \beta\left(\dfrac{R_E}{R_E + R_B}\right)}$$

> [!question]- SDR1F11. Common-emitter (CE) small-signal emitter resistance $r'_e$, AC load $r_L$, and voltage gain $|A_v|$ with and without bypass capacitor $C_E$
> $$r'_e = \frac{25\text{ mV}}{I_{EQ}}, \qquad r_L = R_C \parallel R_L$$ Bypassed ($C_E$ present): $$|A_v| = \frac{r_L}{r'_e}, \quad r_{\text{in}} = R_B \parallel (\beta r'_e)$$ Unbypassed (no $C_E$): $$|A_v| = \frac{r_L}{r'_e + R_E}, \quad r_{\text{in}} = R_B \parallel [\beta(r'_e + R_E)]$$

> [!question]- SDR1F12. JFET and D-MOSFET Shockley drain-current equation, transconductance $g_m$, and maximum transconductance $g_{m0}$
> $$I_D = I_{DSS}\left(1 - \frac{V_{GS}}{V_{GS(\text{off})}}\right)^2, \qquad g_m = g_{m0}\left(1 - \frac{V_{GS}}{V_{GS(\text{off})}}\right), \qquad g_{m0} = \frac{2I_{DSS}}{|V_{GS(\text{off})}|}$$

> [!question]- SDR1F13. E-MOSFET saturation drain current $I_D$, conduction parameter $k$, transconductance $g_m$, and saturation condition
> $$I_D = k\left(V_{GS} - V_{GS(\text{th})}\right)^2, \qquad k = \frac{I_{D(\text{on})}}{\left(V_{GS(\text{on})} - V_{GS(\text{th})}\right)^2}, \qquad g_m = 2k\left(V_{GS} - V_{GS(\text{th})}\right)$$ Valid in saturation when $V_{GS} > V_{GS(\text{th})}$ and $V_{DS} \ge V_{GS} - V_{GS(\text{th})}$.


## Problems with fresh numbers

### SDR1P1

A silicon diode ($V_B = 0.7\text{ V}$, $V_T = 25\text{ mV}$, $\eta = 1$) carries a forward current of $I_F = 90\text{ mA}$ at $V_F = 1.30\text{ V}$, and a reverse leakage current of $I_R = 1.5\ \mu\text{A}$ at $V_R = 30\text{ V}$.

> [!question]- Part 1. Find its bulk resistance $r_B$ (in $\Omega$) and its reverse DC resistance $R_R$ (in $\text{M}\Omega$).
> **Hint**
>
> $r_B = (V_F - V_B)/I_F$ and $R_R = V_R / I_R$ (with $I_R$ in $\mu\text{A}$, $V_R / I_R$ gives $\text{M}\Omega$ directly).
>
> **Work**
>
> $r_B = (1.30 - 0.7)/(90 \times 10^{-3}) = 6.67\,\Omega$; $R_R = 30 / (1.5 \times 10^{-6}) = 20.00\text{ M}\Omega$
>
> **Answer:** $r_B = 6.667$ ohm; $R_R = 20.00$ Mohm

> [!question]- Part 2. Find the total AC dynamic resistance $r_{\text{ac}}$ (in $\Omega$) at forward currents $I_{D1} = 1.5\text{ mA}$ and $I_{D2} = 45\text{ mA}$.
> **Hint**
>
> $r_j = V_T / I_D$ and $r_{\text{ac}} = r_j + r_B$.
>
> **Work**
>
> At $1.5\text{ mA}$: $r_j = 25/1.5 = 16.67\,\Omega$, $r_{\text{ac}} = 16.67 + 6.67 = 23.33\,\Omega$. At $45\text{ mA}$: $r_j = 25/45 = 0.56\,\Omega$, $r_{\text{ac}} = 0.56 + 6.67 = 7.22\,\Omega$.
>
> **Answer:** $r_ac (at I_D1) = 23.33$ ohm; $r_ac (at I_D2) = 7.222$ ohm

### SDR1P2

Evaluate three silicon diode circuits ($V_B = 0.7\text{ V}$): (a) a DC loop with $V_S = 23\text{ V}$, series resistor $R = 220\,\Omega$, and diode bulk resistance $r_B = 20\,\Omega$; (b) a biased positive shunt clipper driven by $v_{\text{in}}(t) = 24\sin(\omega t)\text{ V}$ with cathode tied to $V_{\text{ref}} = +6.0\text{ V}$; and (c) an unbiased positive clamper ($R_L C \gg T$) driven by a $\pm 12\text{ V}$ AC wave.

> [!question]- Part 1. For the DC loop (a), find diode current $I_D$ (mA), terminal voltage $V_D$ (V), and diode power $P_D$ (mW).
> **Hint**
>
> $I_D = (V_S - V_B)/(R + r_B)$, $V_D = V_B + I_D r_B$, $P_D = V_D I_D$.
>
> **Work**
>
> $I_D = (23 - 0.7)/(220 + 20) = 92.92\text{ mA}$, $V_D = 0.7 + (92.92\times 10^{-3})(20) = 2.558\text{ V}$, $P_D = (2.558)(92.92) = 237.71\text{ mW}$
>
> **Answer:** $I_D = 92.92$ mA; $V_D = 2.558$ V; $P_D = 237.71$ mW

> [!question]- Part 2. For the biased positive shunt clipper (b), find $v_{\text{out,max}}$ and $v_{\text{out,min}}$ (in V).
> **Hint**
>
> The diode clamps the positive peak at $V_{\text{ref}} + V_B$ and stays open on the negative half-cycle.
>
> **Work**
>
> $v_{\text{out,max}} = 6.0 + 0.7 = 6.7\text{ V}$; $v_{\text{out,min}} = -24\text{ V}$
>
> **Answer:** $v_out,max = 6.700$ V; $v_out,min = -24.00$ V

> [!question]- Part 3. For the positive clamper (c), find steady-state capacitor voltage $V_C$ and maximum output voltage $v_{\text{out,max}}$ (in V).
> **Hint**
>
> $V_C = V_m - V_B$ on the negative half-cycle; on the positive peak, $v_{\text{out,max}} = V_m + V_C$.
>
> **Work**
>
> $V_C = 12 - 0.7 = 11.3\text{ V}$; $v_{\text{out,max}} = 12 + 11.3 = 23.3\text{ V}$
>
> **Answer:** $V_C = 11.30$ V; $v_out,max = 23.30$ V

### SDR1P3

A single-phase full-wave center-tap rectifier uses two diodes, each with forward dynamic resistance $r_d = 30\,\Omega$. The transformer secondary is rated $180\text{-}0\text{-}180\text{ V}$ (rms) and feeds a purely resistive load $R_L = 800\,\Omega$. Neglect the $0.7\text{ V}$ knee drop.

> [!question]- Part 1. Find the peak load current $I_{LM}$ (mA), DC load current $I_{\text{dc}}$ (mA), and DC load voltage $V_{\text{dc}}$ (V).
> **Hint**
>
> $V_{sm} = \sqrt{2}\,V_s$, $I_{LM} = V_{sm}/(R_L + r_d)$, $I_{\text{dc}} = 2I_{LM}/\pi$, $V_{\text{dc}} = I_{\text{dc}}R_L$.
>
> **Work**
>
> $V_{sm} = \sqrt{2}(180) = 254.56\text{ V}$, $I_{LM} = 254.56/(800+30) = 306.7\text{ mA}$, $I_{\text{dc}} = 2(306.7)/\pi = 195.2\text{ mA}$, $V_{\text{dc}} = 156.20\text{ V}$
>
> **Answer:** $I_LM = 306.7$ mA; $I_dc = 195.2$ mA; $V_dc = 156.20$ V

> [!question]- Part 2. Find the rms load current $I_{\text{rms}}$ (mA) and exact rms ripple voltage $V_{r(\text{rms})}$ (V).
> **Hint**
>
> $I_{\text{rms}} = I_{LM}/\sqrt{2}$ and $V_{r(\text{rms})} = \gamma V_{\text{dc}}$ with exact $\gamma = \sqrt{(\pi/(2\sqrt{2}))^2 - 1} \approx 0.4834$.
>
> **Work**
>
> $I_{\text{rms}} = 306.7/\sqrt{2} = 216.9\text{ mA}$; $V_{r(\text{rms})} = (0.4834)(156.20) = 75.51\text{ V}$
>
> **Answer:** $I_rms = 216.9$ mA; $V_r(rms) = 75.51$ V

> [!question]- Part 3. Find the rectification efficiency $\eta$ (%) and the required diode PIV (V).
> **Hint**
>
> $\eta = (8/\pi^2)\,[R_L/(R_L + r_d)] \times 100\%$ and center-tap $\text{PIV} = 2V_{sm}$.
>
> **Work**
>
> $\eta = 81.06\% \times 800/(800+30) = 78.13\%$; $\text{PIV} = 2(254.56) = 509.12\text{ V}$
>
> **Answer:** $eta = 78.13$ %; $PIV = 509.12$ V

### SDR1P4

(a) A $60\text{ Hz}$ full-wave bridge rectifier delivers peak voltage $V_m = 28.0\text{ V}$ into a $C = 680\ \mu\text{F}$ shunt filter capacitor supplying steady load current $I_{\text{dc}} = 180\text{ mA}$. (b) Separately, a Zener shunt regulator uses a diode rated $V_Z = 5.1\text{ V}$ at $I_{Z,\text{test}} = 30\text{ mA}$ with dynamic resistance $r_z = 3\,\Omega$, fed by a constant total current $I_{\text{tot}} = I_Z + I_L = 150\text{ mA}$ as the load varies from light load $I_{L,\text{LL}} = 10\text{ mA}$ to full load $I_{L,\text{FL}} = 110\text{ mA}$.

> [!question]- Part 1. For filter (a), find peak-to-peak ripple $V_{r(\text{pp})}$ (V), DC output $V_{\text{dc}}$ (V), and percent ripple (%).
> **Hint**
>
> Full-wave $f_r = 120\text{ Hz}$; $V_{r(\text{pp})} = I_{\text{dc}}/(f_r C)$, $V_{\text{dc}} = V_m - V_{r(\text{pp})}/2$, $V_{r(\text{rms})} = V_{r(\text{pp})}/(2\sqrt{3})$.
>
> **Work**
>
> $V_{r(\text{pp})} = (180\times 10^{-3})/(120 \times 680\times 10^{-6}) = 2.206\text{ V}$, $V_{\text{dc}} = 28.0 - 2.206/2 = 26.897\text{ V}$, $V_{r(\text{rms})} = 0.637\text{ V}$, ripple $= 2.37\%$
>
> **Answer:** $V_r(pp) = 2.206$ V; $V_dc = 26.897$ V; $Ripple = 2.367$ %

> [!question]- Part 2. For Zener regulator (b), find the load voltage at full load $V_{L,\text{FL}}$ and at light load $V_{L,\text{LL}}$ (in V).
> **Hint**
>
> $I_Z = I_{\text{tot}} - I_L$ and $V_L = V_{Z,\text{test}} + (I_Z - I_{Z,\text{test}})r_z$.
>
> **Work**
>
> At full load, $I_Z = 40\text{ mA}$, $V_{L,\text{FL}} = 5.1 + (40-30)(10^{-3})(3) = 5.13\text{ V}$. At light load, $I_Z = 140\text{ mA}$, $V_{L,\text{LL}} = 5.43\text{ V}$.
>
> **Answer:** $V_L,FL = 5.130$ V; $V_L,LL = 5.430$ V

> [!question]- Part 3. For Zener regulator (b), find the standard percentage voltage regulation $\%VR$ (using $V_{L,\text{FL}}$ base) and maximum Zener power $P_{Z,\max}$ (mW).
> **Hint**
>
> $\%VR = [(V_{L,\text{LL}} - V_{L,\text{FL}})/V_{L,\text{FL}}] \times 100\%$ and $P_{Z,\max} = V_{L,\text{LL}} I_{Z,\max}$ at light load.
>
> **Work**
>
> $\%VR = [(5.43 - 5.13)/5.13] \times 100\% = 5.85\%$; $P_{Z,\max} = (5.43)(140) = 760.2\text{ mW}$
>
> **Answer:** $%VR = 5.848$ %; $P_Z,max = 760.2$ mW

### SDR1P5

(a) In a common-base test, a BJT measures $I_C = 3.4800\text{ mA}$ and $I_E = 3.50\text{ mA}$ with reverse leakage $I_{CBO} = 0.015\text{ mA}$. It is then wired in common-emitter mode with $I_B = 35\ \mu\text{A}$. (b) Separately, an NPN switch ($\beta_{\min} = 40$, $V_{BE(\text{sat})} = 0.7\text{ V}$, $V_{CE(\text{sat})} = 0.2\text{ V}$) drives a $V_{CC} = 12\text{ V}$, $R_C = 120\,\Omega$ relay coil from a $V_{\text{in}} = 3.3\text{ V}$ logic output with an overdrive factor of $2$.

> [!question]- Part 1. For test (a), find $\alpha$, $\beta$, and open-base leakage current $I_{CEO}$ (mA).
> **Hint**
>
> $\alpha = (I_C - I_{CBO})/I_E$, $\beta = \alpha/(1-\alpha)$, $I_{CEO} = (\beta + 1)I_{CBO}$.
>
> **Work**
>
> $\alpha = (3.4800 - 0.015)/3.50 = 0.9900$, $\beta = 0.9900/(1-0.9900) = 99.0$, $I_{CEO} = (99.0+1)(0.015) = 1.50\text{ mA}$
>
> **Answer:** $alpha = 0.9900$; $beta = 99.00$; $I_CEO = 1.500$ mA

> [!question]- Part 2. For test (a) in common-emitter mode with $I_B = 35\ \mu\text{A}$, find the collector current $I_C$ (mA).
> **Hint**
>
> $I_C = \beta I_B + I_{CEO}$.
>
> **Work**
>
> $I_C = (99.0)(35 \times 10^{-3}) + 1.50 = 4.96\text{ mA}$
>
> **Answer:** $I_C = 4.965$ mA

> [!question]- Part 3. For relay switch (b), find $I_{C(\text{sat})}$ (mA), maximum base resistor $R_{B,\max}$ ($\Omega$), and saturation collector-emitter power $P_{\text{sat}}$ (mW).
> **Hint**
>
> $I_{C(\text{sat})} = (V_{CC}-0.2)/R_C$, $I_{B(\text{des})} = 2\,I_{C(\text{sat})}/\beta_{\min}$, $R_{B,\max} = (V_{\text{in}} - 0.7)/I_{B(\text{des})}$, $P_{\text{sat}} = 0.2\,I_{C(\text{sat})}$.
>
> **Work**
>
> $I_{C(\text{sat})} = (12-0.2)/120 = 98.33\text{ mA}$, $I_{B(\text{des})} = 4.917\text{ mA}$, $R_{B,\max} = (3.3-0.7)/(4.917\times 10^{-3}) = 528.8\,\Omega$, $P_{\text{sat}} = 0.2(98.33) = 19.7\text{ mW}$
>
> **Answer:** $I_C(sat) = 98.33$ mA; $R_B,max = 528.8$ ohm; $P_sat = 19.67$ mW

### SDR1P6

An emitter-feedback common-emitter amplifier has $V_{CC} = 20\text{ V}$, $R_B = 3.0\text{ M}\Omega$, $R_C = 8\text{ k}\Omega$, $R_E = 6\text{ k}\Omega$, AC-coupled load $R_L = 20\text{ k}\Omega$, and $\beta = 120$. Use the first-order DC approximation ($V_{BE} \approx 0\text{ V}$, $I_E \approx I_C$, $V_T = 25\text{ mV}$, $A_i \approx \beta$).

> [!question]- Part 1. Find DC base current $I_B$ ($\mu\text{A}$), collector current $I_C$ (mA), and emitter dynamic resistance $r'_e$ ($\Omega$).
> **Hint**
>
> $I_B = V_{CC}/(R_B + \beta R_E)$, $I_C = \beta I_B$, $r'_e = 25\text{ mV}/I_C$.
>
> **Work**
>
> $I_B = 20/(3000 + 120\times6) = 5.38\ \mu\text{A}$, $I_C = 0.645\text{ mA}$, $r'_e = 25/0.645 = 38.75\,\Omega$
>
> **Answer:** $I_B = 5.376$ uA; $I_C = 0.6452$ mA; $r'_e = 38.75$ ohm

> [!question]- Part 2. With emitter bypass capacitor $C_E$ connected, find AC input resistance $r_{\text{in}}$ (k$\Omega$), voltage gain $|A_v|$, and power gain $G_p$ (dB).
> **Hint**
>
> $r_L = R_C \parallel R_L$, $r_{\text{in}} = R_B \parallel (\beta r'_e)$, $|A_v| = r_L / r'_e$, $G_p = 10\log_{10}(\beta |A_v|)$.
>
> **Work**
>
> $r_L = 5.714\text{ k}\Omega$, $r_{\text{in}} = 4.64\text{ k}\Omega$, $|A_v| = 147.5$, $G_p = 10\log_{10}(120 \times 147.5) = 42.48\text{ dB}$
>
> **Answer:** $r_in = 4.643$ kohm; $|A_v| = 147.5$; $G_p = 42.48$ dB

> [!question]- Part 3. Without $C_E$, find the unbypassed voltage gain $|A_v|$, and find the DC thermal stability factor $S$.
> **Hint**
>
> $|A_v| = r_L / (r'_e + R_E)$ and $S = (\beta + 1)/[1 + \beta R_E/(R_E + R_B)]$.
>
> **Work**
>
> $|A_v| = 5.714\,\text{k}\Omega / (38.75\,\Omega + 6\,\text{k}\Omega) = 0.946$; $S = (120+1)/[1 + 120(6/(6+3000))] = 97.62$
>
> **Answer:** $|A_v| (unbypassed) = 0.9463$; $S = 97.62$

### SDR1P7

(a) An n-channel JFET self-bias amplifier has $V_{DD} = 20\text{ V}$, $R_D = 1.5\text{ k}\Omega$, $R_S = 300\,\Omega$, and measured drain current $I_D = 4.5\text{ mA}$ ($V_G = 0\text{ V}$). (b) Separately, an n-channel E-MOSFET has $V_{GS(\text{th})} = 2.0\text{ V}$ and $I_{D(\text{on})} = 4.0\text{ mA}$ at $V_{GS(\text{on})} = 5.5\text{ V}$, biased at $V_{GS} = 6.5\text{ V}$ with $V_{DD} = 15\text{ V}$, $R_D = 1.2\text{ k}\Omega$, and $R_S = 0\,\Omega$.

> [!question]- Part 1. For JFET (a), find $V_S$, $V_{DS}$, and $V_{GS}$ (in V).
> **Hint**
>
> $V_S = I_D R_S$, $V_D = V_{DD} - I_D R_D$, $V_{DS} = V_D - V_S$, and $V_{GS} = -V_S$.
>
> **Work**
>
> $V_S = (4.5\text{ mA})(300\,\Omega) = 1.35\text{ V}$, $V_D = 13.25\text{ V}$, $V_{DS} = 11.90\text{ V}$, $V_{GS} = -1.35\text{ V}$
>
> **Answer:** $V_S = 1.350$ V; $V_DS = 11.90$ V; $V_GS = -1.350$ V

> [!question]- Part 2. For E-MOSFET (b), find the conduction parameter $k$ ($\text{mA/V}^2$) and drain current $I_D$ (mA).
> **Hint**
>
> $k = I_{D(\text{on})}/(V_{GS(\text{on})} - V_{GS(\text{th})})^2$ and $I_D = k(V_{GS} - V_{GS(\text{th})})^2$.
>
> **Work**
>
> $k = 4.0/(5.5 - 2.0)^2 = 0.3265\text{ mA/V}^2$; $I_D = (0.3265)(6.5 - 2.0)^2 = 6.61\text{ mA}$
>
> **Answer:** $k = 0.3265$ mA/V^2; $I_D = 6.612$ mA

> [!question]- Part 3. For E-MOSFET (b), find $V_{DS}$ and the saturation boundary $V_{DS(\text{sat})} = V_{GS} - V_{GS(\text{th})}$ (in V).
> **Hint**
>
> $V_{DS} = V_{DD} - I_D R_D$; saturation holds if $V_{DS} \ge V_{DS(\text{sat})}$.
>
> **Work**
>
> $V_{DS} = 15 - (6.61)(1.2) = 7.07\text{ V}$; $V_{DS(\text{sat})} = 6.5 - 2.0 = 4.50\text{ V}$
>
> **Answer:** $V_DS = 7.065$ V; $V_DS(sat) = 4.500$ V


## Terms

> [!question]- SDR1T1. Intrinsic vs. extrinsic semiconductor (n-type and p-type)
> Pure (intrinsic) silicon ($E_g \approx 1.1\text{ eV}$) has equal free electrons and holes ($n_i = p_i$) and a negative temperature coefficient of resistance. Pentavalent donors (P, As, Sb) create n-type silicon (electron majority); trivalent acceptors (B, Al, Ga, In) create p-type silicon (hole majority), and both remain electrically neutral overall.

> [!question]- SDR1T2. Depletion region and barrier potential ($V_B$)
> Carrier diffusion and recombination across a p-n junction leave behind immobile positive donor ions on the n-side and negative acceptor ions on the p-side, forming a carrier-free depletion region whose internal electric field settles at $V_B \approx 0.7\text{ V}$ (Si) or $0.3\text{ V}$ (Ge) at $25\,^\circ\text{C}$.

> [!question]- SDR1T3. Static (DC) resistance vs. dynamic (AC) resistance of a diode
> Static DC resistance is the ratio $R_D = V_D / I_D$ at a single operating point, whereas small-signal dynamic AC resistance is the local slope $r_{\text{ac}} = dV_D/dI_D = \eta V_T/I_D + r_B$, which is typically much smaller than $R_D$.

> [!question]- SDR1T4. Clipper (limiter) vs. clamper (DC restorer)
> A clipper uses diodes and resistors (no capacitor) to slice off waveform peaks above or below a threshold, reducing the peak-to-peak swing. A clamper adds a series capacitor ($R_L C \gg T$) to preserve the full peak-to-peak swing while shifting the DC baseline vertically.

> [!question]- SDR1T5. Zener diode and its two reverse breakdown mechanisms
> A heavily doped diode built to operate safely in reverse breakdown at a sharp Zener voltage $V_Z$ for voltage regulation and clamping: below about $5\text{ V}$ it relies on Zener quantum tunneling, and above about $6\text{ V}$ it relies on avalanche multiplication.

> [!question]- SDR1T6. LED vs. photodiode
> An LED is a forward-biased direct-bandgap diode ($1.8\text{–}3.6\text{ V}$) that emits photons during carrier recombination and requires a series current-limiting resistor. A photodiode operates in reverse (or zero) bias so incident photons create electron-hole pairs in the depletion region, generating photocurrent proportional to light irradiance.

> [!question]- SDR1T7. Schottky, varactor (varicap), and tunnel (Esaki) diodes
> A Schottky diode is a metal-to-n-type junction with low forward drop ($0.2\text{–}0.4\text{ V}$) and fast majority-carrier switching; a varactor acts as a reverse-biased voltage-controlled capacitor for RF tuning; a tunnel diode uses ultra-heavy doping to create a negative-resistance region for microwave oscillators.

> [!question]- SDR1T8. Peak Inverse Voltage (PIV) of a rectifier diode
> The maximum reverse-bias voltage a blocking diode must withstand without breaking down during the non-conducting half-cycle ($V_{sm}$ for resistive half-wave and bridge, $2V_{sm}$ for center-tap full-wave and capacitor-filtered half-wave).

> [!question]- SDR1T9. Four operating regions of a Bipolar Junction Transistor (BJT)
> Cutoff (BE reverse, CB reverse: open switch), Active (BE forward, CB reverse: linear amplifier, $I_C = \beta I_B$), Saturation (BE forward, CB forward: closed switch, $V_{CE(\text{sat})} \approx 0.2\text{ V}$), and Reverse-active (BE reverse, CB forward: low $\beta_R$).

> [!question]- SDR1T10. Common-Base (CB), Common-Emitter (CE), and Common-Collector (CC) BJT configurations
> CB has low input impedance, unity current gain, high voltage gain, and no inversion; CE has moderate input impedance, high voltage and current gain, and $180^\circ$ phase inversion; CC (emitter follower) has high input impedance, low output impedance, and $A_v \approx 1$ for buffering.

> [!question]- SDR1T11. Thermal runaway and thermal stability factor ($S$)
> Thermal runaway is a self-reinforcing rise in junction temperature and collector current $I_C$ that can destroy a BJT. The stability factor $S = \partial I_C / \partial I_{CBO}$ measures bias sensitivity, ranging from $1$ (ideal) to $\beta + 1$ (unstabilized fixed bias).

> [!question]- SDR1T12. JFET vs. D-MOSFET vs. E-MOSFET
> All three are unipolar, voltage-controlled transistors with $I_G \approx 0$. A JFET conducts strictly in depletion mode via a reverse-biased p-n gate; a D-MOSFET has an insulated $\text{SiO}_2$ gate and a built-in channel usable in both depletion and enhancement modes; an E-MOSFET has no channel at $V_{GS} = 0\text{ V}$ and conducts only when $V_{GS} > V_{GS(\text{th})}$.


## Theory check

> [!question]- SDR1C1. How does raising junction temperature affect a silicon diode's barrier potential $V_B$ and reverse saturation current $I_S$?
> At constant forward current, $V_B$ drops by about $2\text{ mV}/^\circ\text{C}$, while reverse saturation current $I_S$ approximately doubles for every $10\,^\circ\text{C}$ temperature rise.

> [!question]- SDR1C2. Why does adding a shunt filter capacitor double the diode PIV in a half-wave rectifier, while bridge rectifier PIV stays at $V_{sm}$?
> In a capacitor-filtered half-wave rectifier, the capacitor holds the cathode near $+V_{sm}$ while the transformer secondary swings to $-V_{sm}$ on the negative peak, placing $2V_{sm}$ across the single diode. In a bridge rectifier, the conducting diode pair clamps the blocking diodes to at most $V_{sm}$.

> [!question]- SDR1C3. Under what combination of input voltage and load current does a Zener shunt regulator dissipate its maximum power?
> At maximum input voltage $V_{\text{in,max}}$ and minimum (or zero, no-load) load current $I_{L,\min}$, because both conditions maximize $I_Z = (V_{\text{in}} - V_Z)/R_S - I_L$ and force the Zener to absorb all of the series current.

> [!question]- SDR1C4. Why can two discrete p-n junction diodes connected back-to-back not function as a BJT?
> Transistor action requires an ultra-thin, lightly doped shared base layer so $98\text{–}99.5\%$ of carriers injected by the emitter diffuse across to the reverse-biased collector junction before recombining. In two discrete diodes, carriers recombine in the thick bulk and wire connection.

> [!question]- SDR1C5. Why must a flyback (freewheeling) diode be wired in reverse-parallel across a relay coil driven by a BJT switch?
> When the BJT switches off, the collapsing magnetic field in the coil generates a high-voltage spike ($v = L\,di/dt$) that can punch through the collector-emitter junction; the flyback diode provides a safe circulating path to clamp that spike.

> [!question]- SDR1C6. Why does $I_C = \beta I_B$ fail once a BJT enters saturation?
> In saturation, both junctions are forward-biased and $V_{CE}$ hits its floor $V_{CE(\text{sat})} \approx 0.2\text{ V}$, so collector current is capped by the external supply and load resistor at $I_{C(\text{sat})} = (V_{CC} - 0.2)/R_C$ regardless of extra base current.

> [!question]- SDR1C7. If the emitter bypass capacitor $C_E$ in a common-emitter amplifier opens up, what happens to the DC Q-point, AC voltage gain $|A_v|$, and AC input resistance $r_{\text{in}}$?
> The DC Q-point does not change (capacitors are already open to DC), AC voltage gain $|A_v|$ drops sharply from $r_L/r'_e$ to $r_L/(r'_e + R_E)$, and AC input resistance $r_{\text{in}}$ increases sharply from $R_B \parallel (\beta r'_e)$ to $R_B \parallel [\beta(r'_e + R_E)]$.

> [!question]- SDR1C8. What is the key difference between the 'saturation' region of a BJT and the 'saturation' region of a JFET or MOSFET?
> In a BJT, saturation is the low-$V_{CE}$ closed-switch ON state ($V_{CE} \approx 0.2\text{ V}$). In a FET, saturation (pinch-off) is the high-$V_{DS}$ constant-current plateau used for linear amplification, whereas the low-$V_{DS}$ switch-ON state is called the ohmic (triode/linear) region.

> [!question]- SDR1C9. Why can power MOSFETs be paralleled directly for higher current without severe thermal runaway, unlike BJTs?
> Power MOSFETs have a positive temperature coefficient of on-resistance $R_{DS(\text{on})}$, so a hotter MOSFET increases its resistance and automatically sheds current to cooler parallel devices.
