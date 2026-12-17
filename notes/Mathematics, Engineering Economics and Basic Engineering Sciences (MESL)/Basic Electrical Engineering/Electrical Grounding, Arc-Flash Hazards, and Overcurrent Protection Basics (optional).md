---
type: reading-pack
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Basic Electrical Engineering
topic: "Electrical fundamentals & circuits"
subtopic:
  - "Capacitance, inductance & AC basics"
  - "Electrical Distribution & Safety"
concepts:
  - electric shock current thresholds, ventricular fibrillation and GFCI/RCD differential sensing
  - system grounding vs. equipment grounding, main bonding jumper and IEC TN/TT/IT earthing
  - Dwight ground-rod resistance equation, parallel rod spacing and PEC 25-ohm rule
  - Ground Potential Rise (GPR), Dalziel body current and IEEE Std 80 step and touch voltages
  - electric arc-flash physics, incident energy, NFPA 70E approach boundaries and PPE categories
  - Ralph Lee open-air incident energy equation and IEEE Std 1584 empirical arc-flash factors
  - symmetrical three-phase bolted short-circuit current, transformer percent impedance and breaker AIC
  - current-limiting fuses, thermal-magnetic MCB curves (B/C/D) and electronic LSIG MCCBs
  - adiabatic conductor short-circuit withstand (I^2t <= k^2 S^2) and IEC 60364-4-43 k-factors
  - Time-Current Characteristic (TCC) curves, selective coordination and arc-flash mitigation
sources:
  - "Philippine Electrical Code (PEC 2017, Part 1) / NFPA 70 (NEC), Art. 2.40 (Overcurrent Protection) and Art. 2.50 (Grounding and Bonding)"
  - "IEEE Std 80 (Guide for Safety in AC Substation Grounding) and IEEE Std 142 (Green Book: Grounding of Industrial and Commercial Power Systems)"
  - "NFPA 70E (Standard for Electrical Safety in the Workplace) and IEEE Std 1584-2018 (Guide for Performing Arc-Flash Hazard Calculations)"
  - "IEC 60364-1, IEC 60364-4-43, IEC 60479-1, IEC 60898-1, IEC 60947-2, and IEEE Std 242 (Buff Book: Protection and Coordination)"
  - "Prerequisite pack: [[Single-Phase and Balanced Three-Phase AC Circuits, Phasors, and Power Factor]]"
status: unread
board-subject: MESL
tags:
  - basic-electrical-engineering
  - electrical-safety
  - optional
  - reading-pack
semester: 2nd Year - 2nd Semester
needs:
  - "[[Single-Phase and Balanced Three-Phase AC Circuits, Phasors, and Power Factor]]"
---
# Electrical Grounding, Arc-Flash Hazards, and Overcurrent Protection Basics (optional)

> [!abstract] Overview
> - **Section 1** explains electric shock physiology, GFCI/RCD zero-sequence differential sensing, the physical distinction between system grounding and equipment bonding, and IEC 60364-1 earthing topologies (Worked Example 1).
> - **Section 2** models soil-electrode resistance with Dwight's equation, applies the PEC 25-ohm single-electrode rule, and computes Ground Potential Rise (GPR) alongside IEEE Std 80 tolerable touch and step voltages (Worked Examples 2 and 3).
> - **Section 3** examines arc-flash physics, incident energy, NFPA 70E approach boundaries and PPE Categories 1 to 4, Ralph Lee open-air estimates, and IEEE Std 1584 mitigation strategies (Worked Example 4).
> - **Section 4** extends three-phase AC circuit analysis to transformer bolted short-circuit current, breaker interrupting capacity (AIC), fuse current limiting, IEC 60898-1 B/C/D trip curves, and adiabatic cable thermal withstand (Worked Example 5).
> - **Section 5** develops log-log Time-Current Characteristic (TCC) curves, selective coordination rules, and the safety trade-off between coordination and fast arc-flash clearing (Worked Example 6).
> - **Section 6** provides seven folded self-checks, followed by the **Board-Exam Solving Guide (Under 3 Minutes)** and Appendices A through C.

**Sources.** Authoritative electrical safety and power-system protection standards: Philippine Electrical Code (PEC 2017, Part 1, aligned with NFPA 70 / NEC Articles 240 and 250), IEEE Std 80 (AC Substation Grounding), IEEE Std 142 (Green Book), NFPA 70E (Electrical Safety in the Workplace), IEEE Std 1584 (Arc-Flash Hazard Calculations), IEEE Std 242 (Buff Book), and IEC 60364 / IEC 60479-1 / IEC 60898-1 / IEC 60947-2. Every block cites its governing standard directly.

**How to read this pack.** Sections 1 and 2 treat shock protection and grounding paths, answering why a metallic equipment grounding conductor clears a fault while an isolated earth rod does not. Section 3 covers thermal and blast hazards from electrical arcs. Sections 4 and 5 connect three-phase impedance directly to fault current sizing, protective device selection, and time-current coordination. Work through the six examples in sequence because Worked Example 6 combines the fault-current and adiabatic cable calculations from Section 4 with TCC coordination.

**Assumed background.** RMS voltage and current, complex impedance, and balanced three-phase Wye ($Y$) and Delta ($\Delta$) line-to-phase relations ($V_L = \sqrt{3}\,V_{\text{ph}}$ and $S = \sqrt{3}\,V_L I_L$) from [[Single-Phase and Balanced Three-Phase AC Circuits, Phasors, and Power Factor]].

---

## 1. Electric shock physiology, grounding vs. bonding, and IEC earthing systems

Inside a pump room or factory floor, an induction motor sits bolted to a steel skid and connected by a three-phase feeder cable. Over years of vibration and heat, winding insulation can abrade against the stator iron and short a live $230\text{ V}$ phase conductor straight to the cast-iron frame. Without a low-resistance metallic return path back to the supply transformer's neutral point, the motor frame rises to line voltage and waits silently until an operator touches the casing while standing on damp concrete. *(PEC 2017 Art. 2.50; IEEE Std 142 Ch. 1)*

> [!tip] Quick fact
> - **Class A GFCI trip threshold:** $4\text{ to }6\text{ mA}$ residual current (typically trips in under $25\text{ ms}$ at high fault currents), sized below the $10\text{ to }20\text{ mA}$ human "let-go" threshold.
> - **Earth is NOT an effective ground-fault path:** Under PEC Sec. 2.50.3.5 (NEC 250.4(A)(5)), soil resistance is far too high to drive enough current to trip a branch circuit breaker. Fault clearing depends on the metallic **Equipment Grounding Conductor (EGC)** bonded to the grounded neutral at the service main disconnect.
> - **One neutral-to-ground bond only:** Neutral and EGC are bonded strictly at the main service disconnecting means (or separately derived transformer). Bonding them again at a downstream subpanel splits normal load current onto metal conduits and enclosures as objectionable current.

### Electric shock thresholds and GFCI differential sensing

Human injury from electric shock is governed primarily by **current magnitude through the chest**, **current path**, and **exposure duration**, rather than voltage alone. Skin resistance varies from roughly $100{,}000\ \Omega$ when dry to under $1{,}000\ \Omega$ when wet or punctured, so even a standard $230\text{ V}$ Philippine branch circuit easily drives lethal current through a wet hand-to-foot path. *(IEC 60479-1)*

| 60 Hz AC Body Current | Physiological Effect | Safety Implication |
|---|---|---|
| $1\text{ mA}$ | Threshold of perception | Barely felt tingling |
| $4\text{ to }6\text{ mA}$ | Class A GFCI / personnel RCD trip band | Circuit opens before muscular paralysis |
| $10\text{ to }20\text{ mA}$ | "Let-go" threshold (tetanization) | Flexor muscles lock onto energized conductor |
| $50\text{ to }100\text{ mA}$ | Ventricular fibrillation (for $t \ge 1\text{ s}$) | Heart quivers without pumping blood; fatal within minutes |
| $> 1{,}000\text{ mA}$ ($1\text{ A}$) | Sustained myocardial contraction and internal burns | Severe tissue necrosis and cardiac arrest |

> [!info] Ground-Fault Circuit Interrupter (GFCI) / Residual Current Device (RCD)
> A **GFCI** (North American / PEC term) or **RCD** (IEC term) is a fast-acting protective device that disconnects a circuit when the current returning on the neutral conductor differs from the outgoing line current by a small preset threshold.
>
> Both the line and neutral conductors pass through a single toroidal zero-sequence current transformer (CT). Under normal load, $\mathbf{I}_L + \mathbf{I}_N = 0$, so their magnetic fluxes cancel inside the core. If even $5\text{ mA}$ leaks to earth through a person or wet casing, the net flux induces a voltage in the sensing winding that trips the breaker solenoid.
>
> Formula: $I_\Delta = |\mathbf{I}_L - \mathbf{I}_N| \ge I_{\Delta n}$
>
> Units: $\text{mA}$ ($I_{\Delta n} = 5\text{ mA}$ for Class A personnel GFCI; $30\text{ mA}$ for IEC residential RCDs)
>
> *(PEC 2017 Art. 2.10; IEC 61008)*

### Grounding vs. bonding and IEC earthing topologies

Engineers separate **grounding (earthing)** from **bonding** because they solve two different physical problems:
- **System grounding** connects one current-carrying conductor (usually the transformer $Y$-neutral) to earth via a grounding electrode. Its job is to stabilize phase-to-earth voltages during lightning surges, line switching, or accidental contact with higher-voltage primary lines.
- **Equipment bonding** joins all non-current-carrying metal enclosures, conduits, motor frames, and structural steel together and ties them via the **Equipment Grounding Conductor (EGC)** back to the grounded service neutral at the main bonding jumper. Its job is to establish a low-impedance metallic loop so that a phase-to-frame fault draws hundreds of amperes and trips the overcurrent breaker instantaneously.

![[grounding-01-fault-path-and-earthing-systems.webp|480]]
*Figure 1.1: (a) Comparison of an ineffective earth-only fault path ($30\ \Omega$, $7.67\text{ A}$, breaker stays closed) against a bonded metallic EGC return ($0.45\ \Omega$, $511\text{ A}$, instantaneous trip) for Worked Example 1. (b) Zero-sequence differential CT sensing inside a Class A GFCI / RCD.*

International standards (IEC 60364-1) classify low-voltage earthing arrangements with a two-letter code. The **first letter** gives the source-to-earth connection (**T** = direct connection to earth, *terre*; **I** = isolated or high-impedance grounded). The **second letter** gives the exposed-metal-frame connection (**T** = local earth electrode independent of source earth; **N** = bonded directly to the source's grounded neutral). *(IEC 60364-1)*

| System Code | Source Earthing | Frame Connection | Key Operating Characteristic |
|---|---|---|---|
| **TN-S** | Solidly earthed neutral | Separate PE (EGC) wire back to source | Cleanest industrial standard; high fault current trips MCBs fast; no neutral load current on frames |
| **TN-C** | Solidly earthed neutral | Combined PEN conductor | Lower copper cost, but a broken PEN energizes all downstream metal frames |
| **TN-C-S** | Solidly earthed neutral | Combined PEN in supply, split into N + PE at service | Standard PEC / NEC building service (main bonding jumper at service panel only) |
| **TT** | Solidly earthed neutral | Local earth rod at building (no metallic return to source) | Earth-loop resistance limits fault current; **requires RCDs** on all circuits for shock protection |
| **IT** | Ungrounded or high-resistance grounded | Local earth rod | First ground fault draws minimal capacitive/resistor current, allowing continuous process operation until cleared (hospitals, chemical plants) |

In industrial medium- and low-voltage distribution, engineers also choose how the transformer neutral connects to earth *(IEEE Std 142 Ch. 1)*:
- **Solidly grounded:** Neutral tied directly to earth with zero intentional impedance. Gives maximum ground-fault current for fast breaker tripping and strictly limits transient overvoltages.
- **High-Resistance Grounded (HRG):** A neutral grounding resistor limits single line-to-ground fault current to $5\text{ to }10\text{ A}$ (chosen slightly above the system charging current $I_C$ to prevent arcing restrikes). Used in continuous-process plants where an immediate shutdown on the first ground fault would ruin batches or halt critical pumps.
- **Low-Resistance Grounded (LRG):** Limits ground-fault current typically to $100\text{ to }400\text{ A}$ on medium-voltage ($4.16\text{ kV}$ to $13.8\text{ kV}$) switchgear to reduce iron-core burning inside large motors while keeping enough current for protective relays to operate.

> [!example] Worked Example 1. Earth-Only Ground Rod vs. Bonded EGC Fault Clearing (Board-Format Example)
> *(PEC 2017 Sec. 2.50.3.5 / NEC 250.4(A)(5))*
>
> A $230\text{ V}$ single-phase pump motor protected by a $20\text{ A}$ Type C miniature circuit breaker (instantaneous magnetic trip band $5\text{ to }10\,I_n = 100\text{ to }200\text{ A}$) develops a dead short from the live phase conductor to its metal frame. The utility transformer neutral is grounded through a $5.0\ \Omega$ rod. Compare:
> (a) **Earth-only grounding:** The motor frame is tied only to a local $25.0\ \Omega$ ground rod with no metallic EGC back to the service panel. Find the fault current and the frame voltage relative to remote earth.
> (b) **Bonded EGC (TN-C-S / TN-S):** A copper EGC bonds the frame back to the service neutral with a total phase-plus-EGC loop resistance of $0.45\ \Omega$. Find the fault current and verify whether the breaker trips instantaneously.
>
> **Basis:** Purely resistive fault loops; line-to-neutral supply $V_{LN} = 230\text{ V}$ RMS.
>
> **Step 1. Earth-only fault current and frame touch voltage**
> $$R_{\text{earth-loop}} = R_{\text{rod,eq}} + R_{\text{rod,src}} = 25.0\ \Omega + 5.0\ \Omega = 30.0\ \Omega$$
> $$I_{f,\text{earth}} = \frac{V_{LN}}{R_{\text{earth-loop}}} = \frac{230\text{ V}}{30.0\ \Omega} = 7.67\text{ A}$$
> Because $7.67\text{ A} < 20\text{ A}$, the $20\text{ A}$ breaker **never trips**. The voltage divider places most of the supply voltage directly on the motor frame:
> $$V_{\text{frame}} = I_{f,\text{earth}} R_{\text{rod,eq}} = (7.67\text{ A})(25.0\ \Omega) = 191.7\text{ V}$$
>
> **Step 2. Bonded EGC fault current and trip check**
> $$I_{f,\text{EGC}} = \frac{V_{LN}}{R_{\text{EGC-loop}}} = \frac{230\text{ V}}{0.45\ \Omega} = 511.1\text{ A}$$
> Ratio to breaker rating:
> $$\frac{I_{f,\text{EGC}}}{I_n} = \frac{511.1\text{ A}}{20\text{ A}} = 25.6\,I_n$$
> Because $25.6\,I_n$ far exceeds the $10\,I_n$ ($200\text{ A}$) upper magnetic threshold, the breaker trips instantaneously (in under $0.02\text{ s}$).
>
> > [!success] Answer
> > **(a)** $I_f = 7.67\text{ A}$; breaker **does not trip**, and the motor frame sits live at **$191.7\text{ V}$**.
> > **(b)** $I_f = 511.1\text{ A}$ ($25.6\,I_n$); the $20\text{ A}$ breaker **trips instantaneously** and clears the hazard.

---

## 2. Grounding electrodes, Dwight's formula, and IEEE 80 step and touch potentials

When a medium-voltage substation or lightning arrester discharges thousands of amperes into a driven copper-clad steel rod or buried copper ground grid, the current does not vanish instantly. It radiates outward through concentric shells of soil whose resistance is set by local soil moisture, salt content, and mineral type. Right at the rod, the earth potential spikes to thousands of volts relative to distant soil, then falls off steeply with distance like a voltage funnel. An operator walking nearby bridges two points on that funnel with their feet (step voltage) or bridges the energized steel structure and the ground beneath their boots (touch voltage). *(IEEE Std 80-2013, Sec. 8, pp. 24-30; IEEE Std 142, Ch. 4)*

> [!tip] Quick fact
> - **PEC / NEC $25\ \Omega$ single-electrode rule:** Under PEC Art. 2.50 (NEC 250.53(A)(2)), if a single made electrode (rod, pipe, or plate) has a resistance to earth exceeding $25\ \Omega$, it must be supplemented by at least one additional electrode spaced at least $1.8\text{ m}$ ($6\text{ ft}$) apart. Industrial substations typically target $1\text{ to }5\ \Omega$.
> - **Length beats diameter:** In Dwight's equation, rod radius $a$ sits inside a natural logarithm, whereas rod length $L$ divides the entire expression. Doubling rod diameter drops resistance by only about $10\%$, while doubling rod length cuts resistance nearly in half.
> - **Why substations use crushed gravel:** A $100\text{ to }150\text{ mm}$ layer of clean crushed stone ($\rho_s \approx 2{,}500\text{ to }5{,}000\ \Omega\cdot\text{m}$) adds high contact resistance directly under an operator's boots. That extra series resistance multiplies tolerable step and touch voltages by $3\times$ to $8\times$.

### Grounding rod resistance (Dwight's equation)

For a single vertical cylindrical ground rod of buried length $L$ and radius $a = d/2$ driven into uniform soil of resistivity $\rho$ ($\Omega\cdot\text{m}$), H. B. Dwight's classic electrostatic derivation yields *(IEEE Std 142 Table 4-1)*:
$$R_g = \frac{\rho}{2\pi L}\left[\ln\left(\frac{4L}{a}\right) - 1\right]$$
Soil resistivity $\rho$ spans three orders of magnitude in practice: wet organic clay runs $10\text{ to }50\ \Omega\cdot\text{m}$, moist loam $50\text{ to }150\ \Omega\cdot\text{m}$, dry sand $500\text{ to }2{,}000\ \Omega\cdot\text{m}$, and rocky terrain above $3{,}000\ \Omega\cdot\text{m}$.

When $n$ identical rods are bonded in parallel, their electric fields overlap in the soil, so the net resistance is higher than the ideal $R_g / n$. Engineers include a **spacing efficiency factor** $F$ ($0 < F \le 1$, rising toward $1$ when spacing exceeds $2L$):
$$R_n = \frac{R_g}{n\,F}$$
For large substation ground grids occupying total area $A$ ($\text{m}^2$) with total buried conductor length $L_T$ ($\text{m}$) at burial depth $h$ ($\text{m}$), IEEE Std 80 uses the Sverak equation:
$$R_g = \rho\left[\frac{1}{L_T} + \frac{1}{\sqrt{20A}}\left(1 + \frac{1}{1 + h\sqrt{20/A}}\right)\right]$$

![[grounding-02-rod-resistance-and-step-touch.webp|480]]
*Figure 2.1: (a) Earth-surface potential funnel around a faulted ground electrode showing Ground Potential Rise (GPR), touch voltage $E_{\text{touch}}$, and 1 m step voltage $E_{\text{step}}$. (b) Dwight single-rod resistance versus length $L$ for 16 mm and 32 mm rods in $120\ \Omega\cdot\text{m}$ soil (Worked Example 2).*

### Ground Potential Rise, Dalziel limits, and IEEE Std 80 step and touch voltages

> [!info] Ground Potential Rise (GPR), Step Voltage, and Touch Voltage
> **Ground Potential Rise (GPR)** is the maximum electrical potential that a grounding electrode or substation grid reaches relative to remote earth during a ground fault: $\text{GPR} = I_G R_g$, where $I_G$ is the portion of fault current flowing into the earth.
>
> **Touch voltage ($E_{\text{touch}}$)** is the potential difference between a grounded metallic structure touched by a person's hand and the earth surface beneath their feet (roughly $1\text{ m}$ away). **Step voltage ($E_{\text{step}}$)** is the potential difference bridged between a person's two feet spaced $1\text{ m}$ apart on the ground surface during a fault.
>
> *(IEEE Std 80 Sec. 3 & 8)*

Charles Dalziel established the empirical AC body current limit that $99.5\%$ of people can survive without ventricular fibrillation for a fault duration $t_s$ ($0.03\text{ s} \le t_s \le 3.0\text{ s}$) *(IEEE Std 80 Sec. 6)*:
$$I_{B,50} = \frac{0.116}{\sqrt{t_s}} \quad (50\text{ kg body}), \qquad I_{B,70} = \frac{0.157}{\sqrt{t_s}} \quad (70\text{ kg body})$$
IEEE Std 80 models the human body as $R_B = 1{,}000\ \Omega$ and each foot as a circular conducting plate on surface rock of resistivity $\rho_s$ ($\Omega\cdot\text{m}$), giving a single-foot contact resistance $R_f = 3\,C_s \rho_s$, where $C_s \le 1$ is the surface-layer derating factor ($C_s = 1$ for uniform bare soil with no rock layer).
- In a **touch** path, current enters the hand and splits through both feet in **parallel** ($R_f / 2 = 1.5\,C_s \rho_s$).
- In a **step** path, current enters one foot and leaves the other foot in **series** ($2 R_f = 6.0\,C_s \rho_s$).

Multiplying total circuit resistance by the Dalziel current gives the IEEE Std 80 tolerable touch and step voltage limits:
$$E_{\text{touch},50} = (1000 + 1.5\,C_s \rho_s)\frac{0.116}{\sqrt{t_s}}, \qquad E_{\text{touch},70} = (1000 + 1.5\,C_s \rho_s)\frac{0.157}{\sqrt{t_s}}$$
$$E_{\text{step},50} = (1000 + 6.0\,C_s \rho_s)\frac{0.116}{\sqrt{t_s}}, \qquad E_{\text{step},70} = (1000 + 6.0\,C_s \rho_s)\frac{0.157}{\sqrt{t_s}}$$
Because $6.0\,C_s \rho_s$ is four times larger than $1.5\,C_s \rho_s$, a person can tolerate a much higher step voltage than touch voltage on high-resistivity crushed stone.

> [!example] Worked Example 2. Single Rod vs. Parallel Rods via Dwight's Formula (Board-Format Example)
> *(IEEE Std 142; PEC 2017 Art. 2.50)*
>
> A copper-clad steel ground rod of length $L = 2.4\text{ m}$ and diameter $d = 16\text{ mm}$ is driven vertically into uniform soil of resistivity $\rho = 120\ \Omega\cdot\text{m}$.
> (a) Compute the single-rod resistance $R_g$ and check compliance with the PEC $25\ \Omega$ single-electrode rule.
> (b) Compare the percentage reduction achieved by doubling the diameter ($32\text{ mm}$) versus doubling the length ($4.8\text{ m}$).
> (c) If three $2.4\text{ m}$ rods are driven in parallel with a spacing efficiency factor $F = 0.78$, find the combined resistance $R_3$.
>
> **Basis:** Uniform soil resistivity $\rho = 120\ \Omega\cdot\text{m}$; rod radius $a = d/2 = 0.008\text{ m}$.
>
> **Step 1. Single-rod resistance (Dwight's equation)**
> $$\ln\left(\frac{4L}{a}\right) = \ln\left(\frac{4(2.4\text{ m})}{0.008\text{ m}}\right) = \ln(1200) = 7.0901$$
> $$R_g = \frac{120\ \Omega\cdot\text{m}}{2\pi(2.4\text{ m})}(7.0901 - 1) = (7.9577\ \Omega)(6.0901) = 48.46\ \Omega$$
> Since $48.46\ \Omega > 25\ \Omega$, a single rod does **not** meet the PEC $25\ \Omega$ threshold and requires supplementary electrodes.
>
> **Step 2. Sensitivity to diameter vs. length**
> Doubling diameter ($a_2 = 0.016\text{ m}$, $L = 2.4\text{ m}$):
> $$R_{2d} = \frac{120\ \Omega\cdot\text{m}}{2\pi(2.4\text{ m})}\left[\ln\left(\frac{4(2.4)}{0.016}\right) - 1\right] = (7.9577\ \Omega)(5.3969) = 42.95\ \Omega \quad (11.4\%\text{ drop})$$
> Doubling length ($L_2 = 4.8\text{ m}$, $a = 0.008\text{ m}$):
> $$R_{2L} = \frac{120\ \Omega\cdot\text{m}}{2\pi(4.8\text{ m})}\left[\ln\left(\frac{4(4.8)}{0.008}\right) - 1\right] = (3.9789\ \Omega)(6.7832) = 26.99\ \Omega \quad (44.3\%\text{ drop})$$
>
> **Step 3. Three rods in parallel**
> $$R_3 = \frac{R_g}{n\,F} = \frac{48.46\ \Omega}{(3)(0.78)} = 20.71\ \Omega$$
>
> > [!success] Answer
> > **(a)** $R_g = 48.46\ \Omega$ (exceeds $25\ \Omega$; supplementary rods required).
> > **(b)** Doubling diameter cuts resistance by only **$11.4\%$** ($42.95\ \Omega$), while doubling length cuts it by **$44.3\%$** ($26.99\ \Omega$).
> > **(c)** Three parallel rods yield **$R_3 = 20.71\ \Omega$** and meet the $25\ \Omega$ rule.

> [!example] Worked Example 3. IEEE Std 80 Tolerable Touch and Step Voltages (Board-Format Example)
> *(IEEE Std 80-2013, Sec. 8, pp. 24-30)*
>
> A plant substation clears ground faults in $t_s = 0.50\text{ s}$. Calculate the tolerable touch and step voltages for a $70\text{ kg}$ operator standing on:
> (a) Bare native soil with $\rho_s = 100\ \Omega\cdot\text{m}$ ($C_s = 1.0$).
> (b) A $150\text{ mm}$ crushed-rock surface layer with $\rho_s = 3{,}000\ \Omega\cdot\text{m}$ and derating factor $C_s = 0.74$.
>
> **Basis:** IEEE Std 80 body resistance $R_B = 1{,}000\ \Omega$ and $70\text{ kg}$ Dalziel constant $0.157\text{ A}\cdot\text{s}^{1/2}$.
>
> **Step 1. Tolerable body current ($70\text{ kg}$)**
> $$I_{B,70} = \frac{0.157}{\sqrt{t_s}} = \frac{0.157}{\sqrt{0.50\text{ s}}} = 0.2220\text{ A} = 222.0\text{ mA}$$
>
> **Step 2. Bare native soil ($\rho_s = 100\ \Omega\cdot\text{m}$, $C_s = 1.0$)**
> $$E_{\text{touch},70} = [1000 + 1.5(1.0)(100)]\,(0.2220\text{ A}) = (1150\ \Omega)(0.2220\text{ A}) = 255.3\text{ V}$$
> $$E_{\text{step},70} = [1000 + 6.0(1.0)(100)]\,(0.2220\text{ A}) = (1600\ \Omega)(0.2220\text{ A}) = 355.3\text{ V}$$
>
> **Step 3. Crushed-rock surface layer ($\rho_s = 3{,}000\ \Omega\cdot\text{m}$, $C_s = 0.74$)**
> $$E_{\text{touch},70} = [1000 + 1.5(0.74)(3000)]\,(0.2220\text{ A}) = (4330\ \Omega)(0.2220\text{ A}) = 961.4\text{ V}$$
> $$E_{\text{step},70} = [1000 + 6.0(0.74)(3000)]\,(0.2220\text{ A}) = (14{,}320\ \Omega)(0.2220\text{ A}) = 3{,}179.5\text{ V}$$
>
> > [!success] Answer
> > **(a) Bare soil:** $E_{\text{touch},70} = 255.3\text{ V}$, $E_{\text{step},70} = 355.3\text{ V}$.
> > **(b) Crushed rock:** $E_{\text{touch},70} = 961.4\text{ V}$ ($3.8\times$ higher), $E_{\text{step},70} = 3{,}180\text{ V}$ ($8.9\times$ higher).

---

## 3. Arc-flash physics, incident energy, boundaries, and NFPA 70E protection

When a mechanic drops a wrench across two energized $480\text{ V}$ copper busbars inside a motor control center (MCC), the metal vaporizes in milliseconds and ionizes the surrounding air into a conducting plasma column. Core arc temperatures reach $19{,}000\text{ to }20{,}000\ ^\circ\text{C}$, roughly four times the surface temperature of the sun. Solid copper expands by a factor of about $67{,}000$ when it flashes to vapor, launching a supersonic pressure wave (**arc blast**), molten copper droplets, and an intense flash of radiant thermal energy (**arc flash**) straight out of the open cubicle door. Even without touching a live conductor, a worker standing half a meter away can suffer fatal third-degree burns in a fraction of a second. *(NFPA 70E; IEEE Std 1584-2018)*

> [!tip] Quick fact
> - **Second-degree burn threshold:** $E_B = 1.2\text{ cal/cm}^2$ ($5.02\text{ J/cm}^2$) on bare skin, which defines the **Arc-Flash Boundary (AFB)** under NFPA 70E.
> - **Inverse-square distance law:** Incident energy drops rapidly with distance ($E \propto 1/D^2$ in open air), and scales linearly with clearing time ($E \propto t$). Cutting breaker trip time by $7\times$ cuts incident energy by $7\times$.
> - **No meltable synthetic undergarments:** Never wear polyester, nylon, or spandex under arc-rated PPE; radiant heat transfers through outer layers and melts synthetic fibers onto the skin. Use $100\%$ untreated cotton, wool, or arc-rated base layers.

### Incident energy, Ralph Lee equations, and IEEE 1584 factors

> [!info] Incident Energy and Arc-Flash Boundary (AFB)
> **Incident energy ($E$)** is the thermal energy impressed on a surface at a specified working distance from an electrical arc, measured in $\text{cal/cm}^2$ or $\text{J/cm}^2$ ($1\text{ cal/cm}^2 = 4.184\text{ J/cm}^2$).
>
> The **Arc-Flash Boundary (AFB)** is the distance from a prospective arc source at which incident energy drops to $1.2\text{ cal/cm}^2$ (the onset of a second-degree burn on unprotected skin). Any person crossing the AFB must wear arc-rated PPE.
>
> *(NFPA 70E Art. 100 & 130.5)*

Ralph Lee derived a closed-form theoretical upper bound for open-air three-phase arcs by assuming maximum power transfer into the arc (when arc resistance equals system reactance, $P_{\text{arc,max}} = \frac{\sqrt{3}}{2}\,V_{LL} I_{bf} \approx 0.866\,V_{LL} I_{bf}$ in $\text{MVA}$). Written in practical engineering units *(NFPA 70E Annex D)*:
$$E = 5.12 \times 10^5 \, V \, I_{bf} \frac{t}{D^2} \quad (\text{cal/cm}^2), \qquad E = 2.142 \times 10^6 \, V \, I_{bf} \frac{t}{D^2} \quad (\text{J/cm}^2)$$
where $V$ is line-to-line voltage in $\text{kV}$, $I_{bf}$ is bolted three-phase symmetrical fault current in $\text{kA}$, $t$ is arc duration in $\text{s}$, and $D$ is working distance in $\text{mm}$ (typically $455\text{ mm}$ or $18\text{ in}$ for low-voltage panelboards and MCCs, $610\text{ mm}$ for low-voltage switchgear, and $910\text{ mm}$ for medium-voltage switchgear). Solving for $D$ at $E = 1.2\text{ cal/cm}^2$ gives the Ralph Lee Arc-Flash Boundary:
$$D_B = \sqrt{\frac{5.12 \times 10^5 \, V \, I_{bf} \, t}{1.2}} \quad (\text{mm})$$

For detailed plant studies between $208\text{ V}$ and $15\text{ kV}$, **IEEE Std 1584-2018** replaces the open-air Lee estimate with empirical regression equations calibrated from thousands of laboratory arc tests across five electrode configurations:
- **VCB** (Vertical Conductors inside a Metal Box) and **VCBB** (Vertical Conductors Terminated in an Insulating Barrier)
- **HCB** (Horizontal Conductors inside a Metal Box, which shoots plasma directly toward the worker and yields the highest incident energy)
- **VOA** and **HOA** (Vertical and Horizontal Conductors in Open Air)

A critical physical insight from IEEE 1584 is that **arcing fault current ($I_{\text{arc}}$) is always lower than bolted fault current ($I_{bf}$)** because the arc itself adds impedance to the fault loop. That lower current can land in a slower region of an upstream breaker's time-current curve (missing the instantaneous magnetic trip) and extend $t$ from $0.05\text{ s}$ to $0.5\text{ s}$ or more. Consequently, a *lower* arcing current can produce a *higher* total incident energy than the bolted fault case, so IEEE 1584 requires evaluating both $I_{\text{arc}}$ and a reduced minimum arcing current $I_{\text{arc,min}}$.

![[grounding-03-arc-flash-energy-and-boundaries.webp|480]]
*Figure 3.1: (a) Ralph Lee open-air incident energy versus working distance $D$ for a $480\text{ V}$, $25\text{ kA}$ fault at three clearing times, overlaid with NFPA 70E PPE Categories 1 to 3 (Worked Example 4). (b) Concentric NFPA 70E shock and arc-flash approach boundaries around an energized bus.*

### NFPA 70E boundaries, PPE categories, and hierarchy of controls

NFPA 70E defines three concentric work boundaries around exposed energized parts:
1. **Limited Approach Boundary:** Shock protection perimeter that unqualified persons may not cross unless continuously escorted by a qualified worker.
2. **Restricted Approach Boundary:** Inner shock perimeter requiring insulated gloves, voltage-rated tools, and an energized work permit.
3. **Arc-Flash Boundary (AFB):** Thermal perimeter ($1.2\text{ cal/cm}^2$) requiring arc-rated PPE; depending on fault energy, the AFB may lie either inside or outside the Limited Approach Boundary.

| NFPA 70E PPE Category | Minimum Arc Rating ($\text{cal/cm}^2$) | Required Protection Ensemble |
|---|---|---|
| **Category 1** | $4\text{ cal/cm}^2$ | Arc-rated long-sleeve shirt and pants (or coverall), arc-rated face shield or hood, leather gloves, safety glasses |
| **Category 2** | $8\text{ cal/cm}^2$ | Arc-rated shirt and pants (or coverall), arc-rated face shield **plus** arc-rated balaclava (or suit hood), hearing protection |
| **Category 3** | $25\text{ cal/cm}^2$ | Multi-layer arc-flash suit jacket, pants, and $25\text{ cal/cm}^2$ hood, insulating gloves with leather protectors |
| **Category 4** | $40\text{ cal/cm}^2$ | Heavy multi-layer arc-flash suit jacket, pants, and $40\text{ cal/cm}^2$ hood; above $40\text{ cal/cm}^2$, live work is generally prohibited due to blast pressure |

PPE is the **last** line of defense. Under the NFPA 70E hierarchy of controls, engineers reduce arc-flash risk in priority order:
1. **Elimination (Lockout/Tagout):** De-energize, lock out, and verify zero voltage ("test before touch") before opening enclosures.
2. **Engineering controls to slash clearing time $t$:** Install current-limiting fuses, **Arc-Flash Maintenance Switches** (which temporarily drop an MCCB's instantaneous pickup down to fast clearing during maintenance), **Zone-Selective Interlocking (ZSI)**, optical arc-flash relays, or remote breaker-racking operators that increase working distance $D$.
3. **Administrative controls and PPE:** Equipment arc-flash warning labels, energized work permits, and arc-rated clothing.

> [!example] Worked Example 4. Open-Air Incident Energy, AFB, and PPE Selection (Board-Format Example)
> *(NFPA 70E Annex D, Ralph Lee Method)*
>
> A $480\text{ V}$ three-phase industrial MCC bus has a bolted three-phase symmetrical fault current of $I_{bf} = 25.0\text{ kA}$. A technician works at a standard working distance of $D = 455\text{ mm}$ ($18\text{ in}$).
> (a) If the upstream feeder breaker clears the fault in $t_1 = 0.35\text{ s}$, compute the incident energy $E_1$ (in $\text{cal/cm}^2$ and $\text{J/cm}^2$), the Arc-Flash Boundary $D_{B1}$, and the minimum NFPA 70E PPE category.
> (b) If an Arc-Flash Maintenance Switch cuts the clearing time to $t_2 = 0.05\text{ s}$, recalculate $E_2$, $D_{B2}$, and the new PPE category.
>
> **Basis:** Ralph Lee theoretical open-air equations with $V = 0.480\text{ kV}$, $I_{bf} = 25.0\text{ kA}$, $D = 455\text{ mm}$, and $E_B = 1.2\text{ cal/cm}^2$.
>
> **Step 1. Case (a): Unmitigated clearing time ($t_1 = 0.35\text{ s}$)**
> $$E_1 = 5.12 \times 10^5 \, V \, I_{bf} \frac{t_1}{D^2} = \frac{(5.12 \times 10^5)(0.480\text{ kV})(25.0\text{ kA})(0.35\text{ s})}{(455\text{ mm})^2} = 10.39\text{ cal/cm}^2$$
> $$E_{1,\text{J}} = 2.142 \times 10^6 \, V \, I_{bf} \frac{t_1}{D^2} = (10.39\text{ cal/cm}^2)(4.184\text{ J/cal}) = 43.46\text{ J/cm}^2$$
> $$D_{B1} = \sqrt{\frac{(5.12 \times 10^5)(0.480)(25.0)(0.35)}{1.2}} = \sqrt{1{,}792{,}000}\text{ mm} = 1{,}339\text{ mm} = 1.34\text{ m}$$
> Because $8 < 10.39 \le 25\text{ cal/cm}^2$, **PPE Category 3** ($25\text{ cal/cm}^2$ suit) is required.
>
> **Step 2. Case (b): Maintenance switch active ($t_2 = 0.05\text{ s}$)**
> Since $E \propto t$ and $t_2 / t_1 = 0.05 / 0.35 = 1/7$:
> $$E_2 = \frac{10.39\text{ cal/cm}^2}{7} = 1.48\text{ cal/cm}^2$$
> $$D_{B2} = \sqrt{\frac{(5.12 \times 10^5)(0.480)(25.0)(0.05)}{1.2}} = \sqrt{256{,}000}\text{ mm} = 506\text{ mm} = 0.51\text{ m}$$
> Because $1.2 < 1.48 \le 4\text{ cal/cm}^2$, the requirement drops from a heavy Category 3 suit to **PPE Category 1** ($4\text{ cal/cm}^2$).
>
> > [!success] Answer
> > **(a)** $E_1 = 10.39\text{ cal/cm}^2$ ($43.46\text{ J/cm}^2$), $\text{AFB} = 1.34\text{ m}$, **PPE Category 3**.
> > **(b)** $E_2 = 1.48\text{ cal/cm}^2$, $\text{AFB} = 0.51\text{ m}$, **PPE Category 1** (a $7\times$ reduction in thermal hazard).

---

## 4. Short-circuit fault current, overcurrent devices, and conductor thermal withstand

Two completely different kinds of overcurrent threaten electrical feeders. An **overload** happens when a conveyor jams or an extra pump starts on the same panel, pulling $1.2\times$ to $6\times$ rated current along the normal wiring path and gradually cooking cable insulation over seconds or minutes. A **short circuit** bypasses the load altogether through near-zero impedance, unleashing $10\text{ kA}$ to $65\text{ kA}$ driven only by the supply transformer's internal leakage reactance. At $30\text{ kA}$, electromagnetic forces proportional to $I^2$ rip busbars off their supports and adiabatic $I^2 R t$ heating melts copper conductors in tenths of a second unless a fuse or breaker interrupts the fault safely. *(PEC 2017 Art. 2.40; IEEE Std 242 Ch. 2)*

> [!tip] Quick fact
> - **Transformer bolted fault shortcut:** Assuming an infinite primary bus, symmetrical three-phase short-circuit current at the secondary terminals is $I_{\text{sc,sym}} = I_{\text{FL}} / Z_{\text{pu}} = (100 / \%Z)\,I_{\text{FL}}$. A $5\%$ impedance transformer delivers $20\times$ its full-load current into a bolted fault.
> - **AIC vs. continuous rating ($I_n$):** A $20\text{ A}$ breaker with $10\text{ kA}$ AIC carries $20\text{ A}$ continuously and safely interrupts up to $10{,}000\text{ A}$ without exploding. Installing a $10\text{ kA}$ AIC breaker on a $26\text{ kA}$ bus violates PEC Art. 2.40 and risks breaker rupture even if the load is only $15\text{ A}$.
> - **IEC 60898-1 MCB curves:** Instantaneous magnetic trip bands are **Type B** ($3\text{ to }5\,I_n$, resistive loads), **Type C** ($5\text{ to }10\,I_n$, general commercial and small motors), and **Type D** ($10\text{ to }20\,I_n$, transformers and high-inrush motors).

### Bolted short-circuit current and breaker interrupting ratings

From [[Single-Phase and Balanced Three-Phase AC Circuits, Phasors, and Power Factor]], a three-phase transformer of apparent power rating $S_{\text{rated}}$ ($\text{VA}$) and secondary line-to-line voltage $V_L$ ($\text{V}$) has full-load secondary line current:
$$I_{\text{FL}} = \frac{S_{\text{rated}}}{\sqrt{3}\,V_L}$$
Its nameplate **percent impedance** ($\%Z$, typically $4\%$ to $7\%$ for distribution transformers) represents the per-unit voltage drop at full load ($Z_{\text{pu}} = \%Z / 100$). Under a bolted three-phase short circuit at the secondary terminals with an ideal (infinite-bus) utility primary, the **symmetrical RMS short-circuit current** is:
$$I_{\text{sc,sym}} = \frac{I_{\text{FL}}}{Z_{\text{pu}}} = \frac{100}{\%Z}\,I_{\text{FL}}$$
Because power systems are predominantly inductive (high $X/R$ ratio), a fault initiating near a voltage zero creates a decaying **DC offset** during the first few cycles, lifting the first-cycle **asymmetrical peak current** above $\sqrt{2}\,I_{\text{sc,sym}}$ (up to $2.5\times$ to $2.7\times I_{\text{sc,sym}}$ for high-$X/R$ substations).

Every overcurrent protective device carries two distinct ratings that must never be confused:
- **Continuous current rating ($I_n$):** Maximum steady-state RMS current the device carries without tripping (e.g., $20\text{ A}$, $100\text{ A}$, $400\text{ A}$).
- **Interrupting capacity (AIC / $I_{\text{cu}}$):** Maximum prospective short-circuit current the device can safely extinguish without rupturing or welding its contacts shut. Every panelboard and switchgear assembly also carries a **Short-Circuit Current Rating (SCCR)** that must equal or exceed the available fault current at its line terminals. *(PEC 2017 Art. 1.10 & 2.40)*

### Fuses vs. circuit breakers

- **Fuses** rely on a calibrated metallic link (silver, copper, or zinc) that melts via $I^2 t$ Joule heating. Total clearing time equals **melting time** plus **arcing time** ($t_{\text{clear}} = t_m + t_a$). A **current-limiting fuse** melts and forces the current to zero inside the first half-cycle ($< 8.33\text{ ms}$ at $60\text{ Hz}$), capping the peak let-through current $I_p$ far below the prospective fault peak and cutting thermal let-through energy $I^2 t$ by an order of magnitude. Fuses are one-shot devices and can cause **single-phasing** on a three-phase motor if only one phase blows.
- **Miniature Circuit Breakers (MCBs, IEC 60898-1, $\le 125\text{ A}$)** use a **thermal-magnetic** mechanism: a bimetallic strip bends slowly on sustained overloads (inverse-time region), while an electromagnetic solenoid unlatches the contacts in under $20\text{ ms}$ once current hits the fixed instantaneous band (**B**: $3\text{--}5\,I_n$, **C**: $5\text{--}10\,I_n$, **D**: $10\text{--}20\,I_n$).
- **Molded-Case Circuit Breakers (MCCBs, IEC 60947-2)** and **Air Circuit Breakers (ACBs)** protect main feeders and industrial switchgear. Modern electronic trip units offer four independently adjustable **LSIG** functions: **L** (Long-time overload), **S** (Short-time delay for coordination), **I** (Instantaneous short-circuit), and **G** (Ground-fault pickup and delay).

![[grounding-04-fault-current-limiting-and-withstand.webp|480]]
*Figure 4.1: (a) Current-limiting fuse melting ($t_m$) and arcing ($t_a$) inside the first 60 Hz half-cycle ($8.33\text{ ms}$), capping peak let-through current $I_p$ below the $35\text{ kA}$ prospective wave. (b) Adiabatic minimum copper cable cross-section $S_{\min} = I\sqrt{t}/k$ versus clearing time for PVC and XLPE insulation at $I_{\text{sc}} = 26.24\text{ kA}$ (Worked Example 5).*

### Adiabatic conductor short-circuit thermal withstand

During a short circuit lasting under $5\text{ s}$, heat has no time to escape into the surrounding air or conduit, so the temperature rise is treated as **adiabatic**. Under IEC 60364-4-43, the protective device's let-through energy $I^2 t$ ($\text{A}^2\cdot\text{s}$) must not exceed the cable's thermal withstand $k^2 S^2$:
$$I^2 t \le k^2 S^2 \implies S_{\min} = \frac{I\sqrt{t}}{k}$$
where $I$ is RMS fault current in $\text{A}$, $t$ is clearing time in $\text{s}$, $S$ is conductor cross-sectional area in $\text{mm}^2$, and $k$ ($\text{A}\cdot\text{s}^{1/2}/\text{mm}^2$) depends on conductor metal and initial-to-final insulation temperature limits *(IEC 60364-4-43 Table 43A)*:

| Conductor & Insulation | Temperature Rise ($\theta_i \to \theta_f$) | Thermal Factor $k$ ($\text{A}\cdot\text{s}^{1/2}/\text{mm}^2$) |
|---|---|---|
| **Copper, PVC** ($\le 300\text{ mm}^2$) | $70\ ^\circ\text{C} \to 160\ ^\circ\text{C}$ | $115$ |
| **Copper, XLPE / EPR** | $90\ ^\circ\text{C} \to 250\ ^\circ\text{C}$ | $143$ |
| **Aluminum, PVC** ($\le 300\text{ mm}^2$) | $70\ ^\circ\text{C} \to 160\ ^\circ\text{C}$ | $76$ |
| **Aluminum, XLPE / EPR** | $90\ ^\circ\text{C} \to 250\ ^\circ\text{C}$ | $94$ |

> [!example] Worked Example 5. Transformer Bolted Fault Current, Breaker AIC, and Cable Withstand (Board-Format Example)
> *(PEC 2017 Art. 2.40; IEC 60364-4-43)*
>
> A factory substation uses a $1{,}000\text{ kVA}$, $13.8\text{ kV} / 400\text{ V}$ three-phase transformer with nameplate impedance $\%Z = 5.5\%$ fed by an infinite utility bus.
> (a) Find the secondary full-load current $I_{\text{FL}}$ and the bolted three-phase symmetrical short-circuit current $I_{\text{sc,sym}}$ at the main switchboard.
> (b) Select the minimum standard breaker interrupting rating (AIC) from standard tiers ($18\text{ kA}$, $25\text{ kA}$, $35\text{ kA}$, $50\text{ kA}$).
> (c) If the main feeder breaker clears this fault in $t = 0.10\text{ s}$, find the fault let-through energy $I^2 t$ and the minimum copper conductor area $S_{\min}$ for XLPE ($k = 143$) and PVC ($k = 115$) insulation.
>
> **Basis:** Infinite primary bus (conservative upper bound); adiabatic IEC 60364-4-43 withstand equation.
>
> **Step 1. Full-load and symmetrical bolted short-circuit current**
> $$I_{\text{FL}} = \frac{S_{\text{rated}}}{\sqrt{3}\,V_L} = \frac{1{,}000{,}000\text{ VA}}{\sqrt{3}(400\text{ V})} = 1{,}443.4\text{ A}$$
> $$I_{\text{sc,sym}} = \frac{100}{\%Z}\,I_{\text{FL}} = \frac{100}{5.5}(1{,}443.4\text{ A}) = 26{,}243\text{ A} = 26.24\text{ kA}$$
>
> **Step 2. Minimum standard breaker AIC**
> A $25\text{ kA}$ breaker is undersized ($25\text{ kA} < 26.24\text{ kA}$). The next standard interrupting tier is **$35\text{ kA}$ AIC** (or $36\text{ kA}$ IEC $I_{\text{cu}}$).
>
> **Step 3. Fault let-through energy and minimum cable area**
> $$I^2 t = (26{,}243\text{ A})^2 (0.10\text{ s}) = 6.887 \times 10^7\text{ A}^2\cdot\text{s}$$
> For copper XLPE ($k = 143\text{ A}\cdot\text{s}^{1/2}/\text{mm}^2$):
> $$S_{\min,\text{XLPE}} = \frac{I_{\text{sc,sym}}\sqrt{t}}{k} = \frac{(26{,}243\text{ A})\sqrt{0.10\text{ s}}}{143\text{ A}\cdot\text{s}^{1/2}/\text{mm}^2} = 58.0\text{ mm}^2 \implies \text{select } 70\text{ mm}^2\text{ standard size}$$
> For copper PVC ($k = 115\text{ A}\cdot\text{s}^{1/2}/\text{mm}^2$):
> $$S_{\min,\text{PVC}} = \frac{(26{,}243\text{ A})\sqrt{0.10\text{ s}}}{115\text{ A}\cdot\text{s}^{1/2}/\text{mm}^2} = 72.2\text{ mm}^2 \implies \text{select } 95\text{ mm}^2\text{ standard size}$$
>
> > [!success] Answer
> > **(a)** $I_{\text{FL}} = 1{,}443\text{ A}$, $I_{\text{sc,sym}} = 26.24\text{ kA}$.
> > **(b)** Minimum standard interrupting rating: **$35\text{ kA}$ AIC**.
> > **(c)** $I^2 t = 6.89 \times 10^7\text{ A}^2\cdot\text{s}$; minimum area is **$58.0\text{ mm}^2$** ($70\text{ mm}^2$ standard) for Cu XLPE and **$72.2\text{ mm}^2$** ($95\text{ mm}^2$ standard) for Cu PVC.

---

## 5. Time-Current Characteristic (TCC) curves and selective coordination

In an industrial plant, power flows through a hierarchy of protective devices: utility transformer main breaker, distribution feeder breaker, and individual motor or lighting branch breakers. If a short circuit occurs on one $20\text{ A}$ lighting circuit, only that $20\text{ A}$ branch breaker should open. If the $400\text{ A}$ main switchboard breaker trips at the same instant, the entire production line, ventilation system, and emergency lighting go dark over a single minor fault. Preventing cascading outages while still protecting cables and keeping arc-flash energy low is the job of **selective coordination** on a log-log **Time-Current Characteristic (TCC)** plot. *(IEEE Std 242 Ch. 15; PEC 2017 Art. 2.40)*

> [!tip] Quick fact
> - **Log-log TCC axes:** Current $I$ (in $\text{A}$ or multiples of $I_n$) runs on the horizontal log axis; operating time $t$ (in $\text{s}$) runs on the vertical log axis. On a log-log grid, a constant-$I^2 t$ cable damage curve plots as a straight line with slope $-2$.
> - **The golden rule of selective coordination:** Across the full range of available fault currents up to $I_{\text{sc}}$, the **upper edge (maximum total clearing curve)** of the downstream device must remain strictly below and to the left of the **lower edge (minimum pickup / melting curve)** of the upstream device, with zero overlap.
> - **Coordination vs. Arc-Flash trade-off:** Adding a short-time delay (`S` setting) to an upstream breaker achieves selective coordination, but increases arc-flash incident energy ($E \propto t$) for faults on the main bus. **Zone-Selective Interlocking (ZSI)** or an **Arc-Flash Maintenance Switch** resolves both demands at once.

### Reading TCC curves and coordinating devices

Every protective device has a tolerance **band** on a TCC plot rather than a single thin line, accounting for manufacturing spread and ambient temperature:
- The **left/lower boundary** is the **minimum melting** (fuse) or **minimum pickup / no-trip** (breaker) curve. Below this curve, the device is guaranteed not to start opening.
- The **right/upper boundary** is the **maximum total clearing** curve. Above this curve, the device is guaranteed to have completely interrupted the circuit.

A coordinated protection study overlays three curves on the same log-log plot:
1. **Load starting envelope** (such as a motor's locked-rotor inrush of $6\,I_{\text{FL}}$ for $5\text{ to }10\text{ s}$): all protective curves must sit **above and to the right** of this envelope to avoid nuisance trips on startup.
2. **Protective device bands** (downstream branch, mid-level feeder, upstream main): each upstream minimum-pickup curve must stay **above and to the right** of the next downstream total-clearing curve up to the maximum bolted fault current at that downstream bus.
3. **Equipment thermal damage limits** (cable $I^2 t = k^2 S^2$ line and transformer ANSI/IEEE thermal-mechanical damage curve): the protecting device's total clearing curve must stay **below and to the left** of the cable and transformer damage curves.

![[grounding-05-tcc-selective-coordination.webp|480]]
*Figure 5.1: Log-log Time-Current Characteristic (TCC) plot for Worked Example 6, showing a coordinated 63 A branch MCCB ($18\text{ ms}$ clearing) beneath a 250 A main LSIG MCCB ($150\text{ ms}$ short-time delay) and the $16\text{ mm}^2$ Cu XLPE cable thermal withstand curve ($t_{\max} = 81.8\text{ ms}$ at $8.0\text{ kA}$).*

### How ZSI and maintenance switches handle the coordination conflict

Adding a $0.15\text{ s}$ to $0.30\text{ s}$ short-time delay on a main switchboard breaker makes it selectively coordinate with downstream branch breakers, because the downstream breaker clears feeder faults in $0.015\text{ to }0.025\text{ s}$ before the main breaker unlatches. However, if an arc fault occurs directly on the main switchboard bus itself, that same $0.30\text{ s}$ delay lets the arc burn $15\times$ longer than an instantaneous trip. Two modern engineering controls eliminate that compromise *(IEEE Std 242; NFPA 70E)*:
- **Zone-Selective Interlocking (ZSI):** A low-voltage restraint wire links downstream and upstream electronic trip units. If a downstream breaker sees a fault, it sends a restraint signal telling the upstream main breaker to wait its programmed short-time delay. If the fault occurs on the main bus (so no downstream breaker sees it), no restraint signal arrives and the main breaker trips instantaneously.
- **Arc-Flash Maintenance Switch:** A key-operated panel switch that temporarily overrides the main breaker's short-time delay to instantaneous tripping while a technician works near energized equipment, then switches back to coordinated mode once doors are closed.

> [!example] Worked Example 6. Selective Coordination and Cable Thermal Protection Check (Board-Format Example)
> *(IEEE Std 242; IEC 60364-4-43)*
>
> A $400\text{ V}$ motor feeder uses a $16\text{ mm}^2$ copper XLPE cable ($k = 143\text{ A}\cdot\text{s}^{1/2}/\text{mm}^2$) protected by a $63\text{ A}$ branch MCCB fed from a $250\text{ A}$ main LSIG MCCB. The available bolted short-circuit current on the feeder is $I_{\text{sc}} = 8.0\text{ kA}$. From the manufacturers' TCC curves at $8.0\text{ kA}$:
> - Downstream $63\text{ A}$ MCCB maximum total clearing time: $t_{\text{down}} = 0.018\text{ s}$ ($18\text{ ms}$).
> - Upstream $250\text{ A}$ main MCCB minimum pickup time (short-time delay): $t_{\text{up}} = 0.150\text{ s}$ ($150\text{ ms}$).
>
> (a) Verify whether the two breakers are selectively coordinated at $8.0\text{ kA}$ and compute the time margin.
> (b) Compute the cable's adiabatic thermal withstand $I^2 t_{\text{cable}}$ and verify whether the $63\text{ A}$ MCCB protects the cable at $8.0\text{ kA}$.
> (c) Check whether the $250\text{ A}$ main breaker alone could protect the $16\text{ mm}^2$ cable if the $63\text{ A}$ breaker failed to open.
>
> **Basis:** Adiabatic withstand $I^2 t \le k^2 S^2$; constant RMS fault current $I_{\text{sc}} = 8{,}000\text{ A}$.
>
> **Step 1. Selective coordination margin at $8.0\text{ kA}$**
> $$\Delta t = t_{\text{up}} - t_{\text{down}} = 0.150\text{ s} - 0.018\text{ s} = 0.132\text{ s} = 132\text{ ms}$$
> Because $t_{\text{up}} > t_{\text{down}}$ with a $132\text{ ms}$ clear gap, the breakers are **selectively coordinated** at $8.0\text{ kA}$.
>
> **Step 2. Cable thermal withstand vs. downstream $63\text{ A}$ MCCB let-through**
> $$I^2 t_{\text{cable}} = (k S)^2 = [(143\text{ A}\cdot\text{s}^{1/2}/\text{mm}^2)(16\text{ mm}^2)]^2 = (2{,}288)^2 = 5.235 \times 10^6\text{ A}^2\cdot\text{s}$$
> $$I^2 t_{\text{down}} = I_{\text{sc}}^2 t_{\text{down}} = (8{,}000\text{ A})^2 (0.018\text{ s}) = 1.152 \times 10^6\text{ A}^2\cdot\text{s}$$
> Equivalent maximum allowable clearing time for the cable at $8.0\text{ kA}$:
> $$t_{\max} = \frac{I^2 t_{\text{cable}}}{I_{\text{sc}}^2} = \frac{5.235 \times 10^6\text{ A}^2\cdot\text{s}}{(8{,}000\text{ A})^2} = 0.0818\text{ s} = 81.8\text{ ms}$$
> Because $1.152 \times 10^6 < 5.235 \times 10^6\text{ A}^2\cdot\text{s}$ ($18\text{ ms} < 81.8\text{ ms}$), the $63\text{ A}$ MCCB **safely protects** the $16\text{ mm}^2$ cable.
>
> **Step 3. Backup check if the $250\text{ A}$ main breaker clears at $0.150\text{ s}$**
> $$I^2 t_{\text{up}} = (8{,}000\text{ A})^2 (0.150\text{ s}) = 9.600 \times 10^6\text{ A}^2\cdot\text{s}$$
> Because $9.600 \times 10^6 > 5.235 \times 10^6\text{ A}^2\cdot\text{s}$ ($150\text{ ms} > 81.8\text{ ms}$), the $16\text{ mm}^2$ cable insulation **would overheat and fail** if forced to rely on the upstream $250\text{ A}$ short-time backup.
>
> > [!success] Answer
> > **(a)** Selectively coordinated with a **$132\text{ ms}$** margin.
> > **(b)** Cable withstand is **$5.24 \times 10^6\text{ A}^2\cdot\text{s}$** ($t_{\max} = 81.8\text{ ms}$); the $63\text{ A}$ MCCB ($1.15 \times 10^6\text{ A}^2\cdot\text{s}$) **protects the cable**.
> > **(c)** Upstream backup ($9.60 \times 10^6\text{ A}^2\cdot\text{s}$) **exceeds** the cable thermal limit.

---

## 6. Self-checks

> [!question]- 1. Why does driving a thicker ground rod (doubling the diameter) fail to cut grounding resistance in half?
> > [!success]- Answer
> > In Dwight's equation $R_g = \frac{\rho}{2\pi L}[\ln(4L/a) - 1]$, rod radius $a$ appears only inside the slowly varying natural logarithm, whereas rod length $L$ appears directly in the denominator. Doubling diameter reduces $R_g$ by only about $10\%$ to $12\%$, while doubling driven length cuts $R_g$ by roughly $44\%$ to $48\%$.

> [!question]- 2. A technician bonds the neutral busbar to the ground busbar inside a downstream workshop subpanel "for extra safety." What hazard does this create?
> > [!success]- Answer
> > Bonding neutral to ground downstream of the service main creates a parallel return path for normal load current through the Equipment Grounding Conductor (EGC), metal conduits, and equipment enclosures. That objectionable current causes touch voltages on exposed metal frames, interferes with instrumentation, and can bypass ground-fault sensors.

> [!question]- 3. Why is the tolerable step voltage ($E_{\text{step}}$) always higher than the tolerable touch voltage ($E_{\text{touch}}$) at the same substation?
> > [!success]- Answer
> > Under IEEE Std 80, the two feet sit in **series** for a step-voltage path ($R_{\text{feet}} = 2 R_f = 6.0\,C_s \rho_s$), whereas they sit in **parallel** for a hand-to-feet touch path ($R_{\text{feet}} = R_f / 2 = 1.5\,C_s \rho_s$). Higher foot-to-soil resistance in series limits body current more effectively, allowing a higher external step voltage before reaching the Dalziel fibrillation limit.

> [!question]- 4. Can a *lower* arcing fault current produce a *higher* arc-flash incident energy than a higher bolted fault current? Explain.
> > [!success]- Answer
> > Yes. Incident energy scales with the product of arc power and clearing time ($E \propto I_{\text{arc}} t$). If reduced arcing current falls just below a breaker's instantaneous magnetic trip threshold, clearing time $t$ can jump from $0.03\text{ s}$ to $0.5\text{ s}$ or more (a $15\times$ jump), overwhelming the modest drop in current and sharply raising total incident energy.

> [!question]- 5. A $500\text{ kVA}$, $400\text{ V}$ transformer has $\%Z = 5.0\%$. Can you install a $10\text{ kA}$ AIC branch breaker directly off its main bus to supply a $15\text{ A}$ lighting circuit?
> > [!success]- Answer
> > No. Full-load current is $I_{\text{FL}} = 500{,}000 / (\sqrt{3} \times 400) = 721.7\text{ A}$, so bolted short-circuit current is $I_{\text{sc,sym}} = (100/5.0)(721.7\text{ A}) = 14.43\text{ kA}$. A short circuit on the lighting breaker's load side draws $14.43\text{ kA}$ regardless of the $15\text{ A}$ load rating. That fault exceeds the $10\text{ kA}$ AIC and risks breaker rupture.

> [!question]- 6. A plant motor trips its Type B MCB every time it starts, even though its running current is only $75\%$ of the breaker's rating $I_n$. What is the cleanest fix?
> > [!success]- Answer
> > Induction motors draw $5\text{ to }8\times I_{\text{FL}}$ locked-rotor starting inrush, which hits a Type B breaker's $3\text{ to }5\,I_n$ instantaneous magnetic trip band. Switching to a **Type C** ($5\text{ to }10\,I_n$) or **Type D** ($10\text{ to }20\,I_n$) curve (or a dedicated motor-circuit protector) rides through starting inrush without oversizing the thermal overload protection.

> [!question]- 7. How does Zone-Selective Interlocking (ZSI) avoid the conflict between selective coordination and fast arc-flash clearing?
> > [!success]- Answer
> > ZSI connects downstream and upstream electronic trip units with a restraint signal. For a downstream feeder fault, the feeder breaker signals the main breaker to hold its short-time delay so only the feeder trips (selective coordination). For a fault directly on the main bus, no downstream breaker detects it, so no restraint signal is sent and the main breaker trips instantaneously (minimizing arc-flash energy).

---

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Grounding Rod Resistance (Dwight & Parallel Rods)
- **Spot it:** Given soil resistivity $\rho$ ($\Omega\cdot\text{m}$), rod length $L$ ($\text{m}$), and rod diameter $d$ ($\text{mm}$ or $\text{in}$); asked for single-rod resistance $R_g$, parallel-rod count, or PEC $25\ \Omega$ compliance.
- **3-Minute Steps:**
  1. Convert diameter to radius $a = d/2$ in **meters** (matching $L$ and $\rho$).
  2. Evaluate $R_g = \frac{\rho}{2\pi L}[\ln(4L/a) - 1]$.
  3. For $n$ parallel rods with spacing factor $F$, compute $R_n = R_g / (n F)$ and compare against $25\ \Omega$.
- **Traps & conventions:** Plugging diameter $d$ instead of radius $a$ into $\ln(4L/a)$; using $\log_{10}$ instead of natural log $\ln$; forgetting to convert $\text{mm}$ to $\text{m}$.
- **Sanity check:** For a standard $2.4\text{ m} \times 16\text{ mm}$ rod, $\ln(4L/a) - 1 \approx 6.09$, so $R_g \approx 0.404\,\rho$ ($\Omega$). In $100\ \Omega\cdot\text{m}$ soil, one rod is roughly $40\ \Omega$.

### Pattern 2: IEEE Std 80 Step and Touch Voltage Limits
- **Spot it:** Given fault duration $t_s$ ($\text{s}$), operator mass ($50\text{ kg}$ or $70\text{ kg}$), surface resistivity $\rho_s$ ($\Omega\cdot\text{m}$), and optional derating factor $C_s$.
- **3-Minute Steps:**
  1. Pick the Dalziel constant: $k_B = 0.116$ ($50\text{ kg}$) or $0.157$ ($70\text{ kg}$), and compute $I_B = k_B / \sqrt{t_s}$.
  2. Set $C_s = 1.0$ if bare uniform soil is stated; otherwise use the given $C_s$.
  3. Compute $E_{\text{touch}} = (1000 + 1.5\,C_s \rho_s)\,I_B$ and $E_{\text{step}} = (1000 + 6.0\,C_s \rho_s)\,I_B$.
- **Traps & conventions:** Swapping $1.5$ (parallel feet, touch) and $6.0$ (series feet, step); using $0.116$ when the stem specifies a $70\text{ kg}$ worker.
- **Sanity check:** $E_{\text{step}}$ is always strictly greater than $E_{\text{touch}}$; on crushed stone ($\rho_s \sim 3{,}000\ \Omega\cdot\text{m}$), $E_{\text{step}}$ is typically $3\times$ to $3.5\times E_{\text{touch}}$.

### Pattern 3: Open-Air Arc-Flash Incident Energy & Boundary (Ralph Lee)
- **Spot it:** Given three-phase voltage $V$, bolted fault current $I_{bf}$, clearing time $t$, and working distance $D$; asked for incident energy $E$, Arc-Flash Boundary $D_B$, or NFPA 70E PPE Category.
- **3-Minute Steps:**
  1. Convert inputs strictly to **$V$ in $\text{kV}$**, **$I_{bf}$ in $\text{kA}$**, **$t$ in $\text{s}$**, and **$D$ in $\text{mm}$**.
  2. Compute $E = 5.12 \times 10^5 \, V \, I_{bf} \, t / D^2$ ($\text{cal/cm}^2$). Multiply by $4.184$ if $\text{J/cm}^2$ is requested.
  3. Compute $D_B = \sqrt{5.12 \times 10^5 \, V \, I_{bf} \, t / 1.2}$ ($\text{mm}$).
  4. Map $E$ to PPE Category: $\le 4$ (Cat 1), $\le 8$ (Cat 2), $\le 25$ (Cat 3), $\le 40$ (Cat 4).
- **Traps & conventions:** Plugging $480\text{ V}$ instead of $0.480\text{ kV}$, or $0.455\text{ m}$ instead of $455\text{ mm}$ (off by $10^3$ to $10^6$!).
- **Sanity check:** At $480\text{ V}$, $25\text{ kA}$, $455\text{ mm}$, and $0.1\text{ s}$, incident energy is roughly $3\text{ cal/cm}^2$ (Cat 1).

### Pattern 4: Transformer Symmetrical Fault Current & Breaker AIC
- **Spot it:** Given transformer $\text{kVA}$, secondary line voltage $V_L$, and percent impedance $\%Z$; asked for bolted fault current or minimum breaker AIC.
- **3-Minute Steps:**
  1. Compute $I_{\text{FL}} = S_{\text{rated}} / (\sqrt{3}\,V_L)$ (for three-phase) or $S_{\text{rated}} / V$ (single-phase).
  2. Divide by per-unit impedance: $I_{\text{sc,sym}} = I_{\text{FL}} / (\%Z / 100)$.
  3. Round **up** to the next standard breaker AIC tier.
- **Traps & conventions:** Forgetting $\sqrt{3}$ on a three-phase transformer; dividing by $\%Z$ (e.g., $5.5$) instead of $Z_{\text{pu}}$ ($0.055$).
- **Sanity check:** For a $1{,}000\text{ kVA}$, $400\text{ V}$ transformer, $I_{\text{FL}} \approx 1{,}443\text{ A}$; at $5\%$ impedance, $I_{\text{sc}} \approx 20 \times 1.44\text{ kA} \approx 29\text{ kA}$.

### Pattern 5: Adiabatic Cable Short-Circuit Withstand (IEC 60364-4-43)
- **Spot it:** Given fault current $I$, clearing time $t$, and conductor/insulation type (Cu/Al, PVC/XLPE); asked for minimum area $S_{\min}$ or maximum clearing time $t_{\max}$.
- **3-Minute Steps:**
  1. Select $k$: $115$ (Cu PVC), $143$ (Cu XLPE), $76$ (Al PVC), or $94$ (Al XLPE).
  2. Compute $S_{\min} = I\sqrt{t} / k$ (with $I$ in **amperes**, not $\text{kA}$) and round up to the next standard cable size.
  3. Or check a given cable size via $t_{\max} = (k S / I)^2$.
- **Traps & conventions:** Plugging $I$ in $\text{kA}$ instead of $\text{A}$ (yields a cable $1{,}000\times$ too small); picking Cu PVC ($115$) when XLPE ($143$) is specified.
- **Sanity check:** A $16\text{ mm}^2$ Cu XLPE cable withstands $k S = 2{,}288\text{ A}$ for $1\text{ s}$, or $8\text{ kA}$ for $(2.288/8)^2 \approx 0.082\text{ s}$.

---

## Appendix A. Formula Sheet

### Grounding, Shock Physiology & IEEE Std 80

| Quantity | Formula | Symbols & Units |
|---|---|---|
| GFCI / RCD differential current | $I_\Delta = \lvert \mathbf{I}_L - \mathbf{I}_N \rvert \ge I_{\Delta n}$ | $I_{\Delta n} = 4\text{--}6\text{ mA}$ (Class A GFCI), $30\text{ mA}$ (IEC RCD) |
| Dwight single vertical rod | $R_g = \dfrac{\rho}{2\pi L}\left[\ln\left(\dfrac{4L}{a}\right) - 1\right]$ | $\rho$ ($\Omega\cdot\text{m}$), $L$ ($\text{m}$), $a = d/2$ ($\text{m}$), $R_g$ ($\Omega$) |
| Parallel ground rods | $R_n = \dfrac{R_g}{n\,F}$ | $n$ = number of rods, $F \in (0, 1]$ = spacing efficiency |
| Ground Potential Rise | $\text{GPR} = I_G R_g$ | $I_G$ = earth fault current ($\text{A}$), $R_g$ ($\Omega$) |
| Dalziel body current limit | $I_{B,50} = \dfrac{0.116}{\sqrt{t_s}}$, $\quad I_{B,70} = \dfrac{0.157}{\sqrt{t_s}}$ | $I_B$ ($\text{A}$), $t_s$ = shock duration ($\text{s}$, $0.03\text{--}3.0\text{ s}$) |
| IEEE 80 tolerable touch voltage | $E_{\text{touch}} = (1000 + 1.5\,C_s \rho_s)\,I_B$ | $\rho_s$ ($\Omega\cdot\text{m}$), $C_s \le 1$ surface derating ($1.0$ bare soil) |
| IEEE 80 tolerable step voltage | $E_{\text{step}} = (1000 + 6.0\,C_s \rho_s)\,I_B$ | $E_{\text{touch}}, E_{\text{step}}$ ($\text{V}$) |

### Arc-Flash Hazards (Ralph Lee / NFPA 70E)

| Quantity | Formula | Symbols & Units |
|---|---|---|
| Open-air incident energy ($\text{cal/cm}^2$) | $E = 5.12 \times 10^5 \, V \, I_{bf} \dfrac{t}{D^2}$ | $V$ ($\text{kV}$), $I_{bf}$ ($\text{kA}$), $t$ ($\text{s}$), $D$ ($\text{mm}$) |
| Open-air incident energy ($\text{J/cm}^2$) | $E_{\text{J}} = 2.142 \times 10^6 \, V \, I_{bf} \dfrac{t}{D^2} = 4.184\,E$ | $1\text{ cal/cm}^2 = 4.184\text{ J/cm}^2$; $E_B = 1.2\text{ cal/cm}^2$ |
| Ralph Lee Arc-Flash Boundary | $D_B = \sqrt{\dfrac{5.12 \times 10^5 \, V \, I_{bf} \, t}{1.2}}$ | $D_B$ ($\text{mm}$) |

### Overcurrent Protection & Conductor Thermal Withstand

| Quantity | Formula | Symbols & Units |
|---|---|---|
| Three-phase transformer full-load current | $I_{\text{FL}} = \dfrac{S_{\text{rated}}}{\sqrt{3}\,V_L}$ | $S_{\text{rated}}$ ($\text{VA}$), $V_L$ ($\text{V}$), $I_{\text{FL}}$ ($\text{A}$) |
| Symmetrical bolted short-circuit current | $I_{\text{sc,sym}} = \dfrac{I_{\text{FL}}}{Z_{\text{pu}}} = \dfrac{100}{\%Z}\,I_{\text{FL}}$ | $\%Z$ = transformer percent impedance |
| Fuse total clearing time | $t_{\text{clear}} = t_m + t_a$ | $t_m$ = melting time, $t_a$ = arcing time ($\text{s}$) |
| Adiabatic short-circuit withstand | $I^2 t \le k^2 S^2 \implies S_{\min} = \dfrac{I\sqrt{t}}{k}$ | $I$ ($\text{A}$), $t$ ($\text{s}$), $S$ ($\text{mm}^2$), $k = 115$ (Cu PVC), $143$ (Cu XLPE), $76$ (Al PVC), $94$ (Al XLPE) |
| Selective coordination criterion | $t_{\text{up,min}}(I) > t_{\text{down,max}}(I)$ | Must hold for all $I \le I_{\text{sc}}$ |

---

## Appendix B. Board Traps

1. **Relying on an earth rod to trip a breaker:** A $25\ \Omega$ ground rod on a $230\text{ V}$ circuit passes under $10\text{ A}$, which does not open a $20\text{ A}$ breaker. Fault clearing requires the metallic Equipment Grounding Conductor (EGC) bonded to the service neutral.
2. **Double-bonding neutral and ground in a subpanel:** Neutral and EGC are bonded strictly at the main service disconnect (or separately derived transformer). A second bond downstream puts normal load current onto metal conduits and enclosures.
3. **Confusing GFCI protection with overcurrent protection:** A GFCI trips on $4\text{ to }6\text{ mA}$ line-to-ground leakage but does **not** protect against line-to-line shock (where $I_L = I_N$ and net CT flux stays zero).
4. **Using rod diameter instead of radius in Dwight's equation:** The argument is $4L/a$ with radius $a = d/2$, and the logarithm is natural log ($\ln$), not $\log_{10}$.
5. **Swapping $1.5$ and $6.0$ in IEEE Std 80:** Touch voltage puts two feet in parallel ($1.5\,C_s \rho_s$); step voltage puts two feet in series ($6.0\,C_s \rho_s$).
6. **Assuming higher fault current always means higher arc-flash energy:** Lower arcing current can miss a breaker's instantaneous magnetic trip. The resulting jump in clearing time $t$ raises total incident energy.
7. **Unit mismatch in Ralph Lee's formula:** $V$ must be in $\text{kV}$, $I_{bf}$ in $\text{kA}$, $t$ in $\text{s}$, and $D$ in $\text{mm}$. Using volts or meters shifts the answer by factors of $10^3$ to $10^6$.
8. **Wearing synthetic undergarments under arc-rated PPE:** Polyester or nylon melts onto the skin when heat passes through outer layers; only untreated natural fibers or arc-rated base layers are permitted.
9. **Sizing a breaker only by load amps ($I_n$) while ignoring AIC:** A $15\text{ A}$ branch breaker tied to a high-capacity bus must still have an interrupting capacity (AIC) exceeding the available bolted short-circuit current at that bus.
10. **Omitting $\sqrt{3}$ on three-phase transformer fault current:** Full-load current is $S / (\sqrt{3}\,V_L)$, not $S / V_L$, before dividing by $Z_{\text{pu}}$.
11. **Single-phasing three-phase motors with fuses:** If one phase fuse blows, the motor stays energized on two phases and overheats unless protected by a dedicated three-phase thermal overload relay.
12. **Plugging $\text{kA}$ instead of $\text{A}$ into $S_{\min} = I\sqrt{t}/k$:** The IEC 60364-4-43 $k$-factors ($115$, $143$, $76$, $94$) carry units of $\text{A}\cdot\text{s}^{1/2}/\text{mm}^2$, so $I$ must be entered in amperes.

---

## Appendix C. Source Index and Figure Specifications

### Source Index

| Reference Standard / Text | Scope Used | Mapped Pack Sections |
|---|---|---|
| **PEC 2017 (Part 1) / NFPA 70 (NEC)** Art. 2.10, 2.40, 2.50 | GFCI rules, overcurrent protection, AIC/SCCR, 25 $\Omega$ electrode rule, main bonding jumper, earth-not-fault-path rule | Sections 1, 2, 4, 5 |
| **IEC 60364-1 & IEC 60479-1** | TN-S / TN-C / TN-C-S / TT / IT earthing codes; 60 Hz AC shock current physiological thresholds | Section 1 |
| **IEEE Std 142 (Green Book)** Ch. 1, 4 | Solid, LRG, and HRG neutral grounding; Dwight's single-rod equation and parallel rod spacing | Sections 1, 2 |
| **IEEE Std 80** Sec. 3, 6, 8 | GPR, Dalziel ventricular fibrillation limits ($50\text{ kg}$ and $70\text{ kg}$), Sverak grid resistance, tolerable step and touch voltages | Section 2 |
| **NFPA 70E & IEEE Std 1584-2018** | Arc-flash physics, $1.2\text{ cal/cm}^2$ AFB, Ralph Lee Annex D equations, VCB/VCBB/HCB/VOA/HOA configurations, PPE Categories 1 to 4, hierarchy of controls | Section 3 |
| **IEC 60898-1, IEC 60947-2 & IEC 60364-4-43** | MCB B/C/D magnetic trip bands, MCCB LSIG settings, adiabatic cable withstand ($I^2 t \le k^2 S^2$) and $k$-factors | Sections 4, 5 |
| **IEEE Std 242 (Buff Book)** Ch. 2, 15 | Short-circuit calculations, current-limiting fuse let-through, log-log TCC curves, selective coordination, ZSI | Sections 4, 5 |
| **[[Single-Phase and Balanced Three-Phase AC Circuits, Phasors, and Power Factor]]** | Prerequisite phasor notation, RMS quantities, and balanced three-phase $Y$-$\Delta$ power relations | Assumed background, Section 4 |

### Figure Specifications

| Figure File (in `Images/`) | Section | Content Summary |
|---|---|---|
| `grounding-01-fault-path-and-earthing-systems.webp` | Section 1 | Two-panel schematic: (a) earth-only $30\ \Omega$ fault loop ($7.67\text{ A}$, no trip) vs. bonded metallic EGC ($0.45\ \Omega$, $511\text{ A}$, trips) for Worked Example 1; (b) Class A GFCI / RCD zero-sequence differential CT sensing. |
| `grounding-02-rod-resistance-and-step-touch.webp` | Section 2 | Two-panel plot: (a) earth-surface potential funnel showing GPR, touch voltage, and 1 m step voltage; (b) Dwight single-rod resistance vs. length for 16 mm and 32 mm rods in $120\ \Omega\cdot\text{m}$ soil with PEC $25\ \Omega$ line (Worked Example 2). |
| `grounding-03-arc-flash-energy-and-boundaries.webp` | Section 3 | Two-panel figure: (a) Ralph Lee open-air incident energy vs. working distance $D$ at $480\text{ V}$, $25\text{ kA}$ for $t = 0.05\text{ s}$, $0.20\text{ s}$, $0.35\text{ s}$ with PPE Category 1 to 3 bands (Worked Example 4); (b) concentric NFPA 70E Limited, Restricted, and Arc-Flash Boundaries. |
| `grounding-04-fault-current-limiting-and-withstand.webp` | Section 4 | Two-panel plot: (a) prospective $60\text{ Hz}$ fault waveform vs. current-limiting fuse melting/arcing let-through clearing inside the first half-cycle ($8.33\text{ ms}$); (b) adiabatic minimum copper cable area $S_{\min}$ vs. clearing time for PVC and XLPE at $26.24\text{ kA}$ (Worked Example 5). |
| `grounding-05-tcc-selective-coordination.webp` | Section 5 | Log-log TCC plot of a coordinated $63\text{ A}$ branch MCCB ($18\text{ ms}$ clearing), $250\text{ A}$ main LSIG MCCB ($150\text{ ms}$ short-time delay), $16\text{ mm}^2$ Cu XLPE cable damage limit ($t_{\max} = 81.8\text{ ms}$), and $8.0\text{ kA}$ fault line (Worked Example 6). |
