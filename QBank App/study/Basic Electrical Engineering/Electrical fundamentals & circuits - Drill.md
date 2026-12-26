---
type: drill-set
generated: drill_to_md
drill: bee-electrical-fundamentals-and-circuits
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Basic Electrical Engineering
semester: 2nd Year - 2nd Semester
topic: "Electrical fundamentals & circuits"
companion: "[[Electrical fundamentals & circuits - Reviewer]]"
tags:
  - drill
---
# Electrical fundamentals & circuits - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Electrical fundamentals & circuits - Reviewer]].

## Formulas from memory

> [!question]- BEE1F1. Wire resistance in terms of resistivity $\rho$, length $L$, and circular diameter $d$, plus diameter scaling for two wires of the same material and length
> $$R = \rho\frac{L}{A} = \frac{4\rho L}{\pi d^2}, \qquad \frac{R_1}{R_2} = \left(\frac{d_2}{d_1}\right)^2$$ with $R$ in $\Omega$, $\rho$ in $\Omega\cdot\text{m}$, and $L, d$ in $\text{m}$.

> [!question]- BEE1F2. Temperature effect on resistance and the inferred zero-resistance ratio for annealed copper
> $$R_2 = R_1\left[1 + \alpha_1(T_2 - T_1)\right], \qquad \frac{R_2}{R_1} = \frac{234.5 + T_2}{234.5 + T_1}$$ where $T_1, T_2$ are in $^\circ\text{C}$ and $\alpha_1$ is in $^\circ\text{C}^{-1}$.

> [!question]- BEE1F3. Series voltage divider rule and two-branch parallel current divider rule
> $$V_k = V_s\frac{R_k}{R_{\text{tot}}}, \qquad I_1 = I_T\frac{R_2}{R_1 + R_2}$$ Notice the current divider puts the opposite resistor $R_2$ in the numerator.

> [!question]- BEE1F4. Delta-to-Wye ($\Delta \to Y$) and Wye-to-Delta ($Y \to \Delta$) resistance transformations (and equal-resistor shortcut)
> $$R_1 = \frac{R_b R_c}{R_a + R_b + R_c}, \qquad R_a = \frac{R_1 R_2 + R_2 R_3 + R_3 R_1}{R_1}$$ For three identical resistors, $R_\Delta = 3 R_Y$.

> [!question]- BEE1F5. Maximum Power Transfer condition, maximum load power $P_{\max}$, and efficiency $\eta$ for a DC Thevenin network
> $$R_L = R_{\text{th}}, \qquad P_{\max} = \frac{V_{\text{th}}^2}{4 R_{\text{th}}}, \qquad \eta = 50\%$$

> [!question]- BEE1F6. DC electrical power relations, Joule heating of water, and electrical horsepower conversion
> $$P = VI = I^2 R = \frac{V^2}{R}, \qquad \eta_{\text{th}} I^2 R t = m c_p \Delta T$$ with $1\text{ hp} = 746\text{ W}$, $1\text{ kWh} = 3.6\text{ MJ}$, and $c_p = 4187\text{ J/(kg}\cdot\text{K)}$ for water.

> [!question]- BEE1F7. Coulomb's law, parallel-plate capacitance, and energy stored in a capacitor
> $$F = \frac{q_1 q_2}{4\pi\varepsilon_0\varepsilon_r d^2}, \qquad C = \frac{\varepsilon_0\varepsilon_r A}{d}, \qquad W_C = \frac{1}{2}CV^2 = \frac{Q^2}{2C}$$ with $\varepsilon_0 = 8.854 \times 10^{-12}\text{ F/m}$.

> [!question]- BEE1F8. First-order RC and RL time constants and charging/discharging exponential equations
> $$\tau_{RC} = RC, \qquad \tau_{RL} = \frac{L}{R}$$ Charging: $y(t) = Y_{\infty}(1 - e^{-t/\tau})$; discharging: $y(t) = Y_0 e^{-t/\tau}$ ($63.2\%$ at $1\tau$, $99.3\%$ at $5\tau$).

> [!question]- BEE1F9. Magnetic circuit Ohm's law analogy, coil self-inductance $L$, Faraday's law, and stored magnetic energy $W_L$
> $$\mathcal{F} = NI, \quad \mathcal{R}_m = \frac{\ell}{\mu_0\mu_r A}, \quad \Phi = \frac{\mathcal{F}}{\mathcal{R}_m}, \quad L = \frac{N^2}{\mathcal{R}_m}, \quad e = -N\frac{d\Phi}{dt} = -L\frac{di}{dt}, \quad W_L = \frac{1}{2}LI^2$$ with $\mu_0 = 4\pi \times 10^{-7}\text{ H/m}$.

> [!question]- BEE1F10. Sinusoidal RMS value, half-cycle average value, form factor, and crest factor
> $$V_{\text{rms}} = \frac{V_m}{\sqrt{2}} \approx 0.707 V_m, \qquad V_{\text{avg}} = \frac{2 V_m}{\pi} \approx 0.637 V_m$$ Form factor $= 1.11$; Crest (peak) factor $= \sqrt{2} \approx 1.414$.

> [!question]- BEE1F11. Series RLC impedance magnitude $Z$, resonant frequency $f_0$, AC power triangle, and shunt-capacitor PF correction
> $$Z = \sqrt{R^2 + (X_L - X_C)^2}, \quad f_0 = \frac{1}{2\pi\sqrt{LC}}, \quad P = VI\cos\theta, \quad Q_c = P(\tan\theta_1 - \tan\theta_2), \quad C_{\text{corr}} = \frac{Q_c}{\omega V^2}$$

> [!question]- BEE1F12. Balanced three-phase Wye and Delta line-to-phase relations, total power, and two-wattmeter phase angle formula
> Wye: $V_L = \sqrt{3}V_p,\; I_L = I_p$; Delta: $V_L = V_p,\; I_L = \sqrt{3}I_p$. $$P = \sqrt{3}V_L I_L \cos\theta = W_1 + W_2, \qquad \tan\theta = \sqrt{3}\frac{W_1 - W_2}{W_1 + W_2}$$


## Problems with fresh numbers

### BEE1P1

(a) Two circular wires of the same length and material have resistances $R_A = 8\;\Omega$ and $R_B = 14\;\Omega$, with wire A having diameter $d_A = 3.0\text{ mm}$. (b) An annealed copper motor winding ($T_0 = -234.5^\circ\text{C}$) has a resistance of $R_1 = 25\;\Omega$ at $T_1 = 15^\circ\text{C}$ and heats up to $T_2 = 80^\circ\text{C}$.

> [!question]- Part 1. Find the diameter $d_B$ of wire B in $\text{mm}$.
> **Hint**
>
> $R_A / R_B = (d_B / d_A)^2 \implies d_B = d_A \sqrt{R_A / R_B}$
>
> **Work**
>
> $d_B = (3.0)\sqrt{8 / 14} = 2.27\text{ mm}$
>
> **Answer:** $d_B = 2.268$ mm

> [!question]- Part 2. Find the winding resistance $R_2$ at $80^\circ\text{C}$ in $\Omega$.
> **Hint**
>
> $R_2 = R_1 (234.5 + T_2) / (234.5 + T_1)$
>
> **Work**
>
> $R_2 = (25)\frac{234.5 + 80}{234.5 + 15} = 31.51\;\Omega$
>
> **Answer:** $R_2 = 31.51$ ohm

### BEE1P2

Resistors $R_1 = 6\;\Omega$ and $R_2 = 8\;\Omega$ are connected in parallel, and this combination is connected in series with $R_3 = 12\;\Omega$ across a $220\text{ V}$ DC supply.

> [!question]- Part 1. Find the total equivalent resistance $R_{\text{eq}}$ in $\Omega$.
> **Hint**
>
> $R_{\text{eq}} = \frac{R_1 R_2}{R_1 + R_2} + R_3$
>
> **Work**
>
> $R_{\text{par}} = \frac{(6)(8)}{6 + 8} = 3.4286\;\Omega$, so $R_{\text{eq}} = 3.4286 + 12 = 15.43\;\Omega$
>
> **Answer:** $R_eq = 15.43$ ohm

> [!question]- Part 2. Find the total supply current $I_T$ and the current $I_1$ through $R_1$ in $\text{A}$.
> **Hint**
>
> $I_T = V_s / R_{\text{eq}}$ and $I_1 = I_T R_2 / (R_1 + R_2)$
>
> **Work**
>
> $I_T = 220 / 15.4286 = 14.26\text{ A}$; $I_1 = (14.2593)\frac{8}{6 + 8} = 8.15\text{ A}$
>
> **Answer:** $I_T = 14.26$ A; $I_1 = 8.148$ A

### BEE1P3

A $36\text{ V}$ ideal DC source feeds $R_1 = 10\;\Omega$ connected to node A. Resistor $R_2 = 14\;\Omega$ connects node A to ground (terminal b), and $R_3 = 8\;\Omega$ connects node A to output terminal a. A load resistor $R_L = 12\;\Omega$ is placed across terminals a-b.

> [!question]- Part 1. Find the Thevenin voltage $V_{\text{th}}$ (in $\text{V}$) and Thevenin resistance $R_{\text{th}}$ (in $\Omega$) seen by $R_L$.
> **Hint**
>
> With $R_L$ removed, $V_{\text{th}} = V_s R_2 / (R_1 + R_2)$ and $R_{\text{th}} = (R_1 \parallel R_2) + R_3$.
>
> **Work**
>
> $V_{\text{th}} = (36)\frac{14}{10 + 14} = 21.00\text{ V}$; $R_{\text{th}} = \frac{(10)(14)}{10 + 14} + 8 = 13.83\;\Omega$
>
> **Answer:** $V_th = 21.00$ V; $R_th = 13.83$ ohm

> [!question]- Part 2. Find the load current $I_L$ (in $\text{A}$) and load power $P_L$ (in $\text{W}$) for $R_L = 12\;\Omega$.
> **Hint**
>
> $I_L = V_{\text{th}} / (R_{\text{th}} + R_L)$ and $P_L = I_L^2 R_L$.
>
> **Work**
>
> $I_L = \frac{21.00}{13.83 + 12} = 0.813\text{ A}$; $P_L = (0.813)^2(12) = 7.93\text{ W}$
>
> **Answer:** $I_L = 0.8129$ A; $P_L = 7.930$ W

> [!question]- Part 3. Find the maximum possible power $P_{\max}$ (in $\text{W}$) when $R_L$ is matched to $R_{\text{th}}$.
> **Hint**
>
> $P_{\max} = V_{\text{th}}^2 / (4 R_{\text{th}})$
>
> **Work**
>
> $P_{\max} = \frac{(21.00)^2}{4(13.83)} = 7.97\text{ W}$
>
> **Answer:** $P_max = 7.970$ W

### BEE1P4

A DC hoist motor draws $20\text{ A}$ from $220\text{ V}$ mains while lifting a $700\text{ kg}$ load vertically at a steady speed of $0.45\text{ m/s}$. Use $g = 9.81\text{ m/s}^2$ and $1\text{ hp} = 746\text{ W}$.

> [!question]- Part 1. Find the electrical power input $P_{\text{in}}$ in $\text{W}$ and in electrical horsepower ($\text{hp}$).
> **Hint**
>
> $P_{\text{in}} = VI$ and $P_{\text{hp}} = P_{\text{in}} / 746$.
>
> **Work**
>
> $P_{\text{in}} = (220)(20) = 4,400.0\text{ W}$; $P_{\text{hp}} = 4,400.0 / 746 = 5.898\text{ hp}$
>
> **Answer:** $P_in = 4,400.0$ W; $P_in (hp) = 5.898$ hp

> [!question]- Part 2. Find the mechanical power output $P_{\text{out}}$ (in $\text{W}$) and overall efficiency $\eta$ (in $\%$).
> **Hint**
>
> $P_{\text{out}} = mgv$ and $\eta = (P_{\text{out}} / P_{\text{in}}) \times 100\%$.
>
> **Work**
>
> $P_{\text{out}} = (700)(9.81)(0.45) = 3,090.2\text{ W}$; $\eta = \frac{3,090.2}{4,400.0} \times 100\% = 70.23\%$
>
> **Answer:** $P_out = 3,090.2$ W; $eta = 70.23$ %

### BEE1P5

An uncharged $40\;\mu\text{F}$ capacitor is connected in series with a $12.5\text{ k}\Omega$ resistor across a $200\text{ V}$ DC supply.

> [!question]- Part 1. Find the RC time constant $\tau$ (in $\text{s}$) and the capacitor voltage at $t = 1\tau$ (in $\text{V}$).
> **Hint**
>
> $\tau = RC$ and $v_C(\tau) = V_s(1 - e^{-1}) \approx 0.6321 V_s$.
>
> **Work**
>
> $\tau = (12.5 \times 10^3)(40 \times 10^{-6}) = 0.500\text{ s}$; $v_C(\tau) = 200(1 - e^{-1}) = 126.42\text{ V}$
>
> **Answer:** $tau = 0.5000$ s; $v_C(tau) = 126.42$ V

> [!question]- Part 2. Find the time $t$ (in $\text{s}$) required for the capacitor voltage to reach $180.0\text{ V}$ ($90\%$ of $V_s$).
> **Hint**
>
> $v_C(t) = V_s(1 - e^{-t/\tau}) \implies t = -\tau \ln(1 - V_{\text{target}}/V_s)$.
>
> **Work**
>
> $t = -(0.500)\ln(1 - 90/100) = 1.15\text{ s}$
>
> **Answer:** $t = 1.151$ s

> [!question]- Part 3. Find the steady-state energy $W$ stored in the capacitor in $\text{mJ}$.
> **Hint**
>
> $W = \frac{1}{2} C V_s^2$ (multiply joules by $1000$ for $\text{mJ}$).
>
> **Work**
>
> $W = \frac{1}{2}(40 \times 10^{-6})(200)^2 \times 1000 = 800.0\text{ mJ}$
>
> **Answer:** $W = 800.0$ mJ

### BEE1P6

A toroidal iron core has mean magnetic path length $\ell = 0.60\text{ m}$, uniform cross-sectional area $A = 3.5 \times 10^{-4}\text{ m}^2$, and relative permeability $\mu_r = 800$. A coil of $N = 300$ turns carries a DC current $I = 2.0\text{ A}$. Use $\mu_0 = 4\pi \times 10^{-7}\text{ H/m}$.

> [!question]- Part 1. Find the magnetomotive force $\mathcal{F}$ (in $\text{A-t}$), magnetic flux $\Phi$ (in $\text{mWb}$), and flux density $B$ (in $\text{T}$).
> **Hint**
>
> $\mathcal{F} = NI$, $\mathcal{R}_m = \ell/(\mu_0 \mu_r A)$, $\Phi = \mathcal{F}/\mathcal{R}_m$, and $B = \Phi / A$.
>
> **Work**
>
> $\mathcal{F} = (300)(2.0) = 600.0\text{ A-t}$; $\mathcal{R}_m = 1,705,232\text{ A-t/Wb}$; $\Phi = 0.352\text{ mWb}$; $B = 1.01\text{ T}$
>
> **Answer:** $F = 600.0$ A-t; $Phi = 0.3519$ mWb; $B = 1.005$ T

> [!question]- Part 2. Find the coil self-inductance $L$ (in $\text{H}$) and stored magnetic energy $W_L$ (in $\text{J}$).
> **Hint**
>
> $L = N^2 / \mathcal{R}_m$ and $W_L = \frac{1}{2} L I^2$.
>
> **Work**
>
> $L = 300^2 / 1,705,232 = 0.053\text{ H}$; $W_L = \frac{1}{2}(0.053)(2.0)^2 = 0.106\text{ J}$
>
> **Answer:** $L = 0.05278$ H; $W_L = 0.1056$ J

> [!question]- Part 3. If the current drops uniformly to zero in $\Delta t = 0.050\text{ s}$, find the average induced emf $e_{\text{avg}}$ (in $\text{V}$).
> **Hint**
>
> $e_{\text{avg}} = L (\Delta I / \Delta t)$
>
> **Work**
>
> $e_{\text{avg}} = (0.053)(2.0 / 0.050) = 2.11\text{ V}$
>
> **Answer:** $e_avg = 2.111$ V

### BEE1P7

A single-phase $240\text{ V}$ (RMS), $50\text{ Hz}$ supply feeds a series RLC load with $R = 15.0\;\Omega$, $L = 100\text{ mH}$, and $C = 150\;\mu\text{F}$.

> [!question]- Part 1. Find the total impedance magnitude $Z$ (in $\Omega$), line current $I$ (in $\text{A}$), and lagging power factor $\text{PF}_1$.
> **Hint**
>
> $X_L = 2\pi f L$, $X_C = 1/(2\pi f C)$, $Z = \sqrt{R^2 + (X_L - X_C)^2}$, $I = V/Z$, and $\text{PF}_1 = R/Z$.
>
> **Work**
>
> $X_L = 31.42\;\Omega$, $X_C = 21.22\;\Omega$, $Z = 18.14\;\Omega$, $I = 13.23\text{ A}$, $\text{PF}_1 = 0.827$
>
> **Answer:** $Z = 18.14$ ohm; $I = 13.23$ A; $PF_1 = 0.8270$

> [!question]- Part 2. Find the real power $P$ (in $\text{kW}$) and the series resonant frequency $f_0$ (in $\text{Hz}$).
> **Hint**
>
> $P = VI\cos\theta$ and $f_0 = 1 / (2\pi\sqrt{LC})$.
>
> **Work**
>
> $P = (240)(13.23)(0.827) / 1000 = 2.63\text{ kW}$; $f_0 = \frac{1}{2\pi\sqrt{(100\times 10^{-3})(150\times 10^{-6})}} = 41.09\text{ Hz}$
>
> **Answer:** $P = 2.627$ kW; $f_0 = 41.09$ Hz

> [!question]- Part 3. Find the shunt capacitance $C_{\text{corr}}$ (in $\mu\text{F}$) placed across the supply to raise the power factor to $0.95$ lagging.
> **Hint**
>
> $Q_c = Q_1 - P\tan\theta_2$ and $C_{\text{corr}} = Q_c / (\omega V^2)$.
>
> **Work**
>
> $Q_c = 1,785.3 - 863.3 = 921.9\text{ VAR}$; $C_{\text{corr}} = \frac{921.9}{(314.16)(240)^2} \times 10^6 = 50.9\;\mu\text{F}$
>
> **Answer:** $C_corr = 50.95$ uF

### BEE1P8

Three identical coils, each with phase impedance $\mathbf{Z}_p = 20 + j12\;\Omega$, are connected to a balanced three-phase $400\text{ V}$ (line-to-line), $60\text{ Hz}$ supply.

> [!question]- Part 1. When connected in Wye ($Y$), find the line current $I_{L,Y}$ (in $\text{A}$) and total real power $P_Y$ (in $\text{kW}$).
> **Hint**
>
> In Wye, $V_p = V_L / \sqrt{3}$, $I_L = I_p = V_p / Z_p$, and $P_Y = \sqrt{3} V_L I_L (R_p / Z_p)$.
>
> **Work**
>
> $Z_p = 23.32\;\Omega$, $V_p = 230.94\text{ V}$, $I_{L,Y} = 9.90\text{ A}$, $P_Y = 5.88\text{ kW}$
>
> **Answer:** $I_L (Y) = 9.901$ A; $P_Y = 5.882$ kW

> [!question]- Part 2. When reconnected in Delta ($\Delta$) across the same $400\text{ V}$ line, find the line current $I_{L,\Delta}$ (in $\text{A}$) and total real power $P_\Delta$ (in $\text{kW}$).
> **Hint**
>
> In Delta, $V_p = V_L$, $I_p = V_L / Z_p$, $I_L = \sqrt{3} I_p$, and $P_\Delta = 3 P_Y$.
>
> **Work**
>
> $I_p = 17.15\text{ A}$, $I_{L,\Delta} = \sqrt{3}(17.15) = 29.70\text{ A}$, $P_\Delta = 3(5.88) = 17.65\text{ kW}$
>
> **Answer:** $I_L (Delta) = 29.70$ A; $P_Delta = 17.65$ kW


## Terms

> [!question]- BEE1T1. Conductance ($G$) and its SI unit
> The reciprocal of resistance ($G = 1/R$), measuring how readily an element conducts electric current, expressed in Siemens ($\text{S} = \Omega^{-1}$).

> [!question]- BEE1T2. Temperature coefficient of resistance ($\alpha_1$)
> The fractional change in resistance per degree Celsius rise above reference temperature $T_1$; positive for pure metals and negative for carbon, electrolytes, and semiconductors.

> [!question]- BEE1T3. Thevenin equivalent circuit
> A single voltage source $V_{\text{th}}$ (open-circuit terminal voltage) in series with resistance $R_{\text{th}}$ (resistance looking into the terminals with independent sources killed) that matches a linear two-terminal network.

> [!question]- BEE1T4. System load (in an electric power system)
> The simultaneous demand of all customers required at a specified point in an electric power system.

> [!question]- BEE1T5. Primary cell vs. secondary cell
> A primary cell converts chemical energy to electrical energy irreversibly and is discarded once spent (e.g., alkaline, mercury-oxide); a secondary cell is rechargeable by reversing the reaction (e.g., lead-acid, lithium-ion).

> [!question]- BEE1T6. Hydrometer (in battery maintenance)
> An instrument that checks a lead-acid battery's state of charge by measuring the specific gravity of its dilute sulfuric acid electrolyte (about $1.26$ to $1.28$ fully charged, falling toward $1.12$ discharged).

> [!question]- BEE1T7. Retentivity ($B_r$) and coercivity ($H_c$)
> Retentivity $B_r$ is the residual magnetic flux density remaining in a ferromagnetic core when magnetizing force $H$ drops to zero; coercivity $H_c$ is the reverse $H$ required to bring $B$ back to zero.

> [!question]- BEE1T8. Reluctance ($\mathcal{R}_m$)
> The opposition of a magnetic path to the establishment of magnetic flux, analogous to electrical resistance: $\mathcal{R}_m = \ell / (\mu_0 \mu_r A)$ in $\text{A-t/Wb}$.

> [!question]- BEE1T9. Phasor
> A complex number in polar form representing a fixed-frequency sinusoid, whose magnitude is the RMS value (in power engineering) and whose angle is the waveform's phase shift $\phi$.

> [!question]- BEE1T10. Power factor (PF)
> The ratio of real power $P$ to apparent power $S$ ($\text{PF} = P/S = \cos\theta$), indicating the fraction of supplied volt-amperes that performs useful work.


## Theory check

> [!question]- BEE1C1. If a copper wire is drawn through a die to $n$ times its original length at constant volume, how does its resistance change?
> Resistance increases by $n^2$ (for example, doubling length halves cross-sectional area $A$, giving $4R$).

> [!question]- BEE1C2. Why cannot the Superposition Theorem be used to find total resistor power by adding the powers from each source acting alone?
> Power is quadratic ($P = I^2 R$), not linear, so $(I_1 + I_2)^2 R$ includes a cross term $2 I_1 I_2 R$ missed by $P_1 + P_2$. Superpose currents or voltages first, then compute power once.

> [!question]- BEE1C3. How are independent voltage sources and independent current sources deactivated when computing $R_{\text{th}}$?
> Replace independent voltage sources with short circuits ($V = 0$) and independent current sources with open circuits ($I = 0$).

> [!question]- BEE1C4. What happens to electric charge placed on a dielectric (insulator) compared with a metallic conductor?
> On a dielectric, electrons are tightly bound so the charge stays confined to the region where it was placed; on a conductor, free electrons repel and spread the charge over the outer surface.

> [!question]- BEE1C5. How do an ideal capacitor and an ideal inductor behave in steady-state DC?
> An ideal capacitor acts as an open circuit ($i = C\,dv/dt = 0$); an ideal inductor acts as a short circuit ($v = L\,di/dt = 0$).

> [!question]- BEE1C6. Why can two magnetic field lines never intersect?
> An intersection would require the magnetic field to point in two different directions at the same point simultaneously, which is physically impossible.

> [!question]- BEE1C7. How do impedance and current behave at series RLC resonance versus parallel RLC resonance?
> At series resonance ($X_L = X_C$), impedance is minimum ($Z = R$) and current is maximum ($I = V/R$). At parallel resonance, impedance is maximum and line current is minimum.

> [!question]- BEE1C8. In the two-wattmeter method on a balanced three-phase load, what do $W_1$ and $W_2$ read at $\text{PF} = 1.0$, $\text{PF} = 0.5$, and $\text{PF} < 0.5$?
> At $\text{PF} = 1.0$ ($\theta = 0^\circ$), $W_1 = W_2$. At $\text{PF} = 0.5$ ($\theta = 60^\circ$), $W_2 = 0$. Below $\text{PF} = 0.5$ ($\theta > 60^\circ$), $W_2$ reverses sign and its magnitude subtracts from $W_1$.
