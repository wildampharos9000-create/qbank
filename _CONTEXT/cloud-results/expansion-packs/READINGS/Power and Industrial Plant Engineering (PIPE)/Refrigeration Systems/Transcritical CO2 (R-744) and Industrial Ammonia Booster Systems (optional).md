---
type: reading-pack
area: Power and Industrial Plant Engineering
subject: Refrigeration Systems
topic: "Vapor-compression cycle"
subtopic:
  - "Cycle analysis & COP"
  - "Cycle modifications"
semester: 3rd Year - 2nd Semester
board-subject: PIPE
status: unread
concepts:
  - transcritical CO2 (R-744) cycle
  - gas cooler and pseudocritical region
  - optimum high-side gas-cooler pressure
  - high-pressure expansion valve (HPV)
  - transcritical CO2 booster rack
  - flash-gas bypass valve (FGBV) vs parallel compression
  - multi-ejector expansion and adiabatic gas cooling
  - industrial ammonia (R-717) two-stage booster system
  - open flash intercooler vs closed-coil intercooler
  - liquid overfeed (pumped liquid recirculation) and circulation ratio
  - ammonia oil pots and immiscible oil drainage
  - low-charge NH3/CO2 industrial cascade system
  - CO2 standstill pressure and triple-point dry-ice hazard
  - ANSI/IIAR 2 and ASHRAE 15 ammonia machinery room ventilation
sources:
  - "ASHRAE Handbook: Refrigeration (SI), Ch. 2 Ammonia Refrigeration Systems and Ch. 3 Carbon Dioxide Refrigeration Systems"
  - "ANSI/IIAR 2-2021, Standard for Design of Closed-Circuit Ammonia Refrigeration Systems"
  - "ANSI/ASHRAE Standard 15, Safety Standard for Refrigeration Systems"
  - "G. Lorentzen (1994), Revival of carbon dioxide as a refrigerant, International Journal of Refrigeration 17(5):292-301"
  - "S. M. Liao, T. S. Zhao, and A. Jakobsen (2000), A correlation of optimal heat rejection pressures in transcritical carbon dioxide cycles, Applied Thermal Engineering 20(9):831-841"
  - "F. Kauf (1999), Determination of the optimum high pressure for transcritical CO2 refrigeration cycles, International Journal of Thermal Sciences 38(4):325-330"
  - "R. Span and W. Wagner (1996), A new equation of state for carbon dioxide, J. Phys. Chem. Ref. Data 25(6):1509-1596"
  - "C. P. Arora, Refrigeration and Air Conditioning, 3rd ed. (McGraw-Hill, 2009), Ch. 4 and Ch. 9"
tags:
  - pipe
  - refrigeration-systems
  - reading-pack
  - optional
  - transcritical-co2
  - r-744
  - ammonia-booster
  - r-717
  - liquid-overfeed
  - iiar-2
needs:
  - "[[Multi-Stage, Cascade, and Absorption Refrigeration]]"
  - "[[Refrigerants - ASHRAE Numbering, Properties, Safety Groups, Brines, and Phase-Out Protocols]]"
---

# Transcritical CO2 (R-744) and Industrial Ammonia Booster Systems (optional)

> [!abstract] Overview
> - **Section 1** compares R-744 ($\text{CO}_2$) and R-717 ($\text{NH}_3$) as the two dominant natural refrigerants after the Kigali HFC phase-down and maps why their saturation domes force fundamentally different high-lift architectures.
> - **Section 2** develops transcritical $\text{CO}_2$ thermodynamics, supercritical gas cooling, the pseudocritical $c_p$ peak, dry-ice triple-point limits, and optimum gas-cooler pressure $P_{\text{opt}}$ (Worked Example 1).
> - **Section 3** builds the commercial transcritical $\text{CO}_2$ booster rack (LT + MT evaporators, HPV, intermediate flash receiver) and compares flash-gas bypass against parallel compression, ejectors, and adiabatic gas cooling for tropical climates (Worked Example 2).
> - **Section 4** covers industrial ammonia two-stage booster plants, why single-stage ammonia fails at $-35{}^\circ\text{C}$, booster vs. high-stage displacement ratios, and open flash intercoolers (Worked Example 3).
> - **Section 5** explains liquid overfeed (pumped recirculation), ammonia oil pots with self-closing valves, and low-charge $\text{NH}_3/\text{CO}_2$ industrial cascade plants (Worked Example 4).
> - **Section 6** summarizes high-pressure $\text{CO}_2$ standstill hazards and ANSI/IIAR 2 plus ASHRAE 15 machinery-room safety rules for ammonia (Worked Example 5).
> - **Section 7** provides six folded self-checks, followed by the Board-Exam Solving Guide (Under 3 Minutes) and Appendices A through C.

**Sources.** This optional advanced pack draws on authoritative refrigeration references: *ASHRAE Handbook: Refrigeration* (Ch. 2 *Ammonia Refrigeration Systems* and Ch. 3 *Carbon Dioxide Refrigeration Systems*, cited as *ASHRAE Refrig.*), *ANSI/IIAR 2-2021* (*Standard for Design of Closed-Circuit Ammonia Refrigeration Systems*, cited as *IIAR 2*), *ANSI/ASHRAE Standard 15* (*Safety Standard for Refrigeration Systems*), Lorentzen (1994), Kauf (1999), Liao, Zhao, and Jakobsen (2000), and *Arora* (3rd ed.). All thermodynamic properties for R-744 and R-717 follow the Span-Wagner (1996) and Tillner-Roth equations of state (NIST REFPROP standard).

**How to read this pack.** Sections 1, 2, and 3 treat carbon dioxide (R-744) from its supercritical $\log P$-$h$ geometry to full supermarket booster racks. Sections 4 and 5 treat industrial ammonia (R-717) two-stage boosters, pumped liquid overfeed, and hybrid $\text{NH}_3/\text{CO}_2$ cascades. Section 6 covers the pressure ratings, relief limits, and ventilation calculations for both plants. Work through Examples 1 to 5 in sequence before testing yourself on Section 7.

**Assumed background.** You should already know two-stage flash intercooling, optimum intermediate pressure $P_{\text{int}} = \sqrt{P_1 P_4}$, and cascade condenser energy balances from [[Multi-Stage, Cascade, and Absorption Refrigeration]], plus ASHRAE Standard 34 safety groups (A1 vs. B2L), material compatibility, oil miscibility, and Kigali Amendment drivers from [[Refrigerants - ASHRAE Numbering, Properties, Safety Groups, Brines, and Phase-Out Protocols]].

## 1. Why modern natural refrigerants require non-standard cycles

Walk into the back machinery room of a modern cold-storage warehouse or a large supermarket built after the Kigali Amendment HFC phase-down covered in [[Refrigerants - ASHRAE Numbering, Properties, Safety Groups, Brines, and Phase-Out Protocols]]. You will rarely find a single-stage synthetic HFC rack serving deep-freeze rooms anymore. Instead, commercial food retail relies heavily on **carbon dioxide (R-744)** booster racks operating at $90$ to $120\text{ bar}$ on the high side, while large industrial blast freezers and ice plants rely on **ammonia (R-717)** two-stage booster plants built from welded carbon-steel pipe and massive pressure vessels.

Both fluids are inorganic natural refrigerants ($\text{ODP} = 0$, $\text{GWP} = 1$ for R-744 and $\text{GWP} = 0$ for R-717), yet neither fits neatly inside the textbook single-stage subcritical cycle when ambient temperatures sit between $32{}^\circ\text{C}$ and $40{}^\circ\text{C}$ (typical tropical Philippine conditions). Their thermodynamic limits force two opposite engineering adaptations:

- **R-744 ($\text{CO}_2$) hits its critical ceiling:** With a critical temperature of only $T_c = 30.98{}^\circ\text{C}$ ($P_c = 73.77\text{ bar}$), $\text{CO}_2$ cannot condense against $35{}^\circ\text{C}$ ambient air. Heat rejection must occur above the critical point as a **transcritical** dense-gas cooling process *(Lorentzen 1994, p. 294; ASHRAE Refrig. Ch. 3, p. 3.1)*.
- **R-717 ($\text{NH}_3$) hits thermal and vacuum limits:** Ammonia stays far below its critical point ($T_c = 132.41{}^\circ\text{C}$), so it condenses subcritically with ease. At $-35{}^\circ\text{C}$ evaporating, however, its pressure drops below atmospheric ($93.0\text{ kPa}$, below its $-33.32{}^\circ\text{C}$ normal boiling point) and its high isentropic exponent ($\gamma \approx 1.31$) drives single-stage discharge temperatures above $200{}^\circ\text{C}$; those temperatures coke compressor oil and warp discharge valves *(ASHRAE Refrig. Ch. 2, p. 2.1; Arora Ch. 4, p. 147)*.

| Property / Engineering Metric | R-744 (Carbon Dioxide, $\text{CO}_2$) | R-717 (Ammonia, $\text{NH}_3$) | Engineering Consequence |
|---|---|---|---|
| **Molecular weight $M$** | $44.01\text{ kg/kmol}$ | $17.03\text{ kg/kmol}$ | R-744 vapor is $1.53\times$ heavier than air (pools low); R-717 is $0.59\times$ air (rises high). |
| **ASHRAE 34 safety group** | **A1** (low toxicity, non-flammable) | **B2L** (high toxicity, mildly flammable) | R-744 can pipe directly into occupied retail stores; R-717 is restricted to machinery rooms and industrial spaces. |
| **Critical point ($T_c$, $P_c$)** | $30.98{}^\circ\text{C}$, $73.77\text{ bar}$ | $132.41{}^\circ\text{C}$, $113.63\text{ bar}$ | R-744 runs transcritical in warm climates; R-717 always condenses subcritically. |
| **Triple point ($T_t$, $P_t$)** | $-56.56{}^\circ\text{C}$, $5.18\text{ bar}$ | $-77.65{}^\circ\text{C}$, $0.06\text{ bar}$ | R-744 forms **solid dry ice** if throttled or vented below $5.18\text{ bar}$. |
| **Normal boiling point (1 atm)** | Sublimes at $-78.5{}^\circ\text{C}$ | $-33.32{}^\circ\text{C}$ | R-717 enters vacuum below $-33.3{}^\circ\text{C}$; R-744 stays at $10.0\text{ bar}$ even at $-40{}^\circ\text{C}$. |
| **Latent heat $h_{fg}$ at $-35{}^\circ\text{C}$** | $312.6\text{ kJ/kg}$ | $1374.7\text{ kJ/kg}$ | R-717 needs tiny mass flow; R-744 has tiny specific volume ($0.032\text{ m}^3/\text{kg}$ vs. $1.217\text{ m}^3/\text{kg}$). |
| **Piping material** | K65 copper-iron alloy or stainless steel | Welded carbon steel or stainless steel | Copper is prohibited in R-717; standard soft copper cannot hold $120\text{ bar}$ R-744. |

*(Compiled from Span & Wagner 1996; ASHRAE Refrig. Ch. 2 and Ch. 3; ASHRAE Standard 34)*

> [!tip] Quick fact
> **Critical-point rule of thumb:** Any vapor-compression cycle whose heat-sink temperature exceeds $T_c$ must reject heat supercritically. For R-744 ($T_c = 30.98{}^\circ\text{C}$), every air-cooled plant in the Philippines operates transcritically during daytime ambient conditions.

![[ref-co2-nh3-01-ph-comparison.webp|620]]
*Fig. 1. Side-by-side $\log P$-$h$ saturation domes comparing (a) R-744 transcritical operation above $73.8\text{ bar}$ with its $5.18\text{ bar}$ triple-point dry-ice floor and (b) R-717 subcritical two-stage booster operation crossing into vacuum below $1.013\text{ bar}$ (computed from Span-Wagner and Tillner-Roth equations of state).*

## 2. Transcritical $\text{CO}_2$ (R-744) thermodynamics and optimum gas-cooler pressure

In a conventional subcritical condenser, refrigerant enters as superheated vapor, hits the saturation line, and dumps its latent heat at constant temperature and constant pressure until it becomes liquid. Replace that condenser with a finned-tube heat exchanger holding R-744 at $100\text{ bar}$ (well above $P_c = 73.77\text{ bar}$). No liquid meniscus forms inside the tubes. The fluid enters at roughly $107{}^\circ\text{C}$ as a hot supercritical gas and leaves at $40{}^\circ\text{C}$ as a dense, liquid-like supercritical fluid as its temperature falls continuously from inlet to outlet. Because no condensation occurs, engineers call this heat exchanger a **gas cooler**, not a condenser *(Lorentzen 1994, p. 294; ASHRAE Refrig. Ch. 3, p. 3.1)*.

> [!info] Transcritical Cycle
> A **transcritical refrigeration cycle** absorbs heat by subcritical two-phase boiling inside the evaporator ($P_{\text{evap}} < P_c$) and rejects heat by single-phase supercritical cooling inside a gas cooler ($P_{\text{gc}} > P_c$).
>
> Because the fluid crosses above the critical pressure during compression and back inside the two-phase dome during expansion, pressure and temperature are independent variables on the high-pressure side.
>
> *(Lorentzen 1994, p. 294; ASHRAE Refrig. Ch. 3, p. 3.1)*

> [!info] Pseudocritical Line
> The **pseudocritical temperature** $T_{\text{pc}}(P)$ at any supercritical pressure $P > P_c$ is the temperature where the isobaric specific heat capacity $c_p$ reaches a sharp local maximum.
>
> Across this narrow band, the fluid shifts rapidly from gas-like density to liquid-like density, producing the characteristic S-shaped inflection of supercritical isotherms on the $\log P$-$h$ chart.
>
> *(Span & Wagner 1996; ASHRAE Refrig. Ch. 3)*

### 2.1 Why an optimum gas-cooler pressure $P_{\text{opt}}$ exists

In a subcritical cycle, lowering the condensing pressure always raises COP because the saturation line slopes steadily to the left as pressure falls. Above the critical point, that rule breaks completely. Look at the $40{}^\circ\text{C}$ isotherm in Fig. 2(a):

1. **Too low ($P_{\text{gc}} = 85\text{ bar}$, just above $P_c$):** The $40{}^\circ\text{C}$ isotherm runs nearly flat across the top of the dome before curving downward. At $85\text{ bar}$, the fluid has not yet crossed its pseudocritical density jump, so the gas-cooler exit enthalpy $h_3$ stays high ($378.6\text{ kJ/kg}$). Throttling from state 3 drops into the two-phase dome at $78\%$ vapor quality. The specific refrigerating effect shrinks to $q_e = 56.6\text{ kJ/kg}$ and $\text{COP}$ falls to $0.83$.
2. **Near the knee ($P_{\text{gc}} = 100\text{ to }105\text{ bar}$):** Raising pressure from $85\text{ bar}$ to $100\text{ bar}$ moves state 3 across the flat knee of the S-shaped isotherm and drops $h_3$ from $378.6$ to $313.0\text{ kJ/kg}$. Specific cooling capacity $q_e$ more than doubles ($56.6 \to 122.1\text{ kJ/kg}$) while specific compressor work $w_c$ climbs only $16\%$ ($68.5 \to 79.6\text{ kJ/kg}$). As a result, $\text{COP}$ jumps from $0.83$ to $1.53$.
3. **Too high ($P_{\text{gc}} = 120\text{ bar}$):** Beyond the knee, the supercritical fluid becomes nearly incompressible and the isotherm turns almost vertical. Pushing pressure higher gains very little extra drop in $h_3$ while compressor work continues climbing linearly, so $\text{COP}$ bends back downward.

Mathematically, $\text{COP} = (h_1 - h_3)/(h_2 - h_1)$ peaks where the marginal fractional gain in refrigerating effect equals the marginal fractional increase in compressor work:

$$\left.\frac{\partial \text{COP}}{\partial P_{\text{gc}}}\right|_{t_e,\; t_{\text{gc,out}}} = 0 \implies \frac{-(\partial h_3 / \partial P_{\text{gc}})_{T}}{h_1 - h_3} = \frac{(\partial h_2 / \partial P_{\text{gc}})_{s,\eta}}{h_2 - h_1}$$

Because $P_{\text{gc}}$ is decoupled from $t_{\text{gc,out}}$, the system needs an active **high-pressure expansion valve (HPV)** at the gas-cooler outlet. Unlike a thermostatic expansion valve (which regulates evaporator superheat), the HPV continuously modulates its orifice to hold $P_{\text{gc}} = P_{\text{opt}}(t_{\text{gc,out}}, t_e)$ as outdoor air temperature changes through the day *(Kauf 1999, p. 326; Liao et al. 2000, p. 834)*.

> [!tip] Quick fact
> **Quick $P_{\text{opt}}$ estimator:** For air-cooled transcritical R-744 systems ($t_{\text{gc,out}} \approx 32{}^\circ\text{C}$ to $45{}^\circ\text{C}$), the optimum gas-cooler pressure climbs roughly **$2.6$ to $3.1\text{ bar}$ per $1{}^\circ\text{C}$** rise in gas-cooler outlet temperature: near **$90\text{ bar}$** at $35{}^\circ\text{C}$, **$105\text{ bar}$** at $40{}^\circ\text{C}$, and **$121\text{ bar}$** at $45{}^\circ\text{C}$ *(Kauf 1999, p. 328; Liao et al. 2000, p. 836)*.

### 2.2 The triple-point dry-ice hazard

One mechanical trap separates $\text{CO}_2$ servicing from every other refrigerant. Its triple point lies at **$5.18\text{ bar}$ ($-56.56{}^\circ\text{C}$)**, which is well above atmospheric pressure ($1.013\text{ bar}$). Liquid $\text{CO}_2$ cannot exist at $1\text{ atm}$: if a technician charges liquid $\text{CO}_2$ into an evacuated pipe below $5.18\text{ bar}$, or vents liquid through a manifold gauge, it flashes instantly into solid **dry ice** that plugs valves, filters, and sight glasses. Every $\text{CO}_2$ circuit must first be pressurized with **vapor $\text{CO}_2$** to at least $6$ to $8\text{ bar}$ before introducing any liquid charge *(ASHRAE Refrig. Ch. 3, p. 3.4)*.

![[ref-co2-nh3-02-transcritical-popt.webp|620]]
*Fig. 2. (a) S-shaped supercritical isotherms ($35{}^\circ\text{C}$, $40{}^\circ\text{C}$, $45{}^\circ\text{C}$) on the R-744 $\log P$-$h$ diagram showing why throttling from $85\text{ bar}$ yields far less cooling than throttling from $100\text{ bar}$; (b) COP versus gas-cooler pressure showing the sharp peak $P_{\text{opt}}$ for each gas-cooler outlet temperature at $t_e = -10{}^\circ\text{C}$, $\eta_{\text{is}} = 0.72$ (Span-Wagner EOS).*

> [!example] Worked Example 1. Transcritical R-744 Cycle Performance and Optimum Pressure Sensitivity
> A single-stage transcritical $\text{CO}_2$ refrigeration unit delivers $Q_e = 50\text{ kW}$ at an evaporating temperature of $t_e = -10{}^\circ\text{C}$ ($P_1 = 26.49\text{ bar}$, saturated vapor suction $h_1 = 435.14\text{ kJ/kg}$, $s_1 = 1.8985\text{ kJ/(kg}\cdot\text{K)}$). Under tropical Philippine daytime conditions, R-744 leaves the gas cooler at $t_{\text{gc,out}} = 40{}^\circ\text{C}$. The compressor has an isentropic efficiency of $\eta_{\text{is}} = 0.72$.
>
> Using the Span-Wagner R-744 properties tabulated below, compute the specific refrigerating effect $q_e$, specific compressor work $w_c$, mass flow rate $\dot{m}$, compressor shaft power $\dot{W}_c$, evaporator inlet vapor quality $x_4$, and $\text{COP}$ at three gas-cooler pressures: **(a)** $85\text{ bar}$, **(b)** $100\text{ bar}$, and **(c)** $120\text{ bar}$.
>
> | $P_{\text{gc}}$ (bar) | $h_{2s}$ (kJ/kg) | $h_3$ at $40{}^\circ\text{C}$ (kJ/kg) | $x_4$ at $26.49\text{ bar}$ |
> |---|---|---|---|
> | $85.0$ | $484.43$ | $378.56$ | $0.781$ |
> | $100.0$ | $492.42$ | $313.04$ | $0.528$ |
> | $120.0$ | $501.82$ | $296.06$ | $0.462$ |
>
> **Basis.** Steady-flow energy balances with negligible kinetic/potential energy changes and isenthalpic throttling ($h_4 = h_3$). Real discharge enthalpy follows $h_2 = h_1 + (h_{2s} - h_1)/\eta_{\text{is}}$.
>
> **Case (a): $P_{\text{gc}} = 85.0\text{ bar}$ (under-pressurized)**
>
> 1. **Actual compressor discharge enthalpy and work:**
>    $$h_2 = 435.14 + \frac{484.43 - 435.14}{0.72} = 503.60\text{ kJ/kg}$$
>    $$w_c = h_2 - h_1 = 503.60 - 435.14 = 68.46\text{ kJ/kg}$$
> 2. **Refrigerating effect, mass flow, power, and COP:**
>    $$q_e = h_1 - h_4 = 435.14 - 378.56 = 56.58\text{ kJ/kg}$$
>    $$\dot{m} = \frac{50\text{ kW}}{56.58\text{ kJ/kg}} = 0.8837\text{ kg/s}$$
>    $$\dot{W}_c = (0.8837\text{ kg/s})(68.46\text{ kJ/kg}) = 60.50\text{ kW}$$
>    $$\text{COP} = \frac{56.58}{68.46} = 0.826$$
>
> **Case (b): $P_{\text{gc}} = 100.0\text{ bar}$ (near optimum)**
>
> 1. **Actual compressor discharge enthalpy and work:**
>    $$h_2 = 435.14 + \frac{492.42 - 435.14}{0.72} = 514.70\text{ kJ/kg}$$
>    $$w_c = 514.70 - 435.14 = 79.56\text{ kJ/kg}$$
> 2. **Refrigerating effect, mass flow, power, and COP:**
>    $$q_e = 435.14 - 313.04 = 122.10\text{ kJ/kg}$$
>    $$\dot{m} = \frac{50\text{ kW}}{122.10\text{ kJ/kg}} = 0.4095\text{ kg/s}$$
>    $$\dot{W}_c = (0.4095\text{ kg/s})(79.56\text{ kJ/kg}) = 32.58\text{ kW}$$
>    $$\text{COP} = \frac{122.10}{79.56} = 1.535$$
>
> **Case (c): $P_{\text{gc}} = 120.0\text{ bar}$ (over-pressurized)**
>
> 1. **Actual compressor discharge enthalpy and work:**
>    $$h_2 = 435.14 + \frac{501.82 - 435.14}{0.72} = 527.75\text{ kJ/kg}$$
>    $$w_c = 527.75 - 435.14 = 92.61\text{ kJ/kg}$$
> 2. **Refrigerating effect, mass flow, power, and COP:**
>    $$q_e = 435.14 - 296.06 = 139.08\text{ kJ/kg}$$
>    $$\dot{m} = \frac{50\text{ kW}}{139.08\text{ kJ/kg}} = 0.3595\text{ kg/s}$$
>    $$\dot{W}_c = (0.3595\text{ kg/s})(92.61\text{ kJ/kg}) = 33.29\text{ kW}$$
>    $$\text{COP} = \frac{139.08}{92.61} = 1.502$$
>
> **Sanity check.** Raising $P_{\text{gc}}$ from $85\text{ bar}$ to $100\text{ bar}$ cuts compressor power nearly in half ($60.50 \to 32.58\text{ kW}$) because flash-gas quality drops from $78.1\%$ to $52.8\%$. Pushing further to $120\text{ bar}$ slightly raises power ($33.29\text{ kW}$), confirming the exact peak lies just above $100\text{ bar}$ ($P_{\text{opt}} = 104.8\text{ bar}$, $\text{COP}_{\max} = 1.546$).
>
> > [!success] Answer
> > **(a) $85\text{ bar}$:** $q_e = 56.6\text{ kJ/kg}$, $w_c = 68.5\text{ kJ/kg}$, $\dot{m} = 0.884\text{ kg/s}$, $\dot{W}_c = 60.5\text{ kW}$, $\text{COP} = 0.83$.
> > **(b) $100\text{ bar}$:** $q_e = 122.1\text{ kJ/kg}$, $w_c = 79.6\text{ kJ/kg}$, $\dot{m} = 0.410\text{ kg/s}$, $\dot{W}_c = 32.6\text{ kW}$, $\text{COP} = 1.53$.
> > **(c) $120\text{ bar}$:** $q_e = 139.1\text{ kJ/kg}$, $w_c = 92.6\text{ kJ/kg}$, $\dot{m} = 0.360\text{ kg/s}$, $\dot{W}_c = 33.3\text{ kW}$, $\text{COP} = 1.50$.

## 3. Transcritical $\text{CO}_2$ booster architectures for commercial refrigeration

A full-size supermarket needs two evaporator temperatures at the same time: **medium-temperature (MT)** chilled display cases around $-8{}^\circ\text{C}$ to $-10{}^\circ\text{C}$ ($26.5\text{ bar}$) and **low-temperature (LT)** frozen-food aisles around $-30{}^\circ\text{C}$ to $-35{}^\circ\text{C}$ ($13.3\text{ bar}$). Instead of installing two separate refrigeration systems, commercial $\text{CO}_2$ plants use a **transcritical booster rack** that builds directly on the two-stage, two-evaporator concept from [[Multi-Stage, Cascade, and Absorption Refrigeration]].

### 3.1 Standard flash-gas bypass booster cycle

In the baseline $\text{CO}_2$ booster rack (Fig. 3), **LT compressors** pull saturated vapor from the frozen-food cases ($13.3\text{ bar}$) and boost it to the MT suction header ($26.5\text{ bar}$), where it mixes with vapor returning from the chilled display cases. **MT compressors** then lift the combined stream to the supercritical gas-cooler pressure ($100\text{ bar}$). After cooling in the gas cooler, the HPV throttles the dense supercritical fluid into an **intermediate flash receiver** held at $35$ to $40\text{ bar}$ (saturation temperature $+0.3{}^\circ\text{C}$ to $+5.3{}^\circ\text{C}$).

Inside the flash receiver, gravity separates the two-phase mixture cleanly:
- **Saturated liquid** leaves the bottom to feed the MT and LT electronic expansion valves (EEVs). Feeding liquid from $38\text{ bar}$ instead of $100\text{ bar}$ cuts the flash fraction entering the evaporators, lowers pressure drop across the display-case pipes, and lets standard $45\text{ bar}$ copper piping serve the sales floor.
- **Saturated flash vapor** collects at the top of the receiver. In the baseline system, a **flash-gas bypass valve (FGBV)** throttles this vapor from $38\text{ bar}$ down to the MT suction header ($26.5\text{ bar}$) so the MT compressors can pump it back to $100\text{ bar}$.

### 3.2 Warm-climate efficiency upgrades (tropical engineering)

At $t_{\text{gc,out}} = 40{}^\circ\text{C}$ and $P_{\text{gc}} = 100\text{ bar}$, nearly **half ($47.5\%$)** of the total mass flow entering the $38\text{ bar}$ receiver flashes to vapor. Throttling that massive vapor stream from $38\text{ bar}$ down to $26.5\text{ bar}$ across the FGBV destroys pressure energy that the MT compressors must immediately re-compress. Four proven upgrades recover this loss in warm climates *(ASHRAE Refrig. Ch. 3, p. 3.4)*:

1. **Parallel compression (auxiliary compressor):** A dedicated compressor draws flash gas straight off the top of the $38\text{ bar}$ receiver and compresses it to $100\text{ bar}$ without ever throttling it down to $26.5\text{ bar}$. Because the parallel compressor sees a much smaller pressure ratio ($100 / 38 = 2.63$ vs. $100 / 26.5 = 3.77$), total rack power drops by $10\%$ to $15\%$ in hot weather.
2. **Adiabatic gas cooler:** Spraying fine water mist onto fiber pads upstream of the gas-cooler coil cools incoming $35{}^\circ\text{C}$ ambient air toward its wet-bulb temperature before air hits the fins, dropping $t_{\text{gc,out}}$ by $5$ to $8{}^\circ\text{C}$ and pushing the plant back toward subcritical condensing during mild hours.
3. **Mechanical subcooling:** A small dedicated chiller loop (using R-290 or R-1234ze) subcools $\text{CO}_2$ downstream of the gas cooler from $40{}^\circ\text{C}$ down to $25{}^\circ\text{C}$; this cuts receiver flash gas and lowers $P_{\text{opt}}$.
4. **Multi-ejector expansion:** Replaces the passive HPV with a bank of supersonic nozzle ejectors that use the kinetic energy of the $100\text{ bar}$ motive stream to entrain vapor from the MT evaporators, lifting MT suction pressure by $2$ to $5\text{ bar}$ and allowing flooded MT evaporation.

> [!tip] Quick fact
> **Flash-gas mass balance in a $\text{CO}_2$ booster receiver:** If $x_{\text{rec}}$ is the vapor quality entering the flash receiver after the HPV, then only the fraction $(1 - x_{\text{rec}})$ leaves as liquid to feed the evaporators. Therefore total high-side flow is $\dot{m}_{\text{tot}} = (\dot{m}_{\text{MT}} + \dot{m}_{\text{LT}}) / (1 - x_{\text{rec}})$, and flash-gas flow is $\dot{m}_{\text{fg}} = x_{\text{rec}}\,\dot{m}_{\text{tot}}$.

![[ref-co2-nh3-03-co2-booster-schematic.webp|620]]
*Fig. 3. Commercial transcritical $\text{CO}_2$ (R-744) booster rack serving MT ($-10{}^\circ\text{C}$) and LT ($-32{}^\circ\text{C}$) evaporators, contrasting the baseline flash-gas bypass valve (dashed gray) against parallel compression (purple) drawn directly from the $38\text{ bar}$ receiver.*

> [!example] Worked Example 2. Transcritical $\text{CO}_2$ Booster Rack: Flash-Gas Bypass vs. Parallel Compression
> A supermarket transcritical R-744 booster rack serves $Q_{\text{MT}} = 120\text{ kW}$ at $t_{\text{MT}} = -10{}^\circ\text{C}$ ($P_{\text{MT}} = 26.49\text{ bar}$) and $Q_{\text{LT}} = 40\text{ kW}$ at $t_{\text{LT}} = -32{}^\circ\text{C}$ ($P_{\text{LT}} = 13.34\text{ bar}$). Gas-cooler discharge is $P_{\text{gc}} = 100\text{ bar}$ and $t_{\text{gc,out}} = 40{}^\circ\text{C}$ ($h_{\text{gc,out}} = 313.04\text{ kJ/kg}$). The intermediate flash receiver operates at $P_{\text{rec}} = 38.0\text{ bar}$ ($t_{\text{sat}} = +3.30{}^\circ\text{C}$, $h_f = 208.19\text{ kJ/kg}$, $h_g = 428.76\text{ kJ/kg}$). All compressors have $\eta_{\text{is}} = 0.72$ and evaporators discharge saturated vapor ($h_{\text{LT,out}} = 436.62\text{ kJ/kg}$, $h_{\text{MT,out}} = 435.14\text{ kJ/kg}$).
>
> Compute **(a)** all evaporator and receiver mass flow rates plus LT compressor power, **(b)** total shaft power and $\text{COP}$ with standard flash-gas bypass (FGBV), and **(c)** total shaft power, $\text{COP}$, and percentage power savings when adding a parallel compressor.
>
> **Basis.** Steady-state mass and enthalpy balances using Span-Wagner R-744 properties: isentropic discharge enthalpies are $h_{\text{LT,dis},s} = 465.13\text{ kJ/kg}$ (LT to $26.49\text{ bar}$), $h_{\text{MT,dis},s}^{(A)} = 495.66\text{ kJ/kg}$ (Case A mixed suction to $100\text{ bar}$), $h_{\text{MT,dis},s}^{(B)} = 506.61\text{ kJ/kg}$ (Case B mixed suction to $100\text{ bar}$), and $h_{\text{PC,dis},s} = 466.62\text{ kJ/kg}$ (receiver vapor to $100\text{ bar}$).
>
> **Part (a): Evaporator flows, flash-gas split, and LT compressor power**
>
> 1. **Receiver flash vapor quality $x_{\text{rec}}$:**
>    $$x_{\text{rec}} = \frac{h_{\text{gc,out}} - h_{f,\text{rec}}}{h_{g,\text{rec}} - h_{f,\text{rec}}} = \frac{313.04 - 208.19}{428.76 - 208.19} = \frac{104.85}{220.57} = 0.4754$$
> 2. **LT and MT evaporator mass flows (both fed with $h_{f,\text{rec}} = 208.19\text{ kJ/kg}$):**
>    $$\dot{m}_{\text{LT}} = \frac{40\text{ kW}}{436.62 - 208.19} = 0.1751\text{ kg/s}$$
>    $$\dot{m}_{\text{MT}} = \frac{120\text{ kW}}{435.14 - 208.19} = 0.5288\text{ kg/s}$$
>    $$\dot{m}_{\text{liq}} = 0.1751 + 0.5288 = 0.7039\text{ kg/s}$$
> 3. **Total gas-cooler flow and receiver flash-gas flow:**
>    $$\dot{m}_{\text{tot}} = \frac{\dot{m}_{\text{liq}}}{1 - x_{\text{rec}}} = \frac{0.7039}{1 - 0.4754} = 1.3418\text{ kg/s}$$
>    $$\dot{m}_{\text{fg}} = \dot{m}_{\text{tot}} - \dot{m}_{\text{liq}} = 1.3418 - 0.7039 = 0.6379\text{ kg/s}$$
> 4. **LT compressor actual discharge enthalpy and power:**
>    $$h_{\text{LT,dis}} = 436.62 + \frac{465.13 - 436.62}{0.72} = 476.22\text{ kJ/kg}$$
>    $$\dot{W}_{\text{LT}} = (0.1751\text{ kg/s})(476.22 - 436.62)\text{ kJ/kg} = 6.93\text{ kW}$$
>
> **Part (b): Case A (Baseline Flash-Gas Bypass Valve)**
>
> 1. **Mixed enthalpy entering MT compressor suction (LT discharge + MT vapor + throttled flash gas):**
>    $$h_{\text{mix},A} = \frac{0.1751(476.22) + 0.5288(435.14) + 0.6379(428.76)}{1.3418} = 437.46\text{ kJ/kg}$$
> 2. **MT compressor discharge enthalpy, power, and rack COP:**
>    $$h_{\text{MT,dis},A} = 437.46 + \frac{495.66 - 437.46}{0.72} = 518.29\text{ kJ/kg}$$
>    $$\dot{W}_{\text{MT},A} = (1.3418\text{ kg/s})(518.29 - 437.46)\text{ kJ/kg} = 108.46\text{ kW}$$
>    $$\dot{W}_{\text{tot},A} = 6.93 + 108.46 = 115.39\text{ kW}$$
>    $$\text{COP}_A = \frac{120 + 40}{115.39} = 1.387$$
>
> **Part (c): Case B (Parallel Compression)**
>
> 1. **Mixed enthalpy entering MT compressor suction (LT discharge + MT vapor only):**
>    $$h_{\text{mix},B} = \frac{0.1751(476.22) + 0.5288(435.14)}{0.7039} = 445.36\text{ kJ/kg}$$
> 2. **MT compressor power (pumping $\dot{m}_{\text{liq}} = 0.7039\text{ kg/s}$):**
>    $$h_{\text{MT,dis},B} = 445.36 + \frac{506.61 - 445.36}{0.72} = 530.43\text{ kJ/kg}$$
>    $$\dot{W}_{\text{MT},B} = (0.7039\text{ kg/s})(530.43 - 445.36)\text{ kJ/kg} = 59.88\text{ kW}$$
> 3. **Parallel compressor power (pumping $\dot{m}_{\text{fg}} = 0.6379\text{ kg/s}$ from $38\text{ bar}$ to $100\text{ bar}$):**
>    $$h_{\text{PC,dis}} = 428.76 + \frac{466.62 - 428.76}{0.72} = 481.34\text{ kJ/kg}$$
>    $$\dot{W}_{\text{PC}} = (0.6379\text{ kg/s})(481.34 - 428.76)\text{ kJ/kg} = 33.54\text{ kW}$$
> 4. **Total power, COP, and savings:**
>    $$\dot{W}_{\text{tot},B} = 6.93 + 59.88 + 33.54 = 100.35\text{ kW}$$
>    $$\text{COP}_B = \frac{160}{100.35} = 1.594$$
>    $$\text{Power saved} = \frac{115.39 - 100.35}{115.39} \times 100\% = 13.0\% \quad (\text{COP gain } +15.0\%)$$
>
> > [!success] Answer
> > **(a)** $\dot{m}_{\text{LT}} = 0.175\text{ kg/s}$, $\dot{m}_{\text{MT}} = 0.529\text{ kg/s}$, $\dot{m}_{\text{fg}} = 0.638\text{ kg/s}$ ($47.5\%$ flash), $\dot{W}_{\text{LT}} = 6.93\text{ kW}$.
> > **(b) Baseline FGBV:** $\dot{W}_{\text{tot}} = 115.4\text{ kW}$, $\text{COP} = 1.39$.
> > **(c) Parallel compression:** $\dot{W}_{\text{tot}} = 100.4\text{ kW}$, $\text{COP} = 1.59$ ($15.0\text{ kW}$ or $13.0\%$ power reduction).

## 4. Industrial ammonia (R-717) two-stage booster systems

Step inside an industrial tuna blast-freezing facility or a large Philippine cold-storage plant holding $-35{}^\circ\text{C}$ rooms against a $+35{}^\circ\text{C}$ evaporative condenser. Here the compressor hall looks completely different from a commercial rack: massive welded steel surge drums, oil-injected twin-screw compressors, and thick insulated suction headers.

If you tried to span $-35{}^\circ\text{C}$ ($93.0\text{ kPa}$) to $+35{}^\circ\text{C}$ ($1350\text{ kPa}$) with a single ammonia compressor, three mechanical failures occur together *(ASHRAE Refrig. Ch. 2, p. 2.4)*:
1. **Extreme compression ratio:** $r_p = 1350 / 93.0 = 14.51$, which cuts reciprocating volumetric efficiency and causes severe gas re-expansion losses.
2. **Oil-coking discharge temperature:** Because ammonia has a high specific heat ratio ($\gamma = c_p/c_v \approx 1.31$), a single compression across $r_p = 14.51$ at $\eta_{\text{is}} = 0.78$ drives discharge vapor to **$211{}^\circ\text{C}$**, well above the $140{}^\circ\text{C}$ to $150{}^\circ\text{C}$ thermal breakdown limit of refrigeration lubricants. Carbon deposits foul discharge valves and cylinder walls.
3. **Huge suction displacement:** At $-35{}^\circ\text{C}$, saturated ammonia vapor is very thin ($v_1 = 1.217\text{ m}^3/\text{kg}$); a single machine needs a large swept volume to draw in that vapor.

### 4.1 Booster and high-stage compressors with intercoolers

Industrial ammonia plants split the pressure lift across two dedicated stages connected by an **intercooler** at intermediate pressure $P_{\text{int}} \approx \sqrt{P_1 P_4}$ (the geometric-mean rule introduced in [[Multi-Stage, Cascade, and Absorption Refrigeration]]):

- **Booster (low-stage) compressor:** Designed specifically for **high volumetric flow at low pressure difference** ($0.93 \to 3.54\text{ bar}$). Plants typically use rotary-vane or low-volume-ratio screw boosters because they handle large suction volumes smoothly without heavy valve losses.
- **High-stage compressor:** Compresses the denser intermediate vapor ($3.54 \to 13.50\text{ bar}$) to the evaporative condenser using reciprocating or high-volume-ratio screw compressors.
- **Intercooler (open flash vs. closed shell-and-coil):**
  - An **open flash intercooler** bubbles hot booster discharge vapor ($74{}^\circ\text{C}$) directly through a bath of boiling liquid ammonia at $P_{\text{int}}$ ($-5.0{}^\circ\text{C}$). This simultaneously **desuperheats** the vapor down to saturated vapor (state 3) and supplies **saturated liquid at $P_{\text{int}}$** (state 7) to the low-temperature evaporator. The downside is that liquid leaves at intermediate pressure ($3.54\text{ bar}$); that lower pressure head limits how far liquid can travel across long factory runs.
  - A **closed-coil (shell-and-coil) intercooler** runs high-pressure condenser liquid ($13.50\text{ bar}$) through an internal pipe coil submerged in the boiling intermediate bath. The liquid gets subcooled to within $5$ to $8\text{ K}$ of $T_{\text{int}}$ while keeping full $13.50\text{ bar}$ driving pressure for remote expansion valves *(ASHRAE Refrig. Ch. 2, p. 2.4)*.

> [!tip] Quick fact
> **Displacement paradox in ammonia boosters:** Even though the high-stage compressor pumps **more mass** than the booster (because it also handles flash vapor from the intercooler), the **booster needs roughly $2.5\times$ to $3.0\times$ larger swept volume** because low-temperature suction vapor is much less dense ($v_1 \gg v_3$).

![[ref-co2-nh3-04-nh3-booster-cycle.webp|620]]
*Fig. 4. (a) Industrial two-stage ammonia booster schematic with open flash intercooler; (b) R-717 $\log P$-$h$ diagram showing how two-stage intercooling cuts discharge temperature from $211{}^\circ\text{C}$ (single-stage dashed red) down to $74{}^\circ\text{C}$ and $112{}^\circ\text{C}$ (solid green) while raising COP from $1.96$ to $2.22$.*

> [!example] Worked Example 3. Industrial Ammonia Two-Stage Booster Plant
> A cold-storage blast freezer requires $Q_{\text{LT}} = 350\text{ kW}$ ($\approx 100\text{ TR}$) of cooling at $t_e = -35{}^\circ\text{C}$ ($P_1 = 93.04\text{ kPa}$, $h_1 = 1561.53\text{ kJ/kg}$, $v_1 = 1.2169\text{ m}^3/\text{kg}$) with an evaporative condensing temperature of $t_c = 35{}^\circ\text{C}$ ($P_4 = 1350.0\text{ kPa}$, $h_5 = h_6 = 511.56\text{ kJ/kg}$). Both stages operate at $\eta_{\text{is}} = 0.78$ with an open flash intercooler at $P_{\text{int}} = \sqrt{P_1 P_4}$.
>
> Determine **(a)** the optimum intermediate pressure and per-stage pressure ratio, **(b)** booster and high-stage mass flows plus required suction volume flow rates, **(c)** discharge temperatures, total shaft power, and $\text{COP}$, and **(d)** the percentage power savings relative to a single-stage ammonia cycle ($h_{2s,\text{single}} = 1979.58\text{ kJ/kg}$, $T_{2,\text{single}} = 211.1{}^\circ\text{C}$).
>
> **Basis.** Tillner-Roth R-717 properties at $P_{\text{int}} = 354.41\text{ kPa}$ ($t_{\text{int}} = -5.02{}^\circ\text{C}$): $h_{2s} = 1739.45\text{ kJ/kg}$, $h_3 = 1601.86\text{ kJ/kg}$, $v_3 = 0.3469\text{ m}^3/\text{kg}$, $h_{4s} = 1793.52\text{ kJ/kg}$, $h_7 = h_8 = 322.56\text{ kJ/kg}$.
>
> **Part (a): Intermediate pressure and pressure ratios**
>
> $$P_{\text{int}} = \sqrt{(93.04\text{ kPa})(1350.0\text{ kPa})} = 354.41\text{ kPa} \quad (3.544\text{ bar},\; t_{\text{sat}} = -5.02{}^\circ\text{C})$$
> $$r_{p,\text{single}} = \frac{1350.0}{93.04} = 14.51, \qquad r_{p,\text{stage}} = \frac{354.41}{93.04} = 3.81$$
>
> **Part (b): Mass flows and compressor suction volume flows**
>
> 1. **Actual stage discharge enthalpies:**
>    $$h_2 = 1561.53 + \frac{1739.45 - 1561.53}{0.78} = 1789.63\text{ kJ/kg} \quad (T_2 = 74.0{}^\circ\text{C})$$
>    $$h_4 = 1601.86 + \frac{1793.52 - 1601.86}{0.78} = 1847.58\text{ kJ/kg} \quad (T_4 = 111.6{}^\circ\text{C})$$
> 2. **Booster (low-stage) mass flow:**
>    $$\dot{m}_{\text{low}} = \frac{Q_{\text{LT}}}{h_1 - h_8} = \frac{350\text{ kW}}{1561.53 - 322.56} = 0.2825\text{ kg/s}$$
> 3. **High-stage mass flow from open flash intercooler energy balance:**
>    $$\dot{m}_{\text{high}} = \dot{m}_{\text{low}}\frac{h_2 - h_7}{h_3 - h_6} = 0.2825\left(\frac{1789.63 - 322.56}{1601.86 - 511.56}\right) = 0.3801\text{ kg/s}$$
> 4. **Suction volumetric flow rates (displacement sizing basis):**
>    $$\dot{V}_{\text{low}} = \dot{m}_{\text{low}}\,v_1 = (0.2825\text{ kg/s})(1.2169\text{ m}^3/\text{kg}) = 0.3438\text{ m}^3/\text{s} = 1237.5\text{ m}^3/\text{h}$$
>    $$\dot{V}_{\text{high}} = \dot{m}_{\text{high}}\,v_3 = (0.3801\text{ kg/s})(0.3469\text{ m}^3/\text{kg}) = 0.1319\text{ m}^3/\text{s} = 474.7\text{ m}^3/\text{h}$$
>
> **Part (c): Compressor powers and two-stage COP**
>
> $$\dot{W}_{\text{low}} = (0.2825\text{ kg/s})(1789.63 - 1561.53)\text{ kJ/kg} = 64.44\text{ kW}$$
> $$\dot{W}_{\text{high}} = (0.3801\text{ kg/s})(1847.58 - 1601.86)\text{ kJ/kg} = 93.40\text{ kW}$$
> $$\dot{W}_{\text{tot}} = 64.44 + 93.40 = 157.84\text{ kW}, \qquad \text{COP}_{\text{two}} = \frac{350}{157.84} = 2.217$$
>
> **Part (d): Comparison with single-stage ammonia**
>
> $$h_{2,\text{single}} = 1561.53 + \frac{1979.58 - 1561.53}{0.78} = 2097.49\text{ kJ/kg} \quad (T_2 = 211.1{}^\circ\text{C})$$
> $$\dot{m}_{\text{single}} = \frac{350}{1561.53 - 511.56} = 0.3333\text{ kg/s}, \qquad \dot{W}_{\text{single}} = 0.3333(2097.49 - 1561.53) = 178.66\text{ kW}$$
> $$\text{Power saved} = \frac{178.66 - 157.84}{178.66} \times 100\% = 11.65\%$$
>
> **Sanity check.** The booster suction volume is $1237.5 / 474.7 = 2.61\times$ larger than the high-stage suction volume, even though $\dot{m}_{\text{low}}$ is $26\%$ smaller than $\dot{m}_{\text{high}}$. Discharge temperature drops by nearly $100\text{ K}$ ($211.1{}^\circ\text{C} \to 111.6{}^\circ\text{C}$) and stays safely below the oil breakdown limit.
>
> > [!success] Answer
> > **(a)** $P_{\text{int}} = 354.4\text{ kPa}$ ($r_p = 3.81$ per stage vs. $14.51$ single-stage).
> > **(b)** $\dot{m}_{\text{low}} = 0.283\text{ kg/s}$ ($\dot{V}_{\text{low}} = 1238\text{ m}^3/\text{h}$); $\dot{m}_{\text{high}} = 0.380\text{ kg/s}$ ($\dot{V}_{\text{high}} = 475\text{ m}^3/\text{h}$).
> > **(c)** $T_2 = 74.0{}^\circ\text{C}$, $T_4 = 111.6{}^\circ\text{C}$, $\dot{W}_{\text{tot}} = 157.8\text{ kW}$, $\text{COP} = 2.22$.
> > **(d)** Saves $20.8\text{ kW}$ ($11.7\%$) over single-stage ($178.7\text{ kW}$, $\text{COP} = 1.96$).

## 5. Liquid overfeed and $\text{NH}_3/\text{CO}_2$ cascade systems

Direct-expansion (DX) evaporators work well in small halocarbon units because the last $15\%$ to $25\%$ of the coil superheats the vapor so no liquid reaches the compressor. In large industrial ammonia plants with dozens of blast-freezer coils spread across a warehouse, DX coils suffer poor heat transfer in that dry superheat zone and trap immiscible oil inside the tubes. Industrial ammonia plants solve both issues with **liquid overfeed (pumped liquid recirculation)** *(ASHRAE Refrig. Ch. 2, p. 2.8; Ch. 4, p. 4.1)*.

### 5.1 Liquid overfeed and circulation ratio $n$

In a liquid overfeed loop (Fig. 5a), expanded liquid collects inside a large insulated **low-pressure receiver (LPR)** (also called a recirculator vessel) at evaporator pressure. Mechanical refrigerant pumps draw saturated liquid from the bottom of the LPR and pump **$n$ times** the mass flow actually evaporated through the cooling coils:

> [!info] Circulation Ratio (Overfeed Rate) $n$
> The **circulation ratio** $n$ is the ratio of total liquid mass flow pumped to an evaporator ($\dot{m}_{\text{pump}}$) to the mass flow vaporized inside the evaporator ($\dot{m}_{\text{evap}} = Q_e / h_{fg}$).
>
> Because only $1/n$ of the pumped liquid boils, the entire interior tube wall stays continuously wetted with liquid refrigerant (eliminating dry superheat zones and raising boiling heat-transfer coefficients), while the excess liquid sweeps oil out of the coils back to the LPR.
>
> Formula: $n = \dfrac{\dot{m}_{\text{pump}}}{\dot{m}_{\text{evap}}}$, $\qquad x_{\text{exit}} = \dfrac{1}{n}$
>
> Typical values: $n = 2.5$ to $4$ for bottom-fed industrial ammonia (commonly $n = 3$ or $4$).
>
> *(ASHRAE Refrig. Ch. 2, p. 2.8; Ch. 4, p. 4.1)*

The two-phase **wet return** (vapor quality $x = 1/n$) flows back to the LPR, where large vessel cross-section slows the vapor down so liquid droplets fall by gravity back to the sump and only dry saturated vapor rises to the booster compressor suction.

### 5.2 Oil management and self-closing ("deadman") valves

As established in [[Refrigerants - ASHRAE Numbering, Properties, Safety Groups, Brines, and Phase-Out Protocols]], mineral and synthetic oils are **immiscible** with liquid ammonia and **denser** than liquid ammonia ($\rho_{\text{oil}} \approx 870\text{ kg/m}^3$ vs. $\rho_{\text{NH}_3,l} \approx 684\text{ kg/m}^3$ at $-35{}^\circ\text{C}$). Oil carried past the discharge oil separator settles at the lowest points of the LPR, intercooler, and evaporators. Plants route these low points into a small isolated pressure vessel called an **oil pot**. To drain oil safely without risking an uncontrolled ammonia blowout, ANSI/IIAR 2 mandates a **quick-closing / self-closing ("deadman") valve** in series with a manual isolation valve: if ammonia liquid breaks through and the operator lets go of the handle, the valve snaps shut immediately *(IIAR 2-2021, Sec. 12.3; ASHRAE Refrig. Ch. 2, p. 2.12)*.

### 5.3 Low-charge $\text{NH}_3/\text{CO}_2$ industrial cascade systems

Below $-33.3{}^\circ\text{C}$, an all-ammonia plant operates under vacuum on the low side, risking air and moisture infiltration through shaft seals and requiring huge low-pressure headers. Furthermore, piping tons of toxic B2L ammonia across food-processing rooms creates regulatory and food-safety exposure.

The modern industrial answer is an **$\text{NH}_3/\text{CO}_2$ cascade system** (Fig. 5b), building directly on the cascade heat-exchanger model from [[Multi-Stage, Cascade, and Absorption Refrigeration]]:
- **High-temperature stage (R-717, confined to the central machinery room):** Evaporates at $-10{}^\circ\text{C}$ ($2.91\text{ bar}$, positive pressure) and condenses at $+35{}^\circ\text{C}$ ($13.50\text{ bar}$), cutting the facility's ammonia charge by $70\%$ to $90\%$ and eliminating ammonia piping from occupied zones.
- **Low-temperature stage (R-744, piped to freezers):** Evaporates at $-40{}^\circ\text{C}$ ($10.04\text{ bar}$, strong positive pressure with zero vacuum risk) and condenses subcritically at $-5{}^\circ\text{C}$ ($30.46\text{ bar}$) inside the **cascade condenser** ($5\text{ K}$ temperature approach). Because $\text{CO}_2$ suction vapor at $-40{}^\circ\text{C}$ is $40\times$ denser than ammonia vapor at $-40{}^\circ\text{C}$ ($v_g = 0.0383$ vs. $1.554\text{ m}^3/\text{kg}$), $\text{CO}_2$ pipe diameters and compressor displacements shrink by more than half *(ASHRAE Refrig. Ch. 2, p. 2.14; Ch. 3, p. 3.8)*.

> [!tip] Quick fact
> **Why $\text{NH}_3/\text{CO}_2$ cascade beats two-stage $\text{NH}_3$ at $-40{}^\circ\text{C}$:** At $-40{}^\circ\text{C}$, R-717 sits in vacuum ($71.6\text{ kPa}$, $v_g = 1.554\text{ m}^3/\text{kg}$), whereas R-744 operates at positive pressure ($10.04\text{ bar}$, $v_g = 0.0383\text{ m}^3/\text{kg}$) and keeps B2L ammonia strictly inside the machinery room.

![[ref-co2-nh3-05-overfeed-and-cascade.webp|620]]
*Fig. 5. (a) Industrial ammonia liquid overfeed loop with low-pressure receiver (LPR), recirculation pump ($n = 3$ to $4$), wet return, and oil pot; (b) low-charge $\text{NH}_3/\text{CO}_2$ industrial cascade isolating B2L ammonia inside the central machinery room while sending positive-pressure A1 $\text{CO}_2$ to the $-40{}^\circ\text{C}$ freezer zone.*

> [!example] Worked Example 4. Liquid Overfeed Pump Sizing and $\text{NH}_3/\text{CO}_2$ Cascade Balance
> **(a)** For the $Q_{\text{LT}} = 350\text{ kW}$ ammonia freezer in Worked Example 3 evaporating at $-35{}^\circ\text{C}$ ($h_{fg} = 1374.65\text{ kJ/kg}$, saturated liquid density $\rho_l = 683.7\text{ kg/m}^3$), calculate the required ammonia recirculation pump mass flow, volumetric flow (in $\text{L/s}$ and $\text{m}^3/\text{h}$), and wet-return vapor quality for a circulation ratio of $n = 4$.
> **(b)** Now redesign the plant as an $\text{NH}_3/\text{CO}_2$ cascade delivering $Q_{\text{LT}} = 350\text{ kW}$ at $-40{}^\circ\text{C}$. The R-744 low stage evaporates at $-40{}^\circ\text{C}$ ($P = 10.04\text{ bar}$, $h_1 = 435.32\text{ kJ/kg}$, $v_1 = 0.03828\text{ m}^3/\text{kg}$) and condenses at $-5{}^\circ\text{C}$ ($P = 30.46\text{ bar}$, $h_{2s} = 483.70\text{ kJ/kg}$, $h_3 = h_4 = 188.05\text{ kJ/kg}$). The R-717 high stage evaporates at $-10{}^\circ\text{C}$ ($h_5 = 1595.95\text{ kJ/kg}$) and condenses at $+35{}^\circ\text{C}$ ($h_{6s} = 1818.97\text{ kJ/kg}$, $h_7 = h_8 = 511.56\text{ kJ/kg}$). Both stages have $\eta_{\text{is}} = 0.78$. Find both loop mass flows, $\text{CO}_2$ suction volumetric flow, total power, and cascade $\text{COP}$.
>
> **Basis.** Steady-state overfeed balance ($\dot{m}_{\text{pump}} = n\,Q_e/h_{fg}$) and closed cascade condenser heat balance ($\dot{Q}_{\text{cas}} = \dot{m}_{\text{CO}_2}(h_2 - h_3) = \dot{m}_{\text{NH}_3}(h_5 - h_8)$).
>
> **Part (a): Liquid overfeed recirculation pump ($n = 4$)**
>
> 1. **Mass flow evaporated in the coils:**
>    $$\dot{m}_{\text{evap}} = \frac{350\text{ kW}}{1374.65\text{ kJ/kg}} = 0.2546\text{ kg/s}$$
> 2. **Pumped liquid mass flow and volumetric flow:**
>    $$\dot{m}_{\text{pump}} = 4(0.2546\text{ kg/s}) = 1.0184\text{ kg/s}$$
>    $$\dot{V}_{\text{pump}} = \frac{1.0184\text{ kg/s}}{683.7\text{ kg/m}^3} = 0.001490\text{ m}^3/\text{s} = 1.49\text{ L/s} = 5.36\text{ m}^3/\text{h}$$
> 3. **Wet-return vapor quality leaving coils:**
>    $$x_{\text{exit}} = \frac{1}{n} = \frac{1}{4} = 0.25 \quad (25\% \text{ vapor, } 75\% \text{ liquid by mass})$$
>
> **Part (b): $\text{NH}_3/\text{CO}_2$ Cascade Plant**
>
> 1. **Low-stage $\text{CO}_2$ flow, suction volume, power, and cascade heat duty:**
>    $$h_2 = 435.32 + \frac{483.70 - 435.32}{0.78} = 497.35\text{ kJ/kg}$$
>    $$\dot{m}_{\text{CO}_2} = \frac{350\text{ kW}}{435.32 - 188.05} = 1.4154\text{ kg/s}$$
>    $$\dot{V}_{\text{CO}_2,\text{suc}} = (1.4154\text{ kg/s})(0.03828\text{ m}^3/\text{kg}) = 0.05418\text{ m}^3/\text{s} = 195.1\text{ m}^3/\text{h}$$
>    $$\dot{W}_{\text{CO}_2} = (1.4154)(497.35 - 435.32) = 87.80\text{ kW}$$
>    $$\dot{Q}_{\text{cas}} = (1.4154)(497.35 - 188.05) = 437.78\text{ kW}$$
> 2. **High-stage $\text{NH}_3$ flow, power, and overall cascade COP:**
>    $$h_6 = 1595.95 + \frac{1818.97 - 1595.95}{0.78} = 1881.87\text{ kJ/kg}$$
>    $$\dot{m}_{\text{NH}_3} = \frac{437.78\text{ kW}}{1595.95 - 511.56} = 0.4037\text{ kg/s}$$
>    $$\dot{W}_{\text{NH}_3} = (0.4037)(1881.87 - 1595.95) = 115.43\text{ kW}$$
>    $$\dot{W}_{\text{tot}} = 87.80 + 115.43 = 203.23\text{ kW}, \qquad \text{COP}_{\text{cas}} = \frac{350}{203.23} = 1.722$$
>
> **Sanity check.** Notice that the $\text{CO}_2$ low-stage compressor handles only **$195.1\text{ m}^3/\text{h}$** at $-40{}^\circ\text{C}$, less than one-sixth the $1238\text{ m}^3/\text{h}$ displacement of the $-35{}^\circ\text{C}$ ammonia booster in Example 3. The slight COP drop ($1.72$ vs. $2.22$) reflects both the colder evaporating temperature ($-40{}^\circ\text{C}$ vs. $-35{}^\circ\text{C}$) and the $5\text{ K}$ cascade heat-exchanger temperature penalty.
>
> > [!success] Answer
> > **(a)** $\dot{m}_{\text{pump}} = 1.02\text{ kg/s}$, $\dot{V}_{\text{pump}} = 1.49\text{ L/s}$ ($5.36\text{ m}^3/\text{h}$), wet-return quality $x = 0.25$.
> > **(b)** $\dot{m}_{\text{CO}_2} = 1.415\text{ kg/s}$ ($\dot{V}_{\text{suc}} = 195.1\text{ m}^3/\text{h}$), $\dot{m}_{\text{NH}_3} = 0.404\text{ kg/s}$, $\dot{W}_{\text{tot}} = 203.2\text{ kW}$, $\text{COP} = 1.72$.

## 6. High-pressure and toxicity safety standards (ASHRAE 15 and ANSI/IIAR 2)

High-pressure $\text{CO}_2$ and toxic ammonia demand completely different safety engineering. Treating either fluid with standard HFC habits leads directly to pressure-vessel ruptures or lethal machinery-room releases.

### 6.1 High-pressure R-744 design and standstill pressure

Standard HFC refrigeration systems operate at $10$ to $30\text{ bar}$. A transcritical R-744 rack operates at $90$ to $120\text{ bar}$ on the high side, so designers rate the high-pressure piping and gas cooler for **$120$ to $130\text{ bar}$** using brazed **K65 copper-iron alloy** or welded stainless steel, while intermediate and low-pressure sides carry **$45$ to $60\text{ bar}$** design ratings *(ASHRAE Refrig. Ch. 3, p. 3.4)*.

The hidden hazard occurs during a **power outage (standstill)**. When compressors stop in a tropical Philippine plant, ambient heat ($30{}^\circ\text{C}$ to $35{}^\circ\text{C}$) warms the trapped $\text{CO}_2$ inside the $45\text{ bar}$ flash receiver and LT evaporators. Saturation pressure climbs steeply to $64.3\text{ bar}$ at $25{}^\circ\text{C}$ and $72.1\text{ bar}$ at $30{}^\circ\text{C}$ (and exceeds $78\text{ bar}$ supercritically at $35{}^\circ\text{C}$), blowing open the $45\text{ bar}$ pressure relief valves and dumping the entire charge unless the plant has a small **auxiliary backup cooling unit** (on generator/UPS power) holding the receiver below $10{}^\circ\text{C}$ ($45\text{ bar}$). Inside enclosed walk-in freezers, leaked $\text{CO}_2$ ($M = 44$, denser than air) sinks to the floor and displaces oxygen; low-level $\text{CO}_2$ gas detectors are therefore mandatory *(ASHRAE Refrig. Ch. 3, p. 3.10; ASHRAE Standard 15, Sec. 8)*.

### 6.2 Industrial ammonia machinery room rules (ANSI/IIAR 2 and ASHRAE 15)

Ammonia's pungent odor is self-alarming at $5$ to $20\text{ ppm}$, far below the OSHA 8-hour permissible exposure limit ($50\text{ ppm}$), the NIOSH immediately dangerous to life or health limit (**IDLH = $300\text{ ppm}$**), and its narrow lower flammability limit (**LFL = $16\%$ vol = $160,000\text{ ppm}$**) *(IIAR 2-2021, Sec. 6.14)*. Because ammonia vapor is lighter than air ($M = 17$), it rises rapidly to the machinery-room ceiling. ANSI/IIAR 2-2021 and ASHRAE Standard 15 enforce strict machinery-room controls:

- **Detection and staged response:** At least two ammonia detectors (ceiling-mounted). At **$25\text{ ppm}$**, trigger local horn/strobe alarms and monitored notification; at **$150\text{ ppm}$**, activate **emergency exhaust ventilation**; at **$20,000\text{ ppm}$** (or $25\%$ of LFL), execute an **electrical shunt trip** de-energizing compressors, pumps, and non-essential loads while keeping emergency exhaust fans running on an independent power circuit *(IIAR 2-2021, Sec. 6.14)*.
- **Emergency ventilation rate:** Exhaust at least **$30\text{ air changes per hour (ACH)}$** (or engineered dilution equivalent), using **non-sparking aluminum blades** and totally enclosed motors discharging straight upward at **$\ge 12.7\text{ m/s}$ ($2500\text{ fpm}$)** at least $6.1\text{ m}$ ($20\text{ ft}$) from property lines or building openings *(IIAR 2-2021, Sec. 6.14)*.
- **Make-up air and negative pressure:** Outdoor make-up air dampers must **fail open** on power loss and keep machinery-room negative pressure within **$62\text{ Pa}$ ($0.25\text{ in. wg}$)** so operators can still pull outward-opening doors open during a leak *(IIAR 2-2021, Sec. 6.14)*.
- **Relief valve discharge:** Pressure relief valves (PRVs) vent to a safe elevated outdoor header, a water **diffusion tank** (exploiting ammonia's high water solubility), or an emergency acid/water scrubber *(IIAR 2-2021, Sec. 15.5; ASHRAE Standard 15, Sec. 9)*.

> [!tip] Quick fact
> **Sensor mounting height rule:** Mount **R-744 ($\text{CO}_2$)** leak detectors **near the floor** ($M = 44 > 29$, heavier than air). Mount **R-717 ($\text{NH}_3$)** leak detectors **near the ceiling** ($M = 17 < 29$, lighter than air).

![[ref-co2-nh3-06-safety-thresholds.webp|620]]
*Fig. 6. (a) R-744 standstill pressure rise during power loss across the $45\text{ bar}$ receiver PRV limit and $73.8\text{ bar}$ critical pressure; (b) logarithmic concentration ladder of R-717 exposure limits and ANSI/IIAR 2-2021 machinery-room response thresholds.*

> [!example] Worked Example 5. IIAR 2 Ammonia Machinery Room Ventilation and $\text{CO}_2$ Standstill Check
> **(a)** An industrial ammonia machinery room measures $12\text{ m} \times 8\text{ m} \times 5\text{ m}$ high and houses up to 4 maintenance personnel when occupied. Under ANSI/IIAR 2-2021, compute: (i) the required emergency exhaust flow rate at $30\text{ ACH}$ (in $\text{m}^3/\text{h}$, $\text{m}^3/\text{s}$, and $\text{cfm}$), (ii) the maximum exhaust nozzle diameter to maintain the minimum $12.7\text{ m/s}$ upward discharge velocity, and (iii) the required normal occupied ventilation rate (greater of $2.54\text{ L/(s}\cdot\text{m}^2\text{)}$ or $9.44\text{ L/(s}\cdot\text{person)}$).
> **(b)** In an adjacent supermarket, a $\text{CO}_2$ flash receiver rated for $45\text{ bar}$ loses power and warms to $25{}^\circ\text{C}$ ($P_{\text{sat}} = 64.34\text{ bar}$). State what happens to the receiver charge if no auxiliary cooling unit is installed, and compute the pressure overshoot above the $45\text{ bar}$ relief setting.
>
> **Basis.** IIAR 2-2021 machinery-room ventilation rules ($1\text{ m}^3/\text{s} = 2118.88\text{ cfm}$) and Span-Wagner R-744 saturation pressure.
>
> **Part (a): IIAR 2 machinery-room ventilation**
>
> 1. **Room volume and floor area:**
>    $$V_{\text{room}} = (12\text{ m})(8\text{ m})(5\text{ m}) = 480\text{ m}^3, \qquad A_{\text{floor}} = (12\text{ m})(8\text{ m}) = 96\text{ m}^2$$
> 2. **Emergency exhaust flow at $30\text{ ACH}$:**
>    $$\dot{V}_{\text{emerg}} = (30\text{ h}^{-1})(480\text{ m}^3) = 14,400\text{ m}^3/\text{h} = \frac{14,400}{3600} = 4.00\text{ m}^3/\text{s}$$
>    $$\dot{V}_{\text{emerg,cfm}} = (4.00\text{ m}^3/\text{s})(2118.88\text{ cfm/(m}^3/\text{s)}) = 8476\text{ cfm}$$
> 3. **Maximum exhaust nozzle area and diameter at $v_{\min} = 12.7\text{ m/s}$:**
>    $$A_{\text{nozzle}} = \frac{4.00\text{ m}^3/\text{s}}{12.7\text{ m/s}} = 0.3150\text{ m}^2$$
>    $$D_{\text{nozzle}} = \sqrt{\frac{4(0.3150\text{ m}^2)}{\pi}} = 0.633\text{ m} \quad (633\text{ mm max})$$
> 4. **Occupied normal ventilation (greater of area-based or occupant-based):**
>    $$\dot{V}_{\text{area}} = (2.54\text{ L/(s}\cdot\text{m}^2\text{)})(96\text{ m}^2) = 243.8\text{ L/s} = 0.244\text{ m}^3/\text{s}$$
>    $$\dot{V}_{\text{occ}} = (9.44\text{ L/(s}\cdot\text{person)})(4\text{ persons}) = 37.8\text{ L/s} = 0.038\text{ m}^3/\text{s}$$
>    Area-based rate governs: $\dot{V}_{\text{normal}} = 244\text{ L/s}$ ($0.244\text{ m}^3/\text{s}$).
>
> **Part (b): $\text{CO}_2$ standstill pressure overshoot**
>
> At $25{}^\circ\text{C}$, saturated $\text{CO}_2$ pressure is $64.34\text{ bar}$, which exceeds the $45\text{ bar}$ PRV setting by:
> $$\Delta P = 64.34 - 45.0 = 19.34\text{ bar}$$
> Without an auxiliary standstill cooling unit (or higher $60\text{–}90\text{ bar}$ vessel rating), the relief valve lifts once receiver temperature passes $+10{}^\circ\text{C}$ ($45.0\text{ bar}$ saturation) and vents $\text{CO}_2$ continuously until the liquid boils away.
>
> > [!success] Answer
> > **(a)** $\dot{V}_{\text{emerg}} = 14,400\text{ m}^3/\text{h}$ ($4.00\text{ m}^3/\text{s}$ or $8476\text{ cfm}$); $D_{\text{nozzle}} \le 0.633\text{ m}$; normal occupied ventilation $= 244\text{ L/s}$ ($0.244\text{ m}^3/\text{s}$).
> > **(b)** Pressure overshoots the $45\text{ bar}$ PRV by $19.3\text{ bar}$ at $25{}^\circ\text{C}$, causing continuous charge loss once standstill temperature exceeds $+10{}^\circ\text{C}$.

## 7. Self-checks

> [!question]- 1. Why is the high-pressure heat exchanger in a tropical R-744 plant called a gas cooler rather than a condenser, and why does pressure control matter more than in an HFC unit?
> > [!success]- Answer
> > Because $\text{CO}_2$'s critical temperature ($30.98{}^\circ\text{C}$) sits below tropical ambient air temperatures, heat rejection occurs above the critical pressure ($73.77\text{ bar}$) with no phase change or condensation plateau. In the supercritical region, pressure and temperature are independent; holding pressure too close to $P_c$ keeps exit enthalpy high and cuts refrigerating effect sharply, so an active high-pressure valve (HPV) must track $P_{\text{opt}}(t_{\text{gc,out}})$.

> [!question]- 2. A technician evacuates a new $\text{CO}_2$ refrigeration circuit to deep vacuum and immediately opens the liquid valve on a R-744 cylinder. What physically happens inside the manifold and pipes?
> > [!success]- Answer
> > Because the triple point of $\text{CO}_2$ is $5.18\text{ bar}$ ($-56.56{}^\circ\text{C}$), liquid $\text{CO}_2$ entering a pipe below $5.18\text{ bar}$ flashes instantly into solid **dry ice** and blocks valves, filter-driers, and orifices. The circuit must always be pressurized above $6\text{ to }8\text{ bar}$ with **vapor $\text{CO}_2$** first.

> [!question]- 3. In a transcritical $\text{CO}_2$ booster rack operating at $t_{\text{gc,out}} = 40{}^\circ\text{C}$, why does parallel compression save $10\%$ to $15\%$ of total shaft power compared with a flash-gas bypass valve?
> > [!success]- Answer
> > At $40{}^\circ\text{C}$ gas-cooler exit, nearly half the mass flow flashes to vapor inside the $38\text{ bar}$ receiver. A flash-gas bypass valve throttles that huge vapor stream down to MT suction ($26.5\text{ bar}$) and wastes pressure energy that MT compressors must pump back up. A parallel compressor draws the flash gas directly at $38\text{ bar}$ (lower pressure ratio $100/38 = 2.63$ vs. $100/26.5 = 3.77$), directly cutting compression work.

> [!question]- 4. In a two-stage industrial ammonia booster plant ($-35{}^\circ\text{C}$ / $+35{}^\circ\text{C}$), the high-stage compressor pumps $35\%$ more mass than the booster compressor. Why is the booster compressor physically much larger in swept volume?
> > [!success]- Answer
> > Suction vapor density scales roughly with absolute pressure. At $-35{}^\circ\text{C}$ ($93\text{ kPa}$), saturated ammonia vapor has a specific volume of $1.217\text{ m}^3/\text{kg}$, which is $3.5\times$ larger than the $0.347\text{ m}^3/\text{kg}$ vapor at intermediate pressure ($354\text{ kPa}$). Multiplying $\dot{m}\,v$ gives the booster roughly $2.6\times$ the volumetric flow rate of the high-stage compressor.

> [!question]- 5. Why do industrial ammonia evaporators use pumped liquid overfeed ($n = 3$ to $4$) instead of dry direct expansion, and where does oil collect in that loop?
> > [!success]- Answer
> > Overfeeding wets $100\%$ of the internal tube surface (eliminating the low-heat-transfer dry superheat zone) and sweeps immiscible oil out of the coils. Because oil is denser than liquid ammonia ($\approx 870$ vs. $684\text{ kg/m}^3$), it sinks to the bottom of the low-pressure receiver and drains into an isolated **oil pot** equipped with a self-closing ("deadman") valve.

> [!question]- 6. Where should refrigerant leak detectors be mounted in an ammonia machinery room versus a $\text{CO}_2$ walk-in freezer, and why?
> > [!success]- Answer
> > Mount R-717 detectors **near the ceiling** because ammonia ($M = 17$) is lighter than air ($M \approx 29$) and rises. Mount R-744 detectors **near the floor** because $\text{CO}_2$ ($M = 44$) is $1.53\times$ heavier than air and pools at low elevations and can form an asphyxiation pocket.

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Transcritical R-744 COP and Optimum Pressure Check
- **Spot it:** R-744 ($\text{CO}_2$) with high-side pressure $P_{\text{gc}} > 73.8\text{ bar}$ and gas-cooler exit temperature $t_{\text{gc,out}} > 31{}^\circ\text{C}$.
- **3-Minute Steps:**
  1. Confirm $P_{\text{gc}} > 73.77\text{ bar}$ (no condensation; read $h_3$ from supercritical $P, T$ data, not $h_f$).
  2. Compute real discharge enthalpy: $h_2 = h_1 + (h_{2s} - h_1)/\eta_{\text{is}}$.
  3. Set $h_4 = h_3$, compute $q_e = h_1 - h_4$ and $w_c = h_2 - h_1$.
  4. $\dot{m} = Q_e / q_e$, $\dot{W}_c = \dot{m}\,w_c$, and $\text{COP} = q_e / w_c$.
- **Traps & conventions:** Never look up $h_3 = h_f(t_{\text{gc,out}})$ above $31{}^\circ\text{C}$ (saturation does not exist there).
- **Sanity check:** At $t_e = -10{}^\circ\text{C}$ and $t_{\text{gc,out}} = 40{}^\circ\text{C}$, $P_{\text{opt}} \approx 100\text{ to }105\text{ bar}$ and single-stage transcritical $\text{COP}$ sits around $1.4$ to $1.6$ (much lower than subcritical R-717).

### Pattern 2: Transcritical $\text{CO}_2$ Booster Receiver Split (FGBV vs. Parallel Compression)
- **Spot it:** Two evaporators (LT + MT) fed by a single intermediate flash receiver at $P_{\text{rec}}$ with flash vapor routed to MT suction or a parallel compressor.
- **3-Minute Steps:**
  1. Find receiver flash quality: $x_{\text{rec}} = (h_{\text{gc,out}} - h_{f,\text{rec}})/(h_{g,\text{rec}} - h_{f,\text{rec}})$.
  2. Compute evaporator flows $\dot{m}_{\text{LT}} = Q_{\text{LT}}/(h_{\text{LT,out}} - h_{f,\text{rec}})$ and $\dot{m}_{\text{MT}} = Q_{\text{MT}}/(h_{\text{MT,out}} - h_{f,\text{rec}})$.
  3. Total gas-cooler flow: $\dot{m}_{\text{tot}} = (\dot{m}_{\text{LT}} + \dot{m}_{\text{MT}})/(1 - x_{\text{rec}})$; flash gas $\dot{m}_{\text{fg}} = x_{\text{rec}}\,\dot{m}_{\text{tot}}$.
  4. Sum stage powers: $\dot{W}_{\text{tot}} = \dot{W}_{\text{LT}} + \dot{W}_{\text{MT}}$ (FGBV) or $\dot{W}_{\text{LT}} + \dot{W}_{\text{MT}} + \dot{W}_{\text{PC}}$ (parallel).
- **Traps & conventions:** Do not forget the denominator $(1 - x_{\text{rec}})$ when finding $\dot{m}_{\text{tot}}$ from $\dot{m}_{\text{liq}}$; at $40{}^\circ\text{C}$, $x_{\text{rec}}$ is nearly $0.5$, so $\dot{m}_{\text{tot}}$ is almost double $\dot{m}_{\text{liq}}$.
- **Sanity check:** Parallel compression must yield lower total power than FGBV (typically $10\%$ to $15\%$ savings at $40{}^\circ\text{C}$).

### Pattern 3: Industrial Ammonia Two-Stage Booster & Displacement Sizing
- **Spot it:** R-717 plant at low evaporating temperature ($-30{}^\circ\text{C}$ to $-40{}^\circ\text{C}$) with open flash intercooler and two compressors.
- **3-Minute Steps:**
  1. Optimum intermediate pressure: $P_{\text{int}} = \sqrt{P_1 P_4}$ (absolute pressures!).
  2. Low-stage flow: $\dot{m}_{\text{low}} = Q_{\text{LT}} / (h_1 - h_7)$.
  3. High-stage flow from intercooler balance: $\dot{m}_{\text{high}} = \dot{m}_{\text{low}}(h_2 - h_7)/(h_3 - h_6)$.
  4. Suction volume flows: $\dot{V}_{\text{low}} = \dot{m}_{\text{low}}\,v_1$ and $\dot{V}_{\text{high}} = \dot{m}_{\text{high}}\,v_3$.
  5. Total power: $\dot{W}_{\text{tot}} = \dot{m}_{\text{low}}(h_2 - h_1) + \dot{m}_{\text{high}}(h_4 - h_3)$.
- **Traps & conventions:** Always use **absolute pressure** in $P_{\text{int}} = \sqrt{P_1 P_4}$ (at $-35{}^\circ\text{C}$, ammonia gauge pressure is negative!).
- **Sanity check:** Expect $\dot{m}_{\text{high}} > \dot{m}_{\text{low}}$, $\dot{V}_{\text{low}} > 2\,\dot{V}_{\text{high}}$, and $T_4 < 130{}^\circ\text{C}$.

### Pattern 4: Liquid Overfeed Pump Flow & $\text{NH}_3/\text{CO}_2$ Cascade
- **Spot it:** Given cooling load $Q_e$, latent heat $h_{fg}$, liquid density $\rho_l$, and circulation ratio $n$; or two-fluid cascade heat balance.
- **3-Minute Steps:**
  1. Overfeed: $\dot{m}_{\text{evap}} = Q_e / h_{fg} \to \dot{m}_{\text{pump}} = n\,\dot{m}_{\text{evap}} \to \dot{V}_{\text{pump}} = \dot{m}_{\text{pump}} / \rho_l$, and $x_{\text{exit}} = 1/n$.
  2. Cascade: solve low-stage $\dot{m}_{\text{CO}_2} = Q_{\text{LT}}/(h_1 - h_4)$, heat duty $\dot{Q}_{\text{cas}} = \dot{m}_{\text{CO}_2}(h_2 - h_3)$, then high-stage $\dot{m}_{\text{NH}_3} = \dot{Q}_{\text{cas}}/(h_5 - h_8)$.
- **Traps & conventions:** In overfeed, divide $Q_e$ by $h_{fg}$ (pure latent heat at $t_e$), not by $(h_1 - h_{\text{cond}})$, because the LPR already removed flash gas upstream of the pump.
- **Sanity check:** For $n = 4$ ammonia at $100\text{ TR}$ ($350\text{ kW}$), $\dot{V}_{\text{pump}}$ is small, near $1.5\text{ L/s}$ ($5.4\text{ m}^3/\text{h}$).

### Pattern 5: IIAR 2 Machinery Room Emergency Ventilation
- **Spot it:** Room dimensions ($L \times W \times H$) given with a request for emergency exhaust airflow or discharge nozzle sizing.
- **3-Minute Steps:**
  1. Room volume $V = L W H$ ($\text{m}^3$).
  2. Emergency exhaust at $30\text{ ACH}$: $\dot{V}_{\text{emerg}} = 30\,V / 3600$ ($\text{m}^3/\text{s}$).
  3. Nozzle area at $v_{\min} = 12.7\text{ m/s}$ ($2500\text{ fpm}$): $A = \dot{V}_{\text{emerg}} / 12.7$.
- **Traps & conventions:** Check whether normal occupied ventilation ($2.54\text{ L/(s}\cdot\text{m}^2\text{)}$ vs. $9.44\text{ L/(s}\cdot\text{person)}$) or emergency ventilation ($30\text{ ACH}$) is requested.
- **Sanity check:** $30\text{ ACH}$ equals one full room volume every $2\text{ minutes}$ ($V/120\text{ m}^3/\text{s}$).

## Appendix A. Formula Sheet

| Quantity | Governing Equation | Key Symbols & Units |
|---|---|---|
| **Actual compressor discharge enthalpy** | $h_2 = h_1 + \dfrac{h_{2s} - h_1}{\eta_{\text{is}}}$ | $h$ in $\text{kJ/kg}$; $\eta_{\text{is}}$ dimensionless |
| **Transcritical $\text{CO}_2$ refrigerating effect** | $q_e = h_1 - h_3$ (with $h_4 = h_3(P_{\text{gc}}, t_{\text{gc,out}})$) | $P_{\text{gc}} > 73.77\text{ bar}$ |
| **Optimum gas-cooler pressure condition** | $\left.\dfrac{\partial \text{COP}}{\partial P_{\text{gc}}}\right|_{t_e, t_{\text{gc,out}}} = 0$ | Approx. $90\text{ bar}$ ($35{}^\circ\text{C}$), $105\text{ bar}$ ($40{}^\circ\text{C}$), $121\text{ bar}$ ($45{}^\circ\text{C}$) |
| **Booster flash receiver vapor quality** | $x_{\text{rec}} = \dfrac{h_{\text{gc,out}} - h_{f,\text{rec}}}{h_{g,\text{rec}} - h_{f,\text{rec}}}$ | Dimensionless ($0 < x_{\text{rec}} < 1$) |
| **Booster total & flash-gas mass flows** | $\dot{m}_{\text{tot}} = \dfrac{\dot{m}_{\text{MT}} + \dot{m}_{\text{LT}}}{1 - x_{\text{rec}}}$, $\quad \dot{m}_{\text{fg}} = x_{\text{rec}}\,\dot{m}_{\text{tot}}$ | $\text{kg/s}$ |
| **Suction header mixing enthalpy** | $h_{\text{mix}} = \dfrac{\sum \dot{m}_i h_i}{\sum \dot{m}_i}$ | Adiabatic mixing at constant pressure |
| **Two-stage optimum intermediate pressure** | $P_{\text{int}} = \sqrt{P_{\text{evap}}\,P_{\text{cond}}}$ | **Absolute** pressures ($\text{kPa}$ or $\text{bar}$) |
| **Open flash intercooler mass balance** | $\dot{m}_{\text{high}} = \dot{m}_{\text{low}}\dfrac{h_2 - h_7}{h_3 - h_6}$ | States $1\text{–}8$ per Fig. 4(a) |
| **Compressor suction volumetric flow** | $\dot{V}_{\text{suc}} = \dot{m}\,v_{\text{suc}}$ | $\text{m}^3/\text{s}$ (multiply by $3600$ for $\text{m}^3/\text{h}$) |
| **Liquid overfeed pump flow & exit quality** | $\dot{m}_{\text{pump}} = n\dfrac{Q_e}{h_{fg}}$, $\quad \dot{V}_{\text{pump}} = \dfrac{\dot{m}_{\text{pump}}}{\rho_l}$, $\quad x_{\text{exit}} = \dfrac{1}{n}$ | $n = 2.5\text{ to }4$ for industrial $\text{NH}_3$ |
| **Cascade condenser heat balance** | $\dot{m}_{\text{low}}(h_2 - h_3) = \dot{m}_{\text{high}}(h_5 - h_8)$ | Closed cascade heat exchanger |
| **IIAR 2 emergency exhaust flow ($30\text{ ACH}$)** | $\dot{V}_{\text{emerg}} = \dfrac{30\,V_{\text{room}}}{3600} = \dfrac{V_{\text{room}}}{120}$ | $\text{m}^3/\text{s}$; upward nozzle $v \ge 12.7\text{ m/s}$ |

## Appendix B. Board and Design Traps

1. **Treating a transcritical $\text{CO}_2$ gas cooler as a condenser:** Above $30.98{}^\circ\text{C}$, $\text{CO}_2$ has no saturation pressure and no latent-heat plateau; $h_3$ depends on **both** $P_{\text{gc}}$ and $t_{\text{gc,out}}$.
2. **Assuming lower high-side pressure always improves COP:** Below $P_{\text{opt}}$ in a transcritical $\text{CO}_2$ cycle, dropping $P_{\text{gc}}$ moves state 3 onto the flat part of the supercritical isotherm and crashes $\text{COP}$ (Example 1: $0.83$ at $85\text{ bar}$ vs. $1.53$ at $100\text{ bar}$).
3. **Charging liquid $\text{CO}_2$ into an evacuated system:** Below $5.18\text{ bar}$ (triple point), liquid $\text{CO}_2$ freezes instantly into solid dry ice and clogs valves; always break vacuum with $\text{CO}_2$ vapor to $\ge 6\text{ bar}$ first.
4. **Ignoring $\text{CO}_2$ standstill pressure during tropical power outages:** Trapped $\text{CO}_2$ warming to $25{}^\circ\text{C}$ hits $64.3\text{ bar}$, blowing $45\text{ bar}$ receiver PRVs unless a backup auxiliary cooling unit holds receiver temperature below $+10{}^\circ\text{C}$.
5. **Forgetting the $(1 - x_{\text{rec}})$ denominator in booster racks:** Total gas-cooler mass flow is $\dot{m}_{\text{liq}}/(1 - x_{\text{rec}})$, not $\dot{m}_{\text{liq}}(1 + x_{\text{rec}})$.
6. **Using gauge pressure in $P_{\text{int}} = \sqrt{P_1 P_4}$:** At $-35{}^\circ\text{C}$, ammonia is under vacuum ($-8.3\text{ kPa gauge}$); taking the square root of a negative gauge pressure is meaningless. Always use absolute pressures.
7. **Assuming the high-stage compressor is physically larger than the booster:** Even though $\dot{m}_{\text{high}} > \dot{m}_{\text{low}}$, the booster handles much lower-density vapor ($v_1 \gg v_3$) and requires $2.5\times$ to $3\times$ the volumetric displacement.
8. **Running single-stage ammonia below $-25{}^\circ\text{C}$ at $35{}^\circ\text{C}$ condensing:** Ammonia's high $\gamma \approx 1.31$ pushes single-stage discharge above $180\text{–}210{}^\circ\text{C}$ and cokes oil; two-stage intercooling is mandatory.
9. **Using copper tubing or brass valves in ammonia plants:** Ammonia plus trace moisture corrodes copper alloys; all piping must be carbon steel or stainless steel.
10. **Dividing $Q_e$ by $(h_1 - h_{\text{cond}})$ in liquid overfeed pump sizing:** Flash gas was already separated inside the LPR; the evaporator coils receive saturated liquid at $t_e$, so $\dot{m}_{\text{evap}} = Q_e / h_{fg}$.
11. **Placing $\text{CO}_2$ and $\text{NH}_3$ leak sensors at the wrong height:** $\text{CO}_2$ ($M = 44$) sinks to the floor; $\text{NH}_3$ ($M = 17$) rises to the ceiling.
12. **Forgetting the deadman valve on ammonia oil pots:** Draining immiscible oil from the bottom of an LPR or intercooler without a self-closing valve risks an uncontrolled liquid ammonia release into the machinery room.

## Appendix C. Source Index and Figure Manifest

### Authoritative References Used

| Source | Scope in This Pack |
|---|---|
| *ASHRAE Handbook: Refrigeration (SI)*, Ch. 2 & Ch. 4 | Industrial ammonia two-stage boosters, open vs. closed intercoolers, liquid overfeed circulation ratios ($n = 2.5\text{–}4$), oil pots, $\text{NH}_3/\text{CO}_2$ cascade (Sections 1, 4, 5). |
| *ASHRAE Handbook: Refrigeration (SI)*, Ch. 3 | Transcritical R-744 gas coolers, triple-point dry-ice limit, booster racks, parallel compression, ejectors, standstill pressure, K65 piping (Sections 1, 2, 3, 6). |
| G. Lorentzen (1994), *Int. J. Refrig.* 17(5):292-301 | Foundations of the transcritical $\text{CO}_2$ cycle and gas-cooler heat rejection (Section 2). |
| F. Kauf (1999), *Int. J. Therm. Sci.* 38(4):325-330; S. M. Liao, T. S. Zhao, and A. Jakobsen (2000), *Appl. Therm. Eng.* 20(9):831-841 | Optimum gas-cooler discharge pressure $P_{\text{opt}}(t_{\text{gc,out}}, t_e)$ behavior and control (Section 2). |
| R. Span & W. Wagner (1996); Tillner-Roth EOS (NIST REFPROP standard) | Reference equations of state for all R-744 and R-717 thermodynamic states in Worked Examples 1 to 5 and Figs. 1, 2, 4, and 6. |
| *ANSI/IIAR 2-2021* & *ANSI/ASHRAE Standard 15* | Ammonia machinery-room detectors ($25 / 150 / 20,000\text{ ppm}$), $30\text{ ACH}$ emergency exhaust, $12.7\text{ m/s}$ upward discharge, $0.25\text{ in. wg}$ negative pressure, oil-pot self-closing valves (Sections 5, 6). |
| C. P. Arora, *Refrigeration and Air Conditioning*, 3rd ed., Ch. 4 & Ch. 9 | Baseline refrigerant properties, multi-pressure system fundamentals, and safety context linking to prerequisite packs (Sections 1, 4). |

### Figure Manifest (`Images/`)

| Figure | Filename (`.webp`) | Section | Data Basis / Content |
|---|---|---|---|
| Fig. 1 | `ref-co2-nh3-01-ph-comparison.webp` | Section 1 | Side-by-side Span-Wagner R-744 and Tillner-Roth R-717 $\log P$-$h$ domes with critical/triple/atmospheric lines and cycle overlays. |
| Fig. 2 | `ref-co2-nh3-02-transcritical-popt.webp` | Section 2 | R-744 supercritical isotherms ($35, 40, 45{}^\circ\text{C}$) and COP vs. $P_{\text{gc}}$ optimization curves ($t_e = -10{}^\circ\text{C}$, $\eta_{\text{is}} = 0.72$). |
| Fig. 3 | `ref-co2-nh3-03-co2-booster-schematic.webp` | Section 3 | Commercial transcritical $\text{CO}_2$ booster rack schematic comparing baseline FGBV against parallel compression. |
| Fig. 4 | `ref-co2-nh3-04-nh3-booster-cycle.webp` | Section 4 | Industrial two-stage R-717 booster layout with open flash intercooler and $\log P$-$h$ contrast vs. single-stage ($211{}^\circ\text{C}$ oil coking). |
| Fig. 5 | `ref-co2-nh3-05-overfeed-and-cascade.webp` | Section 5 | (a) Industrial ammonia liquid overfeed loop with LPR and oil pot; (b) low-charge $\text{NH}_3/\text{CO}_2$ industrial cascade. |
| Fig. 6 | `ref-co2-nh3-06-safety-thresholds.webp` | Section 6 | (a) R-744 standstill pressure curve vs. $45\text{ bar}$ PRV; (b) ANSI/IIAR 2-2021 ammonia concentration and response ladder. |
