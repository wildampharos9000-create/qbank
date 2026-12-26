---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Basic Electronics
topic: "Electronics & instrumentation devices"
drill: belec-semiconductor-diodes-rectifiers
lesson: "Semiconductor Diodes, Rectifiers, Power Supplies, and Transistors (BJT and FET)"
board-subject: MESL
tags:
  - basic-electronics
  - reviewer
  - mesl
  - diodes
  - rectifiers
  - power-supplies
  - bjt
  - fet
---

# Semiconductor Diodes, Rectifiers, Power Supplies, and Transistors (BJT and FET) - Reviewer

> [!abstract] What this lesson asks for
> - Intrinsic vs. extrinsic semiconductors, p-n junction barrier potential, and static vs. dynamic diode resistance.
> - Diode clippers, clampers, LED current-limiting resistors, and special-purpose diodes (Zener, Schottky, varactor, tunnel).
> - Half-wave, center-tap, bridge, and 3-phase rectifier DC output, rms value, ripple factor, efficiency, and PIV.
> - Shunt-capacitor filter ripple and Zener shunt regulator sizing (worst-case regulation and power).
> - BJT current gains ($\alpha$, $\beta$), leakage currents ($I_{CBO}$, $I_{CEO}$), and saturation relay-driver switch design.
> - BJT DC load line, thermal stability factor $S$, and common-emitter (CE) small-signal gain with and without bypass capacitor $C_E$.
> - JFET Shockley curve, self-bias, and E-MOSFET saturation check.

Full treatment, derivations, and complete worked steps: [[Semiconductor Diodes, Rectifiers, Power Supplies, and Transistors (BJT and FET)]].

## 1. Terms

- **Intrinsic / extrinsic semiconductor:** Pure silicon ($E_g \approx 1.1\text{ eV}$) has equal free electrons and holes and a negative temperature coefficient of resistance. Pentavalent donors (P, As, Sb) create **n-type** silicon (electron majority); trivalent acceptors (B, Ga, In) create **p-type** silicon (hole majority). Both remain electrically neutral.
- **Barrier potential ($V_B$) and depletion region:** Carrier diffusion across a p-n junction leaves fixed ions that block further flow once $V_B \approx 0.7\text{ V}$ (Si) or $0.3\text{ V}$ (Ge) at $25,^\circ\text{C}$. $V_B$ drops by about $2\text{ mV}/^\circ\text{C}$, and reverse leakage $I_S$ roughly doubles every $10,^\circ\text{C}$.
- **Clipper vs. clamper:** A clipper uses diodes and resistors (no capacitor) to slice peaks and alter peak-to-peak swing. A clamper adds a series capacitor ($R_L C \gg T$) to preserve peak-to-peak swing while shifting the DC baseline.
- **Special-purpose diodes:** **Zener** operates in reverse breakdown for voltage regulation ($<5\text{ V}$ tunneling, $>6\text{ V}$ avalanche). **LED** emits photons under forward bias ($1.8$ to $3.6\text{ V}$). **Photodiode** operates in reverse bias to sense light. **Schottky** is a metal-to-n junction with low drop ($0.2$ to $0.4\text{ V}$) and fast switching. **Varactor** acts as a reverse-bias voltage-controlled capacitor. **Tunnel (Esaki)** diode uses heavy doping for negative-resistance microwave switching.
- **Rectifier Peak Inverse Voltage (PIV):** Maximum reverse voltage a blocking diode must withstand on the non-conducting half-cycle.
- **BJT operating regions:** **Cutoff** (both junctions reverse, open switch); **Active** (BE forward, CB reverse, linear amplifier); **Saturation** (both forward, closed switch with $V_{CE(\text{sat})} \approx 0.2\text{ V}$); **Reverse-active** (BE reverse, CB forward, low $\beta_R$).
- **BJT configurations:** **CB** (low $r_{\text{in}}$, unity $A_i$, no inversion); **CE** (moderate $r_{\text{in}}$, high $A_v$ and $A_i$, $180^\circ$ inversion); **CC / emitter follower** (high $r_{\text{in}}$, low $r_{\text{out}}$, $A_v \approx 1$, buffer).
- **Thermal runaway and stability factor ($S$):** Self-reinforcing rise in $I_C$ and junction temperature; $S = \partial I_C / \partial I_{CBO}$ ranges from $1$ (ideal) to $\beta + 1$ (unstabilized fixed bias).
- **JFET vs. MOSFET:** Unipolar, voltage-controlled devices with $I_G \approx 0$. **JFET** and **D-MOSFET** have built-in channels and obey Shockley's curve. **E-MOSFET** has no channel at $V_{GS} = 0\text{ V}$ and conducts only when $V_{GS} > V_{GS(\text{th})}$.

## 2. Formulas

![[be-sd-01-pn-junction-vi-and-models.webp|420]]
*Figure 1. Si vs. Ge diode $V$-$I$ curves and the three piecewise-linear diode models.*

### Diodes and wave shaping

$$I_D = I_S\left(e^{V_D/(\eta V_T)} - 1\right), \qquad r_j = \frac{\eta V_T}{I_D}, \qquad r_{\text{ac}} = r_j + r_B$$

- Static DC resistance: $R_D = V_D / I_D$. Thermal voltage: $V_T = kT/q \approx 25\text{ mV}$ at $290\text{ K}$ ($26\text{ mV}$ at $300\text{ K}$).
- Piecewise-linear DC loop: $I_D = (V_S - V_B)/(R + r_B)$ and $V_D = V_B + I_D r_B$. LED resistor: $R = (V_S - V_{\text{LED}})/I_{\text{LED}}$.

### Rectifiers (unfiltered resistive load)

![[be-sd-03-rectifier-waveforms-comparison.webp|420]]
*Figure 2. Half-wave, single-phase full-wave, and three-phase six-pulse unfiltered rectifier waveforms.*

$$\gamma = \sqrt{\left(\frac{I_{\text{rms}}}{I_{\text{dc}}}\right)^2 - 1}, \qquad \eta = \frac{I_{\text{dc}}^2 R_L}{I_{\text{rms}}^2 (R_L + R_{\text{on}})}$$

| Topology | $I_{\text{dc}}$ | $I_{\text{rms}}$ | Ideal $V_{\text{dc}}$ | $\gamma$ | $\eta_{\max}$ | $f_r$ | PIV (resistive) | Practical drop |
| :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- |
| Half-wave (HW) | $I_m/\pi$ | $I_m/2$ | $V_{sm}/\pi$ | $1.211$ | $40.53\%$ | $f_{\text{in}}$ | $V_{sm}$ ($2V_{sm}$ w/ $C$) | $V_B$ |
| FW center-tap | $2I_m/\pi$ | $I_m/\sqrt{2}$ | $2V_{sm}/\pi$ | $0.483$ | $81.06\%$ | $2f_{\text{in}}$ | $2V_{sm}$ | $V_B$ |
| FW bridge | $2I_m/\pi$ | $I_m/\sqrt{2}$ | $2V_{sm}/\pi$ | $0.483$ | $81.06\%$ | $2f_{\text{in}}$ | $V_{sm}$ | $2V_B$ |
| 3-phase 6-pulse | $0.955,I_{m,LL}$ | $0.956,I_{m,LL}$ | $1.35,V_{LL,\text{rms}}$ | $0.042$ | $99.8\%$ | $6f_{\text{in}}$ | $\sqrt{2},V_{LL,\text{rms}}$ | $2V_B$ |

- Peak secondary voltage: $V_{sm} = \sqrt{2},V_{s,\text{rms}}$ (per half-winding for center-tap).

### Capacitor filter and Zener shunt regulator

![[be-sd-04-filter-ripple-and-zener-regulator.webp|420]]
*Figure 3. Shunt-capacitor filter ripple waveform and practical Zener shunt load characteristic.*

$$V_{r(\text{pp})} \approx \frac{I_{\text{dc}}}{f_r C}, \qquad V_{\text{dc}} \approx V_m - \frac{V_{r(\text{pp})}}{2}, \qquad V_{r(\text{rms})} = \frac{V_{r(\text{pp})}}{2\sqrt{3}}$$

- Percent ripple: $(V_{r(\text{rms})}/V_{\text{dc}}) \times 100\%$. Load regulation: $\%VR = [(V_{\text{NL}} - V_{\text{FL}})/V_{\text{FL}}] \times 100\%$.
- Zener regulator: $I_S = (V_{\text{in}} - V_Z)/R_S = I_Z + I_L$, $V_L = V_{Z,\text{test}} + (I_Z - I_{Z,\text{test}})r_z$, $P_Z = V_L I_Z$.

### BJT relations, stability, and CE small-signal model

![[be-sd-05-bjt-regions-and-loadline.webp|420]]
*Figure 4. Common-emitter NPN output curves with operating regions and DC load line.*

$$I_E = I_B + I_C, \qquad \beta = \frac{\alpha}{1 - \alpha}, \qquad \alpha = \frac{\beta}{\beta + 1}, \qquad I_C = \beta I_B + (\beta + 1)I_{CBO}$$

- DC load line: $V_{CE} = V_{CC} - I_C(R_C + R_E)$. Saturation switch: $I_{C(\text{sat})} = (V_{CC} - V_{CE(\text{sat})})/R_C$, $I_{B(\text{des})} = \text{ODF} \cdot I_{C(\text{sat})}/\beta_{\min}$ (ODF typically $2$ to $5$).

![[be-sd-06-bjt-stability-and-ce-tradeoff.webp|420]]
*Figure 5. Thermal stability factor $S$ vs. $R_B/R_E$ and CE bypass-capacitor gain vs. input-resistance trade-off.*

$$S = \frac{\beta + 1}{1 + \beta\left(\dfrac{R_E}{R_E + R_B}\right)}, \qquad r'_e = \frac{25\text{ mV}}{I_E}, \qquad r_L = R_C \parallel R_L$$

- Bypassed CE ($C_E$ installed): $|A_v| = r_L / r'_e$, $r_{\text{in}} = R_B \parallel (\beta r'_e)$.
- Unbypassed CE ($C_E$ removed): $|A_v| = r_L / (r'_e + R_E)$, $r_{\text{in}} = R_B \parallel [\beta(r'_e + R_E)]$.

### Field-Effect Transistors (JFET and E-MOSFET)

![[be-sd-07-jfet-mosfet-characteristics.webp|420]]
*Figure 6. JFET Shockley curve with self-bias line and E-MOSFET transfer curve.*

$$I_D = I_{DSS}\left(1 - \frac{V_{GS}}{V_{GS(\text{off})}}\right)^2, \qquad g_{m0} = \frac{2I_{DSS}}{|V_{GS(\text{off})}|}, \qquad I_D = k\left(V_{GS} - V_{GS(\text{th})}\right)^2$$

- JFET self-bias: $V_G = 0\text{ V}$, $V_S = I_D R_S$, $V_{GS} = -I_D R_S$.
- E-MOSFET constant: $k = I_{D(\text{on})}/(V_{GS(\text{on})} - V_{GS(\text{th})})^2$; saturation requires $V_{DS} \ge V_{GS} - V_{GS(\text{th})}$.

## 3. Worked answers

**1. Diode bulk, reverse, and AC resistance** (Si: $V_B = 0.7\text{ V}$, $I_F = 100\text{ mA}$ at $1.2\text{ V}$; $I_R = 1\ \mu\text{A}$ at $10\text{ V}$; $V_T = 25\text{ mV}$, $\eta = 1$)

- $r_B = (1.2\text{ V} - 0.7\text{ V}) / 0.100\text{ A} = \boxed{5.00,\Omega}$
- $R_R = 10\text{ V} / (1 \times 10^{-6}\text{ A}) = \boxed{10.00\text{ M}\Omega}$
- At $2.5\text{ mA}$: $r_j = 25\text{ mV} / 2.5\text{ mA} = 10.00,\Omega$; $r_{\text{ac}} = 10.00 + 5.00 = \boxed{15.00,\Omega}$
- At $25\text{ mA}$: $r_j = 25\text{ mV} / 25\text{ mA} = 1.00,\Omega$; $r_{\text{ac}} = 1.00 + 5.00 = \boxed{6.00,\Omega}$

**2. Diode loop, biased clipper, and positive clamper** (Si $V_B = 0.7\text{ V}$)

- DC loop ($12\text{ V}$, $470,\Omega$, $r_B = 10,\Omega$): $I_D = (12 - 0.7)/(470 + 10) = \boxed{23.54\text{ mA}}$
- $V_D = 0.7 + (0.02354\text{ A})(10,\Omega) = \boxed{0.935\text{ V}}$; $P_D = (0.9354\text{ V})(0.02354\text{ A}) = \boxed{22.02\text{ mW}}$
- Biased positive shunt clipper ($v_{\text{in}} = 15\sin\omega t\text{ V}$, $V_{\text{ref}} = +5\text{ V}$): $v_{\text{out,max}} = 5 + 0.7 = \boxed{+5.7\text{ V}}$, $v_{\text{out,min}} = \boxed{-15.0\text{ V}}$
- Positive clamper ($\pm 10\text{ V}$ peak): $V_C = 10 - 0.7 = \boxed{9.3\text{ V}}$; swing $\boxed{-0.7\text{ V} \text{ to } +19.3\text{ V}}$

**3. FW center-tap rectifier** ($300\text{-}0\text{-}300\text{ V rms}$, $r_d = 25,\Omega$, $R_L = 1\text{ k}\Omega$, ideal knee)

- $V_{sm} = \sqrt{2}(300\text{ V}) = 424.26\text{ V}$
- $I_{LM} = 424.26\text{ V} / (1000,\Omega + 25,\Omega) = \boxed{413.92\text{ mA}}$
- $I_{\text{dc}} = 2(0.41392\text{ A})/\pi = \boxed{263.51\text{ mA}}$; $V_{\text{dc}} = (0.26351\text{ A})(1000,\Omega) = \boxed{263.51\text{ V}}$
- $I_{\text{rms}} = 0.41392\text{ A}/\sqrt{2} = \boxed{292.68\text{ mA}}$; $V_{r(\text{rms})} = 0.4834(263.51\text{ V}) = \boxed{127.39\text{ V}}$
- $\eta = (8/\pi^2)(1000/1025) \times 100\% = \boxed{79.08\%}$; $\text{PIV} = 2(424.26\text{ V}) = \boxed{848.53\text{ V}}$

**4. Capacitor filter and Zener shunt regulator**

- Filter ($60\text{ Hz}$ FW, $V_m = 16.0\text{ V}$, $C = 1000\ \mu\text{F}$, $I_{\text{dc}} = 150\text{ mA}$, $f_r = 120\text{ Hz}$):
- $V_{r(\text{pp})} = 0.150\text{ A} / [(120\text{ Hz})(1000 \times 10^{-6}\text{ F})] = \boxed{1.250\text{ V}}$
- $V_{\text{dc}} = 16.0 - 1.250/2 = \boxed{15.375\text{ V}}$; $V_{r(\text{rms})} = 1.250/(2\sqrt{3}) = \boxed{0.361\text{ V}}$; ripple $= \boxed{2.35\%}$
- Zener ($V_Z = 6.8\text{ V}$ at $50\text{ mA}$, $r_z = 2,\Omega$, $I_{\text{tot}} = 150\text{ mA}$):
- At $I_L = 120\text{ mA}$ ($I_Z = 30\text{ mA}$): $V_{L,\text{FL}} = 6.8 + (0.030 - 0.050)(2) = \boxed{6.76\text{ V}}$
- At $I_L = 10\text{ mA}$ ($I_Z = 140\text{ mA}$): $V_{L,\text{LL}} = 6.8 + (0.140 - 0.050)(2) = \boxed{6.98\text{ V}}$
- $\%VR = (6.98 - 6.76)/6.76 \times 100\% = \boxed{3.25\%}$[^1]; $P_{Z,\max} = (6.98\text{ V})(0.140\text{ A}) = \boxed{977.2\text{ mW}}$

**5. BJT leakage and relay-driver switch**

- Leakage ($I_C = 2.98\text{ mA}$, $I_E = 3.00\text{ mA}$, $I_{CBO} = 0.01\text{ mA}$, $I_B = 30\ \mu\text{A}$):
- $\alpha = (2.98 - 0.01)/3.00 = \boxed{0.9900}$; $\beta = 0.9900/0.0100 = \boxed{99.0}$; $I_{CEO} = 0.01/(1 - 0.99) = \boxed{1.00\text{ mA}}$[^2]
- $I_C = 99.0(0.030\text{ mA}) + 1.00\text{ mA} = \boxed{3.97\text{ mA}}$
- Switch ($V_{CC} = 24\text{ V}$, $R_C = 120,\Omega$, $V_{\text{in}} = 5\text{ V}$, $\beta_{\min} = 50$, $\text{ODF} = 2$, $V_{CE(\text{sat})} = 0.2\text{ V}$):
- $I_{C(\text{sat})} = (24.0 - 0.2)/120 = \boxed{198.33\text{ mA}}$; $I_{B(\text{des})} = 2(198.33/50) = \boxed{7.933\text{ mA}}$
- $R_B \le (5.0 - 0.7)/0.007933 = \boxed{542.0,\Omega}$ (use standard $470,\Omega$); $P_{\text{sat}} = (0.2\text{ V})(0.19833\text{ A}) = \boxed{39.7\text{ mW}}$

**6. CE amplifier bypassed vs. unbypassed** ($V_{CC} = 30\text{ V}$, $R_B = 2\text{ M}\Omega$, $R_C = R_E = 10\text{ k}\Omega$, $R_L = 20\text{ k}\Omega$, $\beta = 100$, $V_{BE} \approx 0$)

- $I_B = 30 / (2\text{ M}\Omega + 100 \times 10\text{ k}\Omega) = \boxed{10.00\ \mu\text{A}}$; $I_C = 100(10\ \mu\text{A}) = \boxed{1.000\text{ mA}}$; $r'_e = 25\text{ mV}/1\text{ mA} = \boxed{25.00,\Omega}$
- $r_L = (10\text{ k}\Omega \parallel 20\text{ k}\Omega) = 6.667\text{ k}\Omega$; $S = 101 / [1 + 100(10/2010)] = \boxed{67.45}$
- Bypassed: $r_{\text{in}} = 2\text{ M}\Omega \parallel 2.50\text{ k}\Omega = \boxed{2.50\text{ k}\Omega}$; $|A_v| = 6666.7/25 = \boxed{266.7}$; $G_p = 10\log_{10}(100 \times 266.67) = \boxed{44.26\text{ dB}}$
- Unbypassed: $r_{\text{in}} = 2\text{ M}\Omega \parallel 1.0025\text{ M}\Omega = \boxed{667.8\text{ k}\Omega}$[^3]; $|A_v| = 6666.7/10{,}025 = \boxed{0.665}$

**7. JFET self-bias and E-MOSFET saturation**

- JFET ($V_{DD} = 12\text{ V}$, $R_D = 1.5\text{ k}\Omega$, $R_S = 500,\Omega$, $I_D = 4\text{ mA}$):
- $V_S = (0.004)(500) = \boxed{2.00\text{ V}}$; $V_D = 12 - (0.004)(1500) = \boxed{6.00\text{ V}}$; $V_{DS} = \boxed{4.00\text{ V}}$; $V_{GS} = \boxed{-2.00\text{ V}}$
- E-MOSFET ($V_{GS(\text{th})} = 2\text{ V}$, $I_{D(\text{on})} = 6\text{ mA}$ at $V_{GS(\text{on})} = 5\text{ V}$, $V_{GS} = 6\text{ V}$, $V_{DD} = 15\text{ V}$, $R_D = 1\text{ k}\Omega$):
- $k = 6.0 / (5.0 - 2.0)^2 = \boxed{0.6667\text{ mA/V}^2}$; $I_D = 0.6667(6.0 - 2.0)^2 = \boxed{10.67\text{ mA}}$
- $V_{DS} = 15 - (0.01067)(1000) = \boxed{4.33\text{ V}} \ge V_{GS} - V_{GS(\text{th})} = 4.00\text{ V}$ (saturated)

## 4. Traps

1. **Plugging rms voltage into rectifier DC formulas:** $V_{\text{dc}} = 2V_{sm}/\pi$ requires peak voltage $V_{sm} = \sqrt{2},V_{s,\text{rms}}$, not the nameplate rms value.
2. **Center-tap vs. bridge PIV:** Center-tap diodes need $\text{PIV} = 2V_{sm}$; bridge diodes need $\text{PIV} = V_{sm}$.
3. **Half-wave capacitor-filter PIV doubling:** A resistive HW diode sees $V_{sm}$, but adding a shunt filter capacitor raises PIV to $2V_{sm}$.
4. **Using $60\text{ Hz}$ in a full-wave filter:** Full-wave rectification doubles the ripple frequency to $f_r = 2f_{\text{in}} = 120\text{ Hz}$ on a $60\text{ Hz}$ grid.
5. **Subtracting only one $0.7\text{ V}$ drop in a silicon bridge:** Two diodes conduct in series per half-cycle, so peak output drops by $2V_B \approx 1.4\text{ V}$.
6. **Checking Zener power at full load:** Zener dissipation peaks at **no load** ($I_L = 0$) and maximum $V_{\text{in}}$.
7. **Confusing DC and AC diode resistance:** Static resistance is $R_D = V_D/I_D$; dynamic AC resistance is $r_j = \eta V_T/I_D$.
8. **Treating $I_{CEO} = I_{CBO}$:** Common-emitter leakage is multiplied by $(\beta + 1)$.
9. **Using $I_C = \beta I_B$ in BJT saturation:** Once saturated ($V_{CE} \approx 0.2\text{ V}$), $I_C$ is fixed by $(V_{CC} - 0.2)/R_C$.
10. **Confusing BJT and FET saturation:** BJT saturation is the closed-switch ON region (low $V_{CE}$); FET saturation (pinch-off) is the constant-current amplifier region (high $V_{DS}$).
11. **Applying Shockley's equation past pinch-off:** For $V_{GS} < V_{GS(\text{off})}$ (n-channel), $I_D = 0$.
12. **Omitting the flyback diode on inductive BJT loads:** Turning off a relay coil without a reverse-parallel clamping diode destroys the transistor.

[^1]: Standard IEEE base divides by $V_{L,\text{FL}} = 6.76\text{ V}$ ($3.25\%$); Theraja Example 56.1 divides by $V_{L,\text{LL}} = 6.98\text{ V}$ ($3.15\%$).

[^2]: Theraja Example 57.5 prints $1 - 0.09$ in the denominator while computing $1 - 0.99 = 0.01$ to get $1.00\text{ mA}$.

[^3]: Reading pack Worked Example 6(c) prints $672.2\text{ k}\Omega$ for $(2\text{ M}\Omega) \parallel (1.0025\text{ M}\Omega)$; exact calculation gives $667.8\text{ k}\Omega$.
