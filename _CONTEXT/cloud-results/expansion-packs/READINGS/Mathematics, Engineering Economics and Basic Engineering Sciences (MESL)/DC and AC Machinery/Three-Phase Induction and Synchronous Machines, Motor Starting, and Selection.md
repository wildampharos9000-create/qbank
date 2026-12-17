---
type: reading-pack
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: DC and AC Machinery
topic: "Three-Phase Induction and Synchronous Machines, Motor Starting, and Selection"
subtopic:
  - "Induction motor equivalent circuit & shop tests"
  - "Torque-speed characteristics, power stages & NEMA design classes"
  - "Three-phase motor starting methods & speed control"
  - "Synchronous generators (alternators), voltage regulation & parallel operation"
  - "Synchronous motors, V-curves & industrial power factor correction"
  - "Motor selection, enclosures, insulation classes & duty-cycle sizing"
concepts:
  - rotating magnetic field, synchronous speed, slip and rotor frequency
  - transformer analogy, IEEE per-phase induction motor equivalent circuit and Thevenin reduction
  - DC stator resistance, no-load and blocked-rotor shop tests
  - air-gap power, rotor copper loss, converted mechanical power and synchronous-watt torque
  - breakdown (pull-out) torque invariance with rotor resistance, voltage-squared torque scaling and NEMA Design Classes A-D
  - direct-on-line (DOL), primary resistor, autotransformer, Wye-Delta, wound-rotor and VFD constant V/f starting
  - cylindrical vs. salient-pole alternators, pitch and distribution factors, harmonic suppression
  - open-circuit characteristic (OCC), short-circuit characteristic (SCC), synchronous impedance and voltage regulation
  - cylindrical-rotor power-angle curve, static stability limit, synchronizing conditions and governor droop load sharing
  - synchronous motor damper-winding starting, V-curves, over-excitation and plant power factor correction
  - mechanical load torque profiles, NEMA/IEC enclosures, thermal insulation classes, service factor, altitude derating and RMS duty-cycle sizing
sources:
  - "B.L. Theraja & A.K. Theraja, A Textbook of Electrical Technology, Vol. II: AC & DC Machines (23rd ed.), Ch. 34 (pp. 1243-1312), Ch. 35 (pp. 1313-1366), Ch. 37 (pp. 1401-1488), Ch. 38 (pp. 1489-1534)"
  - "Stephen J. Chapman, Electric Machinery Fundamentals (5th ed., McGraw-Hill), Ch. 4-6 (synchronous machines and induction motors)"
  - "Prerequisite packs: [[DC & AC machinery]], [[Single-Phase and Three-Phase Transformers - Equivalent Circuits, Regulation, and Efficiency]]"
status: unread
board-subject: MESL
tags:
  - dc-and-ac-machinery
  - induction-motors
  - synchronous-machines
  - motor-starting
  - motor-selection
  - reading-pack
semester: 3rd Year - 1st Semester
needs:
  - "[[DC & AC machinery]]"
  - "[[Single-Phase and Three-Phase Transformers - Equivalent Circuits, Regulation, and Efficiency]]"
---

# Three-Phase Induction and Synchronous Machines, Motor Starting, and Selection

> [!abstract] Overview
> - **Section 1** bridges the stationary transformer equivalent circuit into the three-phase induction motor, deriving the IEEE per-phase model and extracting circuit parameters from DC resistance, no-load, and blocked-rotor tests (Worked Example 1).
> - **Section 2** analyzes induction motor power flow, Thevenin torque-speed behavior, breakdown-torque invariance with rotor resistance, supply voltage dips, and NEMA Design Classes A through D (Worked Example 2).
> - **Section 3** compares three-phase motor starting methods (DOL, primary resistor, autotransformer, Wye-Delta, wound-rotor resistance, and VFD constant-$V/f$ operation) by line current and starting torque (Worked Example 3).
> - **Section 4** develops three-phase synchronous generators (alternators): winding factors, harmonic elimination, OCC/SCC synchronous impedance tests, voltage regulation, power-angle stability, and parallel governor droop sharing (Worked Example 4).
> - **Section 5** covers synchronous motor starting via damper windings, V-curves under varying DC excitation, and industrial plant power factor correction (Worked Example 5).
> - **Section 6** guides mechanical engineers through motor selection: load torque-speed profiles, NEMA/IEC enclosures, insulation thermal classes, service factor, altitude derating, and intermittent RMS duty-cycle sizing (Worked Example 6).
> - **Section 7** provides seven folded self-checks, followed by the **Board-Exam Solving Guide (Under 3 Minutes)** and Appendices A through C.

**Sources.** B.L. Theraja & A.K. Theraja, *A Textbook of Electrical Technology, Volume II: AC & DC Machines* (S. Chand, 23rd ed.), cited by chapter and book page as *(Theraja Ch. n, p. x)*, supplemented by Stephen J. Chapman, *Electric Machinery Fundamentals* (5th ed., McGraw-Hill), cited as *(Chapman Ch. n, p. x)*. This pack expands Sections 5 through 7 of [[DC & AC machinery]] and builds directly on the per-phase equivalent-circuit and shop-test methods of [[Single-Phase and Three-Phase Transformers - Equivalent Circuits, Regulation, and Efficiency]].

**How to read this pack.** Sections 1 through 3 treat three-phase induction motors from equivalent circuit through starting hardware. Sections 4 and 5 treat three-phase synchronous generators and motors. Section 6 translates electrical machine behavior into mechanical plant selection rules (load matching, enclosures, thermal life, and intermittent duty sizing). Work through the six numbered examples in sequence because Worked Example 2 reuses the equivalent-circuit parameters extracted in Worked Example 1.

**Assumed background.** Basic rotating magnetic fields, synchronous speed $N_s = 120f/P$, slip $s$, and nameplate rating conventions from [[DC & AC machinery]]; per-phase transformer equivalent circuits, impedance referral across turns ratio, and open-circuit/short-circuit test methodology from [[Single-Phase and Three-Phase Transformers - Equivalent Circuits, Regulation, and Efficiency]]; balanced three-phase Wye ($Y$) and Delta ($\Delta$) phasor conversions from [[Single-Phase and Balanced Three-Phase AC Circuits, Phasors, and Power Factor]]. Solid-state inverter topologies continue in [[Actuators, power electronics & drives]].

## 1. Rotating magnetic field, slip, and the induction motor equivalent circuit

Inside a cast-iron or ribbed aluminum industrial motor frame sits a hollow cylinder of thin, insulated silicon-steel stator laminations slotted around its inner bore to hold three identical phase windings spaced $120^\circ$ electrical apart. Suspended inside that bore on ball or roller bearings is the cylindrical laminated rotor, separated from the stator teeth by a radial air gap of only $0.4\text{ mm}$ to $2.0\text{ mm}$. In a **squirrel-cage rotor**, molten aluminum (or brazed copper bars) fills skewed axial slots and terminates in solid end rings at both faces, leaving no brushes, slip rings, or sliding electrical contacts to wear out *(Theraja Ch. 34, pp. 1245-1248)*.

When balanced three-phase AC energizes the stator, the three stationary pulsating phase fluxes combine into a single constant-amplitude magnetic field ($1.5\, B_m$) rotating smoothly around the air gap at **synchronous speed** $N_s = 120 f / P$ *(Theraja Ch. 34, pp. 1248-1251)*. As established in [[DC & AC machinery]], the rotor must turn slightly slower than $N_s$ so the stator field cuts across the rotor bars and induces rotor current by Faraday's law. The fractional lag is the **slip**:

$$s = \frac{N_s - N_r}{N_s}, \qquad N_r = N_s(1 - s), \qquad f_r = s f$$

> [!tip] Quick fact
> Standard synchronous speeds on a **$60\text{ Hz}$ grid** (Philippines and North America) are $3600\text{ rpm}$ (2-pole), $1800\text{ rpm}$ (4-pole), $1200\text{ rpm}$ (6-pole), and $900\text{ rpm}$ (8-pole). On a **$50\text{ Hz}$ grid**, those speeds drop by $5/6$ to $3000$, $1500$, $1000$, and $750\text{ rpm}$. Full-load slip of general-purpose cage motors typically falls between $2\%$ and $5\%$. *(Theraja Ch. 34, pp. 1251-1254)*

### 1.1 The rotating-transformer analogy and IEEE per-phase equivalent circuit

A three-phase induction motor behaves physically like a **three-phase transformer with a short-circuited, rotating secondary** (building directly on [[Single-Phase and Three-Phase Transformers - Equivalent Circuits, Regulation, and Efficiency]]). At standstill ($s = 1$), the rotating stator field cuts the stationary rotor conductors at full synchronous speed, inducing standstill rotor phase EMF $E_2$ at full supply frequency $f$, while the rotor winding exhibits standstill leakage reactance $X_2 = 2\pi f L_2$.

Once the rotor accelerates to slip $s$, the relative speed between the rotating field and the rotor bars falls to $s N_s$. Both the induced rotor EMF and the rotor frequency scale directly by $s$:

$$E_{2r} = s E_2, \qquad X_{2r} = 2\pi (s f) L_2 = s X_2$$

The actual rotor current per phase is therefore *(Theraja Ch. 34, pp. 1257-1259)*:

$$\mathbf{I}_2 = \frac{s \mathbf{E}_2}{R_2 + j s X_2} = \frac{\mathbf{E}_2}{(R_2 / s) + j X_2}$$

Dividing numerator and denominator by $s$ accomplishes a critical modeling step: it replaces a variable-frequency rotor circuit ($f_r = s f$) with an equivalent **stator-frequency** circuit carrying a slip-dependent resistance $R_2 / s$. Referring rotor quantities across the effective stator-to-rotor turns ratio $a_{\text{eff}}$ yields $R_2' = a_{\text{eff}}^2 R_2$ and $X_2' = a_{\text{eff}}^2 X_2$, which attach directly behind the stator impedance $R_1 + j X_1$ and magnetizing branch $j X_m$.

Splitting the referred rotor resistance $R_2'/s$ into two series pieces separates electrical heating from mechanical energy conversion *(Theraja Ch. 34, pp. 1277-1279; Chapman Ch. 6, pp. 322-326)*:

$$\frac{R_2'}{s} = R_2' + R_2'\left(\frac{1 - s}{s}\right)$$

Here $R_2'$ represents the physical ohmic resistance of the rotor bars (dissipating rotor copper loss $P_{\text{RCL}} = 3 (I_2')^2 R_2'$), whereas the variable resistance $R_{\text{load}}' = R_2'(1-s)/s$ absorbs the exact electrical power converted into mechanical shaft work ($P_{\text{conv}} = 3 (I_2')^2 R_2' (1-s)/s$). Notice how this explains both extremes: at standstill ($s = 1$), $R_{\text{load}}' = 0$ so all air-gap power becomes rotor heat; near synchronous speed ($s \to 0$), $R_{\text{load}}' \to \infty$ so rotor current and torque approach zero.

> [!info] IEEE induction motor equivalent circuit convention
> Unlike a power transformer, an induction motor has an **air gap**, so its magnetizing current $I_m$ is large ($25\%$ to $45\%$ of rated current, compared with $2\%$ to $5\%$ in a transformer) and cannot be shifted to the input terminals without significant error. In the **IEEE standard equivalent circuit**, the shunt magnetizing reactance $j X_m$ remains in the middle of the T-network, while stator core loss $P_{\text{core}}$ is lumped together with mechanical friction and windage loss into a single rotational loss term $P_{\text{rot}} = P_{\text{core}} + P_{\text{fw}}$ subtracted from $P_{\text{conv}}$ *(Chapman Ch. 6, pp. 325-326)*.

### 1.2 Extracting circuit parameters from shop tests

Just as open-circuit and short-circuit tests identify a transformer's parameters in [[Single-Phase and Three-Phase Transformers - Equivalent Circuits, Regulation, and Efficiency]], three standard laboratory tests determine every element of the induction motor equivalent circuit (assuming a Y-connected stator model, regardless of actual internal winding connection) *(Theraja Ch. 35, pp. 1315-1318; Chapman Ch. 6, pp. 355-360)*:

1. **DC stator resistance test:** Apply a low DC voltage $V_{\text{dc}}$ across any two stator line terminals (measuring current $I_{\text{dc}}$ near rated current). Because DC sees zero inductive reactance and passes through two Y-connected phase windings in series, the per-phase stator resistance is $R_1 = \frac{1}{2}(V_{\text{dc}} / I_{\text{dc}})$.
2. **No-load test (analogous to transformer OC test):** Run the motor uncoupled at rated line voltage $V_L$ and rated frequency $f$, measuring line current $I_{\text{nl}}$ and total three-phase input power $P_{\text{nl}}$. Because no-load slip is near zero ($R_2'/s \gg X_m$), the rotor branch acts nearly like an open circuit. Subtracting no-load stator copper loss yields the combined rotational loss $P_{\text{rot}} = P_{\text{nl}} - 3 I_{\text{nl}}^2 R_1$, and the input reactance equals $X_{\text{nl}} = \sqrt{(V_1/I_{\text{nl}})^2 - R_{\text{nl}}^2} \approx X_1 + X_m$.
3. **Blocked-rotor test (analogous to transformer SC test):** Clamp the rotor shaft stationary ($s = 1$) and apply a reduced three-phase voltage $V_{\text{br}}$ until rated line current $I_{\text{br}}$ flows, and record total power $P_{\text{br}}$. Because $R_2' + j X_2'$ is far smaller than $j X_m$, almost all current bypasses $X_m$, giving $R_{\text{br}} = P_{\text{br}} / (3 I_{\text{br}}^2) \approx R_1 + R_2'$ and $X_{\text{br}} = \sqrt{(V_{\text{br,ph}}/I_{\text{br}})^2 - R_{\text{br}}^2} \approx X_1 + X_2'$.

> [!tip] Quick fact
> In large cage motors with deep rotor bars, skin effect raises effective rotor resistance and lowers leakage reactance at $60\text{ Hz}$. IEEE Standard 112 therefore runs the **blocked-rotor test at $25\%$ of rated frequency** ($15\text{ Hz}$ for a $60\text{ Hz}$ motor) so rotor frequency matches normal running conditions. Scale the measured blocked-rotor reactance back to rated frequency by $X_{\text{br}}(f) = X_{\text{br}}(f_{\text{br}}) \cdot (f / f_{\text{br}})$, then split $X_1$ and $X_2'$ using IEEE design ratios: **$50\% / 50\%$** for NEMA Design A, D, and wound-rotor motors; **$40\% / 60\%$** for NEMA Design B; and **$30\% / 70\%$** for NEMA Design C *(Chapman Ch. 6, p. 358)*.

![[acmach-01-induction-equiv-and-tests.webp|480]]
*Figure 1.1: (a) IEEE per-phase induction motor equivalent circuit showing stator impedance, magnetizing reactance, rotor copper resistance, and the mechanical load resistor $R_2'(1-s)/s$; (b) power-stage waterfall at $s = 3.5\%$ for the 460 V, 60 Hz, 4-pole motor in Worked Example 1. (Theraja Ch. 34, pp. 1270-1279; Chapman Ch. 6, pp. 325-359)*

> [!example] Worked Example 1. Shop-test parameter extraction and full-load equivalent-circuit analysis
> **Problem.** A $460\text{ V}$ (line-to-line), $60\text{ Hz}$, 4-pole, Y-connected, NEMA Design B squirrel-cage induction motor yields the following shop-test data:
> - **DC stator test (line-to-line):** $V_{\text{dc}} = 12.0\text{ V}$, $I_{\text{dc}} = 25.0\text{ A}$.
> - **No-load test ($60\text{ Hz}$, $460\text{ V}$ L-L):** $I_{\text{nl}} = 18.5\text{ A}$, $P_{\text{nl}} = 1650\text{ W}$.
> - **Blocked-rotor test ($15\text{ Hz}$):** $V_{\text{br}} = 60.3\text{ V}$ (L-L), $I_{\text{br}} = 60.0\text{ A}$, $P_{\text{br}} = 4536\text{ W}$.
>
> Determine (a) the IEEE per-phase equivalent-circuit parameters ($R_1, R_2', X_1, X_2', X_m$) and rotational loss $P_{\text{rot}}$, and (b) the stator current, input power factor, power stages ($P_{\text{in}}, P_{\text{ag}}, P_{\text{RCL}}, P_{\text{conv}}, P_{\text{sh}}$), developed torque $T_d$, shaft torque $T_{\text{sh}}$, and efficiency $\eta$ when the motor runs at $s = 3.5\%$ *(adapted from Chapman Ch. 6, pp. 358-360; Theraja Ch. 35, pp. 1316-1318)*.
>
> **Basis.** Y-connected per-phase model ($V_1 = V_{LL}/\sqrt{3}$); IEEE Design B leakage split ($X_1 = 0.40 X_{\text{br}}$, $X_2' = 0.60 X_{\text{br}}$); core loss lumped into $P_{\text{rot}}$.
>
> **Step 1. Per-phase rated voltage, synchronous speed, and DC stator resistance.**
> $$V_1 = \frac{460\text{ V}}{\sqrt{3}} = 265.58\text{ V}, \qquad N_s = \frac{120(60\text{ Hz})}{4} = 1800\text{ rpm}, \qquad \omega_s = \frac{2\pi(1800)}{60} = 188.50\text{ rad/s}$$
> $$R_1 = \frac{1}{2}\left(\frac{V_{\text{dc}}}{I_{\text{dc}}}\right) = \frac{1}{2}\left(\frac{12.0\text{ V}}{25.0\text{ A}}\right) = 0.240\ \Omega$$
>
> **Step 2. Blocked-rotor test ($15\text{ Hz}$) for $R_2'$, $X_1$, and $X_2'$.**
> $$V_{\text{br,ph}} = \frac{60.3\text{ V}}{\sqrt{3}} = 34.81\text{ V}, \qquad Z_{\text{br}} = \frac{34.81\text{ V}}{60.0\text{ A}} = 0.5802\ \Omega$$
> $$R_{\text{br}} = \frac{P_{\text{br}}}{3 I_{\text{br}}^2} = \frac{4536\text{ W}}{3(60.0\text{ A})^2} = 0.4200\ \Omega \implies R_2' = R_{\text{br}} - R_1 = 0.4200 - 0.2400 = 0.180\ \Omega$$
> $$X_{\text{br}}(15\text{ Hz}) = \sqrt{Z_{\text{br}}^2 - R_{\text{br}}^2} = \sqrt{(0.5802)^2 - (0.4200)^2} = 0.4003\ \Omega$$
> $$X_{\text{br}}(60\text{ Hz}) = 0.4003\left(\frac{60\text{ Hz}}{15\text{ Hz}}\right) = 1.601\ \Omega$$
> $$X_1 = 0.40(1.601) = 0.641\ \Omega, \qquad X_2' = 0.60(1.601) = 0.961\ \Omega$$
>
> **Step 3. No-load test ($60\text{ Hz}$) for $P_{\text{rot}}$ and $X_m$.**
> $$P_{\text{rot}} = P_{\text{nl}} - 3 I_{\text{nl}}^2 R_1 = 1650\text{ W} - 3(18.5\text{ A})^2(0.240\ \Omega) = 1650 - 246.4 = 1403.6\text{ W}$$
> $$Z_{\text{nl}} = \frac{265.58\text{ V}}{18.5\text{ A}} = 14.356\ \Omega, \qquad R_{\text{nl}} = \frac{1650\text{ W}}{3(18.5\text{ A})^2} = 1.607\ \Omega$$
> $$X_{\text{nl}} = \sqrt{(14.356)^2 - (1.607)^2} = 14.266\ \Omega \implies X_m = X_{\text{nl}} - X_1 = 14.266 - 0.641 = 13.625\ \Omega$$
>
> **Step 4. Input impedance, stator current, and power factor at $s = 0.035$ ($N_r = 1737\text{ rpm}$).**
> $$\mathbf{Z}_r = \frac{R_2'}{s} + j X_2' = \frac{0.180}{0.035} + j0.961 = 5.143 + j0.961\ \Omega$$
> $$\mathbf{Z}_f = \frac{(j X_m)\mathbf{Z}_r}{j X_m + \mathbf{Z}_r} = \frac{(j13.625)(5.143 + j0.961)}{5.143 + j14.586} = 3.991 + j2.305\ \Omega$$
> $$\mathbf{Z}_{\text{in}} = (R_1 + j X_1) + \mathbf{Z}_f = (0.240 + 3.991) + j(0.641 + 2.305) = 4.231 + j2.945\ \Omega = 5.156\angle 34.84^\circ\ \Omega$$
> $$I_1 = \frac{265.58\text{ V}}{5.156\ \Omega} = 51.51\text{ A}, \qquad \text{PF} = \cos(34.84^\circ) = 0.821\text{ lagging}$$
>
> **Step 5. Power stages, torques, and efficiency.**
> $$P_{\text{in}} = 3 V_1 I_1 \cos\theta = 3(265.58\text{ V})(51.51\text{ A})(0.8207) = 33.69\text{ kW}$$
> $$P_{\text{SCL}} = 3 I_1^2 R_1 = 3(51.51\text{ A})^2(0.240\ \Omega) = 1.91\text{ kW}$$
> $$P_{\text{ag}} = P_{\text{in}} - P_{\text{SCL}} = 33.69 - 1.91 = 31.77\text{ kW}$$
> $$P_{\text{RCL}} = s P_{\text{ag}} = (0.035)(31.77\text{ kW}) = 1.11\text{ kW}$$
> $$P_{\text{conv}} = (1 - s) P_{\text{ag}} = (0.965)(31.77\text{ kW}) = 30.66\text{ kW}$$
> $$P_{\text{sh}} = P_{\text{conv}} - P_{\text{rot}} = 30.66 - 1.40 = 29.26\text{ kW}\quad (39.24\text{ hp})$$
> $$\omega_r = (1 - 0.035)(188.50\text{ rad/s}) = 181.90\text{ rad/s}$$
> $$T_d = \frac{P_{\text{ag}}}{\omega_s} = \frac{31,770\text{ W}}{188.50\text{ rad/s}} = 168.57\text{ N}\cdot\text{m}, \qquad T_{\text{sh}} = \frac{P_{\text{sh}}}{\omega_r} = \frac{29,260\text{ W}}{181.90\text{ rad/s}} = 160.85\text{ N}\cdot\text{m}$$
> $$\eta = \frac{P_{\text{sh}}}{P_{\text{in}}} \times 100\% = \frac{29.26\text{ kW}}{33.69\text{ kW}} \times 100\% = 86.86\%$$
>
> > [!success] Answer
> > (a) $R_1 = 0.240\ \Omega$, $R_2' = 0.180\ \Omega$, $X_1 = 0.641\ \Omega$, $X_2' = 0.961\ \Omega$, $X_m = 13.63\ \Omega$, $P_{\text{rot}} = 1.40\text{ kW}$. (b) $I_1 = 51.51\text{ A}$ at $0.821$ lagging PF; $P_{\text{in}} = 33.69\text{ kW}$, $P_{\text{ag}} = 31.77\text{ kW}$, $P_{\text{RCL}} = 1.11\text{ kW}$, $P_{\text{conv}} = 30.66\text{ kW}$, $P_{\text{sh}} = 29.26\text{ kW}$; $T_d = 168.57\text{ N}\cdot\text{m}$, $T_{\text{sh}} = 160.85\text{ N}\cdot\text{m}$, $\eta = 86.86\%$.

## 2. Torque-speed characteristics, power flow, and NEMA design classes

Mechanical engineers select motors primarily by matching the motor's **torque-speed curve** to the load's torque requirement from zero speed (breakaway) up to rated operating speed. To derive a clean closed-form torque equation from the equivalent circuit of Section 1, replace everything to the left of the air gap ($V_1, R_1, X_1, X_m$) with its **Thevenin equivalent** *(Theraja Ch. 34, pp. 1277-1281; Chapman Ch. 6, pp. 331-336)*:

$$\mathbf{V}_{\text{th}} = \mathbf{V}_1 \frac{j X_m}{R_1 + j(X_1 + X_m)}, \qquad \mathbf{Z}_{\text{th}} = R_{\text{th}} + j X_{\text{th}} = \frac{j X_m (R_1 + j X_1)}{R_1 + j(X_1 + X_m)}$$

Because the rotor current is $I_2' = V_{\text{th}} / \sqrt{(R_{\text{th}} + R_2'/s)^2 + (X_{\text{th}} + X_2')^2}$ and developed torque equals $T_d = P_{\text{ag}} / \omega_s = 3 (I_2')^2 (R_2'/s) / \omega_s$, the exact **developed torque-slip relation** is:

$$T_d(s) = \frac{3 V_{\text{th}}^2 (R_2' / s)}{\omega_s \left[\left(R_{\text{th}} + \dfrac{R_2'}{s}\right)^2 + (X_{\text{th}} + X_2')^2\right]}$$

### 2.1 Breakdown torque, rotor resistance invariance, and voltage dips

By the maximum power transfer theorem, air-gap power (and therefore developed torque) peaks when the variable rotor resistance $R_2'/s$ equals the magnitude of the remaining series impedance $\sqrt{R_{\text{th}}^2 + (X_{\text{th}} + X_2')^2}$. Solving for slip gives the **breakdown (pull-out) slip** $s_{\max}$ and **breakdown torque** $T_{\max}$ *(Theraja Ch. 34, pp. 1265-1267; Chapman Ch. 6, pp. 334-336)*:

$$s_{\max} = \frac{R_2'}{\sqrt{R_{\text{th}}^2 + (X_{\text{th}} + X_2')^2}}, \qquad T_{\max} = \frac{3 V_{\text{th}}^2}{2\omega_s \left[R_{\text{th}} + \sqrt{R_{\text{th}}^2 + (X_{\text{th}} + X_2')^2}\right]}$$

Three physical consequences follow directly from these two equations:

1. **Breakdown torque $T_{\max}$ is completely independent of rotor resistance $R_2'$.** Adding external resistance to a wound-rotor motor increases $s_{\max}$ linearly (shifting the peak toward zero speed) without raising or lowering the peak height. Setting $R_2' + R_{\text{ext}}' = \sqrt{R_{\text{th}}^2 + (X_{\text{th}} + X_2')^2}$ places full breakdown torque right at standstill ($s_{\max} = 1$) for heavy-inertia starts.
2. **Torque scales with the square of supply voltage ($T \propto V^2$).** A $10\%$ feeder voltage drop ($0.90\,V_{\text{rated}}$) reduces starting torque and breakdown torque by $1 - 0.90^2 = 19\%$. If a heavily loaded conveyor or compressor experiences a $15\%$ voltage dip, breakdown torque drops by $27.8\%$ and the motor may stall.
3. **Fast board ratio form (Kloss equation):** When stator resistance is small compared to total leakage reactance ($R_{\text{th}} \ll X_{\text{th}} + X_2'$), torque at any slip $s$ relates cleanly to breakdown torque *(Theraja Ch. 34, pp. 1267-1268)*:

$$\frac{T}{T_{\max}} = \frac{2}{\dfrac{s}{s_{\max}} + \dfrac{s_{\max}}{s}}, \qquad \frac{T_{\text{st}}}{T_{\max}} = \frac{2}{\dfrac{1}{s_{\max}} + s_{\max}} = \frac{2 s_{\max}}{1 + s_{\max}^2}$$

> [!tip] Quick fact
> In the normal operating region ($0 < s \ll s_{\max}$), $R_2'/s$ dominates the denominator of the torque equation, so torque is **nearly linear with slip** ($T_d \propto s$). That makes an induction motor behave like a DC shunt motor with tight speed regulation ($2\%$ to $5\%$ droop from no load to full load). Beyond $s_{\max}$, the slope reverses ($dT/dN > 0$) and the motor stalls if load torque exceeds $T_{\max}$. *(Theraja Ch. 34, pp. 1266-1267)*

### 2.2 Deep-bar rotors, double-cage rotors, and NEMA design classes

A squirrel-cage designer faces an inherent conflict: low rotor resistance $R_2'$ gives high full-load efficiency and low slip, whereas high rotor resistance $R_2'$ gives high starting torque and lower starting current. **Deep-bar** and **double-cage** squirrel-cage rotors resolve this conflict automatically using **skin effect** *(Theraja Ch. 34, pp. 1288-1291; Chapman Ch. 6, pp. 341-344)*:
- At standstill ($s = 1$), rotor current alternates at full supply frequency ($60\text{ Hz}$). The bottom of a deep rotor bar links more slot leakage flux than the top, giving the lower section higher inductive reactance and forcing starting current into the narrow upper edge (or the high-resistance outer brass/bronze cage of a double-cage rotor). Effective $R_2'$ is high during starting, which produces strong breakaway torque.
- At full load ($s \approx 0.03$), rotor frequency drops to $f_r \approx 1.8\text{ Hz}$, leakage reactance becomes negligible, and current spreads evenly across the full copper bar depth (or low-resistance inner copper cage). That yields low running losses and high efficiency.

NEMA MG 1 classifies industrial squirrel-cage motors into four standard torque-speed classes *(Chapman Ch. 6, pp. 344-346)*:

| NEMA Class | Starting torque ($T_{\text{st}}/T_{\text{FL}}$) | Breakdown torque ($T_{\max}/T_{\text{FL}}$) | Starting current | Full-load slip | Typical mechanical plant loads |
|---|---|---|---|---|---|
| **Design A** | Normal ($1.5$ to $1.75$) | High ($2.0$ to $3.0$) | High ($6$ to $8\times I_{\text{FL}}$) | Low ($< 5\%$) | Injection molding machines, fans, pumps where feeders tolerate high inrush |
| **Design B** | Normal ($1.2$ to $1.75$) | Normal ($2.0$ to $2.5$) | Normal ($5$ to $6\times I_{\text{FL}}$) | Low ($2\%$ to $5\%$) | **General-purpose standard**: centrifugal pumps, fans, blowers, machine tools |
| **Design C** | High ($2.0$ to $2.5$) | Normal ($1.9$ to $2.2$) | Normal (double cage) | Low ($< 5\%$) | Loaded conveyors, reciprocating compressors, crushers, positive-displacement pumps |
| **Design D** | Very high ($2.75+$) | Occurs near $s = 1$ | Low to normal | High ($5\%$ to $13\%$) | Punch presses with flywheels, shears, hoists, high-inertia intermittent loads |

![[acmach-02-torque-speed-nema-classes.webp|480]]
*Figure 2.1: (a) Computed torque-speed curves for Worked Example 2 comparing rated voltage, a 10% voltage dip, and added external rotor resistance shifting $s_{\max}$ to standstill; (b) normalized NEMA Design A, B, C, and D torque-speed characteristics overlaid with a quadratic centrifugal pump load. (Theraja Ch. 34, pp. 1266-1291; Chapman Ch. 6, pp. 336-346)*

> [!example] Worked Example 2. Breakdown torque, voltage dip impact, and wound-rotor starting resistance
> **Problem.** Using the $460\text{ V}$, $60\text{ Hz}$, 4-pole Y-connected induction motor parameters from Worked Example 1 ($R_1 = 0.240\ \Omega$, $R_2' = 0.180\ \Omega$, $X_1 = 0.641\ \Omega$, $X_2' = 0.961\ \Omega$, $X_m = 13.625\ \Omega$), calculate (a) the Thevenin equivalent parameters ($V_{\text{th}}, R_{\text{th}}, X_{\text{th}}$), (b) breakdown slip $s_{\max}$, breakdown torque $T_{\max}$, and standstill starting torque $T_{\text{st}}$, (c) the new $T_{\max}$ and $T_{\text{st}}$ during a $10\%$ feeder voltage dip, and (d) the external rotor resistance $R_{\text{ext}}'$ (referred to stator) needed if this were a wound-rotor motor to place peak torque right at standstill ($s_{\max} = 1$) *(adapted from Chapman Ch. 6, pp. 335-338; Theraja Ch. 34, pp. 1279-1281)*.
>
> **Basis.** Exact complex Thevenin reduction from Worked Example 1 ($V_1 = 265.58\text{ V}$, $\omega_s = 188.50\text{ rad/s}$).
>
> **Step 1. Thevenin voltage and impedance.**
> $$\mathbf{V}_{\text{th}} = 265.58\left(\frac{j13.625}{0.240 + j(0.641 + 13.625)}\right) = 265.58\left(\frac{13.625\angle 90^\circ}{14.268\angle 89.04^\circ}\right) \implies V_{\text{th}} = 253.62\text{ V}$$
> $$\mathbf{Z}_{\text{th}} = \frac{(j13.625)(0.240 + j0.641)}{0.240 + j14.266} = 0.2189 + j0.6155\ \Omega$$
>
> **Step 2. Breakdown slip, breakdown torque, and starting torque.**
> $$D = \sqrt{R_{\text{th}}^2 + (X_{\text{th}} + X_2')^2} = \sqrt{(0.2189)^2 + (0.6155 + 0.9608)^2} = 1.5914\ \Omega$$
> $$s_{\max} = \frac{R_2'}{D} = \frac{0.1800\ \Omega}{1.5914\ \Omega} = 0.1131 \quad (11.31\%, \text{ or } N = 1596.4\text{ rpm})$$
> $$T_{\max} = \frac{3 V_{\text{th}}^2}{2\omega_s (R_{\text{th}} + D)} = \frac{3(253.62\text{ V})^2}{2(188.50\text{ rad/s})(0.2189 + 1.5914\ \Omega)} = 282.76\text{ N}\cdot\text{m}$$
> $$T_{\text{st}} = \frac{3 V_{\text{th}}^2 R_2'}{\omega_s \left[(R_{\text{th}} + R_2')^2 + (X_{\text{th}} + X_2')^2\right]} = \frac{3(253.62)^2(0.1800)}{188.50\left[(0.3989)^2 + (1.5763)^2\right]} = 69.70\text{ N}\cdot\text{m}$$
>
> **Step 3. Effect of a $10\%$ voltage dip ($V = 0.90 V_{\text{rated}}$).**
> $$T_{\max,\text{dip}} = (0.90)^2 (282.76\text{ N}\cdot\text{m}) = 229.03\text{ N}\cdot\text{m}$$
> $$T_{\text{st},\text{dip}} = (0.90)^2 (69.70\text{ N}\cdot\text{m}) = 56.46\text{ N}\cdot\text{m}$$
>
> **Step 4. External referred rotor resistance for $s_{\max} = 1$.**
> $$R_2' + R_{\text{ext}}' = D = 1.5914\ \Omega \implies R_{\text{ext}}' = 1.5914 - 0.1800 = 1.411\ \Omega$$
>
> > [!success] Answer
> > (a) $V_{\text{th}} = 253.62\text{ V}$, $R_{\text{th}} = 0.219\ \Omega$, $X_{\text{th}} = 0.616\ \Omega$; (b) $s_{\max} = 11.31\%$, $T_{\max} = 282.76\text{ N}\cdot\text{m}$, $T_{\text{st}} = 69.70\text{ N}\cdot\text{m}$; (c) $10\%$ voltage dip cuts $T_{\max}$ to $229.03\text{ N}\cdot\text{m}$ and $T_{\text{st}}$ to $56.46\text{ N}\cdot\text{m}$ ($-19\%$); (d) $R_{\text{ext}}' = 1.411\ \Omega$ places $T_{\max} = 282.76\text{ N}\cdot\text{m}$ at standstill.

## 3. Three-phase motor starting methods and speed control

At standstill ($s = 1$), an induction motor produces zero mechanical back EMF, so the stator draws a **locked-rotor starting current** $I_{\text{DOL}}$ of $5$ to $7$ times its full-load current $I_{\text{FL}}$ at a low lagging power factor ($0.20$ to $0.40$). For motors under roughly $5\text{ hp}$ ($3.7\text{ kW}$), direct-on-line (DOL) starting causes negligible feeder disturbance. For larger plant motors ($15\text{ hp}$ to $500\text{ hp}$), that inrush current causes severe feeder voltage dips that dim lighting, drop out magnetic contactors, or trip utility overcurrent relays *(Theraja Ch. 35, pp. 1330-1335)*.

Because $T_d = 3 (I_2')^2 (R_2'/s) / \omega_s$, the ratio of DOL starting torque to full-load torque links directly to the starting-current multiple and full-load slip *(Theraja Ch. 35, p. 1331)*:

$$\frac{T_{\text{DOL}}}{T_{\text{FL}}} = \left(\frac{I_{\text{DOL}}}{I_{\text{FL}}}\right)^2 s_{\text{FL}}$$

### 3.1 Reduced-voltage and rotor-resistance starters

Every reduced-voltage starter trades away starting torque (which drops as $V^2$) to cut line inrush current. How much line current drops per unit of starting torque depends strictly on whether the starter uses **series impedance** or **transformer action** *(Theraja Ch. 35, pp. 1331-1336)*:

| Starting method | Motor phase voltage | Line starting current ($I_{\text{line,st}}$) | Starting torque ($T_{\text{st}}$) | Engineering trade-off |
|---|---|---|---|---|
| **Direct-On-Line (DOL)** | $100\%$ ($V_1$) | $I_{\text{DOL}}$ | $T_{\text{DOL}}$ | Simplest, lowest cost, highest starting torque; high inrush dip |
| **Primary resistor / reactor** (fraction $x < 1$) | $x V_1$ | $x I_{\text{DOL}}$ | $x^2 T_{\text{DOL}}$ | Smooth closed transition, low cost; poor torque per line ampere ($T/I \propto x$) |
| **Autotransformer** (tap $k < 1$) | $k V_1$ | $k^2 I_{\text{DOL}}$ | $k^2 T_{\text{DOL}}$ | Best torque per line ampere among reduced-voltage starters (transformer turns ratio cuts line current a second time) |
| **Wye-Delta ($Y$-$\Delta$)** ($\Delta$-rated motor) | $\dfrac{V_1}{\sqrt{3}}$ ($57.7\%$) | $\dfrac{1}{3} I_{\text{DOL}}$ | $\dfrac{1}{3} T_{\text{DOL}}$ | Requires 6 stator leads; fixed $1/3$ reduction suits light-starting centrifugal pumps and fans |
| **Rotor resistance** (wound rotor only) | $100\%$ ($V_1$) | Reduced (below $I_{\text{DOL}}$) | **Increased** (up to $T_{\max}$) | Simultaneous low inrush and high starting torque; higher motor cost and slip-ring maintenance |

> [!tip] Quick fact
> **Why does an autotransformer beat a series resistor at the same motor voltage?** At $70\%$ motor voltage ($k = x = 0.70$), both starters deliver the exact same reduced starting torque ($0.70^2 = 49\%$ of DOL). However, a series resistor passes the full motor current ($70\%$ of $I_{\text{DOL}}$) straight from the supply line, whereas an autotransformer steps the line current down by the tap ratio $k$ a second time to $0.70^2 = 49\%$ of $I_{\text{DOL}}$. *(Theraja Ch. 35, pp. 1332-1335)*

> [!info] NEMA locked-rotor kVA code letters
> Every NEMA motor nameplate prints a **Code Letter** (`A` through `V`) indicating locked-rotor apparent power per horsepower at rated voltage and frequency. For example, **Code G** (common on 4-pole Design B motors) specifies $5.60$ to $6.29\text{ kVA/hp}$. Knowing the code letter lets an engineer calculate worst-case DOL inrush current immediately: $I_{\text{DOL}} = (\text{kVA/hp} \times \text{hp} \times 1000) / (\sqrt{3} V_L)$ *(Chapman Ch. 6, pp. 346-347)*.

### 3.2 Solid-state soft starters and variable frequency drives (VFDs)

Modern industrial plants increasingly replace electromechanical reduced-voltage starters with power-electronic units (detailed further in [[Actuators, power electronics & drives]]):
- **Soft starter:** Uses antiparallel silicon-controlled rectifiers (SCRs) to ramp stator RMS voltage smoothly from roughly $30\%$ to $100\%$ over an adjustable acceleration time, eliminating mechanical shock on gearboxes and water hammer in pump discharge headers. Because frequency stays fixed at $60\text{ Hz}$, starting torque still follows $V^2$ and continuous speed control is not provided.
- **Variable Frequency Drive (VFD):** Rectifies three-phase AC to a DC bus and synthesizes variable-frequency, variable-voltage AC via PWM insulated-gate bipolar transistors (IGBTs). From [[Single-Phase and Three-Phase Transformers - Equivalent Circuits, Regulation, and Efficiency]], air-gap flux scales with the voltage-to-frequency ratio ($\Phi \propto V/f$). Below base frequency ($f \le 60\text{ Hz}$), the VFD holds **$V/f$ constant**, maintaining full rated flux and full rated torque (**constant-torque region**) while drawing only rated current during soft starting. Above base frequency ($f > 60\text{ Hz}$), voltage is capped at $V_{\text{rated}}$ to protect winding insulation; flux drops as $1/f$ and available torque drops as $1/f$ while power remains constant (**field-weakening / constant-power region**) *(Theraja Ch. 35, p. 1341; Chapman Ch. 6, pp. 352-354)*.

![[acmach-03-motor-starting-comparison.webp|480]]
*Figure 3.1: (a) Comparison of line starting current and starting torque (% of DOL) across DOL, 70% primary resistor, 70% autotransformer, and Wye-Delta starters for Worked Example 3; (b) VFD rated torque, power, and voltage envelopes across the constant-torque and field-weakening regions. (Theraja Ch. 35, pp. 1331-1341)*

> [!example] Worked Example 3. Comparing motor starters and sizing an autotransformer tap
> **Problem.** A $460\text{ V}$, $60\text{ Hz}$, $50\text{ hp}$, three-phase $\Delta$-rated squirrel-cage induction motor has a full-load current of $I_{\text{FL}} = 62.0\text{ A}$ and full-load slip of $s_{\text{FL}} = 4.0\%$. When started direct-on-line (DOL), it draws $6.0$ times full-load current. Calculate the supply line starting current and starting torque (as a multiple of $T_{\text{FL}}$) for (a) DOL starting, (b) a Wye-Delta ($Y$-$\Delta$) starter, (c) an autotransformer starter on its $70\%$ tap, and (d) a primary resistor starter reducing motor voltage to $70\%$. (e) If the driven machine requires a minimum breakaway torque of $1.20\,T_{\text{FL}}$, find the minimum autotransformer tap ratio $k_{\min}$ and the resulting supply line current *(Theraja Ch. 35, pp. 1333-1336)*.
>
> **Basis.** Constant standstill rotor impedance; neglect autotransformer magnetizing current and losses.
>
> **Step 1. Part (a) DOL starting current and torque.**
> $$I_{\text{DOL}} = 6.0\, I_{\text{FL}} = 6.0(62.0\text{ A}) = 372.0\text{ A}$$
> $$\frac{T_{\text{DOL}}}{T_{\text{FL}}} = \left(\frac{I_{\text{DOL}}}{I_{\text{FL}}}\right)^2 s_{\text{FL}} = (6.0)^2(0.040) = 1.44 \implies T_{\text{DOL}} = 1.44\, T_{\text{FL}}$$
>
> **Step 2. Part (b) Wye-Delta starter.**
> $$I_{Y\text{-}\Delta} = \frac{1}{3} I_{\text{DOL}} = \frac{372.0\text{ A}}{3} = 124.0\text{ A}\quad (2.00\,I_{\text{FL}})$$
> $$T_{Y\text{-}\Delta} = \frac{1}{3} T_{\text{DOL}} = \frac{1.44}{3}\, T_{\text{FL}} = 0.48\, T_{\text{FL}}$$
>
> **Step 3. Part (c) Autotransformer starter at $k = 0.70$.**
> $$I_{\text{motor}} = k I_{\text{DOL}} = (0.70)(372.0\text{ A}) = 260.4\text{ A}$$
> $$I_{\text{line,auto}} = k^2 I_{\text{DOL}} = (0.70)^2(372.0\text{ A}) = 182.3\text{ A}\quad (2.94\,I_{\text{FL}})$$
> $$T_{\text{auto}} = k^2 T_{\text{DOL}} = (0.70)^2(1.44\,T_{\text{FL}}) = 0.706\, T_{\text{FL}}$$
>
> **Step 4. Part (d) Primary resistor starter at $x = 0.70$.**
> $$I_{\text{line,res}} = x I_{\text{DOL}} = (0.70)(372.0\text{ A}) = 260.4\text{ A}\quad (4.20\,I_{\text{FL}})$$
> $$T_{\text{res}} = x^2 T_{\text{DOL}} = (0.70)^2(1.44\,T_{\text{FL}}) = 0.706\, T_{\text{FL}}$$
>
> **Step 5. Part (e) Minimum autotransformer tap for $T_{\text{st}} = 1.20\,T_{\text{FL}}$.**
> $$k_{\min}^2 (1.44\, T_{\text{FL}}) = 1.20\, T_{\text{FL}} \implies k_{\min} = \sqrt{\frac{1.20}{1.44}} = 0.9129\quad (91.3\%\text{ tap})$$
> $$I_{\text{line}} = k_{\min}^2 I_{\text{DOL}} = \left(\frac{1.20}{1.44}\right)(372.0\text{ A}) = 310.0\text{ A}\quad (5.00\,I_{\text{FL}})$$
>
> > [!success] Answer
> > (a) DOL: $372.0\text{ A}$, $1.44\,T_{\text{FL}}$; (b) $Y$-$\Delta$: $124.0\text{ A}$, $0.48\,T_{\text{FL}}$; (c) $70\%$ autotransformer: $182.3\text{ A}$ line ($260.4\text{ A}$ motor), $0.706\,T_{\text{FL}}$; (d) $70\%$ primary resistor: $260.4\text{ A}$ line, $0.706\,T_{\text{FL}}$; (e) $k_{\min} = 91.3\%$ tap drawing $310.0\text{ A}$ from the line.

## 4. Synchronous generators (alternators): equivalent circuit, regulation, and parallel operation

In a power plant turbine hall, a three-phase **synchronous generator (alternator)** places its high-voltage three-phase armature winding on the stationary laminated stator so heavy busbar cables bolt directly to stationary terminals without sliding brushes. The rotor carries a relatively low-power DC field winding supplied either through two slip rings or via a **brushless exciter** (a shaft-mounted small AC generator feeding rotating silicon diodes) *(Theraja Ch. 37, pp. 1402-1406)*.

As introduced in [[DC & AC machinery]], prime-mover speed dictates rotor geometry: high-speed steam and gas turbines ($1800$ or $3600\text{ rpm}$ at $60\text{ Hz}$) drive 2-pole or 4-pole **cylindrical (non-salient) rotors** machined from solid forged steel cylinders to withstand extreme centrifugal stress, whereas low-speed hydro turbines and diesel engines ($100$ to $1200\text{ rpm}$) drive large-diameter multi-pole **salient-pole rotors** *(Theraja Ch. 37, pp. 1403-1406)*.

### 4.1 Winding factors and harmonic suppression

Real alternator coils are distributed across $m$ slots per pole per phase (slot angle $\beta = 180^\circ / [\text{slots/pole}]$) and short-pitched (chorded) by an electrical angle $\alpha$ below a full $180^\circ$ pole pitch. The resulting fundamental per-phase RMS EMF is *(Theraja Ch. 37, pp. 1411-1415)*:

$$E_{\text{ph}} = 4.44\, f \Phi T_{\text{ph}} k_p k_d, \qquad k_p = \cos\left(\frac{\alpha}{2}\right), \qquad k_d = \frac{\sin(m\beta / 2)}{m \sin(\beta / 2)}$$

Short-pitching sacrifices a tiny fraction of fundamental voltage (typically $3\%$ to $5\%$) to gain a major waveform benefit: for the $n$th odd space harmonic, the pitch factor is $k_{pn} = \cos(n\alpha / 2)$. Choosing a coil pitch of $4/5$ of a pole pitch ($\alpha = 36^\circ$) makes $k_{p5} = \cos(5 \times 36^\circ / 2) = \cos 90^\circ = 0$, completely eliminating the 5th harmonic while preserving $k_{p1} = \cos 18^\circ = 0.951$ of the fundamental *(Theraja Ch. 37, p. 1413)*.

> [!tip] Quick fact
> To eliminate the **$n$th harmonic** completely from an alternator's generated phase voltage, short-pitch the coils by $\alpha = 180^\circ / n$. For the 5th harmonic, $\alpha = 36^\circ$ (coil span $= 4/5$ pole pitch); for the 7th harmonic, $\alpha = 25.7^\circ$. Triplen harmonics (3rd, 9th, 15th) cancel automatically in the **line-to-line voltage** of any balanced three-phase Y-connected stator. *(Theraja Ch. 37, pp. 1413-1414)*

### 4.2 OCC/SCC tests, synchronous impedance, and voltage regulation

When stator load current $\mathbf{I}_a$ flows, its rotating armature MMF interacts with the rotor DC field (**armature reaction**): purely cross-magnetizing at unity PF, **demagnetizing** at lagging PF, and **magnetizing** at leading PF. Representing armature reaction by a fictitious reactance $X_{ar}$ in series with stator leakage reactance $X_L$ yields the **synchronous reactance** $X_s = X_L + X_{ar}$ and **synchronous impedance** $\mathbf{Z}_s = R_a + j X_s$ *(Theraja Ch. 37, pp. 1420-1425)*.

Two shop tests at rated speed extract $Z_s$ without loading the generator to full MVA *(Theraja Ch. 37, pp. 1426-1428; Chapman Ch. 4, pp. 207-212)*:
- **Open-Circuit Characteristic (OCC):** Run the alternator at synchronous speed with open terminals and plot open-circuit line voltage $E_{\text{oc,L}}$ against DC field current $I_f$. The curve bends downward at high $I_f$ due to iron saturation.
- **Short-Circuit Characteristic (SCC):** Short all three armature terminals through ammeters and plot steady-state short-circuit current $I_{\text{sc}}$ against $I_f$. Because lagging armature reaction strongly demagnetizes the core under short circuit, the iron stays unsaturated and the SCC is a straight line through the origin.

At any chosen field current $I_f$, the synchronous impedance per phase is:

$$Z_s = \frac{E_{\text{oc,ph}}}{I_{\text{sc}}} = \frac{E_{\text{oc,L}} / \sqrt{3}}{I_{\text{sc}}}, \qquad X_s = \sqrt{Z_s^2 - R_a^2}$$

The **Short-Circuit Ratio (SCR)** is the ratio of field current needed for rated open-circuit voltage to field current needed for rated short-circuit current; it equals the reciprocal of saturated per-unit synchronous reactance ($\text{SCR} \approx 1 / X_{s,\text{pu}}$). Higher SCR means a physically larger air gap, better voltage regulation, and higher steady-state stability margin *(Theraja Ch. 37, p. 1429)*.

Under load at terminal phase voltage $V_p$ and power factor angle $\phi$, the internal no-load EMF $\mathbf{E}_0 = \mathbf{V}_p + \mathbf{I}_a (R_a + j X_s)$ and voltage regulation are:

$$E_0 = \sqrt{(V_p\cos\phi + I_a R_a)^2 + (V_p\sin\phi \pm I_a X_s)^2}, \qquad \text{VR} = \frac{E_0 - V_p}{V_p} \times 100\%$$

Use $+$ for **lagging PF** and $-$ for **leading PF**. Because the synchronous-impedance (EMF) method uses a constant $X_s$ value (often unsaturated), it overestimates the demagnetizing effect at full load and therefore yields a **pessimistic** (higher than actual) regulation *(Theraja Ch. 37, p. 1430)*[^vr-method].

### 4.3 Power-angle curve and parallel governor droop sharing

For a cylindrical-rotor synchronous machine connected to a constant-voltage, constant-frequency grid (**infinite bus**), $R_a \ll X_s$, and real and reactive three-phase power follow the exact **power-angle equations** *(Theraja Ch. 37, pp. 1451-1455; Chapman Ch. 4, pp. 216-220)*:

$$P = \frac{3 V_p E_0}{X_s}\sin\delta = P_{\max}\sin\delta, \qquad Q = \frac{3 V_p}{X_s}(E_0\cos\delta - V_p)$$

where $\delta$ is the **power (load) angle** between $\mathbf{E}_0$ and $\mathbf{V}_p$ ($\mathbf{E}_0$ leads $\mathbf{V}_p$ in a generator; $\mathbf{E}_b$ lags $\mathbf{V}_p$ in a motor). Real power peaks at $\delta = 90^\circ$ (**static stability limit** $P_{\max} = 3 V_p E_0 / X_s$). Normal full-load operation stays within $\delta = 15^\circ$ to $35^\circ$ to preserve dynamic stability during grid faults.

Before paralleling an incoming alternator onto a live bus, verify all four synchronizing conditions from [[DC & AC machinery]] (matching voltage magnitude, frequency, phase sequence, and zero phase angle via a synchroscope or dark-lamp method). When two isolated alternators operate in parallel without an infinite bus, each prime mover's **speed governor** drops frequency linearly as load rises:

$$P = s_P (f_{\text{nl}} - f_{\text{sys}})$$

where $s_P$ is the governor slope ($\text{MW/Hz}$ or $\text{kW/Hz}$) and $f_{\text{nl}}$ is the no-load governor setpoint. Because both machines must run at the same electrical frequency $f_{\text{sys}}$, setting $P_A + P_B = P_{\text{load}}$ solves uniquely for $f_{\text{sys}}$ and each generator's real-power share *(Chapman Ch. 4, pp. 230-235)*.

![[acmach-04-alternator-occscc-and-power-angle.webp|480]]
*Figure 4.1: (a) Alternator Open-Circuit Characteristic (OCC) and Short-Circuit Characteristic (SCC) showing $Z_s$ extraction at $I_f = 40\text{ A}$ for Worked Example 4a; (b) cylindrical-rotor power-angle curve $P(\delta)$ showing the rated operating point ($\delta = 14.4^\circ$) and static stability limit ($P_{\max} = 4.83\text{ MW}$) for Worked Example 4b. (Theraja Ch. 37, pp. 1427-1455; Chapman Ch. 4, pp. 210-220)*

> [!example] Worked Example 4. Alternator OCC/SCC regulation, power-angle limit, and parallel droop sharing
> **Problem.** (a) A $1500\text{ kVA}$, $6600\text{ V}$, $60\text{ Hz}$, 3-phase Y-connected cylindrical-rotor alternator has an effective armature resistance of $R_a = 0.50\ \Omega$/phase. At a DC field current of $I_f = 40\text{ A}$, the OCC gives $E_{\text{oc,L}} = 4200\text{ V}$ (line-to-line) and the SCC gives $I_{\text{sc}} = 210\text{ A}$. Compute $Z_s$, $X_s$, and the voltage regulation at full load for (i) $0.80$ lagging PF and (ii) $0.80$ leading PF. (b) Neglecting $R_a$, find the power angle $\delta$ and static stability limit $P_{\max}$ at full load and $0.80$ lagging PF. (c) Two parallel alternators supply a combined plant load of $P_L = 2.50\text{ MW}$: Generator A has $f_{\text{nl},A} = 61.5\text{ Hz}$ with $s_{PA} = 1.0\text{ MW/Hz}$, and Generator B has $f_{\text{nl},B} = 61.0\text{ Hz}$ with $s_{PB} = 1.5\text{ MW/Hz}$. Find the system frequency $f_{\text{sys}}$ and each generator's real power output *(adapted from Theraja Ch. 37, pp. 1427-1430; Chapman Ch. 4, pp. 219, 234)*.
>
> **Basis.** Balanced Y-connected stator; synchronous-impedance (EMF) method for part (a); lossless cylindrical-rotor model for part (b).
>
> **Step 1. Part (a) rated per-phase quantities and OCC/SCC synchronous impedance.**
> $$V_p = \frac{6600\text{ V}}{\sqrt{3}} = 3810.5\text{ V}, \qquad I_a = \frac{1,500,000\text{ VA}}{\sqrt{3}(6600\text{ V})} = 131.22\text{ A}$$
> $$E_{\text{oc,ph}} = \frac{4200\text{ V}}{\sqrt{3}} = 2424.9\text{ V} \implies Z_s = \frac{2424.9\text{ V}}{210\text{ A}} = 11.547\ \Omega$$
> $$X_s = \sqrt{Z_s^2 - R_a^2} = \sqrt{(11.547)^2 - (0.50)^2} = 11.536\ \Omega$$
>
> **Step 2. Part (a) voltage regulation at $0.80$ lagging and $0.80$ leading PF ($\sin\phi = 0.60$).**
> $$E_{0,\text{lag}} = \sqrt{\left[(3810.5)(0.80) + (131.22)(0.50)\right]^2 + \left[(3810.5)(0.60) + (131.22)(11.536)\right]^2} = 4913.0\text{ V}$$
> $$\text{VR}_{\text{lag}} = \frac{4913.0 - 3810.5}{3810.5} \times 100\% = +28.93\%$$
> $$E_{0,\text{lead}} = \sqrt{\left[(3810.5)(0.80) + (131.22)(0.50)\right]^2 + \left[(3810.5)(0.60) - (131.22)(11.536)\right]^2} = 3208.4\text{ V}$$
> $$\text{VR}_{\text{lead}} = \frac{3208.4 - 3810.5}{3810.5} \times 100\% = -15.80\%$$
>
> **Step 3. Part (b) power angle $\delta$ and static stability limit $P_{\max}$ ($R_a \approx 0$).**
> $$\mathbf{E}_0 = V_p + j X_s I_a(\cos\phi - j\sin\phi) = 3810.5 + j(11.536)(131.22)(0.80 - j0.60) = 4718.8 + j1211.0\text{ V}$$
> $$E_0 = 4871.7\text{ V}, \qquad \delta = \arctan\left(\frac{1211.0}{4718.8}\right) = 14.39^\circ$$
> $$P_{\max} = \frac{3 V_p E_0}{X_s} = \frac{3(3810.5\text{ V})(4871.7\text{ V})}{11.536\ \Omega} = 4.827\text{ MW}$$
>
> **Step 4. Part (c) parallel governor droop load sharing.**
> $$P_A + P_B = s_{PA}(f_{\text{nl},A} - f_{\text{sys}}) + s_{PB}(f_{\text{nl},B} - f_{\text{sys}}) = P_L$$
> $$1.0(61.5 - f_{\text{sys}}) + 1.5(61.0 - f_{\text{sys}}) = 2.50 \implies 153.0 - 2.5 f_{\text{sys}} = 2.50 \implies f_{\text{sys}} = 60.20\text{ Hz}$$
> $$P_A = 1.0(61.5 - 60.20) = 1.30\text{ MW}, \qquad P_B = 1.5(61.0 - 60.20) = 1.20\text{ MW}$$
>
> > [!success] Answer
> > (a) $Z_s = 11.55\ \Omega$, $X_s = 11.54\ \Omega$; $\text{VR} = +28.93\%$ ($0.80$ lag) and $-15.80\%$ ($0.80$ lead). (b) $\delta = 14.39^\circ$, $P_{\max} = 4.83\text{ MW}$. (c) $f_{\text{sys}} = 60.20\text{ Hz}$, $P_A = 1.30\text{ MW}$, $P_B = 1.20\text{ MW}$.

## 5. Synchronous motors, V-curves, and industrial power factor correction

A three-phase **synchronous motor** is physically the same machine as an alternator operated with electrical power flowing into the stator and mechanical power exiting the shaft. Its speed locks strictly to $N_s = 120 f / P$ regardless of shaft load up to pull-out torque ($T_{\max} = P_{\max}/\omega_s$), making it valuable for large low-speed compressors, ball mills, and constant-speed pumps.

Because a stationary DC-excited rotor experiences alternating forward and reverse torque pulses sixty times per second as the stator field sweeps past it, the average starting torque of a bare synchronous motor is **strictly zero**. Practical synchronous motors solve this by embedding heavy short-circuited copper **damper (amortisseur) bars** into the rotor pole faces. During startup, the field winding is shorted through a discharge resistor (to prevent high induced transformer voltages) while the damper bars accelerate the rotor as a squirrel-cage induction motor up to roughly $95\%$ of $N_s$; applying DC field excitation then pulls the rotor into magnetic lockstep *(Theraja Ch. 38, pp. 1491, 1510-1511)*. Damper bars also damp mechanical oscillations (**hunting**) whenever shaft load changes suddenly.

### 5.1 Phasor equation, V-curves, and excitation control

In a motor, terminal voltage drives current against the internal back EMF $\mathbf{E}_b$. That reverses the KVL sign relative to an alternator *(Theraja Ch. 38, pp. 1495-1498)*:

$$\mathbf{V}_p = \mathbf{E}_b + \mathbf{I}_a (R_a + j X_s) \implies \mathbf{E}_b = \mathbf{V}_p - \mathbf{I}_a (R_a + j X_s)$$

At a fixed mechanical shaft load, real power $P = 3 V_p I_a \cos\phi$ stays constant, so the active current component $I_a \cos\phi$ is fixed. Varying DC field current $I_f$ changes $E_b$ and shifts only the reactive current component $I_a \sin\phi$. Plotting $I_a$ versus $I_f$ traces the **V-curves** *(Theraja Ch. 38, pp. 1502-1504)*:
- **Under-excited** ($E_b \cos\delta < V_p$): motor draws **lagging** current (absorbing reactive power $Q$ from the grid).
- **Normal excitation** ($E_b \cos\delta = V_p$): motor operates at **unity power factor** ($\cos\phi = 1$) with minimum armature current $I_a$.
- **Over-excited** ($E_b \cos\delta > V_p$): motor draws **leading** current (it supplies reactive power to the grid like a rotating capacitor bank).

> [!tip] Quick fact
> An over-excited synchronous motor running **unloaded** ($P_{\text{sh}} = 0$) solely to supply leading kVAR for utility or plant power factor correction is called a **synchronous condenser**. More often in industrial plants, an over-excited synchronous motor drives a heavy continuous mechanical load (such as a plant air compressor) while simultaneously canceling the lagging kVAR of nearby induction motors. *(Theraja Ch. 38, pp. 1505-1507)*

![[acmach-05-sync-motor-vcurves-and-pfc.webp|480]]
*Figure 5.1: (a) Synchronous motor V-curves showing armature current versus DC field excitation at no load, half load, and full load along with the unity-PF locus; (b) industrial plant complex-power triangle for Worked Example 5 showing an over-excited synchronous motor lifting plant PF from 0.75 lagging to 0.95 lagging. (Theraja Ch. 38, pp. 1503-1508)*

> [!example] Worked Example 5. Industrial plant power factor correction using a loaded synchronous motor
> **Problem.** An industrial plant draws $P_1 = 500\text{ kW}$ at $0.75$ lagging power factor from a $460\text{ V}$, three-phase feeder. The plant installs a new reciprocating compressor driven by a synchronous motor rated at $150\text{ kW}$ shaft output with $92\%$ efficiency. If the synchronous motor is over-excited to bring the overall combined plant power factor up to $0.95$ lagging, calculate (a) the required real input power $P_{\text{sm}}$ of the synchronous motor, (b) the leading reactive power $Q_{\text{sm}}$ the motor must supply, (c) the required kVA rating $S_{\text{sm}}$ and operating power factor of the synchronous motor, and (d) the feeder line current before and after installation *(adapted from Theraja Ch. 38, pp. 1506-1508)*.
>
> **Basis.** Motor nameplate ($150\text{ kW}$) is shaft output; lagging reactive power taken as positive ($Q > 0$), leading reactive power as negative ($Q < 0$).
>
> **Step 1. Existing plant power triangle and feeder current.**
> $$\theta_1 = \arccos(0.75) = 41.41^\circ, \qquad Q_1 = P_1 \tan\theta_1 = (500\text{ kW})(0.8819) = 440.96\text{ kVAR (lag)}$$
> $$S_1 = \frac{500\text{ kW}}{0.75} = 666.67\text{ kVA}, \qquad I_{L,\text{old}} = \frac{666,670\text{ VA}}{\sqrt{3}(460\text{ V})} = 836.7\text{ A}$$
>
> **Step 2. Synchronous motor real input power and new combined plant totals.**
> $$P_{\text{sm}} = \frac{P_{\text{sh,sm}}}{\eta_{\text{sm}}} = \frac{150\text{ kW}}{0.92} = 163.04\text{ kW}$$
> $$P_{\text{tot}} = P_1 + P_{\text{sm}} = 500.0 + 163.04 = 663.04\text{ kW}$$
> $$\theta_{\text{tot}} = \arccos(0.95) = 18.19^\circ, \qquad Q_{\text{tot}} = P_{\text{tot}} \tan\theta_{\text{tot}} = (663.04\text{ kW})(0.3287) = 217.93\text{ kVAR (lag)}$$
>
> **Step 3. Synchronous motor reactive power, kVA rating, and operating power factor.**
> $$Q_{\text{sm}} = Q_{\text{tot}} - Q_1 = 217.93 - 440.96 = -223.03\text{ kVAR}\quad (223.03\text{ kVAR leading})$$
> $$S_{\text{sm}} = \sqrt{P_{\text{sm}}^2 + Q_{\text{sm}}^2} = \sqrt{(163.04)^2 + (-223.03)^2} = 276.27\text{ kVA}$$
> $$\text{PF}_{\text{sm}} = \frac{P_{\text{sm}}}{S_{\text{sm}}} = \frac{163.04\text{ kW}}{276.27\text{ kVA}} = 0.590\text{ leading}$$
>
> **Step 4. New combined plant apparent power and feeder line current.**
> $$S_{\text{tot}} = \frac{P_{\text{tot}}}{0.95} = \frac{663.04\text{ kW}}{0.95} = 697.94\text{ kVA}, \qquad I_{L,\text{new}} = \frac{697,940\text{ VA}}{\sqrt{3}(460\text{ V})} = 876.0\text{ A}$$
>
> > [!success] Answer
> > (a) $P_{\text{sm}} = 163.04\text{ kW}$; (b) $Q_{\text{sm}} = 223.03\text{ kVAR}$ leading; (c) $S_{\text{sm}} = 276.3\text{ kVA}$ at $0.590$ leading PF; (d) adding $150\text{ kW}$ of mechanical load raises total plant apparent power by only $31.3\text{ kVA}$ (feeder current rises modestly from $836.7\text{ A}$ to $876.0\text{ A}$).

## 6. Motor selection, enclosures, thermal classes, and duty-cycle sizing

Choosing an electric motor for a mechanical plant is a systems match across five engineering constraints: **load torque profile**, **environmental enclosure**, **insulation thermal life**, **altitude/ambient derating**, and **duty-cycle heating**.

### 6.1 Mechanical load torque profiles and machine selection

Every driven machine falls into one of three torque-speed categories:
- **Constant-torque loads** ($T_L = \text{const}$, $P_L \propto N$): belt conveyors, positive-displacement pumps, reciprocating compressors, cranes, and hoists. They often demand high breakaway torque (NEMA Design C or D, wound-rotor, or constant-$V/f$ VFD).
- **Variable-torque (quadratic) loads** ($T_L \propto N^2$, $P_L \propto N^3$): centrifugal pumps, centrifugal fans, and blowers obeying the turbomachinery affinity laws. Breakaway torque is low ($10\%$ to $20\%$ of full load), so NEMA Design B motors with Wye-Delta or VFD starting fit well. Because power drops as the cube of speed, reducing pump or fan speed by $20\%$ via a VFD cuts shaft power demand by nearly $50\%$ ($0.80^3 = 0.512$).
- **Constant-power loads** ($T_L \propto 1/N$, $P_L = \text{const}$): lathe spindles, boring mills, and center-driven winders, which require high torque at low speed and lower torque at high speed (matching a VFD's field-weakening region or a DC shunt motor).

| Criterion | Squirrel-cage induction | Wound-rotor induction | Synchronous motor |
|---|---|---|---|
| **Best power range** | Fractional hp to $10,000+\text{ hp}$ | $50\text{ hp}$ to $5000\text{ hp}$ | Large continuous loads ($> 200\text{ hp}$), especially low speed |
| **Speed behavior** | Slight droop ($2\%$ to $5\%$ slip) | Adjustable via rotor resistors | Strictly constant ($N_s = 120f/P$) |
| **Power factor** | Always lagging ($0.75$ to $0.90$ FL; poor at light load) | Lagging | Adjustable (unity or leading for plant PF correction) |
| **Maintenance** | Lowest (no brushes or slip rings) | Slip rings and brushes | Brushless exciter or low-current DC slip rings |

### 6.2 Enclosures, insulation classes, service factor, and derating

Motor failure in industrial plants is overwhelmingly **thermal insulation degradation** or **environmental contamination** rather than mechanical shaft fracture:

- **Enclosures (NEMA / IEC IP):**
  - **Open Drip-Proof (ODP / IP22):** Cooling air blows directly over internal windings; suited only for clean, dry indoor rooms.
  - **Totally Enclosed Fan-Cooled (TEFC / IP54–IP55):** Sealed housing with external shaft-mounted fan blowing air across cast cooling fins; the standard choice for dusty, humid, or outdoor industrial plants.
  - **Explosion-Proof (XP):** Heavy flame-path castings designed to contain an internal gas or dust explosion without igniting a hazardous Class I or Class II atmosphere.
- **Insulation thermal classes (NEMA/IEC, $40^\circ\text{C}$ standard ambient):** Class **A** ($105^\circ\text{C}$ max hot-spot), Class **B** ($130^\circ\text{C}$), Class **F** ($155^\circ\text{C}$, modern industrial standard), and Class **H** ($180^\circ\text{C}$). By the **Arrhenius thermal-life rule**, every $10^\circ\text{C}$ continuous temperature rise above the insulation class limit cuts winding insulation life roughly **in half**.
- **Service Factor (SF):** A multiplier on the nameplate (commonly $1.15$ for ODP and modern TEFC motors) indicating the permissible short-term overload at rated voltage and frequency. Running continuously at $1.15\times$ rated load raises winding temperature and shortens insulation life; engineers size continuous drives at or below $1.0\times$ nameplate rating.
- **Altitude and ambient derating:** Standard ratings assume ambient temperature $\le 40^\circ\text{C}$ and elevation $\le 1000\text{ m}$ ($3300\text{ ft}$). Above $1000\text{ m}$, lower air density reduces convective cooling; a standard engineering rule derates allowable output by approximately **$1\%$ per $100\text{ m}$** above $1000\text{ m}$ (for example, $10\%$ derating at $2000\text{ m}$)[^altitude-std].

> [!tip] Quick fact
> **Oversizing an induction motor hurts efficiency and power factor.** Below roughly $50\%$ of rated load, constant magnetizing current $I_m$ dominates stator current, so power factor plunges ($0.40$ to $0.65$) and efficiency drops. Best industrial practice selects a standard motor frame whose rated shaft power places normal operation between **$75\%$ and $95\%$** of nameplate capacity.

### 6.3 Intermittent duty-cycle sizing (RMS power method)

For machines with fluctuating periodic loads (crushers, punch presses, cranes, cyclic batch mixers), winding copper heating scales with current squared ($I^2 R \propto P^2$). Sizing the motor for the brief peak load wastes capital and degrades power factor; instead, engineers compute the thermally equivalent **root-mean-square (RMS) power** $P_{\text{rms}}$ over one full cycle and check that peak load never exceeds the motor's pull-out torque *(Theraja Ch. 35; industrial drive practice)*:

$$P_{\text{rms}} = \sqrt{\frac{\sum P_i^2 t_i}{t_{\text{eff}}}}$$

Because a self-cooled motor's shaft fan stops spinning during rest intervals, standstill cooling is reduced relative to running cooling. Standard practice discounts rest time $t_{\text{rest}}$ in the denominator:
- **Open (ODP) motor:** $t_{\text{eff}} = t_{\text{run}} + \dfrac{1}{3} t_{\text{rest}}$ (or $1/4$ for heavily ventilated frames).
- **Totally enclosed (TEFC) motor:** $t_{\text{eff}} = t_{\text{run}} + \dfrac{1}{2} t_{\text{rest}}$ (because housing convection continues even without the external fan).

After selecting the next standard frame size $\ge P_{\text{rms}}$, verify **peak torque**: $P_{\text{peak}} \le 0.80\, T_{\max,\text{pu}}\, P_{\text{rated}}$ (typically $P_{\text{peak}} \le 1.6\, P_{\text{rated}}$ to $2.0\, P_{\text{rated}}$ for NEMA Design B).

![[acmach-06-load-matching-and-rms-duty.webp|480]]
*Figure 6.1: (a) Constant-torque, quadratic (centrifugal), and constant-power mechanical load profiles versus speed; (b) periodic industrial duty cycle and computed TEFC $P_{\text{rms}}$ motor sizing for Worked Example 6a.*

> [!example] Worked Example 6. Intermittent duty-cycle RMS sizing and high-altitude pump motor selection
> **Problem.** (a) An industrial crusher driven by a TEFC NEMA Design B motor repeats a $90\text{ s}$ duty cycle: $45\text{ kW}$ for $15\text{ s}$, $20\text{ kW}$ for $30\text{ s}$, $10\text{ kW}$ for $15\text{ s}$, and rest ($0\text{ kW}$) for $30\text{ s}$. Compute the required RMS power $P_{\text{rms}}$ and select a standard IEC motor frame size ($22, 30, 37, 45\text{ kW}$), verifying that the peak load stays below the $2.0\times$ NEMA B pull-out limit. (b) A centrifugal pump installed at a highland water station at $2000\text{ m}$ elevation ($40^\circ\text{C}$ ambient) requires $38.0\text{ kW}$ continuous shaft power from a $460\text{ V}$, $60\text{ Hz}$ three-phase supply. Apply altitude derating ($1\%$ per $100\text{ m}$ above $1000\text{ m}$) to select the standard IEC motor frame ($37, 45, 55\text{ kW}$), and calculate its operating line current if $\eta = 93\%$ and $\text{PF} = 0.88$ lagging at the $38.0\text{ kW}$ duty point.
>
> **Basis.** TEFC standstill cooling factor $= 0.50$; standard IEC continuous-duty frame steps; nameplate power is shaft output.
>
> **Step 1. Part (a) numerator $\sum P_i^2 t_i$ and effective cycle time $t_{\text{eff}}$.**
> $$\sum P_i^2 t_i = (45\text{ kW})^2(15\text{ s}) + (20\text{ kW})^2(30\text{ s}) + (10\text{ kW})^2(15\text{ s}) + (0)^2(30\text{ s})$$
> $$\sum P_i^2 t_i = 30,375 + 12,000 + 1500 = 43,875\text{ kW}^2\cdot\text{s}$$
> $$t_{\text{run}} = 15 + 30 + 15 = 60.0\text{ s}, \qquad t_{\text{eff}} = t_{\text{run}} + 0.5\, t_{\text{rest}} = 60.0 + 0.5(30.0) = 75.0\text{ s}$$
>
> **Step 2. Part (a) RMS power and peak-torque verification.**
> $$P_{\text{rms}} = \sqrt{\frac{43,875\text{ kW}^2\cdot\text{s}}{75.0\text{ s}}} = \sqrt{585.0} = 24.19\text{ kW}$$
> Select the next standard IEC frame: **$30\text{ kW}$**. Peak-to-rated ratio:
> $$\frac{P_{\text{peak}}}{P_{\text{rated}}} = \frac{45\text{ kW}}{30\text{ kW}} = 1.50 < 2.00\quad (\text{safe below NEMA Design B breakdown torque})$$
>
> **Step 3. Part (b) altitude derating and sea-level frame selection.**
> $$\text{Derating} = 1\% \times \frac{2000\text{ m} - 1000\text{ m}}{100\text{ m}} = 10\% \implies \text{Derating factor} = 0.90$$
> $$P_{\text{req,sea}} = \frac{38.0\text{ kW}}{0.90} = 42.22\text{ kW} \implies \text{select standard }\mathbf{45\text{ kW}}\text{ frame}$$
>
> **Step 4. Part (b) operating electrical input power and line current at $38.0\text{ kW}$ shaft load.**
> $$P_{\text{in}} = \frac{P_{\text{sh}}}{\eta} = \frac{38.0\text{ kW}}{0.93} = 40.86\text{ kW}$$
> $$I_L = \frac{P_{\text{in}}}{\sqrt{3}\, V_L \cos\phi} = \frac{40,860\text{ W}}{\sqrt{3}(460\text{ V})(0.88)} = 58.28\text{ A}$$
>
> > [!success] Answer
> > (a) $P_{\text{rms}} = 24.19\text{ kW}$; select a **$30\text{ kW}$** TEFC frame (peak load is $1.50\times$ rated, safely below $2.0\times$ breakdown). (b) Altitude derating at $2000\text{ m}$ is $10\%$ ($P_{\text{req,sea}} = 42.22\text{ kW}$), so select a **$45\text{ kW}$** motor; at $38.0\text{ kW}$ shaft load it draws $40.86\text{ kW}$ and $58.28\text{ A}$.

## 7. Self-checks

> [!question]- 1. Why does the IEEE induction motor equivalent circuit split $R_2'/s$ into $R_2'$ plus $R_2'(1-s)/s$?
> > [!success]- Answer
> > $R_2'$ dissipates the real ohmic heating in the rotor bars ($P_{\text{RCL}} = 3 (I_2')^2 R_2' = s P_{\text{ag}}$), whereas $R_2'(1-s)/s$ accounts for the electrical power converted into mechanical torque on the shaft ($P_{\text{conv}} = (1-s) P_{\text{ag}}$). Together they sum to air-gap power $P_{\text{ag}}$.

> [!question]- 2. If you double the rotor circuit resistance $R_2'$ of a wound-rotor induction motor using external slip-ring resistors, what happens to its breakdown torque $T_{\max}$ and breakdown slip $s_{\max}$?
> > [!success]- Answer
> > Breakdown torque $T_{\max}$ remains **unchanged** because $R_2'$ does not appear in the $T_{\max}$ equation. Breakdown slip $s_{\max}$ **doubles**, shifting the peak of the torque-speed curve to a lower rotor speed and raising starting torque at standstill.

> [!question]- 3. A $460\text{ V}$ squirrel-cage motor started direct-on-line draws $300\text{ A}$ and develops $1.50\,T_{\text{FL}}$. Compare the line starting current and starting torque if you instead start it with (a) a Wye-Delta starter and (b) an $80\%$ tap autotransformer.
> > [!success]- Answer
> > (a) Wye-Delta scales both by $1/3$: $I_{\text{line}} = 100\text{ A}$ and $T_{\text{st}} = 0.50\,T_{\text{FL}}$. (b) An $80\%$ autotransformer scales both by $k^2 = 0.64$: $I_{\text{line}} = 192\text{ A}$ and $T_{\text{st}} = 0.96\,T_{\text{FL}}$.

> [!question]- 4. Why can a VFD not continue raising motor voltage above rated voltage when accelerating a $60\text{ Hz}$ motor to $90\text{ Hz}$?
> > [!success]- Answer
> > Stator winding insulation is rated for $V_{\text{rated}}$, and the VFD's DC bus voltage cannot exceed the rectified supply line ceiling. Holding $V = V_{\text{rated}}$ above $60\text{ Hz}$ weakens air-gap flux ($\Phi \propto V/f$), placing the motor in the constant-power region where available torque falls as $1/f$.

> [!question]- 5. Why does a three-phase alternator exhibit positive voltage regulation at lagging power factor but negative voltage regulation at strongly leading power factor?
> > [!success]- Answer
> > Lagging armature current produces a **demagnetizing** armature-reaction MMF that weakens the air-gap flux under load, so terminal voltage drops below no-load EMF ($E_0 > V_p$, positive VR). Leading current produces a **magnetizing** MMF that boosts air-gap flux under load, so terminal voltage rises above no-load EMF ($E_0 < V_p$, negative VR).

> [!question]- 6. Why must a synchronous motor have damper (amortisseur) bars in its rotor pole faces?
> > [!success]- Answer
> > Damper bars serve two jobs: they act like a squirrel cage to provide induction starting torque up to roughly $95\%$ synchronous speed before DC field excitation pulls the rotor into lockstep, and they induce opposing damping currents to suppress rotor speed oscillations (hunting) during sudden load transients.

> [!question]- 7. A $30\text{ kW}$ TEFC induction motor drives a centrifugal pump that only requires $10\text{ kW}$ continuously. What two electrical penalties result from this $3\times$ oversizing?
> > [!success]- Answer
> > At $33\%$ load, the nearly constant magnetizing current dominates stator current, driving the **power factor** down sharply (increasing utility kVA demand and feeder losses) and lowering **operating efficiency** below its $75\%$ to $95\%$ load peak.

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Induction motor equivalent circuit and power stages
- **Spot it:** Given $V_L, f, P$, slip $s$ (or $N_r$), circuit impedances ($R_1, R_2', X_1, X_2', X_m$), or no-load / blocked-rotor test readings.
- **3-Minute Steps:**
  1. Convert to Y per-phase: $V_1 = V_L / \sqrt{3}$; find $N_s = 120f/P$ and $\omega_s = 2\pi N_s / 60$.
  2. From tests: $R_1 = \frac{1}{2}(V_{\text{dc}}/I_{\text{dc}})$; $R_2' = P_{\text{br}}/(3 I_{\text{br}}^2) - R_1$; scale $X_{\text{br}}$ by $f/f_{\text{br}}$ if tested below rated frequency.
  3. Use $P_{\text{ag}} : P_{\text{RCL}} : P_{\text{conv}} = 1 : s : (1-s)$, $P_{\text{sh}} = P_{\text{conv}} - P_{\text{rot}}$, and $T_d = P_{\text{ag}}/\omega_s$.
- **Traps & conventions:** Never divide $P_{\text{ag}}$ by $\omega_r$ for developed torque (always divide by $\omega_s$). Always divide $V_L$ by $\sqrt{3}$ before computing per-phase impedances.
- **Sanity check:** Full-load efficiency of $10\text{ kW}$ to $100\text{ kW}$ induction motors falls between $85\%$ and $95\%$, with PF between $0.80$ and $0.90$ lagging.

### Pattern 2: Torque-slip ratios, breakdown torque, and voltage dips
- **Spot it:** Given $s_{\text{FL}}$, $s_{\max}$, $T_{\max}/T_{\text{FL}}$, voltage dip percentage, or external rotor resistance for a wound-rotor motor.
- **3-Minute Steps:**
  1. For voltage dips: multiply torque directly by $(V_{\text{new}}/V_{\text{rated}})^2$.
  2. For quick torque ratios (neglecting $R_{\text{th}}$): use $T / T_{\max} = 2 / (s/s_{\max} + s_{\max}/s)$.
  3. For wound-rotor starting at $T_{\max}$: set $R_2' + R_{\text{ext}}' = \sqrt{R_{\text{th}}^2 + (X_{\text{th}} + X_2')^2}$ (or scale $R_{2,\text{new}}' / R_{2,\text{old}}' = s_{\max,\text{new}} / s_{\max,\text{old}}$).
- **Traps & conventions:** Do not scale breakdown torque $T_{\max}$ when changing $R_2'$; only $s_{\max}$ moves.
- **Sanity check:** A $10\%$ voltage drop always cuts torque by $19\%$ ($0.9^2 = 0.81$).

### Pattern 3: Three-phase motor starting current and torque
- **Spot it:** Given $I_{\text{DOL}}/I_{\text{FL}}$, $s_{\text{FL}}$, and a choice among DOL, Wye-Delta, autotransformer tap $k$, or primary resistor $x$.
- **3-Minute Steps:**
  1. Compute $T_{\text{DOL}} / T_{\text{FL}} = (I_{\text{DOL}} / I_{\text{FL}})^2 s_{\text{FL}}$.
  2. Apply reduction factors: Wye-Delta cuts both $I_{\text{line}}$ and $T_{\text{st}}$ to $1/3$; autotransformer cuts both to $k^2$; primary resistor cuts $I_{\text{line}}$ to $x$ and $T_{\text{st}}$ to $x^2$.
  3. To find a minimum tap $k_{\min}$ for a required $T_{\text{req}}$: solve $k_{\min} = \sqrt{T_{\text{req}} / T_{\text{DOL}}}$.
- **Traps & conventions:** Never apply $k^2$ to the **motor** winding current on an autotransformer (motor current is $k I_{\text{DOL}}$; **line** current is $k^2 I_{\text{DOL}}$). Never apply $x^2$ to line current on a primary resistor.
- **Sanity check:** At the same voltage reduction ($k = x < 1$), autotransformer line current is always smaller than primary resistor line current by factor $k$.

### Pattern 4: Alternator regulation, power angle, and parallel droop
- **Spot it:** Given alternator kVA, $V_L$, OCC/SCC test readings, PF, or two parallel generators with no-load frequencies and droop slopes.
- **3-Minute Steps:**
  1. Convert $V_p = V_L/\sqrt{3}$ and $I_a = S / (\sqrt{3} V_L)$; find $Z_s = (E_{\text{oc,L}}/\sqrt{3}) / I_{\text{sc}}$ at the same $I_f$.
  2. Compute $E_0 = \sqrt{(V_p\cos\phi + I_a R_a)^2 + (V_p\sin\phi \pm I_a X_s)^2}$ ($+$ lag, $-$ lead) and $\text{VR} = (E_0 - V_p)/V_p \times 100\%$.
  3. For parallel droop: solve $s_{PA}(f_{\text{nl},A} - f_{\text{sys}}) + s_{PB}(f_{\text{nl},B} - f_{\text{sys}}) = P_L$ for $f_{\text{sys}}$, then substitute back for $P_A$ and $P_B$.
- **Traps & conventions:** Forgetting to divide $E_{\text{oc,L}}$ by $\sqrt{3}$ before dividing by $I_{\text{sc}}$ makes $Z_s$ too high by $\sqrt{3}$.
- **Sanity check:** Power angle $\delta$ at rated load should sit between $10^\circ$ and $35^\circ$, well below $90^\circ$.

### Pattern 5: Synchronous motor PF correction and RMS duty sizing
- **Spot it:** Existing lagging plant ($P_1, \text{PF}_1$) adding a synchronous motor ($P_{\text{sh}}, \eta$) to reach target $\text{PF}_{\text{tot}}$; or periodic load steps $(P_i, t_i)$ asking for motor size.
- **3-Minute Steps:**
  1. For PF correction: convert motor shaft power to electrical input $P_{\text{sm}} = P_{\text{sh}}/\eta$; compute $Q_1 = P_1\tan(\arccos\text{PF}_1)$ and $Q_{\text{tot}} = (P_1 + P_{\text{sm}})\tan(\arccos\text{PF}_{\text{tot}})$.
  2. Required leading reactive power is $Q_{\text{sm}} = Q_{\text{tot}} - Q_1$; rating is $S_{\text{sm}} = \sqrt{P_{\text{sm}}^2 + Q_{\text{sm}}^2}$ and $\text{PF}_{\text{sm}} = P_{\text{sm}}/S_{\text{sm}}$ leading.
  3. For RMS duty sizing: compute $P_{\text{rms}} = \sqrt{\sum P_i^2 t_i / t_{\text{eff}}}$ (discounting rest time by $1/2$ for TEFC or $1/3$ for ODP) and verify $P_{\text{peak}} \le 2.0\,P_{\text{rated}}$.
- **Traps & conventions:** Never add motor shaft kW directly to plant electrical kW without dividing by $\eta_{\text{sm}}$ first.
- **Sanity check:** Adding an over-excited synchronous motor always reduces total lagging $Q$ ($Q_{\text{tot}} < Q_1$), so $Q_{\text{sm}}$ must be negative (leading).

## Appendix A. Formula Sheet

| Topic | Equation | Variables and SI Units |
| :--- | :--- | :--- |
| Synchronous speed & slip | $N_s = \frac{120f}{P}$, $s = \frac{N_s - N_r}{N_s}$, $f_r = s f$ | $N_s, N_r$ ($\text{rpm}$), $f, f_r$ ($\text{Hz}$), $P$ (even poles) |
| Induction motor power ratio | $P_{\text{ag}} : P_{\text{RCL}} : P_{\text{conv}} = 1 : s : (1-s)$, $P_{\text{sh}} = P_{\text{conv}} - P_{\text{rot}}$ | $P$ ($\text{W}$ or $\text{kW}$) |
| Developed & shaft torque | $T_d = \frac{P_{\text{ag}}}{\omega_s} = \frac{3 V_{\text{th}}^2 (R_2'/s)}{\omega_s [(R_{\text{th}} + R_2'/s)^2 + (X_{\text{th}} + X_2')^2]}$, $T_{\text{sh}} = \frac{P_{\text{sh}}}{\omega_r}$ | $T$ ($\text{N}\cdot\text{m}$), $\omega = 2\pi N / 60$ ($\text{rad/s}$) |
| Breakdown slip & torque | $s_{\max} = \frac{R_2'}{\sqrt{R_{\text{th}}^2 + (X_{\text{th}} + X_2')^2}}$, $T_{\max} = \frac{3 V_{\text{th}}^2}{2\omega_s[R_{\text{th}} + \sqrt{R_{\text{th}}^2 + (X_{\text{th}} + X_2')^2}]}$ | $T_{\max}$ independent of $R_2'$ |
| Kloss torque ratio | $\frac{T}{T_{\max}} = \frac{2}{(s/s_{\max}) + (s_{\max}/s)}$ | Valid when $R_{\text{th}} \ll X_{\text{th}} + X_2'$ |
| DOL starting torque ratio | $\frac{T_{\text{DOL}}}{T_{\text{FL}}} = \left(\frac{I_{\text{DOL}}}{I_{\text{FL}}}\right)^2 s_{\text{FL}}$ | Dimensionless ratio |
| Reduced-voltage starters | $Y$-$\Delta$: $\frac{1}{3} I_{\text{DOL}}, \frac{1}{3} T_{\text{DOL}}$; Auto ($k$): $k^2 I_{\text{DOL}}, k^2 T_{\text{DOL}}$; Res ($x$): $x I_{\text{DOL}}, x^2 T_{\text{DOL}}$ | $k, x < 1$ (voltage fraction) |
| Alternator phase EMF | $E_{\text{ph}} = 4.44\, f \Phi T_{\text{ph}} k_p k_d$, $k_p = \cos\frac{\alpha}{2}$, $k_d = \frac{\sin(m\beta/2)}{m\sin(\beta/2)}$ | $E_{\text{ph}}$ ($\text{V}$), $\Phi$ ($\text{Wb}$), $T_{\text{ph}}$ (turns/phase) |
| Harmonic elimination pitch | $k_{pn} = \cos\frac{n\alpha}{2} = 0 \implies \alpha = \frac{180^\circ}{n}$ | $n$ (odd harmonic order) |
| Synchronous impedance | $Z_s = \frac{E_{\text{oc,L}}/\sqrt{3}}{I_{\text{sc}}}$, $X_s = \sqrt{Z_s^2 - R_a^2}$ | Measured at same $I_f$; $\Omega$/phase |
| Alternator regulation | $E_0 = \sqrt{(V_p\cos\phi + I_a R_a)^2 + (V_p\sin\phi \pm I_a X_s)^2}$, $\text{VR} = \frac{E_0 - V_p}{V_p}\times 100\%$ | $+$ lag, $-$ lead |
| Power-angle equations | $P = \frac{3 V_p E_0}{X_s}\sin\delta$, $Q = \frac{3 V_p}{X_s}(E_0\cos\delta - V_p)$ | $P$ ($\text{W}$), $Q$ ($\text{VAR}$), $\delta_{\max} = 90^\circ$ |
| Parallel governor droop | $P = s_P (f_{\text{nl}} - f_{\text{sys}})$, $P_A + P_B = P_{\text{load}}$ | $s_P$ ($\text{MW/Hz}$), $f$ ($\text{Hz}$) |
| Synchronous motor PF correction | $P_{\text{sm}} = \frac{P_{\text{sh}}}{\eta_{\text{sm}}}$, $Q_{\text{sm}} = Q_{\text{tot}} - Q_1$, $S_{\text{sm}} = \sqrt{P_{\text{sm}}^2 + Q_{\text{sm}}^2}$ | $Q_{\text{sm}} < 0$ (leading kVAR) |
| RMS duty-cycle sizing | $P_{\text{rms}} = \sqrt{\frac{\sum P_i^2 t_i}{t_{\text{eff}}}}$, $t_{\text{eff}} = t_{\text{run}} + c\, t_{\text{rest}}$ | $c = 1/2$ (TEFC) or $1/3$ (ODP) |

## Appendix B. Board Traps

1. **Dividing air-gap power by rotor speed $\omega_r$ instead of synchronous speed $\omega_s$:** Developed electromagnetic torque is $T_d = P_{\text{ag}}/\omega_s = P_{\text{conv}}/\omega_r$. Dividing $P_{\text{ag}}$ by $\omega_r$ overstates torque by $1/(1-s)$.
2. **Forgetting the factor of $1/2$ in the DC stator resistance test:** Measuring $V_{\text{dc}}/I_{\text{dc}}$ between two terminals of a Y-connected stator measures $2 R_1$, not $R_1$.
3. **Forgetting to scale low-frequency blocked-rotor reactance back to $60\text{ Hz}$:** IEEE Standard 112 tests Design B/C motors at $15\text{ Hz}$; you must multiply $X_{\text{br}}(15\text{ Hz})$ by $60/15 = 4$ before building the $60\text{ Hz}$ equivalent circuit.
4. **Thinking added rotor resistance increases breakdown torque $T_{\max}$:** Adding external resistance shifts $s_{\max}$ toward standstill and boosts starting torque, while leaving the peak height $T_{\max}$ completely unchanged.
5. **Treating torque as proportional to voltage $V$ instead of $V^2$:** A $10\%$ line voltage dip cuts starting and pull-out torque by $19\%$ ($1 - 0.9^2$), not $10\%$.
6. **Using $x^2$ for line current in a primary resistor starter:** A series resistor cuts motor voltage and line current linearly by $x$, while cutting torque by $x^2$. Only an **autotransformer** cuts both line current and torque by $k^2$.
7. **Applying Wye-Delta starting to a Y-rated motor:** A Wye-Delta starter requires a motor whose windings are rated for full line voltage in **Delta** ($\Delta$) and whose six winding ends are brought out to the terminal box.
8. **Using line-to-line $E_{\text{oc,L}}$ directly in $Z_s = E_{\text{oc}}/I_{\text{sc}}$ for a Y-connected alternator:** Always divide $E_{\text{oc,L}}$ by $\sqrt{3}$ to obtain per-phase voltage before dividing by $I_{\text{sc}}$.
9. **Assuming synchronous speed changes with load on a synchronous motor:** Unlike an induction motor, a synchronous motor has **zero slip** ($N = N_s$ strictly) at every load below pull-out; only its torque angle $\delta$ increases with load.
10. **Confusing under-excitation and over-excitation in synchronous motors vs. generators:** An **over-excited synchronous motor** draws **leading** current (supplies lagging kVAR to the bus), whereas an **over-excited alternator** supplies **lagging** current to the bus.
11. **Forgetting motor efficiency when adding a synchronous motor to a plant power triangle:** Motor ratings (kW or hp) specify **shaft output**. Divide by $\eta_{\text{sm}}$ to get electrical input $P_{\text{sm}}$ before adding it to existing plant $P_1$.
12. **Using total clock time instead of effective cooling time $t_{\text{eff}}$ in RMS sizing:** Ignoring reduced cooling during standstill overestimates heat dissipation and undersizes the motor frame for intermittent duty cycles.

## Appendix C. Source Index and Figure Specifications

### Source Index
- **Primary textbook:** B.L. Theraja & A.K. Theraja, *A Textbook of Electrical Technology, Volume II: AC & DC Machines* (S. Chand, 23rd ed.):
  - Ch. 34 Polyphase Induction Motor (pp. 1243-1312): stator/rotor construction, rotating magnetic field, slip, rotor frequency, power stages, torque-slip equations, breakdown torque invariance, deep-bar and double-cage rotors.
  - Ch. 35 Induction Motor: Testing, Starting, and Speed Control (pp. 1313-1366): no-load and blocked-rotor tests, DOL, primary resistor, autotransformer, Wye-Delta, wound-rotor starting, and VFD constant-$V/f$ speed control.
  - Ch. 37 Alternators (pp. 1401-1488): cylindrical vs. salient-pole rotors, pitch and distribution factors, harmonic elimination, armature reaction, OCC/SCC tests, synchronous impedance, voltage regulation, power-angle transfer, and parallel operation.
  - Ch. 38 Synchronous Motors (pp. 1489-1534): damper-winding starting, motor phasor equation, V-curves, over-excitation, synchronous condensers, and plant power factor correction.
- **Secondary textbook:** Stephen J. Chapman, *Electric Machinery Fundamentals* (5th ed., McGraw-Hill): Ch. 4 Synchronous Generators (OCC/SCC tests, power-angle stability, governor droop parallel sharing), Ch. 5 Synchronous Motors, Ch. 6 Induction Motors (IEEE 112 $15\text{ Hz}$ blocked-rotor test, NEMA Design A–D classes, NEMA locked-rotor code letters).
- **Coherent prerequisite and sibling packs:** [[DC & AC machinery]], [[Single-Phase and Three-Phase Transformers - Equivalent Circuits, Regulation, and Efficiency]], [[Single-Phase and Balanced Three-Phase AC Circuits, Phasors, and Power Factor]], and [[Actuators, power electronics & drives]].

### Figure Specifications
- `acmach-01-induction-equiv-and-tests.webp` (Section 1): Two-panel diagram showing the IEEE per-phase induction motor equivalent circuit alongside the $s = 3.5\%$ power-stage bar chart for Worked Example 1.
- `acmach-02-torque-speed-nema-classes.webp` (Section 2): Two-panel plot showing computed torque-speed curves for rated voltage, $10\%$ voltage dip, and added external rotor resistance (Worked Example 2) alongside normalized NEMA Design Classes A through D with a centrifugal pump load curve.
- `acmach-03-motor-starting-comparison.webp` (Section 3): Two-panel chart comparing starting line current and starting torque (% of DOL) across DOL, $70\%$ primary resistor, $70\%$ autotransformer, and Wye-Delta starters (Worked Example 3) alongside VFD constant-$V/f$ and field-weakening envelopes.
- `acmach-04-alternator-occscc-and-power-angle.webp` (Section 4): Two-panel plot showing alternator OCC and SCC curves with $Z_s$ extraction at $I_f = 40\text{ A}$ (Worked Example 4a) alongside the cylindrical-rotor power-angle stability curve $P(\delta)$ (Worked Example 4b).
- `acmach-05-sync-motor-vcurves-and-pfc.webp` (Section 5): Two-panel plot showing synchronous motor V-curves across no-load, half-load, and full-load conditions alongside the industrial plant complex-power correction triangle for Worked Example 5.
- `acmach-06-load-matching-and-rms-duty.webp` (Section 6): Two-panel plot showing constant-torque, quadratic, and constant-power mechanical load profiles alongside the $90\text{ s}$ intermittent duty cycle and TEFC $P_{\text{rms}}$ sizing bar for Worked Example 6a.

[^vr-method]: The synchronous-impedance (EMF) method yields a conservative (higher) voltage regulation than actual machine behavior because it applies a single constant synchronous reactance across the operating point. More detailed design calculations use the magnetomotive-force (MMF) or Potier-triangle methods *(Theraja Ch. 37, pp. 1430-1436)*.
[^altitude-std]: IEC 60034-1 and NEMA MG 1 specify rated output up to $1000\text{ m}$ elevation and $40^\circ\text{C}$ ambient temperature. Above $1000\text{ m}$, typical manufacturer derating is $0.8\%$ to $1.0\%$ per $100\text{ m}$ up to $4000\text{ m}$; board problems commonly use the clean $1\%$ per $100\text{ m}$ rule.
