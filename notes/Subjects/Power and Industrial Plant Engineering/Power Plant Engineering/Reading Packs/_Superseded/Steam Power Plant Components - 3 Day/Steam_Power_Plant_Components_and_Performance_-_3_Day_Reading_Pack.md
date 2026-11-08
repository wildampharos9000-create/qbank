---
type: reading-pack
area: Power Plant Engineering
topic: Steam Power Plant Components
subtopic:
  - Steam nozzles
  - Steam engines
  - Turbines
  - Condensers
  - Feed pump
  - Draught system
  - Boiler performance
source: Mallare, 02_Steam Power Plant v1.1 (60 slides) and 02.5_Steam Power Plant Cont. v1.1 (75 slides)
days: 3
status: unread
board-subject: PIPE
figures: relative-images-folder
supersedes: 4-Day Reading Pack
---

# Steam Power Plant Components and Performance: A Three-Day Reading Pack

> [!info] Revision note — how this pack differs from the four-day version
> This is a rebuild, not a light edit. The original four-day pack covered only `02_Steam Power Plant_v1.1.pdf` (60 slides) — the system overview, the six major components described qualitatively, and the boiler's own performance metrics. That deck ends on a slide promising a continuation on "Steam Turbine/Engine, Condenser, Feedwater Pump & Draft System." That continuation has now arrived, as `02.5_Steam Power Plant Cont. v1.1.pdf` (75 slides) — the quantitative performance analysis for exactly those five pieces of hardware, opening with a sixth topic, steam nozzles, that the first deck never touched at all. This pack merges both decks into one sequence and compresses four days into three, on the reasoning that Day 1 of the old pack (the plant as a system) and Day 2 (auxiliary equipment, described qualitatively) are close enough in kind — concept-and-definition material, not yet computational — to sit together as a single day without crowding it. Nothing from the four-day pack has been cut to make room; every worked example, formula, and teaching note it contained is still here, renumbered into the new structure, alongside everything the continuation deck adds.

**Sources extracted.**
- `02_Steam Power Plant_v1.1.pdf` (60 slides) — the system overview and component deck. Cited below as **Deck 1**.
- `02.5_Steam Power Plant Cont. v1.1.pdf` (75 slides) — the performance-analysis continuation. Cited below as **Deck 2**.

Both by Engr. Darren Efren D.C. Mallare, RMP.

**What this document is.** Every technical statement, formula, and worked example from both decks, transcribed in full and reorganized into a three-day sequence, with teaching notes written around it. Where a formula in a source deck was rendered as a broken glyph or an image the extractor could not read as text, it has been re-typeset in LaTeX by hand against the visible slide. Where a number rests on an unstated assumption, or where the two decks state a rule two different ways, that is flagged in a note rather than silently resolved. One such conflict turned up directly — Deck 2's condenser vacuum-efficiency formula, as printed on its own concept slide, does not match how the deck's own worked example computes the same quantity two slides later. Section 2.5.2 below gives both, explains the discrepancy, and says which one to trust and why.

**How to read a day.** Each day has three parts:

1. **What this day is for**: the specific competence being built, and why it comes where it does.
2. **The teaching**: the physics and the reasoning, written to be read once slowly.
3. **Source material and worked problems**: the extracted slide content, marked with its deck and slide number, followed by full solutions where the deck provides them.

**No accompanying answer key.** Both source decks carry their own worked examples — four in Deck 1 (numbered here as Examples 1–4, in Day 3) and eleven in Deck 2 (nine full practice-problem-and-solution pairs plus two shorter ones, spread through Day 2). Those are the primary drills, and every one of them is reproduced here in full, closed-book-then-check style. **ME 414 Problem Set `#2`** is a separate assignment built on top of this material, not reproduced or solved anywhere in this pack — see the readiness map in Appendix D for exactly which section of which day prepares each of its five problems, without giving away the numbers.

---

## The three-day map

| Day | Competence being built | Source |
|---|---|---|
| 1 | The plant as a system: four circuits, six components, described qualitatively | Deck 1, slides 2–3, 5–23 |
| 2 | Component performance analysis: nozzles, engines, turbines, condensers, the feed pump, the draught system — the computational toolkit for every piece of hardware between the boiler and the stack | Deck 2, slides 2–73 |
| 3 | Boiler performance metrics and ratings, and the full eight-loss energy-balance audit | Deck 1, slides 25–30, 32–59 |

Slides not reproduced: in Deck 1, slides 1, 4, 10, 18, 20, 24, 31 are section-divider or title slides carrying no technical content beyond a heading, and slide 60 is the deck's own closing slide. In Deck 2, slide 1 is the title slide, slides 3, 11, 44, 55, 60 are section dividers, and slides 74–75 are the closing "Conclusion & Review" and "Questions?" slides. None of these carry content beyond a heading or a closing remark, and none are reproduced as separate entries, though the section-divider slides are still cited as the boundary markers they are wherever a new topic opens below.

---

## How this connects to cycle analysis

In a Rankine-cycle problem the boiler is a single number, $h_1 - h_9$, heat added, with no internal structure, and the turbine is a single isentropic-efficiency step from inlet state to exit state. This pack, across all three days, opens both of those numbers up.

**Day 1 opens the boiler.** Where the heat comes from, what fraction of the fuel's chemical energy actually reaches the water, and where the rest goes.

**Day 2 opens the turbine — and everything downstream of it.** A cycle problem's single isentropic-efficiency step becomes, in Day 2, a nozzle accelerating steam into a blade row, a rotor extracting work from that jet, a condenser recovering the rejected heat and the vacuum that makes the whole expansion worth doing, and a feed pump closing the loop against the boiler's pressure. Every one of those has its own governing relation, and Day 2 is where each is built up from the steady-flow energy equation rather than assumed.

**A distinction worth keeping clean across all three days.** Cycle thermal efficiency, boiler efficiency, and the various "engine efficiency" and "Rankine cycle ratio" quantities that Day 2 introduces are different ratios with different denominators, and board problems trade on the similarity of their names. Cycle efficiency is $w_{net}/q_A$, treating heat entering the water as a free input. Boiler efficiency is $q_A/(m_f \times HHV)$, asking how much of the fuel's chemical energy reached the water at all. An engine or turbine's **engine efficiency** — introduced in Day 2 — is actual work divided by the *ideal* Rankine work between the same two pressure limits, a completely different comparison: it says nothing about the boiler and everything about how closely the real expansion tracked an isentropic one. Keep straight which denominator a given problem's efficiency is measured against before reaching for a number.

## How this connects to ME 414 Problem Set `#2`

Problem Set `#2` has five problems. Read closely, they are not five unrelated topics — they are the five main competences this pack builds, in almost the same order the pack builds them. Appendix D gives the full mapping, section by section, without touching the problem set's own numbers; the short version is that Problem 1 and Problem 2 draw on Day 3, and Problems 3 through 5 draw on Day 2, in the order Day 2 presents them (turbines, engines, condensers). Work the days in order and the problem set should feel, at the point you reach it, like an exercise in a toolkit you already have rather than a new one to build from scratch.

---

## Notation used throughout

| Symbol | Meaning | Usual units |
|---|---|---|
| $HS$ | boiler heating surface | m² |
| $\text{Bo.HP}$ | boiler horsepower (rated or developed) | hp |
| $m_s,\ m_f,\ m_w$ | mass flow rate of steam, fuel, cooling/circulating water | kg/hr or kg/s |
| $h_s,\ h_f$ | enthalpy of steam leaving the boiler; enthalpy of feedwater entering it | kJ/kg |
| $q_h,\ GCV,\ HHV$ | higher (gross) heating value of the fuel | kJ/kg or kcal/kg |
| $FE$ | factor of evaporation | dimensionless |
| $\eta_B,\ \eta_{direct},\ \eta_{indirect}$ | boiler efficiency, by the input–output method, by the heat-loss method | % |
| $L_1$ through $L_8$ | the eight individual heat losses in the indirect method | % |
| $N,\ f,\ p$ | generator speed, grid frequency, number of poles | rpm, Hz, count |
| $T_{cw},\ T_{sat},\ T_{WB}$ | cooling-water temperature, saturation temperature, ambient wet-bulb temperature | °C |
| $V_D,\ N_s$ | steam engine volume displacement (rate), power strokes per minute | m³/min, strokes/min |
| $P_{ind},\ P_b,\ P_f$ | indicated power, brake power, friction power | kW |
| $e_m,\ e_{ti},\ e_{tb},\ e_{ei},\ e_{eb},\ e_{rc}$ | mechanical, indicated/brake thermal, indicated/brake engine, equivalent-Rankine-cycle efficiencies | % |
| $W_{ti},\ W_{ta},\ P_t$ | ideal turbine work, actual turbine work, turbine power output | kJ/kg, kJ/kg, kW |
| $e_{gen},\ e_{tc}$ | generator (electrical) efficiency, combined/overall thermal efficiency | % |
| $e_v$ | condenser vacuum efficiency | % |
| $U,\ LMTD,\ A$ | overall heat-transfer coefficient, log-mean temperature difference, heat-transfer area | W/m²·K (or BTU/hr·ft²·°F), °C (or °F), m² (or ft²) |
| $W_P,\ W_{p,in}$ | boiler feed pump work, pump power input | kJ/kg, kW |
| $Z_w,\ h_w,\ P_{fan}$ | theoretical natural draft, draft head, fan power | mm H₂O, mm H₂O (or Pa), kW |
| $\rho_a,\ \rho_g,\ Q_g,\ V_a,\ D$ | density of air, density of flue gas, volumetric gas flow, actual gas velocity, chimney diameter | kg/m³, kg/m³, m³/s, m/s, m |

**Basis convention.** Unless stated otherwise, the boiler-performance quantities in Day 3 are rates (per hour), not per-kilogram cycle quantities — the opposite convention from the cycle-analysis pack, where everything is per kilogram of boiler steam. Day 2's component-performance formulas mix both conventions depending on the quantity: turbine and engine work terms are per unit mass of steam ($h_1-h_2$, kJ/kg), while power output, steam consumption, and draft/chimney quantities are rates. Watch which basis a given formula uses before combining numbers across sections.

---

## Reference constants used across both decks

| Quantity | Value |
|---|---|
| Latent heat of vaporization at 100 °C, atmospheric | 2257 kJ/kg |
| 1 boiler horsepower | 35,322 kJ/hr |
| Rated boiler hp, water-tube boiler | heating surface in m² divided by 0.91 |
| Rated boiler hp, fire-tube boiler | heating surface in m² divided by 1.1 |
| Specific heat of liquid water | 4.187 kJ/kg·°C |
| 1 kcal | 4.184 kJ |
| $C_p$ of dry flue gas | 0.23 kcal/kg·°C (used in the $L_1$ loss) |
| $C_p$ of superheated steam | 0.45 kcal/kg·°C (used in the $L_2$–$L_4$ losses) |
| Latent heat used in the $L_2$–$L_3$ loss formulas | 584 kcal/kg |
| Air composition by mass | 77 % nitrogen, 23 % oxygen |
| Critical pressure of water | 22.1 MPa |
| 1 metric horsepower (PS) | 75 kgf·m/s = 4500 kgf·m/min |
| 1 mechanical (imperial) horsepower | 0.7457 kW |
| 1 kgf/cm² | 98.0665 kPa |
| 1 kgf/m² | 9.81 Pa, and — by the numerical coincidence that $\rho_{water}=1000\ \text{kg/m}^3$ — also exactly 1 mm of water column |
| Standard gravity, $g$ | 9.81 m/s² |

Two housekeeping notes carried over from the four-day pack, plus a third new one. First, the 2257 kJ/kg figure and the 584 kcal/kg figure are the same physical quantity — the latent heat of vaporization of water at one atmosphere — expressed in different units and rounded slightly differently by convention; don't try to force them to reconcile past two significant figures, and use whichever one the formula in front of you calls for. Second, the boiler horsepower and the 0.91 m² sizing rule are rating conventions, not thermodynamic results — a manufacturer's convention rather than a derived quantity. Third, and new to this revision: several formulas in Deck 2's draught-system section (Day 2, §2.7) are written in an older kgf-based convention where a draft or pressure head comes out directly in millimetres of water, with no explicit $g$ or $\rho_{water}$ term in sight. That is not a missing conversion factor — it is the $1\ \text{kgf/m}^2 = 1\ \text{mm H}_2\text{O}$ coincidence noted in the table above, baked into the formula. Section 2.7.2 flags exactly where this happens.

---

# Day 1: The Plant as an Integrated System

## 1.1 What this day is for

The competence being built today is a mental map: before any single component's numbers are worth memorizing, the plant has to hang together as a small number of loops that each do one job, and each of those loops' hardware has to be identifiable by sight and by function. Day 1 covers this at the level of concepts and definitions — what a component is, what it does, and why it sits where it does in the loop — with no computation beyond the handful of simple formulas (generator speed, condenser efficiency, cooling-tower range and approach, pump work) that are genuinely definitional rather than multi-step. Day 2 picks up immediately after this day leaves off and puts a full computational toolkit behind five of the pieces of hardware introduced here — nozzles, engines and turbines, condensers, the feed pump, and the draught system — while Day 3 does the same for the boiler specifically. By the end of today you should be able to sketch the plant from memory as four closed or semi-closed loops, place all six major components correctly inside that sketch, and know which of them Day 2 is about to make quantitative.

## 1.2 The core energy-conversion chain

A steam power plant converts the chemical energy of a fuel into electrical energy through three intermediate forms, in a fixed order: chemical energy in the fuel becomes thermal energy by combustion, thermal energy becomes mechanical work by expansion through a turbine, and mechanical work becomes electrical energy by electromagnetic induction in a generator. Each arrow in that chain is one physical device.

$$\text{Fuel} + \text{Air} \xrightarrow{\text{combustion}} \text{Heat} \xrightarrow{\text{boiler}} \text{High-pressure steam} \xrightarrow{\text{turbine}} \text{Rotational work} \xrightarrow{\text{generator}} \text{Electricity}$$

The thermodynamic basis for the middle two steps is the Rankine cycle, in one of its modified forms — reheat, regenerative, or both, as covered in the cycle-analysis material. This pack is concerned with the hardware that realizes each step, not the cycle diagram.

> **Deck 1, slide 2, introduction.**
> - **Core Principle:** Converts the chemical energy of a fossil fuel (like coal) into thermal energy, then to mechanical work, and finally into electrical energy.
> - **Thermodynamic Basis:** Operates on the Modified Rankine Cycle.
> - **Key Conversions:** Fuel + Air → Heat (Combustion); Water + Heat → High-pressure steam (Boiler); Steam energy → Rotational mechanical energy (Turbine); Mechanical energy → Electrical energy (Generator).

> **Deck 1, slide 3, typical layout.**
> - **Overview:** A steam power plant is a complex network of interconnected systems designed to maximize heat transfer and minimize energy loss.
> - **The Big Picture:** The continuous loop of feedwater and steam is supported by external inputs (fuel, air) and outputs (exhaust gas, cooling water).

![typical layout of a steam power plant, Deck 1 slide 3](day1-01-typical-plant-layout.png)
*Figure: typical layout of a steam power plant, Deck 1 slide 3*

The phrase worth sitting with is "designed to maximize heat transfer and minimize energy loss." Nearly every piece of auxiliary equipment covered today — economizer, air preheater, regenerative heater, deaerator — exists to serve that one design goal, by recovering heat that would otherwise leave the plant unused. Nearly every piece of computation in Day 2 — nozzle efficiency, turbine engine efficiency, condenser vacuum efficiency — exists to *measure* how well a real piece of hardware achieves it.

## 1.3 The plant as four circuits

The full plant is dense enough that trying to hold it as one diagram is a mistake. Deck 1's solution is to split it into four loops, each closed or nearly closed, each with its own working fluid and its own purpose. Holding these four separately, and knowing where they interface, is more tractable than one large flowchart.

> **Deck 1, slide 5, overview of the four circuits.**
> - **Coal and Ash Circuit:** From coal delivery and pulverization to combustion and ash disposal.
> - **Air and Gas Circuit:** Forced draft fans push air in, induced draft fans pull flue gases out through the chimney.
> - **Feedwater and Steam Circuit:** The core Rankine cycle loop (Pump → Boiler → Turbine → Condenser).
> - **Cooling Water Circuit:** Cold water condenses the steam in the condenser, then takes the rejected heat to the cooling tower or river.

![the plant as four circuits, Deck 1 slide 5](day1-02-four-circuits-overview.png)
*Figure: the plant as four circuits, Deck 1 slide 5*

### Circuit 1: coal and ash

> **Deck 1, slide 6.**
> - **Purpose:** To deliver combustible fuel to the furnace and safely remove the incombustible byproducts.
> - **Flow Path (Coal):** Coal delivery → Coal bunker/storage → Coal feeders → Pulverizing mills (grinds coal to fine powder for better combustion) → Boiler furnace.
> - **Flow Path (Ash):** Bottom ash falls to the ash hopper below the furnace → Fly ash is caught by electrostatic precipitators (ESPs) → Ash handling system → Ash disposal/storage.

![the coal and ash circuit, Deck 1 slide 6](day1-05-circuit1-flowchart.png)
*Figure: the coal and ash circuit, Deck 1 slide 6*

![a coal storage yard with reclaiming equipment](day1-03-circuit1-coal-storage-photo.png)
*Figure: a coal storage yard with reclaiming equipment*

![coal feeder and rotary valve equipment](day1-06-circuit1-feeder-equipment-photo.png)
*Figure: coal feeder and rotary valve equipment*

![the fly ash collection and handling system](day1-04-circuit1-flyash-handling-diagram.png)
*Figure: the fly ash collection and handling system*

Pulverizing the coal before it reaches the furnace is not incidental. A finer particle has a much higher surface-area-to-volume ratio, so it burns faster and more completely in suspension, which is what makes the fly-ash-versus-bottom-ash split possible in the first place: a well-pulverized coal burns almost entirely in flight, leaving only a small fraction to fall out as bottom ash. Day 3 returns to this circuit when the eight-loss efficiency audit assigns two of its losses, $L_7$ and $L_8$, directly to unburned carbon left in the fly ash and bottom ash respectively.

### Circuit 2: air and gas (the draught circuit)

> **Deck 1, slide 7.**
> - **Purpose:** To provide sufficient oxygen for complete fuel combustion and safely exhaust hazardous flue gases.
> - **Flow Path (Air):** Atmosphere → Forced Draught (FD) Fan → Air Preheater (APH) → Furnace.
> - **Flow Path (Gas):** Furnace combustion → Passes over superheaters, economizer, and APH (exchanging heat) → Induced Draught (ID) Fan → Chimney (Stack) → Atmosphere.

![the air and flue gas circuit, Deck 1 slide 7](day1-07-circuit2-air-fluegas-diagram.png)
*Figure: the air and flue gas circuit, Deck 1 slide 7*

![a furnace cutaway showing air and gas flow paths](day1-08-circuit2-furnace-cutaway.png)
*Figure: a furnace cutaway showing air and gas flow paths*

Notice that the flue gas gives up heat three times on its way out — first to the superheater tubes, then to the economizer, then to the air preheater — before whatever heat remains leaves through the stack as $L_1$, the dry-flue-gas loss of Day 3. The air preheater is deliberately last in that sequence, since incoming combustion air needs the least sophisticated heat exchanger of the three and can accept the coolest, most degraded heat still available in the gas stream. Day 2 (§2.7) puts real numbers behind the fans that drive this circuit — the ones this section only names.

### Circuit 3: feedwater and steam

> **Deck 1, slide 8.**
> - **Purpose:** The core thermodynamic working fluid loop (the Rankine Cycle).
> - **Flow Path (Feedwater):** Condenser hotwell → Condensate extraction pump → Low-pressure heaters → Deaerator → Boiler Feed Pump (BFP) → High-pressure heaters → Economizer → Boiler Drum.
> - **Flow Path (Steam):** Boiler → Superheater → High-Pressure/Low-Pressure Steam Turbines → Exhaust to Condenser.

![the feedwater and steam circuit, with its T–s diagram, Deck 1 slide 8](day1-09-circuit3-schematic-and-ts-diagram.png)
*Figure: the feedwater and steam circuit, with its T–s diagram, Deck 1 slide 8*

This is the same loop analyzed state-by-state in the cycle-analysis material, and the feedwater flow path is exactly the heater train in the order a real plant arranges it: low-pressure closed heaters first, the deaerator as the single open heater in the middle, the main feed pump immediately after it, high-pressure closed heaters, and the economizer last before the boiler drum. If you have worked through a reheat-regenerative case with several closed heaters and one open heater, this line is that case's real plumbing. Every piece of hardware named on this line — turbine, condenser, feed pump — gets its own quantitative treatment in Day 2.

### Circuit 4: cooling water

> **Deck 1, slide 9.**
> - **Purpose:** To continuously remove latent heat from the exhaust steam in the condenser, maintaining the vital vacuum at the turbine exhaust.
> - **Flow Path:** Cooling Water Pump → Condenser tubes (absorbs heat from steam) → Cooling Tower or natural heat sink (river/lake/ocean) → Returns to pump.

![the cooling water circuit and cooling tower cross-section, Deck 1 slide 9](day1-10-circuit4-cooling-tower-diagram.png)
*Figure: the cooling water circuit and cooling tower cross-section, Deck 1 slide 9*

The word "vital" in the purpose statement is not decoration. The condenser's job is not merely to recover condensate; collapsing steam into liquid at the LP turbine exhaust produces a large, sudden drop in specific volume, which pulls a deep vacuum that increases the pressure ratio the turbine works against and therefore increases the work extracted per unit mass of steam. Losing the cooling-water circuit does not just stop heat rejection — it destroys the vacuum and cripples turbine output. Section 1.7 below returns to this mechanism, and Day 2 §2.5 gives it a full quantitative treatment.

## 1.4 The boiler (steam generator)

> **Deck 1, slide 11.**
> - **Types:**
>   - **Fire-Tube:** Hot gases pass inside the tubes, water surrounds them outside. Used mostly for older or smaller, low-pressure applications.
>   - **Water-Tube:** Water flows inside the tubes, hot combustion gases surround them outside. The standard for all modern, high-pressure utility power plants.
>   - **Subcritical vs. Supercritical:** Supercritical boilers operate above the critical pressure of water (22.1 MPa). There is no distinct boiling phase (water flashes directly to steam), resulting in significantly higher efficiency.
> - **Operation:** Radiant heat from the furnace fireball boils water in the wall tubes. Steam collects in the drum and passes to the superheater.

![fire-tube versus water-tube boiler construction](day1-12-boiler-firetube-watertube.png)
*Figure: fire-tube versus water-tube boiler construction*

![subcritical versus supercritical T–s behavior, Deck 1 slide 11](day1-11-boiler-subcritical-supercritical-ts.png)
*Figure: subcritical versus supercritical T–s behavior, Deck 1 slide 11*

The fire-tube-versus-water-tube distinction is a pressure-containment argument as much as a heat-transfer one. A thin-walled tube can contain high internal pressure economically, but a large-diameter shell cannot without an impractically thick wall; putting the pressurized fluid inside many small tubes, rather than around them inside one large shell, is what lets a water-tube boiler reach the high pressures a modern turbine needs.

The supercritical entry connects directly to the T–s diagram from the cycle-analysis material. Below the critical pressure, heat addition at constant pressure follows an isobar that runs along the bottom of the vapor dome, holds flat with a horizontal segment while the mixture boils at constant temperature, then continues up the other side; the boiler drum exists specifically to separate the saturated liquid from the saturated vapor at that horizontal segment. Above the critical pressure there is no dome to cross — the isobar rises continuously from compressed liquid to superheated vapor with no distinct boiling point and therefore no drum. Heat is added at a continuously rising temperature rather than partly at a fixed one, which raises the average temperature of heat addition and is the direct source of the efficiency gain a supercritical unit shows over a subcritical one at the same peak pressure and temperature. Day 3 is entirely about this component's performance metrics.

## 1.5 The steam prime mover, qualitatively

> **Deck 1, slide 12.**
> - **Definition:** The machine that converts the thermal/pressure energy of steam into mechanical work.
> - **Historical Context, Steam Engine:** Reciprocating motion. Steam pressure physically pushes a piston back and forth within a cylinder, connected to a crankshaft. Limitation: uses potential/pressure energy primarily; bulky, heavy, lower efficiency, and speed limitations make it unsuitable for modern massive power generation.
> - **Modern Standard, Steam Turbine:** Rotary motion. Converts thermal energy into kinetic energy (high-velocity steam jets), which then impinges on curved rotor blades, causing continuous, high-speed rotation.

![a reciprocating steam engine, piston and crankshaft, Deck 1 slide 12](day1-13-steam-engine-diagram.png)
*Figure: a reciprocating steam engine, piston and crankshaft, Deck 1 slide 12*

![a modern steam turbine rotor](day1-14-steam-turbine-rotor-photo.png)
*Figure: a modern steam turbine rotor*

The distinction the deck draws between "potential/pressure energy" and kinetic energy is the reason the turbine displaced the reciprocating engine for large-scale generation. A piston extracts work directly from pressure acting on a face, which caps its speed and scales poorly to large outputs. A turbine first converts the steam's enthalpy into kinetic energy in a nozzle, then extracts that kinetic energy as the high-velocity jet turns a blade — a mechanism that scales to very high rotational speeds and very large mass flows in a comparatively compact machine, which is why every large modern station uses one. Day 2 opens with exactly this nozzle step (§2.2), before building the engine (§2.3) and the turbine (§2.4) on top of it.

> **Deck 1, slide 13, steam turbine types and operation.**
> - **Impulse Turbine:** Steam hits bucket-shaped blades at high velocity (like a water wheel). The pressure drop occurs only in the stationary nozzles, not across the moving blades.
> - **Reaction Turbine:** Steam expands through airfoil-shaped blades. The pressure drops continuously across both the fixed (stator) and moving (rotor) blades, creating a reactive force.
> - **Operation:** High-pressure steam enters the HP turbine, is often extracted and reheated, and passes through Intermediate (IP) and Low-Pressure (LP) stages to maximize energy extraction before exhausting.
> - **Performance Metric:** Isentropic Efficiency ($\eta_T$).

![an impulse turbine stage, Deck 1 slide 13](day1-15-impulse-turbine-diagram.png)
*Figure: an impulse turbine stage, Deck 1 slide 13*

![turbine rotor blading](day1-16-turbine-blades-photo.png)
*Figure: turbine rotor blading*

The impulse-versus-reaction distinction is about where the pressure drop, and therefore the acceleration of the steam, physically happens. In an impulse stage, steam accelerates entirely in a stationary nozzle before it ever touches a moving blade; the blade only redirects an already-fast jet, absorbing its momentum, so the pressure on both sides of the moving blade is the same. In a reaction stage, the moving blades are themselves shaped like nozzles, so the steam continues to accelerate as it passes through them; the reaction force from that acceleration, in the same sense a rocket nozzle produces thrust, is what does additional work on the rotor beyond what the impulse alone would give. Most real turbines use impulse stages at the high-pressure end, where the pressure drop per stage is large, and reaction stages toward the low-pressure end. Day 2 §2.4 gives this distinction a matching diagram from Deck 2 and a full set of performance formulas.

The phrase "is often extracted and reheated" names the physical hardware behind every extraction-turbine cycle in the reheat-regenerative material: the extraction points in a written-up case are real tappings between physical turbine stages, not a bookkeeping convenience.

## 1.6 The generator

> **Deck 1, slide 14.**
> - **Types:** 2-Pole (3600 RPM for 60 Hz grid) vs. 4-Pole (1800 RPM for 60 Hz grid).
> - **Cooling types:** Air-cooled (smaller units); Hydrogen-cooled (mid-to-large units — hydrogen has lower density, meaning less windage friction, and higher thermal conductivity than air); Water-cooled (massive units above 500 MW, where liquid cooling of the stator windings is necessary).
> - **Operation:** The turbine directly drives the highly magnetized rotor inside the stationary stator coils, inducing AC electrical current via Faraday's Law of Electromagnetic Induction.

![a generator rotor and stator, cutaway view, Deck 1 slide 14](day2-01-generator-cutaway-render.jpg)
*Figure: a generator rotor and stator, cutaway view, Deck 1 slide 14*

![a large generator installed in a power plant](day2-02-generator-installation-photo.png)
*Figure: a large generator installed in a power plant*

The pole–speed relation fixes the generator's rotational speed to the grid frequency it must supply:

$$N = \frac{120f}{p}$$

where $N$ is speed in rpm, $f$ is grid frequency in Hz, and $p$ is the number of poles. At 60 Hz, a two-pole machine turns at 3600 rpm and a four-pole machine at 1800 rpm; at 50 Hz the corresponding speeds are 3000 and 1500 rpm. This is not a design choice made independently of the grid — the turbine-generator shaft speed is fixed the moment the grid frequency and pole count are chosen, which is why large steam turbines are full-speed, single-shaft machines running at exactly one of these synchronous speeds rather than at whatever speed happens to be thermodynamically convenient.

The progression from air to hydrogen to water cooling as unit size grows is a heat-removal capacity argument. Windage friction — the drag the rotor experiences moving through the cooling gas — scales with gas density, so a lower-density gas like hydrogen both cools better (higher thermal conductivity) and costs less power to spin through (lower density) than air. Past a certain size even hydrogen's cooling capacity is exceeded, and only a liquid coolant circulating directly through the stator windings can carry the heat away fast enough. Day 2's turbine section (§2.4) reintroduces generator efficiency as one term in a turbine's combined thermal efficiency — this section is where the machine itself is defined.

## 1.7 The condenser, qualitatively

> **Deck 1, slide 15.**
> - **Types:** Surface Condenser — steam and cooling water do not mix; steam condenses on the outside of hundreds of cold water tubes; the standard in modern plants, since it allows pure condensate to be recovered and reused. Jet Condenser — steam and cooling water are sprayed together and mix directly; rarely used today due to water purity issues.
> - **Operation:** Exhaust steam from the LP turbine hits the cold tubes and collapses into liquid. This massive volume reduction creates a deep vacuum, forcefully pulling more steam through the turbine.
> - **Performance Metric:** Condenser Efficiency, the actual cooling-water temperature rise divided by the maximum possible rise.

![a surface condenser, Deck 1 slide 15](day2-03-surface-condenser-diagram.png)
*Figure: a surface condenser, Deck 1 slide 15*

![jet condenser versus surface condenser](day2-04-jet-vs-surface-condenser-diagram.png)
*Figure: jet condenser versus surface condenser*

$$\eta_{cond} = \frac{T_{cw,out} - T_{cw,in}}{T_{sat} - T_{cw,in}}$$

The denominator is the largest temperature rise the cooling water could physically achieve, which is reaching the steam's saturation temperature exactly; the numerator is what it actually achieves. This is the same structure as an effectiveness ratio in any heat exchanger — actual heat transferred divided by the maximum theoretically possible — applied specifically to the condenser.

The surface-versus-jet distinction is the same physical choice as closed versus open feedwater heaters, applied to this component instead. A surface condenser is a closed heat exchanger: the two streams never touch, so the condensate stays pure and can be returned directly to the boiler. A jet condenser is a direct-contact mixer: cheaper and thermally more effective per unit of hardware, but the condensate is now diluted with raw cooling water and unsuitable for a high-pressure boiler, which is precisely why it has fallen out of use in modern plants even though the deaerator, an open heater performing the identical direct-contact mixing, remains standard practice — the difference is that the deaerator mixes steam with condensate that is already boiler-quality, while a jet condenser would mix it with raw river or cooling-tower water. Day 2 §2.5 builds this component's full heat balance, vacuum efficiency, and — new to this pack — its sizing and design procedure.

## 1.8 The cooling tower

> **Deck 1, slide 16.**
> - **Types:** Natural Draft — the tall, hyperbolic concrete shell, relying on the chimney effect of hot moist air rising and pulling cool air in at the base; very high capital cost but zero fan-power cost. Mechanical Draft — motorized fans (forced at the base, or induced at the top) moving air through the water; lower capital cost but draws auxiliary power.
> - **Operation:** Warm water from the condenser is sprayed over "fill" (baffles) to maximize surface area. Air flows past, evaporating a small fraction of the water, which removes the latent heat of vaporization and cools the remaining pool.
> - **Performance Metrics:** Cooling Range and Approach.

![a natural-draft cooling tower, Deck 1 slide 16](day2-05-natural-draft-tower-photo.png)
*Figure: a natural-draft cooling tower, Deck 1 slide 16*

![a mechanical-draft cooling tower](day2-06-mechanical-draft-tower-render.png)
*Figure: a mechanical-draft cooling tower*

$$\text{Range} = T_{hot} - T_{cold}, \qquad \text{Approach} = T_{cold} - T_{WB}$$

Range is simply how much the water was cooled by the tower. Approach measures how close the tower got to the theoretical limit — the ambient wet-bulb temperature — and that limit is a genuine physical floor, not a design target that can be pushed arbitrarily close to zero. Evaporative cooling can only cool water down to the wet-bulb temperature of the air doing the evaporating, because at that point the air is saturated and can absorb no more moisture. A tower with a small approach (getting close to the wet-bulb floor) is large and expensive, since a smaller temperature difference driving the heat transfer requires proportionally more surface area and airflow to move the same heat load; a typical design approach runs 3 to 8 °C.

## 1.9 The boiler feed pump, qualitatively

> **Deck 1, slide 17.**
> - **Types:** Almost exclusively multi-stage centrifugal pumps, either motor-driven (MDBFP) or driven by their own dedicated, smaller steam turbine (TDBFP).
> - **Operation:** Impellers spin water outward, converting kinetic energy into pressure head across multiple cascading stages, forcing water back into the highly pressurized boiler drum.
> - **Performance Metric:** Pump work, $W_P = v\,\Delta P$. Often the largest single auxiliary power drain in the entire plant.

![a multi-stage centrifugal boiler feed pump, Deck 1 slide 17](day2-07-bfp-pump-photo.png)
*Figure: a multi-stage centrifugal boiler feed pump, Deck 1 slide 17*

![boiler feed pumps installed in a plant pump room](day2-08-bfp-pumproom-photo.jpg)
*Figure: boiler feed pumps installed in a plant pump room*

It is worth reconciling this with a figure from the cycle-analysis material: the back-work ratio of a typical Rankine cycle — pump work divided by turbine work — is on the order of one percent, which reads as negligible. Both statements are true simultaneously, because one percent of a very large number is still a large number. One percent of a 600 MW turbine's output is 6 MW, which is enough to power a small town — that is the boiler feed pump, on its own, at that unit. Small as a fraction of the cycle, large as an absolute load.

The choice between motor-driven and turbine-driven feed pumps is itself a small thermodynamic optimization. A turbine-driven pump takes its motive power from a low-pressure extraction off the main steam turbine, which is thermodynamically cheaper than drawing that same power through the generator, the electrical grid, and back through a motor, each step of which loses some energy; large modern units frequently use turbine-driven feed pumps specifically to avoid that round trip. Day 2 §2.6 adds the pump-efficiency term this formula is missing, and a full worked example.

## 1.10 The draught system, qualitatively

> **Deck 1, slide 19.**
> - **Forced Draught (FD):** Usually centrifugal, backward-curved blades for high efficiency. Located before the boiler, pushes clean cold ambient air into the furnace, puts the system under positive pressure.
> - **Induced Draught (ID):** Centrifugal (radial or forward-curved) or axial fans, built robustly to handle hot, dirty, corrosive exhaust gas. Located near the base of the stack, sucks combustion gases out of the boiler, puts the system under negative pressure.
> - **Balanced Draught:** The modern standard for large plants. Uses both FD and ID fans together, tuned to hold furnace pressure just slightly below atmospheric (roughly $-1$ to $-5$ mm of water). This prevents flames or toxic gases from leaking out into the plant through doors or cracks.

![forced draught (mechanical system), Deck 1 slide 19](day2-09-draught-forced-diagram.png)
*Figure: forced draught (mechanical system), Deck 1 slide 19*

![induced draught (mechanical system)](day2-10-draught-induced-diagram.png)
*Figure: induced draught (mechanical system)*

![balanced draught system](day2-11-draught-balanced-diagram.png)
*Figure: balanced draught system*

The reason the FD fan can use high-efficiency backward-curved blades while the ID fan generally cannot is entirely about what each fan handles, not about thermodynamics. Backward-curved centrifugal blades are efficient but prone to fouling; the FD fan moves clean atmospheric air, so fouling is not a concern, while the ID fan sits in hot, ash-laden, corrosive gas and must be built for robustness and resistance to erosion first, efficiency second. This is a maintenance-and-materials decision, not a different physical operating principle.

The balanced-draught target of a slightly negative furnace pressure is a safety margin, not an efficiency measure. A furnace running under positive pressure would push flame and combustion gas — carbon monoxide among them — out through any gap in the casing; running it under a controlled negative pressure instead means any leakage path draws air in rather than pushing gas out, at the acceptable cost of a small amount of unwanted infiltration air (which itself becomes a minor contributor to boiler losses). Day 2 §2.7 gives this circuit its own performance formulas — fan power, chimney draft, chimney sizing — using a second, independent set of diagrams from Deck 2.

## 1.11 Heat recovery: the economizer and the air preheater

> **Deck 1, slide 21, economizer.**
> - **Types:** Bare Tube — plain steel tubes, used with dirty fuels like coal since plain tubes resist ash clogging and clean easily with sootblowers. Finned Tube — extended metallic fins for much greater surface area, used mainly with clean fuels like natural gas.
> - **Operation:** Intercepts exiting flue gas to preheat incoming boiler feedwater, reducing the sensible heat the furnace itself must supply.
> - **Impact:** Roughly 1 % overall boiler efficiency gain for every 6 °C rise in feedwater temperature.

![a bare-tube economizer, Deck 1 slide 21](day2-12-economizer-baretube-photo.jpg)
*Figure: a bare-tube economizer, Deck 1 slide 21*

![a finned-tube economizer](day2-13-economizer-finnedtube-photo.png)
*Figure: a finned-tube economizer*

> **Deck 1, slide 22, air preheater (APH).**
> - **Types:** Recuperative (Tubular) — hot exhaust gas inside tubes, cold combustion air outside, heat transferring across the tube wall, no moving parts. Regenerative (Rotary / Ljungström) — a large, slowly rotating corrugated metal wheel, half sitting in the hot gas stream absorbing heat, rotating into the cold air stream to release it; highly compact and efficient.
> - **Operation:** Recovers the final residual heat after the economizer, to heat incoming combustion air before it reaches the furnace.
> - **Impact:** Accelerates combustion, dries wet pulverized coal, and significantly boosts overall efficiency by reducing stack loss.

![a recuperative (tubular) air preheater, Deck 1 slide 22](day2-14-aph-recuperative-diagram.png)
*Figure: a recuperative (tubular) air preheater, Deck 1 slide 22*

![a regenerative (rotary, Ljungström) air preheater](day2-15-aph-regenerative-render.png)
*Figure: a regenerative (rotary, Ljungström) air preheater*

These two devices sit in series along the flue-gas path, in a fixed order, and that order is deliberate: the economizer, closer to the furnace, sees hotter gas and heats feedwater, a demanding heat sink that benefits from a higher-temperature source; the air preheater, further downstream, recovers what heat remains to warm the incoming combustion air, a less demanding sink that is well matched to the lower-grade heat still available. Both exist to reduce $L_1$, the dry-flue-gas loss covered on Day 3 — every degree the flue gas is cooled before it reaches the stack is heat recovered rather than heat wasted.

There is a floor on how far this recovery can be pushed, and it is the acid dew point of the flue gas. If a heat-exchanger surface — most often the cold end of the air preheater, since it is the last and coolest surface in the gas path — falls below roughly 120 to 150 °C, sulfuric acid condenses directly out of the flue gas and corrodes the metal. That corrosion risk is the reason stack temperatures are not driven down toward ambient even though $L_1$ is consistently the single largest loss in the audit; the economic gain from more heat recovery has to be weighed against equipment life.

## 1.12 The deaerator as an open feedwater heater

> **Deck 1, slide 23.**
> - **Types:** Spray Type — feedwater is atomized into a steam environment. Tray Type — feedwater cascades down a series of staggered trays, breaking into a thin film while steam flows upward.
> - **Operation:** Acts as an **open feedwater heater**. It mixes extracted turbine steam directly with the condensate. Heating the water to exactly its boiling point lowers gas solubility to zero, safely venting off dissolved oxygen ($O_2$) and carbon dioxide ($CO_2$).
> - **Impact:** Dual purpose — provides a stage of regenerative thermodynamic heating, and prevents catastrophic boiler tube corrosion.

![a deaerator vessel, Deck 1 slide 23](day2-16-deaerator-vessel-photo.png)
*Figure: a deaerator vessel, Deck 1 slide 23*

![a tray-type deaerator, internal flow](day2-17-deaerator-traytype-diagram.png)
*Figure: a tray-type deaerator, internal flow*

The mechanism is Henry's law: the solubility of a dissolved gas in a liquid falls as temperature rises, and reaches zero exactly at the liquid's boiling point. Heating the feedwater to precisely $T_{sat}$ at deaerator pressure therefore drives dissolved oxygen and carbon dioxide out of solution entirely, and a small vent at the top of the vessel carries them away before they can reach the high-temperature boiler tubes, where dissolved oxygen would otherwise cause pitting corrosion.

This mechanism is also why the standard cycle-analysis idealization — that an open feedwater heater leaves its exit stream as saturated liquid — is not merely a convenient simplification for solving a problem. A real deaerator is deliberately designed and operated to hit exactly that condition, because reaching saturation is the entire point of the device; the idealization and the engineering intent coincide.

## 1.13 Self-check for Day 1

**Q1.** A boiler is described as operating at 24 MPa. Would you expect it to have a drum, and why or why not?

*No. 24 MPa exceeds the critical pressure of water, 22.1 MPa, so there is no distinct liquid–vapor boiling transition to separate — heat addition proceeds continuously from compressed liquid to superheated vapor along one isobar, and a drum has nothing to separate.*

**Q2.** Coal that is poorly pulverized tends to increase which of the two ash losses covered in Day 3, and why?

*Bottom ash loss, $L_8$, more than fly ash loss, $L_7$. Coarser particles burn more slowly and are less likely to combust fully in suspension before falling out of the gas stream, so a larger fraction of unburned carbon ends up in the bottom ash hopper rather than carried out with the flue gas as fine fly ash.*

**Q3.** Why does an impulse turbine stage show no pressure drop across the moving blade, while a reaction stage does?

*In an impulse stage the steam is accelerated entirely in the stationary nozzle beforehand; the moving blade only redirects the jet's momentum and sees equal pressure on both faces. In a reaction stage the moving blades are shaped to continue accelerating the steam themselves, so pressure keeps falling across them, and the reactive force from that acceleration contributes directly to the work extracted.*

**Q4.** A plant increases its cooling tower's approach from 4 °C to 9 °C without changing anything else. What happened to the condenser's cooling-water inlet temperature, and what does that do to condenser efficiency?

*A larger approach means the cooling water leaving the tower is now further above the ambient wet-bulb temperature than before, so the condenser's cooling-water inlet temperature rose. With $T_{cw,in}$ higher and $T_{sat}$ unchanged, both the numerator and denominator of $\eta_{cond}$ shrink, and since the numerator (actual rise) typically shrinks proportionally more than the denominator (maximum possible rise) once the driving temperature difference is reduced, condenser efficiency falls.*

**Q5.** Why is a jet condenser rare in modern plants while the deaerator, which also mixes steam and water directly, is standard?

*The deaerator mixes steam with condensate that is already boiler-quality feedwater; direct mixing costs nothing in purity. A jet condenser would mix steam with raw cooling water, which is not boiler-quality, contaminating the condensate that must be returned to a high-pressure boiler. The purity requirement, not the mixing itself, is what rules out the jet condenser.*

**Q6.** A furnace is found to be running at a slightly positive pressure instead of the intended slightly negative balanced-draught setpoint. What is the immediate safety concern, and which fan setting would you check first?

*Positive furnace pressure means combustion gases, including carbon monoxide and flame, can be pushed outward through any casing gap or door seal into the plant, a direct hazard to personnel. The first check is the relative duty of the FD and ID fans — an FD fan pushing harder than the ID fan is drawing, or an ID fan underperforming, would produce exactly this symptom.*

---

# Day 2: Component Performance Analysis — Nozzles, Prime Movers, Condensers, the Feed Pump, and the Draught System

## 2.1 What this day is for

Day 1 named six major components and described what each does. Today puts a full computational toolkit behind five of them, in the order steam actually travels through a turbine hall: it is accelerated in a nozzle, does work on an engine or turbine rotor, gives up its remaining heat in a condenser, and the resulting condensate is pushed back to the boiler by a feed pump — with the draught system, the air-and-gas circuit's own fans and chimney, treated as a sixth, parallel topic. Every section follows the same shape: the governing relation first, then the deck's own worked example in full, then a short set of teaching notes on where the formula's assumptions live and where a board question is likely to test them. By the end of today you should be able to take a nozzle, an engine, a turbine, a condenser, a feed pump, or a chimney, given the same style of data the deck's own practice problems give, and carry it through to a numerical answer without hunting for the relevant formula.

## 2.2 Steam nozzles

> **Deck 2, slide 4, context.**
> - **Definition:** A duct of smoothly varying cross-sectional area that converts the thermal energy (enthalpy) of steam into kinetic energy. It restricts pressure to exponentially increase velocity.
> - **Context:** Placed immediately before turbine blades to create the high-velocity jets of steam required to spin the rotor.

![a converging-diverging nozzle, Deck 2 slide 4](pt2-01-nozzle-schematic.png)
*Figure: a converging-diverging nozzle, Deck 2 slide 4*

![an impulse turbine driven by nozzle jets, Deck 2 slide 4](pt2-02-nozzle-turbine-generator-photo.png)
*Figure: an impulse turbine driven by nozzle jets, Deck 2 slide 4*

This is the physical hardware behind Day 1's claim that a turbine "first converts the steam's enthalpy into kinetic energy in a nozzle." A nozzle does no work and exchanges no heat with its surroundings — it is a pure energy-form converter, trading enthalpy for kinetic energy one-for-one under the steady-flow energy equation, and every formula below follows directly from that single fact.

> **Deck 2, slide 5, types.**
> - **Convergent Nozzle:** Area decreases continuously from entrance to exit. Used for smaller pressure drops.
> - **Divergent Nozzle:** Area increases continuously.
> - **Convergent-Divergent (De Laval) Nozzle:** Area decreases to a "throat," then increases. Used to accelerate steam to supersonic velocities.

![the three nozzle types, Deck 2 slide 5](pt2-03-nozzle-types-diagram.png)
*Figure: the three nozzle types, Deck 2 slide 5*

A convergent nozzle alone can accelerate flow only up to the local speed of sound, reached exactly at its exit (the narrowest section). To go faster than that, the duct has to widen again beyond that point — counter-intuitively, in compressible flow, a widening duct accelerates supersonic flow rather than decelerating it, which is exactly what the diverging section of a De Laval nozzle is for. The "throat" named in the practice problem below is this narrowest section, the boundary between the converging and diverging parts.

> **Deck 2, slide 6, performance analysis.**
>
> **1. Velocity of steam at exit ($V_2$):**
> $$h_1 + \frac{V_1^2}{2} = h_2 + \frac{V_2^2}{2} \qquad\Longrightarrow\qquad V_2 = \sqrt{2000(h_1-h_2) + V_1^2}$$
> where $h_1,h_2$ are enthalpies in kJ/kg and $V$ is in m/s. If entrance velocity $V_1$ is negligible, this simplifies to $V_2 = 44.72\sqrt{\Delta h}$.
>
> **2. Nozzle efficiency ($\eta_n$):**
> $$\eta_n = \frac{\text{Actual Enthalpy Drop}}{\text{Isentropic Enthalpy Drop}} = \frac{h_1-h_2{}'}{h_1-h_2}$$
>
> **3. Mass flow rate (continuity equation):**
> $$\dot{m} = \frac{A\cdot V}{v}$$
> where $A$ is cross-sectional area, $V$ is velocity, and $v$ is specific volume.

The velocity formula is nothing more than the steady-flow energy equation with no work, no heat transfer, and (for a horizontal nozzle) no elevation change — enthalpy plus kinetic energy is conserved from inlet to exit, exactly as it is across a turbine stage, except a nozzle keeps the *sum* constant rather than converting part of it to shaft work. The factor of 2000 is unit bookkeeping: $h$ in kJ/kg is $1000\times$ J/kg, so $\Delta(V^2/2)$ in J/kg equals $1000\,\Delta h$, and solving for $V$ picks up the 2.

The nozzle-efficiency definition has the same structure as every other isentropic efficiency in this pack: actual performance divided by the ideal (isentropic) performance between the same two pressures. Here "performance" is enthalpy drop rather than work, because a nozzle's whole job is converting that drop into velocity.

### Worked example: nozzle throat and exit analysis

> **Deck 2, slide 7.**
> An ideal steam nozzle receives 7256 kg of steam per hour from steam at 2.7 MPa dry and saturated and expands it to an exit pressure of 76.2 mmHg abs. The pressure at the throat is equal to $0.459\,P_1$, entrance velocity is zero. Determine: (a) quality of steam at throat and exit; (b) specific volume of steam at throat and exit; (c) velocity of steam at throat and exit; (d) diameter at throat and exit.

**Solution.**

**Given data and conversions.**
$$\dot m = \frac{7256\ \text{kg/h}}{3600\ \text{s/h}} = 2.0156\ \text{kg/s}, \qquad P_1 = 2.7\ \text{MPa} = 2700\ \text{kPa (dry and saturated,}\ x_1=1.0,\ V_1=0)$$
$$P_t = 0.459 \times 2700 = 1239.3\ \text{kPa}, \qquad P_2 = 76.2\ \text{mmHg} \times \frac{101.325\ \text{kPa}}{760\ \text{mmHg}} = 10.16\ \text{kPa}$$

**Inlet properties** (dry saturated steam at 2.7 MPa): $h_1 = 2802.66$ kJ/kg, $s_1 = 6.2259$ kJ/kg·K. Because the nozzle is ideal — isentropic — this entropy value is carried unchanged to both the throat and the exit.

**Part 1: throat analysis, state $t$.** At $P_t = 1.2393$ MPa: $s_{f,t}=2.2299$, $s_{fg,t}=4.2814$ kJ/kg·K; $h_{f,t}=804.82$, $h_{fg,t}=1980.32$ kJ/kg; $v_{g,t}=0.15849$ m³/kg.

$$\text{(a) } x_t = \frac{s_t - s_{f,t}}{s_{fg,t}} = \frac{6.2259-2.2299}{4.2814} = \mathbf{0.9333\ (93.33\%)}$$
$$\text{(b) } v_t = x_t \cdot v_{g,t} = 0.9333 \times 0.15849 = \mathbf{0.1479\ m^3/kg}$$
$$h_t = h_{f,t} + x_t h_{fg,t} = 804.82 + 0.9333(1980.32) = 2653.05\ \text{kJ/kg}$$
$$\text{(c) } V_t = \sqrt{2(h_1-h_t)\times 1000} = \sqrt{2(2802.66-2653.05)\times 1000} = \mathbf{547.01\ m/s}$$
$$\text{(d) } A_t = \frac{\dot m\, v_t}{V_t} = \frac{2.0156\times 0.1479}{547.01} = 5.4506\times10^{-4}\ \text{m}^2, \qquad D_t = \sqrt{\frac{4A_t}{\pi}} = \mathbf{26.34\ mm}$$

**Part 2: exit analysis, state 2.** At $P_2 = 10.16$ kPa: $s_{f,2}=0.6538$, $s_{fg,2}=7.4894$ kJ/kg·K; $h_{f,2}=193.30$, $h_{fg,2}=2390.90$ kJ/kg; $v_{g,2}=14.45$ m³/kg.

$$\text{(a) } x_2 = \frac{s_1-s_{f,2}}{s_{fg,2}} = \frac{6.2259-0.6538}{7.4894} = \mathbf{0.7440\ (74.40\%)}$$
$$\text{(b) } v_2 = x_2 \cdot v_{g,2} = 0.7440\times 14.45 = \mathbf{10.751\ m^3/kg}$$
$$h_2 = h_{f,2} + x_2 h_{fg,2} = 193.30+0.7440(2390.90) = 1972.13\ \text{kJ/kg}$$
$$\text{(c) } V_2 = \sqrt{2(h_1-h_2)\times1000} = \sqrt{2(2802.66-1972.13)\times1000} = \mathbf{1288.82\ m/s}$$
$$\text{(d) } A_2 = \frac{\dot m\, v_2}{V_2} = \frac{2.0156\times 10.751}{1288.82} = 0.016813\ \text{m}^2, \qquad D_2 = \sqrt{\frac{4A_2}{\pi}} = \mathbf{146.3\ mm}$$

**Summary table.**

| Parameter | Throat ($t$) | Exit (2) |
|---|---|---|
| Quality | 0.9333 (93.33 %) | 0.7440 (74.40 %) |
| Specific volume, m³/kg | 0.1479 | 10.751 |
| Velocity, m/s | 547.01 | 1288.82 |
| Diameter, mm | 26.34 | 146.3 |

**Notes.**

**Both stations use the same fixed entropy.** Because the whole expansion is modeled as isentropic, $s_t = s_2 = s_1 = 6.2259$ kJ/kg·K throughout, and each station's quality is found from that one shared value against the local saturation properties. This is the same technique as finding an isentropic turbine-exit quality — a nozzle expansion and a turbine's ideal expansion are the identical calculation, just without a rotor to extract work partway through.

**On the constant 0.459.** This is a given design specification for this particular nozzle — the problem hands you the throat-to-inlet pressure ratio directly — not a value to derive from a critical-pressure-ratio formula. The classical critical pressure ratio at which flow first chokes (reaches sonic velocity) is a separate, standalone board topic — roughly 0.577 for wet or saturated steam and 0.546 for superheated steam, from the polytropic exponents $n \approx 1.135$ and $n \approx 1.3$ respectively. Do not assume the two numbers should match; this problem is not asking you to verify choking.

**Why the exit is wetter than the entrance.** Steam entered dry and saturated ($x_1=1.0$) and left the nozzle at 74.4 % quality — nearly a quarter of it condensed during the expansion. This is exactly what an isentropic expansion into the wet region does to initially dry steam, the same mechanism responsible for turbine-exhaust moisture in the reheat-cycle material, and the reason low-pressure turbine stages are the ones most at risk of blade erosion from water droplets.

**The area grows by roughly thirty-fold from throat to exit** (26.34 mm to 146.3 mm in diameter, a much larger jump in area). This is the diverging section of a convergent-divergent nozzle doing its job: accelerating already-supersonic flow requires a widening duct, and the exit velocity here, 1288.82 m/s, is far above the roughly 480–550 m/s sonic velocity of steam near these conditions — confirming after the fact that this nozzle is indeed operating supersonically past the throat, consistent with it being built as a converging-diverging shape in the first place.

## 2.3 The steam engine, quantitatively

> **Deck 2, slide 12, definition.**
> - **Definition:** A heat engine supplied by steam which presses the piston on one side and followed on the other side that causes to move the cylinder in reciprocating motion which converted into a mechanical power or shaft power.
> - **Working Principle:** Converts heat energy into mechanical energy based on the first law of thermodynamics. Steam from the boiler enters the cylinder and acts on the piston, causing it to reciprocate.

![a reciprocating steam engine in operation, Deck 2 slide 12](day1-13-steam-engine-diagram.png)
*Figure: a reciprocating steam engine in operation — the same figure introduced in Day 1, §1.5*

> **Deck 2, slide 13, important terms.**
> - **Single Acting Engine:** Work is done on only one side of the piston (one working stroke per revolution).
> - **Double Acting Engine:** Work is done on both sides of the piston (two working strokes per revolution).
> - **Engine Indicator:** Traces the actual P–V diagram.
> - **Planimeter:** Instrument used to measure the area of the P–V diagram.
> - **Dynamometer:** Instrument used to measure the torque.
> - **Tachometer:** Instrument used to measure the speed of the engine.

![a double-acting engine, schematic](pt2-04-engine-doubleacting-schematic.png)
*Figure: a double-acting engine, schematic, Deck 2 slide 13*

![an engine fitted with an indicator, tracing the P–V diagram](pt2-05-engine-indicator-diagram.png)
*Figure: an engine fitted with an indicator, tracing the P–V diagram, Deck 2 slide 13*

A single-acting engine delivers one power stroke per revolution of the crankshaft; a double-acting engine, with steam admitted alternately to both faces of the piston, delivers two. This single fact — the number of power strokes per revolution, $n$ — is the first thing every formula below needs, since it converts a per-stroke geometric quantity into a per-minute rate.

### 2.3.1 Volume displacement

> **Deck 2, slide 14.**
> **Concept:** The volume swept by the piston per unit time (m³/s or m³/min).
>
> **1. If piston rod is neglected:**
> $$V_D = 2\left[\frac{\pi D^2}{4}LN\right] = \frac{\pi D^2 LN}{2}$$
>
> **2. If piston rod is considered:**
> $$V_D = \left[\frac{\pi D^2}{4}LN\right] + \left[\frac{\pi}{4}(D^2-d^2)LN\right] = 2\left[\frac{\pi D^2}{4}LN\right] - \left(\frac{\pi d^2}{4}LN\right)$$
>
> where $D$ = cylinder diameter, $d$ = piston rod diameter, $L$ = stroke length, $N$ = speed in RPM.

The factor of 2 in the rod-neglected form is exactly the double-acting engine's two power strokes per revolution: each stroke sweeps the full bore area $\pi D^2/4$ over the stroke length $L$, and a double-acting engine does this on both the forward and return stroke. Once the piston rod is considered, one face of the piston — the one the rod passes through — sweeps a smaller *annular* area, $\pi(D^2-d^2)/4$, rather than the full bore; the two equivalent forms of the second formula are just two ways of writing "full-bore area plus rod-reduced area" versus "twice full-bore area minus the rod's own area."

### 2.3.2 Power and friction

> **Deck 2, slide 15.**
>
> **1. Indicated Power ($P_{ind}$):** Power developed inside the cylinder.
> $$P_{ind} = P_{mi}\cdot V_D$$
> where $P_{mi}$ = mean indicated pressure.
>
> **2. Brake Power ($P_b$):** Useful power available at the shaft.
> $$P_b = P_{mb}\cdot V_D \qquad \text{or} \qquad P_b = \frac{2\pi TN}{60}$$
> where $P_{mb}$ = brake mean effective pressure, $T$ = torque in kN·m.
>
> **3. Friction Power ($P_f$):**
> $$P_f = P_{ind} - P_b$$

Indicated power is measured from inside the cylinder — the actual pressure–volume work the steam does on the piston, traced by the indicator instrument named above and integrated (historically, by a planimeter) into a mean effective pressure. Brake power is what the engine actually delivers at the output shaft, measured externally by a dynamometer. The gap between the two is friction power: the mechanical losses inside the engine itself — piston-ring friction, bearing friction, and so on — that never leave the cylinder as useful shaft work. This is the same "indicated versus brake versus friction" structure used everywhere in reciprocating-machine performance, from steam engines to internal combustion engines.

### 2.3.3 Efficiencies

> **Deck 2, slide 16.**
>
> **1. Mechanical Efficiency ($e_m$):**
> $$e_m = \frac{P_b}{P_{ind}}$$
>
> **2. Indicated and Brake Thermal Efficiencies ($e_{ti}$, $e_{tb}$):**
> $$e_{ti} = \frac{P_{ind}}{\dot m_s(h_1-h_{f2})} \qquad\text{and}\qquad e_{tb} = \frac{P_b}{\dot m_s(h_1-h_{f2})}$$
>
> **3. Indicated and Brake Engine Efficiencies ($e_{ei}$, $e_{eb}$):**
> $$e_{ei} = \frac{P_{ind}}{\dot m_s(h_1-h_2)} \qquad\text{and}\qquad e_{eb} = \frac{P_b}{\dot m_s(h_1-h_2)}$$
>
> **4. Equivalent Rankine Cycle Efficiency ($e_{rc}$):**
> $$e_{rc} = \frac{h_1-h_2}{h_1-h_{f2}}$$

Four different denominators appear across these four quantities, and keeping them apart is the entire point of this section. $h_{f2}$ is the saturated-liquid enthalpy at the exhaust pressure; $h_2$, by contrast, is the *isentropic* exhaust enthalpy at that same pressure — the state you would reach by expanding the entering steam ideally, at constant entropy, down to exhaust pressure.

**Thermal efficiency** ($e_{ti}$, $e_{tb}$) divides real power output by $\dot m_s(h_1-h_{f2})$ — the heat that would have to be supplied to carry feedwater at exhaust conditions up to the engine's actual inlet state. This is a genuine "useful output over total heat input" ratio, the same structure as any cycle thermal efficiency.

**Engine efficiency** ($e_{ei}$, $e_{eb}$) divides the same real power output by $\dot m_s(h_1-h_2)$ instead — the *ideal Rankine work* available between the same inlet state and the same exhaust pressure. This says nothing about how much heat was supplied; it says only how closely the real engine's output tracked what a perfect, isentropic expansion between the same two pressures would have delivered. This is precisely the "Rankine cycle ratio" concept named in the introduction to this pack, and it reappears for turbines in §2.4 below under the same name in spirit if not in this deck's exact wording.

**Equivalent Rankine cycle efficiency** ($e_{rc}$) is neither of the above — it contains no measured power output at all. It is the thermal efficiency of the *ideal comparison cycle itself*: the isentropic work $h_1-h_2$ divided by the heat $h_1-h_{f2}$ that a perfect engine at these same pressure limits would need. It is a benchmark to measure the real engine against, not a statement about the real engine.

One consequence worth stating explicitly, since it is easy to lose track of algebraically: $e_{tb} = e_m \times e_{eb} \times e_{rc}$, and similarly $e_{ti} = e_{ei}\times e_{rc}$. Brake thermal efficiency is the product of three independent inefficiencies stacked in series — how much of the ideal Rankine work the mechanical hardware delivers to the shaft ($e_m$), how close the actual expansion tracks the ideal one ($e_{eb}/e_m$... more directly, $e_{eb}$ already folds in $e_m$), and how good the ideal comparison cycle itself is ($e_{rc}$) — which is exactly why a board question can ask for any one of the four and expect you to know which of the other three feed into it.

### Worked example: steam engine 1, indicated horsepower in two horsepower conventions

> **Deck 2, slide 20.**
> The crankshaft of a double acting steam engine rotates at 220 rpm. The bore and stroke of the steam engine is 300 mm and 450 mm and the mean effective pressure acting upon the piston is 4 kg/cm². Find the indicated horsepower developed in the cylinder.

**Solution.**

**Given data.** $N=220$ rpm; double-acting ($n=2$ power strokes per revolution); $D=300$ mm $=30$ cm $=0.3$ m; $L=450$ mm $=0.45$ m; $P_{mi}=4$ kg/cm².

**Piston area.**
$$A = \frac{\pi}{4}(30\ \text{cm})^2 = 706.86\ \text{cm}^2 = 0.070686\ \text{m}^2$$

**Total power strokes per minute.**
$$N_s = 2\times N = 2\times 220 = 440\ \text{strokes/min}$$

**Method A: metric horsepower (PS), the unit natural to a mep given in kg/cm².** Using $1$ PS $= 75$ kgf·m/s $= 4500$ kgf·m/min:
$$\text{IHP} = \frac{P_{mi}(\text{kg/cm}^2)\times L(\text{m})\times A(\text{cm}^2)\times N_s}{4500} = \frac{4\times 0.45\times 706.86\times 440}{4500} = \frac{559{,}833.12}{4500} = \mathbf{124.41\ PS}$$

**Method B: SI power, then converted to mechanical (imperial) horsepower.** Converting the mep first, $P_{mi} = 4\times 98.0665 = 392.266$ kPa:
$$IP(\text{kW}) = \frac{P_{mi}(\text{kPa})\times L(\text{m})\times A(\text{m}^2)\times N_s}{60} = \frac{392.266\times 0.45\times 0.070686\times 440}{60} = 91.50\ \text{kW}$$
$$\text{IHP} = \frac{91.50\ \text{kW}}{0.7457\ \text{kW/hp}} = \mathbf{122.71\ hp}$$

**Notes.** These two answers, 124.41 and 122.71, are *not* the same quantity rounded two different ways — they are two genuinely different definitions of horsepower. Metric horsepower (PS), built from $75$ kgf·m/s, equals about 735.5 W; mechanical or "imperial" horsepower, the one behind the 0.7457 kW conversion, equals about 745.7 W. A problem stated with mep in kg/cm² is signaling the metric-horsepower convention, and reaching for the 0.7457 conversion out of habit — the one drilled into most students first — will produce a self-consistent-looking but numerically wrong answer. Check which "horsepower" a board question is actually asking for before converting.

### Worked example: steam engine 2, four efficiencies from one set of engine data

> **Deck 2, slide 24.**
> A 350 mm × 450 mm engine running at 260 rpm has an entrance steam condition of 2 MPa and 230 °C and exit at 0.1 MPa. The steam consumption is 2000 kg/hr and mechanical efficiency is 88 %. If indicated mean effective pressure is 600 kPa, determine: (a) indicated thermal efficiency; (b) brake thermal efficiency; (c) indicated engine efficiency; (d) brake engine efficiency.

**Solution.**

**Given data and conversions.** $D=0.35$ m, $L=0.45$ m, $N=260$ rpm, double-acting ($N_s=2N=520$ strokes/min); $P_{mi}=600$ kPa; $\eta_m=0.88$; $\dot m_s = 2000/3600 = 0.5556$ kg/s.

**Piston area and indicated/brake power.**
$$A = \frac{\pi}{4}(0.35)^2 = 0.096211\ \text{m}^2$$
$$IP = \frac{P_{mi}\cdot L\cdot A\cdot N_s}{60} = \frac{600\times 0.45\times 0.096211\times 520}{60} = 225.13\ \text{kW}$$
$$BP = \eta_m\times IP = 0.88\times 225.13 = 198.12\ \text{kW}$$

**Steam properties.** Inlet (2 MPa, 230 °C, superheated): $h_1=2849.60$ kJ/kg, $s_1=6.4423$ kJ/kg·K. Exhaust saturation (0.1 MPa): $h_{f,2}=417.46$, $h_{fg,2}=2258.00$ kJ/kg; $s_{f,2}=1.3026$, $s_{fg,2}=6.0568$ kJ/kg·K.

**Isentropic exhaust state**, $s_{2s}=s_1$:
$$x_{2s} = \frac{6.4423-1.3026}{6.0568} = 0.8486\ (84.86\%), \qquad h_{2s} = 417.46+0.8486(2258.00) = 2333.56\ \text{kJ/kg}$$

**Ideal Rankine work and heat supplied.**
$$w_{ideal} = h_1-h_{2s} = 2849.60-2333.56 = 516.04\ \text{kJ/kg} \quad\Rightarrow\quad \dot P_{ideal} = \dot m_s w_{ideal} = 0.5556\times 516.04 = 286.69\ \text{kW}$$
$$\dot Q_{in} = \dot m_s(h_1-h_{f,2}) = 0.5556\times(2849.60-417.46) = 1351.19\ \text{kW}$$

**(a) Indicated thermal efficiency.**
$$\eta_{ith} = \frac{IP}{\dot Q_{in}} = \frac{225.13}{1351.19} = \mathbf{0.1666\ (16.66\%)}$$

**(b) Brake thermal efficiency.**
$$\eta_{bth} = \frac{BP}{\dot Q_{in}} = \eta_m\times \eta_{ith} = 0.88\times 16.66\% = \mathbf{0.1466\ (14.66\%)}$$

**(c) Indicated engine efficiency.**
$$\eta_{i,engine} = \frac{IP}{\dot P_{ideal}} = \frac{225.13}{286.69} = \mathbf{0.7853\ (78.53\%)}$$

**(d) Brake engine efficiency.**
$$\eta_{b,engine} = \frac{BP}{\dot P_{ideal}} = \eta_m\times \eta_{i,engine} = 0.88\times 78.53\% = \mathbf{0.6911\ (69.11\%)}$$

**Notes.** This example is the cleanest illustration in either deck of the denominator distinction from §2.3.3: (a) and (b) divide by $\dot Q_{in}=1351.19$ kW, the heat that would need to be supplied; (c) and (d) divide by $\dot P_{ideal}=286.69$ kW, the ideal Rankine power at these same pressure limits — a much smaller number, since it excludes the heat spent merely raising feedwater at exhaust conditions up to the boiling point at inlet pressure. Dividing the same numerator by two very differently sized denominators is exactly why the engine efficiencies (c, d) come out several times larger than the thermal efficiencies (a, b), and a board question that asks for "thermal efficiency" when it means "engine efficiency," or vice versa, is testing precisely this.

### Worked example: steam engine 3, working entirely in English units and per-pound quantities

> **Deck 2, slide 28.**
> A steam engine delivers an output of 300 HP under the following conditions: initial steam pressure, 180 psia; exhaust pressure, 2.46 psia; initial steam temperature, 400 °F; mechanical efficiency, 88 %; steam consumption, 12 lb per IHP-hr. Calculate: (a) thermal efficiency based on BHP; (b) Rankine efficiency; (c) engine efficiency.

**Solution.**

**Given data.** $P_1=180$ psia, $T_1=400$ °F (superheated), $P_2=2.46$ psia, $\eta_m=0.88$, steam rate $=12$ lb/IHP·hr.

**Steam table properties.** Inlet: $h_1=1220.4$ BTU/lb, $s_1=1.5833$ BTU/lb·R. Exhaust saturation (2.46 psia): $h_{f,2}=101.5$, $h_{fg,2}=1018.0$ BTU/lb; $s_{f,2}=0.1912$, $s_{fg,2}=1.7161$ BTU/lb·R.

**Isentropic exhaust state**, $s_{2s}=s_1$:
$$x_{2s} = \frac{1.5833-0.1912}{1.7161} = 0.8112\ (81.12\%), \qquad h_{2s} = 101.5+0.8112(1018.0) = 927.30\ \text{BTU/lb}$$

**Ideal Rankine work and heat supplied, per pound.**
$$w_{Rankine} = h_1-h_{2s} = 1220.4-927.30 = 293.10\ \text{BTU/lb}, \qquad q_{in} = h_1-h_{f,2} = 1220.4-101.5 = 1118.90\ \text{BTU/lb}$$

**Actual work output, per pound of steam.** With 1 (mechanical) horsepower-hour $= 2545$ BTU, and a steam rate of 12 lb per IHP-hr:
$$w_i = \frac{2545\ \text{BTU/IHP·hr}}{12\ \text{lb/IHP·hr}} = 212.08\ \text{BTU/lb} \qquad\text{(indicated work per pound)}$$
$$w_b = \eta_m\times w_i = 0.88\times 212.08 = 186.63\ \text{BTU/lb} \qquad\text{(brake work per pound)}$$

**(a) Thermal efficiency based on BHP.**
$$\eta_{b,th} = \frac{w_b}{q_{in}} = \frac{186.63}{1118.90} = \mathbf{0.1668\ (16.68\%)}$$

**(b) Rankine efficiency.**
$$\eta_{Rankine} = \frac{w_{Rankine}}{q_{in}} = \frac{293.10}{1118.90} = \mathbf{0.2620\ (26.20\%)}$$

**(c) Engine efficiency.**
$$\eta_{i,engine} = \frac{w_i}{w_{Rankine}} = \frac{212.08}{293.10} = \mathbf{0.7236\ (72.36\%)}, \qquad \eta_{b,engine} = \frac{w_b}{w_{Rankine}} = \frac{186.63}{293.10} = \mathbf{0.6368\ (63.68\%)}$$

**Notes.** "Rankine efficiency" here is exactly the equivalent Rankine cycle efficiency $e_{rc}$ of §2.3.3, under its more common board-exam name — a useful reminder that the same quantity turns up under different labels in different sources, and it is the *ratio*, $(h_1-h_2)/(h_1-h_{f2})$, that identifies it, not the name attached to it.

The stated 300 HP output is never actually used to reach any of the three answers — every quantity above is computed per pound of steam and stays that way throughout, since the three efficiencies asked for are all ratios that do not require a total mass flow rate at all. This is worth noticing on its own: a problem statement's numbers are not a checklist to be consumed one by one, and a board question will sometimes hand you a figure that is there to establish the scenario (or to compute a *different* quantity than the one you're being asked for) rather than one every sub-question needs.

### 2.3.5 The steam turbine, qualitatively revisited, and Willan's Law

> **Deck 2, slide 17, the steam turbine.**
> - **Definition:** A prime mover for the conversion of heat energy of steam into work on a revolving shaft, utilizing fluid acceleration principles in jet and vane machinery.
> - **Working Principle:** Steam coming from the nozzles strikes the rotating blades fitted on a disc mounted on a shaft. A dynamic pressure is produced, rotating both shaft and blades.
> - **Classification (according to principle of operation):** Impulse Turbine; Reaction Turbine; Combination of both (Impulse-Reaction).

![impulse turbine versus reaction turbine, stages and pressure/velocity behavior, Deck 2 slide 17](pt2-06-impulse-vs-reaction-turbine.png)
*Figure: impulse turbine versus reaction turbine, stages and pressure/velocity behavior, Deck 2 slide 17*

This figure is the quantitative companion to Day 1's impulse-versus-reaction discussion (§1.5): notice how, in the impulse column, the pressure curve falls entirely across the fixed nozzle and stays flat across the moving buckets, while the velocity curve spikes at the nozzle and decays as the moving blades absorb its momentum; the reaction column instead shows pressure falling gradually across both stator and rotor, matched by velocity rising gradually across both — the direct visual confirmation of "the moving blades are themselves shaped like nozzles" from Day 1.

> **Deck 2, slide 19, Willan's Law (steam consumption).**
> **Definition:** When the power is varied by throttling only, the mass of steam used by the engine varies proportionally as the indicated power.
> **The Willan's Line equation:** $\dot m_s = y = mx + b$, where $\dot m_s$ is steam consumption (kg/hr), $x$ is the load (kW), $m$ is the slope, and $b$ is the steam consumption at zero load.

![the Willan's line: steam flow against load, Deck 2 slide 19](pt2-07-willans-line-graph.png)
*Figure: the Willan's line — steam flow against load, Deck 2 slide 19*

Willan's Law says steam consumption against load is a straight line, not a line through the origin — there is a non-zero steam consumption even at zero load ($b$), which represents the steam needed to overcome friction and keep the engine turning with no useful output at all. The line's negative-load x-intercept, visible in the figure as the dashed extension crossing the horizontal axis at $-130$ MW in that particular example, has no physical meaning as an operating point; it is simply where the algebraic line crosses zero steam flow, useful only for finding the line's equation, never for reading an operating condition off it.

## 2.4 Turbine performance analysis

> **Deck 2, slide 18.**
>
> **1. Ideal Turbine Work ($W_{ti}$):**
> $$W_{ti} = \dot m_s(h_1-h_2)$$
>
> **2. Actual Turbine Work ($W_{ta}$):**
> $$W_{ta} = \dot m_s(h_1-h_{2a}) \qquad \text{— if the actual exit state } h_{2a}\text{ is known directly}$$
> $$W_{ta} = \dot m_s(h_1-h_2)\,\eta_s \qquad \text{— if only a stage (isentropic) efficiency } \eta_s\text{ is given, applied to the ideal drop}$$
>
> **3. Turbine Power Output ($P_t$):**
> $$P_t = \dot m_s(h_1-h_2)\,\eta_t$$
>
> **4. Electrical or Generator Efficiency ($e_{gen}$):**
> $$e_{gen} = \frac{\text{Generator Output}}{\text{Turbine Output}}$$
>
> **5. Combined or Overall Thermal Efficiency ($e_{tc}$):**
> $$e_{tc} = \frac{\text{Generator Output}}{\dot m_s(h_1-h_{f2})} = \frac{(h_1-h_2)\,\eta_t\,\eta_g}{h_1-h_{f2}}$$

**A clarification on item 2, above what the slide states.** The source slide writes the stage-efficiency version of actual turbine work with the symbol $h_{2a}$ reused inside it, which reads as double-counting an efficiency already baked into an "actual" enthalpy. What the formula means, and what is used consistently in the worked examples below, is this: there are two independent routes to the same actual work, depending on which piece of information a problem hands you. If the actual exit enthalpy $h_{2a}$ is already known — from a measured exit state, or backed out from a heat balance elsewhere in the plant — use it directly against $h_1$. If instead only an isentropic (stage) efficiency is given, apply it to the *isentropic* enthalpy drop $h_1-h_2$, not to an already-actual one. Never apply an efficiency to an enthalpy drop that is already actual.

This whole section is structurally identical to the steam engine's power-and-efficiency section above it, with turbine power output playing the role of brake power and the turbine/generator efficiencies playing the role of mechanical efficiency — which is unsurprising, since a turbine-generator set is doing the same job as a steam engine, converting the same kind of ideal Rankine work into the same kind of real shaft output, through a different mechanism. The combined thermal efficiency $e_{tc}$ is this section's version of the steam engine's $e_{tb}$: real *electrical* output over the heat that would be needed to raise feedwater at exhaust conditions to the actual inlet state, with the turbine's isentropic efficiency $\eta_t$ and the generator's electrical efficiency $\eta_g$ both folded into the numerator's expanded form.

**A synthesis worth having ready before Day 2's worked examples, and before Problem Set `#2`.** A turbine or engine problem that gives you inlet conditions, a measured power output, and separately a condenser-side heat balance (cooling-water flow and temperature rise) is really handing you two independent routes to the same exhaust state, and the trick is knowing which route answers which sub-question. The turbine's own steady-flow energy balance — actual power divided by mass flow, subtracted from $h_1$ — gives you the *actual exhaust enthalpy* directly, with no need to know the exhaust pressure first. Separately, the condenser's heat balance (§2.5.1 below) lets you back out the *saturated-liquid enthalpy* at the condenser's operating pressure from the cooling-water side, and a saturated-liquid enthalpy fixes a pressure and a temperature uniquely on the saturation table — which is how an "exhaust pressure and temperature" question gets answered even when no pressure was given anywhere in the problem statement. Once the exhaust pressure is known, an isentropic exhaust enthalpy can be found from the same entropy as the inlet, giving the ideal Rankine work and, from it, the engine or Rankine cycle ratio described in §2.3.3. This chain — turbine energy balance, then condenser heat balance, then steam-table lookup, then isentropic comparison — is exactly the sequence a "condensing turbine test" problem is built to walk you through, and it is worth having rehearsed before you meet one.

### Worked example: turbine 1, actual exhaust state from a given stage efficiency

> **Deck 2, slide 32.**
> A steam turbine with 90 % stage efficiency receives steam at 7 MPa and 550 °C and exhausts at 20 kPa. Determine: (a) the actual exhaust enthalpy; (b) actual turbine work; (c) quality of exhaust.

**Solution.**

**Given data.** $P_1 = 7$ MPa, $T_1=550$ °C, $P_2=20$ kPa, $\eta_t = 0.90$.

**Steam properties.** Inlet (7 MPa, 550 °C, superheated): $h_1=3530.90$ kJ/kg, $s_1=6.9486$ kJ/kg·K. Exhaust saturation (20 kPa): $h_{f,2}=251.40$, $h_{fg,2}=2357.50$ kJ/kg; $s_{f,2}=0.8320$, $s_{fg,2}=7.0765$ kJ/kg·K.

**Ideal (isentropic) expansion**, $s_{2s}=s_1$:
$$x_{2s} = \frac{s_1-s_{f,2}}{s_{fg,2}} = \frac{6.9486-0.8320}{7.0765} = 0.86435\ (86.44\%)$$
$$h_{2s} = h_{f,2}+x_{2s}h_{fg,2} = 251.40+0.86435(2357.50) = 2289.11\ \text{kJ/kg}$$
$$W_{ideal} = h_1-h_{2s} = 3530.90-2289.11 = 1241.79\ \text{kJ/kg}$$

**(b) Actual turbine work.**
$$W_{actual} = \eta_t \times W_{ideal} = 0.90 \times 1241.79 = \mathbf{1117.61\ kJ/kg}$$

**(a) Actual exhaust enthalpy.**
$$h_{2,actual} = h_1 - W_{actual} = 3530.90-1117.61 = \mathbf{2413.29\ kJ/kg}$$

**(c) Actual exhaust quality.**
$$x_{2,actual} = \frac{h_{2,actual}-h_{f,2}}{h_{fg,2}} = \frac{2413.29-251.40}{2357.50} = \mathbf{0.9170\ (91.70\%)}$$

**Notes.** Notice the actual exhaust ends up *drier* than the isentropic exhaust would have been (91.70 % versus the ideal 86.44 %) — a real, irreversible expansion generates entropy, which for an expansion into the wet region shows up as extra enthalpy retained in the steam relative to the ideal case, and therefore a higher quality. This is a useful sanity check to run on every actual-versus-ideal exhaust comparison: for an expansion, actual quality should come out higher than isentropic quality, never lower.

### Worked example: turbine 2, power output from a direct steady-flow energy balance

> **Deck 2, slide 35.**
> A steam turbine receives 32 kg of steam per minute with an enthalpy of 3714 kJ/kg and velocity of 30 m/s. It leaves the turbine at 27 m/s and 3064 kJ/kg enthalpy. The radiation loss is 88,620 kJ/hr. Find the kW output.

**Solution.**

**Given data and conversions.** $\dot m = 32/60 = 0.5333$ kg/s; $h_1=3714$ kJ/kg, $V_1=30$ m/s; $h_2=3064$ kJ/kg, $V_2=27$ m/s; $\dot Q_{loss} = 88{,}620/3600 = 24.6167$ kW.

**Governing equation.** The full steady-flow energy equation for a control volume around the turbine, with elevation change neglected and heat transfer treated as a loss:
$$\dot W_{out} = \dot m\left[(h_1-h_2) + \frac{V_1^2-V_2^2}{2000}\right] - \dot Q_{loss}$$

**Step 1: enthalpy drop.**
$$\Delta h = h_1-h_2 = 3714-3064 = 650\ \text{kJ/kg}$$

**Step 2: kinetic energy change.**
$$\Delta ke = \frac{V_1^2-V_2^2}{2000} = \frac{30^2-27^2}{2000} = \frac{900-729}{2000} = 0.0855\ \text{kJ/kg}$$

**Step 3: specific work output.**
$$w = \Delta h + \Delta ke = 650 + 0.0855 = 650.0855\ \text{kJ/kg}$$

**Step 4: net power output.**
$$\dot W_{gross} = \dot m \cdot w = 0.533333 \times 650.0855 = 346.7123\ \text{kW}$$
$$\dot W_{out} = \dot W_{gross} - \dot Q_{loss} = 346.7123 - 24.6167 = \mathbf{322.10\ kW}$$

**Notes.** The kinetic-energy term contributes only 0.0855 kJ/kg against an enthalpy drop of 650 kJ/kg — about one part in seven and a half thousand. This is the general case for a turbine's *inlet and outlet* velocities (as opposed to the velocities inside a single nozzle passage, which can be enormous, as §2.2's worked example showed): the large kinetic energies live briefly inside the nozzle and blade passages and are extracted as work along the way, so what remains at the turbine's overall inlet and exit connections is comparatively small. Dropping the kinetic-energy correction entirely in a turbine power calculation, unless a problem's numbers make it obviously significant, is a defensible simplification — but showing that it *is* small, as done here, is better practice than assuming it away without checking.

### Worked example: turbine 3, Willan's Line for a turbine-generator unit

> **Deck 2, slide 38.**
> A small steam turbine generator power plant of 5000 kW capacity has a full load steam rate of 6.0 kg of steam per kW-hr, no load steam consumption may be taken as 10 % of the full load steam consumption. (a) Write the equation of the Willan's line of this turbine. (b) At 60 % rated load, calculate the hourly steam consumption of this unit.

**Solution.**

**Preliminary calculations.**
$$\dot m_{FL} = L_{FL}\times \omega_{FL} = 5000\ \text{kW}\times 6.0\ \text{kg/kW·hr} = 30{,}000\ \text{kg/hr}$$
$$\dot m_0 = 0.10\times \dot m_{FL} = 0.10\times 30{,}000 = 3000\ \text{kg/hr}$$

**(a) The Willan's line equation.** With $x$ = load (kW) and $y$ = total steam consumption (kg/hr), the two known points are $(0, 3000)$ — no load — and $(5000, 30{,}000)$ — full load.
$$m = \frac{y_2-y_1}{x_2-x_1} = \frac{30{,}000-3000}{5000-0} = \frac{27{,}000}{5000} = 5.4\ \text{kg/kW·hr}$$
$$y - 3000 = 5.4(x-0) \qquad\Longrightarrow\qquad \boxed{y = 5.4x + 3000}$$

**(b) Steam consumption at 60 % rated load.**
$$x = 0.60\times 5000 = 3000\ \text{kW}$$
$$y = 5.4(3000) + 3000 = 16{,}200+3000 = \mathbf{19{,}200\ kg/hr}$$

![the Willan's line for this turbine, marking the no-load and 60%-load points, Deck 2 slide 43](pt2-13-willans-line-worked-example-graph.png)
*Figure: the Willan's line for this turbine, marking the no-load and 60%-load points, Deck 2 slide 43*

**Notes.** This is the same two-point line-fitting exercise as any other linear-performance curve — a fan or pump characteristic, a boiler's Willan's line — and the method generalizes directly: given any two operating points, find the slope, then use either point in the point-slope form. The plotted graph is a useful check that the computed point (3000 kW, 19,200 kg/hr) actually lies on the straight line drawn through the two given points, which it does.

---

## 2.5 Steam condensers, quantitatively

Day 1, §1.7 already introduced the surface-versus-jet distinction and the condenser-efficiency ratio; that qualitative picture is not repeated here. This section picks up where it left off: a formal heat balance, the vacuum-efficiency metric actually used in practice, and — building past what either deck states outright — a complete sizing procedure that carries a condenser from a heat load through to a physical number of tubes of a physical length.

### 2.5.1 Heat balance and vacuum efficiency

> **Deck 2, slide 46, condenser performance analysis.**
>
> **1. Heat Balance in the Condenser.** Concept: heat absorbed by water equals heat rejected by steam.
> $$M_w C_{pw}(t_2-t_1) = \dot m_s(h_s-h_f)$$
>
> **2. Vacuum Efficiency ($e_v$):**
> $$e_v = \frac{P_{atm}-P_{sat}}{P_{atm}-P_{total}}$$
> where $P_{atm}$ = atmospheric pressure, $P_{sat}$ = saturation pressure at given temperature inside condenser, $P_{total}$ = total condenser pressure.

The heat balance is the condenser's own steady-flow energy equation, cooling-water side set equal to steam side: $M_w C_{pw}(t_2-t_1)$ is the sensible heat picked up by the circulating water between its inlet and outlet, and $\dot m_s(h_s-h_f)$ is the heat given up by the steam condensing from its entering enthalpy $h_s$ down to saturated liquid, $h_f$, at the condenser pressure. This single equation is the tool used throughout this section, and it is the same tool named in the turbine synthesis note at the end of §2.4 — condenser-side data is often the only route to an exhaust condition a turbine problem never states directly.

**A discrepancy between this deck's own formula slide and its own worked example, worth flagging rather than silently resolving.** As printed above, $e_v = (P_{atm}-P_{sat})/(P_{atm}-P_{total})$ does not reduce to a sensible efficiency. If $P_{total}$ is read the natural way, as the actual absolute pressure inside the condenser, then $P_{atm}-P_{total}$ is the *actual* vacuum reading and $P_{atm}-P_{sat}$ is the *maximum theoretically achievable* vacuum (reached only if there were zero air leakage, so the condenser pressure equalled the pure-steam saturation pressure exactly). The maximum achievable vacuum is always at least as large as the actual one, so this ratio is the actual vacuum's reciprocal, and comes out *greater than or equal to* 100 % — not a usable efficiency. The worked example two slides later computes the same quantity the opposite way round, actual over maximum, and reaches a sensible answer under 100 %. The formula almost certainly has its numerator and denominator transposed on the slide; the version to use, and the one the worked example below follows, is
$$e_v = \frac{P_{vac,actual}}{P_{vac,max}} = \frac{P_{atm}-P_{total}}{P_{atm}-P_{sat}}$$

### Worked example: condenser 1, vacuum efficiency

> **Deck 2, slide 47.**
> Determine the vacuum efficiency of a surface condenser that operates at a vacuum of 635 mmHg and exhaust steam enters the condenser at 45.81 °C. The barometric pressure is 760 mmHg.

**Solution.**

**Given data.** $P_{baro}=760$ mmHg; $P_{vac,actual}=635$ mmHg; $T=45.81$ °C.

**Maximum theoretical vacuum.** The maximum achievable vacuum occurs when the condenser's absolute pressure equals the saturation pressure of steam at the given temperature — the case with no air present at all. At 45.81 °C, $P_{sat}=75.01$ mmHg.
$$P_{vac,max} = P_{baro}-P_{sat} = 760-75.01 = \mathbf{684.99\ mmHg}$$

**Vacuum efficiency**, actual over maximum:
$$\eta_{vac} = \frac{P_{vac,actual}}{P_{vac,max}}\times 100\% = \frac{635}{684.99}\times 100\% = \mathbf{92.70\%}$$

**Notes.** The 7.3 % shortfall from 100 % is entirely attributable to air leaking into the condenser (through shaft seals, flange joints, and similar paths under vacuum) and raising the total pressure above the pure-steam saturation value. A poorly maintained condenser with worsening air in-leakage shows falling vacuum efficiency well before any other symptom — this is one of the standard indirect diagnostics for air-removal-system performance in a real plant.

### 2.5.2 Condenser design: sizing the heat-transfer surface

Neither concept slide in Deck 2 states the log-mean temperature difference formula or the tube-sizing relations directly — they appear only inside the worked example that follows, used but never separately defined. Because Problem Set `#2` asks for a condenser to be *designed*, not merely audited, this subsection formalizes those relations as their own toolkit before working the example, consolidated from the pattern of that example's own solution steps.

**Log-mean temperature difference.** A condenser's hot side — the condensing steam — sits at a single, constant saturation temperature $T_{sat}$ throughout, while the cooling water rises from $t_{in}$ to $t_{out}$. The temperature difference driving heat transfer is therefore not constant along the tube, and the correct *average* driving difference, for any exchanger where one side is isothermal, is the log-mean temperature difference:
$$\theta_1 = T_{sat}-t_{in}, \qquad \theta_2 = T_{sat}-t_{out}, \qquad \text{LMTD} = \frac{\theta_1-\theta_2}{\ln(\theta_1/\theta_2)}$$

**Required heat-transfer area.**
$$A = \frac{Q_c}{U \times \text{LMTD}}$$
where $Q_c$ is the total heat rejected (from the heat balance, §2.5.1) and $U$ is the overall heat-transfer coefficient.

**Finding $U$ when it is not simply given.** Both decks' own worked examples treat $U$ as a supplied constant. Where a problem instead gives film coefficients directly, $U$ has to be built up from the individual resistances in series — the water-side film, the tube-wall conduction, and the steam-side film — added as a flat-plate (rather than curved-wall) approximation when a problem specifies that simplification:
$$\frac{1}{U_{clean}} = \frac{1}{h_i} + \frac{x_{wall}}{k_{wall}} + \frac{1}{h_o}$$
where $h_i$ and $h_o$ are the inside and outside film coefficients, $x_{wall}$ is the tube wall thickness, and $k_{wall}$ is the tube material's thermal conductivity. A real condenser accumulates scale and biological fouling on its surfaces over time, degrading heat transfer below this clean-tube value; where a problem gives a fouling allowance as a fractional coefficient reduction, apply it directly to get the effective design coefficient, $U_{effective} = U_{clean}\times(1-\text{fouling fraction})$.

**Tube count and length, from the water side.** Once $A$ is known, sizing the tube bundle uses the water's volumetric flow rate, the chosen (or given) tube-side velocity, and the tube's actual flow geometry:
$$\text{tube ID} = \text{OD} - 2\times(\text{wall thickness})$$
$$a_t = \frac{\pi}{4}(\text{ID})^2 \qquad\text{(flow area of one tube)}$$
$$N = \frac{\dot V_w}{a_t \times v_{water}} \qquad\text{(number of tubes, per pass, for the chosen velocity } v_{water})$$
$$A = N \times \pi \times \text{OD} \times L \qquad\Longrightarrow\qquad L = \frac{A}{N\times \pi\times \text{OD}}$$
For a multi-pass condenser, the water crosses the same physical tube count once per pass, so the tube count found from the velocity relation above is the count *per pass*; the *total* number of physical tubes in the bundle is that number multiplied by the number of passes.

### Worked example: condenser 2, complete surface-condenser design

> **Deck 2, slide 50.**
> A 10,000-kW turbine generator uses 10 lb of steam per kW-hr at rated load. Steam supply pressure, 650 psia; temperature, 700 °F; and vacuum in the surface condenser, 29 in referred to a 30 in barometer; temperature of inlet circulating water, 60 °F; outlet water, 72 °F; and no subcooling of condensate. Mechanical efficiency of generator is 92 %. The condenser tubes are ¾ in OD; thickness, 0.049 in; water velocity in tubes, 7 fps. Assuming no losses. Find: (a) gallons of circulating water required per minute; (b) condenser tube surface, ft²; (c) number of tubes for two-pass condenser; (d) length of tubes in feet. (Use $U=700$ BTU/hr·ft²·°F.)

**Solution.**

**Given data.** $P_e=10{,}000$ kW; steam rate $w_s=10$ lb/kW·hr; $P_1=650$ psia, $T_1=700$ °F; condenser vacuum $29$ in Hg referred to a 30 in Hg barometer $\Rightarrow P_2 = 30-29=1$ in Hg abs $=0.4912$ psia; $t_{in}=60$ °F, $t_{out}=72$ °F; $\eta_g=0.92$; tube OD $=0.75$ in, thickness $=0.049$ in; $v_w=7$ ft/s; two passes; $U=700$ BTU/hr·ft²·°F.

**Preliminary calculations.**
$$\dot m_s = 10{,}000\ \text{kW}\times 10\ \text{lb/kW·hr} = 100{,}000\ \text{lb/hr}$$

From steam tables at $P_1=650$ psia, $T_1=700$ °F: $h_1=1349.9$ BTU/lb.

**Turbine work per pound of steam**, from the electrical output and mechanical efficiency (electrical output $\div$ (steam rate $\times \eta_g$) gives work per pound consumed):
$$w_t = \frac{3412.14\ \text{BTU/kW·hr}}{10\ \text{lb/kW·hr}\times 0.92} = 370.88\ \text{BTU/lb}$$

**Enthalpy entering the condenser.**
$$h_2 = h_1-w_t = 1349.9-370.88 = 979.02\ \text{BTU/lb}$$

**Condensate enthalpy and heat rejected.** At $P_2=1$ in Hg abs, $T_{sat}=79.03$ °F, $h_{f,2}=47.07$ BTU/lb (no subcooling, so condensate leaves exactly at this saturated-liquid value).
$$q_c = h_2-h_{f,2} = 979.02-47.07 = 931.95\ \text{BTU/lb}, \qquad Q_c = 100{,}000\times 931.95 = 93{,}195{,}000\ \text{BTU/hr}$$

**(a) Gallons of circulating water per minute.**
$$\dot m_w = \frac{Q_c}{c_p(t_{out}-t_{in})} = \frac{93{,}195{,}000}{1.0\times(72-60)} = 7{,}766{,}250\ \text{lb/hr}$$
$$\text{gpm} = \frac{7{,}766{,}250\ \text{lb/hr}}{8.333\ \text{lb/gal}\times 60\ \text{min/hr}} = \mathbf{15{,}533\ gpm}$$

**(b) Condenser tube surface area.**
$$\theta_1 = T_{sat}-t_{in} = 79.03-60 = 19.03\ °F, \qquad \theta_2 = T_{sat}-t_{out} = 79.03-72 = 7.03\ °F$$
$$\text{LMTD} = \frac{19.03-7.03}{\ln(19.03/7.03)} = 12.05\ °F$$
$$A = \frac{Q_c}{U\times \text{LMTD}} = \frac{93{,}195{,}000}{700\times 12.05} = \mathbf{11{,}048\ ft^2}$$

**(c) Number of tubes for a two-pass condenser.**
$$\text{ID} = 0.75-2(0.049) = 0.652\ \text{in} = 0.05433\ \text{ft}, \qquad a_t = \frac{\pi}{4}(0.05433)^2 = 0.002319\ \text{ft}^2$$
$$\dot V_w = \frac{7{,}766{,}250\ \text{lb/hr}}{62.34\ \text{lb/ft}^3\times 3600\ \text{s/hr}} = 34.61\ \text{ft}^3/\text{s}$$
$$n_p = \frac{\dot V_w}{a_t\times v_w} = \frac{34.61}{0.002319\times 7} \approx 2132\ \text{tubes per pass}$$
$$N = 2\times 2132 = \mathbf{4264\ tubes\ total}$$

**(d) Length of tubes.**
$$\text{Surface area per tube} = \pi\times \text{OD}\times L = \pi\times\left(\frac{0.75}{12}\right)\times L = 0.19635\,L$$
$$L = \frac{A}{N\times\pi\times\text{OD}} = \frac{11{,}048}{4264\times 0.19635} = \mathbf{13.20\ ft}$$

**Notes.** This is the full sizing chain assembled in §2.5.2 above, worked start to finish: heat balance to find the total load, LMTD to find the correct average driving temperature difference, area from the heat-transfer rate equation, and finally tube count and length from the water-side velocity constraint. Every one of the four sub-answers depends on every calculation before it, which is exactly why a design problem like this is graded on showing the chain, not just the final numbers — an error in the LMTD propagates directly into the area, the tube count, and the tube length that follow it. Note also that the "assuming no losses" instruction is what licenses computing $w_t$ directly from the electrical output and steam rate without a separate turbine-efficiency figure — a different problem that specifies a turbine or generator efficiency *in addition to* an already-realistic steam rate would be double-counting a loss already implicit in that steam rate, so check which losses a given steam rate has and has not already absorbed before applying another efficiency on top of it.

## 2.6 The boiler feed pump, quantitatively

Day 1, §1.9 introduced the feed pump and its basic work formula. This section adds the one term that formula was missing — pump efficiency — and a full worked example.

> **Deck 2, slide 56, feedwater pump analysis and formulas.**
> **Definition:** A device used to pump boiler feedwater from low condenser pressure up to high boiler drum pressure.
>
> **1. Pump Work ($W_P$):**
> $$W_P = m(h_2-h_1) \qquad\text{or}\qquad W_P = m\,v_1(P_2-P_1)$$
> where $v_1$ = specific volume, $P_1$ = entrance pressure, $P_2$ = exit pressure.
>
> **2. Power Input of the Pump ($W_{P,in}$):**
> $$W_{P,in} = \frac{\text{Pump Work}}{\text{Pump Efficiency}} = \frac{m(h_2-h_1)}{e_p}$$

The two forms of pump work in item 1 are the same idealization used throughout the cycle-analysis material: treating the feedwater as an incompressible liquid, so $\Delta h \approx v\,\Delta P$ across the pump, with $v_1$ (the specific volume at the pump's *inlet*, essentially unchanging through the process) standing in for the true specific volume at every point in the compression. Item 2 is new here and is exactly what turns an idealized, isentropic pump-work figure into a realistic power draw — real pumps are not isentropic, and the efficiency in the denominator (rather than a multiplication, since work put *in* by an inefficient pump is *more* than the ideal figure, not less) accounts for the difference.

### Worked example: boiler feed pump, pump work under a pressure-loss allowance

> **Deck 2, slide 57.**
> A superheat steam Rankine Cycle has turbine inlet conditions of 17.5 MPa and 530 °C expand in a turbine to 0.007 MPa. The turbine and pump polytropic efficiencies are 0.9 and 0.7 respectively, pressure losses between the pump and the turbine inlet are 1.5 MPa. What should be the pump work in kJ/kg?

**Solution.**

**Given data.** $P_{turb,in}=17.5$ MPa; $T_1=530$ °C; $P_{cond}=P_1$ (pump suction) $=0.007$ MPa; $\Delta P_{loss}=1.5$ MPa; $\eta_p=0.70$.

**Pump discharge pressure.** The pump must supply enough pressure to overcome both the turbine's actual inlet requirement and everything lost to friction in the piping between the pump and that inlet:
$$P_2 = P_{turb,in}+\Delta P_{loss} = 17.5+1.5 = 19.0\ \text{MPa} = 19{,}000\ \text{kPa}$$
$$\Delta P_{pump} = P_2-P_1 = 19{,}000-7 = 18{,}993\ \text{kPa}$$

**Steam table property.** At the pump inlet, saturated liquid at $P_1=7$ kPa: $v_f = 0.0010074$ m³/kg.

**Ideal (isentropic) pump work.**
$$w_{p,s} = v_f\times\Delta P_{pump} = 0.0010074\times 18{,}993 = 19.133\ \text{kJ/kg}$$

**Actual pump work**, using the given pump efficiency:
$$w_p = \frac{w_{p,s}}{\eta_p} = \frac{19.133}{0.70} = \mathbf{27.33\ kJ/kg}$$

**Notes.** The pressure-loss allowance is what makes this example worth including over a bare-minimum pump-work calculation: the pump has to be sized against the pressure the turbine actually sees at its own inlet, plus whatever the piping between them consumes, not against the turbine's nominal inlet pressure alone. Sizing a feed pump against the nameplate turbine-inlet pressure while ignoring line losses is a standard way to undersize it in practice, and a standard trap in a problem that states a loss figure and expects it used.

## 2.7 The draught system, quantitatively

Day 1, §1.10 introduced forced, induced, and balanced draught qualitatively, with Deck 1's own diagrams. Deck 2 draws the same three systems again, more schematically, directly alongside the quantitative formulas below — reproduced here because they are the figures actually paired with this section's source slides, not because the systems themselves are being reintroduced.

> **Deck 2, slide 61, natural draught.**
> **Function:** Combustion in the boiler requires supply of sufficient quality of air and removal of exhaust gases. The circulation of air caused by difference in pressure is known as draught.
> **Natural Draught:** Provided by the chimney or stack, relying on the density difference between hot inside gas and cold outside air. Limitation: modern plants have high rates of heat transfer and draught losses are very high — used only for small boilers.

![natural draught, relying on chimney height and the air/gas density difference, Deck 2 slide 61](pt2-08-natural-draft-chimney-schematic.png)
*Figure: natural draught, relying on chimney height and the air/gas density difference, Deck 2 slide 61*

> **Deck 2, slide 62, mechanical draught systems.**
> Most boilers now depend on mechanical draught equipment rather than natural draught because it is much more economical and not subject to outside air conditions.
> - **Induced Draught (ID):** Uses an ID fan to remove flue gases from the furnace and force exhaust up the stack. Almost all ID furnaces operate with a slightly negative pressure.
> - **Forced Draught (FD):** Forcing air into the furnace by means of a fan (FD fan) and ductwork. Usually puts the furnace under a positive pressure.
> - **Balanced Draught:** Common with larger boilers. The ID fan works in conjunction with the FD fan, allowing the furnace pressure to be maintained slightly below atmospheric.

![induced draught system, Deck 2 slide 62](pt2-09-induced-draught-diagram.png)
*Figure: induced draught system, Deck 2 slide 62*

![forced draught system, Deck 2 slide 62](pt2-10-forced-draught-diagram.png)
*Figure: forced draught system, Deck 2 slide 62*

![balanced draught system, Deck 2 slide 62](pt2-11-balanced-draught-diagram.png)
*Figure: balanced draught system, Deck 2 slide 62*

> **Deck 2, slide 63, chimneys.**
> **Chimney:** A gas passage normally made of bricks and concrete used to expel gases to the atmosphere. **Stack:** the name given to a steel chimney.
> **Functions of a chimney:** to dispose of exhaust gases at a suitable height so that no pollution will occur in the vicinity; to produce the necessary draft required for the flow of the gases.

![an industrial chimney (stack) in operation](pt2-12-chimney-photo.png)
*Figure: an industrial chimney (stack) in operation, Deck 2 slide 63*

### 2.7.1 Draft and fan power

> **Deck 2, slide 64.**
>
> **1. Theoretical Natural Draft ($Z_w$, in mm of water):**
> $$Z_w = 353\,H\left(\frac{1}{T_a}-\frac{1}{T_g}\right)$$
>
> **2. Fan Power ($P_{fan}$):**
> $$P_{fan} = \frac{Q\cdot \Delta P_{draft}}{\eta_{fan}}$$

$T_a$ and $T_g$ must be *absolute* temperatures (kelvin) here, since the formula is built on the ideal-gas density difference between ambient air and hot flue gas, and density is only proportional to $1/T$ when temperature is measured from absolute zero. The constant 353 folds together standard air density, standard pressure, and a mm-of-water unit conversion into one number, in the same spirit as the constants noted in Day 3's boiler-rating formulas — a board-accepted, unit-specific figure rather than something to be re-derived from first principles under exam pressure.

### 2.7.2 Chimney sizing

> **Deck 2, slides 65–66, chimney performance formulas.**
>
> **1. Density of Air ($\rho_a$):** $\ \rho_a = P/(R_a T_a)$
> **2. Density of Flue Gas ($\rho_g$):** $\ \rho_g = P/(R_g T_g)$
> **3. Draft Head ($h_w$):** $\ h_w = (\rho_a-\rho_g)H$, where $H$ = height of the chimney.
> **4. Volume Flow Rate of Flue Gas ($Q_g$):** $\ Q_g = \dot m_g R_g T_g / P$
> **5. Theoretical Velocity of Flue Gas ($V_t$):** $\ V_t = \sqrt{2g(h_w/\rho_g)}$
> **6. Actual Velocity of the Flue Gas ($V_a$):** $\ V_a = (0.30\text{ to }0.50)\times V_t$ — actual velocity runs 30 to 50 % of the theoretical velocity.
> **7. Chimney Diameter ($D$):** $\ Q_g = \text{Area}\times V_a = \left(\dfrac{\pi D^2}{4}\right)V_a \ \Longrightarrow\ D = \sqrt{\dfrac{4Q_g}{\pi V_a}}$ (for a tapering chimney, use the smallest diameter, at the top).

**A units note that is easy to trip over.** Item 3's draft head, as written, has no explicit gravitational acceleration or water-density term in it at all — just a density difference times a height, which by itself has units of kg/m² (a mass loading, not a pressure). This is not a missing conversion factor; it works out correctly because 1 kgf/m² is numerically identical to 1 mm of water column, a coincidence that follows directly from water's density being exactly 1000 kg/m³ in the older, weight-based (kgf) engineering unit system these formulas come from. Computed this way, $h_w$ lands directly in millimetres of water without any further conversion — which is exactly why item 5's velocity formula has to *reintroduce* $g$ explicitly, converting that same mm-of-water figure into a true pressure difference before it can appear correctly inside a $\sqrt{2\Delta P/\rho}$ relation. If you instead work a draft problem in full, unit-consistent SI throughout — computing a true pressure difference as $\Delta P = \rho\, g\, h$ from the start, the way the second worked example below does on its cross-check — item 5's formula should *not* have an extra $g$ inserted, since the pressure term already carries one. Mixing the two conventions inside a single calculation, multiplying by $g$ twice or not at all, is the single most likely place to lose a factor of 9.81 in a draft problem.

Item 6's 30–50 % derating from theoretical to actual velocity exists because the theoretical velocity formula assumes an idealized, frictionless draft; real duct friction, bends, and the resistance of the boiler passages themselves absorb most of the theoretical driving head before the gas ever reaches free flow in the stack. Sizing a chimney or duct at the full theoretical velocity, rather than the derated actual figure, would produce a badly undersized cross-section.

### Worked example: draft system 1, a forced draft fan

> **Deck 2, slide 67.**
> A large forced draft fan is handling air at 101.325 kPa, 40 °C under a velocity and static head of 12 mm water gauge and 165 mm water gauge respectively. The power input to the fan is 50 kW and fan efficiency is 65 %. Local gravitational acceleration is 9.67 m/s². Find: (a) volume of air handled, m³/s; (b) if the initial velocity is negligible, find the final velocity.

**Solution.**

**Given data.** $P=101.325$ kPa; $T=40$ °C $=313.15$ K; velocity head $h_v=12$ mm WG; static head $h_s=165$ mm WG; $P_{input}=50$ kW; $\eta_{fan}=0.65$; $g=9.67$ m/s² (local, not standard); $\rho_w=1000$ kg/m³; $R_{air}=0.287$ kJ/kg·K.

**Preliminary calculations.**
$$\rho_{air} = \frac{P}{R\cdot T} = \frac{101.325}{0.287\times 313.15} = 1.1274\ \text{kg/m}^3$$
$$h_t = h_v+h_s = 12+165 = 177\ \text{mm WG} = 0.177\ \text{m WG}$$
$$P_{total} = \rho_w\, g\, h_t = 1000\times 9.67\times 0.177 = 1711.59\ \text{Pa} = 1.71159\ \text{kPa}$$

**Net air power output.**
$$P_{air} = P_{input}\times \eta_{fan} = 50\times 0.65 = 32.50\ \text{kW} = 32{,}500\ \text{W}$$

**(a) Volume of air handled.**
$$Q = \frac{P_{air}}{P_{total}} = \frac{32{,}500}{1711.59} = \mathbf{18.99\ m^3/s}$$

**(b) Final velocity**, from the velocity-head component alone. Converting the velocity head to a true pressure,
$$P_v = \rho_w\, g\, h_v = 1000\times 9.67\times 0.012 = 116.04\ \text{Pa}$$
and, using $P_v = \tfrac12 \rho_{air}v_2^2$ with $v_1=0$:
$$v_2 = \sqrt{\frac{2P_v}{\rho_{air}}} = \sqrt{\frac{2\times 116.04}{1.1274}} = \sqrt{205.85} = \mathbf{14.35\ m/s}$$

**Notes.** This solution deliberately works in full, unit-consistent SI throughout — converting every head in mm of water directly to a true pressure via $\rho_w g h$ before using it — rather than the kgf-shortcut form flagged in §2.7.2. It is included specifically as the "long way" cross-check referred to there: notice that item (b) uses $v=\sqrt{2P/\rho}$ with *no* extra factor of $g$, because $P_v$ here is already a true pressure in Pa. The local gravitational acceleration, 9.67 m/s² rather than the standard 9.81, is a genuine given condition here (representing a specific site, at altitude or latitude), not a typo — always use the value a problem actually states over the standard-conditions default when one is given.

### Worked example: draft system 2, chimney sizing at sea level and at altitude

> **Deck 2, slide 70.**
> A boiler needs a smoke stack 2.54 cm water draft at sea level. Other data is as follows: average air temperature, 15.5 °C; barometer reading, 101.325 kPa; boiler flue gas temperature entering stack, 260 °C; flue gas flow rate, 45.36 kg/s; flue gas density, 0.7202 kg/m³. Determine: (a) stack height and diameter at sea level; (b) stack height and diameter if the plant is located 5000 ft above sea level.

**Solution.**

**Part (a): stack height and diameter at sea level.**

Air density at sea level, from the ideal gas law with $T_a=15.5$ °C $=288.65$ K:
$$\rho_{a,1} = \frac{P_1}{R_a T_a} = \frac{101{,}325}{287\times 288.65} \approx 1.2232\ \text{kg/m}^3$$

Draft pressure required, converting 2.54 cm of water to a true pressure:
$$\Delta P = \rho_w\, g\, h_w = 1000\times 9.81\times 0.0254 = 249.174\ \text{Pa}$$

Stack height, from $\Delta P = g\, H_1(\rho_{a,1}-\rho_{g,1})$:
$$249.174 = 9.81\times H_1\times(1.2232-0.7202) = 4.9344\, H_1 \quad\Longrightarrow\quad H_1 = \mathbf{50.50\ m}$$

Stack diameter, from the volumetric flow and a standard design velocity of 7.62 m/s (25 ft/s) where none is otherwise specified:
$$Q_1 = \frac{\dot m_g}{\rho_{g,1}} = \frac{45.36}{0.7202} \approx 62.98\ \text{m}^3/\text{s}, \qquad A_1 = \frac{Q_1}{V} = \frac{62.98}{7.62} \approx 8.265\ \text{m}^2$$
$$D_1 = \sqrt{\frac{4A_1}{\pi}} \approx \mathbf{3.24\ m}$$

**Part (b): stack height and diameter at 5000 ft above sea level.**

At 5000 ft (1524 m), standard atmospheric pressure has fallen to about $P_2\approx 84.31$ kPa. Since gas density is directly proportional to pressure at constant temperature:
$$\Delta\rho_2 = (\rho_{a,1}-\rho_{g,1})\times\frac{P_2}{P_1} = 0.5030\times\frac{84.31}{101.325} \approx 0.4185\ \text{kg/m}^3, \qquad \rho_{g,2} = 0.7202\times\frac{84.31}{101.325}\approx 0.5993\ \text{kg/m}^3$$

Stack height at altitude, for the same 2.54 cm water draft requirement:
$$H_2 = \frac{\Delta P}{g\,\Delta\rho_2} = \frac{249.174}{9.81\times 0.4185} \approx \mathbf{60.69\ m}$$

Stack diameter at altitude:
$$Q_2 = \frac{45.36}{0.5993} \approx 75.69\ \text{m}^3/\text{s}, \qquad A_2 = \frac{75.69}{7.62} \approx 9.933\ \text{m}^2, \qquad D_2 = \sqrt{\frac{4A_2}{\pi}} \approx \mathbf{3.56\ m}$$

**Notes.** Both the required height and the required diameter grow at altitude — 50.50 m to 60.69 m, and 3.24 m to 3.56 m — and both changes trace back to the same cause: thinner air at altitude means a smaller density difference between the hot flue gas and the surrounding air, which weakens the natural buoyancy effect the chimney relies on, so a taller stack is needed to recover the same draft pressure. Separately, the same thinner atmosphere also lowers the flue gas's own density, which for a *fixed mass* flow rate means a *larger volumetric* flow rate, requiring a wider stack to hold the design velocity. A single change in ambient conditions drives both results outward, through two distinct mechanisms, in the same direction — worth having as a sanity check when a part (b) of this style of problem comes out smaller than part (a), which would signal an arithmetic error.

## 2.8 Self-check for Day 2

**Q1.** A convergent-only nozzle and a convergent-divergent nozzle are both fed from the same high-pressure steam supply and discharge to the same low exit pressure. Which one is capable of producing the higher exit velocity, and why?

*The convergent-divergent nozzle. A convergent nozzle alone can accelerate flow only up to sonic velocity, reached at its narrowest section (the exit); reaching supersonic velocity requires the duct to widen again past that point, which only the diverging section provides.*

**Q2.** An engine's indicated engine efficiency and its equivalent Rankine cycle efficiency are both reported for the same test. Which one changes if the engine's mechanical friction increases, and which stays the same?

*Indicated engine efficiency, $P_{ind}/\dot P_{ideal}$, is unaffected by a purely mechanical (friction) change, since $P_{ind}$ is measured inside the cylinder, before friction losses occur. Brake engine efficiency would fall. The equivalent Rankine cycle efficiency, $e_{rc}=(h_1-h_2)/(h_1-h_{f2})$, involves no measured engine output at all — it is a property of the ideal comparison cycle's pressure limits alone, and does not change with the real engine's mechanical condition.*

**Q3.** In the turbine synthesis note (§2.4), why can actual exhaust enthalpy be found from the turbine's own energy balance without first knowing the exhaust pressure, while finding the exhaust *pressure* itself requires the condenser's heat balance instead?

*The turbine's steady-flow energy balance relates enthalpies and power directly — $h_2 = h_1 - w_{actual}$ — with no pressure term appearing anywhere in it, so it fixes $h_2$ regardless of what pressure that enthalpy happens to occur at. Pressure is fixed by finding the *saturated-liquid* enthalpy at the condenser exit (a different, lower enthalpy on the same isobar) from the cooling-water-side heat balance, and a saturated-liquid enthalpy corresponds to exactly one saturation pressure and temperature on the steam tables — that lookup is where the pressure comes from.*

**Q4.** A condenser's fouling factor is reported to derate its overall coefficient by 30 %. Would ignoring this and using the clean-tube $U$ instead lead to an oversized or an undersized condenser?

*Undersized. A higher (clean, un-derated) $U$ used in $A = Q/(U\cdot\text{LMTD})$ produces a smaller calculated area than the fouled condenser will actually need to reject the same heat load — the condenser would be built too small for how it will actually perform once fouling sets in.*

**Q5.** Why does the actual flue-gas velocity in a chimney design get taken as only 30 to 50 % of the theoretical velocity, rather than the full theoretical figure?

*The theoretical velocity formula assumes an idealized, frictionless draft head converting entirely to kinetic energy. In practice, duct friction, bends, and resistance through the boiler passages themselves consume most of the available draft head before the gas reaches free flow, so only a fraction of the theoretical velocity is actually realized.*

---

# Day 3: Boiler Performance Metrics, Ratings, and the Energy Balance Audit

## 3.1 What this day is for

Day 1 introduced the boiler as one link in the energy-conversion chain. Today returns to it specifically and builds two things on top of that introduction: first, a family of fourteen related performance and rating quantities — how much heat the fuel supplies, how much of it the steam actually absorbs, and how that compares against a rating fixed by the boiler's physical size; second, the full eight-loss energy-balance audit that opens the single number "boiler efficiency" into eight individually diagnosable pieces. The first half is built from a small number of ideas applied fourteen ways, and several of the fourteen answer superficially similar questions with meaningfully different numbers — board problems trade on that similarity. The second half is the appropriate capstone for the entire pack: an eight-step full audit of a coal-fired boiler, the single most demanding worked example either source deck contains, held until last for exactly that reason.

## 3.2 Heat input

> **Deck 1, slide 25.**
> - **Concept:** The total thermal energy introduced into the boiler system by burning fuel.
> - **1. Heat Supplied by Fuel ($Q_s$):**
> $$Q_s = m_f \cdot q_h$$
> where $m_f$ = mass of fuel, $q_h$ = higher heating value of fuel (HHV).
> - **Context:** This is the raw energy available before any losses occur.

Everything that follows in this day is either a piece of this quantity's fate — how much of $Q_s$ reaches the steam versus how much is lost — or a way of rating the equipment that processes it. Keep $Q_s$ as the reference point the rest of the day measures against.

## 3.3 Heating surface and rated boiler horsepower

> **Deck 1, slide 26.**
> - **2. Boiler Heating Surface ($HS$):** The total area, in m², through which the heated water and hot gases exchange heat.
> - **Formula, Horizontal Return Fire Tube Boiler (HRT):**
> $$HS = \tfrac{1}{2}(A_1 + A_2) + \tfrac{2}{3}(A_3 - A_4)$$
> where $A_1 = \pi D L$ (shell area; $D$ = shell diameter, $L$ = length), $A_2 = \pi d_i L N$ (inside area of all tubes; $d_i$ = tube inside diameter, $N$ = number of tubes), $A_3 = \dfrac{\pi D^2}{4}$ (rear head area), and $A_4 = \dfrac{\pi d_o^2 N}{4}$ (cross-sectional area of the tube bank; $d_o$ = tube outside diameter).
> - **3. Rated Boiler Horsepower:** The manufacturer's rating, equal to the heating surface in m² divided by a standard constant.
> $$\text{Rated Bo.HP} = \frac{HS\ [\text{m}^2]}{0.91}\ \text{(water tube)} \qquad \text{Rated Bo.HP} = \frac{HS\ [\text{m}^2]}{1.1}\ \text{(fire tube)}$$

The one-half and two-thirds coefficients inside the $HS$ formula are worth flagging explicitly: they are empirical allowances for the fraction of each geometric surface that is actually effective at transferring heat, fixed by code convention for this boiler type, not derived from first principles. Do not look for a physical justification beyond "this is the accepted correction factor for an HRT boiler's geometry." The rated horsepower that follows from $HS$ is likewise a sizing convention rather than a thermodynamic quantity — it tells you what the manufacturer's nameplate says the unit should produce, based purely on its physical dimensions.

## 3.4 Developed boiler horsepower, percent rating, and ASME evaporation units

> **Deck 1, slide 27.**
> - **4. Developed Boiler Horsepower:**
> $$\text{Developed Bo.HP} = \frac{m_s(h_s - h_f)}{35{,}322}$$
> where $m_s$ = mass of steam, kg/hr; $h_s$ = enthalpy of steam, kJ/kg; $h_f$ = enthalpy of feedwater, kJ/kg. One boiler horsepower equals 35,322 kJ/hr.
> - **5. Percent Rating:**
> $$\%\ \text{Rating} = \frac{\text{Developed Boiler HP}}{\text{Rated Boiler HP}}$$
> - **6. ASME Evaporation Units:**
> $$\text{ASME Evaporation Units} = m_s(h_s - h_f)$$

Rated and developed boiler horsepower answer two different questions and routinely disagree by a factor of two or more, which is the board trap this pair of definitions sets up. Rated horsepower comes from geometry alone — what the nameplate says, fixed the day the boiler was manufactured. Developed horsepower comes from what the unit is actually producing right now, computed from the measured steam rate and enthalpy rise. A percent rating well above 100 % is not an error; it means the unit is being pushed harder than its conservative nameplate figure, which Example 1 below will show numerically.

## 3.5 Factor of evaporation and equivalent evaporation

> **Deck 1, slide 28.**
> - **7. Factor of Evaporation ($FE$):**
> $$FE = \frac{h_s - h_f}{2257}$$
> **Context:** The actual heat absorption per kilogram of steam, divided by the latent heat of vaporization of water at 100 °C (2257 kJ/kg). This gives a standard basis for comparing boilers operating at different pressures.
> - **8. Equivalent Evaporation:**
> $$\text{Equivalent Evaporation} = m_s \cdot FE$$
> **Context:** The mass of water that would be evaporated if the same heat transfer were applied to water at 100 °C and atmospheric pressure.

These two quantities solve a genuine comparison problem: two boilers running at different pressures and steam temperatures absorb a different amount of heat per kilogram of steam, so their steaming rates in kg/hr are not directly comparable measures of thermal duty. Normalizing by the reference enthalpy rise at 100 °C and atmospheric pressure — 2257 kJ/kg — converts any boiler's actual performance into an equivalent rate at that one common, standard condition, which is what makes cross-boiler comparison meaningful.

## 3.6 Boiler economy and efficiency

> **Deck 1, slide 29.**
> - **9. Actual Specific Evaporation (Boiler Economy):**
> $$\text{Bo. Economy} = \frac{m_s}{m_f}\ \left[\frac{\text{kg steam}}{\text{kg fuel}}\right]$$
> - **10. Equivalent Specific Evaporation:**
> $$\text{Equivalent Specific Evaporation} = \text{Bo. Economy} \times FE = \frac{m_s}{m_f} \times FE$$
> - **11. Boiler Efficiency (Overall Thermal Efficiency), no reheater or blowdown:**
> $$\eta_B = \frac{m_s(h_s - h_f)}{m_f\, q_h}$$
> **Context:** The most critical performance metric — the ratio of useful heat output to the total heat input from the fuel. It measures the boiler's ability to transfer heat from the furnace into the water and steam.

Boiler economy is the simplest possible fuel-to-steam ratio, kilograms of steam produced per kilogram of fuel burned, and it says nothing on its own about the quality of that steam. Multiplying by $FE$ normalizes it the same way equivalent evaporation normalized the steaming rate, producing a figure comparable across boilers at different operating pressures. Boiler efficiency, $\eta_B$, is $Q_s$'s useful fate (heat that reached the steam) divided by its total supply (heat the fuel could release) — it is the fraction of §3.2's reference quantity that actually did its job, and §3.10 onward is entirely about finding where the rest of it went.

## 3.7 Advanced efficiencies: net, boiler-and-furnace, and grate

> **Deck 1, slide 30.**
> - **12. Net Boiler Efficiency:**
> $$\eta_{B,net} = \frac{m_s(h_s - h_f) - \text{Energy consumed by accessories}}{m_f\, q_h}$$
> **Context:** Accounts for the parasitic load — auxiliary power for fans, pumps, and pulverizers — required to run the boiler's own equipment.
> - **13. Boiler and Furnace Efficiency:**
> $$\eta_{BF} = \frac{m_s(h_s - h_f)}{m_f\, q_h - m_{ash}\, q_{h,ash}}$$
> **Context:** A more refined efficiency that accounts for unburned carbon lost in the ash.
> - **14. Grate Efficiency:**
> $$\eta_{grate} = 1 - \frac{q_{ash}}{q_h}$$
> **Context:** Specifically measures the effectiveness of combustion on a stoker grate, highlighting losses from combustible material remaining in the ash.

Each of these three refinements moves a different loss out of the boiler's assigned blame. Net efficiency charges the boiler for the power its own auxiliaries consume, which the basic $\eta_B$ ignores entirely. Boiler-and-furnace efficiency does the opposite for unburned fuel: it excuses the boiler for energy that never combusted at all, by subtracting that unburned energy from the denominator before dividing, so the boiler is judged only on how well it transferred the heat that was actually released. Grate efficiency narrows the focus further, to the combustion equipment specifically. Which of the four efficiency figures — basic, net, boiler-and-furnace, or grate — a given problem wants is determined entirely by which denominator or which additional data the problem statement hands you; read the given data before reaching for a formula.

## 3.8 Worked Example 1: boiler rating and equivalent evaporation

### Statement

> A steam generator having 153.4 m² of heating surface has a steaming capacity of 6800 kg/hr. Steam is generated at 1.75 MPa and 250 °C from 138 °C feedwater. Determine:
> a. manufacturer's rated boiler horsepower
> b. operating (developed) boiler horsepower
> c. percentage rating
> d. equivalent evaporation

### Solution

**Given.** $HS = 153.4$ m², $m_s = 6800$ kg/hr, steam at 1.75 MPa and 250 °C, feedwater at 138 °C.

**Properties from the steam tables.**
- Enthalpy of feedwater at 138 °C: $h_f \approx 580.5$ kJ/kg
- Enthalpy of superheated steam at 1.75 MPa, 250 °C: $h_s \approx 2913.8$ kJ/kg
- 1 boiler horsepower = 35,322 kJ/hr; latent heat of evaporation from and at 100 °C = 2257 kJ/kg

**a. Manufacturer's rated boiler horsepower.** This is a water-tube unit implicitly, given the pressure and temperature (an HRT fire-tube boiler could not reach 1.75 MPa), so the 0.91 m²-per-hp constant applies:
$$\text{Rated Bo.HP} = \frac{153.4}{0.91} = \mathbf{168.57\ hp}$$

**b. Operating (developed) boiler horsepower.** First find the total heat absorbed by the steam per hour, then convert to horsepower.
$$Q_s = m_s(h_s - h_f) = 6800 \times (2913.8 - 580.5) = 15{,}866{,}440\ \text{kJ/hr}$$
$$\text{Operating Bo.HP} = \frac{15{,}866{,}440}{35{,}322} = \mathbf{449.19\ hp}$$

**c. Percentage rating.**
$$\%\ \text{Rating} = \frac{449.19}{168.57} \times 100 = \mathbf{266.47\ \%}$$

**d. Equivalent evaporation.**
$$\text{Equivalent Evaporation} = \frac{Q_s}{2257} = \frac{15{,}866{,}440}{2257} = \mathbf{7029.88\ kg/hr}$$

### Notes

The feedwater enthalpy at 138 °C. The compressed-liquid approximation $h_f \approx c_p T = 4.187 \times 138 = 577.8$ kJ/kg is close to the value used above, and $h_f$ at 138 °C from the saturation table is about 580.4 kJ/kg — either route lands within half a percent of the figure this solution uses, which is the general behavior of "compressed-liquid enthalpy equals $h_f$ at the same temperature" for water at moderate pressures.

Reading the 266 % rating. The unit is developing 449 hp against a nameplate figure of 169 hp, more than two and a half times its rated capacity. Because the equivalent evaporation, 7029.88 kg/hr, exceeds the actual steaming rate of 6800 kg/hr, this boiler's factor of evaporation is $7029.88/6800 \approx 1.034$: each kilogram of steam absorbed slightly more heat than the 2257 kJ/kg reference figure, which is expected at 1.75 MPa and 250 °C rather than at the reference condition of 100 °C and atmospheric pressure.

## 3.9 Worked Example 2: heating-surface contributions

### Statement

> A steam generator equipped with a superheater and economizer received feedwater at 141 °C. After a temperature rise to 163 °C in the economizer, the water entered the boiler and was evaporated at 4.5 MPa, 97 % dry. It then passed through a superheater at 480 °C and 4.4 MPa. What percent of the total heat did each of the three surfaces — economizer, boiler, superheater — contribute?

### Solution

**Property estimates**, using the compressed-liquid approximation $h \approx c_p T$ with $c_p = 4.187$ kJ/kg·°C where relevant.

**State 1 (entering economizer):** feedwater at 141 °C.
$$h_1 \approx 4.187 \times 141 = 590.37\ \text{kJ/kg}$$

**State 2 (entering boiler):** feedwater at 163 °C.
$$h_2 \approx 4.187 \times 163 = 682.48\ \text{kJ/kg}$$

**State 3 (leaving boiler):** wet steam at 4.5 MPa, 97 % dry ($x = 0.97$). From the steam tables, $h_f = 1087.5$ kJ/kg and $h_{fg} = 1712.9$ kJ/kg:
$$h_3 = h_f + x\,h_{fg} = 1087.5 + 0.97(1712.9) = 2749.0\ \text{kJ/kg}$$

**State 4 (leaving superheater):** superheated steam at 4.4 MPa, 480 °C. From the steam tables, $h_4 \approx 3396.3$ kJ/kg.

**Heat added per kilogram of steam, by surface.**
$$q_{total} = h_4 - h_1 = 3396.3 - 590.37 = 2805.93\ \text{kJ/kg}$$
$$q_{econ} = h_2 - h_1 = 682.48 - 590.37 = 92.11\ \text{kJ/kg}$$
$$q_{boiler} = h_3 - h_2 = 2749.0 - 682.48 = 2066.52\ \text{kJ/kg}$$
$$q_{super} = h_4 - h_3 = 3396.3 - 2749.0 = 647.30\ \text{kJ/kg}$$

**Percentage contributions.**
$$\text{Economizer} = \frac{92.11}{2805.93}\times 100 = \mathbf{3.28\ \%}$$
$$\text{Boiler} = \frac{2066.52}{2805.93}\times 100 = \mathbf{73.65\ \%}$$
$$\text{Superheater} = \frac{647.30}{2805.93}\times 100 = \mathbf{23.07\ \%}$$

### Notes

On the compressed-liquid approximation used here. Using $h_f$ from the saturation table at 141 °C instead gives about 593.7 kJ/kg against the approximation's 590.37 kJ/kg, a difference of roughly 0.6 %. Because the economizer's contribution is computed as a small difference between two large enthalpy numbers ($h_2 - h_1$), that small error has a proportionally larger effect on the economizer percentage than on the boiler or superheater figures. If a problem specifically asks for this style of split, pulling $h_f$ from the table rather than approximating is the more defensible choice, and either way it is worth stating which one was used.

On the small pressure drop between boiler and superheater. The problem gives 4.5 MPa in the boiler and 4.4 MPa at the superheater exit — a realistic frictional pressure loss across the superheater tubing. It has almost no effect on enthalpy at this magnitude but is worth noticing, since a purely ideal-cycle treatment would model the boiler-plus-superheater as one strictly isobaric process.

The result itself is the useful takeaway: roughly three-quarters of the total heat added goes into evaporation inside the boiler proper, roughly a quarter into superheating, and only about 3 % into the economizer. That the economizer's duty is small does not make it uneconomical — its heat comes from flue gas that would otherwise be discarded up the stack, so even a small recovered duty is close to free.

## 3.10 The first-law statement of an energy audit

> **Deck 1, slide 32, introduction to boiler energy audits.**
> - **The Goal:** To understand exactly where every unit of heat energy from the fuel goes.
> - **The Principle:** Based on the First Law of Thermodynamics (Conservation of Energy).
>   - Heat In (Fuel) = Heat Out (Useful Steam) + Total Heat Losses

![the boiler energy balance, fuel in versus steam out and losses, Deck 1 slide 32](day4-02-energy-audit-sankey-diagram.png)
*Figure: the boiler energy balance, fuel in versus steam out and losses, Deck 1 slide 32*

![a plant engineer conducting a boiler inspection](day4-01-energy-audit-engineer-photo.png)
*Figure: a plant engineer conducting a boiler inspection*

This is nothing more than the first law applied to the boiler as a control volume, stated in the plainest possible terms: energy in equals energy out, with "out" split into the fraction that did useful work (raised steam) and the fraction that escaped as loss. Every quantity from here to the end of this day is either the useful term or one piece of the loss term — and this section's own diagram, redrawn as a formatted table at the end of §3.15, is what Problem Set `#2` means by a "complete heat balance sheet."

## 3.11 Two ways to measure efficiency: direct and indirect

> **Deck 1, slide 33.** To conduct an energy audit, engineers calculate boiler efficiency using two distinctly different methods: the Direct Method (Input–Output Method) and the Indirect Method (Heat Loss Method).

> **Deck 1, slide 34, the direct method.**
> - **Concept:** Simply measures what you put in versus what you get out. It treats the boiler as a "black box."
> $$\eta_{direct} = \frac{m_s(h_s - h_f)}{m_f \cdot GCV} \times 100$$
> - **Parameters required:** $m_s$ (steam generated, kg/hr), $m_f$ (fuel consumed, kg/hr), $h_s$ and $h_f$ (enthalpies), $GCV$ (gross calorific value of fuel).
> - **Pros and cons:** Quick and simple, but zero diagnostic value — it tells you *if* you are losing efficiency, but not *why*.

> **Deck 1, slide 35, the indirect method.**
> - **Concept:** Instead of measuring useful output, this method measures all the individual energy losses and subtracts them from 100 %.
> $$\eta_{indirect} = 100\ \% - (L_1 + L_2 + L_3 + L_4 + L_5 + L_6 + L_7 + L_8)$$
> - **The power of the indirect method:** It forces the engineer to identify and quantify exactly where the thermal energy is escaping, directly highlighting areas for maintenance or operational tuning.

![the eight losses of the indirect method, Deck 1 slide 35](day4-03-indirect-method-8losses-diagram.png)
*Figure: the eight losses of the indirect method, Deck 1 slide 35*

Notice that $\eta_{direct}$ is algebraically identical to $\eta_B$ from §3.6 — same numerator, same denominator, same result. The indirect method is not a competing formula for the same physical quantity computed a different way by coincidence; it is a deliberate second route to the same number, one that happens to require measuring eight separate things instead of two, in exchange for telling you where every percentage point went. A plant that only ever runs the direct method knows its efficiency is dropping but has no lead on why; a plant that runs the indirect method routinely can point at a specific loss term and act on it.

## 3.12 The eight losses, $L_1$ through $L_8$

> **Deck 1, slides 36–39.**
>
> **$L_1$: dry flue gas** (the single greatest boiler loss, in general)
> $$L_1 = \frac{m \times C_p \times (T_f - T_a)}{GCV\ \text{of fuel}} \times 100$$
> where $m$ is mass of dry flue gas per kg of fuel, $C_p$ is the specific heat of flue gas, $T_f$ is flue gas temperature, $T_a$ is ambient temperature.
>
> **$L_2$: evaporation of water formed from $H_2$ in the fuel**
> $$L_2 = \frac{9 \times H_2 \times \left[584 + C_p(T_f - T_a)\right]}{GCV\ \text{of fuel}} \times 100$$
> where $H_2$ is kg of hydrogen per kg of fuel, $C_p$ is the specific heat of superheated steam, and 584 is the latent heat of vaporization in kcal/kg.
>
> **$L_3$: moisture present in the fuel**
> $$L_3 = \frac{M \times \left[584 + C_p(T_f - T_a)\right]}{GCV\ \text{of fuel}} \times 100$$
> where $M$ is kg of moisture per kg of fuel.
>
> **$L_4$: moisture present in combustion air**
> $$L_4 = \frac{AAS \times \text{humidity factor} \times C_p \times (T_f - T_a)}{GCV\ \text{of fuel}} \times 100$$
> where $AAS$ is the actual mass of air supplied per kg of fuel, and the humidity factor is kg of water per kg of dry air.
>
> **$L_5$: incomplete combustion, carbon burning to CO instead of $CO_2$**
> $$L_5 = \frac{\%CO \times C}{\%CO + \%CO_2} \times \frac{5744}{GCV\ \text{of fuel}} \times 100$$
> where $C$ is carbon content in kg per kg of fuel. If CO is given in ppm instead: $L_5 = CO_{ppm} \times 5744$.
>
> **$L_6$: radiation and convection from the boiler casing.** Rule-of-thumb assumptions: power-station boilers, 0.4 to 1 %; industrial water-tube units, 2 to 3 %.
> $$L_6 = 0.548\left[\left(\frac{T_s}{55.55}\right)^4 - \left(\frac{T_a}{55.55}\right)^4\right] + 1.957\,(T_s - T_a)^{1.25} \times \sqrt{\frac{196.85\,V_m + 68.9}{68.9}}$$
> where $V_m$ is wind velocity (m/s), $T_s$ is casing surface temperature (K), $T_a$ is ambient temperature (K), result in W/m².
>
> **$L_7$: unburnt carbon in fly ash**
> $$L_7 = \frac{\text{total ash collected per kg fuel} \times GCV\ \text{of fly ash}}{GCV\ \text{of fuel}} \times 100$$
>
> **$L_8$: unburnt carbon in bottom ash**
> $$L_8 = \frac{\text{total ash collected per kg fuel} \times GCV\ \text{of bottom ash}}{GCV\ \text{of fuel}} \times 100$$
>
> **If radiation loss is not measured directly:**
> $$\text{Unaccounted Loss} = HHV\ \text{of fuel} - (\text{Useful Heat Output} + \text{Calculated Losses})$$

A few of these formulas repay a closer look before working the full example.

**The 584 and the units throughout $L_1$ through $L_4$.** That figure is the latent heat of vaporization in kcal/kg, not kJ/kg, and $L_2$ through $L_4$ are written in kcal throughout — including the 0.23 and 0.45 kcal/kg·°C specific heats that show up in the worked example. Do not substitute a $GCV$ in kJ/kg into these expressions; the units on both sides of the equation have to match, and this whole family of formulas was built to be used in kcal.

**The factor of 9 in $L_2$.** Burning 1 kg of hydrogen produces 9 kg of water, from the stoichiometry $2H_2 + O_2 \rightarrow 2H_2O$, molar masses 4 and 36 respectively (36/4 = 9). This water then has to be evaporated and superheated to flue-gas temperature, at the plant's expense, which is exactly why $L_2$ exists — it is unavoidable in any hydrogen-containing fuel and is precisely the physical difference between a fuel's higher and lower heating values.

**The 7900 constant, used in the excess-air formula in Step 3 of the worked example below.** That number is $79 \times 100$, where 79 is the volumetric percentage of nitrogen in air. It appears in the standard Orsat-based correlation for excess air from measured $CO_2$, and is worth recognizing on sight rather than re-deriving under time pressure.

**The 5744 in $L_5$.** That is the heat released, in kcal, when 1 kg of carbon burns to CO instead of fully to $CO_2$ — equivalently, the chemical energy still locked up in the CO molecule that a complete burn would have released. Complete combustion of carbon releases about 8080 kcal/kg; combustion to CO only releases about 2430 kcal/kg; the difference, roughly 5650 to 5744 kcal/kg depending on the reference used, is what $L_5$ charges against efficiency.

**The 0.86 conversion that appears when applying $L_6$.** That factor converts W/m² to kcal/hr·m², since 1 W = 0.86 kcal/hr, and is needed because $L_6$'s formula itself outputs W/m² while the rest of the audit is worked in kcal.

## 3.13 Reading the audit: what to do about each loss

> **Deck 1, slide 40, conclusion and plant optimization.**
> - **The Engineer's Job:** A plant engineer conducts regular energy audits using the Indirect Method to monitor $L_1$ through $L_8$.
> - **Practical examples:** If $L_1$ (flue gas loss) is too high, clean the air preheater or economizer tubes to improve heat transfer. If $L_8$ (unburnt bottom ash) is too high, tune the coal pulverizing mills for a finer grind to ensure complete combustion in suspension.

The practical value of the indirect method is exactly this: each loss term points at a distinct corrective action, and some losses are correctable by plant operation while others are not. $L_1$ and $L_8$, above, are both correctable with maintenance or tuning. $L_3$, moisture in the fuel, is generally not — it is a property of the coal the plant was supplied, and no amount of boiler tuning changes how wet the coal was when it arrived. Distinguishing losses you can act on from losses you cannot is the entire practical point of running the audit, and it is the last thing to check after the arithmetic in Example 4 below is done.

## 3.14 Worked Example 3: coal consumption from factor of evaporation

### Statement

> Two boilers are operating steadily on 91,000 kg of coal contained in a bunker. One boiler is producing 1591 kg of steam per hour at 1.2 factor of evaporation and an efficiency of 65 %, and another boiler produces 1364 kg of steam per hour at 1.15 factor of evaporation and an efficiency of 60 %. How many hours will the coal in the bunker run the boilers, if the heating value of coal is 7590 kcal/kg?

### Solution

**Given.** Total coal = 91,000 kg; heating value $HV = 7590$ kcal/kg, converted: $7590 \times 4.184 = 31{,}756.56$ kJ/kg. Latent heat baseline at 100 °C = 2257 kJ/kg.

**Boiler 1.** $m_{s1} = 1591$ kg/hr, $FE = 1.2$, $\eta = 0.65$.

Heat absorbed by the steam:
$$Q_{s1} = m_{s1} \times FE \times 2257 = 1591 \times 1.2 \times 2257 = 4{,}309{,}015.2\ \text{kJ/hr}$$

Total heat input required, accounting for efficiency:
$$Q_{in1} = \frac{Q_{s1}}{\eta} = \frac{4{,}309{,}015.2}{0.65} = 6{,}629{,}254.15\ \text{kJ/hr}$$

Coal rate for Boiler 1:
$$m_{f1} = \frac{Q_{in1}}{HV} = \frac{6{,}629{,}254.15}{31{,}756.56} = 208.75\ \text{kg/hr}$$

**Boiler 2.** $m_{s2} = 1364$ kg/hr, $FE = 1.15$, $\eta = 0.60$.

$$Q_{s2} = 1364 \times 1.15 \times 2257 = 3{,}540{,}329.8\ \text{kJ/hr}$$
$$Q_{in2} = \frac{3{,}540{,}329.8}{0.60} = 5{,}900{,}549.67\ \text{kJ/hr}$$
$$m_{f2} = \frac{5{,}900{,}549.67}{31{,}756.56} = 185.81\ \text{kg/hr}$$

**Total time to exhaust the bunker.**
$$m_{f,total} = 208.75 + 185.81 = 394.56\ \text{kg/hr}$$
$$\text{Time} = \frac{91{,}000}{394.56} = \mathbf{230.64\ hours}$$

### Notes

Why the factor-of-evaporation shortcut works. By definition $FE = (h_s - h_f)/2257$, so $m_s \times FE \times 2257 = m_s(h_s - h_f)$, exactly the heat absorbed by the steam. Being handed $FE$ directly, instead of the steam and feedwater enthalpies separately, is equivalent information and lets you skip a table lookup entirely — recognizing that equivalence is the actual point of a problem phrased this way.

On the kcal-to-kJ conversion factor. This solution uses $1$ kcal $= 4.184$ kJ, matching the constants table at the top of this pack. Some references use 4.1868 instead; the difference between the two is about 0.07 %, small enough that it will not change a board answer, but pick one figure and stay with it inside a single problem rather than mixing them.

Sanity check on the result. Boiler 1's economy works out to $1591/208.75 \approx 7.6$ kg of steam per kg of coal, a plausible figure for a reasonably high-heating-value coal running at 65 % efficiency — worth a quick check like this whenever a multi-step answer is not obviously self-verifying.

## 3.15 Worked Example 4: boiler efficiency by the indirect method, and the heat balance sheet

### Statement

> **Boiler Efficiency Calculation (Coal-Fired).** Find the boiler efficiency in %, given:

| Parameter | Value |
|---|---|
| Fuel firing rate | 5599.17 kg/hr |
| Steam generation rate | 21,937.5 kg/hr |
| Steam pressure | 43 kg/cm² (gauge) |
| Steam temperature | 377 °C |
| Feedwater temperature | 96 °C |
| % CO₂ in flue gas | 14 % |
| % CO in flue gas | 0.55 % |
| Average flue gas temperature | 190 °C |
| Ambient temperature | 31 °C |
| Humidity in ambient air | 0.0204 kg/kg dry air |
| Surface temperature of boiler | 70 °C |
| Wind velocity around the boiler | 3.5 m/s |
| Total surface area of boiler | 90 m² |
| GCV of bottom ash | 800 kcal/kg |
| GCV of fly ash | 452.5 kcal/kg |
| Ratio of bottom ash to fly ash | 90:10 |

**Fuel analysis (mass %).** Ash 8.63, Moisture 31.6, Carbon 41.65, Hydrogen 2.0413, Nitrogen 1.6, Oxygen 14.48. GCV of coal = 3501 kcal/kg.

### Solution

**Step 1: theoretical air requirement.**
$$\text{Theoretical air} = \frac{(11.6 \times C) + 34.8 \times (H_2 - O_2/8) + (4.35 \times S)}{100}\ \left[\frac{\text{kg}}{\text{kg coal}}\right]$$
$$= \frac{(11.6 \times 41.65) + 34.8 \times (2.0413 - 14.48/8) + (4.35 \times 0)}{100} = \mathbf{4.91\ kg/kg\ coal}$$

**Step 2: theoretical $CO_2$ percentage.**
$$(CO_2)_t = \frac{\text{Moles of C}}{\text{Moles of }N_2 + \text{Moles of C}}$$

Moles of $N_2$ (from both the theoretical air and the fuel's own nitrogen content):
$$= \frac{4.91 \times 77/100}{28} + \frac{0.016}{28} = 0.1356$$

Moles of C:
$$= \frac{0.4165}{12} = 0.0347$$

$$(CO_2)_t = \frac{0.0347}{0.1356 + 0.0347} = \mathbf{20.38\ \%}$$

**Step 3: excess air supplied.** Actual $CO_2$ measured in the flue gas is 14.0 %.
$$\%\ EA = \frac{7900 \times \left[(CO_2)_t - (CO_2)_a\right]}{(CO_2)_a \times \left[100 - (CO_2)_t\right]} = \frac{7900 \times (20.38 - 14)}{14 \times (100 - 20.38)} = \mathbf{45.22\ \%}$$

**Step 4: actual mass of air supplied.**
$$AAS = (1 + EA/100) \times \text{theoretical air} = (1 + 0.4522) \times 4.91 = \mathbf{7.13\ kg/kg\ coal}$$

**Step 5: actual mass of dry flue gas.**
$$m = \text{mass of }CO_2 + \text{mass of }N_2\text{ in fuel} + \text{mass of }N_2\text{ in air} + \text{mass of }O_2\text{ in flue gas}$$
$$= \frac{0.4165 \times 44}{12} + 0.016 + \frac{7.13 \times 77}{100} + \frac{(7.13 - 4.91)\times 23}{100} = \mathbf{7.54\ kg/kg\ coal}$$

**Step 6: the eight losses.**

$L_1$, dry flue gas (with $C_p$ of flue gas = 0.23 kcal/kg·°C):
$$L_1 = \frac{7.54 \times 0.23 \times (190 - 31)}{3501} \times 100 = \mathbf{7.88\ \%}$$

$L_2$, water formed from $H_2$ in the fuel:
$$L_2 = \frac{9 \times 0.02041 \times \left[584 + 0.45(190-31)\right]}{3501}\times 100 = \mathbf{3.44\ \%}$$

$L_3$, moisture in the fuel:
$$L_3 = \frac{0.316 \times \left[584 + 0.45(190-31)\right]}{3501}\times 100 = \mathbf{5.92\ \%}$$

$L_4$, moisture in the combustion air:
$$L_4 = \frac{7.13 \times 0.0204 \times 0.45 \times (190-31)}{3501}\times 100 = \mathbf{0.30\ \%}$$

$L_5$, partial conversion of carbon to CO:
$$L_5 = \frac{0.55 \times 0.4165}{0.55 + 14} \times \frac{5744}{3501}\times 100 = \mathbf{2.58\ \%}$$

$L_6$, radiation and convection. With $T_s = 343$ K and $T_a = 304$ K:
$$0.548\left[(343/55.55)^4 - (304/55.55)^4\right] + 1.957(343-304)^{1.25}\sqrt{\frac{196.85(3.5)+68.9}{68.9}}$$
$$= 305.45\ \text{W/m}^2\text{ (radiation)} + 632.41\ \text{W/m}^2\text{ (convection)} = 937.86\ \text{W/m}^2$$
$$= 937.86 \times 0.86 = 806.56\ \text{kcal/hr·m}^2$$

Total radiation and convection loss per hour:
$$= 806.56 \times 90 = 72{,}590.4\ \text{kcal/hr}$$

As a percentage of heat input:
$$L_6 = \frac{72{,}590.4 \times 100}{3501 \times 5599.17} = \mathbf{0.37\ \%}$$

$L_7$, unburnt carbon in fly ash. Ash in coal = 8.63 %, bottom-to-fly ratio 90:10, GCV of fly ash 452.5 kcal/kg:
$$\text{Fly ash per kg coal} = 0.1 \times 0.0863 = 0.00863\ \text{kg}$$
$$\text{Heat loss} = 0.00863 \times 452.5 = 3.905\ \text{kcal/kg coal}$$
$$L_7 = \frac{3.905 \times 100}{3501} = \mathbf{0.11\ \%}$$

$L_8$, unburnt carbon in bottom ash. GCV of bottom ash 800 kcal/kg:
$$\text{Bottom ash per kg coal} = 0.9 \times 0.0863 = 0.07767\ \text{kg}$$
$$\text{Heat loss} = 0.07767 \times 800 = 62.136\ \text{kcal/kg coal}$$
$$L_8 = \frac{62.136 \times 100}{3501} = \mathbf{1.77\ \%}$$

**Final efficiency.**
$$\eta_{indirect} = 100 - (7.88+3.44+5.92+0.30+2.58+0.37+0.11+1.77) = 100 - 22.37 = \mathbf{77.63\ \%}$$

**The heat balance sheet.** Step 6's eight losses, plus the useful heat that remains once they are subtracted, is precisely what §3.10's Sankey diagram depicts and what a "heat balance sheet" deliverable means in practice: every term on one side of the first-law statement, laid out so the whole thing is auditable at a glance and sums to 100 % of the heat supplied.

| Item | kcal per kg coal | % of heat input |
|---|---|---|
| Heat input (fuel GCV) | 3501.00 | 100.00 |
| $L_1$, dry flue gas | 275.88 | 7.88 |
| $L_2$, hydrogen in fuel | 120.43 | 3.44 |
| $L_3$, moisture in fuel | 207.26 | 5.92 |
| $L_4$, moisture in air | 10.50 | 0.30 |
| $L_5$, partial combustion C to CO | 90.33 | 2.58 |
| $L_6$, surface (radiation + convection) | 12.96 | 0.37 |
| $L_7$, unburnt in fly ash | 3.91 | 0.11 |
| $L_8$, unburnt in bottom ash | 62.14 | 1.77 |
| **Total losses accounted for** | **783.41** | **22.37** |
| **Heat to steam (useful output), by difference** | **2717.59** | **77.63** |

The bottom row is not an independently computed quantity — it is $100\%$ minus the eight losses above it, entered so the sheet visibly balances. If a real measurement of useful heat output is available (from $m_s(h_s-h_f)$ directly, the direct-method route of §3.11), comparing it against this by-difference figure is itself a check on the audit: a large mismatch between the two signals either a mismeasured loss or an unaccounted loss significant enough to need the "Unaccounted Loss" line from §3.12 added explicitly.

### Notes

**Constants used without being restated in the given data.** Four values appear in the arithmetic above that were not part of the problem statement: $C_p$ of dry flue gas = 0.23 kcal/kg·°C (used in $L_1$); $C_p$ of superheated steam = 0.45 kcal/kg·°C (used in $L_2$ through $L_4$); latent heat of vaporization = 584 kcal/kg (used in $L_2$ and $L_3$); air composition by mass, 77 % nitrogen and 23 % oxygen. Write these down as a standard part of your method for this problem type — a problem that omits them from its given data is still expecting you to supply them from memory.

**The gauge-pressure trap.** The steam pressure is quoted as 43 kg/cm² gauge. This particular problem never actually needs the steam pressure — the whole calculation runs on fuel composition and flue-gas measurements — but the figure is included as a realistic distractor, and if a variant of this problem ever does ask you to fix the steam state from pressure and temperature, converting from gauge to absolute first is mandatory before any table lookup.

**Why the steam and feedwater enthalpies never appear in this solution.** Notice that $\eta_{indirect}$ is computed entirely from combustion-side and flue-gas-side data — nowhere does $h_s - h_f$ enter the calculation. This is the whole structural difference between the direct and indirect methods from §3.11: the direct method needs the steam-side enthalpies and nothing else, while the indirect method needs the combustion-side losses and nothing else. Reaching the identical 77.63 % efficiency by the direct method would require the steam and feedwater enthalpies instead, and neither method needs both sets of data.

**What the audit actually tells the engineer.** The largest single loss is $L_1$, dry flue gas, at 7.88 %, which is the general case and the underlying reason air preheaters and economizers exist at all. The second-largest is $L_3$, moisture in the fuel, at 5.92 %, driven by this coal's unusually high 31.6 % moisture content. That second loss is a fuel-quality problem, not an equipment problem — no amount of boiler tuning changes how wet the coal was when delivered — while $L_1$ is at least partly addressable through better heat-transfer surfaces. Distinguishing which losses are within the plant's control and which are not, exactly as §3.13 described, is the point of having run this audit at all.

---

# Appendix A: Consolidated Formula Sheet

Every formula from all three days and both decks, in the order they were introduced.

**Generator speed.**
$$N = \frac{120f}{p}$$

**Condenser efficiency (qualitative, Day 1).**
$$\eta_{cond} = \frac{T_{cw,out} - T_{cw,in}}{T_{sat} - T_{cw,in}}$$

**Cooling tower range and approach.**
$$\text{Range} = T_{hot} - T_{cold}, \qquad \text{Approach} = T_{cold} - T_{WB}$$

**Boiler feed pump work (basic form, Day 1).**
$$W_P = v\,\Delta P$$

### Day 2 — nozzles

$$V_2 = \sqrt{2000(h_1-h_2) + V_1^2} \quad(\approx 44.72\sqrt{\Delta h}\text{ if }V_1\approx 0) \qquad $$
$$\eta_n = \frac{h_1-h_2{}'}{h_1-h_2}$$ $$\qquad \dot m = \frac{A\cdot V}{v}$$

### Day 2 — steam engines

$$V_D = \frac{\pi D^2 LN}{2}\ (\text{rod neglected}) \qquad V_D = \frac{\pi D^2}{4}LN+\frac{\pi}{4}(D^2-d^2)LN\ (\text{rod considered})$$
$$P_{ind}=P_{mi}V_D \qquad P_b = P_{mb}V_D = \frac{2\pi TN}{60} \qquad P_f = P_{ind}-P_b \qquad e_m=\frac{P_b}{P_{ind}}$$
$$e_{ti}=\frac{P_{ind}}{\dot m_s(h_1-h_{f2})} \quad e_{tb}=\frac{P_b}{\dot m_s(h_1-h_{f2})} \quad e_{ei}=\frac{P_{ind}}{\dot m_s(h_1-h_2)} \quad e_{eb}=\frac{P_b}{\dot m_s(h_1-h_2)} \quad e_{rc}=\frac{h_1-h_2}{h_1-h_{f2}}$$

### Day 2 — steam turbines and Willan's Law

$$W_{ti}=\dot m_s(h_1-h_2) \qquad W_{ta}=\dot m_s(h_1-h_{2a})\ \text{or}\ \dot m_s(h_1-h_2)\eta_s \qquad P_t = \dot m_s(h_1-h_2)\eta_t$$
$$e_{gen}=\frac{\text{Generator Output}}{\text{Turbine Output}} \qquad e_{tc}=\frac{\text{Generator Output}}{\dot m_s(h_1-h_{f2})}=\frac{(h_1-h_2)\eta_t\eta_g}{h_1-h_{f2}} \qquad \dot m_s = mx+b$$

### Day 2 — condensers

$$M_wC_{pw}(t_2-t_1)=\dot m_s(h_s-h_f) \qquad e_v = \frac{P_{vac,actual}}{P_{vac,max}}=\frac{P_{atm}-P_{total}}{P_{atm}-P_{sat}}$$
$$\text{LMTD}=\frac{\theta_1-\theta_2}{\ln(\theta_1/\theta_2)} \qquad A=\frac{Q_c}{U\cdot\text{LMTD}} \qquad \frac{1}{U_{clean}}=\frac{1}{h_i}+\frac{x_{wall}}{k_{wall}}+\frac{1}{h_o} \qquad U_{eff}=U_{clean}(1-\text{fouling fraction})$$
$$N=\frac{\dot V_w}{a_t\,v_{water}}\ (\text{per pass}) \qquad L=\frac{A}{N\cdot\pi\cdot\text{OD}}$$

### Day 2 — boiler feed pump

$$W_P = m(h_2-h_1) = m\,v_1(P_2-P_1) \qquad W_{P,in}=\frac{m(h_2-h_1)}{e_p}$$

### Day 2 — draught system and chimneys

$$Z_w = 353H\left(\frac1{T_a}-\frac1{T_g}\right) \qquad P_{fan}=\frac{Q\cdot\Delta P_{draft}}{\eta_{fan}}$$
$$\rho_a=\frac{P}{R_aT_a} \qquad \rho_g=\frac{P}{R_gT_g} \qquad h_w=(\rho_a-\rho_g)H\ [\text{mm H}_2\text{O}] \qquad Q_g=\frac{\dot m_gR_gT_g}{P}$$
$$V_t=\sqrt{2g(h_w/\rho_g)} \qquad V_a=(0.30\text{ to }0.50)V_t \qquad D=\sqrt{\frac{4Q_g}{\pi V_a}}$$

### Day 3 — boiler performance and ratings

$$Q_s=m_f\,q_h \qquad HS=\tfrac12(A_1+A_2)+\tfrac23(A_3-A_4) \qquad \text{Rated Bo.HP}=\frac{HS}{0.91}\ (\text{water tube})\ \text{or}\ \frac{HS}{1.1}\ (\text{fire tube})$$
$$\text{Developed Bo.HP}=\frac{m_s(h_s-h_f)}{35{,}322} \qquad \%\,\text{Rating}=\frac{\text{Developed Bo.HP}}{\text{Rated Bo.HP}} \qquad \text{ASME Evap. Units}=m_s(h_s-h_f)$$
$$FE=\frac{h_s-h_f}{2257} \qquad \text{Equiv. Evap.}=m_s\cdot FE \qquad \text{Bo. Economy}=\frac{m_s}{m_f} \qquad \text{Equiv. Specific Evap.}=\frac{m_s}{m_f}\times FE$$
$$\eta_B=\frac{m_s(h_s-h_f)}{m_f\,q_h} \qquad \eta_{B,net}=\frac{m_s(h_s-h_f)-\text{accessory power}}{m_f\,q_h} \qquad \eta_{BF}=\frac{m_s(h_s-h_f)}{m_f\,q_h-m_{ash}\,q_{h,ash}} \qquad \eta_{grate}=1-\frac{q_{ash}}{q_h}$$

### Day 3 — the energy balance audit

$$\eta_{direct}=\frac{m_s(h_s-h_f)}{m_f\cdot GCV}\times 100 \qquad \eta_{indirect}=100\%-(L_1+L_2+\cdots+L_8)$$
$$L_1=\frac{m\,C_p(T_f-T_a)}{GCV}\times100 \qquad L_2=\frac{9H_2[584+C_p(T_f-T_a)]}{GCV}\times100 \qquad L_3=\frac{M[584+C_p(T_f-T_a)]}{GCV}\times100$$
$$L_4=\frac{AAS\times\text{humidity}\times C_p(T_f-T_a)}{GCV}\times100 \qquad L_5=\frac{\%CO\times C}{\%CO+\%CO_2}\times\frac{5744}{GCV}\times100$$
$$L_6=0.548\!\left[\left(\frac{T_s}{55.55}\right)^{\!4}\!-\!\left(\frac{T_a}{55.55}\right)^{\!4}\right]+1.957(T_s-T_a)^{1.25}\sqrt{\frac{196.85V_m+68.9}{68.9}}$$
$$L_7=\frac{\text{fly ash/kg fuel}\times GCV_{\text{fly ash}}}{GCV}\times100 \qquad L_8=\frac{\text{bottom ash/kg fuel}\times GCV_{\text{bottom ash}}}{GCV}\times100$$
$$\%\,EA=\frac{7900[(CO_2)_t-(CO_2)_a]}{(CO_2)_a[100-(CO_2)_t]} \qquad \text{Theoretical air}=\frac{11.6C+34.8(H_2-O_2/8)+4.35S}{100}$$

---

# Appendix B: Error Register

Traps specific to this material, restated with the exact figures from this pack's worked examples where one is available.

**1. Confusing rated and developed boiler horsepower.** Rated comes from heating-surface geometry alone; developed comes from actual measured steam production. Example 1 (§3.8) showed these differing by more than a factor of 2.5 for the same boiler — a percent rating well above 100 % is normal, not an error to be second-guessed.

**2. Mixing kcal-based and kJ-based formulas.** The eight-loss audit ($L_1$ through $L_8$) is written in kcal throughout, including the 584 kcal/kg latent heat and the 0.23 and 0.45 kcal/kg·°C specific heats. Do not substitute a GCV expressed in kJ/kg into those expressions without converting first.

**3. Using gauge pressure in a thermodynamic relation.** Example 4 (§3.15) quotes steam pressure as 43 kg/cm² gauge specifically as a distractor. Convert to absolute before any steam-table lookup, even in a problem — like that one — where the pressure figure turns out not to be needed for the question actually asked.

**4. Treating boiler efficiency and cycle thermal efficiency as the same ratio.** They have different denominators — boiler efficiency divides by fuel heat input, cycle efficiency divides by heat added to the working fluid — and multiplying, not adding or substituting one for the other, is how they combine into overall plant efficiency.

**5. Forgetting that factor of evaporation is dimensionless.** $FE$ compares actual enthalpy rise to the fixed 2257 kJ/kg reference; a boiler running above atmospheric pressure and 100 °C, which is essentially all of them, will show $FE$ slightly above 1, and that is expected, not a sign of an arithmetic error.

**6. Assigning a loss to the wrong side of the plant's control.** $L_3$ (moisture in fuel) and $L_2$ (hydrogen content) are properties of the fuel supplied and are not correctable through boiler operation. $L_1$ (flue gas) and $L_7$/$L_8$ (unburnt carbon) generally are, through heat-recovery maintenance and combustion tuning respectively. A board question asking "what corrective action" expects this distinction, not a generic "improve efficiency" answer.

**7. Applying the direct and indirect methods with the wrong data set.** The direct method needs only the steam-side enthalpies and the fuel rate; the indirect method needs only combustion and flue-gas data. Example 4 is solvable entirely by the indirect method without ever computing $h_s - h_f$ — recognizing which method a problem's given data supports is itself part of the problem.

**8. Confusing thermal efficiency with engine (or Rankine cycle ratio) efficiency for a prime mover.** §2.3.3 and §2.4 both build this distinction at length: thermal efficiency divides real output by the heat that would have to be supplied ($h_1-h_{f2}$); engine efficiency divides the same real output by the *ideal Rankine work* at the same pressure limits ($h_1-h_2$, isentropic). The two denominators differ by roughly a factor of two to three in the worked examples in this pack, and the resulting efficiencies differ by a similar factor — reaching for the wrong one is one of the most common ways to answer a differently-worded question than the one asked.

**9. Applying a stage or isentropic efficiency to an enthalpy drop that is already actual.** §2.4's clarifying note on turbine actual work exists specifically for this trap: if a problem already gives you the actual exit enthalpy (or actual exit state), do not additionally multiply by an efficiency — the efficiency is only applied when going *from* the ideal (isentropic) drop *to* an actual one, never on top of an already-actual figure.

**10. Trusting a formula slide over a worked example when the two disagree.** §2.5.1 documents a genuine case: Deck 2's condenser vacuum-efficiency formula, as printed, is the reciprocal of what the deck's own worked example computes two slides later. The worked example — actual vacuum over maximum theoretical vacuum — is the version to use; treat any single concept-slide formula as provisional until it has been checked against a worked example, where one exists.

**11. Losing a factor of $g$ in a draft or chimney calculation.** §2.7.2 flags this directly: the classical draft-head formula $h_w=(\rho_a-\rho_g)H$ outputs directly in millimetres of water because of the $1\ \text{kgf/m}^2=1\ \text{mm H}_2\text{O}$ coincidence, with no explicit $g$ term — but the paired velocity formula, $V_t=\sqrt{2g(h_w/\rho_g)}$, then reinserts $g$ explicitly to convert that head into a true pressure. Working a draft problem in full SI throughout instead (as the "Draft System 1" worked example does) requires converting every head to a true pressure via $\rho\, g\, h$ from the start, and *not* separately reinserting $g$ a second time in the velocity step. Pick one convention and do not mix the two inside a single calculation.

**12. Forgetting that "horsepower" is not one unit.** The steam-engine worked example in §2.3 (Steam Engine 1) reaches two different, both-correct numbers — 124.41 and 122.71 — for the same physical machine, because metric horsepower (PS, 75 kgf·m/s) and mechanical/imperial horsepower (0.7457 kW) are genuinely different units. A mep given in kg/cm² is a signal the problem wants the metric-horsepower route; reaching automatically for the 0.7457 conversion regardless of that signal is a common wrong turn.

**13. Sizing a condenser or feed pump against a nominal figure rather than the actual operating condition.** The boiler feed pump worked example in §2.6 explicitly adds a piping pressure-loss allowance on top of the turbine's nominal inlet pressure; the condenser worked example in §2.5.2 explicitly derates a clean-tube heat-transfer coefficient for fouling. Both are the same trap in different hardware: a design based on the nameplate or clean-condition figure, ignoring a stated real-world allowance, undersizes the equipment.

---

# Appendix C: Source Index

Every slide from both source decks and where it is treated in this pack.

## Deck 1 — `02_Steam Power Plant_v1.1.pdf`

| Slide(s) | Content | Location |
|---|---|---|
| 1 | Title | — |
| 2 | Introduction, core conversion chain | Day 1, §1.2 |
| 3 | Typical plant layout | Day 1, §1.2 |
| 4 | Section divider: the four circuits | — |
| 5 | Overview of the four circuits | Day 1, §1.3 |
| 6 | Circuit 1: coal and ash | Day 1, §1.3 |
| 7 | Circuit 2: air and gas (draught) | Day 1, §1.3 |
| 8 | Circuit 3: feedwater and steam | Day 1, §1.3 |
| 9 | Circuit 4: cooling water | Day 1, §1.3 |
| 10 | Section divider: main components | — |
| 11 | Component 1: the boiler | Day 1, §1.4 |
| 12 | Component 2: the steam prime mover | Day 1, §1.5 |
| 13 | Steam turbine types and operation | Day 1, §1.5 |
| 14 | Component 3: generator | Day 1, §1.6 |
| 15 | Component 4: condenser | Day 1, §1.7 |
| 16 | Component 5: cooling tower | Day 1, §1.8 |
| 17 | Component 6: boiler feed pump | Day 1, §1.9 |
| 18 | Section divider: the draught system | — |
| 19 | Draught system, fan types and operation | Day 1, §1.10 |
| 20 | Section divider: heat recovery parts | — |
| 21 | Heat recovery: the economizer | Day 1, §1.11 |
| 22 | Heat recovery: the air preheater | Day 1, §1.11 |
| 23 | Heat recovery and conditioning: the deaerator | Day 1, §1.12 |
| 24 | Section divider: performance analysis | — |
| 25 | Boiler performance: heat input | Day 3, §3.2 |
| 26 | Boiler performance: heating surface, rated Bo.HP | Day 3, §3.3 |
| 27 | Boiler performance: developed Bo.HP, % rating, ASME units | Day 3, §3.4 |
| 28 | Boiler performance: factor of evaporation, equivalent evaporation | Day 3, §3.5 |
| 29 | Boiler performance: economy and efficiency | Day 3, §3.6 |
| 30 | Boiler performance: advanced efficiencies | Day 3, §3.7 |
| 31 | Section divider: boiler energy balance | — |
| 32 | Introduction to boiler energy audits | Day 3, §3.10 |
| 33 | Two approaches: direct vs indirect | Day 3, §3.11 |
| 34 | The direct method | Day 3, §3.11 |
| 35 | The indirect method | Day 3, §3.11 |
| 36 | Heat losses $L_1$, $L_2$ | Day 3, §3.12 |
| 37 | Heat losses $L_3$, $L_4$ | Day 3, §3.12 |
| 38 | Heat losses $L_5$, $L_6$ | Day 3, §3.12 |
| 39 | Heat losses $L_7$, $L_8$ | Day 3, §3.12 |
| 40 | Conclusion and plant optimization | Day 3, §3.13 |
| 41 | Example 1 statement | Day 3, §3.8 |
| 42–43 | Example 1 solution | Day 3, §3.8 |
| 44 | Example 2 statement | Day 3, §3.9 |
| 45–46 | Example 2 solution | Day 3, §3.9 |
| 47 | Example 3 statement | Day 3, §3.14 |
| 48–49 | Example 3 solution | Day 3, §3.14 |
| 50 | Example 4 statement and given data | Day 3, §3.15 |
| 51–59 | Example 4 solution, Steps 1–8, summary table | Day 3, §3.15 |
| 60 | Closing slide | — |

**A note on Deck 1's slide 60, corrected from the previous edition of this pack.** The four-day edition of this pack flagged the closing slide's line — "Next topic: Steam Turbine/Engine, Condenser, Feedwater Pump & Draft System" — as most likely a leftover heading from an earlier draft, since Deck 1 itself had already covered all of those topics qualitatively. That guess was wrong, in the most direct way possible: the continuation deck now exists, was extracted, and is Day 2 of this pack in its entirety. Slide 60 was a genuine forward reference all along.

## Deck 2 — `02.5_Steam Power Plant Cont. v1.1.pdf`

| Slide(s) | Content | Location |
|---|---|---|
| 1 | Title | — |
| 2 | Introduction and scope | Day 2, §2.1 |
| 3 | Section divider: steam nozzles | — |
| 4 | Nozzles: context and definition | Day 2, §2.2 |
| 5 | Nozzles: types | Day 2, §2.2 |
| 6 | Nozzles: performance analysis formulas | Day 2, §2.2 |
| 7 | Nozzle practice problem, statement | Day 2, §2.2 |
| 8–10 | Nozzle practice problem, solution | Day 2, §2.2 |
| 11 | Section divider: steam prime movers | — |
| 12 | Steam engine: definition | Day 2, §2.3 |
| 13 | Steam engine: important terms | Day 2, §2.3 |
| 14 | Steam engine: volume displacement | Day 2, §2.3.1 |
| 15 | Steam engine: power and friction | Day 2, §2.3.2 |
| 16 | Steam engine: efficiencies | Day 2, §2.3.3 |
| 17 | Steam turbine: definition and classification | Day 2, §2.3.5 |
| 18 | Turbine performance analysis formulas | Day 2, §2.4 |
| 19 | Willan's Law | Day 2, §2.3.5 |
| 20 | Steam Engines 1, statement | Day 2, §2.3 |
| 21–23 | Steam Engines 1, solution | Day 2, §2.3 |
| 24 | Steam Engines 2, statement | Day 2, §2.3 |
| 25–27 | Steam Engines 2, solution | Day 2, §2.3 |
| 28 | Steam Engines 3, statement | Day 2, §2.3 |
| 29–31 | Steam Engines 3, solution | Day 2, §2.3 |
| 32 | Steam Turbines 1, statement | Day 2, §2.4 |
| 33–34 | Steam Turbines 1, solution | Day 2, §2.4 |
| 35 | Steam Turbines 2, statement | Day 2, §2.4 |
| 36–37 | Steam Turbines 2, solution | Day 2, §2.4 |
| 38 | Steam Turbines 3, statement | Day 2, §2.4 |
| 39–43 | Steam Turbines 3, solution (including Willan's line graph) | Day 2, §2.4 |
| 44 | Section divider: steam condensers | — |
| 45 | Condensers: functions and classification | Day 2, §2.5 |
| 46 | Condenser performance analysis formulas | Day 2, §2.5.1 |
| 47 | Steam Condensers 1, statement | Day 2, §2.5.1 |
| 48–49 | Steam Condensers 1, solution | Day 2, §2.5.1 |
| 50 | Steam Condensers 2, statement | Day 2, §2.5.2 |
| 51–54 | Steam Condensers 2, solution | Day 2, §2.5.2 |
| 55 | Section divider: boiler feedwater pump | — |
| 56 | Feedwater pump: analysis and formulas | Day 2, §2.6 |
| 57 | Boiler Feed Pump problem, statement | Day 2, §2.6 |
| 58–59 | Boiler Feed Pump problem, solution | Day 2, §2.6 |
| 60 | Section divider: draught (draft) system | — |
| 61 | Draught system: purpose and natural draft | Day 2, §2.7 |
| 62 | Mechanical draught systems | Day 2, §2.7 |
| 63 | Draught system and chimneys | Day 2, §2.7 |
| 64 | Draft performance analysis formulas | Day 2, §2.7.1 |
| 65 | Chimney performance formulas, part 1 | Day 2, §2.7.2 |
| 66 | Chimney performance formulas, part 2 | Day 2, §2.7.2 |
| 67 | Draft System 1, statement | Day 2, §2.7.2 |
| 68–69 | Draft System 1, solution | Day 2, §2.7.2 |
| 70 | Draft System 2, statement | Day 2, §2.7.2 |
| 71–73 | Draft System 2, solution | Day 2, §2.7.2 |
| 74 | Conclusion and review | — |
| 75 | Closing slide | — |

---

# Appendix D: Problem Set `#2` readiness map

This maps each numbered problem in ME 414 Problem Set `#2` to the section of this pack that prepares it. It does not reproduce or solve any of the problem set's own numbers — only says where the tools for each problem live and, briefly, why.

**Problem 1** asks for factor of evaporation, equivalent evaporation, developed boiler horsepower, percent rating against a given heating surface, and overall efficiency from a given coal rate. Every one of these is a direct formula from **Day 3, §3.3 through §3.6**, and the shape of the calculation — given a steam rate, a steam and feedwater condition, and separately a heating surface and a coal rate — is exactly what **Worked Example 1 (§3.8)** walks through, item by item, with different numbers.

**Problem 2** asks for a complete heat balance sheet and two efficiencies (developed boiler horsepower and boiler-and-furnace efficiency) from a full set of coal ultimate-analysis and flue-gas data. This is the indirect-method audit in full: **Day 3, §3.11 through §3.13** for the method and the eight loss formulas, and **Worked Example 4 (§3.15)** — including its heat-balance-sheet table — for the complete eight-step solution pattern this problem's own data set is built to follow.

**Problem 3** asks for a condensing turbine's exhaust pressure and temperature, actual exhaust enthalpy, Rankine cycle ratio, and overall engine efficiency, from inlet conditions, a measured power output (via meter readings over a timed run), and separately measured condensing-water flow and temperature rise. This is the exact synthesis flagged at the end of **Day 2, §2.4**: the turbine's own steady-flow energy balance for the actual exhaust enthalpy, the condenser's heat balance (§2.5.1) to back out a saturated-liquid enthalpy and, from it, a pressure and temperature, and the isentropic comparison at that pressure for the Rankine cycle ratio and overall (combined) engine efficiency. **Turbine Worked Examples 1 and 2 (§2.4)** individually rehearse the two halves of this chain; this problem asks you to run both halves back to back.

**Problem 4** asks for indicated power, brake power, friction power, and both pairs of thermal and engine efficiencies for a reciprocating expansion engine given its bore, stroke, speed, mean effective pressure, inlet and exit steam conditions, and mechanical efficiency. This is, almost data-point for data-point, the shape of **Worked Example 2 in §2.3** (steam engine, four efficiencies) with the power-and-friction breakdown of **§2.3.2** added on top.

**Problem 5** asks for a complete condenser design — effective overall heat-transfer coefficient (from film coefficients and a stated fouling derating), circulating-water volumetric flow, tube count for a single pass, and tube length — for a straight-condensing turbine given a guaranteed steam rate, exhaust quality, tube geometry and material, and a design water velocity. This is **§2.5.2** in full, including the fouling-derated $U$ subsection that neither source deck states on a formula slide, applied through the same design sequence **Worked Example: Condenser 2** walks start to finish.

---

[^1]: 
