---
type: reading-pack
area: Power and Industrial Plant Engineering
subject: Power Plant Design with Renewable Energy
topic: "Plant load, capacity & economics"
subtopic:
  - Load curves & operation
  - Power economics
  - Plant capacity & economics
concepts:
  - Power system stability classification (rotor angle, frequency, voltage)
  - Synchronous generator inertia constant H and swing equation
  - Rate of Change of Frequency (RoCoF) and equal-area criterion
  - Turbine-governor speed droop R, parallel load sharing, and load damping D
  - Primary frequency response, secondary AGC (ACE), and tertiary reserve tiers
  - Low-inertia grids, synthetic inertia, and grid-forming inverters
  - Black-start capability, cranking paths, cold load pickup, and island synchronization
  - Economic dispatch, quadratic fuel cost curves, and equal incremental cost
  - Generator output limits, B-coefficient transmission losses, and penalty factors
  - Unit commitment, merit-order stack, spinning reserve, and WESM nodal pricing
sources:
  - "Kundur, P., Power System Stability and Control (McGraw-Hill, 1994), Ch. 2, 3, 11, 13"
  - "Wood, A. J., Wollenberg, B. F. & Sheble, G. B., Power Generation, Operation, and Control (3rd ed., Wiley, 2013), Ch. 3, 4, 9"
  - "Glover, J. D., Overbye, T. J. & Sarma, M. S., Power System Analysis and Design (6th ed., Cengage, 2017), Ch. 11, 12"
  - "Saadat, H., Power System Analysis (3rd ed., PSA Publishing, 2010), Ch. 7, 11, 12"
  - "Philippine Grid Code (PGC 2016 Edition, ERC Resolution No. 22, s. 2016) & ERC Revised Ancillary Services Rules"
  - "NERC Standard EOP-005 (System Restoration from Blackstart Resources)"
status: unread
board-subject: PIPE
tags:
  - Plant-load-capacity-and-economics
  - Grid-stability
  - Governor-droop
  - Black-start
  - Economic-dispatch
  - optional
semester: 4th Year - 1st Semester
needs:
  - "[[Power Plant Economics]]"
  - "[[Power transmission & distribution]]"
---

# Grid Stability, Governor Droop, Black-Start Procedures, and Dispatch Economics (optional)

> [!abstract] Overview
> - **Section 1** classifies power system stability (rotor angle, frequency, and voltage), derives synchronous rotor inertia $H$, the swing equation, initial Rate of Change of Frequency (RoCoF), and the equal-area criterion for transient faults (Worked Example 1).
> - **Section 2** builds the physics of turbine-governor speed droop $R$, explains why parallel units cannot both run isochronous, and solves multi-unit frequency-power load sharing with and without motor load damping $D$ (Worked Example 2).
> - **Section 3** maps the four time tiers of grid frequency control (inertia, primary droop, secondary AGC via Area Control Error, and tertiary reserve), grounds them in Philippine Grid Code (PGC 2016) reserve requirements, and examines low-inertia renewable grids (Worked Example 3).
> - **Section 4** explains why thermal plants cannot self-start from a total blackout, details the four-stage black-start restoration sequence, and sizes cranking paths and radial load blocks under cold load pickup and Ferranti overvoltage limits (Worked Example 4).
> - **Section 5** bridges short-run dispatch to [[Power Plant Economics]] by deriving the equal incremental cost criterion ($\lambda$ dispatch), generator output limit clamping, and Kron $B$-coefficient transmission loss penalty factors (Worked Examples 5 and 6).
> - **Section 6** covers unit commitment constraints, the merit-order generation stack, and wholesale System Marginal Price (SMP) / Locational Marginal Price (LMP) formation in the Philippine WESM.
> - **Section 7** provides seven folded self-checks, followed by the **Board-Exam Solving Guide (Under 3 Minutes)** and Appendices A through C.

**Sources.** P. Kundur, *Power System Stability and Control* (McGraw-Hill, 1994), cited as *(Kundur Ch. n)*; A. J. Wood, B. F. Wollenberg & G. B. Sheble, *Power Generation, Operation, and Control* (3rd ed., Wiley, 2013), cited as *(Wood & Wollenberg Ch. n)*; J. D. Glover, T. J. Overbye & M. S. Sarma, *Power System Analysis and Design* (6th ed., Cengage, 2017), cited as *(Glover et al. Ch. n)*; H. Saadat, *Power System Analysis* (3rd ed., PSA Publishing, 2010), cited as *(Saadat Ch. n)*; Philippine Grid Code 2016 Edition (ERC Resolution No. 22, s. 2016) and ERC Ancillary Services Rules, cited as *(PGC 2016)* and *(ERC AS Rules)*; and NERC Standard EOP-005 for black-start restoration.

**How to read this pack.** Sections 1 to 3 follow the mechanical-electrical dynamics of synchronous generators connected to a grid, moving from the first seconds of a disturbance (inertia and rotor angle) to seconds-long governor action and minutes-long AGC recovery. Section 4 covers what happens when those controls fail and the grid must be rebuilt from zero voltage. Sections 5 and 6 shift to real-time economics: how system operators allocate MW across online plants every five minutes to minimize fuel cost while honoring transmission losses and thermal unit constraints.

**Assumed background.** Fixed versus operating plant costs, plant heat rate, auxiliary power fraction $f_{\text{aux}}$, and unit cost per net kWh from [[Power Plant Economics]]; bulk AC transmission voltage tiers ($500\text{ kV}$ and $230\text{ kV}$ NGCP backbone), line reactance, $I^2R$ losses, and the Ferranti overvoltage effect on lightly loaded lines from [[Power transmission & distribution]].

## 1. Power system stability and rotor dynamics

### 1.1 Physical coupling between turbine shaft and grid

Inside a thermal or hydroelectric powerhouse, a heavy forged-steel shaft connects the turbine rotor directly to the synchronous alternator rotor. High-pressure steam pushing against turbine blades (or water pushing against runner buckets) applies a mechanical driving torque $T_m$ that tries to spin the shaft faster. Across the generator air gap, the magnetic field of the stator currents pulls backward with an opposing electromagnetic torque $T_e$ proportional to the active power exported onto the transmission network described in [[Power transmission & distribution]].

When generation exactly matches load plus transmission losses across the entire interconnected grid, $T_m = T_e$ on every synchronized machine, and every rotor turns at exact synchronous speed ($3600\text{ rpm}$ for a 2-pole 60 Hz steam turbine, or $1800\text{ rpm}$ for a 4-pole machine). The instant a large generating unit trips or a major transmission line faults, electrical torque $T_e$ drops or jumps within milliseconds while steam valves and boiler firing rates lag behind by seconds. The resulting torque imbalance $T_m - T_e$ accelerates or decelerates the rotating steel mass. Both the rotor angle and the system frequency shift immediately.

> [!info] Power system stability
> **Power system stability** is the ability of an electric power system, for a given initial operating condition, to regain a state of operating equilibrium after being subjected to a physical disturbance, with most system variables bounded so the entire system stays intact *(Kundur Ch. 2, pp. 17-36; IEEE/CIGRE Joint Task Force)*.

Standard power engineering divides stability into three physical domains based on which system variable loses equilibrium *(Kundur Ch. 2, pp. 19-34)*:

| Stability class | Governing physical mismatch | Typical timescale | Primary hardware involved |
|---|---|---|---|
| Rotor-angle stability | Mechanical shaft torque $T_m$ vs. electromagnetic air-gap torque $T_e$ | $0.1\text{ to }10\text{ s}$ (transient: first swing $1\text{ to }3\text{ s}$) | Synchronous rotor mass, transmission reactance $X$, circuit breakers |
| Frequency stability | Total system active power generation vs. active power demand | $1\text{ s to }15\text{ min}$ | Rotating inertia, turbine governors, AGC, under-frequency load shedding |
| Voltage stability | Reactive power supply vs. reactive power demand at load buses | $1\text{ s to }10\text{ min}$ | Generator AVRs, shunt capacitors, transformer tap changers |

> [!tip] Quick fact
> In the Philippines, the **Philippine Grid Code (PGC 2016)** requires normal operating frequency on the main Luzon, Visayas, and Mindanao grids to remain within $59.4\text{ Hz}$ to $60.6\text{ Hz}$ ($\pm 0.6\text{ Hz}$ around $60.0\text{ Hz}$ nominal) and bus voltages within $\pm 5\%$ of nominal *(PGC 2016; ERC AS Rules)*.

### 1.2 Inertia constant $H$ and the swing equation

Because different power plants have vastly different physical sizes, engineers normalize a rotating unit's stored kinetic energy by its apparent power rating $S_{\text{rated}}$ (in MVA). This normalized quantity is the **inertia constant** $H$, measured in seconds:

$$H = \frac{E_k}{S_{\text{rated}}} = \frac{\frac{1}{2} J \omega_{sm}^2}{S_{\text{rated}}}$$

where $E_k$ is stored rotational kinetic energy in megajoules ($\text{MJ}$, noting that $1\text{ MVA}\cdot\text{s} = 1\text{ MJ}$), $J$ is the combined polar moment of inertia of the turbine and generator rotor ($\text{kg}\cdot\text{m}^2$), and $\omega_{sm}$ is synchronous mechanical angular speed ($\text{rad/s}$). Physically, $H$ equals the number of seconds the rotor's stored kinetic energy could supply full rated power $S_{\text{rated}}$ if all mechanical steam or water input vanished while the rotor slowed from synchronous speed to a dead stop *(Kundur Ch. 3, pp. 128-136; Glover et al. Ch. 11, pp. 592-598)*.

> [!tip] Quick fact
> Typical inertia constants $H$ by prime mover: large **steam turbine-generators** $4.0\text{ to }7.0\text{ s}$, **gas turbines** $3.0\text{ to }5.0\text{ s}$, **hydroelectric units** $2.0\text{ to }4.0\text{ s}$, and **inverter-based solar PV or Type-4 wind** $0\text{ s}$ of physical rotational inertia *(Kundur Ch. 3, p. 131; Wood & Wollenberg Ch. 9, pp. 395-402)*.

When $n$ synchronous machines operate in parallel on an interconnected grid, their kinetic energies add directly. The **equivalent system inertia constant** $H_{\text{sys}}$ on the total online base $S_{\text{sys}} = \sum_{i=1}^{n} S_i$ is the rating-weighted average:

$$H_{\text{sys}} = \frac{\sum_{i=1}^{n} H_i S_i}{\sum_{i=1}^{n} S_i} = \frac{E_{k,\text{total}}}{S_{\text{sys}}}$$

Applying Newton's second law for rotation ($J\frac{d^2\theta_m}{dt^2} = T_m - T_e$) and converting to electrical radians $\delta$ (the rotor angle relative to a synchronously rotating reference frame) yields the **swing equation** in per unit *(Glover et al. Ch. 11, pp. 594-601; Saadat Ch. 11, pp. 471-480)*:

$$\frac{2H}{\omega_s}\frac{d^2\delta}{dt^2} = \frac{H}{\pi f_0}\frac{d^2\delta}{dt^2} = P_m - P_e \quad (\text{pu})$$

where $\omega_s = 2\pi f_0$ ($\text{rad/s}$), $f_0$ is nominal grid frequency ($60\text{ Hz}$), and $P_m, P_e$ are per-unit mechanical and electrical powers. Because $\frac{d\delta}{dt} = 2\pi(f - f_0)$, rewriting the swing equation in terms of system frequency gives the **initial Rate of Change of Frequency (RoCoF)** immediately after a sudden active power imbalance $\Delta P = P_m - P_e$ (in MW), before governors have time to move:

$$\text{RoCoF} = \frac{df}{dt}\bigg|_{t=0^+} = \frac{f_0\,\Delta P}{2 H_{\text{sys}} S_{\text{sys}}} = \frac{f_0\,\Delta P}{2 E_{k,\text{total}}}$$

A negative $\Delta P$ (loss of a generator or sudden load addition) produces a negative RoCoF so grid frequency falls. Halving total online kinetic energy $E_{k,\text{total}}$ doubles the initial rate of frequency drop for the exact same generator trip.

### 1.3 Power-angle curve and the equal-area criterion

For a lossless synchronous generator with internal transient emf $E'$ connected through total series reactance $X_{\text{eq}}$ (generator transient reactance plus step-up transformer and transmission line reactance from [[Power transmission & distribution]]) to an infinite bus of voltage $V$, the steady electrical power transferred is:

$$P_e(\delta) = \frac{E' V}{X_{\text{eq}}} \sin\delta = P_{\max} \sin\delta$$

Maximum steady power transfer occurs at $\delta = 90^\circ$. If a sudden three-phase bolted short circuit hits the generator terminals, $P_e$ drops to zero while mechanical steam power $P_m$ stays constant. The rotor accelerates from its initial operating angle $\delta_0 = \arcsin(P_m / P_{\max})$ toward larger angles and stores excess kinetic energy equal to the **accelerating area** $A_1$. Once protective relays trip and clear the fault at clearing angle $\delta_c$, electrical power returns to the post-fault sine curve above $P_m$. Because $P_e > P_m$, the grid brakes the rotor and absorbs kinetic energy across the **decelerating area** $A_2$.

![[gsd-01-power-angle-equal-area.webp|480]]
*Power-angle curve showing mechanical input $P_m$, pre-fault and post-fault electrical transfer $P_e(\delta)$, accelerating area $A_1$ during a three-phase terminal fault, and decelerating area $A_2$ up to the stability boundary $\delta_{\max}$. Adapted from Kundur Ch. 13 and Saadat Ch. 11.*

The rotor stays synchronized only if the available decelerating area up to the unstable crossing $\delta_{\max} = \pi - \delta_0$ is at least as large as the accelerating area ($A_2 \ge A_1$). At the exact stability boundary ($A_1 = A_2$), the clearing angle equals the **critical clearing angle** $\delta_{\text{cr}}$. For a terminal fault ($P_{e,\text{fault}} = 0$) with identical pre-fault and post-fault transfer curves ($P_{\max}$ unchanged):

$$P_m(\delta_{\text{cr}} - \delta_0) = \int_{\delta_{\text{cr}}}^{\delta_{\max}} (P_{\max}\sin\delta - P_m)\,d\delta \implies \cos\delta_{\text{cr}} = \cos\delta_{\max} + \frac{P_m}{P_{\max}}(\delta_{\max} - \delta_0)$$

where $\delta_0$ and $\delta_{\max}$ must be substituted in **radians** inside the linear difference term $(\delta_{\max} - \delta_0)$ *(Saadat Ch. 11, pp. 484-492; Glover et al. Ch. 11, pp. 605-614)*.

> [!example] Worked Example 1. System Inertia, Initial RoCoF, and Critical Clearing Angle
> **Part A.** An islanded $60\text{ Hz}$ grid has four online generating groups: coal steam units rated $1400\text{ MVA}$ ($H = 5.5\text{ s}$), combined-cycle units rated $900\text{ MVA}$ ($H = 4.2\text{ s}$), hydro units rated $500\text{ MVA}$ ($H = 3.0\text{ s}$), and inverter-based solar PV rated $200\text{ MVA}$ ($H = 0\text{ s}$). Find the total stored kinetic energy $E_{k,\text{total}}$, the equivalent system inertia constant $H_{\text{sys}}$, and the initial RoCoF if a $150\text{ MW}$ generator trips offline suddenly.
>
> **Part B.** A single synchronous unit delivers $P_m = 0.80\text{ pu}$ to an infinite bus over a system with $P_{\max} = 1.80\text{ pu}$. A three-phase bolted fault at the generator terminals drops $P_e$ to zero, and the fault clears without changing the post-fault $P_{\max}$. Find $\delta_0$, $\delta_{\max}$, and the critical clearing angle $\delta_{\text{cr}}$.
>
> **Basis.** Neglect generator damping during the first instant; use $\text{MVA}\cdot\text{s} = \text{MJ}$ and radian measure for the equal-area integral.
>
> **Step 1. Total online rating and stored kinetic energy (Part A)**
> $$S_{\text{sys}} = 1400 + 900 + 500 + 200 = 3000\text{ MVA}$$
> $$E_{k,\text{total}} = \sum H_i S_i = (5.5)(1400) + (4.2)(900) + (3.0)(500) + (0)(200)$$
> $$E_{k,\text{total}} = 7700 + 3780 + 1500 + 0 = 12{,}980\text{ MJ}$$
>
> **Step 2. Equivalent system inertia constant $H_{\text{sys}}$**
> $$H_{\text{sys}} = \frac{E_{k,\text{total}}}{S_{\text{sys}}} = \frac{12{,}980\text{ MJ}}{3000\text{ MVA}} = 4.3267\text{ s}$$
>
> **Step 3. Initial Rate of Change of Frequency (RoCoF)**
> With a generation deficit $\Delta P = -150\text{ MW}$:
> $$\text{RoCoF} = \frac{f_0\,\Delta P}{2 E_{k,\text{total}}} = \frac{(60\text{ Hz})(-150\text{ MW})}{2(12{,}980\text{ MJ})} = \frac{-9000}{25{,}960} = -0.3467\text{ Hz/s}$$
>
> **Step 4. Initial and maximum angles (Part B)**
> $$\delta_0 = \arcsin\left(\frac{0.80}{1.80}\right) = \arcsin(0.44444) = 0.4606\text{ rad} = 26.39^\circ$$
> $$\delta_{\max} = \pi - 0.4606 = 2.6810\text{ rad} = 153.61^\circ$$
>
> **Step 5. Critical clearing angle $\delta_{\text{cr}}$**
> $$\cos\delta_{\text{cr}} = \cos(2.6810) + \left(\frac{0.80}{1.80}\right)(2.6810 - 0.4606) = -0.89580 + (0.44444)(2.2204) = 0.09108$$
> $$\delta_{\text{cr}} = \arccos(0.09108) = 1.4796\text{ rad} = 84.77^\circ$$
>
> > [!success] Answer
> > **Part A:** $E_{k,\text{total}} = 12{,}980\text{ MJ}$, $H_{\text{sys}} = 4.33\text{ s}$, $\text{RoCoF} = -0.347\text{ Hz/s}$.
> > **Part B:** $\delta_0 = 26.39^\circ$, $\delta_{\max} = 153.61^\circ$, $\delta_{\text{cr}} = 84.77^\circ$.

## 2. Turbine-governor speed droop and parallel load sharing

### 2.1 Why parallel generators need speed droop

Mounted directly on a steam turbine's main steam admission chest (or linked to the hydraulic servomotors driving a hydro turbine's wicket gates) sits the **speed governor**. Its job is mechanical and immediate: when shaft speed drops below $60\text{ Hz}$, the governor opens the steam valve or wicket gates to admit more working fluid and increase mechanical torque $T_m$.

A single generator feeding an isolated factory or microgrid can use an **isochronous (zero-droop) governor**, which keeps opening the valve until speed returns to exactly $60.00\text{ Hz}$ regardless of load. Connect two isochronous generators to the same bus, however, and stable operation becomes impossible. Because no two speed sensors calibrate to identical fractions of a millihertz, the unit measuring $59.999\text{ Hz}$ keeps opening its valve while the unit measuring $60.001\text{ Hz}$ keeps closing its valve until one unit slams into its upper limit and the other trips on reverse power *(Kundur Ch. 11, pp. 581-598; Wood & Wollenberg Ch. 9, pp. 396-408)*.

To make parallel units share load stably without fighting, governors introduce a deliberate downward slope called **speed droop** (or **speed regulation**) $R$. As a generator takes on more load, its governor intentionally allows steady-state speed to droop slightly downward. Because every synchronized generator on the grid must rotate at the exact same electrical frequency $f$, a common frequency drop forces every unit onto a unique, predictable share of the load.

> [!info] Speed droop (speed regulation) $R$
> **Speed droop** $R$ is the fractional (or percentage) drop in steady-state frequency as a generator moves from no load ($P = 0$) to full rated load ($P = P_{\text{rated}}$) at a fixed speed-changer setting.
>
> Formula: $R = \dfrac{f_{\text{nl}} - f_{\text{fl}}}{f_0}$ (decimal, or $\times 100\%$ in percent)
>
> Units: dimensionless (per unit or percent); typical utility setting is $4\%$ to $5\%$.
>
> *(Kundur Ch. 11, pp. 587-592; Wood & Wollenberg Ch. 9, pp. 402-406)*

> [!tip] Quick fact
> A $5\%$ droop setting on a $60\text{ Hz}$ generator means a $5\%$ drop in frequency ($3.0\text{ Hz}$) drives the governor from $0\%$ to $100\%$ rated active power output. Equivalently, a $0.1\text{ Hz}$ frequency drop triggers a $3.33\%$ output increase. Under **ERC Ancillary Services Rules**, Philippine contingency-reserve units typically operate at $5\%$ governor speed droop *(ERC AS Rules; Kundur Ch. 11)*.

### 2.2 Parallel load sharing and load frequency damping

For any generator $i$ operating within its capacity limits (not yet hitting $P_{i,\max}$ or $P_{i,\min}$), the linear droop characteristic relates its power change $\Delta P_i$ (MW) to the grid frequency change $\Delta f = f_{\text{new}} - f_0$ (Hz):

$$\Delta P_i = -\frac{P_{\text{rated},i}}{R_i\,f_0}\,\Delta f = -\beta_i\,\Delta f$$

where $\beta_i = \frac{P_{\text{rated},i}}{R_i f_0}$ is the unit's **governor stiffness** (or droop slope) in $\text{MW/Hz}$ (always positive). Notice two physical consequences:
1. A **smaller droop $R_i$** gives a steeper stiffness $\beta_i$, so the unit picks up a **larger fraction** of any load disturbance.
2. When two units share the same percent droop ($R_1 = R_2$), they pick up additional load strictly **in proportion to their MW ratings** ($P_{\text{rated},i}$).

Real electric loads also help arrest frequency drops. Induction motors driving centrifugal pumps, fans, and compressors reduce their power draw as shaft speed slows (following the affinity laws, roughly $P \propto f$ to $f^3$), whereas purely resistive heaters draw constant power. Aggregated across a utility grid, this self-regulating effect is represented by the **load-damping constant** $D$:

$$D = \frac{\Delta P_{\text{load}} / P_{L0}}{\Delta f / f_0} \quad (\text{pu/pu}), \qquad D_{\text{MW/Hz}} = D\,\frac{P_{L0}}{f_0}$$

Typical utility values of $D$ range from $1.0$ to $2.0$ (meaning a $1\%$ drop in frequency reduces system load by $1\%$ to $2\%$) *(Kundur Ch. 11, pp. 593-596)*. Combining all parallel governors with load damping yields the total **composite frequency response characteristic** $\beta_{\text{tot}}$ ($\text{MW/Hz}$):

$$\beta_{\text{tot}} = \sum_{i=1}^{n} \frac{P_{\text{rated},i}}{R_i\,f_0} + D_{\text{MW/Hz}}, \qquad \Delta f = -\frac{\Delta P_L}{\beta_{\text{tot}}}$$

where $\Delta P_L > 0$ represents a sudden load increase (or equivalently, a loss of generation of magnitude $\Delta P_L$).

![[gsd-02-governor-droop-sharing.webp|480]]
*Parallel governor droop lines for a 250 MW (4% droop) unit and a 400 MW (5% droop) unit sharing a +90 MW load step, plus a parallel upward shift from adjusting Unit 1's speed-changer setpoint. Data from Worked Example 2.*

To change a generator's scheduled MW output *without* changing system frequency, the plant operator (or Automatic Generation Control) adjusts the **speed-changer motor** (load-reference setpoint). On Figure 2, this shifts the entire droop line vertically upward (dashed line) while keeping its slope $1/\beta_i$ unchanged.

> [!example] Worked Example 2. Parallel Governor Droop Load Sharing With and Without Load Damping
> Two synchronized units supply a $60.0\text{ Hz}$ grid:
> - Unit 1: $P_{\text{rated},1} = 250\text{ MW}$, $R_1 = 4\%$ ($0.04$), initially supplying $180\text{ MW}$.
> - Unit 2: $P_{\text{rated},2} = 400\text{ MW}$, $R_2 = 5\%$ ($0.05$), initially supplying $280\text{ MW}$.
>
> Total pre-disturbance load is $P_{L0} = 460\text{ MW}$. A sudden load block of $\Delta P_L = +90\text{ MW}$ switches onto the grid.
> **Part A.** Neglecting load damping ($D = 0$), find the new steady-state frequency $f_{\text{new}}$ and each unit's power pickup $\Delta P_1, \Delta P_2$.
> **Part B.** Repeat Part A assuming load damping $D = 1.5\%$ load change per $1\%$ frequency change, and check compliance with the PGC $59.4\text{ Hz}$ normal lower limit.
>
> **Basis.** Both units operate in Governor Control Mode with sufficient headroom ($180 + \Delta P_1 \le 250\text{ MW}$ and $280 + \Delta P_2 \le 400\text{ MW}$).
>
> **Step 1. Individual and combined governor stiffness**
> $$\beta_1 = \frac{P_{\text{rated},1}}{R_1\,f_0} = \frac{250\text{ MW}}{(0.04)(60\text{ Hz})} = 104.1667\text{ MW/Hz}$$
> $$\beta_2 = \frac{P_{\text{rated},2}}{R_2\,f_0} = \frac{400\text{ MW}}{(0.05)(60\text{ Hz})} = 133.3333\text{ MW/Hz}$$
> $$\beta_{\text{gov}} = \beta_1 + \beta_2 = 104.1667 + 133.3333 = 237.5000\text{ MW/Hz}$$
>
> **Step 2. Frequency drop and load sharing without load damping (Part A)**
> $$\Delta f = -\frac{\Delta P_L}{\beta_{\text{gov}}} = -\frac{90\text{ MW}}{237.5000\text{ MW/Hz}} = -0.3789\text{ Hz}$$
> $$f_{\text{new}} = 60.0000 - 0.3789 = 59.6211\text{ Hz}$$
> $$\Delta P_1 = -\beta_1\,\Delta f = -(104.1667)(-0.3789) = +39.47\text{ MW} \implies P_1 = 219.47\text{ MW} \le 250\text{ MW}$$
> $$\Delta P_2 = -\beta_2\,\Delta f = -(133.3333)(-0.3789) = +50.53\text{ MW} \implies P_2 = 330.53\text{ MW} \le 400\text{ MW}$$
> Check: $39.47 + 50.53 = 90.00\text{ MW}$.
>
> **Step 3. Load damping constant and revised frequency (Part B)**
> $$D_{\text{MW/Hz}} = D\,\frac{P_{L0}}{f_0} = (1.5)\frac{460\text{ MW}}{60\text{ Hz}} = 11.5000\text{ MW/Hz}$$
> $$\beta_{\text{tot}} = \beta_{\text{gov}} + D_{\text{MW/Hz}} = 237.5000 + 11.5000 = 249.0000\text{ MW/Hz}$$
> $$\Delta f = -\frac{90\text{ MW}}{249.0000\text{ MW/Hz}} = -0.3614\text{ Hz} \implies f_{\text{new}} = 59.6386\text{ Hz}$$
>
> **Step 4. Revised unit pickups and load relief**
> $$\Delta P_1 = -(104.1667)(-0.3614) = +37.65\text{ MW}, \qquad \Delta P_2 = -(133.3333)(-0.3614) = +48.19\text{ MW}$$
> $$\Delta P_{\text{relief}} = -D_{\text{MW/Hz}}\,\Delta f = -(11.5000)(-0.3614) = +4.16\text{ MW}$$
> Check: $37.65 + 48.19 + 4.16 = 90.00\text{ MW}$. Because $59.64\text{ Hz} > 59.40\text{ Hz}$, the steady-state frequency stays within the PGC normal band.
>
> > [!success] Answer
> > **Part A ($D = 0$):** $f_{\text{new}} = 59.62\text{ Hz}$, $\Delta P_1 = 39.47\text{ MW}$, $\Delta P_2 = 50.53\text{ MW}$.
> > **Part B ($D = 1.5$):** $f_{\text{new}} = 59.64\text{ Hz}$ (within PGC $59.4\text{ Hz}$ limit), $\Delta P_1 = 37.65\text{ MW}$, $\Delta P_2 = 48.19\text{ MW}$, load relief $= 4.16\text{ MW}$.

## 3. Multi-tier frequency control and inverter-based grids

### 3.1 The four time tiers of frequency restoration

Governor droop alone cannot bring a disturbed grid back to $60.00\text{ Hz}$. By definition, droop requires a non-zero steady-state frequency error $\Delta f$ to hold the turbine valves open at their higher power output. Restoring both exact nominal frequency and scheduled power exchanges between regions requires four coordinated control tiers operating on distinct timescales *(Kundur Ch. 11; PGC 2016; ERC AS Rules)*:

| Control tier | Timescale | Physical mechanism | Philippine Grid Code / ERC Ancillary Service |
|---|---|---|---|
| Inertial response | $0\text{ to }6\text{ s}$ | Kinetic energy automatically released from slowing synchronous rotors | Inherent synchronous inertia (no dispatch signal) |
| Primary control | $2\text{ to }30\text{ s}$ | Local turbine-governor droop arrests frequency fall at the **nadir** and settles at $f_{\text{new}} < 60\text{ Hz}$ | **Primary Reserve (PRAS)** / Contingency Reserve (Governor Control Mode) |
| Secondary control | $30\text{ s to }15\text{ min}$ | Centralized **AGC** pulses unit speed-changer motors to drive $\Delta f \to 0$ and $\Delta P_{\text{tie}} \to 0$ | **Secondary Reserve (SRAS)** / Regulating Reserve ($\ge 4\%$ of hourly forecast demand) |
| Tertiary control | $15\text{ min to }1\text{ h}$ | Manual or market economic redispatch (WESM 5-min RTD) to replenish depleted primary and secondary reserves | **Tertiary Reserve (TRAS)** (50% synchronized, 50% off-line / interruptible load) |

![[gsd-03-frequency-response-timeline.webp|480]]
*Grid frequency trajectory after a sudden generator loss, comparing a high-inertia synchronous grid against a low-inertia high-renewable grid whose deeper nadir crosses the 59.4 Hz PGC normal boundary and risks under-frequency load shedding (UFLS).*

If a major contingency pushes frequency past the governor arrest capacity and below emergency thresholds (typically starting around $59.2\text{ Hz}$ down to $58.0\text{ Hz}$ in stepped stages), automatic **Under-Frequency Load Shedding (UFLS)** relays open pre-assigned distribution feeders within fractions of a second to prevent cascading turbine under-frequency trips and total blackout *(Kundur Ch. 11; PGC 2016)*.

### 3.2 Automatic Generation Control (AGC) and Area Control Error

In an interconnected system divided into control areas (such as interconnected regional grids linked by AC tie lines), a generator trip in Area B causes frequency to fall everywhere, so governors in healthy Area A also pick up power and export that extra power across the tie line to Area B. When secondary control wakes up, **only Area B** should increase its generation; Area A should not chase Area B's deficit.

To isolate which area owns the mismatch, each control center computes its **Area Control Error (ACE)** every 2 to 4 seconds *(Wood & Wollenberg Ch. 9, pp. 412-424; Glover et al. Ch. 12, pp. 640-650)*:

$$\text{ACE}_i = \Delta P_{\text{tie},i} + B_i\,\Delta f = (P_{\text{tie,act},i} - P_{\text{tie,sched},i}) + B_i(f_{\text{act}} - f_0)$$

where $\Delta P_{\text{tie},i}$ is actual minus scheduled **net export** out of area $i$ (MW), $\Delta f = f_{\text{act}} - f_0$ is frequency deviation (Hz), and $B_i$ is the **frequency bias setting** (MW/Hz, often entered in SCADA as MW/0.1 Hz), tuned to match the area's natural governing stiffness $\beta_{\text{tot},i}$.

When $B_i = \beta_{\text{tot},i}$, the healthy area's extra tie-line export ($\Delta P_{\text{tie},A} > 0$) cancels its negative frequency bias term ($B_A \Delta f < 0$) so $\text{ACE}_A = 0$. Meanwhile, the deficit area sees both a negative tie-line deviation (excess import) and negative $\Delta f$, so $\text{ACE}_B = -\Delta P_{\text{deficit}}$. Integral AGC control in Area B raises its speed-changer setpoints until $\text{ACE}_B = 0$, which brings $f$ back to $60.00\text{ Hz}$ and returns tie-line flow to schedule.

> [!tip] Quick fact
> Under **ERC Ancillary Services Rules**, Philippine Secondary Reserve (SRAS) must be at least **$4.0\%$ of hourly forecast grid demand**, and Tertiary Reserve (TRAS) matches SRAS as a baseline (with 50% synchronized and 50% off-line, and no more than 50% allocated to interruptible loads). Primary Contingency Reserve must cover the loss of the **largest single synchronized generating unit** on the grid *(ERC AS Rules; NGCP ASPP)*.

### 3.3 Low-inertia grids and grid-forming inverters

Utility-scale solar PV arrays and modern Type-4 wind turbines connect to the AC grid through power-electronic inverters rather than directly coupled synchronous rotors. Standard **grid-following (GFL)** inverters measure grid voltage angle using a phase-locked loop (PLL) and inject constant current; they contribute zero physical rotational inertia ($H = 0$). As renewable penetration displaces coal and gas synchronous units during midday, total grid kinetic energy $E_{k,\text{total}}$ drops. Both the initial RoCoF and the frequency nadir worsen (dashed curve in Figure 3).

Power systems counter low inertia through three measures *(Kundur; IEEE grid-forming practice)*:
- **Fast Frequency Response (FFR)** from utility-scale Battery Energy Storage Systems (BESS), injecting full active power within $100\text{ to }500\text{ ms}$ (far faster than a steam valve).
- **Grid-Forming (GFM) inverters** programmed as Virtual Synchronous Machines (VSM), synthesizing internal voltage angle and virtual inertia $H_{\text{virt}}$ without relying on a PLL.
- **Synchronous condensers** (unloaded synchronous machines spinning on the grid) that supply both physical rotational inertia and short-circuit fault current.

> [!example] Worked Example 3. Two-Area AGC Area Control Error and PGC Reserve Sizing
> **Part A.** Two $60.0\text{ Hz}$ interconnected control areas A and B have frequency bias settings $B_A = 180\text{ MW/Hz}$ and $B_B = 120\text{ MW/Hz}$ (matched to their natural governing stiffness). Scheduled tie-line transfer is $200\text{ MW}$ from Area A to Area B. Following a sudden unit trip, frequency settles at $59.60\text{ Hz}$ and actual tie-line flow from A to B rises to $272\text{ MW}$. Calculate $\text{ACE}_A$ and $\text{ACE}_B$, identify which area lost generation, and find the size of the lost unit.
>
> **Part B.** For a regional grid with a forecast peak demand of $10{,}500\text{ MW}$ and a largest single synchronized generating unit of $650\text{ MW}$, determine the minimum Primary Reserve, Secondary Reserve (SRAS), and Tertiary Reserve (TRAS, split into synchronized and off-line portions) under ERC/PGC rules.
>
> **Basis.** Export out of an area is positive for $\Delta P_{\text{tie}}$; use $\text{ACE}_i = \Delta P_{\text{tie},i} + B_i \Delta f$.
>
> **Step 1. Frequency and tie-line deviations (Part A)**
> $$\Delta f = 59.60 - 60.00 = -0.40\text{ Hz}$$
> $$\Delta P_{\text{tie},A} = 272 - 200 = +72\text{ MW}, \qquad \Delta P_{\text{tie},B} = -72\text{ MW}$$
>
> **Step 2. Area Control Error for both areas**
> $$\text{ACE}_A = (+72\text{ MW}) + (180\text{ MW/Hz})(-0.40\text{ Hz}) = 72 - 72 = 0.0\text{ MW}$$
> $$\text{ACE}_B = (-72\text{ MW}) + (120\text{ MW/Hz})(-0.40\text{ Hz}) = -72 - 48 = -120.0\text{ MW}$$
> Area A has zero ACE, so its AGC takes no action. Area B has $\text{ACE}_B = -120.0\text{ MW}$, confirming Area B suffered a $120\text{ MW}$ generation loss; Area B's AGC commands $+120\text{ MW}$ of secondary reserve.
>
> **Step 3. PGC / ERC Ancillary Service Reserve quantities (Part B)**
> $$\text{Primary Reserve} \ge P_{\text{largest unit}} = 650.0\text{ MW}$$
> $$\text{SRAS} = 0.04 \times 10{,}500\text{ MW} = 420.0\text{ MW}$$
> $$\text{TRAS} = \text{SRAS} = 420.0\text{ MW} \quad (210.0\text{ MW synchronized},\ 210.0\text{ MW off-line})$$
>
> > [!success] Answer
> > **Part A:** $\text{ACE}_A = 0.0\text{ MW}$, $\text{ACE}_B = -120.0\text{ MW}$; **Area B** lost a **$120\text{ MW}$** generating unit.
> > **Part B:** Primary Reserve $= 650\text{ MW}$, SRAS $= 420\text{ MW}$, TRAS $= 420\text{ MW}$ ($210\text{ MW}$ synchronized and $210\text{ MW}$ off-line).

## 4. Black-start procedures and system restoration

### 4.1 Why thermal power plants cannot self-start

In [[Power Plant Economics]], the auxiliary power fraction $f_{\text{aux}}$ accounts for the $5\%$ to $10\%$ of gross power consumed inside a steam power station by boiler feed pumps, forced-draft and induced-draft fans, coal pulverizers, circulating water pumps, and lube-oil/turning-gear motors. During normal operation, the station's own unit auxiliary transformer taps this power directly from the generator bus.

After a **total system blackout** (zero voltage on all transmission buses), a large coal-fired or combined-cycle steam plant is helpless. Without external electricity to spin its megawatt-scale boiler feed pumps and draft fans, it cannot light its boiler or build steam pressure; without steam, it cannot spin its turbine. Rebuilding a dead grid therefore depends on dedicated **black-start units** capable of starting entirely from stored local energy (gravity-fed reservoir head for hydro, starting batteries or compressed air for diesel engines and aero-derivative gas turbines, or grid-forming BESS) with zero off-site power *(NERC EOP-005; Kundur Ch. 11)*.

> [!info] Black-start capability
> **Black-start capability** is the verified ability of a generating unit and its auxiliary systems to start from a complete shutdown, energize a dead transmission bus, regulate voltage and frequency autonomously in an isolated island, and sustain output long enough to crank non-black-start thermal power stations without external grid power *(PGC 2016; NERC EOP-005)*.

> [!tip] Quick fact
> **Hydroelectric plants** are the premier black-start resources in the Philippines (such as Kalayaan pumped-storage and Angat/Magat/Agus hydro stations) because opening the penstock intake gate requires only DC station battery power, they synchronize within minutes, and they absorb large load steps cleanly. Under ERC/PGC rules, **no more than one unit** of a multi-unit black-start plant may undergo planned maintenance at any time *(ERC AS Rules)*.

### 4.2 Four-stage restoration sequence and cranking paths

System operators follow a pre-engineered bottom-up restoration plan (building multiple independent power islands in parallel, then stitching them together) organized into four sequential stages *(NERC EOP-005; Glover et al. Ch. 12)*:

![[gsd-04-black-start-cranking-path.webp|480]]
*Four-stage black-start restoration sequence showing self-start of the black-start unit, energization of a cleared cranking path to a thermal plant auxiliary bus, incremental radial load pickup, and island tie-line synchronization.*

1. **System assessment and breaker isolation.** Control centers verify blackout boundaries and open distribution feeder breakers across the dead network. Leaving customer loads connected would immediately overload the first small black-start generator the moment its breaker closes.
2. **Black-start unit startup and cranking-path energization.** The black-start hydro or diesel unit starts in **isochronous mode**, builds rated terminal voltage, and energizes a pre-designated, cleared transmission corridor (the **cranking path**) directly to the auxiliary bus of a large non-black-start coal or combined-cycle plant.
3. **Thermal plant cranking and incremental load pickup.** Once the thermal station's auxiliary motors are running, operators pick up small radial distribution load blocks (typically $2\%$ to $5\%$ of island generation capacity per step) to stabilize the black-start unit's governor and keep boiler steam flow steady as the thermal unit ramps up.
4. **Island synchronization and grid re-integration.** Adjacent power islands are joined across a tie breaker equipped with a **synchroscope** and sync-check relay only when four conditions match within tight tolerances: **voltage magnitude** ($\Delta V \le 5\%$), **frequency** ($\Delta f \le 0.1\text{ Hz}$), **phase angle** ($\Delta \theta \le 10^\circ$), and **identical phase sequence**.

### 4.3 Physical hazards during restoration

Three electrical and thermal phenomena threaten an island during restoration:
- **Ferranti overvoltage and generator self-excitation.** Energizing a long, unloaded $230\text{ kV}$ or $500\text{ kV}$ transmission line (from [[Power transmission & distribution]]) injects large capacitive charging MVARs into the small black-start generator, raising receiving-end voltage sharply and forcing the generator into deep leading power factor where it can lose excitation stability. Operators mitigate this by switching in shunt reactors, holding generator terminal voltage at $0.90\text{ to }0.95\text{ pu}$, and energizing shorter lower-voltage paths first.
- **Cold Load Pickup (CLPU).** When power returns after an outage of more than 15 to 30 minutes, thermostatic loads (air conditioners, refrigerators, water heaters) have all lost their natural duty-cycle diversity and start simultaneously alongside motor locked-rotor inrush currents. Initial feeder demand spikes to **$1.5\times$ to $2.5\times$** its pre-blackout nominal value before decaying over several minutes.
- **Under-frequency trip from oversized load blocks.** Because a restoration island has very low total inertia $H_{\text{sys}}S_{\text{sys}}$ and limited governor stiffness, closing a single large feeder causes a sharp frequency dip that can trip the black-start unit's own under-frequency protection and force the entire sequence back to zero.

> [!example] Worked Example 4. Black-Start Cranking Power and Safe Cold Load Pickup Block
> A $300\text{ MW}$ coal-fired steam unit requires an auxiliary power fraction $f_{\text{aux}} = 0.075$ to crank its boiler feed pumps, draft fans, and pulverizers during restoration. A $40\text{ MW}$ black-start hydro unit ($60\text{ Hz}$, operating on $5\%$ governor droop) energizes the cranking path and supplies the coal plant auxiliaries at an initial island frequency of $60.2\text{ Hz}$.
> Operators must pick up a radial distribution feeder whose Cold Load Pickup (CLPU) multiplier is $1.60$ without allowing island frequency to drop below $59.0\text{ Hz}$ or exceeding the hydro unit's $40\text{ MW}$ rating. Find the coal plant cranking load, the maximum safe active power step, and the maximum nominal (pre-blackout) feeder load that can be closed in one step.
>
> **Basis.** Neglect transmission line losses on the short cranking path and neglect load damping (conservative restoration sizing).
>
> **Step 1. Coal plant auxiliary cranking power and remaining hydro headroom**
> $$P_{\text{aux}} = f_{\text{aux}}\,P_{\text{coal,rated}} = (0.075)(300\text{ MW}) = 22.50\text{ MW}$$
> $$P_{\text{headroom}} = P_{\text{hydro,rated}} - P_{\text{aux}} = 40.00 - 22.50 = 17.50\text{ MW}$$
>
> **Step 2. Hydro unit governor stiffness and frequency-limited power step**
> $$\beta_{\text{hydro}} = \frac{P_{\text{hydro,rated}}}{R\,f_0} = \frac{40\text{ MW}}{(0.05)(60\text{ Hz})} = 13.3333\text{ MW/Hz}$$
> $$\Delta f_{\text{allow}} = 60.2 - 59.0 = 1.2\text{ Hz}$$
> $$\Delta P_{\text{freq}} = \beta_{\text{hydro}}\,\Delta f_{\text{allow}} = (13.3333\text{ MW/Hz})(1.2\text{ Hz}) = 16.00\text{ MW}$$
>
> **Step 3. Governing step limit and maximum nominal feeder block**
> Comparing headroom ($17.50\text{ MW}$) against the frequency-drop limit ($16.00\text{ MW}$), the frequency constraint governs: $\Delta P_{\text{step,max}} = 16.00\text{ MW}$.
> Dividing by the CLPU multiplier converts this peak inrush step into nominal pre-blackout feeder load:
> $$P_{\text{feeder,nom}} = \frac{\Delta P_{\text{step,max}}}{\text{CLPU}} = \frac{16.00\text{ MW}}{1.60} = 10.00\text{ MW}$$
>
> > [!success] Answer
> > Coal cranking load $P_{\text{aux}} = 22.50\text{ MW}$; governing power step $= 16.00\text{ MW}$; maximum nominal feeder block $= 10.00\text{ MW}$.

## 5. Economic dispatch and equal incremental cost

### 5.1 From plant economics to short-run fuel cost curves

In [[Power Plant Economics]], total generation cost is split into annual fixed charges (capital recovery, depreciation, insurance, permanent staff) and variable operating costs dominated by fuel. Once power plants are built and synchronized to the grid, fixed capital charges are **sunk** for the current hour: whether a coal unit generates $100\text{ MW}$ or $150\text{ MW}$ during the next 15 minutes does not change its loan amortization. Real-time **Economic Dispatch (ED)** therefore allocates total system load $P_D$ among the $n$ online generators strictly to minimize total hourly fuel cost $F_T$ *(Wood & Wollenberg Ch. 3, pp. 39-55; Saadat Ch. 7, pp. 265-278)*.

A thermal unit's heat-input curve $H_i(P_i)$ (in $\text{GJ/h}$ or $\text{MBtu/h}$) bends slightly upward at high load because turbine throttling losses, flue-gas exit temperature, and boiler auxiliary power rise faster than output. Multiplying $H_i(P_i)$ by fuel price yields a smooth quadratic **input-output fuel cost function** (in $\text{PHP/h}$ or $\text{\$/h}$):

$$F_i(P_i) = a_i + b_i P_i + c_i P_i^2$$

where $a_i$ ($\text{PHP/h}$) is the no-load fuel cost needed to keep the boiler hot and spinning at zero net export, $b_i$ ($\text{PHP/MWh}$) is the linear fuel slope, and $c_i > 0$ ($\text{PHP/MW}^2\cdot\text{h}$) captures the rising heat-rate curvature. Differentiating with respect to output $P_i$ gives the **incremental fuel cost (IC)**, the cost of generating one additional MWh from unit $i$:

$$\text{IC}_i = \frac{dF_i}{dP_i} = b_i + 2 c_i P_i \quad (\text{PHP/MWh})$$

### 5.2 Equal incremental cost criterion and generator limits

Suppose $n$ online units supply total demand $P_D$ with negligible transmission losses ($\sum_{i=1}^n P_i = P_D$). If Unit 1 has an incremental cost of $\text{PHP }3800/\text{MWh}$ while Unit 2 has an incremental cost of $\text{PHP }4400/\text{MWh}$, shifting $1\text{ MW}$ from Unit 2 to Unit 1 saves $\text{PHP }600/\text{h}$ immediately without changing total generation. Fuel savings remain possible until every unconstrained unit operates at the **exact same incremental cost** $\lambda$.

Formally, minimizing total cost $F_T = \sum_{i=1}^n F_i(P_i)$ via the Lagrangian $\mathcal{L} = \sum_{i=1}^n F_i(P_i) + \lambda\left(P_D - \sum_{i=1}^n P_i\right)$ yields the **Equal Incremental Cost Criterion**:

$$\frac{\partial \mathcal{L}}{\partial P_i} = 0 \implies \frac{dF_i}{dP_i} = b_i + 2 c_i P_i = \lambda \quad \text{for all } i = 1, \dots, n$$

Solving each equation for $P_i = \frac{\lambda - b_i}{2 c_i}$ and substituting into $\sum P_i = P_D$ gives a direct closed-form formula for the system incremental cost $\lambda$ (the shadow price of energy):

$$\lambda = \frac{P_D + \sum_{i=1}^n \dfrac{b_i}{2 c_i}}{\sum_{i=1}^n \dfrac{1}{2 c_i}}$$

Every physical generator has a minimum stable load $P_{i,\min}$ (boiler flame stability or steam-turbine vibration floor) and a maximum continuous rating $P_{i,\max}$. Under the **Karush-Kuhn-Tucker (KKT)** optimality conditions *(Wood & Wollenberg Ch. 3, pp. 48-53)*:
- If an unconstrained solution pushes unit $k$ above $P_{k,\max}$, **clamp** $P_k = P_{k,\max}$ (where $\text{IC}_k \le \lambda$).
- If it pushes unit $k$ below $P_{k,\min}$, **clamp** $P_k = P_{k,\min}$ (where $\text{IC}_k \ge \lambda$).
- Subtract all clamped outputs from $P_D$ and recompute $\lambda$ across the remaining unconstrained units.

![[gsd-05-economic-dispatch-lambda.webp|480]]
*Incremental fuel cost lines for three thermal units supplying 360 MW. Clamping Unit 1 at its 150 MW upper limit forces the system shadow price $\lambda^*$ upward from PHP 4,313.51/MWh to PHP 4,527.27/MWh so Units 2 and 3 pick up the remaining 210 MW. Data from Worked Example 5.*

> [!tip] Quick fact
> The fixed no-load constant $a_i$ drops out of the derivative $dF_i/dP_i = b_i + 2c_i P_i$, so **$a_i$ never affects how online units split the load** in economic dispatch. However, $a_i$ still counts in total hourly cost $F_T$ and strongly influences **unit commitment** (whether to keep a unit online or shut it down).

> [!example] Worked Example 5. Lossless Three-Unit Economic Dispatch With Capacity Limits
> Three synchronized thermal units supply a total demand $P_D = 360\text{ MW}$ with fuel cost functions in $\text{PHP/h}$ ($P_i$ in $\text{MW}$):
> - Unit 1 (Coal): $F_1 = 45{,}000 + 2800 P_1 + 4.0 P_1^2$, limits $50 \le P_1 \le 150\text{ MW}$
> - Unit 2 (CCGT): $F_2 = 38{,}000 + 3200 P_2 + 5.0 P_2^2$, limits $40 \le P_2 \le 200\text{ MW}$
> - Unit 3 (Oil): $F_3 = 30{,}000 + 3600 P_3 + 6.0 P_3^2$, limits $30 \le P_3 \le 120\text{ MW}$
>
> Find the optimal dispatch $(P_1^*, P_2^*, P_3^*)$, the system incremental cost $\lambda^*$, the total hourly fuel cost $F_T^*$, and the hourly savings compared with naive equal loading ($120\text{ MW}$ per unit).
>
> **Basis.** Neglect transmission losses; apply Lagrange equal incremental cost and clamp any violating unit.
>
> **Step 1. Incremental cost expressions**
> $$\frac{dF_1}{dP_1} = 2800 + 8 P_1, \qquad \frac{dF_2}{dP_2} = 3200 + 10 P_2, \qquad \frac{dF_3}{dP_3} = 3600 + 12 P_3$$
>
> **Step 2. Unconstrained $\lambda$ and trial outputs**
> $$\sum \frac{1}{2c_i} = \frac{1}{8} + \frac{1}{10} + \frac{1}{12} = 0.125 + 0.100 + 0.083333 = 0.308333\text{ MW}^2\cdot\text{h/PHP}$$
> $$\sum \frac{b_i}{2c_i} = \frac{2800}{8} + \frac{3200}{10} + \frac{3600}{12} = 350 + 320 + 300 = 970.0\text{ MW}$$
> $$\lambda_{\text{unc}} = \frac{360 + 970}{0.308333} = 4313.51\text{ PHP/MWh}$$
> $$P_1 = \frac{4313.51 - 2800}{8} = 189.19\text{ MW} > 150\text{ MW} \quad (\text{VIOLATES } P_{1,\max})$$
>
> **Step 3. Clamp Unit 1 and re-solve for Units 2 and 3**
> Set $P_1^* = 150.00\text{ MW}$. Remaining demand for Units 2 and 3 is $P_{D,\text{rem}} = 360 - 150 = 210\text{ MW}$.
> $$\lambda^* = \frac{210 + (320 + 300)}{0.100 + 0.083333} = \frac{830}{0.183333} = 4527.27\text{ PHP/MWh}$$
> $$P_2^* = \frac{4527.27 - 3200}{10} = 132.73\text{ MW} \in [40, 200]$$
> $$P_3^* = \frac{4527.27 - 3600}{12} = 77.27\text{ MW} \in [30, 120]$$
> KKT check on clamped Unit 1: $\text{IC}_1(150) = 2800 + 8(150) = 4000\text{ PHP/MWh} \le 4527.27\text{ PHP/MWh}$ (valid).
>
> **Step 4. Total optimal hourly cost vs. equal loading**
> $$F_1(150) = 45{,}000 + 2800(150) + 4(150)^2 = 555{,}000.00\text{ PHP/h}$$
> $$F_2(132.73) = 38{,}000 + 3200(132.7273) + 5(132.7273)^2 = 550{,}809.92\text{ PHP/h}$$
> $$F_3(77.27) = 30{,}000 + 3600(77.2727) + 6(77.2727)^2 = 344{,}008.26\text{ PHP/h}$$
> $$F_T^* = 555{,}000.00 + 550{,}809.92 + 344{,}008.26 = 1{,}449{,}818.18\text{ PHP/h}$$
> Under equal loading ($120\text{ MW}$ each), $F_{T,\text{eq}} = 438{,}600 + 494{,}000 + 548{,}400 = 1{,}481{,}000.00\text{ PHP/h}$.
> $$\text{Hourly savings} = 1{,}481{,}000.00 - 1{,}449{,}818.18 = 31{,}181.82\text{ PHP/h} \approx 748{,}364\text{ PHP/day}$$
>
> > [!success] Answer
> > $P_1^* = 150.00\text{ MW}$ (clamped), $P_2^* = 132.73\text{ MW}$, $P_3^* = 77.27\text{ MW}$; $\lambda^* = 4527.27\text{ PHP/MWh}$; $F_T^* = 1{,}449{,}818.18\text{ PHP/h}$ (saving $\text{PHP }31{,}181.82/\text{h}$ over equal loading).

### 5.3 Transmission losses and penalty factors

A coal plant located 250 km from Manila may burn cheaper fuel per MWh at its generator terminals than a natural-gas plant inside the load center, yet delivering an extra megawatt from the remote plant incurs heavier $I^2R$ transmission line losses (derived in [[Power transmission & distribution]]). To account for network losses in economic dispatch, total transmission loss $P_L$ is expressed using **Kron's $B$-coefficient formula**:

$$P_L = \sum_{i=1}^{n} \sum_{j=1}^{n} P_i B_{ij} P_j$$

For two independent radial plants feeding a load center ($B_{12} = 0$), this simplifies to $P_L = B_{11}P_1^2 + B_{22}P_2^2$. Updating the power-balance constraint to $\sum P_i = P_D + P_L$ in the Lagrangian gives the **coordination equation** *(Saadat Ch. 7, pp. 285-298; Wood & Wollenberg Ch. 3, pp. 62-75)*.

$$L_i\,\frac{dF_i}{dP_i} = \lambda, \qquad L_i = \frac{1}{1 - \dfrac{\partial P_L}{\partial P_i}}$$

where $\frac{\partial P_L}{\partial P_i}$ is the **incremental transmission loss (ITL)** of plant $i$ and $L_i$ is its **penalty factor**. Because $\frac{\partial P_L}{\partial P_i} > 0$ for a remote plant exporting toward the load, its penalty factor exceeds unity ($L_i > 1$), effectively inflating its incremental fuel cost so the dispatcher shifts some load to the closer plant.

> [!example] Worked Example 6. Two-Plant Economic Dispatch With Transmission Losses
> A remote coal plant (Plant 1) and a local combined-cycle plant (Plant 2) have incremental fuel costs in $\text{\$/MWh}$ ($P_i$ in $\text{MW}$):
> $$\frac{dF_1}{dP_1} = 20 + 0.08 P_1, \qquad \frac{dF_2}{dP_2} = 24 + 0.10 P_2$$
> Total transmission network loss is $P_L = 0.0004 P_1^2 + 0.0001 P_2^2\text{ MW}$. For a system marginal cost $\lambda = 36.00\text{ \$/MWh}$, find each plant's optimal generation ($P_1, P_2$), incremental transmission loss ($\text{ITL}_1, \text{ITL}_2$), penalty factor ($L_1, L_2$), total transmission loss $P_L$, and net delivered load $P_D$.
>
> **Basis.** Apply the coordination equation $L_i(dF_i/dP_i) = \lambda$ with $B_{12} = 0$.
>
> **Step 1. Solve the coordination equation for $P_1$ and $P_2$**
> For a diagonal loss matrix ($P_L = B_{11}P_1^2 + B_{22}P_2^2$), $\frac{\partial P_L}{\partial P_i} = 2 B_{ii} P_i$, so:
> $$\frac{b_i + 2 c_i P_i}{1 - 2 B_{ii} P_i} = \lambda \implies P_i = \frac{\lambda - b_i}{2 c_i + 2 \lambda B_{ii}}$$
> $$P_1 = \frac{36.00 - 20.00}{0.08 + 2(36.00)(0.0004)} = \frac{16.00}{0.08 + 0.0288} = \frac{16.00}{0.1088} = 147.06\text{ MW}$$
> $$P_2 = \frac{36.00 - 24.00}{0.10 + 2(36.00)(0.0001)} = \frac{12.00}{0.10 + 0.0072} = \frac{12.00}{0.1072} = 111.94\text{ MW}$$
>
> **Step 2. Incremental transmission losses and penalty factors**
> $$\text{ITL}_1 = 2(0.0004)(147.06) = 0.11765 \implies L_1 = \frac{1}{1 - 0.11765} = 1.1333$$
> $$\text{ITL}_2 = 2(0.0001)(111.94) = 0.02239 \implies L_2 = \frac{1}{1 - 0.02239} = 1.0229$$
> Verification: Plant 1 has $\text{IC}_1 = 20 + 0.08(147.06) = 31.76\text{ \$/MWh}$, and $L_1 \text{IC}_1 = (1.1333)(31.76) = 36.00\text{ \$/MWh}$. Plant 2 has $\text{IC}_2 = 35.19\text{ \$/MWh}$, and $L_2 \text{IC}_2 = (1.0229)(35.19) = 36.00\text{ \$/MWh}$.
>
> **Step 3. Total transmission loss and net load supplied**
> $$P_L = 0.0004(147.06)^2 + 0.0001(111.94)^2 = 8.65 + 1.25 = 9.90\text{ MW}$$
> $$P_D = P_1 + P_2 - P_L = 147.06 + 111.94 - 9.90 = 249.10\text{ MW}$$
>
> > [!success] Answer
> > $P_1 = 147.06\text{ MW}$ ($L_1 = 1.1333$), $P_2 = 111.94\text{ MW}$ ($L_2 = 1.0229$); $P_L = 9.90\text{ MW}$; net load $P_D = 249.10\text{ MW}$.

## 6. Unit commitment and wholesale electricity markets

### 6.1 Unit Commitment vs. Economic Dispatch

Economic Dispatch assumes the list of synchronized generators is already fixed and solves a single-instant allocation problem. **Unit Commitment (UC)** solves the harder multi-hour scheduling problem (24 to 168 hours ahead): deciding *which* thermal units to start up, synchronize, or shut down at each hour to minimize total fuel plus start-up cost while maintaining required spinning reserve *(Wood & Wollenberg Ch. 4, pp. 118-138)*.

Large thermal plants cannot cycle on and off like light switches because steep metal temperature gradients crack turbine rotors and boiler headers. Unit commitment therefore enforces four physical plant constraints:
- **Minimum Up Time (MUT):** Once a coal or steam unit is synchronized, it must stay online for a minimum duration (often 8 to 24 hours) before shutting down.
- **Minimum Down Time (MDT):** Once shut down, the boiler and casing must cool safely (often 6 to 12 hours) before restarting.
- **Ramp-rate limits (MW/min):** Maximum rate at which a unit can raise or lower output (roughly $1\text{ to }3\%/\text{min}$ for coal steam, $5\text{ to }10\%/\text{min}$ for combined-cycle gas, and up to $50\text{ to }100\%/\text{min}$ for hydro).
- **Start-up cost:** Cold start (boiler at ambient temperature) burns far more start-up fuel and takes 8 to 14 hours, whereas a hot start (boiler still pressurized after a brief outage) costs much less and synchronizes in 1 to 3 hours.

### 6.2 Merit-order stack and WESM Locational Marginal Pricing

In competitive wholesale electricity markets such as the Philippines' **Wholesale Electricity Spot Market (WESM)**, generators submit offer curves reflecting their short-run marginal costs for every **5-minute Real-Time Dispatch (RTD)** interval. The market operator stacks all available capacity from lowest to highest marginal cost to form the **merit-order supply curve**:

![[gsd-06-merit-order-dispatch-stack.webp|480]]
*Illustrative merit-order generation stack showing how short-run marginal cost rises from renewable VRE and hydro through coal and combined-cycle gas to peaking diesel/GT units, setting the uniform System Marginal Price (SMP) at the clearing demand.*

In a uniform-price auction, every cleared generator receives the **System Marginal Price (SMP)** set by the last (most expensive) MW needed to meet demand. When transmission losses and line thermal congestion are included via Security-Constrained Economic Dispatch (SCED), the price varies by transmission substation and becomes the **Locational Marginal Price (LMP)**:

$$\text{LMP}_k = \lambda_{\text{energy}} + \lambda_{\text{loss},k} + \lambda_{\text{congestion},k}$$

where $\lambda_{\text{energy}}$ is the reference bus marginal energy cost, $\lambda_{\text{loss},k}$ reflects the penalty factor $L_k$ from Section 5.3, and $\lambda_{\text{congestion},k}$ reflects any binding transmission line thermal limit.

> [!tip] Quick fact
> Adding zero-marginal-cost solar PV and wind pushes the merit-order stack to the right and lowers daytime wholesale LMP (the **merit-order effect**). At sunset, however, rapid solar drop-off creates a steep evening net-load ramp (the **duck curve**) that requires fast-ramping combined-cycle, hydro, or battery units and raises ancillary-service reserve value.

## 7. Self-checks

> [!question]- 1. Why does replacing 500 MW of coal steam generation with 500 MW of grid-following solar PV worsen initial RoCoF even if total online MW capacity is unchanged?
> > [!success]- Answer
> > Coal steam units store large rotational kinetic energy ($H \approx 4\text{ to }7\text{ s}$), whereas standard grid-following solar PV inverters have $H = 0\text{ s}$ of physical rotational inertia. Removing coal units shrinks total system kinetic energy $E_{k,\text{total}}$ in the denominator of $\text{RoCoF} = f_0 \Delta P / (2 E_{k,\text{total}})$, so the same generator trip produces a steeper initial frequency drop.

> [!question]- 2. Two generators operate in parallel at 60 Hz. Unit A is rated 200 MW with 4% droop; Unit B is rated 200 MW with 5% droop. Which unit picks up more MW after a sudden load increase, and by what ratio?
> > [!success]- Answer
> > Unit A picks up more load because its droop $R$ is smaller (stiffer governor). Since $\beta_i = P_{\text{rated},i}/(R_i f_0)$ and ratings are equal, the pickup ratio is $\Delta P_A / \Delta P_B = R_B / R_A = 5 / 4 = 1.25$ (Unit A takes $55.6\%$ of the step, Unit B takes $44.4\%$).

> [!question]- 3. Why can two parallel synchronous generators NOT both operate in isochronous (0% droop) mode on the same bus?
> > [!success]- Answer
> > Any infinitesimal calibration difference between their speed sensors makes one governor perceive the frequency as too low (opening its valve continuously) and the other perceive it as too high (closing its valve continuously) until one hits maximum output and the other trips on reverse power.

> [!question]- 4. In a two-area interconnected grid, Area A exports 50 MW more than scheduled while frequency drops by 0.25 Hz. If Area A's bias is $B_A = 200\text{ MW/Hz}$, should Area A's AGC raise or lower its generation?
> > [!success]- Answer
> > $\text{ACE}_A = (+50) + (200)(-0.25) = 0\text{ MW}$. Area A's AGC should take **no action**; the deficit occurred in the neighboring area, and Area A is simply providing temporary primary governor support over the tie line.

> [!question]- 5. During a black-start restoration, why must operators open distribution feeder breakers before energizing a long 230 kV cranking path, and what voltage hazard appears on that unloaded line?
> > [!success]- Answer
> > Distribution breakers must be open so the small black-start unit is not immediately overloaded and tripped by cold load pickup inrush. Energizing a long, unloaded 230 kV line creates **Ferranti overvoltage** (receiving-end voltage rises above sending-end voltage due to line charging capacitance), which can push the black-start generator into unstable leading power factor unless shunt reactors or reduced terminal voltage are used.

> [!question]- 6. In lossless economic dispatch, Unit 1 has $F_1 = 50{,}000 + 2000 P_1 + 5 P_1^2$ and Unit 2 has $F_2 = 10{,}000 + 2000 P_2 + 5 P_2^2$. Which unit gets dispatched higher?
> > [!success]- Answer
> > Both units receive the **exact same MW output**. Their fixed no-load costs ($50{,}000$ vs. $10{,}000$) vanish when taking the derivative $dF_i/dP_i = 2000 + 10 P_i$, so their incremental cost curves are identical.

> [!question]- 7. A remote coal plant has incremental fuel cost $\text{PHP }3000/\text{MWh}$ and incremental transmission loss $\text{ITL} = 0.15$. What is its effective delivered marginal cost at the load center?
> > [!success]- Answer
> > Penalty factor $L = 1/(1 - 0.15) = 1.1765$. Effective delivered marginal cost is $L \times \text{IC} = 1.1765 \times 3000 = \text{PHP }3529.41/\text{MWh}$.

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: System inertia $H_{\text{sys}}$ and initial RoCoF
- **Spot it:** Multiple generators listed with MVA ratings and $H$ constants (in seconds), followed by a sudden MW trip $\Delta P$.
- **3-Minute Steps:**
  1. Sum kinetic energy: $E_{k,\text{total}} = \sum H_i S_i$ (in $\text{MJ}$).
  2. Sum ratings: $S_{\text{sys}} = \sum S_i$ (in $\text{MVA}$); compute $H_{\text{sys}} = E_{k,\text{total}} / S_{\text{sys}}$.
  3. Compute $\text{RoCoF} = \dfrac{f_0\,\Delta P}{2 E_{k,\text{total}}}$ (use negative $\Delta P$ for generator loss).
- **Traps & conventions:** Never take a simple unweighted average of $H_i$. Remember inverter-based PV/wind contributes $H = 0$ to the numerator while still sitting in $S_{\text{sys}}$ if included in the base.
- **Sanity check:** Typical grid $H_{\text{sys}}$ is $2.5\text{ to }6\text{ s}$; a $5\%$ generation loss gives $|\text{RoCoF}| \approx 0.25\text{ to }0.60\text{ Hz/s}$ on a $60\text{ Hz}$ grid.

### Pattern 2: Parallel governor droop and load sharing
- **Spot it:** Two or more units with MW ratings and percent droops ($4\%$, $5\%$) facing a load step $\Delta P_L$, optionally with load damping $D$.
- **3-Minute Steps:**
  1. Convert each unit to stiffness in $\text{MW/Hz}$: $\beta_i = P_{\text{rated},i} / (R_i f_0)$ (with $R_i$ in decimal, e.g., $0.05$).
  2. If load damping $D$ is given, compute $D_{\text{MW/Hz}} = D (P_{L0} / f_0)$.
  3. Compute $\Delta f = -\Delta P_L / (\sum \beta_i + D_{\text{MW/Hz}})$ and $f_{\text{new}} = f_0 + \Delta f$.
  4. Compute each unit's pickup $\Delta P_i = -\beta_i \Delta f$ and verify $P_{i,0} + \Delta P_i \le P_{\text{rated},i}$.
- **Traps & conventions:** If a unit hits its rated ceiling $P_{\text{rated},i}$, clamp it at max, subtract its available headroom from $\Delta P_L$, and re-solve $\Delta f$ with the remaining units.
- **Sanity check:** Unit with smaller droop $R$ takes a larger percentage of its own rating; all $\Delta P_i$ plus load relief must sum exactly to $\Delta P_L$.

### Pattern 3: Two-area AGC Area Control Error (ACE)
- **Spot it:** Scheduled vs. actual tie-line MW flow, frequency deviation $\Delta f$, and area bias $B$ ($\text{MW/Hz}$ or $\text{MW/0.1 Hz}$).
- **3-Minute Steps:**
  1. Check units of $B$: if given in $\text{MW/0.1 Hz}$, multiply by $10$ to get $\text{MW/Hz}$.
  2. Compute $\Delta P_{\text{tie}} = P_{\text{act}} - P_{\text{sched}}$ (positive = excess export out of area).
  3. Compute $\text{ACE} = \Delta P_{\text{tie}} + B\,\Delta f$.
- **Traps & conventions:** Sign errors on tie-line flow are the number-one mistake. Keep export positive and import negative consistently.
- **Sanity check:** For a single-area event with $B = \beta$, the healthy area yields $\text{ACE} \approx 0$ and the faulted area yields $\text{ACE} = -\Delta P_{\text{lost}}$.

### Pattern 4: Black-start auxiliary cranking and CLPU feeder sizing
- **Spot it:** Thermal plant auxiliary fraction $f_{\text{aux}}$, black-start unit rating and droop, minimum allowed island frequency $f_{\min}$, and Cold Load Pickup factor.
- **3-Minute Steps:**
  1. Compute cranking load $P_{\text{aux}} = f_{\text{aux}} P_{\text{thermal}}$ and remaining black-start headroom $P_{\text{headroom}} = P_{\text{BS,rated}} - P_{\text{aux}}$.
  2. Compute frequency-limited power step $\Delta P_{\text{freq}} = \beta_{\text{BS}} (f_{\text{init}} - f_{\min})$.
  3. Take the smaller limit $\Delta P_{\text{step}} = \min(P_{\text{headroom}}, \Delta P_{\text{freq}})$, then divide by CLPU to get nominal feeder MW.
- **Traps & conventions:** Never multiply nominal load by CLPU in the wrong direction; CLPU $> 1$ *reduces* the allowable nominal pre-blackout feeder size.
- **Sanity check:** Nominal feeder block is always smaller than both remaining generator headroom and the raw droop power step.

### Pattern 5: Economic dispatch (lossless with limits, or lossy with $B$-coefficients)
- **Spot it:** Quadratic cost functions $F_i = a_i + b_i P_i + c_i P_i^2$ (or linear $\text{IC}_i = b_i + 2c_i P_i$), total load $P_D$, min/max MW limits, or loss formula $P_L = \sum B_{ii} P_i^2$.
- **3-Minute Steps:**
  1. Differentiate carefully: $\text{IC}_i = b_i + 2 c_i P_i$ (do not forget the factor of $2$).
  2. Lossless: compute $\lambda = \frac{P_D + \sum b_i/(2c_i)}{\sum 1/(2c_i)}$, then $P_i = (\lambda - b_i)/(2c_i)$.
  3. Check every unit against $[P_{i,\min}, P_{i,\max}]$. Clamp any violator, subtract from $P_D$, and repeat Step 2 for remaining units.
  4. Lossy (diagonal $B_{ii}$, given $\lambda$): compute $P_i = \frac{\lambda - b_i}{2c_i + 2\lambda B_{ii}}$, then $L_i = 1/(1 - 2B_{ii}P_i)$, $P_L = \sum B_{ii}P_i^2$, and $P_D = \sum P_i - P_L$.
- **Traps & conventions:** Always verify whether the problem gives $F_i(P_i)$ (must differentiate) or already gives $dF_i/dP_i$ (do not differentiate a second time).
- **Sanity check:** Clamping a cheap unit at $P_{\max}$ always *raises* $\lambda$; clamping an expensive unit at $P_{\min}$ always *lowers* $\lambda$.

## Appendix A. Formula Sheet

### Rotor dynamics and transient stability

| Quantity | Formula | Units / Notes |
|---|---|---|
| Stored kinetic energy | $E_k = \frac{1}{2}J\omega_{sm}^2 = H S_{\text{rated}}$ | $\text{MJ}$ ($1\text{ MVA}\cdot\text{s} = 1\text{ MJ}$) |
| System equivalent inertia | $H_{\text{sys}} = \dfrac{\sum H_i S_i}{\sum S_i}$ | $\text{s}$ (weighted on total MVA base) |
| Swing equation (pu) | $\dfrac{H}{\pi f_0}\dfrac{d^2\delta}{dt^2} = P_m - P_e$ | $\delta$ in $\text{rad}$, $P$ in $\text{pu}$ |
| Initial RoCoF | $\dfrac{df}{dt} = \dfrac{f_0\,\Delta P}{2 H_{\text{sys}} S_{\text{sys}}} = \dfrac{f_0\,\Delta P}{2 E_{k,\text{total}}}$ | $\text{Hz/s}$ ($\Delta P < 0$ for gen loss) |
| Power-angle transfer | $P_e(\delta) = \dfrac{E' V}{X_{\text{eq}}}\sin\delta = P_{\max}\sin\delta$ | $\text{pu}$ or $\text{MW}$ |
| Critical clearing angle (terminal fault, same $P_{\max}$) | $\cos\delta_{\text{cr}} = \cos\delta_{\max} + \dfrac{P_m}{P_{\max}}(\delta_{\max} - \delta_0)$ | $\delta_0, \delta_{\max}$ in **radians** |

### Governor droop and restoration

| Quantity | Formula | Units / Notes |
|---|---|---|
| Speed droop (regulation) | $R = \dfrac{f_{\text{nl}} - f_{\text{fl}}}{f_0}$ | decimal (typical $0.04\text{ to }0.05$) |
| Unit governor stiffness | $\beta_i = \dfrac{P_{\text{rated},i}}{R_i\,f_0}$ | $\text{MW/Hz}$ |
| Load damping (MW/Hz) | $D_{\text{MW/Hz}} = D\,\dfrac{P_{L0}}{f_0}$ | $D \approx 1.0\text{ to }2.0\text{ pu/pu}$ |
| Steady frequency deviation | $\Delta f = -\dfrac{\Delta P_L}{\sum \beta_i + D_{\text{MW/Hz}}}$ | $\text{Hz}$ |
| Unit load pickup | $\Delta P_i = -\beta_i\,\Delta f$ | $\text{MW}$ |
| Area Control Error (ACE) | $\text{ACE}_i = (P_{\text{tie,act},i} - P_{\text{tie,sched},i}) + B_i(f_{\text{act}} - f_0)$ | $\text{MW}$ (export positive) |
| PGC Secondary Reserve | $\text{SRAS} \ge 0.04\,P_{\text{forecast}}$ | $\text{MW}$ (ERC AS Rules) |
| Max nominal black-start feeder | $P_{\text{feeder,nom}} = \dfrac{\min(P_{\text{headroom}},\,\beta_{\text{BS}}\Delta f_{\text{allow}})}{\text{CLPU}}$ | $\text{MW}$ ($\text{CLPU} \approx 1.5\text{ to }2.5$) |

### Economic dispatch and wholesale pricing

| Quantity | Formula | Units / Notes |
|---|---|---|
| Quadratic fuel cost | $F_i(P_i) = a_i + b_i P_i + c_i P_i^2$ | $\text{PHP/h}$ or $\text{\$/h}$ |
| Incremental fuel cost | $\text{IC}_i = \dfrac{dF_i}{dP_i} = b_i + 2 c_i P_i$ | $\text{PHP/MWh}$ or $\text{\$/MWh}$ |
| Lossless system $\lambda$ | $\lambda = \dfrac{P_D + \sum b_i/(2c_i)}{\sum 1/(2c_i)}$ | Unconstrained online units |
| Kron loss formula | $P_L = \sum_i \sum_j P_i B_{ij} P_j$ | $\text{MW}$ ($B_{ij}$ in $\text{MW}^{-1}$) |
| Penalty factor | $L_i = \dfrac{1}{1 - \partial P_L / \partial P_i}$ | Dimensionless ($L_i > 1$ for losses) |
| Lossy coordination equation | $L_i \dfrac{dF_i}{dP_i} = \lambda$ | Optimal dispatch with losses |
| Locational Marginal Price | $\text{LMP}_k = \lambda_{\text{energy}} + \lambda_{\text{loss},k} + \lambda_{\text{congestion},k}$ | $\text{PHP/MWh}$ (WESM 5-min RTD) |

## Appendix B. Board Traps

1. **Degrees instead of radians in the equal-area criterion.** Inside $\cos\delta_{\text{cr}} = \cos\delta_{\max} + (P_m/P_{\max})(\delta_{\max} - \delta_0)$, the difference $(\delta_{\max} - \delta_0)$ comes from integrating $\int P_m\,d\delta$ and **must be in radians**. Substituting degrees produces $|\cos\delta_{\text{cr}}| > 1$.
2. **Unweighted averaging of inertia constants.** Never average $H_1$ and $H_2$ directly when machines have different MVA ratings; always compute $H_{\text{sys}} = \sum(H_i S_i)/\sum S_i$.
3. **Confusing percent droop $R$ with Hz/MW slope.** A $5\%$ droop does not mean $5\text{ Hz/MW}$; it means $0.05 \times 60 = 3.0\text{ Hz}$ across the unit's entire rated MW range, so $\beta_i = P_{\text{rated},i}/(R_i f_0)$.
4. **Assuming larger droop takes more load.** The opposite is true: a *smaller* droop $R$ means a stiffer governor that picks up *more* MW per Hz of frequency drop.
5. **Forgetting to check generator headroom after droop sharing.** If $\Delta P_i$ pushes a unit past $P_{\text{rated},i}$, its governor valve hits the mechanical stop and can contribute no further; the remaining units must absorb the rest at a lower frequency.
6. **Mixing MW/0.1 Hz and MW/Hz in ACE.** SCADA and NERC/PGC tables often specify frequency bias $B$ in $\text{MW/0.1 Hz}$. Multiply by $10$ before multiplying by $\Delta f$ in Hz.
7. **Reversing tie-line export/import signs in ACE.** Standard convention takes net export out of an area as positive. If Area B imports $72\text{ MW}$ extra, $\Delta P_{\text{tie},B} = -72\text{ MW}$, not $+72\text{ MW}$.
8. **Assuming a large coal or CCGT plant can black-start itself.** Steam plants need $5\%$ to $10\%$ auxiliary power ($f_{\text{aux}}$) just to run feed pumps and draft fans before lighting the boiler.
9. **Forgetting Cold Load Pickup (CLPU) during restoration.** Closing a $10\text{ MW}$ nominal feeder after a 30-minute blackout draws $15\text{ to }25\text{ MW}$ initially because thermostatic diversity is gone.
10. **Dropping the factor of $2$ when differentiating $c_i P_i^2$.** The derivative of $F_i = a_i + b_i P_i + c_i P_i^2$ is $b_i + 2c_i P_i$, not $b_i + c_i P_i$. Equally, do not differentiate again if the problem already states $dF_i/dP_i$.
11. **Including fixed no-load cost $a_i$ in economic dispatch.** Fixed no-load cost $a_i$ affects total hourly cost $F_T$ and unit commitment, never the equal incremental cost split of already-online units.
12. **Inverting the penalty factor $L_i$.** Transmission losses *increase* the effective marginal cost of a remote plant, so $L_i = 1/(1 - \text{ITL}_i) > 1$, never $1 - \text{ITL}_i$.

## Appendix C. Source Index and Figure Specifications

### Authoritative references mapped by section

| Reference | Chapters / Sections used | Mapped pack sections |
|---|---|---|
| P. Kundur, *Power System Stability and Control* (McGraw-Hill, 1994) | Ch. 2 (stability classification), Ch. 3 (inertia & swing equation), Ch. 11 (governor droop & AGC), Ch. 13 (transient stability) | Sections 1, 2, 3, 4 |
| A. J. Wood, B. F. Wollenberg & G. B. Sheble, *Power Generation, Operation, and Control* (3rd ed., Wiley, 2013) | Ch. 3 (economic dispatch & B-coefficients), Ch. 4 (unit commitment), Ch. 9 (AGC & load-frequency control) | Sections 2, 3, 5, 6 |
| J. D. Glover, T. J. Overbye & M. S. Sarma, *Power System Analysis and Design* (6th ed., Cengage, 2017) | Ch. 11 (transient stability & equal-area criterion), Ch. 12 (power system controls) | Sections 1, 3, 4 |
| H. Saadat, *Power System Analysis* (3rd ed., PSA Publishing, 2010) | Ch. 7 (economic dispatch & penalty factors), Ch. 11 (swing equation & equal-area), Ch. 12 (AGC) | Sections 1, 5 |
| Philippine Grid Code (PGC 2016, ERC Res. No. 22, s. 2016) & ERC Revised Ancillary Services Rules | Normal frequency ($59.4\text{ to }60.6\text{ Hz}$), voltage ($\pm 5\%$), Primary/SRAS/TRAS/Black-Start rules | Sections 1, 2, 3, 4, 6 |
| NERC Standard EOP-005 | System restoration plans, cranking paths, black-start testing | Section 4 |

### Figure inventory (`Images/`)

| Figure filename | Section | Basis / content |
|---|---|---|
| `gsd-01-power-angle-equal-area.webp` | Section 1.3 | Power-angle curve $P_e(\delta) = 1.80\sin\delta$, $P_m = 0.80\text{ pu}$, shaded accelerating area $A_1$ and decelerating area $A_2$, $\delta_0 = 26.4^\circ$, $\delta_{\text{cr}} = 84.8^\circ$, $\delta_{\max} = 153.6^\circ$ (Worked Example 1) |
| `gsd-02-governor-droop-sharing.webp` | Section 2.2 | Parallel droop curves for $250\text{ MW}$ ($4\%$) and $400\text{ MW}$ ($5\%$) units sharing $+90\text{ MW}$ at $59.62\text{ Hz}$, plus speed-changer setpoint shift (Worked Example 2) |
| `gsd-03-frequency-response-timeline.webp` | Section 3.1 | Frequency trajectory $f(t)$ across inertial, primary droop, and secondary AGC windows comparing high-inertia vs. low-inertia grids against PGC $59.4\text{ Hz}$ limit |
| `gsd-04-black-start-cranking-path.webp` | Section 4.2 | Four-stage black-start restoration flow diagram from self-starting unit through cranking path and thermal plant aux bus to radial load pickup and island synchronization |
| `gsd-05-economic-dispatch-lambda.webp` | Section 5.2 | Incremental fuel cost lines for 3 thermal units supplying $360\text{ MW}$, showing Unit 1 clamping at $150\text{ MW}$ and optimal $\lambda^* = 4527.27\text{ PHP/MWh}$ (Worked Example 5) |
| `gsd-06-merit-order-dispatch-stack.webp` | Section 6.2 | Merit-order supply stack from solar/wind and hydro through coal and CCGT to peaking GT/diesel, showing off-peak vs. peak SMP |
