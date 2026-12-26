---
type: drill-set
generated: drill_to_md
drill: bosh-workplace-safety-machine-guarding
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Basic Occupational Safety and Health
semester: 4th Year - 2nd Semester
topic: "Workplace Safety, Machine Guarding, Lockout-Tagout (LOTO), and Confined Spaces"
companion: "[[Workplace Safety, Machine Guarding, Lockout-Tagout (LOTO), and Confined Spaces - Reviewer]]"
tags:
  - drill
---
# Workplace Safety, Machine Guarding, Lockout-Tagout (LOTO), and Confined Spaces - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Workplace Safety, Machine Guarding, Lockout-Tagout (LOTO), and Confined Spaces - Reviewer]].

## Formulas from memory

> [!question]- WSF1. Minimum required vertical fall clearance for a Personal Fall Arrest System (PFAS)
> $$H_{\text{clear,min}} = L_{\text{lanyard}} + L_{\text{decel}} + H_{\text{D-ring}} + SF$$ with all lengths in $\text{m}$ (or $\text{ft}$). Typical standard values ($1.80 + 1.07 + 1.50 + 0.90$) total $5.27\text{ m}$ ($17.5\text{ ft}$).

> [!question]- WSF2. Extra vertical drop caused by swing-fall geometry when anchored at horizontal offset $x$ on a lifeline of length $r$
> $$\Delta y_{\text{swing}} = r - \sqrt{r^2 - x^2}$$ with $r$ and $x$ in $\text{m}$.

> [!question]- WSF3. Portable extension ladder 4:1 setup rule: base offset $d$, inclination angle $\theta$, and minimum total length $L_{\text{total,min}}$
> $$d = \frac{H}{4}, \qquad \theta = \arctan(4) \approx 75.96^\circ, \qquad L_{\text{total,min}} = \sqrt{H^2 + d^2} + 0.9\text{ m}$$ where $H$ is the vertical height to the upper support and $0.9\text{ m}$ ($3\text{ ft}$) is the required extension above the landing.

> [!question]- WSF4. Maximum permitted barrier-guard feed-slot opening width $W_{\max}$ vs. distance $D$ to the danger line (OSHA 1910.217 Table O-10)
> $$W_{\max} = \frac{1}{4}\text{ in.} + \frac{D}{8} \qquad (1.5\text{ in.} \le D \le 31.5\text{ in.})$$ with both $D$ and $W_{\max}$ in inches (multiply by $25.4$ to convert to $\text{mm}$).

> [!question]- WSF5. Minimum safety mounting distance $D_s$ for presence-sensing devices (light curtains) and two-hand controls
> $$D_s = K(T_s + T_c + T_r + T_{bm}) + D_{pf}$$ where $K = 1.6\text{ m/s}$ ($63\text{ in./s}$) under OSHA/ANSI B11.19 or $K = 2.0\text{ m/s}$ under ISO 13855 (for $D_s \le 500\text{ mm}$), all times are in seconds, and $D_{pf}$ is the depth penetration factor.

> [!question]- WSF6. Light-curtain depth penetration factor under ANSI B11.19 ($D_{pf,\text{ANSI}}$) and ISO 13855 ($C_{\text{ISO}}$) for beam resolution $S$
> $$D_{pf,\text{ANSI}} = 3.4(S - 7\text{ mm}) \quad (S \le 64\text{ mm}), \qquad C_{\text{ISO}} = 8(S - 14\text{ mm}) \quad (14\text{ mm} < S \le 40\text{ mm})$$ with $S$ in $\text{mm}$.

> [!question]- WSF7. Electrical shock current $I$ through the human body from line voltage $V$ and body resistance $R_{\text{body}}$
> $$I = \frac{V}{R_{\text{body}}}$$ with $V$ in $\text{V}$, $R_{\text{body}}$ in $\Omega$, and $I$ in $\text{A}$ (multiply by $10^3$ for $\text{mA}$). Wet skin drops $R_{\text{body}}$ to roughly $500\text{-}1,000\ \Omega$.

> [!question]- WSF8. VFD DC-bus capacitor discharge time constant $\tau$, voltage decay $V(t)$, wait time to safe voltage $V_{\text{safe}}$, and stored electrical energy $E_{\text{elec}}$
> $$\tau = RC, \qquad V(t) = V_0 e^{-t/\tau}, \qquad t_{\text{safe}} = -\tau \ln\left(\frac{V_{\text{safe}}}{V_0}\right), \qquad t_{5\tau} = 5RC, \qquad E_{\text{elec}} = \frac{1}{2}CV_0^2$$ with $R$ in $\Omega$, $C$ in $\text{F}$, $\tau$ in $\text{s}$, and $E_{\text{elec}}$ in $\text{J}$.

> [!question]- WSF9. Isothermal stored pneumatic energy $E_{\text{pneu}}$ in a compressed-air receiver of volume $V$ at absolute pressure $P_1$
> $$E_{\text{pneu}} = P_1 V \ln\left(\frac{P_1}{P_{\text{atm}}}\right) - (P_1 - P_{\text{atm}})V$$ with $P_1$ and $P_{\text{atm}}$ in $\text{kPa abs}$, $V$ in $\text{m}^3$, and $E_{\text{pneu}}$ in $\text{kJ}$.

> [!question]- WSF10. Vapor density (specific gravity relative to air) for predicting confined-space gas stratification
> $$\text{SG}_{\text{vapor}} = \frac{M_{\text{gas}}}{28.97}$$ where $M_{\text{gas}}$ is molar mass in $\text{g/mol}$ ($\text{SG} < 1$ rises to top, $\approx 1$ stays mid-level, $> 1$ pools at bottom).

> [!question]- WSF11. Well-mixed confined-space purge concentration decay $C(t)$ and required purge time $t$ from $C_0$ to $C_{\text{target}}$
> $$C(t) = C_0 e^{-Qt/V} = C_0 e^{-N_{\text{AC}}}, \qquad t = \frac{V}{Q}\ln\left(\frac{C_0}{C_{\text{target}}}\right)$$ where $V$ is vessel volume ($\text{m}^3$), $Q$ is clean-air flow rate ($\text{m}^3/\text{min}$), and $N_{\text{AC}} = Qt/V$ is the number of air changes ($7\text{ AC}$ removes $99.9\%$).


## Problems with fresh numbers

### WSP1

A maintenance technician anchors a shock-absorbing lanyard of length 2.00 m ($L_{\text{decel}} = 1.00\text{ m}$, $H_{\text{D-ring}} = 1.50\text{ m}$, $SF = 0.90\text{ m}$) to an overhead beam 4.80 m above a concrete floor. On a second task, the technician uses a 3.60 m self-retracting lifeline (SRL) anchored overhead and steps 1.40 m horizontally away from the plumb line.

> [!question]- Part 1. Find the minimum required PFAS fall clearance $H_{\text{clear,min}}$ and the available clearance margin ($H_{\text{anch}} - H_{\text{clear,min}}$) in $\text{m}$.
> **Hint**
>
> $H_{\text{clear,min}} = L_{\text{lanyard}} + L_{\text{decel}} + H_{\text{D-ring}} + SF$; negative margin means clearance is inadequate.
>
> **Work**
>
> $H_{\text{clear,min}} = 2.00 + 1.00 + 1.50 + 0.90 = 5.40\text{ m}$; $\text{Margin} = 4.80 - 5.40 = -0.60\text{ m}$.
>
> **Answer:** $H_clear,min = 5.400$ m; $Margin = -0.6000$ m

> [!question]- Part 2. Compute the extra vertical swing-fall drop $\Delta y_{\text{swing}}$ in $\text{m}$.
> **Hint**
>
> $\Delta y_{\text{swing}} = r - \sqrt{r^2 - x^2}$
>
> **Work**
>
> $\Delta y_{\text{swing}} = 3.60 - \sqrt{(3.60)^2 - (1.40)^2} = 0.283\text{ m}$.
>
> **Answer:** $dy_swing = 0.2834$ m

### WSP2

A technician must access an elevated equipment platform 6.20 m above the shop floor using a non-conductive fiberglass portable extension ladder set at the OSHA 4:1 ratio with a required 0.90 m extension above the upper landing.

> [!question]- Part 1. Find the required horizontal base distance $d$ from the wall in $\text{m}$.
> **Hint**
>
> Under the 4:1 rule, $d = H/4$.
>
> **Work**
>
> $d = 6.20 / 4 = 1.55\text{ m}$.
>
> **Answer:** $d = 1.550$ m

> [!question]- Part 2. Find the minimum total ladder length $L_{\text{total,min}}$ in $\text{m}$.
> **Hint**
>
> $L_{\text{total,min}} = \sqrt{H^2 + d^2} + L_{\text{ext}}$
>
> **Work**
>
> $L_{\text{total,min}} = \sqrt{(6.20)^2 + (1.55)^2} + 0.90 = 6.391 + 0.90 = 7.29\text{ m}$.
>
> **Answer:** $L_total,min = 7.291$ m

### WSP3

A hydraulic blanking press uses a photoelectric light curtain with beam resolution $S = 20\text{ mm}$ and sensor response time $T_r = 10\text{ ms}$. The press stopping time is $T_s = 220\text{ ms}$, safety-relay control response time is $T_c = 25\text{ ms}$, and brake-monitor allowance is $T_{bm} = 15\text{ ms}$.

> [!question]- Part 1. Compute the minimum mounting safety distance $D_{s,\text{ANSI}}$ in $\text{mm}$ under OSHA/ANSI B11.19 ($K = 1.6\text{ m/s}$, $D_{pf} = 3.4(S - 7\text{ mm})$).
> **Hint**
>
> Convert total time to seconds, multiply by $1,600\text{ mm/s}$, and add $D_{pf}$.
>
> **Work**
>
> $T_{\text{total}} = 0.270\text{ s}$; $D_{pf} = 3.4(20 - 7) = 44.2\text{ mm}$; $D_{s,\text{ANSI}} = 1600(0.270) + 44.2 = 476.2\text{ mm}$.
>
> **Answer:** $D_s,ANSI = 476.2$ mm

> [!question]- Part 2. Compute the minimum mounting safety distance $D_{s,\text{ISO}}$ in $\text{mm}$ under ISO 13855 using $K = 2.0\text{ m/s}$ and $C = 8(S - 14\text{ mm})$.
> **Hint**
>
> Use $K = 2,000\text{ mm/s}$ and $C = 8(S - 14\text{ mm})$.
>
> **Work**
>
> $C_{\text{ISO}} = 8(20 - 14) = 48.0\text{ mm}$; $D_{s,\text{ISO}} = 2000(0.270) + 48.0 = 588.0\text{ mm}$.
>
> **Answer:** $D_s,ISO = 588.0$ mm

### WSP4

A fixed barrier guard on a mechanical power shear is mounted at distance $D = 23.5\text{ in.}$ from the blade pinch line.

> [!question]- Part 1. Compute the maximum permitted feed-slot opening width $W_{\max}$ under OSHA 1910.217 Table O-10 in inches and in millimeters.
> **Hint**
>
> $W_{\max} = 0.25\text{ in.} + D/8$, then multiply by $25.4\text{ mm/in.}$
>
> **Work**
>
> $W_{\max} = 0.25 + 23.5/8 = 3.1875\text{ in.} = 80.96\text{ mm}$.
>
> **Answer:** $W_max (in.) = 3.188$ in.; $W_max (mm) = 80.96$ mm

### WSP5

A technician contacts an energized 230 V RMS (60 Hz) conductor while standing on a grounded shop floor. Hand-to-foot body resistance is $R_{\text{dry}} = 19000\ \Omega$ when dry and drops to $R_{\text{wet}} = 1300\ \Omega$ when wet.

> [!question]- Part 1. Compute the dry-skin shock current $I_{\text{dry}}$ in $\text{mA}$.
> **Hint**
>
> $I = (V / R_{\text{dry}}) \times 10^3$
>
> **Work**
>
> $I_{\text{dry}} = (230 / 19000) \times 1000 = 12.11\text{ mA}$.
>
> **Answer:** $I_dry = 12.11$ mA

> [!question]- Part 2. Compute the wet-skin shock current $I_{\text{wet}}$ in $\text{mA}$.
> **Hint**
>
> $I = (V / R_{\text{wet}}) \times 10^3$
>
> **Work**
>
> $I_{\text{wet}} = (230 / 1300) \times 1000 = 176.9\text{ mA}$.
>
> **Answer:** $I_wet = 176.9$ mA

### WSP6

Before LOTO servicing on a motor drive and its pneumatic press, the VFD DC-bus capacitor bank ($C = 5400\ \mu\text{F}$, initial voltage $V_0 = 325\text{ V}$) discharges through an internal bleed resistor $R = 13\text{ k}\Omega$. Alongside it sits an unbled compressed-air receiver of volume $V = 1.35\text{ m}^3$ at $P_{\text{gauge}} = 850\text{ kPa}$ ($P_{\text{atm}} = 101.325\text{ kPa}$).

> [!question]- Part 1. Find the discharge time constant $\tau$ in $\text{s}$ and the exact wait time $t_{\text{safe}}$ in $\text{min}$ for the bus to decay to $50\text{ V}$.
> **Hint**
>
> $\tau = RC$ (with $R$ in $\Omega$ and $C$ in $\text{F}$); $t_{\text{safe}} = -\tau\ln(50/V_0)$.
>
> **Work**
>
> $\tau = (13\times 10^3)(5400\times 10^{-6}) = 70.20\text{ s}$; $t_{\text{safe}} = -70.20\ln(50/325)/60 = 2.19\text{ min}$ ($5\tau = 5.85\text{ min}$).
>
> **Answer:** $tau = 70.20$ s; $t_safe = 2.190$ min

> [!question]- Part 2. Find the initial electrical energy $E_{\text{elec}}$ stored in the capacitor bank in $\text{J}$.
> **Hint**
>
> $E_{\text{elec}} = \frac{1}{2}CV_0^2$
>
> **Work**
>
> $E_{\text{elec}} = 0.5(5400\times 10^{-6})(325)^2 = 285.2\text{ J}$.
>
> **Answer:** $E_elec = 285.2$ J

> [!question]- Part 3. Compute the isothermal stored pneumatic energy $E_{\text{pneu}}$ in the air receiver in $\text{kJ}$.
> **Hint**
>
> $P_1 = P_{\text{gauge}} + 101.325\text{ kPa}$; $E_{\text{pneu}} = P_1 V\ln(P_1/P_{\text{atm}}) - (P_1 - P_{\text{atm}})V$.
>
> **Work**
>
> $P_1 = 951.325\text{ kPa}$; $E_{\text{pneu}} = (951.325)(1.35)\ln(951.325/101.325) - (850)(1.35) = 1,728.7\text{ kJ}$.
>
> **Answer:** $E_pneu = 1,728.7$ kJ

### WSP7

A vertical cylindrical condensate tank ($D = 4.50\text{ m}$, $H = 7.50\text{ m}$) contains an initial $\text{H}_2\text{S}$ concentration of $C_0 = 110.0\text{ ppm}$ near the bottom. A clean-air supply blower rated at $Q = 12.0\text{ m}^3/\text{min}$ purges the tank under well-mixed dilution toward a target concentration of $C_{\text{target}} = 1.0\text{ ppm}$.

> [!question]- Part 1. Compute the tank volume $V$ in $\text{m}^3$ and the theoretical purge time $t_{\text{exact}}$ in $\text{min}$ to reach 1.0 ppm.
> **Hint**
>
> $V = \frac{\pi}{4}D^2 H$ and $t_{\text{exact}} = (V/Q)\ln(C_0/C_{\text{target}})$.
>
> **Work**
>
> $V = (\pi/4)(4.50)^2(7.50) = 119.28\text{ m}^3$; $t_{1\text{AC}} = 119.28/12.0 = 9.940\text{ min}$; $t_{\text{exact}} = 9.940\ln(110.0/1.0) = 46.72\text{ min}$.
>
> **Answer:** $V = 119.28$ m^3; $t_exact = 46.72$ min

> [!question]- Part 2. Compute the mandatory 7-air-change field purge time $t_{7\text{AC}}$ in $\text{min}$ and the resulting residual concentration $C(7\text{ AC})$ in $\text{ppm}$.
> **Hint**
>
> $t_{7\text{AC}} = 7V/Q$ and $C(7\text{ AC}) = C_0 e^{-7}$.
>
> **Work**
>
> $t_{7\text{AC}} = 7(9.940) = 69.58\text{ min}$; $C(7\text{ AC}) = 110.0 e^{-7} = 0.100\text{ ppm}$.
>
> **Answer:** $t_7AC = 69.58$ min; $C(7 AC) = 0.1003$ ppm


## Terms

> [!question]- WST1. Personal Fall Arrest System (PFAS) ABCD components
> **A**nchorage, **B**ody wear (full-body harness only; waist belts are prohibited for fall arrest), **C**onnecting device (energy-absorbing lanyard or SRL), and **D**escent / Rescue plan (to prevent suspension trauma within $15\text{ min}$).

> [!question]- WST2. Ingoing nip point (pinch point)
> A convergence zone where two rotating parts turn in opposite directions (meshing gears, rolls), a belt/chain meets a pulley/sprocket, or a moving part passes close to a fixed frame, drawing fingers or loose clothing into the narrowing gap.

> [!question]- WST3. Point of operation vs. power transmission apparatus
> The **point of operation** is where the tool cuts, punches, shears, bends, or forms the workpiece; **power transmission apparatus** covers every component transmitting energy from the prime mover to the working head (flywheels, belts, pulleys, gears, shafts, couplings).

> [!question]- WST4. Class A Ground-Fault Circuit Interrupter (GFCI)
> A fast-acting electrical safety device that detects a **$4\text{-}6\text{ mA}$** current imbalance between hot and neutral conductors and disconnects the circuit in **$\le 25\text{ ms}$**, preventing ventricular fibrillation.

> [!question]- WST5. NFPA 70E Arc-Flash Boundary
> The distance from an exposed energized arc source where incident thermal energy equals **$1.2\text{ cal/cm}^2$ ($5.0\text{ J/cm}^2$)**, the threshold for onset of a second-degree burn on bare skin; anyone inside must wear arc-rated clothing.

> [!question]- WST6. Energy-isolating device (OSHA 1910.147)
> A mechanical device that physically prevents transmission or release of energy (manually operated disconnect switch, circuit breaker, line valve, or slip blind). Push buttons, selector switches, PLC interlocks, and E-stops are control-circuit devices, never valid LOTO isolators.

> [!question]- WST7. Double Block and Bleed (DBB) with slip/spectacle blind
> Positive process-line isolation using two closed, locked block valves in series with an open, locked bleed valve between them to vent seat leakage visibly, paired with a solid steel slip (pancake) or spectacle (figure-8) blind bolted between pipe flanges.

> [!question]- WST8. Group Lockbox (Group LOTO)
> A transparent lockbox holding the master keys to all equipment isolation locks on a multi-worker job; every authorized worker attaches their own personal padlock and tag to the lockbox hasp ('one person, one lock, one key') so keys stay trapped until the last worker clears.

> [!question]- WST9. Permit-Required Confined Space (PRCS)
> A confined space (large enough to enter, limited entry/exit, not designed for continuous occupancy) that also has an actual or potential hazardous atmosphere, engulfment hazard, inward-converging walls, or any other recognized serious safety or health hazard.

> [!question]- WST10. Job Safety Analysis (JSA) and SIMOPS cross-referencing
> A **JSA** (or JHA) is a task-level pre-job review breaking one specific job into 6-10 steps to identify hazards and assign controls; **SIMOPS cross-referencing** links concurrent permits (LOTO, PRCS, Hot Work) on a central board so incompatible operations cannot run simultaneously.


## Theory check

> [!question]- WSC1. State the OSHA fall-protection trigger heights (general industry, construction, scaffolds) and the PFAS anchorage strength convention split (OSHA vs. Philippine COSH).
> OSHA triggers fall protection at **$1.2\text{ m}$ ($4\text{ ft}$)** in general industry, **$1.8\text{ m}$ ($6\text{ ft}$)** in construction, and **$3.0\text{ m}$ ($10\text{ ft}$)** on scaffolds. OSHA 1926.502 requires **$22.2\text{ kN}$ ($5,000\text{ lbf}$ / $2,270\text{ kg}$)** anchorage per worker (MAF capped at $8.0\text{ kN}$ / $1,800\text{ lbf}$), whereas Philippine COSH manuals cite **$2,730\text{ kg}$ ($6,000\text{ lb}$)** for harness metal anchor hardware.

> [!question]- WSC2. State the PSME Code machine-guarding envelope height, remote lubrication clearance, and OSHA 1910.215 bench-grinder work rest and tongue guard limits.
> PSME Code / OSHS Rule 1200 requires guarding exposed power transmission within **$2,100\text{ mm}$ ($7\text{ ft}$)** of the floor and keeping live grease fittings at least **$300\text{ mm}$** from moving parts. On bench/pedestal grinders, the **work rest gap** must be **$\le 3\text{ mm}$ ($1/8\text{ in.}$)** and the **tongue guard gap** must be **$\le 6\text{ mm}$ ($1/4\text{ in.}$)**; always ring-test vitrified wheels before mounting.

> [!question]- WSC3. Why can a photoelectric light curtain be used on a hydraulic or part-revolution clutch press, but NEVER as the primary safeguard on a full-revolution mechanical punch press?
> A full-revolution mechanical press uses a positive clutch that cannot disengage until the crankshaft completes a full $360^\circ$ stroke, so interrupting the light beam cannot stop the ram mid-stroke before it crushes the operator's hand.

> [!question]- WSC4. Why does a standard 15 A or 20 A circuit breaker fail to protect a worker from fatal electric shock, and what device prevents electrocution?
> Ventricular fibrillation begins at **$50\text{-}200\text{ mA}$** ($0.05\text{-}0.20\text{ A}$), which is far below a $15\text{ A}$ ($15,000\text{ mA}$) breaker's trip rating (breakers protect conductors, not people). Only a **Class A GFCI ($4\text{-}6\text{ mA}$ in $\le 25\text{ ms}$)** interrupts a ground fault before fibrillation starts.

> [!question]- WSC5. What are the 3 steps of LOTO restoration and the 3 mandatory conditions before a supervisor may cut an abandoned personal padlock?
> Restoration: (1) inspect machine, remove tools/blocks, reinstall guards; (2) clear and notify all affected personnel; (3) each authorized worker removes only their own lock/tag and re-energizes. Emergency lock removal requires: (1) verifying the worker is not at the facility, (2) making all reasonable efforts to contact them, and (3) ensuring they are notified **before** resuming work.

> [!question]- WSC6. What is the mandatory 1-2-3 confined-space gas testing order, and why must oxygen be tested before flammable gas (% LEL)?
> Test **(1) Oxygen ($19.5\%\text{-}23.5\%$)**, **(2) Flammables ($< 10\%$ LEL, or $0\%$ for Hot Work)**, and **(3) Toxics ($\text{CO}$, $\text{H}_2\text{S}$ below PEL/TLV)** at top, middle, and bottom. Catalytic-bead LEL sensors require oxygen to burn sample gas; if $\text{O}_2 < 16\%$, the LEL sensor dangerously under-reads flammable vapor.

> [!question]- WSC7. Why does continuous forced-air ventilation NOT allow reclassifying a PRCS to a Non-Permit Confined Space under OSHA 1910.146(c)(7)?
> Forced-air ventilation only **controls** an atmospheric hazard; it does not eliminate it. Reclassification under 1910.146(c)(7) requires no actual or potential atmospheric hazard and full elimination of physical hazards from outside. A space kept safe solely by continuous forced ventilation qualifies at most for **Alternate Entry under 1910.146(c)(5)**.

> [!question]- WSC8. What extra rules apply to Hot Work inside a confined space, and what do Safety Red, Orange, Yellow, Green, and Blue signify under OSHS Rule 1060 / ANSI Z535?
> Confined-space Hot Work tightens flammables to **$0\%$ LEL**, keeps all welding machines and gas cylinders **outside** the vessel, and requires a dedicated PRCS Attendant separate from the roving Fire Watch. Safety colors: **Red** (Danger/Stop/fire/LOTO), **Orange** (Warning/moving machine parts/guard interiors), **Yellow** (Caution/trip-fall/aisles/hazardous piping), **Green** (Safety/first aid/eyewash/egress), **Blue** (Notice/mandatory PPE).
