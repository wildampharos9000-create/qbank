---
area: Power and Industrial Plant Engineering
subject: Power Plant Engineering
semester: 4th Year - 1st Semester
type: note
---

# ME 414 — Power Plant Engineering: Lesson Briefing (Lessons 1–4)

This is a working companion to the four lessons covered so far in ME 414, built from the lecture decks in the project folder. It is organized the way the course is organized — one section per lesson, each closing with a formula-reference block collecting everything introduced in that lesson. It is meant to sit next to the problem sets (PS1, PS2) as the conceptual and formula backbone; it does not re-solve problems that are already fully worked elsewhere.

**Sources.** Lesson 1 — *Introduction to Power Plant Engineering* (single deck). Lesson 2 — *Steam Power Plant*, Parts 1 and 2 (two decks). Lesson 3 — *Variable Load Problems*, lecture and problem-solving decks. Lesson 4 — *Diesel Power Plant*, performance-analysis and problem-solving decks. All prepared by Engr. Darren Efren D.C. Mallare (Lessons 1–2, 4 performance analysis) and Engr. Anthony Vic C. Agulan (Lesson 3, Lesson 4 problem-solving deck).

**Conventions used throughout.** Subscript 1, 2, 3, ... denotes cycle state points in the order given by each source slide; where two decks number states differently for the same device, the numbering is kept local to whichever formula is being quoted, and the state's physical identity (e.g., "turbine inlet," "boiler feed pump exit") is given alongside the symbol so the numbering doesn't have to be memorized. Unless stated otherwise, $h$ is specific enthalpy (kJ/kg), $s$ specific entropy (kJ/kg·K), $v$ specific volume (m³/kg), $\dot m$ or $m_s$ mass flow rate of steam, and $m_f$ mass flow rate of fuel.

---

## Lesson 1 — Introduction to Power Plant Engineering & the Vapor Power Cycle

### 1.1 Why power plants, and what a plant is doing thermodynamically

Every centralized electricity supply traces back to a plant converting some primary energy source into shaft work and then into electrical energy. The lecture frames this historically: before the Industrial Revolution, usable energy was limited to human, animal, wind, and water power; the steam engine broke that ceiling, and Edison's Pearl Street Station (1882) marks the shift to centralized generation. Locally, the deck cites the Pantabangan–Masiway hydro complex (Nueva Ecija, 132 MW, dual-purpose power and irrigation), the Limay and Mariveles coal-fired CFB plants (Bataan, 600 MW each), the Arayat and Mexico solar farms (Pampanga), and the never-commissioned Bataan Nuclear Power Plant as regional reference points.

### 1.2 Classification of power plants

**Non-renewable (conventional):**
1. **Steam power plant** — Rankine cycle; fossil fuel heats water to superheated steam, which expands through a turbine, condenses, and is pumped back to the boiler.
2. **Diesel power plant** — Diesel cycle, reciprocating internal combustion; fast start-up, used for peaking, standby, or off-grid supply.
3. **Gas turbine power plant** — Brayton cycle; air is compressed, fuel is burned at roughly constant pressure, and the hot gas expands through a turbine. Favored for peaking loads because of rapid start-up.
4. **Combined cycle (CCPP)** — Brayton topping cycle + Rankine bottoming cycle, coupled through a Heat Recovery Steam Generator (HRSG) that captures the gas turbine's exhaust heat to raise steam.
5. **Nuclear power plant** — A Rankine-cycle plant in every thermodynamic respect; the only difference is that fission replaces combustion as the heat source.

**Renewable:**
6. **Hydroelectric** — high-head plants use impulse turbines (Pelton); low-to-medium-head plants use reaction turbines (Francis, Kaplan).
7. **Geothermal** — dry steam, flash steam, or binary cycle (organic Rankine cycle), depending on the resource's temperature and phase.
8. **Solar** — photovoltaic (direct photoelectric conversion) or concentrated solar power (CSP, which drives a conventional thermal cycle, usually Rankine).
9. **Wind** — aerodynamic lift/drag on airfoil blades drives a rotor.
10. **Tidal** — barrage (potential-energy difference across a dam) or tidal stream generators (underwater analogs of wind turbines).
11. **Biomass** — combustion of organic matter or biogas typically drives a standard Rankine cycle.
12. **OTEC** — exploits the temperature gradient between warm surface water and cold deep water, usually via a closed organic Rankine cycle (ammonia working fluid).

### 1.3 Thermodynamic review

**Steady Flow Energy Equation (SFEE).** Most power plant components — turbines, pumps, boilers, condensers — are open systems (control volumes) in steady flow, so the governing form of the First Law is the SFEE rather than the closed-system statement. Applied per unit mass and neglecting elevation change,

$$q - w = (h_2 - h_1) + \frac{V_2^2 - V_1^2}{2}$$

Device-specific reductions used throughout the course:

| Device | Reduction | Simplified SFEE |
|---|---|---|
| Pump / compressor | Adiabatic, $\Delta KE \approx 0$ | $w = h_2 - h_1$ |
| Condenser | No work, $w = 0$ | $q = h_2 - h_1$ |
| Throttling valve / expansion valve | Adiabatic, no work | $h_1 = h_2$ (isenthalpic) |
| Nozzle | Adiabatic, no work, inlet KE negligible | $h_1 = h_2 + \dfrac{V_2^2}{2}$ |
| Turbine | Adiabatic, $\Delta KE \approx 0$ | $w = h_1 - h_2$ |

**Thermodynamic processes.**

| Process | Held constant | Typical occurrence |
|---|---|---|
| Isobaric | $P = C$ | Boilers, condensers |
| Isochoric (isometric) | $v = C$ | Otto-cycle heat addition, some valve events |
| Isothermal | $T = C$ | Carnot cycle legs |
| Isentropic | $s = C$ (reversible + adiabatic) | Ideal turbines, pumps, compressors |
| Isenthalpic | $h = C$ | Throttling, expansion valves |
| Polytropic | $Pv^n = C$ | Actual (real) expansion/compression |
| Adiabatic | $Q = 0$ | No heat transfer across the boundary |

**Enthalpy and specific heats.** Enthalpy is the composite property $h = u + Pv$; the $Pv$ term is the flow work carried by a moving fluid. $c_v = (\partial u/\partial T)_v$ is the energy needed to raise a unit mass one degree at constant volume; $c_p = (\partial h/\partial T)_p$ does the same at constant pressure. For an ideal gas,

$$c_p - c_v = R$$

$c_p > c_v$ always, because at constant pressure some of the added energy is spent doing boundary work as the gas expands, in addition to raising internal energy.

> [!tip] Intuition
> Enthalpy is "internal energy plus the cost of making room for yourself" ($Pv$ is the flow work a moving fluid carries with it), which is why $h$, not $u$, is the natural bookkeeping variable for anything flowing through a pipe. And $c_p > c_v$ for the same reason a gas heated in an open pot needs more energy than one heated in a sealed rigid box: the open one has to push its surroundings back as it warms, and that push costs extra energy on top of the temperature rise.

**Open vs. closed systems.** A closed system (control mass) exchanges heat and work across its boundary but not mass; because there is no flow work to carry, the First Law reduces to $Q - W = \Delta U$. The compression and power strokes of a diesel-engine cylinder (valves shut) are the standard closed-system example in this course. Nearly everything else in a power plant — turbines, pumps, boilers, condensers — is an open system (control volume), where mass, heat, and work all cross the boundary.

**Cycles, in general.** On a $P$–$v$ diagram the area enclosed by the cycle path is the net work, $W_{net} = \oint P\,dv$. On a $T$–$s$ diagram the enclosed area is the net heat transfer, $Q_{net} = \oint T\,ds$. Since a complete cycle returns the working fluid to its starting state, the First Law forces $Q_{net} = W_{net}$, so the two enclosed areas are numerically identical.

> [!tip] Intuition
> Two diagrams, one loop, same enclosed area. Read $P$–$v$ when you care about work (that's where force-times-distance lives) and $T$–$s$ when you care about heat (that's where temperature-times-entropy lives). Over a full cycle the fluid ends where it started, so it can't have hidden energy anywhere — every joule of heat that went in and didn't come back out had to leave as work. That is the whole engine in one sentence.

> [!info] Ideal-gas fundamentals (assumed background)
> $Pv = RT$; $c_p - c_v = R$; $k = c_p/c_v$. For air: $R = 0.287\ \text{kJ/kg·K}$, $c_p = 1.005\ \text{kJ/kg·K}$, $c_v = 0.718\ \text{kJ/kg·K}$, $k = 1.4$. These underlie the Otto, Diesel, and Brayton air-standard cycles referenced qualitatively in this lesson; the board treats them as known third-year material rather than re-deriving them here.

### 1.4 Pure substances

A pure substance has a fixed, uniform chemical composition throughout — it need not be a single element or compound (liquid water, a water/steam mixture, and air-as-a-gas all qualify).

- **Subcooled (compressed) liquid** — $T < T_{sat}(P)$, or equivalently $P > P_{sat}(T)$; not about to vaporize.
- **Saturated liquid** — exactly at the boiling point for its pressure; any further heat addition begins vaporization. Quality $x = 0$.
- **Saturated vapor** — exactly at the condensation point; any further heat removal begins condensation. Quality $x = 1$.
- **Superheated vapor** — $T > T_{sat}(P)$; not about to condense.
- **Critical point** — the peak of the vapor dome where the saturated-liquid and saturated-vapor lines meet; above it there is no distinct boiling process.

On a $T$–$s$ diagram, isobars rise steeply through the subcooled region, flatten to horizontal through the vapor dome (boiling occurs at constant $T$ and $P$), then curve upward again through the superheated region. On a $P$–$v$ diagram, isotherms behave the mirror-image way: steep and descending through the subcooled liquid, horizontal through the dome, then curving downward into ideal-gas-like behavior in the superheated region.

> [!tip] Intuition
> Think of the four phases as one story about a kettle. Below the boil it's subcooled liquid (heating up but nothing dramatic). The instant it's ready to steam, it's saturated liquid ($x=0$). While it's actively boiling, temperature refuses to budge no matter how hard you heat — that's the flat part of the dome, where liquid and vapor coexist and quality $x$ counts what fraction has turned to steam. Fully boiled off is saturated vapor ($x=1$); heat it further and it's superheated. The reason the boiling stretch is flat is that all the incoming energy is busy tearing molecules apart (latent heat), not raising temperature. Above the critical point the kettle stops having a distinct "boil" at all — liquid and gas become indistinguishable.

### 1.5 Second law of thermodynamics

**Clausius statement.** Heat cannot, by itself, flow from a cooler to a hotter body; producing that direction of flow (refrigeration) requires work input.

**Carnot engine and Kelvin–Planck.** The Carnot engine is the theoretical, fully reversible heat engine operating between two reservoirs $T_H$ and $T_L$. The Kelvin–Planck statement says no cyclic heat engine can convert all of the heat it absorbs into work. Carnot efficiency, the ceiling any real engine approaches but never reaches between those two temperatures, is

$$\eta_{Carnot} = 1 - \frac{T_L}{T_H}$$

with both temperatures on an absolute scale (K or °R).

> [!tip] Intuition
> Carnot efficiency is the honest ceiling: no engine, however clever, beats $1 - T_L/T_H$ between the same two temperatures. The lesson: you raise efficiency by making the hot side hotter or the cold side colder, and everything real (friction, finite-temperature heat transfer) only drags you below this line, never above it. It is the reason plants chase ever-higher boiler temperatures and ever-deeper condenser vacuums.

**Reversibility.** A reversible process leaves no trace on system or surroundings once undone. The two dominant sources of irreversibility in a power plant are fluid friction (pressure drop and dissipation as steam moves through blades, pipes, valves) and heat transfer across a finite temperature difference.

**Entropy and the increase-of-entropy principle.** Entropy quantifies irreversibility and the "quality" of energy. For any actual process in an isolated system, $dS \ge \delta Q / T$, with equality only for a reversible process; a reversible, adiabatic process is therefore isentropic ($\Delta s = 0$).

| Component | Entropy behavior |
|---|---|
| Boiler | increases |
| Turbine (ideal) | constant |
| Turbine (real) | increases slightly |
| Condenser | decreases |
| Feedwater pump (ideal) | constant |
| Pump (real) | increases slightly |

**Isentropic efficiencies.**

$$\eta_T = \frac{w_{actual}}{w_s} = \frac{h_1 - h_{2a}}{h_1 - h_{2s}} \qquad \eta_P = \frac{w_s}{w_{actual}} = \frac{h_{2s} - h_1}{h_{2a} - h_1}$$

(state 1 = inlet, state 2s = ideal/isentropic exit, state 2a = actual exit). On a $T$–$s$ diagram the ideal path is a vertical line ($\Delta s = 0$); the actual turbine path slants down-and-right to the same back pressure, landing at a higher exit enthalpy than the ideal case, and the actual pump/compressor path slants up-and-right for the same reason.

> [!tip] Intuition
> The two efficiencies are flipped on purpose, and the flip is worth memorizing. A turbine *produces* work, so reality gives you *less* than ideal → actual on top ($\eta_T = w_{actual}/w_s$). A pump *consumes* work, so reality makes you pay *more* than ideal → ideal on top ($\eta_P = w_s/w_{actual}$). Either way the fraction stays below 1, because friction always taxes you: it steals work you wanted out of the turbine and adds work you didn't want into the pump. On the $T$–$s$ chart friction always pushes the real endpoint rightward (entropy up), which is why both actual paths lean right.

### 1.6 The simple (ideal) Rankine cycle

**Processes**, boiler → turbine → condenser → pump → boiler:

- **4–1 (Boiler):** isobaric heat addition. Subcooled feedwater is heated at constant pressure into saturated or superheated vapor.
- **1–2 (Turbine):** isentropic expansion, producing work, dropping in $T$ and $P$.
- **2–3 (Condenser):** isobaric heat rejection until the fluid is fully condensed to saturated liquid.
- **3–4 (Pump):** isentropic compression back to boiler pressure.

**Performance equations** (state 1 = turbine inlet, 2 = condenser inlet, 3 = pump inlet, 4 = boiler inlet):

$$q_A = h_1 - h_4 \qquad w_T = h_1 - h_2 \qquad q_R = h_2 - h_3 \qquad w_P = h_4 - h_3$$

$$w_{net} = w_T - w_P = (h_1 - h_2) - (h_4 - h_3)$$

$$\eta_{th} = \frac{w_{net}}{q_A} = \frac{(h_1 - h_2) - (h_4 - h_3)}{h_1 - h_4}$$

> [!tip] Intuition
> Every Rankine number is just an enthalpy difference across one device — read the subscripts as "where the fluid is" and each formula tells its own story: across the boiler you *add* heat ($h_1-h_4$), across the turbine you *harvest* work ($h_1-h_2$), across the condenser you *dump* heat ($h_2-h_3$), across the pump you *spend* a little work ($h_4-h_3$). Efficiency is simply what you keep (net work) over what you paid for (boiler heat). Because pump work on a liquid is tiny next to turbine work on a vapor, $\eta_{th}$ is dominated by the turbine-and-boiler pair; the pump is almost a rounding error, which is exactly what the Back Work Ratio below quantifies.

**Back Work Ratio** — fraction of turbine work consumed just to run the feed pump (typically under 1–2% for Rankine cycles):

$$BWR = \frac{w_P}{w_T}$$

**Specific Steam Consumption** — steam mass flow needed per unit net power:

$$SSC = \frac{3600}{w_{net}}\ \frac{\text{kg}}{\text{kWh}} \qquad \text{or} \qquad SSC = \frac{2545}{w_{net}}\ \frac{\text{lb}}{\text{hp·h}}$$

**Work Ratio** — proportion of turbine work that survives as net work:

$$WR = \frac{w_{net}}{w_T} = 1 - BWR$$

**Heat Rate** — heat input needed per unit net electrical output (lower is better):

$$HR = \frac{3600}{\eta_{th}}\ \frac{\text{kJ}}{\text{kWh}} \qquad \text{or} \qquad HR = \frac{3412}{\eta_{th}}\ \frac{\text{Btu}}{\text{kWh}}$$

**Second Law Efficiency** — how close the actual cycle comes to the Carnot ceiling between its own operating temperatures:

$$\eta_{II} = \frac{\eta_{th}}{\eta_{Carnot}} = \frac{\eta_{th}}{1 - T_L/T_H}$$

**Pump work approximation** (liquid water is essentially incompressible, so pump work can be found from specific volume and pressure rise alone, without a second enthalpy lookup):

$$w_P \approx v_3 (P_4 - P_3)$$

**Isentropic component efficiencies:**

$$\eta_T = \frac{h_1 - h_{2a}}{h_1 - h_{2s}} \qquad \eta_P = \frac{h_{4s} - h_3}{h_{4a} - h_3} = \frac{v_3(P_4 - P_3)}{h_{4a} - h_3}$$

**Mass flow rate and total power:**

$$\dot W_{net} = \dot m \cdot w_{net}\ (\text{kW or MW}) \qquad \dot Q_{in} = \dot m \cdot q_A\ (\text{kW or MW})$$

**Quality at turbine exhaust** — protects the turbine blades from excessive moisture erosion:

$$x_2 = \frac{s_2 - s_f}{s_{fg}} \qquad h_2 = h_f + x_2\,h_{fg}$$

> [!tip] Compressed-liquid property lookups
> Two approximations recur in the worked examples for finding $h$ of a compressed/subcooled liquid without a full compressed-liquid table: at low pressure/near-atmospheric conditions, $h \approx c_p T$ (using $c_p = 4.187\ \text{kJ/kg·°C}$ for water) is accurate enough; at high pressure (near or above boiler pressure), the better approximation is $h(T,P) \approx h_f(T) + v_f(T)[P - P_{sat}(T)]$. Both are modeling choices, not exact table values — worth flagging explicitly when they appear in a solution.

### 1.7 Reheat Rankine cycle

Instead of one continuous expansion, steam expands partially in the HP turbine, returns to the boiler to be reheated at constant pressure, then finishes expanding in the LP turbine. The primary purpose is to raise the exit quality (avoiding excessive turbine-blade erosion from moisture); the secondary effect is a net increase in both work output and thermal efficiency.

> [!tip] Intuition
> Reheat is "take a breath and expand again." If you let steam expand all the way down in one shot, it gets so wet by the end that water droplets sandblast the last turbine blades. So you stop halfway, send the steam back to the boiler for a second dose of heat, and finish the expansion drier. The blade-protection is the real motive; the efficiency bump is a welcome side effect. Remember it as: reheat fixes a *moisture* problem.

With states 1 = HP turbine inlet, 2 = HP turbine exit/reheater inlet, 3 = reheater exit/LP turbine inlet, 4 = LP turbine exit/condenser inlet, 5 = condenser exit/pump inlet, 6 = pump exit/boiler inlet:

$$q_A = \underbrace{(h_1 - h_6)}_{\text{primary boiler}} + \underbrace{(h_3 - h_2)}_{\text{reheat section}}$$

$$w_T = \underbrace{(h_1 - h_2)}_{\text{HP work}} + \underbrace{(h_3 - h_4)}_{\text{LP work}}$$

$$\eta_{th} = \frac{w_T - w_P}{q_A} = \frac{(h_1 - h_2) + (h_3 - h_4) - (h_6 - h_5)}{(h_1 - h_6) + (h_3 - h_2)}$$

### 1.8 Regenerative Rankine cycle

A fraction $y$ of the steam is bled ("extracted") from an intermediate turbine stage to preheat the feedwater before it re-enters the boiler; $(1-y)$ continues through the turbine to the condenser. Raising the average temperature at which heat is added in the boiler is what pushes the cycle closer to the Carnot ceiling — this, not just "reusing" the extracted steam's heat, is why regeneration improves $\eta_{th}$.

> [!tip] Intuition
> Regeneration is "warm up the water before the boiler sees it." Cold feedwater hitting a hot boiler is a big finite-temperature-difference heat transfer, and (from the second law) that gap is where efficiency leaks. By bleeding a little partly-expanded steam to pre-heat the feedwater, you shrink that gap: the boiler now only has to add heat over a smaller temperature range, which raises the *average* temperature of heat addition and nudges the cycle toward Carnot. Remember it as: regeneration fixes a *temperature-gap* problem. Reheat and regeneration solve two different diseases, which is why big plants run both.

**Open Feedwater Heater (OFWH)** — a direct-contact mixing chamber. Both incoming streams must be at the same pressure; the mixture leaves as saturated liquid at that pressure. Simple and highly effective at heat transfer, but every OFWH needs its own dedicated feedwater pump downstream to restore boiler pressure. General energy balance:

$$y \cdot h_{extract} + (1-y)\cdot h_{in} = 1 \cdot h_{out}$$

**Closed Feedwater Heater (CFWH)** — a shell-and-tube exchanger; the two streams never mix and can sit at different pressures (feedwater usually stays at full boiler pressure throughout). The condensed extraction steam ("drain") inside the shell must then be dealt with, by one of two routes:

- **Cascaded backward** — the drain is throttled (isenthalpic, $h_{in} = h_{out}$) down to the next-lower-pressure heater or the condenser. Simpler and cheaper, but the throttling step is irreversible.
- **Pumped forward** — a dedicated drain (drip) pump raises the drain to full feedwater-line pressure and injects it directly into the main feedwater stream. Eliminates the throttling loss at the cost of an extra pump.

> [!tip] Intuition
> OFWH vs. CFWH is really "mix or don't mix." Open = the two streams pour into the same tank, so they *must* share a pressure, and the mixed pool needs its own pump afterward to get back up to boiler pressure (that's why every OFWH drags a pump behind it). Closed = a shell-and-tube wall keeps them apart, so feedwater can stay at full boiler pressure the whole time and skip the extra main pump — but now you're stuck with a puddle of condensed bleed steam (the "drain") to dispose of, and the two disposal tricks are: throttle it *backward* to a lower-pressure point (cheap, slightly wasteful) or pump it *forward* into the feed line (one more small pump, no waste). Extraction fraction $y$ always comes from the same move: write an energy balance on the heater and solve for how much bleed steam it took to hit the target outlet temperature.

### 1.9 Reheat-regenerative combined cycle

Large modern utility plants run reheat and multiple stages of regeneration simultaneously: reheat protects the LP turbine blades and adds work, while regeneration raises the average heat-addition temperature — the two purposes are complementary, not redundant.

**Illustrative single-extraction, single-reheat OFWH model.** Mass-flow bookkeeping: HP turbine & boiler carry the full 1 kg; the OFWH extraction removes $y$ kg (states 2→7); the reheater, LP turbine, condenser, and LP pump carry the remaining $(1-y)$ kg; the OFWH outlet and HP pump return to the full 1 kg. The extraction fraction follows from the OFWH energy balance:

$$y\,h_2 + (1-y)\,h_6 = 1\cdot h_7 \quad\Longrightarrow\quad y = \frac{h_7 - h_6}{h_2 - h_6}$$

#### Closed FWH with drains cascaded backward (2 extractions, 1 main pump)

Two extractions ($y_1$ at the HP CFWH, $y_2$ at the LP CFWH) feed a single main feedwater pump; both drains throttle backward — the HP drain to the LP heater, the LP drain to the condenser.

$$W_T = y_1(h_1-h_2) + (1-y_1)(h_2-h_3) + (1-y_1-y_2)(h_3-h_4)$$

$$Q_A = h_1 - h_8 \qquad W_P = h_6 - h_5 \approx v_5(P_6-P_5)$$

Mass-fraction balances (energy balance across each CFWH shell/tube pair):

$$y_1 = \frac{h_8-h_7}{h_2-h_{11}} \qquad y_2\,(h_3-h_9) = (h_7-h_6) - y_1(h_{11}-h_9) \;\Rightarrow\; y_2 = \frac{(h_7-h_6)-y_1(h_{11}-h_9)}{h_3-h_9}$$

(where state 11 is the HP-heater drain, throttled so $h_{12}=h_{11}$ before entering the LP-heater drain mix.)

#### Closed FWH with drains pumped forward (2 extractions, 1 main pump + 2 drain pumps)

Same two extractions, but each drain gets its own drip pump and is mixed forward into the feedwater line instead of throttled backward.

$$W_T = y_1(h_1-h_2) + (1-y_1)(h_2-h_3) + (1-y_1-y_2)(h_3-h_4)$$

$$Q_A = h_1 - h_{10} \qquad W_P = (1-y_1-y_2)(h_6-h_5) + y_2(h_{14}-h_{13}) + y_1(h_{12}-h_{11})$$

Mass-fraction balances:

$$y_1 = \frac{h_9-h_8}{(h_2-h_{11}) + (h_9-h_8)} \qquad y_2 = \frac{(1-y_1)(h_7-h_6)}{(h_3-h_{13})+(h_7-h_6)}$$

### 1.10 Reheat-regenerative cycle with OFWH — four configurations

These four cases are the ones most directly exercised in the problem sets; they differ only in *where* the extraction points sit relative to the single reheat stage, and in how many OFWH/pump stages are used.

**Case 1 — Baseline.** 1 open heater, 2 pumps. Single extraction $y$ occurs *before* the reheater; the reheater therefore processes only the reduced mass $(1-y)$. Simplest configuration; prioritizes early feedwater heating over maximizing reheat mass flow.

$$y = \frac{h_8-h_7}{h_2-h_7} \qquad W_T = (h_1-h_2) + (1-y)(h_2-h_3) + (1-y)(h_4-h_5)$$

$$Q_A = \underbrace{(h_1-h_9)}_{\text{boiler}} + \underbrace{(1-y)(h_4-h_3)}_{\text{reheat}} \qquad W_P = (1-y)(h_7-h_6) + (h_9-h_8)$$

**Case 2 — Advanced pre-reheat extraction.** 3 open heaters, 4 pumps, 3 extraction stages: $y_1$ pre-reheat, $y_2$ and $y_3$ post-reheat. The reheater processes $(1-y_1)$. Aggressive multi-stage heating while still pulling the highest-pressure steam before reheat.

$$y_1 = \frac{h_{14}-h_{13}}{h_2-h_{13}} \qquad y_2 = (1-y_1)\frac{h_{12}-h_{11}}{h_5-h_{11}} \qquad y_3 = (1-y_1-y_2)\frac{h_{10}-h_9}{h_6-h_9}$$

$$W_T = (h_1-h_2) + (1-y_1)(h_2-h_3) + (1-y_1)(h_4-h_5) + (1-y_1-y_2)(h_5-h_6) + (1-y_1-y_2-y_3)(h_6-h_7)$$

$$Q_A = (h_1-h_{15}) + (1-y_1)(h_4-h_3)$$

$$W_P = (1-y_1-y_2-y_3)(h_9-h_8) + (1-y_1-y_2)(h_{11}-h_{10}) + (1-y_1)(h_{13}-h_{12}) + (h_{15}-h_{14})$$

**Case 3 — Maximizing reheat output.** 3 open heaters, 4 pumps, all 3 extractions *post*-reheat, so the reheater processes the full 1 kg (100% of the flow) — prioritizes turbine work from the reheated steam, using only lower-pressure steam for regeneration.

$$y_1 = \frac{h_{14}-h_{13}}{h_4-h_{13}} \qquad y_2 = (1-y_1)\frac{h_{12}-h_{11}}{h_5-h_{11}} \qquad y_3 = (1-y_1-y_2)\frac{h_{10}-h_9}{h_6-h_9}$$

$$W_T = (h_1-h_2) + (h_3-h_4) + (1-y_1)(h_4-h_5) + (1-y_1-y_2)(h_5-h_6) + (1-y_1-y_2-y_3)(h_6-h_7)$$

$$Q_A = (h_1-h_{15}) + (h_3-h_2) \qquad W_P = (1-y_1-y_2-y_3)(h_9-h_8) + (1-y_1-y_2)(h_{11}-h_{10}) + (1-y_1)(h_{13}-h_{12}) + (h_{15}-h_{14})$$

**Case 4 — Balanced approach.** 2 open heaters, 3 pumps, 2 extractions: $y_1$ pre-reheat, $y_2$ post-reheat. A middle-ground design.

$$y_1 = \frac{h_{10}-h_9}{h_2-h_9} \qquad y_2 = (1-y_1)\frac{h_8-h_7}{h_4-h_7}$$

$$W_T = (h_1-h_2) + (1-y_1)(h_3-h_4) + (1-y_1-y_2)(h_4-h_5)$$

$$Q_A = (h_1-h_{11}) + (1-y_1)(h_3-h_2) \qquad W_P = (1-y_1-y_2)(h_7-h_6) + (1-y_1)(h_9-h_8) + (h_{11}-h_{10})$$

> [!info] Reading these four cases together
> Moving an extraction point earlier (before reheat) pulls higher-enthalpy steam for regeneration but shrinks the mass flowing through the reheater and the rest of the LP turbine. Moving it later (after reheat) keeps the reheater at full mass flow — more reheat work — at the cost of lower-quality steam doing the preheating. Case 1 and Case 4 sit toward the "early extraction" end; Case 3 sits at the "all late" end; Case 2 mixes one early stage with two late stages. This trade-off, not the mechanics of any one case, is the board-relevant takeaway.

### 1.11 Standard problem-solving sequence for any Rankine variant

1. Sketch the $T$–$s$ diagram and the schematic; label every state.
2. Fix each state (two independent properties) and read/interpolate $h$ (and $s$, where isentropic) from the steam tables.
3. Apply an energy balance at each component (turbine, pump, heater, boiler, condenser).
4. Compute work, heat, efficiency, and whatever else the problem asks for.

### 1.12 Worked examples in this lesson (for reference — full solutions live in PS1)

1. Simple Rankine cycle, steam at 10.0 MPa/600 °C to 0.2 MPa: enthalpies at all points, $Q_A$/$Q_R$ in kcal/kg, $W_P$/$W_T$ in BTU/lbm, net work in lbf·ft/lbm, first- and second-law efficiency.
2. Ideal reheat cycle, 6.30 MPa/450 °C → 0.84 MPa → reheat to 480 °C → 0.02 MPa: same output set as above.
3. Single-bleed regenerative cycle (OFWH), 15 MPa/600 °C, bled at 1.2 MPa, condensed at 10 kPa: enthalpies, bleed fraction $y$, $Q_A$/$Q_R$, $W_T$/$W_P$/Work Ratio, $\eta_{th}$/$\eta_{II}$.
4. Reheat + single-bleed regenerative cycle, 5 MPa/365 °C → expand to saturation → reheat to 330 °C/1.25 MPa → extract 1 kg at 130 °C → condense at 0.016 MPa: $w_{net}$, $\eta_{th}$, $\eta_{II}$, ideal steam rate.

### Formula reference — Lesson 1

> [!info]- Click to expand: full Lesson 1 formula set
> **Carnot / second law**
> $$\eta_{Carnot} = 1-\frac{T_L}{T_H} \qquad \eta_T=\frac{h_1-h_{2a}}{h_1-h_{2s}} \qquad \eta_P=\frac{h_{2s}-h_1}{h_{2a}-h_1}$$
> **Simple Rankine cycle**
> $$q_A=h_1-h_4,\ w_T=h_1-h_2,\ q_R=h_2-h_3,\ w_P=h_4-h_3,\ w_{net}=w_T-w_P$$
> $$\eta_{th}=\frac{w_{net}}{q_A}\quad BWR=\frac{w_P}{w_T}\quad WR=1-BWR\quad SSC=\frac{3600}{w_{net}}\quad HR=\frac{3600}{\eta_{th}}\quad \eta_{II}=\frac{\eta_{th}}{\eta_{Carnot}}$$
> $$w_P\approx v_3(P_4-P_3)\qquad x_2=\frac{s_2-s_f}{s_{fg}}\qquad h_2=h_f+x_2h_{fg}$$
> **Reheat cycle**
> $$q_A=(h_1-h_6)+(h_3-h_2)\qquad w_T=(h_1-h_2)+(h_3-h_4)$$
> **Regeneration (general OFWH balance)**
> $$y\,h_{extract}+(1-y)h_{in}=1\cdot h_{out}$$
> **Reheat-regenerative Cases 1–4** — see §1.10 above for each case's $y$, $W_T$, $Q_A$, $W_P$.
> **Closed FWH (cascaded / pumped-forward)** — see §1.9 above.

---

## Lesson 2 — Steam Power Plant Systems (Parts 1 & 2)

### 2.1 The four main circuits

A steam plant is easiest to hold in mind as four interlocking loops rather than one large diagram.

1. **Coal and ash circuit.** Coal delivery → bunker/storage → feeders → pulverizing mills (grind to fine powder for better combustion) → furnace. Ash splits into bottom ash (falls to a hopper below the furnace) and fly ash (caught by electrostatic precipitators), both routed to ash handling/disposal.
2. **Air and gas (draught) circuit.** Air: atmosphere → Forced Draught (FD) fan → air preheater → furnace. Gas: furnace combustion products pass over superheaters, economizer, and air preheater (giving up heat at each) → Induced Draught (ID) fan → chimney/stack → atmosphere.
3. **Feedwater and steam circuit** — the core Rankine loop. Feedwater: condenser hotwell → condensate extraction pump → low-pressure heaters → deaerator → boiler feed pump (BFP) → high-pressure heaters → economizer → boiler drum. Steam: boiler → superheater → HP/LP turbines → exhaust to condenser.
4. **Cooling water circuit.** Cooling water pump → condenser tubes (absorb latent heat from the exhaust steam) → cooling tower or natural heat sink (river/lake/ocean) → back to the pump. Its job is to hold the vacuum at the turbine exhaust, which is what lets the turbine keep extracting work down to very low pressure.

> [!tip] Intuition
> Two of the four loops carry the working fluid (feedwater/steam is the Rankine loop; cooling water is its heat-dumping partner), and two just service the fire (coal/ash feeds it and clears the residue; air/gas feeds oxygen in and vents exhaust out). If you ever lose track of a component, ask which of these four jobs it's doing — moving the working fluid, rejecting waste heat, feeding the fire, or breathing for the fire — and it falls into place.

### 2.2 Main components — types, operation, performance

**Boiler (steam generator).** Fire-tube (hot gas inside tubes, water around them; older/smaller/low-pressure) vs. water-tube (water inside tubes, hot gas around them; the standard for modern high-pressure utility plants). Subcritical vs. supercritical: above water's critical pressure (22.1 MPa) there is no distinct boiling phase — water flashes directly to steam, and efficiency rises accordingly.

**Steam prime mover.** Historically the reciprocating steam engine (piston driven back and forth by steam pressure, connected to a crankshaft) — bulky, speed-limited, obsolete for utility-scale generation. The modern standard is the steam turbine (rotary): steam's thermal energy converts to kinetic energy in high-velocity jets that strike curved rotor blades.
- **Impulse turbine** — steam strikes bucket-shaped blades at high velocity; the pressure drop happens only in the stationary nozzles, not across the moving blades.
- **Reaction turbine** — steam expands through airfoil-shaped blades; pressure drops continuously across both stationary and moving rows, producing a reactive force.
- Typical flow path: HP turbine → (extraction/reheat) → IP → LP stages, maximizing energy extraction before exhaust. Performance is tracked by isentropic efficiency.

**Generator.** 2-pole (3600 rpm on a 60 Hz grid) vs. 4-pole (1800 rpm). Cooling: air-cooled (smaller units), hydrogen-cooled (mid-to-large units — hydrogen's lower density cuts windage friction, and its higher thermal conductivity improves heat removal), water-cooled (massive units, >500 MW stator windings). The turbine drives a magnetized rotor inside stationary stator coils, inducing AC current by Faraday's law.

**Condenser.** Surface condenser (steam and cooling water never mix; steam condenses on the outside of tube bundles — standard practice, since it recovers pure condensate) vs. jet condenser (direct spray mixing; rare today due to water-purity concerns). The large specific-volume collapse from vapor to liquid creates the vacuum that pulls additional steam through the turbine. Performance metric: condenser efficiency = actual cooling-water temperature rise ÷ maximum possible rise.

**Cooling tower.** Natural draft (tall hyperbolic shell, chimney effect, high capital cost but no fan power) vs. mechanical draft (motorized fans, forced at the base or induced at the top; lower capital cost, ongoing auxiliary power draw). Warm water sprays over "fill" to maximize surface area; evaporating a small fraction removes the bulk latent heat from the rest. Performance metrics: **Range** = hot water temp − cold water temp; **Approach** = cold water temp − ambient wet-bulb temp.

**Boiler feed pump (BFP).** Almost always multi-stage centrifugal, either motor-driven (MDBFP) or driven by its own dedicated steam turbine (TDBFP). Performance metric: pump work $W_P = \dot m\,\Delta P\,v$ — often the single largest auxiliary power drain in the plant.

### 2.3 The draught (draft) system

- **Forced Draught (FD)** — typically centrifugal, backward-curved blades; sits before the boiler, pushes clean cold air into the furnace, puts the system under positive pressure.
- **Induced Draught (ID)** — centrifugal (radial/forward-curved) or axial; sits near the stack base, pulls hot dirty gas out, puts the system under negative pressure. Built robustly for the corrosive, high-temperature gas stream.
- **Balanced draught** — the modern standard for large plants; FD and ID fans work together, tuned to hold furnace pressure just slightly below atmospheric (−1 to −5 mm water), preventing flame or toxic-gas leakage through doors and cracks.
- **Natural draught** — relies solely on the density difference between hot stack gas and cold outside air, via the chimney/stack. Draught losses are too large for modern high-heat-transfer-rate boilers; limited to small units.

> [!tip] Intuition
> Think of the furnace as a room and the fans as its ventilation. **FD** stands *before* the fire and *pushes* air in (room goes positive pressure). **ID** stands *after* the fire and *pulls* gas out (room goes negative pressure). **Balanced** runs both and tunes them so the furnace sits *just barely* negative — the sweet spot, because a slightly negative furnace can't leak flames or toxic gas out through cracks; instead a little air leaks harmlessly *in*. Natural draught is the no-fan version that leans entirely on hot-air-rises, which only works for small boilers.

### 2.4 Heat recovery components

**Economizer.** Bare-tube (plain steel; used with dirty fuels like coal, since plain tubes resist ash clogging and clean easily with sootblowers) vs. finned-tube (extended surface area; used with clean fuels like natural gas). Intercepts exiting flue gas to preheat incoming feedwater, cutting the sensible-heat load inside the furnace itself. Rule of thumb: roughly 1% boiler-efficiency gain per 6 °C rise in feedwater temperature.

**Air Preheater (APH).** Recuperative/tubular (hot gas inside tubes, cold air outside, heat crosses the tube wall, no moving parts) vs. regenerative/rotary (Ljungström) — a large rotating corrugated wheel alternates between the hot-gas and cold-air streams. Recovers residual heat after the economizer to preheat combustion air, which accelerates combustion, dries wet pulverized coal, and reduces stack loss.

**Deaerator.** Spray type (feedwater atomized into a steam environment) or tray type (feedwater cascades over staggered trays as steam rises through it). Functions as an open feedwater heater: mixing extracted turbine steam directly with condensate and heating it to its boiling point drives dissolved O₂ and CO₂ solubility to zero. Dual purpose — a regenerative heating stage *and* corrosion protection for the boiler tubes.

### 2.5 Boiler performance analysis

**Heat supplied by fuel:**

$$Q_A = m_f \cdot Q_h$$

where $Q_h$ is the higher heating value (HHV) of the fuel — the raw energy available before any losses.

**Boiler heating surface** (horizontal return tubular / HRT boiler):

$$HS = \tfrac12 A_1 + A_2 + \tfrac23 A_3 - A_4$$

with $A_1=\pi DL$ (shell area), $A_2=n\pi d_i L$ (inside area of all $n$ tubes, inner diameter $d_i$), $A_3=\frac{\pi D^2}{4}$ (rear-head area), $A_4=\frac{n\pi d_o^2}{4}$ (cross-sectional area of the tube bank, outer diameter $d_o$).

**Rated boiler horsepower** (a manufacturer's rating, proportional to heating surface):

$$\text{Rated BoHP} = \frac{HS\ (\text{m}^2)}{0.91}\ \text{(water-tube)} \qquad \text{Rated BoHP} = \frac{HS\ (\text{m}^2)}{1.1}\ \text{(fire-tube)}$$

**Developed (operating) boiler horsepower** — the actual heat absorbed by the working fluid, expressed in the BoHP unit (1 BoHP = 35,322 kJ/hr, i.e. the evaporation of 34.5 lb/hr of water "from and at 212 °F"):

$$\text{Developed BoHP} = \frac{\dot m_s(h_s - h_f)}{35{,}322}$$

**Percent rating** — how hard the boiler is being pushed relative to its nameplate:

$$\%\text{Rating} = \frac{\text{Developed BoHP}}{\text{Rated BoHP}}$$

**ASME evaporation units** — the raw heat output:

$$\text{ASME Evap. Units} = \dot m_s(h_s - h_f)$$

**Factor of Evaporation (FE)** — actual heat absorbed per kg of steam, normalized against the latent heat of vaporization at 100 °C (2257 kJ/kg), giving a common basis for comparing boilers at different operating pressures:

$$FE = \frac{h_s - h_f}{2257}$$

> [!tip] Intuition
> Factor of Evaporation is a "fairness converter" for comparing boilers. A boiler at high pressure and one at low pressure absorb different amounts of heat per kg of steam, so raw steam output isn't a fair comparison. FE rescales everything to a common yardstick — the heat it would take to boil water at a plain 100°C (2257 kJ/kg) — so two very different boilers can finally be compared on the same footing. "Equivalent evaporation" is just the steam output after that rescaling.

**Equivalent evaporation** — mass of water that *would* evaporate if the same heat were applied at 100 °C and atmospheric pressure:

$$\text{Equiv. Evap.} = \dot m_s \cdot FE$$

**Boiler economy (actual specific evaporation)** and its equivalent form:

$$\text{Bo. Economy} = \frac{\dot m_s}{\dot m_f}\ \left[\frac{\text{kg steam}}{\text{kg fuel}}\right] \qquad \text{Equiv. Specific Evap.} = \text{Bo. Economy}\times FE$$

**Boiler efficiency (overall thermal efficiency, no reheater/blowdown):**

$$\eta_{BO} = \frac{\dot m_s(h_s-h_f)}{\dot m_f\cdot Q_h}$$

**Net boiler efficiency** (accounts for the boiler's own auxiliary/parasitic power draw — fans, pumps, pulverizers):

$$\eta_{BO,net} = \frac{\dot m_s(h_s-h_f) - \text{Energy consumed by accessories}}{\dot m_f\cdot Q_h}$$

**Boiler-and-furnace efficiency** (accounts for unburned carbon lost in the ash):

$$\eta_{BF} = \frac{\dot m_s(h_s-h_f)}{\dot m_f\cdot Q_h - \dot m_{unburned}\cdot Q_{h,unburned}}$$

**Grate efficiency** (isolates combustion effectiveness on a stoker grate):

$$\eta_{grate} = 1 - \frac{Q_{unburned}}{Q_h}$$

### 2.6 Boiler energy balance (energy audit)

The First Law framing: Heat In (fuel) = Heat Out (useful steam) + Total Losses. Two methods evaluate boiler efficiency:

**Direct method (input–output).** Treats the boiler as a black box:

$$\eta_{direct} = \frac{\dot m_s(h_s-h_f)}{\dot m_f\cdot GCV}\times 100$$

Quick and simple, but gives zero diagnostic insight into *why* efficiency is low.

**Indirect method (heat loss).** Sums the individual losses $L_1$ through $L_8$ and subtracts from 100%:

$$\eta_{indirect} = 100\% - (L_1+L_2+L_3+L_4+L_5+L_6+L_7+L_8)$$

This forces identification of exactly where thermal energy is escaping — the practically useful version for maintenance and tuning decisions.

> [!tip] Intuition
> Direct vs. indirect method is "weigh the output" vs. "account for every leak." The direct method just compares steam energy out against fuel energy in — fast, but if it's low you have no idea why. The indirect method instead adds up all eight ways heat escapes and subtracts from 100%, so it hands you a diagnosis, not just a grade. Memorize the eight losses in three families: **gas going up the stack** ($L_1$ dry flue gas, the biggest), **water/moisture soaking up heat** ($L_2$ hydrogen-formed water, $L_3$ fuel moisture, $L_4$ air moisture), and **combustion that didn't finish or heat that strayed** ($L_5$ CO from incomplete burning, $L_6$ radiation/convection off the shell, $L_7$/$L_8$ unburned carbon in fly and bottom ash).

**$L_1$ — dry flue gas loss** (typically the single largest loss):

$$L_1 = \frac{m\cdot c_p\cdot(T_{fg}-T_{amb})}{GCV}\times 100$$

**$L_2$ — loss from evaporating water formed by combustion of H₂ in the fuel:**

$$L_2 = \frac{9\,H_2\,[584 + c_p(T_{fg}-T_{amb})]}{GCV}\times 100$$

**$L_3$ — loss from moisture already present in the fuel:**

$$L_3 = \frac{M\,[584+c_p(T_{fg}-T_{amb})]}{GCV}\times 100$$

**$L_4$ — loss from moisture present in the combustion air:**

$$L_4 = \frac{AAS\times \text{humidity factor}\times c_p\times(T_{fg}-T_{amb})}{GCV}\times 100$$

**$L_5$ — loss from incomplete combustion (carbon burning to CO instead of CO₂):**

$$L_5 = \frac{\%CO}{\%CO+\%CO_2}\times C\times\frac{5744}{GCV}\times 100$$

**$L_6$ — surface radiation and convection loss** (rule of thumb: 0.4–1% for power-station boilers, 2–3% for industrial water-tube):

$$L_6 = 0.548\left[\left(\frac{T_s}{55.55}\right)^4 - \left(\frac{T_a}{55.55}\right)^4\right] + 1.957(T_s-T_a)^{1.25}\sqrt{\frac{196.85\,V_w+68.9}{68.9}}$$

**$L_7$, $L_8$ — unburned combustible in fly ash and bottom ash respectively:**

$$L_7 = \frac{(\text{ash/kg fuel})\times GCV_{fly\ ash}}{GCV_{fuel}}\times100 \qquad L_8 = \frac{(\text{ash/kg fuel})\times GCV_{bottom\ ash}}{GCV_{fuel}}\times100$$

If a radiation loss figure isn't given directly, the residual is lumped as **Unaccounted Loss** $= HHV_{fuel} - (\text{Useful Output} + \text{Calculated Losses})$.

> [!info] The engineer's response to each loss
> High $L_1$ → clean the air preheater/economizer to restore heat transfer. High $L_8$ → tune the pulverizer for a finer grind, improving combustion completeness in suspension. The indirect method's value is precisely that it points at a specific fix rather than just a number.

### 2.7 Steam nozzles

A nozzle is a duct of smoothly varying cross-section converting steam's enthalpy into kinetic energy; it sits immediately upstream of the turbine blades. **Convergent** nozzles (area decreases to the exit) suit smaller pressure drops; **convergent-divergent (De Laval)** nozzles (area decreases to a throat, then increases) accelerate flow to supersonic velocity.

**Exit velocity**, from the SFEE with negligible inlet KE:

$$h_1+\frac{V_1^2}{2}=h_2+\frac{V_2^2}{2} \quad\Longrightarrow\quad V_2=\sqrt{2000(h_1-h_2)+V_1^2}$$

If $V_1\approx 0$, this reduces to the commonly quoted shortcut $V_2 = 44.72\sqrt{\Delta h}$ (m/s, $\Delta h$ in kJ/kg).

> [!tip] Intuition
> A nozzle trades pressure for speed: it deliberately drops the steam's enthalpy and the "lost" enthalpy reappears as kinetic energy, so the steam leaves as a fast jet aimed at the turbine blades. The $44.72\sqrt{\Delta h}$ shortcut is worth committing to memory — it's just the full energy equation with a negligible inlet velocity, and the constant already folds in the kJ-to-m/s unit conversion. Bigger enthalpy drop → faster jet, but only as the square root, so doubling the drop only speeds the jet by about 40%.

**Nozzle efficiency** — actual enthalpy drop over the isentropic (ideal) enthalpy drop:

$$\eta_n = \frac{\text{Actual Enthalpy Drop}}{\text{Isentropic Enthalpy Drop}} = \frac{h_1-h_2{}'}{h_1-h_2}$$

**Mass flow rate (continuity):**

$$\dot m = \frac{A\cdot V}{v}$$

### 2.8 Steam prime movers — engines and turbines

**Steam engine terminology.** Single-acting (one working stroke per revolution, work done on one side of the piston) vs. double-acting (two working strokes per revolution). An engine indicator traces the actual $P$–$V$ diagram; a planimeter measures the enclosed area; a dynamometer measures torque; a tachometer measures speed.

**Volume displacement, $V_D$** (piston rod neglected):

$$V_D = 2\left[\frac{\pi D^2}{4}LN\right] = \frac{\pi D^2 LN}{2}$$

If the piston rod is considered (diameter $d$):

$$V_D = \left[\frac{\pi D^2}{4}LN\right] + \left[\frac{\pi}{4}(D^2-d^2)LN\right] = 2\left[\frac{\pi D^2}{4}LN\right]-\left(\frac{\pi d^2}{4}LN\right)$$

**Power and friction:**

$$P_{ind} = P_{mi}\cdot V_D \qquad P_b = P_{mb}\cdot V_D = \frac{2\pi TN}{60} \qquad P_f = P_{ind}-P_b$$

($P_{mi}$ = mean indicated pressure, $P_{mb}$ = brake mean effective pressure, $T$ = torque in kN·m.)

**Steam engine efficiencies:**

$$e_m=\frac{P_b}{P_{ind}} \qquad e_{ti}=\frac{P_{ind}}{m_s(h_1-h_{f2})}\quad e_{tb}=\frac{P_b}{m_s(h_1-h_{f2})}$$

$$e_{ei}=\frac{P_{ind}}{m_s(h_1-h_2)}\quad e_{eb}=\frac{P_b}{m_s(h_1-h_2)} \qquad e_{rc}=\frac{h_1-h_2}{h_1-h_{f2}}\ (\text{equivalent Rankine cycle efficiency})$$

**Willan's Line (steam consumption under throttling governing).** When power is varied by throttling alone, steam consumption varies linearly with load:

$$m_s = y = mx+b$$

with $m_s$ in kg/hr, $x$ = load (kW), $m$ = the line's slope, and $b$ = steam consumption at zero load (the no-load/idling steam rate).

> [!tip] Intuition
> Willan's Law is just "$y = mx + b$ in disguise" for a throttle-governed engine: steam used rises in a straight line with load. The useful part is the intercept $b$ — the steam the engine still eats at zero output, i.e. the cost of merely idling. Two test points (steam used at two known loads) fix the whole line, and then you can predict consumption at any other load.

**Turbine performance:**

$$W_{ti}=m_s(h_1-h_2)\ (\text{ideal work}) \qquad W_{ta}=m_s(h_1-h_{2a})\ \text{or}\ m_s(h_1-h_{2a})e_s\ (\text{actual, with stage efficiency }e_s)$$

$$P_t = m_s(h_1-h_2)e_t \qquad e_{gen}=\frac{\text{Generator Output}}{\text{Turbine Output}}$$

$$e_{tc}=\frac{\text{Generator Output}}{m_s(h_1-h_{f2})}=\frac{(h_1-h_2)e_t e_g}{h_1-h_{f2}}\ (\text{combined/overall thermal efficiency})$$

### 2.9 Condensers

Function: maintain vacuum at the turbine exhaust (raising turbine power output) and convert exhaust steam back to liquid for return to the boiler. Surface condensers keep steam and cooling water separated (pure condensate recovered); contact/jet condensers mix them directly.

**Heat balance** (heat absorbed by cooling water = heat rejected by condensing steam):

$$M_w c_{pw}(t_2-t_1) = m_s(h_s-h_f)$$

**Vacuum efficiency** — how close the condenser gets to the deepest vacuum physically possible at the steam's exhaust temperature. The deepest possible vacuum is reached when the condenser pressure falls all the way to the steam's saturation pressure, so that limit sits in the denominator and the actual vacuum sits on top:

$$e_v = \frac{P_{atm}-P_{total}}{P_{atm}-P_{sat}} = \frac{\text{actual vacuum}}{\text{maximum possible vacuum}}$$

(where $P_{atm}$ = barometric/atmospheric pressure, $P_{total}$ = measured total pressure inside the condenser, $P_{sat}$ = saturation pressure at the exhaust-steam temperature). Intuitively: a higher $e_v$ means the air-extraction and cooling systems are doing their job, letting the pressure drop nearly to the theoretical floor set by the steam's own temperature.

> [!warning] Correction applied to the lecture slide
> The Part 2 slide prints this formula with the numerator and denominator switched, as $e_v = \dfrac{P_{atm}-P_{sat}}{P_{atm}-P_{total}}$. That inverted form gives a value greater than 1 (since the actual condenser pressure $P_{total}$ is higher than $P_{sat}$, its vacuum term is the smaller of the two), which cannot be right for an efficiency. The corrected version above — actual vacuum over maximum possible vacuum — is the one to use, and it agrees with how the deck's own worked example actually computes the number.

### 2.10 Boiler feed pump — formulas

$$W_p = m(h_2-h_1) \qquad W_p = mv_1(P_2-P_1) \qquad W_{p,in}=\frac{\text{Pump Work}}{\text{Pump Efficiency}}=\frac{m(h_2-h_1)}{e_p}$$

($v_1$ = specific volume at inlet, $P_1$/$P_2$ = inlet/exit pressure.)

### 2.11 Draft and chimney performance

**Theoretical natural draft** (mm of water):

$$Z_w = 353\,H\left(\frac{1}{T_a}-\frac{1}{T_g}\right)$$

**Fan power:**

$$P_{fan}=\frac{Q\cdot\Delta P_{draft}}{\eta_{fan}}$$

**Chimney formulas:**

$$\rho_a=\frac{P}{R_aT_a}\ \text{(density of air)}\qquad \rho_g=\frac{P}{R_gT_g}\ \text{(density of flue gas)}\qquad h_w=(\rho_a-\rho_g)H\ \text{(draft head)}$$

$$Q_g = \frac{m_gR_gT_g}{P}\ \text{(volume flow rate of flue gas)} \qquad V_t=\sqrt{2g\left(\frac{h_w}{\rho_g}\right)}\ \text{(theoretical velocity)}$$

$$V_a = (0.30\text{ to }0.50)\times V_t\ \text{(actual velocity, 30–50\% of theoretical)}$$

$$Q_g=\left(\frac{\pi D^2}{4}\right)V_a \;\Longrightarrow\; D=\sqrt{\frac{4Q_g}{\pi V_a}}\ \text{(chimney diameter — for a tapering stack, use the smallest diameter, at the top)}$$

### Formula reference — Lesson 2

> [!info]- Click to expand: full Lesson 2 formula set
> **Boiler performance**
> $$Q_A=m_fQ_h\qquad HS=\tfrac12A_1+A_2+\tfrac23A_3-A_4$$
> $$\text{Rated BoHP}=\frac{HS}{0.91\text{ or }1.1}\qquad \text{Developed BoHP}=\frac{\dot m_s(h_s-h_f)}{35{,}322}\qquad \%\text{Rating}=\frac{\text{Developed}}{\text{Rated}}$$
> $$FE=\frac{h_s-h_f}{2257}\qquad \text{Equiv. Evap.}=\dot m_s\cdot FE\qquad \eta_{BO}=\frac{\dot m_s(h_s-h_f)}{\dot m_fQ_h}$$
> **Energy audit**
> $$\eta_{direct}=\frac{\dot m_s(h_s-h_f)}{\dot m_f\,GCV}\times100\qquad \eta_{indirect}=100-\sum_{i=1}^{8}L_i$$
> ($L_1$–$L_8$: see §2.6 for each expression.)
> **Nozzles**
> $$V_2=\sqrt{2000(h_1-h_2)+V_1^2}\qquad \eta_n=\frac{h_1-h_2{}'}{h_1-h_2}\qquad \dot m=\frac{AV}{v}$$
> **Steam engine**
> $$V_D=\frac{\pi D^2LN}{2}\qquad P_{ind}=P_{mi}V_D\qquad P_b=P_{mb}V_D=\frac{2\pi TN}{60}\qquad P_f=P_{ind}-P_b$$
> $$e_m=\frac{P_b}{P_{ind}}\qquad e_{ti},e_{tb}=\frac{P_{ind},P_b}{m_s(h_1-h_{f2})}\qquad e_{ei},e_{eb}=\frac{P_{ind},P_b}{m_s(h_1-h_2)}\qquad e_{rc}=\frac{h_1-h_2}{h_1-h_{f2}}$$
> **Willan's Law:** $m_s=mx+b$
> **Turbine:** $W_{ti}=m_s(h_1-h_2)$; $P_t=m_s(h_1-h_2)e_t$; $e_{tc}=\frac{(h_1-h_2)e_te_g}{h_1-h_{f2}}$
> **Condenser:** $M_wc_{pw}(t_2-t_1)=m_s(h_s-h_f)$; $e_v=\dfrac{P_{atm}-P_{total}}{P_{atm}-P_{sat}}$ (actual vacuum ÷ max possible vacuum — slide's numerator/denominator were swapped, corrected here)
> **BFP:** $W_p=m(h_2-h_1)=mv_1(P_2-P_1)$
> **Draft/chimney:** $Z_w=353H\left(\frac1{T_a}-\frac1{T_g}\right)$; $\rho=\frac{P}{RT}$; $h_w=(\rho_a-\rho_g)H$; $D=\sqrt{\dfrac{4Q_g}{\pi V_a}}$

---

## Lesson 3 — Variable Load Problems

### 3.1 Why load varies, and why it matters

A power station's load is never constant — it tracks the uncertain, uncoordinated demands of many separate consumers. Two consequences follow directly:

1. **Additional equipment is needed.** Rising demand must be matched by increased coal, air, and water flow into the boiler, which requires the plant to carry more equipment than its average load alone would justify.
2. **Production cost rises.** A single alternator runs most efficiently near rated capacity, so it performs poorly at light load. Real plants therefore install several alternators of different capacities so most units can run near full load — at the cost of higher per-kW investment and floor area.

### 3.2 Load curves

- **Daily load curve** — hourly load over 24 hours, plotted against time.
- **Monthly load curve** — built from a month's daily curves, averaged; used to set energy rates.
- **Yearly load curve** — built from a year's monthly curves; used to determine the annual load factor.

A daily load curve gives, directly: the load's variation through the day; the units generated that day (the area under the curve); the day's maximum demand (the curve's peak); the average load (area ÷ total hours); the load factor (area under curve ÷ area of the bounding rectangle); guidance for sizing and selecting generating units; and the basis for the plant's operation schedule.

**Load duration curve.** The same data as the load curve, but with load values re-ordered from largest to smallest rather than chronologically — maximum load at the left, decreasing to the right. Areas under the two curves are equal (both represent total energy), but the load duration curve presents the data more usefully: it shows directly how many hours a given load level was equaled or exceeded, and it extends naturally to a full year (0 to 8760 hours) as the *annual load duration curve*.

> [!tip] Intuition
> A load curve answers "what was the load *at 3 p.m.*?"; a load duration curve answers "how many hours all day was the load *above 40 MW*?" — same data, just sorted tallest-to-shortest instead of by clock time. Sorting throws away *when* but makes *how long* jump out, which is exactly what you need for sizing base-load vs. peak-load units. The two curves enclose the same area because you only rearranged the bars, you didn't add or remove any energy.

### 3.3 Terms and factors

| # | Term | Formula | Notes |
|---|---|---|---|
| 1 | **Connected Load** | sum of continuous ratings of all connected equipment | — |
| 2 | **Maximum Demand** | greatest load during the period | — |
| 3 | **Demand Factor** | $\dfrac{\text{Maximum Demand}}{\text{Connected Load}}$ | always $<1$; max demand is generally less than connected load |
| 4 | **Average Load** | $\dfrac{\text{kW-hr energy}}{\text{number of hours}}$ | — |
| 5 | **Load Factor** | $\dfrac{\text{Average Load}}{\text{Peak (Maximum Demand)}}$ | always $<1$; higher load factor → lower cost per unit generated |
| 6 | **Diversity Factor** | $\dfrac{\text{Sum of Individual Maximum Demands}}{\text{Maximum Simultaneous Demand}}$ | always $>1$; higher diversity → lower required plant capacity |
| 7 | **Plant Capacity Factor** | $\dfrac{\text{Actual Energy Produced}}{\text{Max. Possible Energy for the Period}}$ | indicates reserve capacity |
| 7a | **Annual Plant Capacity Factor** | $\dfrac{\text{Annual kW-hr}}{\text{kW Plant Capacity}\times8760}$ | annual form |
| 8 | **Plant Use Factor** | $\dfrac{\text{Annual kW-hr}}{\text{kW Plant Capacity}\times\text{no. of operating hours}}$ | also called Output Factor |
| 9 | **Utilization Factor** | $\dfrac{\text{Maximum Demand of System}}{\text{Rated Capacity of System}}$ | — |
| 10 | **Operation Factor** | $\dfrac{\text{Duration of Actual Service}}{\text{Total Duration of Period Considered}}$ | — |
| 11 | **Plant Factor** | $\dfrac{\text{Average Load}}{\text{Rating of Equipment Supply}}$ | — |
| 12 | **Reserve Over Peak** | $\text{Plant Capacity} - \text{Peak Load}$ | — |

> [!tip] Intuition — telling the three headline factors apart
> These get mixed up constantly, so anchor each to a plain-English question and a direction:
> - **Demand factor** ($<1$): "Of everything plugged in, how much runs at once?" Not every appliance is ever on together, so peak demand is a *fraction* of connected load.
> - **Load factor** ($<1$): "How steady is my demand?" Average over peak — a flat, boring load profile scores high (good, cheaper per unit); a spiky one scores low.
> - **Diversity factor** ($>1$): "Do everyone's peaks miss each other?" Sum of individual peaks over the system's simultaneous peak — because people peak at different times, the sum overshoots the true combined peak, so the ratio exceeds 1.
>
> Quick memory tape: demand and load factors are *fractions of one system* (always $<1$); diversity is a *comparison across many customers* (always $>1$). Higher load factor and higher diversity both mean cheaper power, because both let you build less plant for the same service.

**Qualitative terms** (definitions, no formula):

- **Dump Power** — hydropower in excess of load requirements, available from surplus water.
- **Firm Power** — power guaranteed available even under emergency conditions.
- **Prime Power** — the maximum power (chemical, mechanical, hydraulic) constantly available for conversion to electric power.
- **Cold Reserve** — reserve capacity available for service but *not* currently in operation.
- **Hot Reserve** — reserve capacity currently in operation but not yet in service (i.e., not carrying load).
- **Reserve Equipment** — installed capacity beyond what's needed for peak load; if not operating, also called standby equipment.
- **Spinning Reserve** — reserve capacity connected to the bus and ready to take load immediately.
- **System Reserve** — capacity, in equipment and conductors, installed beyond what's needed to carry peak load.
- **Run-off-river Station** — a hydro station using stream flow directly, without storage.
- **Spare Equipment** — equipment (complete or in parts) on hand for repair or replacement.
- **Generating Station Auxiliary Power** — power required to run the plant's own equipment.
- **House Turbine** — a turbine installed specifically to provide auxiliary power.
- **Base-load Power Plants** — steam, hydroelectric, geothermal, wind, solar, run-off-river (unvarying output, efficient continuous operation).
- **Peak-load Power Plants** — diesel-electric, gas turbine, pumped storage, hydroelectric (fast response, used for short peaks).

> [!tip] Intuition — the reserve zoo
> The reserve terms sound alike but split on two yes/no questions: *is it running?* and *is it carrying load?* **Cold reserve** = not running (a spare sitting idle). **Hot reserve** = running but not yet carrying load (warmed up, idling, ready). **Spinning reserve** = running, synchronized to the bus, and able to grab load the instant it's needed (the fastest responder). Think cold → warm → spinning as increasing readiness. Separately, base-load plants are the *efficient marathoners* you run flat-out all day, and peak-load plants are the *quick sprinters* (diesel, gas turbine) you fire up only for short spikes — which is exactly why Lesson 4's diesel plant is classified as a peaking plant.

### 3.4 Types of load

1. **Domestic** — lights, fans, refrigerators, heaters, small pump motors; occurs for only some hours of the day, so load factor is low (10–12%).
2. **Commercial** — shop and restaurant lighting/appliances; more hours per day than domestic; seasonal variation from AC/heating use.
3. **Industrial** — small-scale (up to 25 kW), medium-scale (25–100 kW), large-scale (above 500 kW); generally not weather-dependent.
4. **Municipal** — street lighting (essentially constant through the night) and water supply/drainage pumping (often shifted to off-peak, i.e. night, hours to improve system load factor).
5. **Irrigation** — pump motors for field water supply, typically supplied for 12 hours during the night.
6. **Traction** — trams, trolley buses, railways; wide variation, peaking during the morning and evening commute.

**Typical demand factors** (reference table): residence lighting 0.50–1.00 depending on connected load; commercial lighting 0.50–0.70 by occupancy type; general power service 0.50–0.75 by HP range.

**Typical diversity factors**: between consumers 1.5–4 (highest for residential lighting); between transformers ≈1.3; between feeders ≈1.2; between substations ≈1.1 — diversity factor decreases the closer the measurement point sits to the power-plant end of the system, since individual consumer variations wash out with aggregation.

### 3.5 Base load, peak load, and meeting the load

- **Base load** — the unvarying load present almost the whole day.
- **Peak load** — the maximum load over and above the base load, for a stated period.

The economical approach is to interconnect two (or more) stations: the more efficient plant supplies the base load (baseload station), while the less efficient plant covers peak demand (peak-load station). There's no universal rule for which plant plays which role — both hydro and steam stations, for instance, can serve either purpose depending on the situation.

### 3.6 Selecting the number and size of units

1. Units should approximately fit the annual load curve.
2. Prefer units of different capacities over identical units — identical units are cheaper but often don't fit the load requirement well.
3. Total plant capacity should exceed maximum demand by 15–20% to allow for future growth.
4. Keep a spare generating unit for repairs/overhaul.
5. Avoid the temptation to use many small units purely to fit the load curve precisely — investment cost per kW rises as unit size falls.

**Planning parameters:** (1) total power output to install — first demand estimate, anticipated growth, required reserve; (2) size of generating units — 24-hour load variation across seasons and day types, total grid-connected capacity, minimum start-up/shutdown periods, maintenance program, efficiency vs. unit size, and price/space per kW vs. unit size.

### 3.7 Interconnected grid systems

Connecting several generating stations in parallel yields:

1. **Exchange of peak loads** — a station whose peak exceeds its own rated capacity can share the excess with interconnected stations.
2. **Use of older plants** — obsolete/inefficient plants, inadequate alone, can still carry short peak durations when interconnected.
3. **Economical operation** — efficient stations run continuously at high load factor; less efficient ones only cover peak hours.
4. **Increased diversity factor** — different stations' load curves rarely peak together, reducing the system's overall maximum demand relative to the sum of individual maxima.
5. **Reduced reserve capacity** — the system-wide reserve needed is smaller than the sum of each station's individual reserve requirement.
6. **Increased reliability** — a breakdown at one station doesn't interrupt supply, since other stations remain available.

### Formula reference — Lesson 3

> [!info]- Click to expand: full Lesson 3 formula set
> $$\text{Demand Factor}=\frac{\text{Max. Demand}}{\text{Connected Load}}\qquad \text{Average Load}=\frac{\text{kW-hr}}{\text{hours}}$$
> $$\text{Load Factor}=\frac{\text{Average Load}}{\text{Peak Load}}\qquad \text{Diversity Factor}=\frac{\sum\text{Individual Max. Demands}}{\text{Max. Simultaneous Demand}}$$
> $$\text{Plant Capacity Factor}=\frac{\text{Actual Energy}}{\text{Max. Possible Energy}}\qquad \text{Annual PCF}=\frac{\text{Annual kW-hr}}{\text{kW Capacity}\times8760}$$
> $$\text{Plant Use Factor}=\frac{\text{Annual kW-hr}}{\text{kW Capacity}\times\text{hrs. operated}}\qquad \text{Utilization Factor}=\frac{\text{Max. Demand}}{\text{Rated Capacity}}$$
> $$\text{Operation Factor}=\frac{\text{Actual Service Duration}}{\text{Total Period Duration}}\qquad \text{Plant Factor}=\frac{\text{Average Load}}{\text{Rating of Equipment}}$$
> $$\text{Reserve Over Peak}=\text{Plant Capacity}-\text{Peak Load}$$

### Practice problem set — Lesson 3 (statements only; solve separately)

1. Max demand 100 MW, annual load factor 40% → total annual energy generated.
2. Connected load 43 MW, max demand 20 MW, 61.5×10⁶ units/annum → demand factor, load factor.
3. 100 MW station: 100 MW for 2 hr, 50 MW for 6 hr, shut down the rest of each day, plus 45 days/yr maintenance → annual load factor.
4. Maximum demand for a multi-class consumer group given connected load, demand factor, group diversity factor, and peak diversity factor per class (13 classes tabulated).
5. Plant with 48.5% use factor and 42.4% capacity factor → hours operated during the year.
6. Daily load cycle table (6 intervals) → draw load curve; find max demand, units/day, average load, load factor.
7. Domestic/commercial/industrial loads with individual diversity and demand factors, overall system diversity 1.35 → max demand and connected load per type.
8. Four regions with peak loads 10, 5, 8, 7 MW; station diversity factor 1.5; annual load factor 60% → max demand, annual energy, suggested installed capacity/unit count.
9. Max demand 15,000 kW, annual load factor 50%, plant capacity factor 40% → reserve capacity.
10. Piecewise-linear daily load curve (10 points) → chronological curve; unit selection (10/20/30/40/50 MW, max 3 units) for best efficiency and capacity factor; utilization factor.

---

## Lesson 4 — Diesel Power Plant

### 4.1 Working principle

A diesel power plant uses a diesel (compression-ignition) engine as prime mover. It's not favored for large-scale generation — diesel fuel cost is high — but it excels where small-scale, quick-response, or off-grid power is needed. It runs on the **Diesel cycle** (the constant-pressure cycle), in either two-stroke or four-stroke form, burning diesel or light/heavy fuel oil.

Cycle description: air is admitted and compressed; diesel is injected near top dead center; the heat of compression ignites the fuel without a spark; the burning gas expands at essentially constant pressure, pushing the piston and rotating a flywheel; the engine is directly coupled to the generator; exhaust gas vents through a silencer.

Four-stroke breakdown: **Intake** (intake valve open, air only) → **Compression** (both valves closed, piston rises) → **Power** (fuel injected near TDC, constant-pressure combustion drives the piston down) → **Exhaust** (exhaust valve open, piston rises to push burnt gas out).

Energy conversion chain: Diesel (chemical/heat energy) → Diesel Engine (mechanical energy) → Generator (electrical energy).

### 4.2 Major components

| Component | Function |
|---|---|
| **A. Diesel Engine** | The compression-ignition prime mover itself (2-stroke or 4-stroke). |
| **B. Starting System** | Brings the engine from standstill to firing speed via compressed air, self-starters, or auxiliary motors/batteries. |
| **C. Fuel Supply System** | Storage tank → transfer pump → day tank → filter → fuel injection pump → injectors. |
| **D. Air Intake System** | Air filters, air tank, compressor, connecting pipes — supplies combustion air. |
| **E. Exhaust System** | Silencers and ducts; vents combustion products while suppressing noise. |
| **F. Cooling System** | Coolant pumps, cooling towers/spray ponds, water treatment; keeps cylinder temperature within safe limits (small engines: air-cooled; large stationary engines: water-cooled). |
| **G. Lubricating System** | Oil pumps, tanks, filters, coolers, purifiers; reduces friction and wear on moving parts. |

**Advantages:** simple layout; can be sited near the load center; quick start and fast pickup; easy fuel handling with no ash-disposal problem; small footprint; low cooling-water requirement; higher overall efficiency than steam plants at this scale; handles varying load well; simple operation with a small crew.

**Disadvantages:** capacity limited to roughly 50 MW; diesel fuel costs much more than coal; high maintenance/lubrication cost; noise; shorter service life than thermal plants; poor tolerance for sustained overload (unlike a steam turbine, which can sustain roughly 25% overload continuously).

**Applications:** standby power for theaters, buildings, industry during outages; portable/relocatable use; emergency supply; short-duration peak-load coverage; remote-area supply; areas with inherently low load factor.

### 4.3 Performance formulas

**Energy Chargeable (fuel energy input):**

$$E_c = Q_A = m_f Q_h$$

**Higher heating value $Q_h$**, by three alternative empirical routes:

*ASME formula*, using API gravity:

$$Q_h = 41{,}130 + 139.6(°API)\ \ \text{kJ/kg} \qquad °API = \frac{141.5}{SG\ \text{at }15.6°C} - 131.5$$

with the temperature-correction for specific gravity:

$$SG_t = SG_{\text{at }15.6°C}\left[1-0.0007(t-15.6)\right]$$

*Bureau of Standards formula*, using specific gravity directly:

$$Q_h = 51{,}716 + 8793.8(SG)^2\ \ \text{kJ/kg}$$

*Hydrocarbon-composition formula* ($C_nH_m$):

$$Q_h = 13{,}500\,C + 60{,}890\,H\ \ \text{BTU/lb} \qquad C=\frac{12n}{12n+m}\qquad H=\frac{m}{12n+m}$$

**Net (lower) calorific value** — subtracts the latent heat lost because water formed in combustion is vaporized rather than recovered:

$$NCV = GCV - Q_L \qquad Q_L = h_{fg}(9H_2)\ \text{, with } h_{fg}=2442.3\ \text{kJ/kg at }25°C,\ H_2 = 0.26-0.15\,SG$$

$$\Longrightarrow\quad Q_L = 2442.3\left[9(0.26-0.15\,SG)\right]\ \text{kJ/kg}$$

> [!tip] Intuition
> Don't be intimidated by the four $Q_h$ formulas — they're just different ways to *guess a fuel's heating value from something easy to measure*. If you know API gravity, use ASME; if you know specific gravity, use Bureau of Standards; if you know the chemical formula, use the carbon/hydrogen split. They're empirical shortcuts, not physics you derive. The NCV vs. GCV distinction is the one concept that matters: burning hydrogen makes water, and if that water leaves as vapor it carries away its latent heat, which you'll never get back — so **net** calorific value is the **gross** value *minus* that unrecoverable latent heat ($Q_L$). Use GCV/HHV for boiler-style accounting, NCV/LHV when the exhaust water genuinely leaves as steam.

**Air-fuel ratio and air mass:**

$$\frac{A}{F}=\frac{m_a}{m_f}\qquad m_a=\frac{PV}{RT}\ \text{(ideal-gas mass of intake air)}$$

**Volume displacement:**

$$\text{2-stroke: } V_D = \frac{\pi}{4}D^2LNc \qquad \text{4-stroke: } V_D = \frac{\pi}{4}D^2L\frac{N}{2}c$$

(D = bore, L = stroke, N = speed in rps, c = number of cylinders; the 4-stroke value is halved because only every other revolution is a power stroke.)

**Piston speed:**

$$PS = 2LN$$

**Indicated Mean Effective Pressure**, from an indicator-diagram reading:

$$IMEP = \frac{A}{L}\,K$$

(A = average diagram area for both sides of the piston, L = diagram length, K = spring-scale constant, kPa/m or psi/in.)

**Indicated Power, Brake Power, Friction Power:**

$$IP = IMEP\times V_D$$

$$BP = BMEP\times V_D\ (\text{kW}) \qquad BP = 2\pi TN\ (\text{kW}) \qquad BP=\frac{2\pi TN}{33{,}000}\ (\text{Hp})$$

$$FP = IP - BP$$

> [!tip] Intuition — the power ladder
> Follow the energy downhill and every diesel quantity lines up: fuel chemical energy → **IP** (indicated, what the burning gas develops *inside* the cylinder) → minus friction → **BP** (brake, what actually reaches the *shaft*) → times generator efficiency → **EP** (electrical, what leaves the *terminals*). Friction power is simply the toll taken between cylinder and shaft, $FP = IP - BP$. Keep this ladder in mind and the whole formula sheet decodes itself: mechanical efficiency is one rung down ($BP/IP$), generator efficiency the next rung ($EP/BP$), and the three thermal efficiencies are each rung measured against the *same* fuel energy at the top.

**Efficiencies:**

$$e_m=\frac{BP}{IP}\ (\text{mechanical}) \qquad e_g=\frac{EP}{BP}\ (\text{generator})$$

$$e_{ti}=\frac{IP}{m_fQ_h}\ (\text{indicated thermal}) \qquad e_{tb}=\frac{BP}{m_fQ_h}\ (\text{brake thermal}) \qquad e_{tc}=\frac{EP}{m_fQ_h}\ (\text{combined/overall thermal})$$

**Volumetric efficiency (air-breathing capacity):**

$$e_v = \frac{V_a}{V_D} \qquad \text{or equivalently} \qquad e_v = 1+c-\frac{V_1}{V_2}$$

(c = clearance volume fraction, $V_1/V_2$ = compression ratio; $V_a = \dfrac{m_aRT}{P}$.)

**Specific fuel consumption**, at each power stage:

$$ISFC=\frac{m_f\times3600}{IP}\qquad BSFC=\frac{m_f\times3600}{BP}\qquad CSFC=\frac{m_f\times3600}{EP}\quad\left[\frac{\text{kg}}{\text{kW-hr}}\right]$$

**Heat rate**, at each power stage:

$$IHR=\frac{m_f\times3600\times Q_h}{IP}\qquad EHR=\frac{m_f\times3600\times Q_h}{BP}\qquad EGHR=\frac{m_f\times3600\times Q_h}{EP}\quad\left[\frac{\text{kJ}}{\text{kW-hr}}\right]$$

> [!tip] Intuition — don't memorize twelve formulas, memorize two patterns
> Specific fuel consumption and heat rate are the *same idea twice*: "how much fuel per unit of output." SFC counts the fuel by *mass* ($m_f \times 3600$ over the power), heat rate counts the very same fuel by its *energy* (multiply the mass version by $Q_h$). Then each just gets divided by whichever rung of the power ladder you care about — IP, BP, or EP. So the whole block is really: {mass or energy} × {÷ IP, ÷ BP, or ÷ EP}. The $3600$ is only there to turn per-second into per-hour. Lower is better for all of them.

**Generator speed** (synchronous speed for a given pole count and grid frequency):

$$N=\frac{120f}{P}$$

**Mass balance across the engine:**

$$m_a+m_f=m_g$$

**Cooling loss:**

$$\text{Cooling Loss} = m_wC_p(t_2-t_1)$$

**Typical heat balance** (where the 100% fuel heat input ends up): useful output (brake power) 34%; cooling loss 30%; exhaust loss 26%; friction/radiation/other 10%.

### 4.4 Altitude and non-standard-condition corrections

**Engine constants at elevation** — these do *not* change with altitude:

$$FP_1=FP_2 \qquad m_{f1}=m_{f2} \qquad V_{a1}=V_{a2} \qquad \frac{IP_1}{IP_2}=\frac{\rho_1}{\rho_2}$$

(Indicated power scales directly with air density; friction power, fuel consumption, and required air volume are treated as constant between the two conditions.)

**Correction factors**, sea level (subscript $s$) to elevation (subscript $e$), using temperature drop of 3.6 °F and pressure drop of 1 inHg per 1000 ft of elevation ($h$ in ft):

*Temperature effect alone:*

$$P_e = P_s\sqrt{\frac{T}{520}}\qquad T = 520-\frac{3.6h}{1000}$$

*Pressure effect alone:*

$$P_e = P_s\left(\frac{B}{29.92}\right)\qquad B = 29.92-\frac{h}{1000}$$

*Combined pressure and temperature:*

$$P_e = P_s\left(\frac{B}{29.92}\right)\sqrt{\frac{T}{520}}$$

> [!tip] Intuition
> An engine breathes air, and thinner air means less oxygen per stroke, so it makes less power up a mountain — that's the whole story of derating. What *doesn't* change is telling: friction, fuel injected per stroke, and the volume of air swallowed stay put; only the air's *density* drops, and indicated power tracks density directly ($IP_1/IP_2 = \rho_1/\rho_2$). The correction factors are just density written two ways — through falling pressure ($B/29.92$) and through changing temperature ($\sqrt{T/520}$) — multiplied together when both matter. The reference numbers ($29.92$ inHg and $520$°R) are simply sea-level standard conditions.

Boiler heat balance, equating heat given up by cooling exhaust gas to heat absorbed raising steam:

$$m_gC_{pg}(t_1-t_2) = m_s(h_s-h_f)$$

($C_{pg}$ = specific heat of the gas, $m_g$ = mass flow of exhaust gas, $t_1,t_2$ = gas inlet/exit temperature, $m_s$ = steam mass flow, $h_s,h_f$ = enthalpy of steam produced and of the feedwater.)

### Formula reference — Lesson 4

> [!info]- Click to expand: full Lesson 4 formula set
> $$E_c=m_fQ_h\qquad Q_h^{ASME}=41{,}130+139.6(°API)\qquad Q_h^{BoS}=51{,}716+8793.8(SG)^2\qquad Q_h^{HC}=13{,}500C+60{,}890H$$
> $$NCV=GCV-Q_L\qquad Q_L=2442.3[9(0.26-0.15\,SG)]\qquad \frac{A}{F}=\frac{m_a}{m_f}\qquad m_a=\frac{PV}{RT}$$
> $$V_D^{2\text{-stroke}}=\frac{\pi}{4}D^2LNc\qquad V_D^{4\text{-stroke}}=\frac{\pi}{4}D^2L\frac{N}{2}c\qquad PS=2LN$$
> $$IMEP=\frac{AL}{K}\qquad IP=IMEP\cdot V_D\qquad BP=BMEP\cdot V_D=2\pi TN=\frac{2\pi TN}{33{,}000}(\text{Hp})\qquad FP=IP-BP$$
> $$e_m=\frac{BP}{IP}\quad e_g=\frac{EP}{BP}\quad e_{ti}=\frac{IP}{m_fQ_h}\quad e_{tb}=\frac{BP}{m_fQ_h}\quad e_{tc}=\frac{EP}{m_fQ_h}\quad e_v=\frac{V_a}{V_D}=1+c-\frac{V_1}{V_2}$$
> $$ISFC,BSFC,CSFC=\frac{m_f\times3600}{IP,BP,EP}\qquad IHR,EHR,EGHR=\frac{m_f\times3600\times Q_h}{IP,BP,EP}\qquad N=\frac{120f}{P}$$
> $$m_a+m_f=m_g\qquad \text{Cooling Loss}=m_wC_p(t_2-t_1)$$
> $$\frac{IP_1}{IP_2}=\frac{\rho_1}{\rho_2}\qquad P_e=P_s\sqrt{\frac{T}{520}}\qquad P_e=P_s\left(\frac{B}{29.92}\right)\qquad P_e=P_s\left(\frac{B}{29.92}\right)\sqrt{\frac{T}{520}}$$
> $$m_gC_{pg}(t_1-t_2)=m_s(h_s-h_f)$$

### Sample problem set — Lesson 4 (statements only; solve separately)

*Performance-analysis deck (10 problems + 1 bonus):* (1) brake thermal efficiency, (2) BMEP, (3) electrical power output, (4) generator synchronous speed, (5) brake power at non-standard conditions, (6) fuel economy at elevation, (7) waste heat recovery boiler, (8) altitude power derating, (9) marine diesel engine metrics, (10) air-fuel ratio and power, (bonus) ideal Diesel cycle with variable specific heats.

*Problem-solving deck (10 problems):*
1. Engine develops 154 BHP for 30 min, consumes 15.34 kg fuel, SG = 0.905 → thermal efficiency on BHP and $Q_h$ basis.
2. 39.37 cm × 55.88 cm, 327 rpm, 16-cylinder 4-cycle engine driving a 3125 kVA (0.80 pf) generator + 30 kW exciter, generator efficiency 92% → BMEP at rated load.
3. 4-cylinder 4-cycle gas engine, 10.16 cm × 15.24 cm, 900 rpm, $e_m=86\%$, IMEP = 7.73 kg/cm² → kW output of a 90%-efficient generator.
4. 30-pole engine-generator, 3-phase 60-cycle, 600 V, rated 400 kW, 40.64 cm × 50.8 cm → BMEP at 360 A line current, 0.8 pf.
5. 500 kW diesel engine at 101.3 kPa/27 °C (Manila) moved to 93 kPa/23 °C (Baguio), $e_m=85\%$ → new brake power.
6. Full-throttle engine at 101.325 kPa/27 °C: BP = 275 kW, BSFC = 0.25 kg/kWhr, A/F = 22, $e_m=88\%$ → BSFC at 84.5 kPa/15.5 °C.
7. Waste-heat boiler: 10 kg/s of 950 °C exhaust gas ($C_p=1.0$) cooled to 250 °C, feeding steam at 5 MPa dry saturated from 95 °C feedwater → steam produced per hour.
8. 2.5 MW diesel engine at 1981.2 m altitude, pressure and temperature both considered → developed power.
9. Six-cylinder 2-stroke marine diesel, 100 mm bore × 120 mm stroke, 200 BHP at 2000 rpm, 100 kg fuel/hr, IHP = 240 → torque, mechanical efficiency, indicated specific fuel consumption.
10. Diesel engine: 200 Hp friction loss, 1000 BHP delivered, air consumption 90 kg/min, A/F = 15:1 → IHP, mechanical efficiency, specific fuel consumption.

---

## Cross-lesson notes

### Known errors / discrepancies register

> [!warning] Condenser vacuum efficiency (Lesson 2, Part 2)
> The Part 2 slide prints vacuum efficiency with numerator and denominator swapped: $e_v=\dfrac{P_{atm}-P_{sat}}{P_{atm}-P_{total}}$. The correct form is actual vacuum over maximum possible vacuum, $e_v=\dfrac{P_{atm}-P_{total}}{P_{atm}-P_{sat}}$ (see §2.9). The inverted slide version returns a value above 1, which cannot be an efficiency.

### Where the formula families overlap across lessons

- **Efficiency ratios repeat in the same shape** across Lessons 2 and 4: mechanical efficiency ($P_b/P_{ind}$ for the steam engine, $BP/IP$ for the diesel engine), thermal efficiency at indicated/brake/combined stages, and specific-fuel/heat-rate triples (indicated → brake → combined). Recognizing this shared skeleton — "raw internal quantity, over shaft quantity, over final electrical quantity" — is faster than memorizing each course's variable names separately.
- **Mean effective pressure** plays the same structural role in both the steam engine ($P_{mi}$, $P_{mb}$) and the diesel engine ($IMEP$, $BMEP$): an average pressure, read off an indicator diagram, multiplied by the volume swept per unit time to yield a power.
- **Energy-balance bookkeeping** (mass in = mass out; heat given up by one stream = heat absorbed by another) is the same governing idea behind the boiler's direct-method efficiency check (Lesson 2), the condenser heat balance (Lesson 2), and the diesel exhaust HRSG heat balance (Lesson 4) — only the streams and property tables differ.
