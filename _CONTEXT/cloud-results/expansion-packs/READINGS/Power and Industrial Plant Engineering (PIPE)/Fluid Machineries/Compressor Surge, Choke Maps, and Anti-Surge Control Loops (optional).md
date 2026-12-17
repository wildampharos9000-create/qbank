---
type: reading-pack
area: Power and Industrial Plant Engineering
subject: Fluid Machineries
semester: 3rd Year - 2nd Semester
topic: "Compressor Surge, Choke Maps, and Anti-Surge Control Loops (optional)"
subtopic:
  - Rotating stall, surge physics, and Greitzer B-parameter
  - Choke (stonewall) limits, performance maps, and gas-property shifts
  - Invariant anti-surge coordinates and nested control lines
  - Anti-surge instrumentation, recycle hardware, and valve sizing
  - Capacity control, ESD coastdown, and parallel compressor coordination
concepts:
  - Rotating stall propagation and incidence-angle separation
  - Static vs. dynamic compression-system stability
  - Greitzer B-parameter and Helmholtz resonator frequency
  - Mild, classic, and deep surge limit cycles
  - Inducer and diffuser choke (stonewall) mass flow limit
  - Machine Mach number and gas molecular-weight map shifts
  - Flow-based vs. pressure-ratio-based surge margin and turndown
  - Invariant anti-surge coordinates (reduced flow squared and reduced head)
  - Surge proximity parameter (Ss) and control deviation (DEV)
  - Surge Control Line (SCL), Recycle Trip Line (RTL), Surge Limit Line (SLL), and Surge Override Line (SOL)
  - Cooled recycle vs. close-coupled hot gas bypass (HGBV)
  - Fail-open linear-trim anti-surge control valve sizing (Cv) and stroke speed
  - PI anti-surge control with anti-reset windup, open-loop recycle trip, and loop decoupling
  - Emergency shutdown (ESD) rotor coastdown and parallel load sharing
sources:
  - "S. L. Dixon & C. A. Hall, Fluid Mechanics and Thermodynamics of Turbomachinery (7th ed., Butterworth-Heinemann, 2014), Ch. 7-8"
  - "Meherwan P. Boyce, Gas Turbine Engineering Handbook (4th ed., Butterworth-Heinemann, 2012), Ch. 5-6"
  - "Heinz P. Bloch, A Practical Guide to Compressor Technology (2nd ed., Wiley, 2006), Ch. 10-12"
  - "E. M. Greitzer, Surge and Rotating Stall in Axial Flow Compressors, ASME J. Eng. Power 98(2), 1976, pp. 190-217"
  - "R. Kurz & R. C. White, Surge Avoidance in Gas Compression Systems, ASME J. Turbomach. 126(4), 2004, pp. 501-506"
  - "API Standard 617 (8th ed.), Axial and Centrifugal Compressors and Expander-Compressors"
  - "ASME PTC 10, Performance Test Code on Compressors and Exhausters; IEC 60534-2-1 / ISA-75.01 Control Valve Sizing"
status: unread
board-subject: PIPE
tags:
  - fluid-machineries
  - compressors
  - surge
  - choke
  - performance-maps
  - anti-surge-control
  - optional
  - reading-pack
needs:
  - "[[Compressors]]"
  - "[[Control systems]]"
---

# Compressor Surge, Choke Maps, and Anti-Surge Control Loops (optional)

> [!abstract] Overview
> - **Section 1 (Aerodynamic instability):** Rotating stall propagation across blade passages, static vs. dynamic stability of a compression system, the Greitzer $B$-parameter and Helmholtz frequency, and the deep surge limit cycle (Worked Example 1).
> - **Section 2 (Choke physics and performance maps):** Sonic throat blockage (stonewall), dimensionless and corrected map coordinates for real gases, how molecular weight and suction temperature shift the map, and competing definitions of surge margin and turndown (Worked Example 2).
> - **Section 3 (Invariant anti-surge coordinates):** Why fixed minimum-flow setpoints fail when gas conditions change, deriving reduced flow squared ($q_r^2$) and reduced polytropic head ($h_r$), the surge proximity parameter ($S_s$) and control deviation ($DEV$), and the four nested control lines SCL, RTL, SLL, and SOL (Worked Example 3).
> - **Section 4 (Control loop hardware and valve sizing):** Tracing the industrial P&ID from suction flow element and 4-20 mA transmitters to the fast-scan controller, cooled recycle vs. close-coupled hot gas bypass, fail-open linear-trim valve sizing ($C_v$), stroke speed requirements, PI anti-reset windup, and loop decoupling (Worked Example 4).
> - **Section 5 (Capacity control, ESD coastdown, and multi-train operation):** Power trade-offs across variable speed, inlet guide vanes, suction throttling, and recycle, rotor coastdown dynamics during an emergency shutdown, and load sharing in parallel compressor trains (Worked Example 5).
> - **Practice and reference tools:** Seven folded self-checks (Section 6), the Board-Exam Solving Guide (Under 3 Minutes), Appendix A (Formula sheet), Appendix B (Board traps), and Appendix C (Source index and figure inventory).

**Sources.** This optional expanded-learning pack builds on authoritative turbomachinery and process-control references cited by chapter or standard: S. L. Dixon and C. A. Hall, *Fluid Mechanics and Thermodynamics of Turbomachinery* (7th ed., Ch. 7-8), cited as *(Dixon & Hall Ch. n)*; Meherwan P. Boyce, *Gas Turbine Engineering Handbook* (4th ed., Ch. 5-6), cited as *(Boyce Ch. n)*; Heinz P. Bloch, *A Practical Guide to Compressor Technology* (2nd ed., Ch. 10-12), cited as *(Bloch Ch. n)*; E. M. Greitzer, *ASME J. Eng. Power* (1976), cited as *(Greitzer 1976)*; R. Kurz and R. C. White, *ASME J. Turbomach.* (2004), cited as *(Kurz & White 2004)*; API Standard 617 (8th ed.); ASME PTC 10; and IEC 60534-2-1 / ISA-75.01 for control valve sizing.

**How to read this pack.** Sections 1 and 2 expand the aerodynamic and map theory introduced in Section 7 of [[Compressors]] into quantitative stability criteria and real-gas map scaling. Sections 3 and 4 connect those maps directly to the industrial instrumentation, feedback loops, and PI control concepts of [[Control systems]]. Section 5 brings both together in plant-level turndown economics and emergency shutdown protection. Every worked example is built from the governing equations of its section and verified numerically.

**Assumed background.** Dynamic compressor stage work, velocity triangles, corrected flow and speed ($\dot{m}_{\text{corr}}, N_{\text{corr}}$), and basic definitions of stall, surge, and choke from [[Compressors]]; closed-loop feedback architecture, 4-20 mA instrumentation, first-order and second-order dynamic response, BIBO stability, and PI/PID control actions from [[Control systems]].

---

## 1. Aerodynamic instability: from rotating stall to deep surge

Stand beside a multistage centrifugal gas compressor in a refinery or pipeline station as a downstream process valve throttles back. At first the machine runs with a steady high-pitched whine and pushes gas steadily into the discharge header. As flow drops toward the left edge of its speed line, the casing begins to rumble, discharge pressure starts to twitch, and then a loud low-frequency whooshing thump shakes the discharge piping every second or two. Inside the casing, the entire column of compressed gas reverses direction through the impellers in tens of milliseconds, slamming the rotor axially against the thrust bearing and driving discharge temperatures sharply upward as the same pocket of gas is recompressed repeatedly. Left unchecked, those cyclic reversals wipe out labyrinth seals, overheat thrust pads, and crack impeller blades.

### 1.1 Incidence angle and rotating stall

Every dynamic compressor blade row is shaped for a narrow range of **incidence angle** $i$ (the angle between the incoming relative velocity vector $W_1$ and the blade leading-edge camber line). At fixed rotational speed $N$, the blade tip speed $U$ stays constant while the axial or meridional gas velocity $c_m$ falls proportionally with volumetric flow rate $Q$. Lowering $c_m$ at constant $U$ tilts the relative velocity vector toward the tangential direction, increasing the incidence angle on the suction surface of each blade *(Dixon & Hall Ch. 8)*.

When incidence exceeds a critical limit, the adverse pressure gradient along the suction surface causes the boundary layer to separate. Because no two blades have identical manufacturing tolerances or upstream wakes, one passage stalls first. The separated wake partially blocks that passage, deflecting incoming gas into the two neighboring passages:

- On the **leading side** (opposite to rotor rotation in the rotor frame), the deflected flow enters at an even higher incidence angle and forces that adjacent blade into stall.
- On the **trailing side**, the deflected flow reduces the incidence angle so the previously stalled blade recovers attached flow.

The blocked zone therefore marches continuously around the annulus from blade to blade. In the rotor's reference frame the stall cell moves opposite to rotation, so an observer standing on the stationary casing sees the stall cell rotating in the same direction as the rotor at **20% to 50% of shaft speed** *(Dixon & Hall Ch. 8; Boyce Ch. 5)*.

> [!info] Rotating stall
> **Rotating stall** is a two-dimensional, non-axisymmetric aerodynamic instability in which one or more low-flow separated cells propagate circumferentially around the blade annulus at a fraction (typically 20% to 50%) of rotor speed.
>
> Average mass flow through the compressor remains positive and nearly steady, but delivered pressure ratio drops and blades experience high-frequency alternating aerodynamic loads each time they pass through a stall cell.
>
> *(Dixon & Hall Ch. 8; Greitzer 1976)*

![[surge-01-rotating-stall-and-surge-cycle.webp|580]]
*Left: rotating stall propagation in a blade cascade as a blocked passage raises incidence on the next blade. Right: deep surge limit cycle (A-B-C-D-E) on the pressure-ratio vs. mass-flow map showing rapid flow reversal and blowdown. Built from standard Greitzer/Dixon & Hall schematics.*

### 1.2 Static vs. dynamic stability and the Greitzer B-parameter

Section 7.2 of [[Compressors]] introduced the graphical slope condition for **static stability**: an operating point is statically stable if the compressor curve slopes less steeply than the system resistance curve at their intersection:

$$\left.\frac{dp_c}{d\dot{m}}\right|_{\text{op}} < \left.\frac{dp_{\text{sys}}}{d\dot{m}}\right|_{\text{op}}$$

On the negatively sloped right branch of the compressor characteristic ($dp_c/d\dot{m} < 0$), any small drop in flow raises the compressor's pressure delivery above the system requirement and restores flow. Left of the peak, however, the compressor curve slopes positively ($dp_c/d\dot{m} > 0$). Even if the compressor slope is still slightly smaller than the steep slope of a throttled discharge valve (so the system is statically stable), the compression system can still become **dynamically unstable**.

Dynamic stability depends on how the compressor interacts with the entire piping network attached to it. In 1976, E. M. Greitzer modeled a compression system as a lumped-parameter **Helmholtz resonator** *(Greitzer 1976)*:

- The gas inside the compressor passages and ducting of effective length $L_c$ and cross-sectional area $A_c$ behaves as an **acoustic inertance** (mass oscillating back and forth).
- The compressed gas stored in the downstream discharge piping, cooler, and receiver of total volume $V_p$ provides **pneumatic compliance** (a compressible spring).
- The downstream throttle valve provides **damping resistance** that dissipates oscillation energy.

When the compressor operates on the positively sloped branch ($dp_c/d\dot{m} > 0$), a momentary increase in flow produces a higher pressure rise, meaning the compressor feeds mechanical energy into the oscillation during each cycle (negative damping). If that energy input exceeds the damping dissipated in the downstream throttle, oscillations grow exponentially into **surge**.

> [!info] Helmholtz frequency ($\omega_H$) and Greitzer $B$-parameter
> The **Helmholtz frequency** $\omega_H$ is the natural acoustic oscillation frequency of the compressor duct mass vibrating against the compressible gas spring in the downstream plenum volume $V_p$. The **Greitzer $B$-parameter** is the dimensionless ratio of pressure forces available from the compressor to the inertial forces of the gas column in the compressor duct.
>
> Formula: $\omega_H = a \sqrt{\frac{A_c}{V_p L_c}}$ and $B = \frac{U}{2a}\sqrt{\frac{V_p}{A_c L_c}} = \frac{U}{2 \omega_H L_c}$
>
> Units: $\omega_H$ in $\text{rad/s}$ ($f_H = \omega_H / 2\pi$ in $\text{Hz}$); $B$ is dimensionless.
>
> Where $U$ is impeller tip speed ($\text{m/s}$), $a = \sqrt{k Z R T_p}$ is the speed of sound in the plenum ($\text{m/s}$), $V_p$ is downstream plenum volume ($\text{m}^3$), $A_c$ is equivalent compressor duct area ($\text{m}^2$), and $L_c$ is effective duct length ($\text{m}$).
>
> *(Greitzer 1976; Dixon & Hall Ch. 8)*

Linearizing the Greitzer equations about an operating point gives a **critical stability threshold** $B_{\text{cr}}$ that depends on the dimensionless compressor slope $\psi_c'$ and throttle slope $\psi_t'$:

$$B_{\text{cr}} = \frac{1}{\sqrt{\psi_c'(\phi)\,\psi_t'(\phi)}}$$

The physical meaning of $B$ is direct:

- **Low $B$ ($B < B_{\text{cr}}$, typically $B < 0.4$ to $0.8$):** Small plenum volume or low tip speed. The plenum cannot store enough compressed energy to reverse the duct flow, so the machine settles into steady **rotating stall** rather than global surge.
- **High $B$ ($B > B_{\text{cr}}$):** Large downstream plenum volume or high tip speed. The plenum stores large elastic energy, so crossing the peak triggers full **surge** limit cycles.

### 1.3 Surge severity regimes and deep surge

Once $B > B_{\text{cr}}$, surge manifests in three severity levels depending on how far left the throttle closes and how large $B$ is *(Boyce Ch. 5; Kurz & White 2004)*:

1. **Mild surge:** Small-amplitude, nearly sinusoidal oscillations of pressure and flow at the Helmholtz frequency $f_H$, without flow reversal.
2. **Classic surge:** Larger non-linear oscillations at a frequency lower than $f_H$, where flow drops nearly to zero on each trough.
3. **Deep surge:** Violent limit cycle with full **flow reversal** ($\dot{m} < 0$), shown in Figure 1(b). From stable point $A$, throttling moves the compressor to peak pressure at $B$. Beyond $B$, compressor delivery falls below the trapped plenum pressure, so flow snaps backward to $C$ in **20 to 50 ms**. The plenum blows down backward through the compressor along $C \to D$ until plenum pressure drops below what the compressor can sustain at zero flow. Flow then jumps rapidly forward to $E$, the compressor refills the plenum along $E \to B$, and the cycle repeats every **0.3 to 3 seconds**.

> [!tip] Quick fact
> - **Rotating stall** is a local blade-row phenomenon (positive net flow, 20-50% shaft-speed rotation); **surge** is a one-dimensional system-wide phenomenon involving the compressor plus its downstream piping volume $V_p$.
> - Because $B \propto \sqrt{V_p}$, placing the **discharge check valve** as close as possible to the compressor discharge nozzle reduces $V_p$, lowers $B$, and cuts the energy available for flow reversal.
> - During deep surge, flow reverses in **20 to 50 ms** and cycles repeat every **0.3 to 3 s**; conventional slow DCS transmitters and human operators cannot react fast enough to catch the first cycle.

> [!example] Worked Example 1. Greitzer B-parameter and surge vs. stall prediction (built on Section 1)
> A single-stage centrifugal air compressor with an impeller tip diameter of $D_2 = 0.42\ \text{m}$ runs at $N = 12{,}000\ \text{rpm}$. It discharges air at $T_p = 365\ \text{K}$ ($k = 1.4$, $R = 287\ \text{J/(kg}\cdot\text{K)}$) into a downstream piping and receiver volume of $V_p = 4.5\ \text{m}^3$. The compressor's equivalent flow passage has cross-sectional area $A_c = 0.045\ \text{m}^2$ and effective length $L_c = 1.8\ \text{m}$.
>
> (a) Find the impeller tip speed $U$, acoustic speed $a$, Helmholtz frequency $f_H$, and Greitzer $B$-parameter. Predict whether crossing the peak produces rotating stall or deep surge (take typical $B_{\text{cr}} \approx 0.6$).
> (b) If a close-coupled discharge check valve isolates the receiver so the effective downstream plenum drops to $V_{p2} = 0.60\ \text{m}^3$, find the new $B$-parameter and Helmholtz frequency.
>
> **Basis:** Ideal gas air ($Z = 1$), lumped-parameter Greitzer Helmholtz model *(Greitzer 1976)*.
>
> **Step 1. Compute impeller tip speed $U$ and plenum speed of sound $a$.**
> $$U = \pi D_2 \frac{N}{60} = \pi (0.42\ \text{m})\left(\frac{12{,}000\ \text{rev/min}}{60\ \text{s/min}}\right) = 263.89\ \text{m/s}$$
> $$a = \sqrt{k R T_p} = \sqrt{1.4 \times 287\ \text{J/(kg}\cdot\text{K)} \times 365\ \text{K}} = 382.96\ \text{m/s}$$
>
> **Step 2. Compute Helmholtz frequency $\omega_H$, $f_H$, and period $T_H$ for $V_p = 4.5\ \text{m}^3$.**
> $$\omega_H = a \sqrt{\frac{A_c}{V_p L_c}} = (382.96\ \text{m/s}) \sqrt{\frac{0.045\ \text{m}^2}{(4.5\ \text{m}^3)(1.8\ \text{m})}} = 28.544\ \text{rad/s}$$
> $$f_H = \frac{\omega_H}{2\pi} = \frac{28.544\ \text{rad/s}}{2\pi} = 4.54\ \text{Hz}, \qquad T_H = \frac{1}{f_H} = 0.220\ \text{s}$$
>
> **Step 3. Compute Greitzer $B$-parameter for $V_p = 4.5\ \text{m}^3$.**
> $$B = \frac{U}{2a}\sqrt{\frac{V_p}{A_c L_c}} = \frac{263.89\ \text{m/s}}{2(382.96\ \text{m/s})}\sqrt{\frac{4.5\ \text{m}^3}{(0.045\ \text{m}^2)(1.8\ \text{m})}} = 0.3445 \times 7.4536 = 2.57$$
> Since $B = 2.57 \gg B_{\text{cr}} \approx 0.6$, the system enters violent **deep surge** when pushed past the peak.
>
> **Step 4. Recompute $B_2$ and $f_{H2}$ for $V_{p2} = 0.60\ \text{m}^3$.**
> $$B_2 = B \sqrt{\frac{V_{p2}}{V_p}} = 2.568 \sqrt{\frac{0.60}{4.5}} = 0.938$$
> $$f_{H2} = f_H \sqrt{\frac{V_p}{V_{p2}}} = 4.543\ \text{Hz} \sqrt{\frac{4.5}{0.60}} = 12.44\ \text{Hz}$$
> Cutting plenum volume by 87% drops $B$ from $2.57$ to $0.94$ (still above $B_{\text{cr}}$, so anti-surge control is still required, but stored blowdown energy is drastically reduced).
>
> > [!success] Answer
> > (a) $U = 263.9\ \text{m/s}$, $a = 383.0\ \text{m/s}$, $f_H = 4.54\ \text{Hz}$ ($T_H = 0.220\ \text{s}$), $B = 2.57$ (deep surge).
> > (b) With $V_{p2} = 0.60\ \text{m}^3$: $B_2 = 0.938$, $f_{H2} = 12.4\ \text{Hz}$.

---

## 2. Choke (stonewall) physics and complete compressor performance maps

While surge guards the left boundary of a compressor map, **choke** (also called **stonewall**) sets an unbreakable ceiling on the right. Imagine opening the downstream process valve wide open, or suffering a rupture in the discharge header so backpressure drops sharply. The compressor pulls in more and more gas until the relative flow velocity at the narrowest internal passage reaches the local speed of sound ($M = 1$). Beyond that instant, pressure waves from downstream can no longer travel upstream past the sonic throat. Lowering discharge pressure further produces zero extra mass flow; instead, shock waves form inside the passages, efficiency drops sharply and the speed line falls nearly vertically.

### 2.1 Sonic throat blockage and choked mass flow

In a centrifugal compressor, choking usually occurs first at the **impeller inducer throat** (at high speeds) or at the **vaned diffuser throat** (at moderate to high speeds, especially in high-pressure-ratio stages) *(Dixon & Hall Ch. 7; Boyce Ch. 6)*. Applying one-dimensional isentropic compressible flow to a limiting throat of effective area $A^*$ at inlet stagnation state $(p_{01}, T_{01})$ gives the theoretical maximum (choked) mass flow rate:

$$\dot{m}_{\max} = \frac{p_{01} A^*}{\sqrt{Z R T_{01}}} \sqrt{k}\left(\frac{2}{k+1}\right)^{\frac{k+1}{2(k-1)}}$$

where $Z$ is the compressibility factor, $R = R_u / MW$ is the specific gas constant ($R_u = 8314.46\ \text{J/(kmol}\cdot\text{K)}$), and $k = c_p / c_v$ is the specific heat ratio.

> [!info] Choke (stonewall)
> **Choke (stonewall)** is the maximum-flow operating limit of a dynamic compressor at a given speed, reached when the gas velocity hits Mach 1 at the limiting passage throat (inducer eye or diffuser vanes).
>
> Once choked, mass flow cannot increase even if discharge pressure drops further, so the constant-speed curve turns vertical and polytropic efficiency drops sharply due to negative-incidence separation and shock losses.
>
> *(Dixon & Hall Ch. 7; Bloch Ch. 10)*

Running in deep stonewall is not as immediately destructive as deep surge, so operators sometimes ignore it. That is a mistake: severe negative-incidence separation and oscillating normal shocks in the impeller/diffuser passages excite high-frequency blade flutter, and the low-pressure-ratio, high-mass-flow condition can overload electric motor drivers on backward-curved or radial-blade compressors.

### 2.2 Real-gas map coordinates and gas-property shifts

Section 7.3 of [[Compressors]] introduced corrected mass flow $\dot{m}_{\text{corr}} = \dot{m}\sqrt{\theta}/\delta$ and corrected speed $N_{\text{corr}} = N/\sqrt{\theta}$ for air at standard sea-level reference ($288.15\ \text{K}, 101.325\ \text{kPa}$). In industrial process compressors handling natural gas, refinery fuel gas, or refrigerants, gas molecular weight $MW$ and compressibility $Z$ vary alongside $p_{01}$ and $T_{01}$. Under ASME PTC 10 similitude, dynamic similarity requires matching three dimensionless groups *(ASME PTC 10; Dixon & Hall Ch. 7)*:

1. **Flow coefficient:** $\phi = \frac{Q_1}{N D_2^3}$ (proportional to the ratio of meridional velocity to tip speed, $c_m / U$).
2. **Polytropic head coefficient:** $\psi_p = \frac{H_p}{U^2}$ (some textbooks write $\psi_p = \frac{2 H_p}{U^2}$; always check the factor of 2).
3. **Machine Mach number:** $M_u = \frac{U}{a_1} = \frac{U}{\sqrt{k Z_1 R T_{01}}} = \frac{U}{\sqrt{k Z_1 (R_u / MW) T_{01}}}$.

Look at how $M_u$ responds when gas molecular weight $MW$ or inlet temperature $T_{01}$ changes at fixed shaft speed $N$:

- **Heavier gas (higher $MW$) or colder inlet (lower $T_{01}$):** The acoustic speed $a_1 \propto \sqrt{T_{01}/MW}$ **decreases**, so machine Mach number $M_u$ **increases**. The compressor behaves as if it were spinning faster: the speed line becomes **steeper**, peak pressure ratio **rises**, the surge limit shifts right (narrowing the stable flow range), and choke occurs at a lower volumetric flow $Q_1$ (though higher mass flow $\dot{m}_{\max} \propto \sqrt{MW}$).
- **Lighter gas (lower $MW$) or hotter inlet (higher $T_{01}$):** Acoustic speed $a_1$ **increases**, so $M_u$ **decreases**. The speed line flattens, pressure ratio drops, and the stable volumetric operating range widens.

> [!tip] Quick fact
> - **Heavier gas (higher $MW$) = higher machine Mach number $M_u$ = steeper map, higher pressure ratio, narrower stable operating range.**
> - **Hotter suction gas (higher $T_{01}$) = lower $M_u$ and lower density = lower pressure ratio and lower mass flow capacity** at the same shaft speed.
> - On a performance map, peak efficiency sits inside closed contours (**efficiency islands**) between the surge line and the choke limit, typically 15% to 25% to the right of surge.

![[surge-02-compressor-map-and-margins.webp|580]]
*Quantitative centrifugal compressor performance map showing constant corrected-speed lines (70% to 105%), polytropic efficiency islands, Surge Limit Line (SLL), Surge Control Line (SCL), choke (stonewall) limit, and graphical definitions of flow margin and pressure-ratio margin for Worked Example 2.*

### 2.3 Surge margin and turndown conventions

Engineers measure how safely an operating point sits away from the Surge Limit Line using **surge margin ($SM$)** or **turndown**. Because textbooks, gas-turbine standards, and process-compressor vendors (API 617) use different formulas, always state which convention you are computing *(Dixon & Hall Ch. 8; API 617; Kurz & White 2004)*:

| Metric | Formula (at constant speed $N$) | Typical industrial target | Where used |
|---|---|---|---|
| **Flow-based surge margin / Turndown** | $SM_{Q,\text{op}} = \dfrac{\dot{m}_{\text{op}} - \dot{m}_{\text{surge}}}{\dot{m}_{\text{op}}} \times 100\%$ | $15\%$ to $30\%$ (API 617 turndown) | Process & pipeline compressors ([[Compressors]] Sec. 7.4) |
| **Surge-referenced flow margin** | $SM_{Q,\text{surge}} = \dfrac{\dot{m}_{\text{op}} - \dot{m}_{\text{surge}}}{\dot{m}_{\text{surge}}} \times 100\%$ | $10\%$ to $15\%$ (for SCL offset) | Anti-surge controller tuning |
| **Simple pressure-ratio margin** | $SM_{r_p} = \dfrac{r_{p,\text{surge}} - r_{p,\text{op}}}{r_{p,\text{op}}} \times 100\%$ | $10\%$ to $20\%$ | Quick pressure-head check |
| **Combined (ASME / gas-turbine) surge margin** | $SM_{\text{comb}} = \left(\dfrac{r_{p,\text{surge}} / \dot{m}_{\text{surge}}}{r_{p,\text{op}} / \dot{m}_{\text{op}}} - 1\right) \times 100\%$ | $15\%$ to $25\%$ | Axial gas-turbine compressors *(Boyce Ch. 5)* |

> [!warning] Convention split on surge margin
> Notice that for the exact same operating point and surge point, the four formulas above produce four different percentages. On an exam or datasheet, always check whether the denominator is $\dot{m}_{\text{op}}$ (turndown), $\dot{m}_{\text{surge}}$ (percent above surge), or the combined ratio $r_p/\dot{m}$.

> [!example] Worked Example 2. Inducer choke flow, molecular-weight shift, and surge margin conventions (built on Section 2)
> A centrifugal natural-gas compressor operates at inlet stagnation conditions $p_{01} = 1200\ \text{kPa abs}$ and $T_{01} = 305\ \text{K}$, with impeller tip speed $U = 290\ \text{m/s}$ and limiting inducer throat area $A^* = 0.0085\ \text{m}^2$.
>
> (a) Compute the machine Mach number $M_u$ and theoretical choked mass flow $\dot{m}_{\max}$ for Gas 1 ($MW_1 = 18.0\ \text{kg/kmol}$, $k_1 = 1.29$, $Z_1 = 0.98$).
> (b) If the gas stream shifts to heavier Gas 2 ($MW_2 = 24.0\ \text{kg/kmol}$, $k_2 = 1.25$, $Z_2 = 0.96$) at the same $p_{01}$, $T_{01}$, and $U$, recompute $M_u$ and $\dot{m}_{\max}$ and state how the map shifts.
> (c) On the 100% speed line for Gas 1, the operating point is $\dot{m}_{\text{op}} = 14.2\ \text{kg/s}$, $r_{p,\text{op}} = 2.45$, and the surge point is $\dot{m}_{\text{surge}} = 10.8\ \text{kg/s}$, $r_{p,\text{surge}} = 2.72$ (plotted in Figure 2). Compute all four surge-margin metrics.
>
> **Basis:** Universal gas constant $R_u = 8314.46\ \text{J/(kmol}\cdot\text{K)}$; isentropic throat choke relation *(Dixon & Hall Ch. 7)*.
>
> **Step 1. Compute $R$, $a$, $M_u$, and $\dot{m}_{\max}$ for Gas 1 ($MW_1 = 18.0$).**
> $$R_1 = \frac{R_u}{MW_1} = \frac{8314.46\ \text{J/(kmol}\cdot\text{K)}}{18.0\ \text{kg/kmol}} = 461.91\ \text{J/(kg}\cdot\text{K)}$$
> $$a_1 = \sqrt{k_1 Z_1 R_1 T_{01}} = \sqrt{1.29 \times 0.98 \times 461.91 \times 305} = 422.03\ \text{m/s}$$
> $$M_{u1} = \frac{U}{a_1} = \frac{290\ \text{m/s}}{422.03\ \text{m/s}} = 0.687$$
> $$\dot{m}_{\max,1} = \frac{(1.20 \times 10^6\ \text{Pa})(0.0085\ \text{m}^2)}{\sqrt{0.98 \times 461.91 \times 305}} \sqrt{1.29}\left(\frac{2}{2.29}\right)^{\frac{2.29}{0.58}} = 18.27\ \text{kg/s}$$
>
> **Step 2. Recompute for heavier Gas 2 ($MW_2 = 24.0$).**
> $$R_2 = \frac{8314.46}{24.0} = 346.44\ \text{J/(kg}\cdot\text{K)}$$
> $$a_2 = \sqrt{1.25 \times 0.96 \times 346.44 \times 305} = 356.08\ \text{m/s}$$
> $$M_{u2} = \frac{290\ \text{m/s}}{356.08\ \text{m/s}} = 0.814$$
> $$\dot{m}_{\max,2} = \frac{(1.20 \times 10^6)(0.0085)}{\sqrt{0.96 \times 346.44 \times 305}} \sqrt{1.25}\left(\frac{2}{2.25}\right)^{\frac{2.25}{0.50}} = 21.08\ \text{kg/s}$$
> Heavier gas raises $M_u$ from $0.687$ to $0.814$ (+18.5%), steepening the speed line and narrowing volumetric operating range while raising choked mass flow by $15.4\%$ due to higher gas density.
>
> **Step 3. Compute the four surge-margin conventions for Gas 1.**
> $$SM_{Q,\text{op}} = \frac{14.2 - 10.8}{14.2} \times 100\% = 23.94\%$$
> $$SM_{Q,\text{surge}} = \frac{14.2 - 10.8}{10.8} \times 100\% = 31.48\%$$
> $$SM_{r_p} = \frac{2.72 - 2.45}{2.45} \times 100\% = 11.02\%$$
> $$SM_{\text{comb}} = \left(\frac{2.72 / 10.8}{2.45 / 14.2} - 1\right) \times 100\% = \left(\frac{0.25185}{0.17254} - 1\right) \times 100\% = 45.97\%$$
>
> > [!success] Answer
> > (a) Gas 1: $M_{u1} = 0.687$, $\dot{m}_{\max,1} = 18.27\ \text{kg/s}$.
> > (b) Gas 2: $M_{u2} = 0.814$, $\dot{m}_{\max,2} = 21.08\ \text{kg/s}$ (+15.4% mass flow; steeper, narrower map).
> > (c) $SM_{Q,\text{op}} = 23.9\%$, $SM_{Q,\text{surge}} = 31.5\%$, $SM_{r_p} = 11.0\%$, $SM_{\text{comb}} = 46.0\%$.

---

## 3. Invariant anti-surge coordinates and control lines

Suppose a plant engineer tries to protect a centrifugal compressor with a naive minimum-flow controller: "whenever suction flow drops below $11\ \text{kg/s}$, open the recycle valve." That scheme works only on the single day when suction pressure, suction temperature, shaft speed, and gas composition match the design datasheet. As soon as ambient temperature drops at night, suction pressure climbs, or gas molecular weight shifts, the true surge line moves across the $r_p$ vs. $\dot{m}$ plane. A fixed flow setpoint either opens the recycle valve too early (wasting megawatts of compression power) or lets the machine surge before the valve ever moves.

### 3.1 Deriving invariant reduced coordinates

Industrial anti-surge controllers (such as Compressor Controls Corporation, CCC, and modern PLC/DCS anti-surge modules) solve this problem by mapping the compressor into **invariant coordinates** where the Surge Limit Line stays fixed even when $P_s$, $T_s$, $MW$, $Z$, and speed $N$ all change *(Kurz & White 2004; Bloch Ch. 11)*.

Start from the two fan/compressor affinity relations along any curve of constant flow coefficient (including the Surge Limit Line):

$$Q_s \propto N, \qquad H_p \propto N^2 \implies \frac{H_p}{Q_s^2} = \text{const along the SLL}$$

Now express both $H_p$ and $Q_s^2$ using the signals actually measured by plant transmitters: suction pressure $P_s$, suction temperature $T_s$, discharge pressure $P_d$, discharge temperature $T_d$, and the differential pressure $\Delta P_o$ across a suction orifice plate or Venturi meter.

1. **Reduced polytropic head ($h_r$):** From [[Compressors]] Section 2, the polytropic head of a real gas is $H_p = Z_s R T_s \frac{R_c^\sigma - 1}{\sigma}$, where $R_c = P_d / P_s$ is the compression ratio and $\sigma = \frac{n-1}{n}$ is the polytropic temperature-rise exponent computed live from measured temperatures and pressures:
$$\sigma = \frac{n-1}{n} = \frac{\ln(T_d / T_s)}{\ln(P_d / P_s)}$$
Dividing $H_p$ by $Z_s R T_s$ cancels $MW$, $Z_s$, and $T_s$ completely, yielding the dimensionless **reduced polytropic head**:
$$h_r = \frac{H_p}{Z_s R T_s} = \frac{R_c^\sigma - 1}{\sigma}$$

2. **Reduced suction flow squared ($q_r^2$):** Across a suction orifice or Venturi flow element, volumetric flow squared scales as $Q_s^2 = C_o^2 \frac{\Delta P_o}{\rho_s}$. Substituting the real-gas density $\rho_s = \frac{P_s}{Z_s R T_s}$ gives:
$$Q_s^2 = C_o^2 \frac{\Delta P_o \, Z_s R T_s}{P_s} \implies \frac{Q_s^2}{Z_s R T_s} = C_o^2 \left(\frac{\Delta P_o}{P_s}\right)$$
Dividing by $Z_s R T_s$ removes gas molecular weight, compressibility, and suction temperature on the flow axis as well. Therefore, the dimensionless ratio
$$q_r^2 = \frac{\Delta P_o}{P_s}$$
acts directly as the reduced flow-squared coordinate.

Take the ratio of reduced head to reduced flow squared along the Surge Limit Line:

$$\frac{h_r}{q_r^2} \propto \frac{H_p / (Z_s R T_s)}{Q_s^2 / (Z_s R T_s)} = \frac{H_p}{Q_s^2} = \text{const}$$

Every single gas-property variable ($MW$, $Z_s$, $T_s$, and $P_s$) cancels out algebraically. On a plot of $h_r$ (or $R_c$) vs. $q_r^2 = \Delta P_o / P_s$, the Surge Limit Line reduces to a single nearly straight line through the origin, regardless of speed or gas composition *(Kurz & White 2004; Bloch Ch. 11)*.

> [!info] Surge proximity parameter ($S_s$) and control deviation ($DEV$)
> The **surge proximity parameter** $S_s$ measures how close the operating point sits to the Surge Limit Line in invariant coordinates, and the **control deviation** $DEV$ is the error signal fed to the anti-surge PI controller.
>
> Formula: $S_s = \dfrac{(q_r^2)_{\text{SLL}}(h_r)}{(q_r^2)_{\text{op}}}$ and $DEV = 1 - S_s - b$
>
> Units: $S_s$, $b$, and $DEV$ are dimensionless (often expressed in percent).
>
> Interpretation: $S_s < 1$ is safe, $S_s = 1$ lies on the SLL, and $S_s > 1$ is in surge. With safety margin $b$ (typically $0.10$ to $0.15$), $DEV > 0$ keeps the recycle valve closed, $DEV = 0$ defines the Surge Control Line (SCL), and $DEV < 0$ drives the valve open.
>
> *(Bloch Ch. 11; CCC anti-surge methodology)*

### 3.2 The four nested anti-surge lines

A real industrial anti-surge controller does not rely on a single trigger line. It monitors four nested boundaries ordered from right (safe) to left (surge), shown in Figure 3 *(Bloch Ch. 11)*:

1. **Surge Control Line (SCL, $DEV = 0$):** Set $10\%$ to $15\%$ to the right of the SLL ($b = 0.10$ to $0.15$). Crossing left of the SCL ($DEV < 0$) activates smooth **closed-loop PI modulation** of the anti-surge recycle valve.
2. **Recycle Trip Line (RTL):** Positioned partway between the SCL and SLL (typically at $4\%$ to $6\%$ margin). If a sudden plant upset pushes the operating point past the RTL faster than the PI loop can respond, the controller fires an **open-loop step opening** (ratcheting the valve open by a fixed jump, then slowly decaying back to PI control).
3. **Surge Limit Line (SLL, $S_s = 1$):** The true aerodynamic instability boundary determined during factory witness testing (ASME PTC 10) and verified during field commissioning surge tests.
4. **Surge Override / Safety-On Line (SOL):** Located slightly inside the surge zone (or triggered by rapid flow-reversal detection $d\Delta P_o/dt$). If the machine actually experiences a surge cycle (for instance due to fouled impellers shifting the true SLL rightward), the controller automatically **widens the safety margin $b$** (shifting SCL to the right) and counts surge events to trip the machine before mechanical destruction.

> [!tip] Quick fact
> - Using $q_r^2 = \Delta P_o / P_s$ and $h_r = (R_c^\sigma - 1)/\sigma$ makes the Surge Limit Line **invariant** to suction pressure, suction temperature, molecular weight, compressibility, and shaft speed.
> - **Order of control lines from right (safe) to left (surge):** **SCL $\to$ RTL $\to$ SLL $\to$ SOL**.
> - Measuring $\Delta P_o$ directly without taking its square root keeps the controller fast and avoids square-root noise amplification at low flows.

![[surge-03-invariant-antisurge-lines.webp|580]]
*Invariant anti-surge control map ($h_r$ vs. $q_r^2 = \Delta P_o / P_s$) showing the four nested control lines (SCL, RTL, SLL, SOL), control margin $b = 0.12$, and the normal ($OP_1$) and upset ($OP_2$) operating points from Worked Example 3.*

> [!example] Worked Example 3. Invariant anti-surge calculation and control-line check (built on Section 3)
> A pipeline centrifugal compressor is protected by an invariant anti-surge controller whose field-tested Surge Limit Line follows $(q_r^2)_{\text{SLL}} = 0.0110\,h_r$, with a configured safety margin $b = 0.12$ (12%). Suction pressure and temperature are $P_s = 1500\ \text{kPa abs}$ and $T_s = 300\ \text{K}$.
>
> (a) During normal operation ($OP_1$), sensors read $P_d = 3600\ \text{kPa abs}$, $T_d = 396\ \text{K}$, and suction orifice differential pressure $\Delta P_o = 22.5\ \text{kPa}$. Compute $R_c$, $\sigma$, $h_r$, $q_r^2$, $S_s$, and $DEV$. Should the anti-surge valve be open or closed?
> (b) A downstream valve partially closes ($OP_2$); $\Delta P_o$ falls to $18.8\ \text{kPa}$ while discharge conditions climb to $P_d = 3825\ \text{kPa abs}$ and $T_d = 403.5\ \text{K}$ (at the same $P_s$ and $T_s$). Recompute $S_s$ and $DEV$, and determine what the controller commands.
>
> **Basis:** Invariant reduced-coordinate anti-surge model *(Kurz & White 2004; Bloch Ch. 11)*.
>
> **Step 1. Evaluate normal operation ($OP_1$).**
> $$R_c = \frac{P_d}{P_s} = \frac{3600\ \text{kPa}}{1500\ \text{kPa}} = 2.400$$
> $$\sigma = \frac{\ln(T_d / T_s)}{\ln(P_d / P_s)} = \frac{\ln(396 / 300)}{\ln(2.400)} = \frac{0.27763}{0.87547} = 0.3171$$
> $$h_r = \frac{R_c^\sigma - 1}{\sigma} = \frac{2.400^{0.3171} - 1}{0.3171} = \frac{1.3200 - 1}{0.3171} = 1.0091$$
> $$(q_r^2)_{\text{op}} = \frac{\Delta P_o}{P_s} = \frac{22.5\ \text{kPa}}{1500\ \text{kPa}} = 0.01500$$
> $$(q_r^2)_{\text{SLL}} = 0.0110 \times 1.0091 = 0.01110$$
> $$S_s = \frac{(q_r^2)_{\text{SLL}}}{(q_r^2)_{\text{op}}} = \frac{0.01110}{0.01500} = 0.7400$$
> $$DEV = 1 - S_s - b = 1 - 0.7400 - 0.12 = +0.1400$$
> Because $DEV = +0.140 > 0$, $OP_1$ sits safely to the right of the SCL and the anti-surge valve stays **fully closed**.
>
> **Step 2. Evaluate the load-drop upset ($OP_2$).**
> $$R_{c2} = \frac{3825\ \text{kPa}}{1500\ \text{kPa}} = 2.550$$
> $$\sigma_2 = \frac{\ln(403.5 / 300)}{\ln(2.550)} = \frac{0.29639}{0.93609} = 0.3166$$
> $$h_{r2} = \frac{2.550^{0.3166} - 1}{0.3166} = \frac{1.3450 - 1}{0.3166} = 1.0896$$
> $$(q_r^2)_{\text{op},2} = \frac{18.8\ \text{kPa}}{1500\ \text{kPa}} = 0.01253$$
> $$(q_r^2)_{\text{SLL},2} = 0.0110 \times 1.0896 = 0.01199$$
> $$S_{s2} = \frac{0.01199}{0.01253} = 0.9563$$
> $$DEV_2 = 1 - 0.9563 - 0.12 = -0.0763$$
> Because $DEV_2 = -0.076 < 0$ (while $S_{s2} = 0.956 < 1.00$), the compressor has crossed left of the **SCL** (and reached the RTL zone) without yet entering aerodynamic surge. The controller immediately drives the **anti-surge recycle valve open** via PI plus open-loop recycle trip to restore flow back to the right of the SCL.
>
> > [!success] Answer
> > (a) Normal ($OP_1$): $R_c = 2.400$, $\sigma = 0.3171$, $h_r = 1.009$, $q_r^2 = 0.0150$, $S_s = 0.740$, $DEV = +0.140$ (safe; recycle valve closed).
> > (b) Upset ($OP_2$): $R_{c2} = 2.550$, $h_{r2} = 1.090$, $q_r^2 = 0.01253$, $S_{s2} = 0.956$, $DEV_2 = -0.076$ (crossed SCL; controller opens recycle valve before SLL is breached).

---

## 4. Anti-surge loop hardware and control

An anti-surge algorithm is only as effective as the physical loop that measures the gas and moves the valve. Trace the loop on a compressor skid (Figure 4) using the industrial instrumentation conventions from [[Control systems]] Section 1:

1. **Primary sensors and transmitters:** A suction flow element (calibrated orifice plate, Venturi tube, or flow nozzle) feeds a fast differential-pressure transmitter (`FT`), paired with suction and discharge pressure transmitters (`PT_s`, `PT_d`) and temperature transmitters (`TT_s`, `TT_d`). Each transmits a standard **4-20 mA live-zero signal** (so a broken wire reads 0 mA and triggers a transmitter-fault failsafe rather than mimicking zero flow). Placing the flow meter on the **suction side** keeps it inside the recycle loop so it always sees total compressor flow (process flow plus recycle flow).
2. **Dedicated high-speed controller (`ASC / FIC`):** Standard plant DCS loops scan every 500 to 1000 ms, which is far too slow for a surge reversal lasting 20 to 50 ms. Dedicated anti-surge controllers execute at **20 to 50 ms scan cycles**.
3. **Final control element (`ASV`) and pneumatic boosters:** The controller output drives an electro-pneumatic (I/P) positioner fitted with high-capacity **volume boosters** and quick-exhaust valves on a spring-return pneumatic actuator that opens the recycle valve in under 2 seconds.

![[surge-04-antisurge-pid-and-loop.webp|600]]
*Industrial centrifugal compressor anti-surge control loop showing suction knockout drum, suction flow and P/T transmitters, fast-scan ASC controller with loop decoupling to the Process PIC, discharge check valve, cooled recycle loop with fail-open ASV, and optional close-coupled hot gas bypass valve (HGBV).*

### 4.1 Recycle and blow-off topologies

Three recycle/venting topologies are used in plants depending on the gas handled and the shutdown speed required *(Bloch Ch. 11; Kurz & White 2004)*:

| Topology | Flow path | Best application | Key limitation |
|---|---|---|---|
| **Atmospheric blow-off** | Discharge vented to atmosphere through a silencer | Air compressors only | Noise; wastes compressed air; forbidden for flammable, toxic, or expensive process gases |
| **Cooled recycle** | Taken upstream of discharge check valve, routed through the **discharge/recycle cooler**, through the ASV, and returned to the **suction knockout drum** | Continuous turndown of process gas compressors | Long piping and cooler add discharge volume $V_p$, raising the Greitzer $B$-parameter during rapid ESD trips |
| **Close-coupled hot gas bypass (HGBV)** | Short, direct bypass from discharge nozzle straight to suction nozzle (bypassing the cooler) | Fast **Emergency Shutdown (ESD)** protection on high-pressure, low-inertia trains | Cannot run continuously because uncooled hot recycle gas rapidly overheats the compressor casing |

Notice why cooled recycle returns upstream of the **suction knockout drum** (scrubber) and passes through a cooler: recycling hot discharge gas directly into the suction nozzle without cooling causes the suction temperature $T_s$ to climb rapidly within minutes, which damages seals and overheats the casing.

### 4.2 Anti-surge valve sizing and dynamics

Selecting an anti-surge control valve is very different from sizing a routine process throttling valve *(Kurz & White 2004; IEC 60534-2-1)*:

- **Fail-open (air-to-close) action:** A spring-return actuator must drive the valve **100% open** upon loss of instrument air or electrical power. Saving a multi-million-dollar compressor from surge takes priority over process flow continuity.
- **Linear flow characteristic (trim):** Unlike normal process valves that use equal-percentage trim, anti-surge valves use **linear** (or modified linear) trim so that the first 10% to 20% of stem travel delivers a large, immediate boost in recycle flow the instant $DEV$ crosses zero.
- **Oversized capacity ($C_{v,\max}$):** The valve must pass full surge flow at minimum pressure ratio and handle sudden total blockage of the discharge header. Industry practice sizes the valve at **$C_{v,\max} = 1.8\text{ to }2.2 \times C_{v,\text{surge}}$**, where $C_{v,\text{surge}}$ is the required flow coefficient at the surge point *(Kurz & White 2004)*.
- **Stroke speed and noise:** Full opening (0% to 95% open) must occur in **2.0 seconds or less** (often $0.5\text{ to }1.5\ \text{s}$ on fast trains), while closing is damped to **2 to 3 times slower** than opening so closing the valve does not kick the compressor back into surge. Overshoot should stay under $10\%$, deadband/hysteresis under $0.2\ \text{s}$, and acoustic noise under **$85\ \text{dB(A)}$ at $1\ \text{m}$** using low-noise (whisper) cage trim.

For compressible gas flow through a control valve in metric/SI units, the IEC 60534-2-1 / ISA-75.01 mass-flow sizing equation is:

$$W = N_8 \, F_p \, C_v \, P_1 \, Y \sqrt{\frac{x_{\text{eff}} \, MW}{T_1 \, Z}}$$

where $W$ is mass flow in $\text{kg/h}$, $N_8 = 94.8$ (for $C_v$ in $\text{gpm}/\sqrt{\text{psi}}$, $P_1$ in $\text{bar abs}$, $T_1$ in $\text{K}$), $F_p$ is the piping geometry factor ($1.0$ when line-sized), $x = (P_1 - P_2)/P_1$ is the pressure-drop ratio, $F_\gamma = k / 1.40$ is the specific-heat-ratio factor, $x_T$ is the valve pressure-drop ratio factor (typically $0.65\text{ to }0.75$ for linear globe cage trim), $x_{\text{eff}} = \min(x,\, F_\gamma x_T)$ accounts for valve choking, and $Y = 1 - \frac{x_{\text{eff}}}{3 F_\gamma x_T}$ is the gas expansion factor ($Y = 2/3$ when choked).

### 4.3 PI control and loop decoupling

Connecting back to [[Control systems]] Section 6.2, an anti-surge controller uses **Proportional-Integral (PI)** feedback rather than full PID:

- **Why no Derivative (D) term:** Orifice differential pressure $\Delta P_o$ is inherently noisy due to pipe turbulence. Applying derivative action to noisy $\Delta P_o$ would chatter the large recycle valve continuously. Fast transient protection is handled instead by the **open-loop Recycle Trip (RT)** step action.
- **Anti-reset windup (clamping):** During normal operation ($DEV > 0$), the anti-surge valve sits at $0\%$ open. Without anti-reset windup, the integral term $\frac{K_p}{T_i}\int DEV\,dt$ would accumulate a huge negative (closed) bias; when an upset suddenly drove $DEV < 0$, the valve would remain stuck closed until the integral unwound, so the compressor would surge. Anti-surge controllers therefore clamp the integrator at $0\%$ output whenever the valve is closed.
- **Loop decoupling:** When the anti-surge valve opens to protect the compressor, discharge header pressure drops. The separate **Process Pressure Controller (`PIC`)** sees that pressure drop and tries to speed up the compressor or close a discharge valve in opposition to the anti-surge controller. **Decoupling** feeds the ASV opening command forward to the `PIC` so both loops coordinate smoothly instead of hunting against each other.

> [!tip] Quick fact
> - Anti-surge valves are **fail-open**, use **linear trim**, open from 0% to 95% in **$\le 2.0\ \text{s}$**, close **2 to 3 times slower**, and are sized at **$C_{v,\max} \approx 1.8\text{ to }2.2 \times C_{v,\text{surge}}$**.
> - Anti-surge controllers use **PI + open-loop Recycle Trip** (no D term on noisy flow signals) with **20 to 50 ms scan times** and strict **anti-reset windup**.

> [!example] Worked Example 4. Anti-surge valve Cv sizing and recycle cooler heat load (built on Section 4)
> A natural-gas centrifugal compressor has a surge mass flow rate of $\dot{m}_{\text{surge}} = 12.0\ \text{kg/s}$ at discharge conditions $P_d = 3500\ \text{kPa abs}$ ($35.0\ \text{bar abs}$) and $T_d = 410\ \text{K}$; gas recycles to suction pressure $P_s = 1400\ \text{kPa abs}$ ($14.0\ \text{bar abs}$) and suction temperature $T_s = 308\ \text{K}$. Gas properties are $MW = 19.0\ \text{kg/kmol}$, $Z = 0.95$, $k = 1.28$, and $c_p = 2.35\ \text{kJ/(kg}\cdot\text{K)}$. The selected linear-trim anti-surge globe valve has $x_T = 0.70$ and $F_p = 1.0$.
>
> (a) Check whether the recycle valve is choked, compute $C_{v,\text{surge}}$ using IEC 60534-2-1, and find the design valve capacity $C_{v,\max}$ using a $2.0\times$ sizing factor.
> (b) Compute the steady-state heat rejection duty $\dot{Q}_{\text{rec}}$ required from the recycle cooler at full surge recycle flow.
>
> **Basis:** IEC 60534-2-1 / ISA-75.01 gas sizing equation ($N_8 = 94.8$ for $W$ in $\text{kg/h}$, $P_1$ in $\text{bar abs}$, $T_1$ in $\text{K}$); constant $c_p$ across recycle cooler.
>
> **Step 1. Check valve choking condition ($x$ vs. $F_\gamma x_T$) and compute expansion factor $Y$.**
> $$F_\gamma = \frac{k}{1.40} = \frac{1.28}{1.40} = 0.9143$$
> $$x = \frac{P_1 - P_2}{P_1} = \frac{35.0\ \text{bar} - 14.0\ \text{bar}}{35.0\ \text{bar}} = 0.6000$$
> $$x_{\text{choke}} = F_\gamma x_T = 0.9143 \times 0.70 = 0.6400$$
> Since $x = 0.6000 < x_{\text{choke}} = 0.6400$, the flow through the valve is **subcritical (not choked)**, so $x_{\text{eff}} = 0.6000$.
> $$Y = 1 - \frac{x_{\text{eff}}}{3 F_\gamma x_T} = 1 - \frac{0.6000}{3(0.6400)} = 1 - 0.3125 = 0.6875$$
>
> **Step 2. Solve for $C_{v,\text{surge}}$ and design $C_{v,\max}$.**
> $$W = (12.0\ \text{kg/s})(3600\ \text{s/h}) = 43{,}200\ \text{kg/h}$$
> $$C_{v,\text{surge}} = \frac{W}{N_8 F_p P_1 Y \sqrt{\frac{x_{\text{eff}} MW}{T_1 Z}}} = \frac{43{,}200}{(94.8)(1.0)(35.0)(0.6875)\sqrt{\frac{0.6000 \times 19.0}{410 \times 0.95}}}$$
> $$C_{v,\text{surge}} = \frac{43{,}200}{2281.1 \times 0.17108} = \frac{43{,}200}{390.26} = 110.7$$
> Applying the $2.0\times$ anti-surge sizing factor:
> $$C_{v,\max} = 2.0 \times 110.7 = 221.4$$
>
> **Step 3. Compute the recycle cooler heat rejection duty $\dot{Q}_{\text{rec}}$.**
> $$\dot{Q}_{\text{rec}} = \dot{m}_{\text{surge}} c_p (T_d - T_s) = (12.0\ \text{kg/s})\left(2.35\ \frac{\text{kJ}}{\text{kg}\cdot\text{K}}\right)(410\ \text{K} - 308\ \text{K}) = 2876.4\ \text{kW} \approx 2.88\ \text{MW}$$
>
> > [!success] Answer
> > (a) Subcritical ($x = 0.600 < x_{\text{choke}} = 0.640$); $C_{v,\text{surge}} = 110.7$, so $C_{v,\max} = 221.4$ (select next standard trim size, e.g., $C_v \approx 230\text{ to }250$).
> > (b) Recycle cooler duty $\dot{Q}_{\text{rec}} = 2876\ \text{kW}$ ($2.88\ \text{MW}$).

---

## 5. Capacity control and transient protection

Operating a compressor safely means both keeping it off the surge line during steady turndown and surviving sudden plant trips. Section 7.4 of [[Compressors]] listed the main capacity-control methods; comparing them quantitatively on the performance map shows why process plants pay a large premium for variable-speed drivers and inlet guide vanes.

### 5.1 Comparing capacity control strategies

When downstream process flow demand drops from rated capacity $\dot{m}_d$ to a lower value $\dot{m}_{\text{proc}}$, the plant has four main ways to match demand *(Bloch Ch. 10; Boyce Ch. 6)*:

1. **Variable-speed control (VFD motor or gas/steam turbine):** Slowing shaft speed $N$ shifts the operating point downward along the system resistance curve, staying near the peak efficiency island while both head ($H_p \propto N^2$) and flow ($Q \propto N$) drop together. Power scales roughly as $P \propto N^3$, so speed control is the most energy-efficient method.
2. **Variable inlet guide vanes (IGVs):** Swiveling stationary vanes at the impeller eye imparts positive **pre-whirl** ($c_{u1} > 0$) in the direction of rotation. By the Euler turbomachinery equation ($w = U_2 c_{u2} - U_1 c_{u1}$ from [[Compressors]] Section 5), positive pre-whirl lowers stage head and shifts the Surge Limit Line to the left, giving wider stable turndown at constant shaft speed with moderate efficiency loss.
3. **Suction throttling:** Partially closing a butterfly valve upstream of the suction nozzle lowers $p_{01}$ (and thus $\delta$ and gas density $\rho_1$) to cut mass flow while keeping volumetric flow above surge. It is inexpensive to install, but the pressure drop across the throttle valve wastes compression power.
4. **Anti-surge recycle (constant speed):** Once flow hits the Surge Control Line, the anti-surge valve opens and recirculates gas around the machine. The compressor still compresses the full SCL flow rate against full discharge head, and the extra work paid to compress the recycled stream is thrown away as heat in the recycle cooler.

### 5.2 Emergency shutdown (ESD) and rotor coastdown

The most dangerous transient in a compressor's life is an **Emergency Shutdown (ESD)** or sudden loss of driver power. The instant the driver trips, aerodynamic torque decelerates the rotor according to:

$$J \frac{d\omega}{dt} = -T(\omega)$$

Because aerodynamic torque in a turbomachine scales approximately with speed squared ($T(\omega) = T_0 (\omega / \omega_0)^2$, where $T_0 = P_0 / \omega_0$ is initial shaft torque), integrating from $\omega_0$ at $t = 0$ yields the coastdown law *(Kurz & White 2004)*:

$$\frac{\omega(t)}{\omega_0} = \frac{1}{1 + t / \tau_c}, \qquad \tau_c = \frac{J \omega_0^2}{P_0}$$

where $J$ is the total polar moment of inertia of the rotor-driver train ($\text{kg}\cdot\text{m}^2$), $\omega_0 = 2\pi N_0 / 60$ is initial angular speed ($\text{rad/s}$), $P_0$ is initial shaft power ($\text{W}$), and $\tau_c$ is the characteristic coastdown time constant ($\text{s}$).

Because compressor head falls as $\omega^2$, a **15% loss of rotational speed** ($\omega/\omega_0 = 0.85$) cuts the compressor's maximum head capability to $0.85^2 = 72\%$ of its initial value. Meanwhile, the discharge check valve slams shut and traps full discharge pressure $P_d$ in the downstream plenum $V_p$. If the anti-surge valve cannot open and depressurize $V_p$ faster than the rotor drops to that critical speed, the compressor will surge violently during coastdown. That is why high-speed, low-inertia trains require a close-coupled **hot gas bypass valve (HGBV)** opening in under $1\ \text{s}$ (Figure 4).

![[surge-05-capacity-control-and-esd.webp|580]]
*Left: capacity turndown at 65% load comparing constant-speed recycle (Case A) against variable-speed control (Case B). Right: ESD rotor speed and head-capability decay curves from Worked Example 5.*

### 5.3 Parallel and series compressor coordination

When two or more centrifugal compressors discharge into a common header in **parallel**, small differences in impeller wear, speed, or suction temperature cause one machine to carry more flow while the weaker machine is pushed left toward surge. If a simple flow-balancing controller tries to force equal mass flow ($\dot{m}_1 = \dot{m}_2$) on two non-identical machines, the smaller or dirtier unit may cross its SCL and open its recycle valve while the other still has plenty of spare capacity. Modern multi-train load-sharing controllers therefore balance **equal distance to surge** ($DEV_1 = DEV_2$), driving both machines toward their respective Surge Control Lines simultaneously so neither unit wastes power recycling prematurely *(Bloch Ch. 12)*.

> [!tip] Quick fact
> - **Efficiency ranking for capacity turndown (best to worst):** Variable speed $>$ Inlet guide vanes (IGVs) $>$ Suction throttling $>$ Discharge throttling / Continuous recycle.
> - During an **ESD power trip**, head capability drops as $N^2$, so a 15% speed drop cuts available head by **28%**; the anti-surge valve must depressurize the trapped discharge volume faster than that coastdown time.
> - Parallel compressor load-sharing controllers equalize **surge deviation ($DEV_1 = DEV_2$)** rather than equal mass flow.

> [!example] Worked Example 5. Variable-speed vs. recycle power and ESD coastdown time (built on Section 5)
> A centrifugal process compressor has a rated design point of $\dot{m}_d = 20.0\ \text{kg/s}$, polytropic head $H_{p,d} = 110.0\ \text{kJ/kg}$, and polytropic efficiency $\eta_{p,d} = 0.80$ at $N_0 = 9000\ \text{rpm}$. Process demand drops to $\dot{m}_{\text{proc}} = 13.0\ \text{kg/s}$ (65% load), where the system requires $H_{p,\text{req}} = 85.0\ \text{kJ/kg}$.
>
> (a) Under **constant-speed operation**, the Surge Control Line sits at $\dot{m}_{\text{comp},A} = 16.5\ \text{kg/s}$ with $H_{p,A} = 113.0\ \text{kJ/kg}$ and $\eta_{p,A} = 0.78$, so the anti-surge valve recycles the excess $3.5\ \text{kg/s}$. Under **variable-speed operation**, the compressor slows down to deliver $\dot{m}_{\text{proc}} = 13.0\ \text{kg/s}$ directly at $H_{p,B} = 85.0\ \text{kJ/kg}$ and $\eta_{p,B} = 0.79$ with the recycle valve closed. Compare the gas shaft power (neglecting mechanical losses) for both cases and find the power saved.
> (b) The rotor-driver assembly has polar moment of inertia $J = 28.0\ \text{kg}\cdot\text{m}^2$. During a sudden driver trip from rated load ($P_0 = P_{\text{rated}}$), find the coastdown time constant $\tau_c$ and the time $t_{85}$ for the rotor to drop to 85% speed. Compare $t_{85}$ against a 2.0-second anti-surge valve opening time.
>
> **Basis:** Polytropic gas power $P = \dot{m} H_p / \eta_p$; quadratic aerodynamic deceleration torque during ESD coastdown *(Kurz & White 2004)*.
>
> **Step 1. Compute rated power and compare Case A (constant speed + recycle) vs. Case B (variable speed).**
> $$P_{\text{rated}} = \frac{\dot{m}_d H_{p,d}}{\eta_{p,d}} = \frac{(20.0\ \text{kg/s})(110.0\ \text{kJ/kg})}{0.80} = 2750.0\ \text{kW}$$
> $$P_A = \frac{\dot{m}_{\text{comp},A} H_{p,A}}{\eta_{p,A}} = \frac{(16.5\ \text{kg/s})(113.0\ \text{kJ/kg})}{0.78} = 2390.4\ \text{kW}$$
> $$P_B = \frac{\dot{m}_{\text{proc}} H_{p,B}}{\eta_{p,B}} = \frac{(13.0\ \text{kg/s})(85.0\ \text{kJ/kg})}{0.79} = 1398.7\ \text{kW}$$
> $$\Delta P_{\text{saved}} = P_A - P_B = 2390.4\ \text{kW} - 1398.7\ \text{kW} = 991.7\ \text{kW} \quad (41.5\%\ \text{reduction})$$
>
> **Step 2. Compute ESD coastdown time constant $\tau_c$ and time to 85% speed ($t_{85}$).**
> $$\omega_0 = \frac{2\pi N_0}{60} = \frac{2\pi (9000\ \text{rev/min})}{60\ \text{s/min}} = 942.48\ \text{rad/s}$$
> $$\tau_c = \frac{J \omega_0^2}{P_0} = \frac{(28.0\ \text{kg}\cdot\text{m}^2)(942.48\ \text{rad/s})^2}{2{,}750{,}000\ \text{W}} = 9.044\ \text{s}$$
> From $\omega(t)/\omega_0 = 1 / (1 + t/\tau_c) = 0.85$:
> $$t_{85} = \tau_c \left(\frac{1}{0.85} - 1\right) = (9.044\ \text{s})(0.17647) = 1.60\ \text{s}$$
> Because the rotor loses 15% speed (28% head) in **$1.60\ \text{s}$**, a standard 2.0-second recycle valve is too slow to prevent an ESD surge; this train needs either a faster actuator ($\le 1.0\ \text{s}$ opening) or a close-coupled hot gas bypass valve.
>
> > [!success] Answer
> > (a) Constant speed + recycle: $P_A = 2390\ \text{kW}$; Variable speed: $P_B = 1399\ \text{kW}$; Power saved = **$992\ \text{kW}$ ($41.5\%$)**.
> > (b) $\tau_c = 9.04\ \text{s}$, $t_{85} = 1.60\ \text{s}$ (faster than a 2.0 s valve, so a faster ASV or close-coupled HGBV is required).

---

## 6. Self-checks

> [!question]- 1. Why can a compressor be statically stable on the positively sloped side of its characteristic yet still enter violent surge?
> > [!success]- Answer
> > Static stability only checks whether the steady-state compressor slope is less than the throttle slope ($dp_c/d\dot{m} < dp_{\text{sys}}/d\dot{m}$). Dynamic stability accounts for the acoustic inertance of the compressor duct ($L_c/A_c$) and pneumatic compliance of the downstream plenum ($V_p$). On the positively sloped branch, the compressor adds oscillation energy each cycle; when the Greitzer parameter $B > B_{\text{cr}}$, that energy exceeds throttle damping and oscillations grow into surge.

> [!question]- 2. A constant-speed air compressor runs at $N = 10{,}000\ \text{rpm}$. Ambient air cools from $308\ \text{K}$ ($35^\circ\text{C}$) during the afternoon to $278\ \text{K}$ ($5^\circ\text{C}$) at night. By what percentage does corrected speed $N_{\text{corr}}$ change, and which way does the operating point move on the map?
> > [!success]- Answer
> > Since $N_{\text{corr}} = N / \sqrt{\theta} \propto 1 / \sqrt{T_{01}}$, the ratio is $\sqrt{308 / 278} = 1.0526$, a **$+5.26\%$** increase in corrected speed. The machine behaves as if spinning 5.3% faster: pressure ratio and mass flow rise, and the steeper speed line narrows the volumetric margin between surge and choke.

> [!question]- 3. Why is the suction flow orifice/Venturi placed upstream of the compressor (inside the recycle loop) instead of on the discharge header downstream of the check valve?
> > [!success]- Answer
> > The anti-surge controller must measure the total flow passing through the compressor impellers (process flow plus recycle flow). A flow meter downstream of the recycle takeoff or check valve only sees net process flow and would never detect the stabilizing recycle flow when the ASV opens.

> [!question]- 4. Why does an anti-surge controller use PI + open-loop Recycle Trip rather than a standard PID loop?
> > [!success]- Answer
> > Differential-pressure flow signals ($\Delta P_o$) carry high-frequency turbulence noise. Differentiating that noise in a D term causes severe valve chatter and actuator wear. Fast upset arrest is achieved cleanly by the open-loop Recycle Trip step jump when the operating point crosses the RTL.

> [!question]- 5. If suction volumetric flow through an orifice drops by 10% at constant suction density, by what percentage does the orifice differential pressure $\Delta P_o$ drop?
> > [!success]- Answer
> > Because $\Delta P_o \propto Q_s^2$, a flow ratio of $0.90$ gives $\Delta P_{o2} / \Delta P_{o1} = 0.90^2 = 0.81$, a **$19.0\%$** drop in $\Delta P_o$. That quadratic sensitivity is why $q_r^2 = \Delta P_o / P_s$ responds strongly near the surge line without needing a noisy square-root extraction.

> [!question]- 6. Why must an anti-surge valve be fail-open with linear trim, whereas many process control valves are fail-closed with equal-percentage trim?
> > [!success]- Answer
> > Loss of instrument air or power must open the recycle loop immediately to prevent severe compressor surge (fail-open). Linear trim ensures large, immediate recycle flow even at small valve lift (10-20% open) as soon as $DEV$ goes negative, whereas equal-percentage trim delivers too little flow at low lift.

> [!question]- 7. Why can a close-coupled hot gas bypass valve (HGBV) protect a compressor during an ESD trip when a cooled recycle loop cannot, yet the HGBV cannot be used for continuous turndown?
> > [!success]- Answer
> > During an ESD trip, the rotor loses head in roughly 1 to 2 seconds; the short close-coupled HGBV minimizes trapped discharge volume $V_p$ and depressurizes the discharge nozzle almost instantly. However, recycling uncooled discharge gas straight into the suction nozzle causes suction and discharge temperatures to escalate rapidly, so continuous turndown must route recycle gas through a cooler.

---

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Greitzer B-parameter and Helmholtz frequency
- **Spot it:** Given tip speed $U$ (or $D_2, N$), plenum volume $V_p$, duct area $A_c$, duct length $L_c$, and gas temperature $T_p$.
- **3-Minute Steps:**
  1. Find $U = \pi D_2 N / 60$ ($\text{m/s}$) and $a = \sqrt{k Z R T_p}$ ($\text{m/s}$).
  2. Compute $\omega_H = a \sqrt{A_c / (V_p L_c)}$ ($\text{rad/s}$) and $f_H = \omega_H / (2\pi)$ ($\text{Hz}$).
  3. Compute $B = \frac{U}{2a}\sqrt{\frac{V_p}{A_c L_c}}$. Compare against $B_{\text{cr}}$ (typically $0.4\text{ to }0.8$): $B > B_{\text{cr}}$ means surge; $B < B_{\text{cr}}$ means rotating stall.
- **Traps & conventions:** Always use **absolute temperature** $T_p$ in Kelvin and $R$ in $\text{J/(kg}\cdot\text{K)}$ (not $\text{kJ}$). Notice $V_p$ is in the numerator of $B$ and denominator of $\omega_H$.
- **Sanity check:** Typical industrial surge frequencies are $0.3\text{ to }5\ \text{Hz}$; deep-surge $B$ values are usually $> 1.0$.

### Pattern 2: Choked (stonewall) mass flow and gas-property map shift
- **Spot it:** Given limiting throat area $A^*$, inlet stagnation $p_{01}, T_{01}$, and gas properties ($MW, k, Z$), or asked how changing $MW$ or $T_{01}$ shifts $M_u$ and the map.
- **3-Minute Steps:**
  1. Compute $R = 8314.46 / MW$ and $a_1 = \sqrt{k Z R T_{01}}$.
  2. Find machine Mach number $M_u = U / a_1$.
  3. Compute choked mass flow $\dot{m}_{\max} = \frac{p_{01} A^*}{\sqrt{Z R T_{01}}} \sqrt{k}\left(\frac{2}{k+1}\right)^{\frac{k+1}{2(k-1)}}$ using $p_{01}$ in $\text{Pa}$!
- **Traps & conventions:** Using $p_{01}$ in $\text{kPa}$ instead of $\text{Pa}$ gives an answer $1000\times$ too small. Remember: **higher $MW$ lowers $a_1$ and raises $M_u$** (steeper, narrower map).
- **Sanity check:** For $k = 1.4$, $\sqrt{k}(2/(k+1))^{(k+1)/(2(k-1))} = 0.6847$; for $k = 1.29$, it is $0.6652$.

### Pattern 3: Surge margin and turndown conventions
- **Spot it:** Given operating point $(\dot{m}_{\text{op}}, r_{p,\text{op}})$ and surge point $(\dot{m}_{\text{surge}}, r_{p,\text{surge}})$ on the same speed line.
- **3-Minute Steps:**
  1. Check which definition the problem names.
  2. Flow turndown: $SM_{Q,\text{op}} = (\dot{m}_{\text{op}} - \dot{m}_{\text{surge}})/\dot{m}_{\text{op}}$.
  3. Surge-referenced flow margin: $SM_{Q,\text{surge}} = (\dot{m}_{\text{op}} - \dot{m}_{\text{surge}})/\dot{m}_{\text{surge}}$.
  4. Gas-turbine combined margin: $SM_{\text{comb}} = \frac{r_{p,\text{surge}}/\dot{m}_{\text{surge}}}{r_{p,\text{op}}/\dot{m}_{\text{op}}} - 1$.
- **Traps & conventions:** Never mix up the denominator ($\dot{m}_{\text{op}}$ vs. $\dot{m}_{\text{surge}}$); $SM_{Q,\text{surge}}$ is always numerically larger than $SM_{Q,\text{op}}$.
- **Sanity check:** At constant speed, $r_{p,\text{surge}} > r_{p,\text{op}}$ and $\dot{m}_{\text{surge}} < \dot{m}_{\text{op}}$, so every margin must be positive in the stable zone.

### Pattern 4: Invariant anti-surge coordinates ($h_r$, $q_r^2$, $S_s$, $DEV$)
- **Spot it:** Given suction/discharge pressures and temperatures ($P_s, T_s, P_d, T_d$), orifice differential $\Delta P_o$, SLL relation, and margin $b$.
- **3-Minute Steps:**
  1. Compute $R_c = P_d / P_s$ and $\sigma = \ln(T_d/T_s)/\ln(R_c)$ (absolute $P$ and $T$).
  2. Compute $h_r = (R_c^\sigma - 1)/\sigma$ and $(q_r^2)_{\text{op}} = \Delta P_o / P_s$ (same pressure units!).
  3. Evaluate $(q_r^2)_{\text{SLL}}$ from the given SLL curve, then $S_s = (q_r^2)_{\text{SLL}} / (q_r^2)_{\text{op}}$ and $DEV = 1 - S_s - b$.
  4. Decision: $DEV > 0 \implies$ safe (valve closed); $DEV < 0 \implies$ crossed SCL (valve opens).
- **Traps & conventions:** Gauge pressures ruin $R_c$ and $\Delta P_o / P_s$; always use absolute pressures and Kelvin.
- **Sanity check:** For $R_c \approx 2.0\text{ to }3.0$, $h_r$ is typically $0.8\text{ to }1.5$, and $\sigma$ is around $0.25\text{ to }0.40$.

### Pattern 5: Anti-surge valve $C_v$ and recycle cooler duty
- **Spot it:** Given surge mass flow $\dot{m}_{\text{surge}}$, $P_d$, $P_s$, $T_d$, $T_s$, $MW$, $Z$, $k$, $x_T$, and $c_p$.
- **3-Minute Steps:**
  1. Compute $F_\gamma = k / 1.40$, $x = (P_d - P_s)/P_d$, and $x_{\text{eff}} = \min(x, F_\gamma x_T)$.
  2. Compute $Y = 1 - x_{\text{eff}} / (3 F_\gamma x_T)$ (equals $2/3$ if choked).
  3. Convert $\dot{m}$ to $W\ (\text{kg/h})$ and $P_d$ to $\text{bar abs}$; solve $C_{v,\text{surge}} = W / [94.8\,F_p\,P_1\,Y\sqrt{x_{\text{eff}} MW / (T_1 Z)}]$.
  4. Multiply by $1.8\text{ to }2.2$ for $C_{v,\max}$, and compute cooler duty $\dot{Q}_{\text{rec}} = \dot{m}_{\text{surge}} c_p (T_d - T_s)$.
- **Traps & conventions:** Always verify whether $x \ge F_\gamma x_T$ before plugging into $Y$ and the square root; never use $x$ larger than $F_\gamma x_T$.
- **Sanity check:** Expansion factor $Y$ must lie strictly between $0.667$ (choked) and $1.000$ (low pressure drop).

---

## Appendix A. Formula sheet

### Surge dynamics and map similitude

| Quantity | Formula | Units / Notes |
|---|---|---|
| Static stability condition | $(dp_c/d\dot{m})_{\text{op}} < (dp_{\text{sys}}/d\dot{m})_{\text{op}}$ | Necessary, not sufficient for dynamic stability |
| Helmholtz resonator frequency | $\omega_H = a\sqrt{\dfrac{A_c}{V_p L_c}}$, $f_H = \dfrac{\omega_H}{2\pi}$ | $\text{rad/s}$, $\text{Hz}$; $a = \sqrt{k Z R T_p}$ |
| Greitzer $B$-parameter | $B = \dfrac{U}{2a}\sqrt{\dfrac{V_p}{A_c L_c}}$ | Dimensionless; $B > B_{\text{cr}}$ yields surge |
| Choked (stonewall) mass flow | $\dot{m}_{\max} = \dfrac{p_{01} A^*}{\sqrt{Z R T_{01}}}\sqrt{k}\left(\dfrac{2}{k+1}\right)^{\frac{k+1}{2(k-1)}}$ | $\text{kg/s}$ ($p_{01}$ in $\text{Pa}$, $R$ in $\text{J/(kg}\cdot\text{K)}$) |
| Machine Mach number | $M_u = \dfrac{U}{\sqrt{k Z R T_{01}}}$ | Dimensionless; $R = 8314.46 / MW$ |
| Corrected mass flow & speed | $\dot{m}_{\text{corr}} = \dfrac{\dot{m}\sqrt{\theta}}{\delta}$, $N_{\text{corr}} = \dfrac{N}{\sqrt{\theta}}$ | $\theta = T_{01}/288.15\ \text{K}$, $\delta = p_{01}/101.325\ \text{kPa}$ |
| Flow surge margin (turndown) | $SM_{Q,\text{op}} = \dfrac{\dot{m}_{\text{op}} - \dot{m}_{\text{surge}}}{\dot{m}_{\text{op}}} \times 100\%$ | Constant-speed API 617 turndown |
| Combined gas-turbine surge margin | $SM_{\text{comb}} = \left(\dfrac{r_{p,\text{surge}}/\dot{m}_{\text{surge}}}{r_{p,\text{op}}/\dot{m}_{\text{op}}} - 1\right) \times 100\%$ | Constant-speed axial compressor metric |

### Invariant anti-surge control and valve sizing

| Quantity | Formula | Units / Notes |
|---|---|---|
| Polytropic temperature exponent | $\sigma = \dfrac{n-1}{n} = \dfrac{\ln(T_d/T_s)}{\ln(P_d/P_s)}$ | Dimensionless ($T$ in $\text{K}$, $P$ absolute) |
| Reduced polytropic head | $h_r = \dfrac{H_p}{Z_s R T_s} = \dfrac{R_c^\sigma - 1}{\sigma}$ | Dimensionless ($R_c = P_d / P_s$) |
| Reduced suction flow squared | $q_r^2 = \dfrac{\Delta P_o}{P_s}$ | Dimensionless (same pressure units) |
| Surge proximity parameter | $S_s = \dfrac{(q_r^2)_{\text{SLL}}(h_r)}{(q_r^2)_{\text{op}}}$ | $S_s = 1$ on SLL, $< 1$ safe, $> 1$ surge |
| Control deviation | $DEV = 1 - S_s - b$ | $DEV = 0$ on SCL; $< 0$ opens ASV |
| IEC 60534 gas valve sizing | $W = 94.8\,F_p\,C_v\,P_1\,Y\sqrt{\dfrac{x_{\text{eff}} MW}{T_1 Z}}$ | $W$ in $\text{kg/h}$, $P_1$ in $\text{bar abs}$, $T_1$ in $\text{K}$ |
| Valve expansion factor & choke | $x_{\text{eff}} = \min\!\left(\dfrac{P_1-P_2}{P_1},\, F_\gamma x_T\right)$, $Y = 1 - \dfrac{x_{\text{eff}}}{3 F_\gamma x_T}$ | $F_\gamma = k/1.40$; $Y = 2/3$ at choke |
| Anti-surge valve design capacity | $C_{v,\max} = (1.8\text{ to }2.2)\,C_{v,\text{surge}}$ | Linear trim, fail-open, $\le 2\ \text{s}$ open |
| Recycle cooler heat load | $\dot{Q}_{\text{rec}} = \dot{m}_{\text{rec}} c_p (T_d - T_s)$ | $\text{kW}$ ($\dot{m}$ in $\text{kg/s}$, $c_p$ in $\text{kJ/(kg}\cdot\text{K)}$) |
| ESD rotor coastdown | $\dfrac{\omega(t)}{\omega_0} = \dfrac{1}{1 + t/\tau_c}$, $\tau_c = \dfrac{J \omega_0^2}{P_0}$ | $\tau_c$ in $\text{s}$, $J$ in $\text{kg}\cdot\text{m}^2$, $P_0$ in $\text{W}$ |

---

## Appendix B. Board traps

1. **Confusing rotating stall with surge.** Rotating stall is local to the blade row with steady positive net flow; surge is a global, one-dimensional flow oscillation (often reversing) governed by the compressor plus its downstream volume $V_p$.
2. **Assuming static stability guarantees dynamic stability.** A compressor can satisfy $dp_c/d\dot{m} < dp_{\text{sys}}/d\dot{m}$ on the positive-slope branch and still enter surge if $B > B_{\text{cr}}$.
3. **Putting $V_p$ on the wrong side of the Greitzer $B$-parameter.** Larger downstream plenum volume $V_p$ **increases** $B$ ($B \propto \sqrt{V_p}$) and makes surge more violent, while **lowering** the Helmholtz frequency ($\omega_H \propto 1/\sqrt{V_p}$).
4. **Getting the molecular-weight shift backward.** Heavier gas (higher $MW$) lowers the speed of sound $a_1$, which **increases** machine Mach number $M_u$, steepens the speed line, raises pressure ratio, and narrows the volumetric operating range.
5. **Mixing up the four surge-margin denominators.** Flow turndown divides by $\dot{m}_{\text{op}}$, controller offset divides by $\dot{m}_{\text{surge}}$, and gas-turbine $SM_{\text{comb}}$ uses the ratio $r_p/\dot{m}$. Never compare two percentages without confirming identical definitions.
6. **Using gauge pressures or Celsius in $R_c$, $\sigma$, or $q_r^2$.** Every ratio ($P_d/P_s$, $T_d/T_s$, $\Delta P_o / P_s$) requires absolute pressure and absolute temperature (Kelvin).
7. **Placing the anti-surge flow meter downstream of the discharge check valve.** The flow meter must sit inside the recycle loop (normally at suction) so it measures total impeller flow (process plus recycle gas).
8. **Specifying fail-closed or equal-percentage trim for an anti-surge valve.** An ASV must be **fail-open** (loss of air protects the compressor) with **linear trim** (immediate recycle flow at low lift).
9. **Using a standard PID controller with derivative action on flow $\Delta P_o$.** Turbulent $\Delta P_o$ noise causes derivative chatter; anti-surge loops use PI + open-loop Recycle Trip with anti-reset windup.
10. **Forgetting to check $x$ against $F_\gamma x_T$ in gas valve sizing.** Plugging an unclipped $x > F_\gamma x_T$ into $Y$ and the square root produces an unphysical $Y < 2/3$ and under-sizes the valve.
11. **Using a close-coupled hot gas bypass valve for continuous turndown.** Uncooled recycle overheats the compressor rapidly; HGBV is strictly for short-duration ESD coastdown protection, whereas continuous turndown requires a cooled recycle loop.
12. **Balancing parallel compressors on equal mass flow.** Identical mass flows on non-identical or unevenly fouled parallel compressors can drive one into surge while the other has spare margin; load sharing must equalize surge deviation ($DEV_1 = DEV_2$).

---

## Appendix C. Source index and figure specifications

### Source index

| Source | Scope used in this pack | Sections |
|---|---|---|
| S. L. Dixon & C. A. Hall, *Fluid Mechanics and Thermodynamics of Turbomachinery* (7th ed., 2014), Ch. 7-8 | Rotating stall propagation, surge stability criteria, choke physics, compressor map similitude | Sections 1, 2 |
| E. M. Greitzer, *Surge and Rotating Stall in Axial Flow Compressors*, ASME J. Eng. Power 98(2), 1976 | Lumped-parameter Helmholtz model, $B$-parameter, critical $B_{\text{cr}}$, stall vs. surge bifurcation | Section 1 |
| Meherwan P. Boyce, *Gas Turbine Engineering Handbook* (4th ed., 2012), Ch. 5-6 | Deep surge limit cycle, axial/centrifugal surge margin definitions, capacity control | Sections 1, 2, 5 |
| Heinz P. Bloch, *A Practical Guide to Compressor Technology* (2nd ed., 2006), Ch. 10-12 | Performance map shifts, invariant anti-surge control lines (SCL/RTL/SLL/SOL), recycle loops, parallel load sharing | Sections 2, 3, 4, 5 |
| R. Kurz & R. C. White, *Surge Avoidance in Gas Compression Systems*, ASME J. Turbomach. 126(4), 2004 | Invariant reduced coordinates, cooled recycle vs. HGBV, ASV sizing ($1.8\text{ to }2.2\times$) and stroke speed, ESD coastdown | Sections 3, 4, 5 |
| API Standard 617 (8th ed.) & ASME PTC 10 | Turndown, surge margin conventions, real-gas aerodynamic similitude | Sections 2, 3 |
| IEC 60534-2-1 / ISA-75.01 | Compressible gas control valve sizing ($C_v$, $F_\gamma$, $x_T$, $Y$) | Section 4 |
| Prerequisite vault packs: [[Compressors]] (Sec. 7) & [[Control systems]] (Sec. 1, 4, 6) | Notation continuity ($r_p, \dot{m}_{\text{corr}}, N_{\text{corr}}, \theta, \delta$, 4-20 mA live zero, PI control, BIBO stability) | All sections |

### Figure inventory (`Images/`)

| File | Section | Description and data basis |
|---|---|---|
| `surge-01-rotating-stall-and-surge-cycle.webp` | Section 1 | Two-panel schematic: (a) rotating stall propagation across a blade cascade; (b) deep surge limit cycle A-B-C-D-E with flow reversal on the $r_p$ vs. $\dot{m}$ plane |
| `surge-02-compressor-map-and-margins.webp` | Section 2 | Quantitative centrifugal compressor map (70% to 105% corrected speed lines, $\eta_p$ islands, SLL, SCL, choke limit) plotted for Worked Example 2 |
| `surge-03-invariant-antisurge-lines.webp` | Section 3 | Invariant anti-surge control map ($h_r$ vs. $q_r^2 = \Delta P_o / P_s$) with nested SCL, RTL, SLL, SOL lines and Worked Example 3 points ($OP_1, OP_2$) |
| `surge-04-antisurge-pid-and-loop.webp` | Section 4 | Industrial P&ID schematic of a centrifugal compressor cooled-recycle and close-coupled HGBV anti-surge control loop with 4-20 mA instrumentation and PIC decoupling |
| `surge-05-capacity-control-and-esd.webp` | Section 5 | Two-panel plot of Worked Example 5: (a) constant-speed recycle vs. variable-speed turndown on the head-flow map; (b) ESD rotor coastdown speed and head-capability decay |
