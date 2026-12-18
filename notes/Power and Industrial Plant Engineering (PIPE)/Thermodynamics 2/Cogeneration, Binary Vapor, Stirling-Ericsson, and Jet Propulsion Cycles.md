---
type: reading-pack
area: Power and Industrial Plant Engineering
subject: Thermodynamics 2
topic: "Vapor power cycles"
subtopic:
  - "Cogeneration & binary vapor cycles"
  - "Brayton & other cycles"
  - "Stirling and Ericsson Cycles (ideal regeneration)"
  - "Jet Propulsion Cycles"
concepts:
  - Extraction-condensing and back-pressure cogeneration
  - Utilization factor, power-to-heat ratio, and first-law vs. second-law accounting
  - Binary vapor cycles (mercury-steam and organic Rankine cycles)
  - Condenser-boiler mass ratio and coupled thermal efficiency
  - Stirling and Ericsson cycles with ideal and partial regeneration
  - Ideal and actual turbojet cycles (diffuser, compressor, combustor, turbine, nozzle)
  - Thrust, specific thrust, propulsive power, Froude efficiency, and overall propulsive efficiency
  - Afterburners, turbofans, turboprops, and ramjets
sources:
  - "Cengel & Boles, Thermodynamics: An Engineering Approach, 8th ed. (2015), Ch. 9 Gas Power Cycles: Sec. 9-7 (Stirling & Ericsson), Sec. 9-11 (Ideal Jet-Propulsion Cycles)"
  - "Cengel & Boles, Thermodynamics: An Engineering Approach, 8th ed. (2015), Ch. 10 Vapor and Combined Power Cycles: Sec. 10-7 (Cogeneration), Sec. 10-8 (Combined and Binary Vapor Cycles)"
  - "Agulan, Lesson 5.0 Gas Turbine Power Plant: slides 20-24 (regeneration, combined cycles); Lesson 8.0 Combined Cycles and Cogeneration: slides 30-47, Problem Solving handout pp. 5-7"
  - "Capote & Mandawe, Power Plant Engineering Reviewer, Ch. 5 Gas Turbine Plant (pp. 345-350) and Ch. 6 Steam Power Plant (pp. 371-379)"
  - "IAPWS-IF97 steam properties (matching Cengel & Boles Table A-4 to A-6)"
status: unread
board-subject: PIPE
tags:
  - Thermodynamics-2
  - Cogeneration
  - Binary-vapor-cycle
  - Stirling-cycle
  - Ericsson-cycle
  - Jet-propulsion
  - Turbojet
semester: 2nd Year - 2nd Semester
needs:
  - "[[Gas Power Cycles]]"
  - "[[Vapor and Combined Power Cycles]]"
  - "[[Introductory Compressible Flow]]"
---

# Cogeneration, Binary Vapor, Stirling-Ericsson, and Jet Propulsion Cycles

> [!abstract] Overview
> - **Section 1 (Cogeneration cycles):** expands the ideal back-pressure plant in [[Vapor and Combined Power Cycles]] into adjustable extraction-condensing plants with pressure-reducing bypass valves, mixing chambers, turbine/pump irreversibilities, and power-to-heat trade-offs.
> - **Section 2 (Binary vapor cycles):** develops the coupled energy balance between a high-temperature topping vapor cycle (mercury) and a bottoming steam cycle, derives the working-fluid mass ratio, and introduces low-temperature organic Rankine cycles (ORC).
> - **Section 3 (Stirling and Ericsson cycles):** proves why ideal internal regeneration achieves Carnot efficiency, derives work and pressure-volume relations for both cycles, and quantifies the sharp efficiency penalty when regenerator effectiveness drops below 100 %.
> - **Section 4 (Jet propulsion cycles):** adapts the Brayton cycle from [[Gas Power Cycles]] and stagnation-flow relations from [[Introductory Compressible Flow]] to turbojets ($w_T = w_C$), actual component efficiencies, afterburners, turbofans, turboprops, and ramjets.
> - **Section 5 and study tools:** a cross-cycle comparison map, 7 folded self-checks, a 3-minute Board-Exam Solving Guide, Formula Sheet (Appendix A), Board Traps (Appendix B), and Source Index (Appendix C).

**Sources.** Cengel & Boles, *Thermodynamics: An Engineering Approach* (8th ed., 2015), Chapters 9 and 10 (cited as *Cengel & Boles 8e*); Agulan, Lesson 5.0 and Lesson 8.0 decks and Problem Solving handouts (cited as *Agulan L5.0* / *L8.0*); Capote & Mandawe, *Power Plant Engineering Reviewer* (cited as *Capote & Mandawe*); steam states verified with IAPWS-IF97[^keenan-iapws].

**How to read this pack.** Each of the first four sections opens with the physical hardware and thermodynamic motivation, builds the governing equations from First and Second Law balances, and closes with full worked examples computed from steam tables and ideal-gas relations. Use Section 5 to compare all four cycle families side by side, then test your speed on the Board-Exam Solving Guide.

**Assumed background.** You should already be comfortable with ideal and actual Rankine cycles and steam-table interpolation from [[Vapor and Combined Power Cycles]], Brayton cycle analysis and regeneration from [[Gas Power Cycles]], and stagnation enthalpy, Mach number, and isentropic nozzle/diffuser relations from [[Introductory Compressible Flow]]. Plant-level hardware layouts and station economics live in [[Combined Cycle Power Plants]] and [[Gas Turbine Power Plants]].

## 1. Cogeneration cycles

Walk through a sugar mill, pulp-and-paper plant, or petroleum refinery powerhouse and you will see insulated medium-pressure steam headers branching off the turbine casing straight toward evaporators, digestors, and reboilers, with condensate return lines feeding back to a deaerator or mixing tank. In a conventional steam power plant, roughly 55 to 70 % of the fuel energy is rejected at 30 to 45 °C in the condenser because that low-temperature latent heat cannot drive industrial heating. Raising the exhaust or extraction pressure to 0.4 to 1.0 MPa (saturation temperatures of 143 to 180 °C) sacrifices a slice of shaft work but turns that latent heat into useful process steam.

> [!tip] Quick fact
> - **Cogeneration (CHP)** produces both shaft/electrical power and useful process heat from a single fuel input.
> - **Utilization factor** $\varepsilon_u = (\dot{W}_{\text{net}} + \dot{Q}_p)/\dot{Q}_{\text{in}}$ is a First-Law metric, not a thermal efficiency; an ideal back-pressure plant with no condenser has $\varepsilon_u = 100\ \%$ even when $\eta_{\text{th}} \approx 20\ \%$.
> - **Topping cogeneration** generates electricity first and sends turbine exhaust to the process (most common); **bottoming cogeneration** heats a high-temperature industrial process first and recovers its waste heat to generate power.

### 1.1 Ideal back-pressure and adjustable extraction-condensing plants

[[Vapor and Combined Power Cycles#9.2 Cogeneration|Section 9.2 of Vapor and Combined Power Cycles]] introduced the **back-pressure cogeneration plant**, in which all boiler steam expands through a turbine directly to the process pressure $P_p$ and condenses completely inside the process heater. That layout reaches $\varepsilon_u = 100\ \%$ when piping heat losses are ignored, because zero heat is rejected to a condenser. Its operational weakness is rigidity: electrical power $\dot{W}_T$ and process heat $\dot{Q}_p$ are locked together in a fixed ratio. If the factory shuts down a process line at night, the turbine cannot run without dumping steam to atmosphere.

Real industrial plants solve this rigidity by combining three flow paths fed from the same boiler header:

1. **Pressure-reducing (expansion) valve** ($1 \to 2 \to 3$): throttles high-pressure boiler steam at constant enthalpy ($h_3 = h_1$) straight to the process pressure $P_p$ during peak heating demand when electrical demand is low.
2. **Extraction-condensing turbine** ($4 \to 5 \to 6$): extracts a controlled mass flow $\dot{m}_5$ at intermediate pressure $P_p$ for the process heater, while letting the remaining flow $\dot{m}_6$ expand all the way to a low-pressure condenser ($P_{\text{cond}} \approx 5\text{ to }10\ \text{kPa}$) to sustain electrical output.
3. **Condensate return and mixing chamber** ($7 + 9 \to 10$): condenses the process steam to saturated liquid at $P_p$ (state 7), pumps the condenser condensate from $P_{\text{cond}}$ up to $P_p$ via Pump I (state 9), mixes both streams adiabatically at $P_p$ (state 10), and feeds Pump II to return the full mass flow $\dot{m}_1$ to boiler pressure (state 11).

![[cogo-01-extraction-cogeneration.webp|560]]
*Adjustable extraction-condensing cogeneration plant: component flow diagram (left) and cycle $T$–$s$ diagram (right) showing isentropic turbine expansion ($1 \to 5 \to 6$) and constant-enthalpy throttling ($1 \to 3$). Based on Cengel & Boles 8e, Ch. 10, Sec. 10-7.*

This arrangement spans three distinct operating limits without shutting down the boiler *(Cengel & Boles 8e, Sec. 10-7)*:

- **Maximum power mode (no process heat):** expansion valve closed ($\dot{m}_2 = 0$), extraction valve closed ($\dot{m}_5 = 0$). All steam expands to the condenser; the plant behaves as a standard Rankine cycle ($\dot{Q}_p = 0$, $\varepsilon_u = \eta_{\text{th}}$).
- **Maximum process heat mode (no electrical power):** turbine inlet valve closed ($\dot{m}_4 = 0$). All steam passes through the expansion valve to the process heater; $\dot{W}_T = 0$ and $\varepsilon_u \approx 100\ \%$ (though throttling destroys substantial exergy).
- **Simultaneous cogeneration mode:** steam splits across the expansion valve, extraction port, and condensing tail to match both $\dot{W}_{\text{net}}$ and $\dot{Q}_p$ independently.

### 1.2 Governing balances and performance metrics

> [!info] Utilization factor and power-to-heat ratio
> The **utilization factor** ($\varepsilon_u$) is the ratio of total useful energy output (net work plus process heat) to the total heat supplied in the boiler. The **power-to-heat ratio** ($\text{PHR}$) compares the electrical output to the thermal output, while its reciprocal is the **heat-to-power ratio** ($\text{HPR}$).
>
> Formula: $\varepsilon_u = \dfrac{\dot{W}_{\text{net}} + \dot{Q}_p}{\dot{Q}_{\text{in}}} = 1 - \dfrac{\dot{Q}_{\text{out}}}{\dot{Q}_{\text{in}}}$ (for adiabatic piping and components), $\quad \text{PHR} = \dfrac{\dot{W}_{\text{net}}}{\dot{Q}_p}$, $\quad \text{HPR} = \dfrac{\dot{Q}_p}{\dot{W}_{\text{net}}}$
>
> Units: dimensionless (often expressed as a percentage for $\varepsilon_u$).
>
> Example: an extraction plant delivering $10.97\ \text{MW}$ net power and $26.20\ \text{MW}$ process heat from $42.97\ \text{MW}$ fuel input has $\varepsilon_u = 86.5\ \%$ and $\text{PHR} = 0.419$.
>
> *(Cengel & Boles 8e, Sec. 10-7; Agulan L8.0, slide 30)*

For the general extraction-condensing layout of Figure 1, write mass and energy balances component by component:

$$\dot{m}_1 = \dot{m}_2 + \dot{m}_4, \qquad \dot{m}_4 = \dot{m}_5 + \dot{m}_6, \qquad \dot{m}_7 = \dot{m}_3 + \dot{m}_5$$

- **Turbine power:** $\dot{W}_T = \dot{m}_4(h_4 - h_5) + \dot{m}_6(h_5 - h_6) = \dot{m}_5(h_4 - h_5) + \dot{m}_6(h_4 - h_6)$
- **Process heat delivered:** $\dot{Q}_p = \dot{m}_3 h_3 + \dot{m}_5 h_5 - \dot{m}_7 h_7$ (with $h_3 = h_1$ across the throttling valve)
- **Condenser heat rejected:** $\dot{Q}_{\text{out}} = \dot{m}_6(h_6 - h_8)$
- **Mixing chamber energy balance:** $\dot{m}_1 h_{10} = \dot{m}_7 h_7 + \dot{m}_6 h_9$
- **Total pump power:** $\dot{W}_P = \dot{m}_6 v_8(P_p - P_{\text{cond}}) + \dot{m}_1 v_{10}(P_1 - P_p)$
- **Boiler heat input:** $\dot{Q}_{\text{in}} = \dot{m}_1(h_1 - h_{11})$

> [!important] First-Law utilization vs. Second-Law quality
> A kilowatt of electrical work is 100 % available energy (exergy), whereas a kilowatt of process heat delivered at $T_p = 152\ ^\circ\text{C}$ ($425\ \text{K}$) in a $25\ ^\circ\text{C}$ ($298\ \text{K}$) environment carries a Carnot exergy factor of only $1 - 298/425 = 29.9\ \%$. Because $\varepsilon_u$ adds $\dot{W}_{\text{net}}$ and $\dot{Q}_p$ with equal weight, an inefficient turbine or an open throttling valve can keep $\varepsilon_u$ near 100 % while degrading high-value work into low-value heat. Always inspect $\eta_{\text{th}} = \dot{W}_{\text{net}}/\dot{Q}_{\text{in}}$ alongside $\varepsilon_u$.

> [!example] Worked Example 1. Ideal Extraction-Condensing Cogeneration Plant with Expansion Valve (Cengel & Boles 8e, Sec. 10-7 benchmark)
> Steam enters the main header of an ideal cogeneration plant at $7\ \text{MPa}$ and $500\ ^\circ\text{C}$ at a total flow rate of $15\ \text{kg/s}$. Ten percent of the steam is throttled through an expansion valve to $500\ \text{kPa}$ and sent directly to the process heater. Seventy percent expands through the turbine to $500\ \text{kPa}$ and is extracted for the process heater. The remaining twenty percent expands through the low-pressure turbine stages to the condenser at $5\ \text{kPa}$. Process condensate leaves the process heater as saturated liquid at $500\ \text{kPa}$, mixes with the pumped condenser condensate in a mixing chamber at $500\ \text{kPa}$, and is pumped to the boiler at $7\ \text{MPa}$. Determine (a) the net power output, (b) the process heat supplied, (c) the boiler heat input, and (d) the utilization factor and power-to-heat ratio.
>
> **Basis:** Steady flow, adiabatic components, isentropic turbine and pumps, IAPWS-IF97 steam properties.
>
> **Step 1. Mass flow rates**
> $\dot{m}_2 = \dot{m}_3 = 0.10(15\ \text{kg/s}) = 1.5\ \text{kg/s}$
> $\dot{m}_5 = 0.70(15\ \text{kg/s}) = 10.5\ \text{kg/s}$
> $\dot{m}_6 = \dot{m}_8 = \dot{m}_9 = 0.20(15\ \text{kg/s}) = 3.0\ \text{kg/s}$
> $\dot{m}_4 = \dot{m}_5 + \dot{m}_6 = 13.5\ \text{kg/s}$, $\quad \dot{m}_7 = \dot{m}_3 + \dot{m}_5 = 12.0\ \text{kg/s}$
>
> **Step 2. Fix turbine and throttling states (states 1, 3, 5, 6)**
> State 1 ($7\ \text{MPa}$, $500\ ^\circ\text{C}$): $h_1 = h_4 = 3411.25\ \text{kJ/kg}$, $s_1 = 6.7997\ \text{kJ/(kg}\cdot\text{K)}$
> State 3 (throttled to $500\ \text{kPa}$): $h_3 = h_1 = 3411.25\ \text{kJ/kg}$
> State 5 ($500\ \text{kPa}$, $s_5 = s_1 = 6.7997\ \text{kJ/(kg}\cdot\text{K)}$): at $500\ \text{kPa}$, $T_{\text{sat}} = 151.84\ ^\circ\text{C}$, $h_f = 640.19\ \text{kJ/kg}$, $h_g = 2748.11\ \text{kJ/kg}$, $s_f = 1.8606\ \text{kJ/(kg}\cdot\text{K)}$, $s_g = 6.8207\ \text{kJ/(kg}\cdot\text{K)}$. Since $s_5 < s_g$, state 5 is slightly wet:
> $$x_5 = \frac{6.7997 - 1.8606}{6.8207 - 1.8606} = 0.9958$$
> $$h_5 = 640.19 + (0.9958)(2748.11 - 640.19) = 2739.24\ \text{kJ/kg}$$
> State 6 ($5\ \text{kPa}$, $s_6 = s_1 = 6.7997\ \text{kJ/(kg}\cdot\text{K)}$): at $5\ \text{kPa}$, $h_f = 137.77\ \text{kJ/kg}$, $h_{fg} = 2423.00\ \text{kJ/kg}$, $s_f = 0.4763\ \text{kJ/(kg}\cdot\text{K)}$, $s_{fg} = 7.9177\ \text{kJ/(kg}\cdot\text{K)}$:
> $$x_6 = \frac{6.7997 - 0.4763}{7.9177} = 0.7987$$
> $$h_6 = 137.77 + (0.7987)(2423.00) = 2072.90\ \text{kJ/kg}$$
>
> **Step 3. Fix liquid, pump, and mixing-chamber states (states 7, 8, 9, 10, 11)**
> State 7 (sat. liquid at $500\ \text{kPa}$): $h_7 = 640.19\ \text{kJ/kg}$
> State 8 (sat. liquid at $5\ \text{kPa}$): $h_8 = 137.77\ \text{kJ/kg}$, $v_8 = 0.001005\ \text{m}^3/\text{kg}$
> Pump I ($5\ \text{kPa} \to 500\ \text{kPa}$):
> $$w_{P,\text{I}} = v_8(P_p - P_{\text{cond}}) = (0.001005\ \text{m}^3/\text{kg})(500 - 5)\ \text{kPa} = 0.498\ \text{kJ/kg}$$
> $$h_9 = h_8 + w_{P,\text{I}} = 137.77 + 0.498 = 138.26\ \text{kJ/kg}$$
> Mixing chamber at $500\ \text{kPa}$:
> $$h_{10} = \frac{\dot{m}_7 h_7 + \dot{m}_9 h_9}{\dot{m}_1} = \frac{(12.0)(640.19) + (3.0)(138.26)}{15.0} = 539.80\ \text{kJ/kg}$$
> At $500\ \text{kPa}$ and $h_{10} = 539.80\ \text{kJ/kg}$, $v_{10} = 0.001068\ \text{m}^3/\text{kg}$.
> Pump II ($500\ \text{kPa} \to 7000\ \text{kPa}$):
> $$w_{P,\text{II}} = v_{10}(P_1 - P_p) = (0.001068\ \text{m}^3/\text{kg})(7000 - 500)\ \text{kPa} = 6.942\ \text{kJ/kg}$$
> $$h_{11} = h_{10} + w_{P,\text{II}} = 539.80 + 6.942 = 546.74\ \text{kJ/kg}$$
>
> **Step 4. Power, heat rates, and efficiencies**
> $$\dot{W}_T = \dot{m}_4(h_4 - h_5) + \dot{m}_6(h_5 - h_6) = (13.5)(3411.25 - 2739.24) + (3.0)(2739.24 - 2072.90) = 11\,071.2\ \text{kW}$$
> $$\dot{W}_P = \dot{m}_6 w_{P,\text{I}} + \dot{m}_1 w_{P,\text{II}} = (3.0)(0.498) + (15.0)(6.942) = 105.6\ \text{kW}$$
> $$\dot{W}_{\text{net}} = 11\,071.2 - 105.6 = 10\,965.5\ \text{kW} = 10.97\ \text{MW}$$
> $$\dot{Q}_p = \dot{m}_3 h_3 + \dot{m}_5 h_5 - \dot{m}_7 h_7 = (1.5)(3411.25) + (10.5)(2739.24) - (12.0)(640.19) = 26\,196.7\ \text{kW} = 26.20\ \text{MW}$$
> $$\dot{Q}_{\text{in}} = \dot{m}_1(h_1 - h_{11}) = (15.0)(3411.25 - 546.74) = 42\,967.6\ \text{kW} = 42.97\ \text{MW}$$
> $$\varepsilon_u = \frac{\dot{W}_{\text{net}} + \dot{Q}_p}{\dot{Q}_{\text{in}}} = \frac{10\,965.5 + 26\,196.7}{42\,967.6} = 0.8649 = 86.49\ \%$$
> $$\text{PHR} = \frac{10\,965.5}{26\,196.7} = 0.419 \qquad (\eta_{\text{th}} = 10\,965.5 / 42\,967.6 = 25.52\ \%)$$
>
> Check via condenser rejection: $\dot{Q}_{\text{out}} = (3.0)(2072.90 - 137.77) = 5805.4\ \text{kW}$, and $1 - 5805.4/42\,967.6 = 86.49\ \%$.
>
> > [!success] Answer
> > $\boxed{\dot{W}_{\text{net}} = 10.97\ \text{MW},\quad \dot{Q}_p = 26.20\ \text{MW},\quad \dot{Q}_{\text{in}} = 42.97\ \text{MW},\quad \varepsilon_u = 86.5\ \%,\quad \text{PHR} = 0.419}$

> [!example] Worked Example 2. Effect of Turbine and Pump Irreversibilities on Back-Pressure Cogeneration (Board-Format Extension of [[Vapor and Combined Power Cycles#9.2 Cogeneration]])
> Re-analyze the back-pressure cogeneration plant from [[Vapor and Combined Power Cycles#9.2 Cogeneration]] ($P_1 = 4\ \text{MPa}$, $T_1 = 400\ ^\circ\text{C}$, $\dot{m} = 10\ \text{kg/s}$, which exhausts to a process heater at $0.4\ \text{MPa}$), now with an actual turbine efficiency $\eta_T = 85\ \%$ and pump efficiency $\eta_P = 80\ \%$. Determine (a) actual net power, (b) process heat available, (c) thermal efficiency and utilization factor for adiabatic piping, and (d) utilization factor if 8 % of the process heat is lost in distribution piping.
>
> **Basis:** Steady flow, IAPWS-IF97 steam properties; condensate leaves the process heater as saturated liquid at $0.4\ \text{MPa}$.
>
> **Step 1. Ideal and actual turbine exit states**
> State 1 ($4\ \text{MPa}$, $400\ ^\circ\text{C}$): $h_1 = 3214.37\ \text{kJ/kg}$, $s_1 = 6.7712\ \text{kJ/(kg}\cdot\text{K)}$
> State 2s ($0.4\ \text{MPa}$, $s_{2s} = s_1$): $x_{2s} = 0.9757$, $h_{2s} = 2686.28\ \text{kJ/kg}$ (with $h_f = 604.72\ \text{kJ/kg}$, $h_g = 2738.06\ \text{kJ/kg}$, $v_f = 0.001084\ \text{m}^3/\text{kg}$).
> Actual turbine exit:
> $$h_{2a} = h_1 - \eta_T(h_1 - h_{2s}) = 3214.37 - (0.85)(3214.37 - 2686.28) = 2765.50\ \text{kJ/kg}$$
> Because $h_{2a} > h_g = 2738.06\ \text{kJ/kg}$, turbine friction pushes the exhaust into the superheated region ($T_{2a} = 155.6\ ^\circ\text{C}$ vs. $T_{\text{sat}} = 143.6\ ^\circ\text{C}$).
>
> **Step 2. Actual pump work and boiler inlet**
> $$w_{P,s} = v_3(P_1 - P_3) = (0.001084\ \text{m}^3/\text{kg})(4000 - 400)\ \text{kPa} = 3.901\ \text{kJ/kg}$$
> $$w_{P,a} = \frac{w_{P,s}}{\eta_P} = \frac{3.901}{0.80} = 4.876\ \text{kJ/kg}$$
> $$h_{4a} = h_3 + w_{P,a} = 604.72 + 4.876 = 609.60\ \text{kJ/kg}$$
>
> **Step 3. Net power, process heat, and efficiencies**
> $$\dot{W}_{T,a} = (10)(3214.37 - 2765.50) = 4488.8\ \text{kW}, \qquad \dot{W}_{P,a} = (10)(4.876) = 48.8\ \text{kW}$$
> $$\dot{W}_{\text{net},a} = 4488.8 - 48.8 = 4440.0\ \text{kW} = 4.44\ \text{MW}$$
> $$\dot{Q}_{p,a} = (10)(2765.50 - 604.72) = 21\,607.7\ \text{kW} = 21.61\ \text{MW}$$
> $$\dot{Q}_{\text{in},a} = (10)(3214.37 - 609.60) = 26\,047.7\ \text{kW} = 26.05\ \text{MW}$$
> $$\eta_{\text{th},a} = \frac{4440.0}{26\,047.7} = 17.05\ \%, \qquad \varepsilon_{u,\text{adiab}} = \frac{4440.0 + 21\,607.7}{26\,047.7} = 100.0\ \%$$
> With 8 % piping heat loss, delivered process heat is $\dot{Q}_{p,\text{del}} = 0.92(21\,607.7) = 19\,879.1\ \text{kW}$:
> $$\varepsilon_{u,\text{loss}} = \frac{4440.0 + 19\,879.1}{26\,047.7} = 93.36\ \%$$
>
> Notice the physical lesson: compared with the ideal cycle ($\dot{W}_T = 5.28\ \text{MW}$, $\dot{Q}_p = 20.82\ \text{MW}$), turbine inefficiency cut shaft work by $792\ \text{kW}$ and added that exact $792\ \text{kW}$ to the process heater enthalpy. Adiabatic $\varepsilon_u$ remained $100\ \%$ while electrical efficiency dropped from $20.1\ \%$ to $17.1\ \%$.
>
> > [!success] Answer
> > $\boxed{\dot{W}_{\text{net},a} = 4.44\ \text{MW},\quad \dot{Q}_{p,a} = 21.61\ \text{MW},\quad \eta_{\text{th},a} = 17.1\ \%,\quad \varepsilon_u = 100\ \%\ (\text{adiabatic}) \text{ or } 93.4\ \%\ (\text{8 \% loss})}$

## 2. Binary vapor cycles

Inside a mercury-steam binary power station, a compact mercury boiler sits directly inside the furnace above the steam economizer and superheater, feeding a mercury turbine mounted atop a shell-and-tube condenser-boiler vessel. Mercury vapor enters the mercury turbine at $515\ ^\circ\text{C}$ under only $1.0\ \text{MPa}$ (10 bar), expands to $277\ ^\circ\text{C}$, and condenses on the outside of water tubes to boil pressurized feedwater at $250\ ^\circ\text{C}$ ($4\ \text{MPa}$). No single working fluid behaves well across the entire temperature span from furnace flame ($> 1000\ ^\circ\text{C}$) to cooling water ($30\ ^\circ\text{C}$), so a binary cycle splits the range between two coupled Rankine cycles.

> [!tip] Quick fact
> - **Water's high-temperature limitation:** its critical temperature is only **$373.95\ ^\circ\text{C}$**, so raising the average heat-addition temperature requires extreme boiler pressures ($> 15\text{ to }25\ \text{MPa}$) and extensive superheating.
> - **Mercury's low-temperature limitation:** at $40\ ^\circ\text{C}$, mercury's saturation pressure is less than $0.001\ \text{kPa}$ and its specific volume exceeds $100\,000\ \text{m}^3/\text{kg}$, so a low-temperature mercury turbine is physically impractical.
> - In a mercury-steam plant with furnace economizer and superheater, the mercury condenser supplies only the **latent heat of vaporization** ($h_{fg}$) of the water.

### 2.1 Working-fluid criteria and the condenser-boiler balance

An ideal vapor-cycle working fluid would combine six traits *(Cengel & Boles 8e, Sec. 10-8)*:

1. High critical temperature so boiling occurs near metallurgical limits ($550\text{ to }650\ ^\circ\text{C}$).
2. Moderate saturation pressure at the maximum temperature to avoid thick-walled pressure vessels.
3. Saturation pressure slightly above atmospheric at the condenser temperature to prevent air in-leakage.
4. High enthalpy of vaporization ($h_{fg}$) so mass flow rate and equipment size stay compact.
5. Nearly vertical saturated vapor line (or slight positive slope) to avoid wet turbine exhaust.
6. Non-toxic, non-corrosive, chemically stable, and inexpensive.

Water satisfies traits 3, 4, and 6 near ambient temperature, while liquid metals (mercury, potassium, sodium) satisfy traits 1 and 2 at high temperature. Coupling them through a **mercury condenser / water boiler** links their mass flow rates by a First-Law balance on the heat exchanger.

![[cogo-02-binary-vapor-cycle.webp|540]]
*Mercury–steam binary vapor cycle on a $T$–$s$ diagram scaled per kilogram of steam: the topping mercury cycle ($a \to b \to c \to d$) rejects its condensation heat across a $\Delta T \approx 27\ ^\circ\text{C}$ pinch to evaporate water ($4' \to 1'$), while furnace flue gas supplies the economizer ($4 \to 4'$) and superheater ($1' \to 1$). Adapted from Agulan L8.0, slides 43–44, and Cengel & Boles 8e, Sec. 10-8.*

> [!info] Binary vapor cycle mass ratio and efficiency
> Let $m = \dot{m}_{\text{top}} / \dot{m}_{\text{bot}}$ be the mass of topping fluid (mercury) circulated per kilogram of bottoming fluid (steam).
>
> **Case A (Mercury supplies only water latent heat; economizer and superheater are furnace-fired):**
> $$m(h_b - h_c) = h_{g,\text{steam}} - h_{f,\text{steam}} = h_{fg,\text{steam}} \implies m = \frac{h_{fg,\text{steam}}}{h_b - h_c}$$
> Total heat input per kg of steam: $q_{\text{in}} = m(h_a - h_d) + (h_{f,\text{steam}} - h_4) + (h_1 - h_{g,\text{steam}})$
>
> **Case B (Topping cycle supplies all heat to bottoming cycle, no separate furnace economizer/superheater):**
> $$m(h_b - h_c) = h_1 - h_4 \implies m = \frac{h_1 - h_4}{h_b - h_c}$$
> In Case B only, the combined thermal efficiency reduces to the classic series-cycle identity:
> $$\eta_{\text{bin}} = \eta_1 + \eta_2 - \eta_1\eta_2$$
>
> Units: $m$ in $\text{kg}_{\text{top}}/\text{kg}_{\text{bot}}$; $\eta_{\text{bin}}$ dimensionless.
>
> *(Agulan L8.0, slides 42–44; [[Combined Cycle Power Plants#A.4 Binary vapor (mercury-steam) cycle|Combined Cycle Power Plants, Appendix A.4]])*

Watch the distinction between Case A and Case B carefully. If the furnace heats the steam economizer and superheater directly (Case A, which is the standard Philippine board setup in Agulan L8.0), part of $q_{\text{in}}$ bypasses the mercury cycle, so $\eta_{\text{bin}} = w_{\text{net}}/q_{\text{in}}$ is lower than $\eta_1 + \eta_2 - \eta_1\eta_2$.

### 2.2 Organic Rankine cycles for low-temperature heat

Mercury-steam stations were abandoned after mid-20th-century trials (such as the Schiller and Kearny stations) because mercury is toxic, costly, and fails to wet steel boiler tubes without chemical additives, and because modern supercritical steam cycles plus Brayton-Rankine combined cycles surpassed 55 to 60 % efficiency safely *(Agulan L8.0, slides 42–47; [[Combined Cycle Power Plants#6. The binary vapor cycle]])*.

The binary vapor principle lives on at the **low-temperature** end of the spectrum in **Organic Rankine Cycles (ORC)** used in binary geothermal plants (100 to 180 °C brine) and industrial waste-heat recovery. Here, hot geothermal brine or exhaust oil is the heat source for a closed secondary cycle running on an organic fluid such as isobutane, isopentane, or R-245fa. Because organic fluids have low boiling points and **retrograde (positive-slope) saturated vapor lines**, they expand cleanly into the superheated region without moisture erosion on turbine blades (see [[Geothermal Power Plants]] for plant-level binary geothermal hardware).

> [!example] Worked Example 3. Mercury-Steam Binary Vapor Cycle (Agulan L8.0 / Textbook Standard Format)
> A mercury-steam binary vapor plant operates with mercury entering its turbine as saturated vapor at $1.0\ \text{MPa}$ ($515.5\ ^\circ\text{C}$, $h_a = 363.0\ \text{kJ/kg}$, $s_a = 0.5259\ \text{kJ/(kg}\cdot\text{K)}$) and condensing at $0.02\ \text{MPa}$ ($277.3\ ^\circ\text{C}$, $h_{f,b} = 38.35\ \text{kJ/kg}$, $h_{fg,b} = 294.70\ \text{kJ/kg}$, $s_{f,b} = 0.0967\ \text{kJ/(kg}\cdot\text{K)}$, $s_{fg,b} = 0.5354\ \text{kJ/(kg}\cdot\text{K)}$, $v_{f,c} = 0.000077\ \text{m}^3/\text{kg}$). The mercury condenser evaporates water at $4.0\ \text{MPa}$ ($T_{\text{sat}} = 250.36\ ^\circ\text{C}$), while furnace flue gas heats the feedwater in an economizer and superheats the steam to $450\ ^\circ\text{C}$. Steam condenses at $10\ \text{kPa}$. Both turbines have an isentropic efficiency of $85\ \%$, and pump work is isentropic. Determine (a) the mass of mercury circulated per kilogram of steam, (b) the total heat supplied and net work per kilogram of steam, and (c) the binary thermal efficiency compared with the standalone steam cycle.
>
> **Basis:** Steady flow, IAPWS-IF97 steam properties, Case A (mercury supplies water $h_{fg}$ only).
>
> **Step 1. Mercury cycle states ($a, b, c, d$)**
> $$x_{bs} = \frac{s_a - s_{f,b}}{s_{fg,b}} = \frac{0.5259 - 0.0967}{0.5354} = 0.8016$$
> $$h_{bs} = h_{f,b} + x_{bs} h_{fg,b} = 38.35 + (0.8016)(294.70) = 274.59\ \text{kJ/kg}$$
> $$h_b = h_a - \eta_{T,\text{Hg}}(h_a - h_{bs}) = 363.0 - (0.85)(363.0 - 274.59) = 287.86\ \text{kJ/kg}$$
> $$h_c = h_{f,b} = 38.35\ \text{kJ/kg}$$
> $$w_{P,\text{Hg}} = v_{f,c}(P_a - P_b) = (0.000077\ \text{m}^3/\text{kg})(1000 - 20)\ \text{kPa} = 0.0755\ \text{kJ/kg}$$
> $$h_d = h_c + w_{P,\text{Hg}} = 38.35 + 0.0755 = 38.43\ \text{kJ/kg}$$
>
> **Step 2. Steam cycle states ($1, 2, 3, 4$)**
> At $4.0\ \text{MPa}$ saturation: $h_{f,4} = 1087.43\ \text{kJ/kg}$, $h_{g,4} = 2800.90\ \text{kJ/kg}$, $h_{fg,\text{steam}} = 1713.47\ \text{kJ/kg}$.
> State 1 ($4.0\ \text{MPa}$, $450\ ^\circ\text{C}$): $h_1 = 3330.99\ \text{kJ/kg}$, $s_1 = 6.9383\ \text{kJ/(kg}\cdot\text{K)}$.
> State 2s ($10\ \text{kPa}$, $s_{2s} = s_1$): $x_{2s} = 0.8386$, $h_{2s} = 2197.77\ \text{kJ/kg}$.
> $$h_2 = h_1 - \eta_{T,\text{st}}(h_1 - h_{2s}) = 3330.99 - (0.85)(3330.99 - 2197.77) = 2367.75\ \text{kJ/kg}$$
> State 3 (sat. liquid at $10\ \text{kPa}$): $h_3 = 191.81\ \text{kJ/kg}$, $v_3 = 0.001010\ \text{m}^3/\text{kg}$.
> $$w_{P,\text{st}} = (0.001010\ \text{m}^3/\text{kg})(4000 - 10)\ \text{kPa} = 4.03\ \text{kJ/kg}$$
> $$h_4 = 191.81 + 4.03 = 195.84\ \text{kJ/kg}$$
>
> **Step 3. Mercury-to-steam mass ratio**
> $$m = \frac{h_{fg,\text{steam}}}{h_b - h_c} = \frac{1713.47\ \text{kJ/kg steam}}{(287.86 - 38.35)\ \text{kJ/kg Hg}} = 6.867\ \text{kg Hg/kg steam}$$
>
> **Step 4. Heat inputs, work outputs, and binary efficiency (per kg of steam)**
> $$q_{\text{Hg}} = m(h_a - h_d) = (6.867)(363.0 - 38.43) = 2229.0\ \text{kJ/kg}$$
> $$q_{\text{econ}} = h_{f,4} - h_4 = 1087.43 - 195.84 = 891.6\ \text{kJ/kg}$$
> $$q_{\text{SH}} = h_1 - h_{g,4} = 3330.99 - 2800.90 = 530.1\ \text{kJ/kg}$$
> $$q_{\text{in}} = 2229.0 + 891.6 + 530.1 = 3650.7\ \text{kJ/kg steam}$$
> $$w_{T,\text{Hg}} = m(h_a - h_b) = (6.867)(363.0 - 287.86) = 516.1\ \text{kJ/kg}$$
> $$w_{T,\text{st}} = h_1 - h_2 = 3330.99 - 2367.75 = 963.2\ \text{kJ/kg}$$
> $$w_{P,\text{tot}} = m w_{P,\text{Hg}} + w_{P,\text{st}} = (6.867)(0.0755) + 4.03 = 4.55\ \text{kJ/kg}$$
> $$w_{\text{net}} = 516.1 + 963.2 - 4.55 = 1474.7\ \text{kJ/kg steam}$$
> $$\eta_{\text{bin}} = \frac{1474.7}{3650.7} = 0.4040 = 40.40\ \%$$
>
> For comparison, the standalone steam cycle operating between the same $4\ \text{MPa}$, $450\ ^\circ\text{C}$ and $10\ \text{kPa}$ with $\eta_T = 85\ \%$ gives $\eta_{\text{st}} = (963.2 - 4.03)/(3330.99 - 195.84) = 30.60\ \%$. Adding the mercury topping cycle lifts overall efficiency by nearly 10 percentage points.
>
> > [!success] Answer
> > $\boxed{m = 6.87\ \text{kg Hg/kg steam},\quad q_{\text{in}} = 3650.7\ \text{kJ/kg},\quad w_{\text{net}} = 1474.7\ \text{kJ/kg},\quad \eta_{\text{bin}} = 40.4\ \%\ (\text{vs. } 30.6\ \% \text{ standalone})}$

## 3. Stirling and Ericsson cycles

Look inside a dish-Stirling solar generator or a laboratory Stirling engine and you see a sealed cylinder filled with pressurized helium or hydrogen, a power piston, a lightweight displacer piston, and a porous stainless-steel wire-mesh matrix sitting between the hot heater head and the cold cooler. No fuel explodes inside the cylinder; heat enters continuously through the hot metal wall from concentrated sunlight, biomass, or a radioisotope. As the displacer shuttles gas back and forth through the wire-mesh **regenerator**, the mesh stores heat when hot gas flows toward the cold end and returns that exact heat when cold gas flows back toward the hot end.

> [!tip] Quick fact
> - Both the **Stirling** and **Ericsson** cycles are **totally reversible** with ideal regeneration ($\varepsilon_R = 1$) and therefore achieve the **Carnot efficiency**, $\eta_{\text{th}} = 1 - T_L/T_H$.
> - **Stirling** replaces the Carnot isentropics with **two constant-volume (isochoric)** regeneration processes; **Ericsson** replaces them with **two constant-pressure (isobaric)** regeneration processes.
> - Real Stirling engines favor **helium or hydrogen** over air because their high gas constant $R$ and thermal conductivity produce much higher specific work and faster heat transfer through the regenerator.

### 3.1 Carnot limitations and internal regeneration

A gas Carnot cycle operating between $T_H$ and $T_L$ requires isothermal heat transfer (which demands very slow piston motion to let heat cross the cylinder wall) followed immediately by isentropic compression and expansion (which demands rapid motion or perfect insulation) inside the same cylinder. Even worse, the isentropes and isotherms enclose a very thin sliver on a $P$–$v$ diagram, giving a tiny mean effective pressure (MEP) that barely overcomes mechanical friction.

Robert Stirling (1816) and John Ericsson (1833) kept the two isothermal legs at $T_H$ and $T_L$ so all *external* heat transfer remains reversible, and replaced the two isentropic legs with internal regenerative heat exchange. Because the two regeneration curves on a $T$–$s$ diagram are horizontally congruent (shifted by $\Delta s = R\ln r_v$ or $R\ln r_p$), the area under the cooling curve ($4 \to 1$) equals the area under the heating curve ($2 \to 3$).

![[cogo-03-stirling-ericsson-pv-ts.webp|580]]
*Ideal Stirling cycle (top: $P$–$v$ and $T$–$s$) and ideal Ericsson cycle (bottom: $P$–$v$ and $T$–$s$) plotted for air between $T_L = 300\ \text{K}$ and $T_H = 1000\ \text{K}$ at ratio $5$. In both cycles, the heat rejected during process $4 \to 1$ transfers internally through the regenerator to supply process $2 \to 3$. Based on Cengel & Boles 8e, Sec. 9-7.*

### 3.2 The Stirling cycle

> [!info] Stirling cycle
> A closed, externally heated gas cycle composed of four internally reversible processes:
> - **1–2:** Isothermal compression at $T_L$ (heat rejected $q_{\text{out}} = R T_L \ln r_v$).
> - **2–3:** Constant-volume ($v = v_2$) heat addition from the regenerator ($q_{23} = c_v(T_H - T_L)$).
> - **3–4:** Isothermal expansion at $T_H$ (heat added $q_{\text{in}} = R T_H \ln r_v$).
> - **4–1:** Constant-volume ($v = v_1$) heat rejection to the regenerator ($q_{41} = c_v(T_L - T_H) = -q_{23}$).
>
> Here $r_v = v_1/v_2 = v_4/v_3$ is the compression ratio. Net work and ideal efficiency:
> $$w_{\text{net}} = R(T_H - T_L)\ln r_v, \qquad \eta_{\text{Stirling,ideal}} = \frac{w_{\text{net}}}{q_{34}} = 1 - \frac{T_L}{T_H}$$
>
> *(Cengel & Boles 8e, Sec. 9-7; [[Gas Power Cycles#6.3 Ericsson and Stirling cycles]])*

Because $w_{23} = 0$ and $w_{41} = 0$ (constant volume), all work occurs on the two isotherms. Pressure ratios around the cycle follow directly from the ideal-gas law:

$$\frac{P_2}{P_1} = r_v, \qquad \frac{P_3}{P_2} = \frac{T_H}{T_L}, \qquad \frac{P_4}{P_1} = \frac{T_H}{T_L}$$

**Imperfect regeneration ($\varepsilon_R < 1$).** A real wire-mesh regenerator recovers only a fraction $\varepsilon_R$ of $q_{41} = c_v(T_H - T_L)$. The external heater must make up the shortfall $(1 - \varepsilon_R)c_v(T_H - T_L)$ in addition to the isothermal expansion heat $R T_H \ln r_v$, while net work $w_{\text{net}}$ stays unchanged:

$$q_{\text{in},\varepsilon} = R T_H \ln r_v + (1 - \varepsilon_R)c_v(T_H - T_L)$$

$$\eta_{\text{Stirling},\varepsilon} = \frac{R(T_H - T_L)\ln r_v}{R T_H \ln r_v + (1 - \varepsilon_R)c_v(T_H - T_L)} = \frac{1 - T_L/T_H}{1 + \dfrac{(1 - \varepsilon_R)(1 - T_L/T_H)}{(k - 1)\ln r_v}}$$

Notice how the second form uses $c_v/R = 1/(k - 1)$. When $\varepsilon_R = 1$, the denominator is $1$ and Carnot efficiency is recovered. When $\varepsilon_R = 0$ (no regenerator), efficiency plunges well below Carnot because the external heater must supply the entire sensible heating from $T_L$ to $T_H$.

### 3.3 The Ericsson cycle

> [!info] Ericsson cycle
> A steady-flow (or closed) gas cycle composed of four internally reversible processes:
> - **1–2:** Isothermal compression at $T_L$ from $P_L$ to $P_H$ ($w_C = q_{\text{out}} = R T_L \ln r_p$).
> - **2–3:** Constant-pressure ($P = P_H$) heat addition in a counter-flow regenerator ($q_{23} = c_p(T_H - T_L)$).
> - **3–4:** Isothermal expansion at $T_H$ from $P_H$ to $P_L$ ($w_T = q_{\text{in}} = R T_H \ln r_p$).
> - **4–1:** Constant-pressure ($P = P_L$) heat rejection in the regenerator ($q_{41} = -c_p(T_H - T_L) = -q_{23}$).
>
> Here $r_p = P_H/P_L$ is the pressure ratio. Net work and ideal efficiency:
> $$w_{\text{net}} = R(T_H - T_L)\ln r_p, \qquad \eta_{\text{Ericsson,ideal}} = 1 - \frac{T_L}{T_H}$$
>
> With regenerator effectiveness $\varepsilon_R < 1$ (using $c_p/R = k/(k - 1)$):
> $$\eta_{\text{Ericsson},\varepsilon} = \frac{R(T_H - T_L)\ln r_p}{R T_H \ln r_p + (1 - \varepsilon_R)c_p(T_H - T_L)} = \frac{1 - T_L/T_H}{1 + \dfrac{k(1 - \varepsilon_R)(1 - T_L/T_H)}{(k - 1)\ln r_p}}$$
>
> *(Cengel & Boles 8e, Sec. 9-7; [[Gas Power Cycles#6.2 Intercooling and reheating]])*

The Ericsson cycle connects directly to practical gas turbines. In [[Gas Power Cycles#6.2 Intercooling and reheating]], you saw that adding intercooling stages makes compression approach isothermal compression at $T_L$, adding reheat stages makes expansion approach isothermal expansion at $T_H$, and pairing them with a counter-flow regenerator recovers the hot exhaust heat. In the limit of infinite intercooling and reheat stages with ideal regeneration, the Brayton cycle becomes the Ericsson cycle.

> [!example] Worked Example 4. Ideal and Non-Ideal Regenerative Stirling Cycle
> An ideal Stirling cycle uses air ($R = 0.287\ \text{kJ/(kg}\cdot\text{K)}$, $c_v = 0.718\ \text{kJ/(kg}\cdot\text{K)}$) operating between $T_L = 300\ \text{K}$ and $T_H = 1000\ \text{K}$ with a compression ratio $r_v = v_1/v_2 = 5$. At the start of isothermal compression, $P_1 = 100\ \text{kPa}$. Find (a) the pressure at all four states, (b) the net specific work, regenerator heat transfer, and mean effective pressure (MEP), and (c) the thermal efficiency for $\varepsilon_R = 100\ \%$, $\varepsilon_R = 80\ \%$, and $\varepsilon_R = 0\ \%$ (no regenerator).
>
> **Basis:** Cold-air-standard ideal gas, closed reversible processes.
>
> **Step 1. Specific volumes and pressures**
> $$v_1 = v_4 = \frac{R T_L}{P_1} = \frac{(0.287\ \text{kJ/(kg}\cdot\text{K)})(300\ \text{K})}{100\ \text{kPa}} = 0.8610\ \text{m}^3/\text{kg}$$
> $$v_2 = v_3 = \frac{v_1}{r_v} = \frac{0.8610}{5} = 0.1722\ \text{m}^3/\text{kg}$$
> $$P_2 = P_1 r_v = (100\ \text{kPa})(5) = 500.0\ \text{kPa}$$
> $$P_3 = P_2 \frac{T_H}{T_L} = (500.0\ \text{kPa})\frac{1000}{300} = 1666.7\ \text{kPa}$$
> $$P_4 = P_1 \frac{T_H}{T_L} = (100\ \text{kPa})\frac{1000}{300} = 333.3\ \text{kPa}$$
>
> **Step 2. Work, regenerator heat, and MEP**
> $$w_{\text{comp}} = R T_L \ln r_v = (0.287)(300)\ln 5 = 138.57\ \text{kJ/kg}$$
> $$w_{\text{exp}} = R T_H \ln r_v = (0.287)(1000)\ln 5 = 461.91\ \text{kJ/kg}$$
> $$w_{\text{net}} = w_{\text{exp}} - w_{\text{comp}} = 461.91 - 138.57 = 323.34\ \text{kJ/kg}$$
> $$q_{\text{regen}} = c_v(T_H - T_L) = (0.718)(1000 - 300) = 502.60\ \text{kJ/kg}$$
> $$\text{MEP} = \frac{w_{\text{net}}}{v_1 - v_2} = \frac{323.34\ \text{kJ/kg}}{(0.8610 - 0.1722)\ \text{m}^3/\text{kg}} = 469.4\ \text{kPa}$$
>
> **Step 3. Thermal efficiency across regenerator effectiveness values**
> Ideal ($\varepsilon_R = 1.00$): $\eta_{\text{th}} = 1 - \dfrac{300}{1000} = 70.00\ \%$
> Imperfect ($\varepsilon_R = 0.80$):
> $$q_{\text{in},0.80} = 461.91 + (1 - 0.80)(502.60) = 562.43\ \text{kJ/kg}$$
> $$\eta_{\text{th},0.80} = \frac{323.34}{562.43} = 57.49\ \%$$
> No regenerator ($\varepsilon_R = 0$):
> $$q_{\text{in},0} = 461.91 + 502.60 = 964.51\ \text{kJ/kg}$$
> $$\eta_{\text{th},0} = \frac{323.34}{964.51} = 33.52\ \%$$
>
> > [!success] Answer
> > $\boxed{P_2 = 500\ \text{kPa},\ P_3 = 1667\ \text{kPa},\ P_4 = 333\ \text{kPa};\quad w_{\text{net}} = 323.3\ \text{kJ/kg},\ \text{MEP} = 469.4\ \text{kPa}}$
> > $\boxed{\eta_{\text{th}} = 70.0\ \%\ (\varepsilon_R = 1),\quad 57.5\ \%\ (\varepsilon_R = 0.80),\quad 33.5\ \%\ (\varepsilon_R = 0)}$

> [!example] Worked Example 5. Ericsson Cycle Working Fluid Comparison: Helium vs. Air
> An Ericsson cycle operates between $T_L = 300\ \text{K}$ and $T_H = 1100\ \text{K}$ with a pressure ratio $r_p = 6$. Compare (a) ideal thermal efficiency, (b) net specific work, and (c) thermal efficiency at $\varepsilon_R = 85\ \%$ when the working fluid is helium ($R = 2.0769\ \text{kJ/(kg}\cdot\text{K)}$, $c_p = 5.1926\ \text{kJ/(kg}\cdot\text{K)}$) versus air ($R = 0.287\ \text{kJ/(kg}\cdot\text{K)}$, $c_p = 1.005\ \text{kJ/(kg}\cdot\text{K)}$).
>
> **Basis:** Ideal gas with constant specific heats.
>
> **Step 1. Ideal thermal efficiency (both fluids)**
> $$\eta_{\text{Ericsson,ideal}} = 1 - \frac{T_L}{T_H} = 1 - \frac{300}{1100} = 0.7273 = 72.73\ \%$$
>
> **Step 2. Net specific work and regenerator heat**
> For helium:
> $$w_{\text{net,He}} = R_{\text{He}}(T_H - T_L)\ln r_p = (2.0769)(1100 - 300)\ln 6 = 2977.0\ \text{kJ/kg}$$
> $$q_{\text{in,He,ideal}} = (2.0769)(1100)\ln 6 = 4093.4\ \text{kJ/kg}$$
> $$q_{\text{reg,He}} = c_{p,\text{He}}(T_H - T_L) = (5.1926)(800) = 4154.1\ \text{kJ/kg}$$
> For air:
> $$w_{\text{net,air}} = (0.287)(800)\ln 6 = 411.4\ \text{kJ/kg}$$
> $$q_{\text{reg,air}} = (1.005)(800) = 804.0\ \text{kJ/kg}$$
>
> **Step 3. Thermal efficiency at $\varepsilon_R = 85\ \%$**
> Helium:
> $$q_{\text{in,He},0.85} = 4093.4 + (0.15)(4154.1) = 4716.5\ \text{kJ/kg} \implies \eta_{\text{He},0.85} = \frac{2977.0}{4716.5} = 63.12\ \%$$
> Air:
> $$q_{\text{in,air},0.85} = (0.287)(1100)\ln 6 + (0.15)(804.0) = 565.7 + 120.6 = 686.3\ \text{kJ/kg} \implies \eta_{\text{air},0.85} = \frac{411.4}{686.3} = 59.95\ \%$$
>
> Helium delivers $7.2$ times the specific work of air and loses less efficiency under imperfect regeneration because its monatomic ratio $c_p/R = 2.5$ is smaller than diatomic air's $c_p/R = 3.5$.
>
> > [!success] Answer
> > $\boxed{\eta_{\text{ideal}} = 72.7\ \%\ (\text{both});\quad w_{\text{net}} = 2977\ \text{kJ/kg (He) vs. } 411\ \text{kJ/kg (air)};\quad \eta_{0.85} = 63.1\ \%\ \text{(He) vs. } 60.0\ \%\ \text{(air)}}$

## 4. Ideal and actual jet propulsion cycles

Cut away the nacelle of an aircraft turbojet engine and you find five inline flow stations: a diverging intake diffuser that slows incoming flight air to build ram pressure, a multi-stage axial compressor, an annular combustion chamber, a compact axial turbine mounted on the same central shaft as the compressor, and a converging propelling exhaust nozzle. Unlike the stationary gas turbines in [[Gas Power Cycles]], a turbojet produces **zero net shaft work**. The turbine extracts only enough enthalpy drop to spin the compressor (plus minor accessories), leaving the remaining high-pressure, high-temperature gas to accelerate out the exhaust nozzle at $800\text{ to }1100\ \text{m/s}$ and push the aircraft forward by Newton's Second Law.

> [!tip] Quick fact
> - **Governing turbojet coupling:** $\dot{W}_T = \dot{W}_C$, which under cold-air-standard assumptions reduces directly to **$T_4 - T_5 = T_3 - T_2$**.
> - **Unit conversion trap:** kinetic energy $V^2/2$ is in $\text{m}^2/\text{s}^2 = \text{J/kg}$. Always divide by **$1000$** when adding to $c_p T$ in $\text{kJ/kg}$, and multiply by **$2000$** inside $V_6 = \sqrt{2000\,c_p(T_5 - T_6)}$ when $c_p$ is in $\text{kJ/(kg}\cdot\text{K)}$.
> - **Two propulsive efficiencies exist:** overall propulsive efficiency $\eta_P = \dot{W}_P/\dot{Q}_{\text{in}}$ (Cengel & Boles) equals the product of jet thermal efficiency $\eta_{\text{th,jet}}$ and Froude aerodynamic efficiency $\eta_{\text{prop}} = 2V_1/(V_6 + V_1)$.

### 4.1 Station-by-station ideal turbojet analysis

In the engine's frame of reference, ambient air enters the diffuser at the aircraft's flight speed $V_1$ (state 1). From [[Introductory Compressible Flow#1. Stagnation properties]], decelerating a steady adiabatic stream to negligible velocity ($V_2 \approx 0$) converts its kinetic energy into stagnation enthalpy and pressure (ram compression).

![[cogo-04-turbojet-cycle.webp|560]]
*Turbojet engine station layout (left) and ideal $T$–$s$ diagram computed for Worked Example 6 (right). The turbine temperature drop $\Delta T_T = T_4 - T_5$ equals the compressor temperature rise $\Delta T_C = T_3 - T_2$; the remaining drop $T_5 - T_6$ accelerates the jet to $V_6$. Based on Cengel & Boles 8e, Sec. 9-11.*

Under cold-air-standard assumptions (constant $c_p = 1.005\ \text{kJ/(kg}\cdot\text{K)}$, $k = 1.4$, $\dot{m}_f \ll \dot{m}_a$, and isentropic diffuser, compressor, turbine, and nozzle), the six states are solved sequentially *(Cengel & Boles 8e, Sec. 9-11)*:

1. **Diffuser ($1 \to 2$, isentropic deceleration to $V_2 \approx 0$):**
   $$T_2 = T_1 + \frac{V_1^2}{2 c_p}, \qquad P_2 = P_1\left(\frac{T_2}{T_1}\right)^{k/(k-1)}$$
   *(with $c_p$ in $\text{J/(kg}\cdot\text{K)}$, i.e., $1005\ \text{J/(kg}\cdot\text{K)}$).*
2. **Compressor ($2 \to 3$, isentropic compression across pressure ratio $r_p = P_3/P_2$):**
   $$P_3 = r_p P_2, \qquad T_3 = T_2 \, r_p^{(k-1)/k}$$
3. **Combustor ($3 \to 4$, constant-pressure heat addition to turbine inlet temperature $T_4$):**
   $$P_4 = P_3, \qquad q_{\text{in}} = c_p(T_4 - T_3)$$
4. **Turbine ($4 \to 5$, isentropic expansion with $w_T = w_C$):**
   $$T_4 - T_5 = T_3 - T_2 \implies T_5 = T_4 - (T_3 - T_2), \qquad P_5 = P_4\left(\frac{T_5}{T_4}\right)^{k/(k-1)}$$
5. **Propelling nozzle ($5 \to 6$, isentropic expansion to ambient pressure $P_6 = P_1$):**
   $$T_6 = T_5\left(\frac{P_1}{P_5}\right)^{(k-1)/k}, \qquad V_6 = \sqrt{2 c_p(T_5 - T_6)}$$
   *(again using $c_p = 1005\ \text{J/(kg}\cdot\text{K)}$ inside the radical so $V_6$ is in $\text{m/s}$).*

### 4.2 Thrust and propulsive efficiency

> [!info] Thrust, propulsive power, and propulsive efficiency
> For an engine with exit pressure matched to ambient ($P_6 = P_1$) and negligible fuel mass flow ($\dot{m}_f \ll \dot{m}_a$):
>
> - **Thrust:** $F = \dot{m}_a(V_6 - V_1)$ (units: $\text{N}$ when $\dot{m}_a$ in $\text{kg/s}$, $V$ in $\text{m/s}$; divide by 1000 for $\text{kN}$). With fuel-to-air ratio $f = \dot{m}_f/\dot{m}_a$ retained: $F = \dot{m}_a[(1 + f)V_6 - V_1]$.
> - **Specific thrust:** $F/\dot{m}_a = V_6 - V_1$ (units: $\text{N}\cdot\text{s/kg}$ or $\text{m/s}$).
> - **Propulsive power:** $\dot{W}_P = F V_1 = \dot{m}_a(V_6 - V_1)V_1$ (units: $\text{W}$; divide by 1000 for $\text{kW}$).
> - **Overall propulsive efficiency (Cengel & Boles definition):** $\eta_P = \dfrac{\dot{W}_P}{\dot{Q}_{\text{in}}}$
> - **Jet thermal efficiency:** $\eta_{\text{th,jet}} = \dfrac{\frac{1}{2}(V_6^2 - V_1^2)}{q_{\text{in}}}$
> - **Froude (aerodynamic) propulsive efficiency:** $\eta_{\text{prop}} = \dfrac{\dot{W}_P}{\frac{1}{2}\dot{m}_a(V_6^2 - V_1^2)} = \dfrac{2 V_1}{V_6 + V_1} = \dfrac{2}{1 + V_6/V_1}$
> - **Thrust-specific fuel consumption:** $\text{TSFC} = \dfrac{\dot{m}_f}{F}$ (units: $\text{kg/(N}\cdot\text{s)}$ or $\text{mg/(N}\cdot\text{s)}$).
>
> Notice the exact algebraic identity linking all three efficiencies: $\eta_P = \eta_{\text{th,jet}} \cdot \eta_{\text{prop}}$.
>
> *(Cengel & Boles 8e, Sec. 9-11)*

Look closely at the Froude formula $\eta_{\text{prop}} = 2/(1 + V_6/V_1)$. To get thrust $F = \dot{m}_a(V_6 - V_1)$, you can either accelerate a **small** mass flow to a very high exit speed ($V_6 \gg V_1$, poor $\eta_{\text{prop}}$ because kinetic energy wasted in the wake scales as $(V_6 - V_1)^2$) or accelerate a **large** mass flow by a small speed increment ($V_6$ just above $V_1$, high $\eta_{\text{prop}}$). That single physical insight explains the entire family of modern aircraft engines.

### 4.3 Actual component efficiencies and engine architectures

In a real turbojet, friction and shock losses reduce performance across every aerodynamic component:

- **Diffuser efficiency** $\eta_D = \dfrac{h_{2s} - h_1}{h_{2a} - h_1} \approx \dfrac{T_{2s} - T_1}{T_{2a} - T_1}$: because the diffuser is adiabatic, the actual stagnation temperature $T_{2a} = T_1 + V_1^2/(2c_p)$ is unchanged, but total pressure recovery drops to $P_{2a} = P_1\left[1 + \eta_D\dfrac{T_{2a} - T_1}{T_1}\right]^{k/(k-1)}$.
- **Compressor efficiency** $\eta_C = \dfrac{T_{3s} - T_2}{T_{3a} - T_2}$: raises $T_{3a}$ and requires more compressor work $w_{C,a}$.
- **Turbine efficiency** $\eta_T = \dfrac{T_4 - T_{5a}}{T_4 - T_{5s}}$: because $w_{T,a} = w_{C,a}$, you find $T_{5a} = T_4 - (T_{3a} - T_{2a})$ first, then back-calculate $T_{5s} = T_4 - (T_4 - T_{5a})/\eta_T$ to obtain the lower turbine exit pressure $P_{5a}$.
- **Nozzle efficiency** $\eta_N = \dfrac{V_{6a}^2/2}{V_{6s}^2/2} = \dfrac{T_{5a} - T_{6a}}{T_{5a} - T_{6s}}$: directly reduces the exit kinetic energy and jet velocity $V_{6a} = \sqrt{2\eta_N c_p(T_{5a} - T_{6s})}$.

Four major modifications tailor the Brayton jet cycle to specific flight Mach regimes *(Cengel & Boles 8e, Sec. 9-11)*:

- **Afterburner (reheat):** injects fuel into the oxygen-rich turbine exhaust (state 5) ahead of the nozzle to reheat the gas to $1700\text{ to }2000\ \text{K}$ (no rotating blades lie downstream). Thrust jumps 35 to 50 % for takeoff or supersonic dash, but fuel burn spikes sharply because heat is added at low pressure ($P_5 \ll P_3$).
- **Turbofan:** places a large ducted fan ahead of the core compressor. Most of the intake air bypasses the core ($\text{bypass ratio BPR} = \dot{m}_{\text{cold}}/\dot{m}_{\text{hot}}$, up to 8 to 12 on modern airliners), so it accelerates a large mass flow by a small $\Delta V$. That lowers wake kinetic-energy loss, cuts fuel consumption, and reduces jet noise; turbofans therefore dominate commercial flight at $M_1 \approx 0.75\text{ to }0.90$.
- **Turboprop:** extracts nearly all turbine energy to spin an external propeller through a reduction gearbox, which gives the highest $\eta_{\text{prop}}$ below $M_1 \approx 0.6$ ($< 700\ \text{km/h}$) before propeller tip compressibility drag rises.
- **Ramjet and Scramjet:** eliminates the compressor and turbine entirely, and relies on supersonic ram compression in the inlet diffuser. Because ram pressure is zero at rest, a ramjet produces **zero static thrust** and must be boosted above $M_1 \approx 1.5\text{ to }2.0$ before lighting.

![[cogo-05-jet-propulsion-variants.webp|520]]
*Representative Froude propulsive efficiency $\eta_{\text{prop}}$ versus flight Mach number $M_1$ across air-breathing propulsion architectures: turboprops dominate low subsonic flight, high-bypass turbofans dominate transonic commercial cruise, turbojets bridge supersonic flight, and ramjets take over above $M_1 \approx 2$. Based on Cengel & Boles 8e, Sec. 9-11.*

> [!example] Worked Example 6. Ideal Turbojet Cycle at Subsonic Cruise (Cengel & Boles 8e, Sec. 9-11 format)
> A turbojet aircraft cruises at $V_1 = 260\ \text{m/s}$ at an altitude where ambient air is at $P_1 = 32\ \text{kPa}$ and $T_1 = 233\ \text{K}$ ($-40\ ^\circ\text{C}$). The compressor pressure ratio is $r_p = 10$, the turbine inlet temperature is $T_4 = 1380\ \text{K}$, and the air mass flow rate is $\dot{m}_a = 50\ \text{kg/s}$. Assuming an ideal cold-air-standard cycle ($c_p = 1.005\ \text{kJ/(kg}\cdot\text{K)}$, $k = 1.4$), determine (a) the temperature and pressure at every station, (b) the nozzle exit velocity $V_6$, (c) the thrust $F$ and propulsive power $\dot{W}_P$, and (d) the thermal, Froude, and overall propulsive efficiencies.
>
> **Basis:** Ideal turbojet, $V_2 \approx 0$, $P_6 = P_1$, $\dot{m}_f \ll \dot{m}_a$, constant specific heats.
>
> **Step 1. Diffuser ($1 \to 2$)**
> $$T_2 = T_1 + \frac{V_1^2}{2 c_p} = 233 + \frac{(260\ \text{m/s})^2}{2(1005\ \text{J/(kg}\cdot\text{K)})} = 233 + 33.63 = 266.63\ \text{K}$$
> $$P_2 = P_1\left(\frac{T_2}{T_1}\right)^{k/(k-1)} = (32\ \text{kPa})\left(\frac{266.63}{233}\right)^{3.5} = 51.30\ \text{kPa}$$
>
> **Step 2. Compressor ($2 \to 3$)**
> $$P_3 = r_p P_2 = (10)(51.30\ \text{kPa}) = 512.98\ \text{kPa}$$
> $$T_3 = T_2\, r_p^{(k-1)/k} = (266.63\ \text{K})(10)^{0.28571} = 514.79\ \text{K}$$
>
> **Step 3. Combustor ($3 \to 4$) and Turbine ($4 \to 5$)**
> $$q_{\text{in}} = c_p(T_4 - T_3) = (1.005\ \text{kJ/(kg}\cdot\text{K)})(1380 - 514.79)\ \text{K} = 869.54\ \text{kJ/kg}$$
> Using $w_T = w_C \implies T_4 - T_5 = T_3 - T_2$:
> $$T_5 = T_4 - (T_3 - T_2) = 1380 - (514.79 - 266.63) = 1131.85\ \text{K}$$
> $$P_5 = P_4\left(\frac{T_5}{T_4}\right)^{3.5} = (512.98\ \text{kPa})\left(\frac{1131.85}{1380}\right)^{3.5} = 256.32\ \text{kPa}$$
>
> **Step 4. Nozzle ($5 \to 6$)**
> $$T_6 = T_5\left(\frac{P_1}{P_5}\right)^{0.28571} = (1131.85\ \text{K})\left(\frac{32}{256.32}\right)^{0.28571} = 624.61\ \text{K}$$
> $$V_6 = \sqrt{2 c_p(T_5 - T_6)} = \sqrt{2(1005\ \text{J/(kg}\cdot\text{K)})(1131.85 - 624.61)\ \text{K}} = 1009.73\ \text{m/s}$$
>
> **Step 5. Thrust, propulsive power, and efficiencies**
> $$F = \dot{m}_a(V_6 - V_1) = (50\ \text{kg/s})(1009.73 - 260)\ \text{m/s} = 37\,487\ \text{N} = 37.49\ \text{kN}$$
> $$\dot{W}_P = F V_1 = (37.487\ \text{kN})(260\ \text{m/s}) = 9746.5\ \text{kW} = 9.75\ \text{MW}$$
> $$\dot{Q}_{\text{in}} = \dot{m}_a q_{\text{in}} = (50\ \text{kg/s})(869.54\ \text{kJ/kg}) = 43\,477\ \text{kW} = 43.48\ \text{MW}$$
> $$\eta_P = \frac{\dot{W}_P}{\dot{Q}_{\text{in}}} = \frac{9746.5}{43\,477} = 0.2242 = 22.42\ \%$$
> $$\eta_{\text{prop}} = \frac{2 V_1}{V_6 + V_1} = \frac{2(260)}{1009.73 + 260} = 40.95\ \%$$
> $$\eta_{\text{th,jet}} = \frac{\frac{1}{2}(1009.73^2 - 260^2)}{(869.54)(1000)} = 54.74\ \%$$
> Cross-check: $\eta_{\text{th,jet}} \cdot \eta_{\text{prop}} = (0.5474)(0.4095) = 22.42\ \% = \eta_P$.
>
> > [!success] Answer
> > $\boxed{V_6 = 1009.7\ \text{m/s},\quad F = 37.49\ \text{kN},\quad \dot{W}_P = 9.75\ \text{MW},\quad \eta_{\text{th,jet}} = 54.7\ \%,\quad \eta_{\text{prop}} = 41.0\ \%,\quad \eta_P = 22.4\ \%}$

> [!example] Worked Example 7. Actual Turbojet with Component Efficiencies and Afterburner
> Repeat Worked Example 6 ($V_1 = 260\ \text{m/s}$, $P_1 = 32\ \text{kPa}$, $T_1 = 233\ \text{K}$, $r_p = 10$, $T_4 = 1380\ \text{K}$, $\dot{m}_a = 50\ \text{kg/s}$) with component efficiencies $\eta_D = 90\ \%$, $\eta_C = 85\ \%$, $\eta_T = 88\ \%$, and $\eta_N = 92\ \%$, using aviation kerosene with $\text{LHV} = 43\,000\ \text{kJ/kg}$. Determine (a) dry thrust, TSFC, and overall propulsive efficiency $\eta_P$, and (b) the new thrust, TSFC, and $\eta_P$ when an afterburner reheats the turbine exhaust at constant pressure $P_{5a}$ to $T_{5\text{ab}} = 1700\ \text{K}$.
>
> **Basis:** Cold-air-standard ($c_p = 1.005\ \text{kJ/(kg}\cdot\text{K)}$, $k = 1.4$), negligible combustor/afterburner pressure drop, $\dot{m}_f \ll \dot{m}_a$.
>
> **Step 1. Actual diffuser ($1 \to 2a$) and compressor ($2a \to 3a$)**
> $$T_{2a} = 233 + \frac{260^2}{2(1005)} = 266.63\ \text{K}$$
> $$T_{2s,\text{eff}} = T_1 + \eta_D(T_{2a} - T_1) = 233 + (0.90)(33.63) = 263.27\ \text{K}$$
> $$P_{2a} = (32\ \text{kPa})\left(\frac{263.27}{233}\right)^{3.5} = 49.07\ \text{kPa}$$
> $$P_{3a} = 10(49.07) = 490.68\ \text{kPa}, \qquad T_{3s} = (266.63)(10)^{0.28571} = 514.79\ \text{K}$$
> $$T_{3a} = T_{2a} + \frac{T_{3s} - T_{2a}}{\eta_C} = 266.63 + \frac{514.79 - 266.63}{0.85} = 558.58\ \text{K}$$
> $$q_{\text{in,dry}} = (1.005)(1380 - 558.58) = 825.5\ \text{kJ/kg}$$
>
> **Step 2. Actual turbine ($4 \to 5a$)**
> Using $w_{T,a} = w_{C,a}$:
> $$T_{5a} = T_4 - (T_{3a} - T_{2a}) = 1380 - (558.58 - 266.63) = 1088.05\ \text{K}$$
> $$T_{5s} = T_4 - \frac{T_4 - T_{5a}}{\eta_T} = 1380 - \frac{1380 - 1088.05}{0.88} = 1048.24\ \text{K}$$
> $$P_{5a} = P_{3a}\left(\frac{T_{5s}}{T_4}\right)^{3.5} = (490.68\ \text{kPa})\left(\frac{1048.24}{1380}\right)^{3.5} = 187.43\ \text{kPa}$$
>
> **Step 3. Dry nozzle ($5a \to 6a$)**
> $$T_{6s,\text{dry}} = (1088.05)\left(\frac{32}{187.43}\right)^{0.28571} = 656.61\ \text{K}$$
> $$T_{6a,\text{dry}} = 1088.05 - (0.92)(1088.05 - 656.61) = 691.13\ \text{K}$$
> $$V_{6,\text{dry}} = \sqrt{2(1005)(1088.05 - 691.13)} = 893.21\ \text{m/s}$$
> $$F_{\text{dry}} = (50)(893.21 - 260) = 31\,660\ \text{N} = 31.66\ \text{kN}$$
> $$\dot{m}_{f,\text{dry}} = \frac{\dot{m}_a q_{\text{in,dry}}}{\text{LHV}} = \frac{(50)(825.5)}{43\,000} = 0.9599\ \text{kg/s}$$
> $$\text{TSFC}_{\text{dry}} = \frac{0.9599\ \text{kg/s}}{31\,660\ \text{N}} = 30.32\ \text{mg/(N}\cdot\text{s)}, \qquad \eta_{P,\text{dry}} = \frac{(31.66)(260)}{(50)(825.5)} = 19.94\ \%$$
>
> **Step 4. Afterburner lit ($T_{5\text{ab}} = 1700\ \text{K}$ at $P_{5a} = 187.43\ \text{kPa}$)**
> $$q_{\text{in,wet}} = q_{\text{in,dry}} + c_p(T_{5\text{ab}} - T_{5a}) = 825.5 + (1.005)(1700 - 1088.05) = 1440.5\ \text{kJ/kg}$$
> $$T_{6s,\text{wet}} = (1700)\left(\frac{32}{187.43}\right)^{0.28571} = 1025.91\ \text{K}$$
> $$T_{6a,\text{wet}} = 1700 - (0.92)(1700 - 1025.91) = 1079.83\ \text{K}$$
> $$V_{6,\text{wet}} = \sqrt{2(1005)(1700 - 1079.83)} = 1116.48\ \text{m/s}$$
> $$F_{\text{wet}} = (50)(1116.48 - 260) = 42\,824\ \text{N} = 42.82\ \text{kN} \quad (+35.3\ \%)$$
> $$\text{TSFC}_{\text{wet}} = \frac{(50)(1440.5)/43\,000}{42\,824} = 39.11\ \text{mg/(N}\cdot\text{s)} \quad (+29.0\ \%)$$
> $$\eta_{P,\text{wet}} = \frac{(42.824)(260)}{(50)(1440.5)} = 15.46\ \%$$
>
> > [!success] Answer
> > $\boxed{\text{Dry: } F = 31.66\ \text{kN},\ \text{TSFC} = 30.3\ \text{mg/(N}\cdot\text{s)},\ \eta_P = 19.9\ \%}$
> > $\boxed{\text{Afterburner: } F = 42.82\ \text{kN}\ (+35.3\ \%),\ \text{TSFC} = 39.1\ \text{mg/(N}\cdot\text{s)}\ (+29.0\ \%),\ \eta_P = 15.5\ \%}$

## 5. Cross-cycle comparison

| Cycle | Working Fluid(s) | Key Feature / Modification | Primary Output | Governing Metric | Typical Application |
|---|---|---|---|---|---|
| **Cogeneration (CHP)** | Water/steam (or GT + HRSG) | Back-pressure or extraction-condensing turbine + process heater | Electricity + process steam | $\varepsilon_u = (\dot{W}_{\text{net}} + \dot{Q}_p)/\dot{Q}_{\text{in}}$ | Sugar mills, refineries, paper plants, district heating |
| **Binary Vapor** | Mercury + steam; or brine + ORC fluid | Two Rankine cycles linked by condenser-boiler | Electricity only | $\eta_{\text{bin}} = w_{\text{net}}/q_{\text{in}}$ | Historical high-$T$ stations; modern low-$T$ geothermal/waste-heat ORC |
| **Stirling** | Closed gas (He, $\text{H}_2$, air) | External heat, two isotherms + two isochores with regenerator | Shaft work (or cryocooling reversed) | $\eta_{\text{ideal}} = 1 - T_L/T_H$ | Solar dish concentrators, submarines, cryocoolers, space RTGs |
| **Ericsson** | Gas (steady-flow or closed) | External heat, two isotherms + two isobars with regenerator | Shaft work | $\eta_{\text{ideal}} = 1 - T_L/T_H$ | Theoretical limit of multi-stage intercooled-reheated regenerative GT |
| **Turbojet / Turbofan** | Open air-standard gas | Diffuser + Brayton core ($w_T = w_C$) + propelling nozzle | Thrust ($F$) and propulsive power ($\dot{W}_P$) | $\eta_P = \eta_{\text{th,jet}}\,\eta_{\text{prop}}$ and $\text{TSFC}$ | Supersonic/high-speed aircraft (turbojet); subsonic airliners (turbofan) |

## 6. Self-checks

> [!question]- 1. Why does an extraction-condensing cogeneration plant include a pressure-reducing expansion valve when throttling is thermodynamically irreversible?
> > [!success]- Answer
> > The expansion valve provides operational flexibility when process-heat demand exceeds what the turbine exhaust can supply (for instance, during low electrical demand or turbine maintenance). It protects the factory's thermal load at the cost of destroying exergy during throttling.

> [!question]- 2. In a back-pressure cogeneration plant with adiabatic piping, turbine isentropic efficiency drops from 100 % to 80 %. What happens to (a) electrical power, (b) process heat, and (c) utilization factor $\varepsilon_u$?
> > [!success]- Answer
> > Electrical power drops by 20 %, but the lost shaft work remains in the steam as higher exhaust enthalpy, so process heat rises by the exact same amount. Because no condenser rejects heat, adiabatic $\varepsilon_u$ stays at 100 %, while thermal efficiency $\eta_{\text{th}}$ falls by 20 %.

> [!question]- 3. Why can the simple series efficiency formula $\eta_{\text{bin}} = \eta_1 + \eta_2 - \eta_1\eta_2$ NOT be used directly for a mercury-steam plant that has a furnace-fired steam economizer and superheater?
> > [!success]- Answer
> > That identity assumes 100 % of the fuel heat enters the topping cycle and all heat entering the bottoming cycle comes from the topping condenser. When furnace flue gas heats the water economizer and superheater directly, that heat bypasses the mercury turbine, so overall efficiency must be computed from $w_{\text{net}}/(q_{\text{Hg}} + q_{\text{econ}} + q_{\text{SH}})$.

> [!question]- 4. Both the Stirling cycle and the Carnot cycle achieve $\eta = 1 - T_L/T_H$. How do their heat-transfer processes differ, and what happens to Stirling efficiency if the regenerator is removed?
> > [!success]- Answer
> > Carnot uses two adiabatic (isentropic) processes to move between $T_L$ and $T_H$, whereas Stirling uses two constant-volume processes with internal heat storage in a regenerator. Removing the regenerator ($\varepsilon_R = 0$) forces the external heater to supply $c_v(T_H - T_L)$ every cycle, which drops efficiency from 70.0 % to 33.5 % in Worked Example 4.

> [!question]- 5. How is the Ericsson cycle related to the multi-stage Brayton cycle studied in [[Gas Power Cycles]]?
> > [!success]- Answer
> > Adding an infinite number of intercooled compression stages approximates isothermal compression at $T_L$, and adding an infinite number of reheated turbine stages approximates isothermal expansion at $T_H$. Combined with an ideal constant-pressure counter-flow regenerator, the limiting cycle is the Ericsson cycle.

> [!question]- 6. In an actual turbojet cycle, why do you compute the actual turbine exit temperature $T_{5a}$ BEFORE finding the isentropic exit temperature $T_{5s}$ and exit pressure $P_{5a}$?
> > [!success]- Answer
> > Because the shaft balance $w_{T,a} = w_{C,a}$ directly fixes the actual turbine enthalpy drop $T_4 - T_{5a} = T_{3a} - T_{2a}$. You do not know $P_{5a}$ in advance; you must back-calculate $T_{5s} = T_4 - (T_4 - T_{5a})/\eta_T$ and then apply the isentropic relation $P_{5a} = P_4(T_{5s}/T_4)^{k/(k-1)}$.

> [!question]- 7. Why does a high-bypass turbofan burn far less fuel per unit thrust than a pure turbojet at Mach 0.8 cruise?
> > [!success]- Answer
> > Thrust is $F = \dot{m}(V_e - V_1)$ while Froude propulsive efficiency is $\eta_{\text{prop}} = 2/(1 + V_e/V_1)$. By accelerating a large bypass mass flow to a modest exit velocity $V_e$ rather than a small core flow to $1000\ \text{m/s}$, the turbofan achieves the same thrust with much less wasted kinetic energy in the exhaust wake.

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Extraction-Condensing Cogeneration Plant
- **Spot it:** Boiler steam splits into a process heater (via extraction or expansion valve) and a condenser; asks for $\dot{W}_{\text{net}}$, $\dot{Q}_p$, $\dot{Q}_{\text{in}}$, or $\varepsilon_u$.
- **3-Minute Steps:**
  1. Write the mass splits ($\dot{m}_{\text{ev}}, \dot{m}_{\text{ext}}, \dot{m}_{\text{cond}}$) and confirm $\dot{m}_{\text{proc}} = \dot{m}_{\text{ev}} + \dot{m}_{\text{ext}}$.
  2. Fix $h_1, s_1$ at boiler exit; set $h_3 = h_1$ (throttling), $h_5$ at $P_p$ ($s_5 = s_1$ or via $\eta_T$), and $h_6$ at $P_{\text{cond}}$.
  3. Compute $\dot{W}_T = (\dot{m}_{\text{ext}} + \dot{m}_{\text{cond}})(h_1 - h_5) + \dot{m}_{\text{cond}}(h_5 - h_6)$ and $\dot{Q}_p = \dot{m}_{\text{ev}} h_3 + \dot{m}_{\text{ext}} h_5 - \dot{m}_{\text{proc}} h_{f,p}$.
  4. Mix condensate streams ($h_{10} = [\dot{m}_{\text{proc}} h_7 + \dot{m}_{\text{cond}} h_9]/\dot{m}_1$), add pump work, find $\dot{Q}_{\text{in}}$, and compute $\varepsilon_u = (\dot{W}_{\text{net}} + \dot{Q}_p)/\dot{Q}_{\text{in}}$.
- **Traps & conventions:** Never drop the expansion-valve stream from $\dot{Q}_p$; never use $h_5 = h_g$ without checking $s_5$ vs. $s_g$; remember $\varepsilon_u$ can reach 80 to 100 % even when $\eta_{\text{th}}$ is 20 to 30 %.
- **Sanity check:** $\dot{Q}_{\text{in}} + \dot{W}_P$ must equal $\dot{W}_T + \dot{Q}_p + \dot{Q}_{\text{cond}}$, and $\varepsilon_u = 1 - \dot{Q}_{\text{cond}}/\dot{Q}_{\text{in}}$ for adiabatic plants.

### Pattern 2: Binary Vapor (Mercury-Steam) Mass Ratio and Efficiency
- **Spot it:** Two Rankine cycles with different fluids (mercury + steam, or steam + refrigerant); asks for mass ratio $m$ or combined efficiency.
- **3-Minute Steps:**
  1. Solve the topping cycle states ($a, b, c, d$) per kg of topping fluid.
  2. Solve the bottoming cycle states ($1, 2, 3, 4$) per kg of bottoming fluid.
  3. Link them at the condenser-boiler: $m = h_{fg,\text{bot}}/(h_b - h_c)$ if furnace-fired economizer/superheater are present, or $m = (h_1 - h_4)/(h_b - h_c)$ if the topping condenser provides all bottoming heat.
  4. Scale topping work and heat by $m$, sum $w_{\text{net}}$ and $q_{\text{in}}$ per kg of bottoming fluid, and divide $\eta_{\text{bin}} = w_{\text{net}}/q_{\text{in}}$.
- **Traps & conventions:** Check whether mercury supplies *only* $h_{fg}$ of water or the full $(h_1 - h_4)$; never apply $\eta_1 + \eta_2 - \eta_1\eta_2$ when separate furnace economizer/superheater heat exists.
- **Sanity check:** For mercury-steam, $m$ typically falls between $6$ and $11\ \text{kg Hg/kg steam}$, and $\eta_{\text{bin}}$ must exceed the standalone bottoming cycle efficiency.

### Pattern 3: Stirling and Ericsson Cycles (Ideal and Imperfect Regeneration)
- **Spot it:** Mentions Stirling (constant-volume regen) or Ericsson (constant-pressure regen), $T_H$, $T_L$, $r_v$ or $r_p$, and possibly regenerator effectiveness $\varepsilon_R$.
- **3-Minute Steps:**
  1. Convert $T_H$ and $T_L$ to absolute Kelvin ($\text{K}$).
  2. If ideal regeneration ($\varepsilon_R = 1$), immediately write $\eta_{\text{th}} = 1 - T_L/T_H$ and $w_{\text{net}} = R(T_H - T_L)\ln r$ (using $r_v$ for Stirling, $r_p$ for Ericsson).
  3. If $\varepsilon_R < 1$, compute $q_{\text{regen}} = c_v(T_H - T_L)$ (Stirling) or $c_p(T_H - T_L)$ (Ericsson), add $(1 - \varepsilon_R)q_{\text{regen}}$ to $R T_H \ln r$, and divide $w_{\text{net}}/q_{\text{in},\varepsilon}$.
- **Traps & conventions:** Do not confuse $c_v$ (Stirling) with $c_p$ (Ericsson); do not use degrees Celsius in $1 - T_L/T_H$; check whether the working gas is air ($R = 0.287$) or helium ($R = 2.077$).
- **Sanity check:** $\eta_{\text{th}}$ for $\varepsilon_R < 1$ must be strictly less than $1 - T_L/T_H$ and greater than the $\varepsilon_R = 0$ value.

### Pattern 4: Ideal and Actual Turbojet Thrust and Propulsive Efficiency
- **Spot it:** Aircraft speed $V_1$, altitude $P_1, T_1$, compressor pressure ratio $r_p$, turbine inlet temperature $T_4$; asks for $V_6$, thrust $F$, $\dot{W}_P$, or $\eta_P$.
- **3-Minute Steps:**
  1. Diffuser: $T_2 = T_1 + V_1^2/2010$ (for air, $2c_p = 2010\ \text{J/(kg}\cdot\text{K)}$); find $P_2$ (using $T_{2s,\text{eff}}$ if $\eta_D < 1$).
  2. Compressor: $P_3 = r_p P_2$, $T_{3s} = T_2 r_p^{0.2857}$, and $T_{3a} = T_2 + (T_{3s} - T_2)/\eta_C$.
  3. Turbine coupling: $T_{5a} = T_4 - (T_{3a} - T_2)$; back-calculate $T_{5s}$ if $\eta_T < 1$, then $P_5 = P_3(T_{5s}/T_4)^{3.5}$.
  4. Nozzle: $T_{6s} = T_{5a}(P_1/P_5)^{0.2857}$, $V_6 = \sqrt{2010\,\eta_N(T_{5a} - T_{6s})}$.
  5. Outputs: $F = \dot{m}_a(V_6 - V_1)$, $\dot{W}_P = F V_1$, $\eta_P = \dot{W}_P / [\dot{m}_a c_p(T_4 - T_{3a})]$.
- **Traps & conventions:** Forgetting the factor of 1000 between $\text{kJ/kg}$ and $\text{m}^2/\text{s}^2$; setting $P_5 = P_1$ (nozzle would have zero pressure drop!); mixing up $\eta_P = \dot{W}_P/\dot{Q}_{\text{in}}$ with Froude $\eta_{\text{prop}} = 2V_1/(V_6 + V_1)$.
- **Sanity check:** $V_6$ for a subsonic cruise turbojet should be roughly $700\text{ to }1100\ \text{m/s}$, $P_5$ must sit well above $P_1$, and $\eta_P$ typically lies between $15\ \%$ and $30\ \%$.

## Appendix A. Formula sheet

### A.1 Cogeneration cycles

| Quantity | Formula | Units |
|---|---|---|
| Utilization factor | $\varepsilon_u = \dfrac{\dot{W}_{\text{net}} + \dot{Q}_p}{\dot{Q}_{\text{in}}} = 1 - \dfrac{\dot{Q}_{\text{out}}}{\dot{Q}_{\text{in}}}\ (\text{adiab.})$ | dimensionless (%) |
| Power-to-heat / Heat-to-power ratio | $\text{PHR} = \dfrac{\dot{W}_{\text{net}}}{\dot{Q}_p}, \quad \text{HPR} = \dfrac{\dot{Q}_p}{\dot{W}_{\text{net}}}$ | dimensionless |
| Extraction turbine power | $\dot{W}_T = \dot{m}_4(h_4 - h_5) + \dot{m}_6(h_5 - h_6)$ | kW |
| Process heat (with bypass valve) | $\dot{Q}_p = \dot{m}_3 h_3 + \dot{m}_5 h_5 - \dot{m}_7 h_7 \quad (h_3 = h_1)$ | kW |
| Adiabatic mixing chamber | $h_{10} = \dfrac{\dot{m}_7 h_7 + \dot{m}_9 h_9}{\dot{m}_7 + \dot{m}_9}$ | kJ/kg |

### A.2 Binary vapor cycles

| Quantity | Formula | Units |
|---|---|---|
| Mass ratio (Case A: latent heat only) | $m = \dfrac{\dot{m}_{\text{top}}}{\dot{m}_{\text{bot}}} = \dfrac{h_{fg,\text{bot}}}{h_b - h_c}$ | $\text{kg}_{\text{top}}/\text{kg}_{\text{bot}}$ |
| Mass ratio (Case B: full bottom heat) | $m = \dfrac{h_1 - h_4}{h_b - h_c}$ | $\text{kg}_{\text{top}}/\text{kg}_{\text{bot}}$ |
| Total heat input (Case A, per kg bot.) | $q_{\text{in}} = m(h_a - h_d) + (h_{f,\text{bot}} - h_4) + (h_1 - h_{g,\text{bot}})$ | kJ/kg |
| Net work (per kg bottoming fluid) | $w_{\text{net}} = m(h_a - h_b) + (h_1 - h_2) - m w_{P,\text{top}} - w_{P,\text{bot}}$ | kJ/kg |
| Binary efficiency (general / Case B) | $\eta_{\text{bin}} = \dfrac{w_{\text{net}}}{q_{\text{in}}}; \quad \eta_{\text{bin,Case B}} = \eta_1 + \eta_2 - \eta_1\eta_2$ | dimensionless (%) |

### A.3 Stirling and Ericsson cycles

| Quantity | Stirling (Isochoric Regen) | Ericsson (Isobaric Regen) | Units |
|---|---|---|---|
| Cycle ratio | $r_v = v_1/v_2$ | $r_p = P_H/P_L$ | dimensionless |
| Net specific work | $w_{\text{net}} = R(T_H - T_L)\ln r_v$ | $w_{\text{net}} = R(T_H - T_L)\ln r_p$ | kJ/kg |
| Ideal regenerator heat | $q_{\text{regen}} = c_v(T_H - T_L)$ | $q_{\text{regen}} = c_p(T_H - T_L)$ | kJ/kg |
| Ideal efficiency ($\varepsilon_R = 1$) | $\eta = 1 - T_L/T_H$ | $\eta = 1 - T_L/T_H$ | dimensionless (%) |
| Imperfect efficiency ($\varepsilon_R < 1$) | $\dfrac{R(T_H - T_L)\ln r_v}{R T_H \ln r_v + (1-\varepsilon_R)c_v(T_H - T_L)}$ | $\dfrac{R(T_H - T_L)\ln r_p}{R T_H \ln r_p + (1-\varepsilon_R)c_p(T_H - T_L)}$ | dimensionless (%) |
| Mean effective pressure (Stirling) | $\text{MEP} = \dfrac{w_{\text{net}}}{v_1 - v_2}$ | — | kPa |

### A.4 Jet propulsion cycles (cold-air-standard)

| Quantity | Formula | Units |
|---|---|---|
| Diffuser exit ($V_2 \approx 0$) | $T_{2a} = T_1 + \dfrac{V_1^2}{2 c_p}, \quad P_{2a} = P_1\left(1 + \eta_D\dfrac{T_{2a} - T_1}{T_1}\right)^{k/(k-1)}$ | K, kPa ($c_p$ in J/kg·K) |
| Compressor exit | $P_3 = r_p P_2, \quad T_{3s} = T_2 r_p^{(k-1)/k}, \quad T_{3a} = T_2 + \dfrac{T_{3s} - T_2}{\eta_C}$ | kPa, K |
| Turbine coupling ($w_T = w_C$) | $T_{5a} = T_4 - (T_{3a} - T_2), \quad T_{5s} = T_4 - \dfrac{T_4 - T_{5a}}{\eta_T}, \quad P_5 = P_4\left(\dfrac{T_{5s}}{T_4}\right)^{k/(k-1)}$ | K, kPa |
| Nozzle exit velocity | $T_{6s} = T_{5a}\left(\dfrac{P_1}{P_5}\right)^{(k-1)/k}, \quad V_6 = \sqrt{2\,\eta_N\,c_p(T_{5a} - T_{6s})}$ | K, m/s ($c_p$ in J/kg·K) |
| Thrust ($\dot{m}_f \ll \dot{m}_a$) | $F = \dot{m}_a(V_6 - V_1)$ | N |
| Propulsive power | $\dot{W}_P = F V_1 = \dot{m}_a(V_6 - V_1)V_1$ | W |
| Overall propulsive efficiency | $\eta_P = \dfrac{\dot{W}_P}{\dot{Q}_{\text{in}}} = \eta_{\text{th,jet}} \cdot \eta_{\text{prop}}$ | dimensionless (%) |
| Froude & jet thermal efficiency | $\eta_{\text{prop}} = \dfrac{2 V_1}{V_6 + V_1}, \quad \eta_{\text{th,jet}} = \dfrac{\frac{1}{2}(V_6^2 - V_1^2)}{q_{\text{in}}}$ | dimensionless (%) |
| Thrust-specific fuel consumption | $\text{TSFC} = \dfrac{\dot{m}_f}{F}$ | $\text{kg/(N}\cdot\text{s)}$ |

## Appendix B. Board traps

1. **Treating utilization factor as thermal efficiency.** $\varepsilon_u$ sums shaft work and process heat with equal weight; an adiabatic back-pressure plant gives $\varepsilon_u = 100\ \%$ even when $\eta_{\text{th}}$ is only $17\text{ to }20\ \%$.
2. **Omitting the expansion-valve steam from $\dot{Q}_p$.** When boiler steam bypasses the turbine through a throttling valve, its enthalpy stays $h_3 = h_1$ and its mass flow $\dot{m}_3$ must be included in both the process-heater energy balance and the condensate return flow $\dot{m}_7$.
3. **Applying $\eta_{\text{bin}} = \eta_1 + \eta_2 - \eta_1\eta_2$ to furnace-assisted binary plants.** That formula holds only when 100 % of the bottoming cycle's heat comes from the topping condenser. If the furnace supplies steam economizer and superheater heat directly, compute $\eta_{\text{bin}} = w_{\text{net}}/q_{\text{in}}$ explicitly.
4. **Inverting the binary mass ratio.** Mercury has a much smaller $h_{fg}$ ($\sim 295\ \text{kJ/kg}$) than water ($\sim 1713\ \text{kJ/kg}$), so $m = \dot{m}_{\text{Hg}}/\dot{m}_{\text{steam}}$ is always greater than 1 (typically 6 to 11), never a small fraction.
5. **Swapping $c_v$ and $c_p$ in imperfect Stirling vs. Ericsson regeneration.** Stirling regenerates at constant volume ($q_{\text{regen}} = c_v \Delta T$); Ericsson regenerates at constant pressure ($q_{\text{regen}} = c_p \Delta T$).
6. **Using degrees Celsius in Carnot/Stirling/Ericsson efficiency.** Always convert $T_H$ and $T_L$ to Kelvin ($+273.15$) before evaluating $1 - T_L/T_H$ or $P_3/P_2 = T_H/T_L$.
7. **Forgetting the factor of 1000 in turbojet kinetic energy terms.** $c_p = 1.005\ \text{kJ/(kg}\cdot\text{K)} = 1005\ \text{J/(kg}\cdot\text{K)}$. Writing $V_1^2/(2 \times 1.005)$ instead of $V_1^2/(2 \times 1005)$ inflates $\Delta T_{\text{diffuser}}$ by a factor of 1000.
8. **Assuming the turbojet turbine expands to ambient pressure $P_1$.** In a stationary Brayton turbine, $P_4 = P_1$; in a turbojet, the turbine expands only to the intermediate pressure $P_5 > P_1$ required to satisfy $w_T = w_C$, so the remaining pressure head drives the nozzle.
9. **Using $T_{5a}$ directly in the isentropic pressure ratio for an actual turbojet.** Always back-calculate $T_{5s} = T_4 - (T_4 - T_{5a})/\eta_T$ before finding $P_{5a} = P_4(T_{5s}/T_4)^{k/(k-1)}$.
10. **Confusing Cengel's overall propulsive efficiency $\eta_P$ with Froude efficiency $\eta_{\text{prop}}$.** $\eta_P = \dot{W}_P/\dot{Q}_{\text{in}}$ is typically 15 to 30 %, whereas $\eta_{\text{prop}} = 2V_1/(V_6 + V_1)$ is typically 40 to 80 %. Read the problem wording carefully.
11. **Forgetting that an actual adiabatic diffuser keeps $T_{2a} = T_{2s}$.** Diffuser irreversibility does not lower the stagnation exit temperature; it lowers the stagnation exit pressure $P_{2a}$ via $T_{2s,\text{eff}} = T_1 + \eta_D(T_{2a} - T_1)$.
12. **Assuming an afterburner improves fuel economy.** Afterburning boosts thrust by 35 to 50 % because nozzle exit velocity scales as $\sqrt{T_{5\text{ab}}}$, but it worsens TSFC and lowers $\eta_P$ because heat is added at the lower turbine-exit pressure $P_5$.

## Appendix C. Source index

### C.1 Textbook and lecture sources

| Source | Chapter / Section / Slides | Mapped Pack Section |
|---|---|---|
| Cengel & Boles, *Thermodynamics: An Engineering Approach* (8th ed., 2015) | Ch. 9, Sec. 9-7 (Ericsson and Stirling Cycles) | Section 3 (Worked Examples 4–5) |
| Cengel & Boles, *Thermodynamics: An Engineering Approach* (8th ed., 2015) | Ch. 9, Sec. 9-11 (Ideal Jet-Propulsion Cycles) | Section 4 (Worked Examples 6–7) |
| Cengel & Boles, *Thermodynamics: An Engineering Approach* (8th ed., 2015) | Ch. 10, Sec. 10-7 (Cogeneration) | Section 1 (Worked Examples 1–2) |
| Cengel & Boles, *Thermodynamics: An Engineering Approach* (8th ed., 2015) | Ch. 10, Sec. 10-8 (Combined Gas-Vapor & Binary Vapor Cycles) | Section 2 (Worked Example 3) |
| Agulan, *Lesson 8.0 Combined Cycles and Cogeneration* | Slides 30–32, 42–47; PS handout pp. 5–7 | Sections 1 and 2 (topping/bottoming, mercury-steam) |
| Capote & Mandawe, *Power Plant Engineering Reviewer* | Ch. 5 (pp. 345–350) & Ch. 6 (pp. 371–379) | Sections 1, 2, and 3 (board conventions) |
| Vault prerequisites | [[Vapor and Combined Power Cycles#9. Beyond reheat and regeneration]], [[Gas Power Cycles#6. Improving the Brayton cycle]], [[Introductory Compressible Flow#1. Stagnation properties]] | Cross-linked throughout Sections 1–4 |

### C.2 Figure inventory

| File | Section | Content & Data Basis |
|---|---|---|
| `cogo-01-extraction-cogeneration.webp` | Section 1.1 | Extraction-condensing cogeneration schematic with expansion valve + cycle $T$–$s$ diagram (Worked Example 1) |
| `cogo-02-binary-vapor-cycle.webp` | Section 2.1 | Coupled mercury-steam binary vapor $T$–$s$ diagram scaled per kg steam (Worked Example 3) |
| `cogo-03-stirling-ericsson-pv-ts.webp` | Section 3.1 | Computed $P$–$v$ and $T$–$s$ diagrams of Stirling and Ericsson cycles ($T_L = 300\ \text{K}$, $T_H = 1000\ \text{K}$, ratio 5) |
| `cogo-04-turbojet-cycle.webp` | Section 4.1 | Turbojet engine station schematic (1–6) + real computed $T$–$s$ diagram (Worked Example 6) |
| `cogo-05-jet-propulsion-variants.webp` | Section 4.3 | Representative Froude propulsive efficiency $\eta_{\text{prop}}$ vs. flight Mach number $M_1$ across jet architectures |

[^keenan-iapws]: Older Philippine board reviewers and Keenan-Keyes steam tables can differ from IAPWS-IF97 (used in Cengel & Boles 8e and this pack) by $0.5\text{ to }2\ \text{kJ/kg}$ in enthalpy and $0.002\ \text{kJ/(kg}\cdot\text{K)}$ in entropy; final cycle efficiencies agree within $0.1\ \%$.
