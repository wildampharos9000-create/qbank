---
type: reading-pack
area: Power and Industrial Plant Engineering
subject: Power Plant Engineering
topic: "Hydroelectric Power Plant"
subtopic:
  - "Plant classification and components"
  - "Hydraulic turbines and turbine selection"
  - "Heads, flow, power and efficiencies"
  - "Specific speed and runner geometry"
  - "Hydrograph and flow duration curve"
concepts:
  - gross head
  - net head
  - penstock efficiency
  - water power
  - brake power
  - hydraulic efficiency
  - mechanical efficiency
  - volumetric efficiency
  - peripheral coefficient
  - specific speed
  - flow duration curve
sources:
  - "Mallare, 06 Hydroelectric Power Plant (slides 1-29)"
status: unread
board-subject: PIPE
tags:
  - ME414
  - hydro
  - reading-pack
  - 3-hour
---
# Hydroelectric Power Plant - 3 Hour Reading Pack

> [!abstract] Overview
> - **Three one-hour parts.** Each part is a sitting of about an hour, cut into short sections with a time guide on each.
> - **Part 1 (about 55 min): the plant.** How a hydro plant converts energy, how plants are classified, what each component does, and how turbines are classified and selected.
> - **Part 2 (about 65 min): heads, power and efficiencies.** Gross, friction and net head; discharge; water, brake and electric power; the efficiency chain. Worked Examples 1 to 3 (Problems 1 to 3).
> - **Part 3 (about 60 min): turbine design numbers.** Turbine head equations, peripheral coefficient, specific speed, runoff data. Worked Examples 4 to 6 (Problems 4 to 6).
> - **Every problem in the deck is worked in full here.** The deck gives problem statements only; the solutions below are complete.

**Sources.** Mallare, *06 Hydroelectric Power Plant*, 29 slides, cited as *(Mallare Deck 6, slide N)*.

**How to read this pack.** Part 1 is description: read it at normal speed, look at every figure. Parts 2 and 3 are calculation: read the method, then cover each worked example and try it yourself before reading the solution.

**Assumed background.** Bernoulli's equation and head (pressure, velocity and elevation head) from fluid mechanics; the kW and hp units; $\gamma_{\text{water}} = 9.81\ \text{kN/m}^3$.

---

## Part 1. The Plant (about 55 min)

### 1. Energy conversion and working principle (8 min)

A hydroelectric plant converts the **potential energy of water stored at a height** into electrical energy. The conversion happens in four steps.

| Step | Where | Energy form |
|---|---|---|
| 1 | Water held in the reservoir at height $H$ | Potential |
| 2 | Water flows down the penstock | Potential → kinetic (and pressure) |
| 3 | Water strikes the turbine runner and turns the shaft | Kinetic/pressure → mechanical |
| 4 | Turbine shaft drives the generator | Mechanical → electrical |

*(Mallare Deck 6, slide 2)*

![[hydro-3h-01-plant-energy-conversion.png|520]]
*Storage plant: reservoir, screen, gate, penstock, turbine, tailrace and afterbay; $H$ is the height between the reservoir surface and the tailwater. (Mallare Deck 6, slide 2)*

**Why it counts as renewable.** The reservoir is refilled by rain and snowmelt through the water cycle, so the "fuel" is replenished continuously by solar-driven evaporation. *(Mallare Deck 6, slide 2)*

> [!note]
> The whole plant is a machine for **turning elevation into shaft work**. Every head in Part 2 is just a way of keeping track of how much of that elevation survives to the runner.

### 2. Classification of hydro plants (12 min)

The deck classifies plants three ways: by **water flow**, by **load**, and by **head**.

#### 2.1 By water flow

| Type | How it works | Storage |
|---|---|---|
| **Run-of-river** | Uses the natural river flow as it comes, usually diverted by a weir into a canal, forebay and penstock | Minimal (diversion weir) |
| **Storage (dam) type** | A dam impounds a large reservoir that evens out seasonal and daily flow | Large |
| **Pumped storage** | Pumps water from a lower to an upper reservoir when demand is low; runs it back through the turbine at peak | Two reservoirs; acts as energy storage |

*(Mallare Deck 6, slides 3 to 5)*

![[hydro-3h-02-run-of-river.png|420]]
*Run-of-river layout: intake, canal, forebay, penstock, powerhouse. (Mallare Deck 6, slide 3)*

![[hydro-3h-03-storage-dam.png|420]]
*Storage (dam) plant: the dam itself creates the head. (Mallare Deck 6, slide 4)*

![[hydro-3h-04-pumped-storage.png|360]]
*Closed-loop pumped storage: one reversible machine works as turbine/generator going down and pump/motor going up. (Mallare Deck 6, slide 5)*

> [!info] Pumped storage
> **Pumped storage** is a hydro plant with an upper and a lower reservoir, whose reversible pump-turbine pumps water uphill using cheap off-peak power and generates with it during peak demand.
>
> It is a net consumer of energy (pumping takes more than generating gives back), but it moves energy from low-value hours to high-value hours.
>
> *(Mallare Deck 6, slide 5)*

#### 2.2 By load

| Load | Plant suited | Reason |
|---|---|---|
| **Base load** | Storage plants | Steady, controllable flow from the reservoir |
| **Peak load** | Pumped storage; run-of-river with pondage[^ror-load] | Quick start, fast response to sudden demand |

*(Mallare Deck 6, slide 6)*

#### 2.3 By head

| Class | Head |
|---|---|
| **Low head** | below 30 m |
| **Medium head** | 30 to 100 m |
| **High head** | above 100 m |

*(Mallare Deck 6, slide 6)*

![[hydro-3h-05-head-classes.png|220]]
*(a) Low head: barrage across the river; (b) medium head: dam with short penstock; (c) high head: high reservoir with a long penstock down a slope. (Mallare Deck 6, slide 6)*

> [!warning] Two different head scales
> The plant classes above (30 m and 100 m breaks) are **not** the same as the turbine-selection ranges in Section 4 (30 m and 300 m breaks). Read which one a question asks for.

### 3. Components of a hydel plant (12 min)

| Group | Component | Function |
|---|---|---|
| Water conveyance | **Reservoir / dam** | Stores water and creates head |
| | **Penstock** | Closed pipe carrying water to the turbine |
| | **Surge tank** | Absorbs pressure surges (water hammer) in the penstock |
| Power generation | **Turbine** | Prime mover: hydraulic → mechanical energy |
| | **Generator** | Coupled to the turbine; mechanical → electrical |
| | **Draft tube** | Decelerates water leaving a reaction turbine and recovers pressure |
| Miscellaneous | **Tailrace** | Channel carrying water away from the turbine |
| | **Switchyard and transformer** | Steps up voltage for transmission |

*(Mallare Deck 6, slide 7)*

![[hydro-3h-06-components-schematic.png|480]]
*Reservoir → gate → pressure tunnel → surge tank → penstock → inlet valve → turbine → draft tube; the generator sits on the turbine shaft. (Mallare Deck 6, slide 7)*

> [!info] Water hammer and the surge tank
> **Water hammer** is the pressure surge produced in a long pipe when the flow is suddenly slowed, for example when the turbine gate closes on a load rejection.
>
> The **surge tank** is an open standpipe placed between the pressure tunnel and the penstock. On gate closure, water rises in the tank instead of compressing against the gate; on gate opening, the tank supplies water while the long tunnel column accelerates.
>
> *(Mallare Deck 6, slide 7)*

> [!info] Draft tube
> The **draft tube** is a gradually enlarging pipe from the runner exit down to below the tailwater level.
>
> Enlarging the area lowers the exit velocity, so less kinetic energy is thrown away in the tailrace, and it lets the runner be set above tailwater without losing that elevation as head. It belongs to **reaction turbines**; a Pelton wheel discharges at atmospheric pressure and has none.
>
> *(Mallare Deck 6, slides 7 and 20)*

### 4. Hydraulic turbines: classification and selection (23 min)

#### 4.1 By action of the water

| | Impulse (Pelton) | Reaction (Francis, Kaplan) |
|---|---|---|
| How water arrives | Free jets from nozzles | Runner completely filled with water |
| Pressure across runner | Constant (atmospheric) | Drops as water passes through |
| Energy used | Kinetic only | Pressure and kinetic |
| Draft tube | No | Yes |

*(Mallare Deck 6, slide 8)*

![[hydro-3h-07-pelton-vs-kaplan.png|520]]
*Left: Pelton wheel with its buckets; right: Kaplan runner with its few adjustable blades. (Mallare Deck 6, slide 8)*

**The physics of the difference.** In an impulse turbine **all pressure head is converted to velocity in the nozzle**, before the runner; the buckets only reverse the jet. In a reaction turbine the conversion continues **inside the runner**, so the runner passages must run full and sealed.

#### 4.2 By direction of flow through the runner

| Direction | Meaning | Example |
|---|---|---|
| **Tangential** | Jet hits the runner along a tangent to the pitch circle | Pelton |
| **Radial / mixed** | Enters radially inward, leaves axially | Francis |
| **Axial** | Flows parallel to the shaft | Kaplan, propeller |

*(Mallare Deck 6, slide 9)*

![[hydro-3h-08-flow-direction.png|480]]
*Tangential, mixed, axial and radial flow runners. (Mallare Deck 6, slide 9)*

#### 4.3 By head

| Head | Turbine |
|---|---|
| High | Pelton |
| Medium | Francis |
| Low | Kaplan / propeller |

*(Mallare Deck 6, slide 10)*

![[hydro-3h-09-pelton-section.png|420]]
*Pelton wheel: penstock, spear (needle) valve and nozzle controlling the jet, buckets on the runner, braking jet, casing. (Mallare Deck 6, slide 10)*

![[hydro-3h-10-francis-cutaway.png|400]]
*Francis turbine: spiral casing, stay ring, guide vanes worked by the operating ring, runner, draft tube. (Mallare Deck 6, slide 10)*

![[hydro-3h-11-kaplan-section.png|420]]
*Kaplan turbine: vertical driveshaft, guide vanes, runner with adjustable blades, nose cone, draft tube. (Mallare Deck 6, slide 10)*

#### 4.4 Selection by head and specific speed

The single parameter that decides the turbine type is the **specific speed** $N_s$ (defined in Section 10).

| Head | Turbine | Specific speed | Flow character |
|---|---|---|---|
| **Above 300 m** | Pelton (impulse) | Low | High-velocity jets, small flow |
| **30 to 300 m** | Francis (reaction) | Medium | Mixed flow |
| **Below 30 m** | Kaplan / propeller (reaction) | High | Axial, large flow |

**Summary rule:** as head decreases, the required specific speed increases, and the choice moves **Pelton → Francis → Kaplan**. *(Mallare Deck 6, slide 11)*

![[hydro-3h-12-turbine-selection-chart.png|520]]
*Turbine application envelopes on head (m, vertical) against flow (m³/s, horizontal), with lines of constant power. Pelton occupies high head and small flow; Kaplan low head and large flow; Francis the middle. (Mallare Deck 6, slide 11)*

> [!note]
> Reading the chart: a site is a **point** (head, flow). Whichever envelope contains the point is a candidate turbine. Where envelopes overlap, specific speed and cost decide.

> [!question]- Part 1 checkpoint. A site has 18 m of head and 40 m³/s of flow. Which turbine, and does it need a draft tube?
> > [!success]- Answer
> > Low head and large flow: **Kaplan** (axial reaction). Being a reaction turbine, it needs a draft tube to recover the exit kinetic energy and the elevation between runner and tailwater.

---

## Part 2. Heads, Power and Efficiencies (about 65 min)

### 5. Heads (15 min)

![[hydro-3h-13-head-definitions.png|540]]
*Head definitions measured from a datum: $h_w$ to the headwater, $h_z$ to the tailwater, $h_g$ between them, $h_f$ lost in the penstock, $h_e$ left at the turbine. (Mallare Deck 6, slides 12 to 16)*

> [!info] Gross head
> **Gross head** $h_g$ is the total vertical distance the water falls, from the headwater elevation (HWE) to the tailwater elevation (TWE). It represents the total energy available per unit weight of water.
>
> Formula: $h_g = \text{HWE} - \text{TWE} = h_w - h_z$
>
> Units: m
>
> *(Mallare Deck 6, slide 12)*

> [!info] Friction loss
> **Friction loss** $h_f$ is the head lost to friction as water flows through the penstock. Often given as a percentage of gross head.
>
> Darcy: $h_f = \dfrac{f L v^2}{2 g D}$ with $f$ the Darcy friction factor
>
> Morse: $h_f = \dfrac{2 f L v^2}{g D}$ with $f$ the Fanning factor[^morse]
>
> $L$ = penstock length including fittings (m); $v$ = water velocity (m/s); $D$ = inside diameter (m); $g = 9.81\ \text{m/s}^2$
>
> Units: m
>
> *(Mallare Deck 6, slide 13)*

> [!info] Net (effective) head
> **Net head** $h_e$ is the head actually available at the turbine inlet after friction losses are subtracted.
>
> Formula: $h_e = h_g - h_f$
>
> Units: m
>
> *(Mallare Deck 6, slide 14)*

> [!info] Penstock efficiency
> **Penstock efficiency** $e_p$ is the ratio of the power available at net head to the power available at gross head.
>
> Formula: $e_p = \dfrac{\gamma Q_w h_e}{\gamma Q_w h_g} = \dfrac{h_e}{h_g}$
>
> Example: $h_g = 100$ m with friction loss 5 % of gross head gives $h_e = 95$ m and $e_p = 0.95$.
>
> *(Mallare Deck 6, slide 16)*

> [!warning]
> When a problem states friction as "a percentage of gross head", subtract it from $h_g$; do not apply it to $h_e$.

### 6. Discharge and velocity (8 min)

If the penstock velocity is not given, take the dam as the control volume and treat the gate as an orifice under the head of water above it.

> [!info] Velocity through the gate
> Formula: $v = C_v \sqrt{2 g h_{gL}}$
>
> Discharge: $Q_w = A v = A C_v \sqrt{2 g h_{gL}}$
>
> $C_v$ = velocity coefficient, 0.97 to 0.99; $h_{gL}$ = vertical distance from the headwater surface down to the centre of the gate (m); $A$ = area of the penstock or gate (m²)
>
> Units: $v$ in m/s, $Q_w$ in m³/s
>
> *(Mallare Deck 6, slide 15)*

**Why this form.** $\sqrt{2gh}$ is the Torricelli velocity, the speed at which elevation head becomes velocity head with no loss. $C_v$ takes off the 1 to 3 % lost to friction in the opening.

### 7. Power and the efficiency chain (17 min)

#### 7.1 The three powers

| Power | Formula | Meaning |
|---|---|---|
| **Water power** $WP$ | $\gamma Q h$ | Theoretical power in the water at head $h$ |
| **Brake power** $BP$ | $\gamma Q h \times e_t$ | Turbine shaft output, delivered to the generator |
| **Electric power** $EP$ | $\gamma Q h \times e_t \times e_g$ | Generator output |

$\gamma = 9.81\ \text{kN/m}^3$ (62.4 lb/ft³); $Q$ in m³/s; $h$ in m gives power in kW directly. $e_t$ = turbine (overall) efficiency, $e_g$ = generator efficiency. *(Mallare Deck 6, slide 17)*

> [!note]
> **Units check:** $\text{kN/m}^3 \times \text{m}^3\text{/s} \times \text{m} = \text{kN·m/s} = \text{kW}$. Use the **net head** $h_e$ for turbine power unless the problem says otherwise.

#### 7.2 Generator speed

> [!info] Synchronous speed
> A generator connected to the grid must turn at **synchronous speed**.
>
> Formula: $N = \dfrac{120 f}{P}$
>
> $N$ in rpm; $f$ = frequency (Hz; 60 Hz in the Philippines); $P$ = number of poles, **always an even number**
>
> Example: 60 Hz with 12 poles gives $N = 120(60)/12 = 600$ rpm.
>
> *(Mallare Deck 6, slide 18)*

#### 7.3 The efficiency breakdown

Overall turbine efficiency is the product of three efficiencies, each accounting for one kind of loss:

$$e_{to} = e_h \times e_m \times e_v$$

*(Mallare Deck 6, slide 18)*

| Efficiency           | Formula                                                                                     | Loss it accounts for                                      |
| -------------------- | ------------------------------------------------------------------------------------------- | --------------------------------------------------------- |
| **Hydraulic** $e_h$  | $\dfrac{h_u}{h_e} = 1 - \dfrac{h_{gL}}{h_e}$                                                | Head lost to friction and shock in the runner blades      |
| **Mechanical** $e_m$ | $\dfrac{BP}{\text{Blade power}} = \dfrac{\text{Blade power} - FP}{\text{Blade power}}$[^em] | Bearing and disc friction power $FP$                      |
| **Volumetric** $e_v$ | $\dfrac{Q_w - Q_L}{Q_w} = 1 - \dfrac{Q_L}{Q_w}$                                             | Water $Q_L$ that leaks past the runner without doing work |

$h_u$ = utilized head $= h_e \times e_h$. Here $h_{gL}$ is the hydraulic head loss in the runner, not the gate depth of Section 6. *(Mallare Deck 6, slide 19)*

**The power ladder.** Reading the chain from water to wire:

| Stage | Power |
|---|---|
| Water power | $\gamma Q h_e$ |
| Blade (runner) power, leakage negligible | $\gamma Q h_e \, e_h$ |
| Brake power | $\gamma Q h_e \, e_h e_m e_v$ |
| Electric power | $BP \times e_g$ |

> [!warning]
> Two symbols in the deck are reused: $h_{gL}$ means **gate depth** in the discharge formula and **hydraulic loss** in $e_h$; $P$ means **poles** in $N = 120f/P$ and **pressure** in the turbine head equations of Section 8.

### 8. Worked examples for Part 2 (25 min)

> [!example] Worked Example 1. Run-of-river plant (Problem 1)
> A run-of-river plant operates on a stream whose cross-sectional area is 18 m². Water flows at 2.5 m/s. The electrical output is 61 kW. Find the overall efficiency. *(Mallare Deck 6, slide 21)*
>
> **Basis:** no head is given, so the energy available is the **kinetic energy of the stream**, i.e. the velocity head.[^p1-head]
>
> **Discharge**
>
> $Q = A v$
>
> $Q = (18\ \text{m}^2)(2.5\ \text{m/s})$
>
> $Q = 45\ \text{m}^3\text{/s}$
>
> **Velocity head**
>
> $h = \dfrac{v^2}{2g}$
>
> $h = \dfrac{(2.5\ \text{m/s})^2}{2(9.81\ \text{m/s}^2)}$
>
> $h = 0.31855\ \text{m}$
>
> **Water power**
>
> $WP = \gamma Q h$
>
> $WP = (9.81\ \text{kN/m}^3)(45\ \text{m}^3\text{/s})(0.31855\ \text{m})$
>
> $WP = 140.63\ \text{kW}$
>
> **Overall efficiency**
>
> $e_o = \dfrac{EP}{WP}$
>
> $e_o = \dfrac{61\ \text{kW}}{140.63\ \text{kW}}$
>
> $e_o = 0.4338$
>
> > [!success] Answer
> > $\boxed{e_o = 43.4\ \%}$
>
> Check: $\tfrac{1}{2}\rho A v^3 = \tfrac{1}{2}(1000)(18)(2.5)^3 = 140{,}625\ \text{W}$, the same kinetic power.

> [!example] Worked Example 2. Francis turbine, head and power (Problem 2)
> A Francis turbine has a vertical draft tube. The penstock gauge reads 372.6 kPa, water velocity is 6 m/s, discharge 2.5 m³/s. Hydraulic efficiency 83 %, overall efficiency 82 %. The top of the draft tube is 1.5 m below the spiral casing centerline; the tailrace is 2.5 m below the top of the draft tube. No whirl at top or bottom of the draft tube; leakage negligible. Find (a) net effective head, (b) brake power, (c) plant output for generator efficiency 92 %, (d) mechanical efficiency. *(Mallare Deck 6, slide 22)*
>
> **Basis:** gauge at the casing centerline; tailrace velocity negligible; datum at tailrace water level; $e_v = 1$ (no leakage).
>
> **Elevation of gauge above tailrace**
>
> $z = 1.5\ \text{m} + 2.5\ \text{m}$
>
> $z = 4.0\ \text{m}$
>
> **Pressure head**
>
> $\dfrac{p}{\gamma} = \dfrac{372.6\ \text{kPa}}{9.81\ \text{kN/m}^3}$
>
> $\dfrac{p}{\gamma} = 37.982\ \text{m}$
>
> **Velocity head**
>
> $\dfrac{v^2}{2g} = \dfrac{(6\ \text{m/s})^2}{2(9.81\ \text{m/s}^2)}$
>
> $\dfrac{v^2}{2g} = 1.8349\ \text{m}$
>
> **(a) Net head**
>
> $h_e = \dfrac{p}{\gamma} + \dfrac{v^2}{2g} + z$
>
> $h_e = 37.982\ \text{m} + 1.8349\ \text{m} + 4.0\ \text{m}$
>
> $h_e = 43.817\ \text{m}$
>
> **Water power**
>
> $WP = \gamma Q h_e$
>
> $WP = (9.81\ \text{kN/m}^3)(2.5\ \text{m}^3\text{/s})(43.817\ \text{m})$
>
> $WP = 1074.6\ \text{kW}$
>
> **(b) Brake power**
>
> $BP = WP \times e_o$
>
> $BP = (1074.6\ \text{kW})(0.82)$
>
> $BP = 881.17\ \text{kW}$
>
> **(c) Plant output**
>
> $EP = BP \times e_g$
>
> $EP = (881.17\ \text{kW})(0.92)$
>
> $EP = 810.68\ \text{kW}$
>
> **(d) Mechanical efficiency**
>
> $e_o = e_h \, e_m \, e_v$
>
> $e_m = \dfrac{e_o}{e_h \, e_v}$
>
> $e_m = \dfrac{0.82}{(0.83)(1)}$
>
> $e_m = 0.9880$
>
> > [!success] Answer
> > (a) $\boxed{h_e = 43.82\ \text{m}}$
> > (b) $\boxed{BP = 881.2\ \text{kW}}$
> > (c) $\boxed{EP = 810.7\ \text{kW}}$
> > (d) $\boxed{e_m = 98.8\ \%}$
>
> Cross-check of (d) through the power ladder: blade power $= \gamma Q h_e e_h = (1074.6)(0.83) = 891.92$ kW, and $e_m = 881.17/891.92 = 0.9880$.

![[hydro-3h-17-francis-problem2-elevations.png|460]]
*Elevations in Worked Example 2: the 4.0 m between gauge and tailrace is part of the net head because the draft tube keeps the column continuous down to tailwater.*

![[hydro-3h-18-power-chain-problem2.png|440]]
*Power at each stage of Worked Example 2.*

> [!example] Worked Example 3. Reservoir drawdown (Problem 3)
> A hydroelectric plant with a 50 km² reservoir and 100 m head supplies $13.5 \times 10^6$ kWh to consumers over five hours. Overall generation efficiency is 75 %. Find the fall in reservoir level after 5 hours. *(Mallare Deck 6, slide 23)*
>
> **Basis:** head stays 100 m over the period (the drawdown is small against 100 m); reservoir walls vertical, so area is constant.
>
> **Energy drawn from the water**
>
> $E_w = \dfrac{E_{\text{out}}}{e_o}$
>
> $E_w = \dfrac{13.5 \times 10^6\ \text{kWh}}{0.75}$
>
> $E_w = 18.0 \times 10^6\ \text{kWh}$
>
> **Convert to joules** ($1\ \text{kWh} = 3.6 \times 10^6\ \text{J}$)
>
> $E_w = (18.0 \times 10^6)(3.6 \times 10^6\ \text{J})$
>
> $E_w = 6.48 \times 10^{13}\ \text{J}$
>
> **Volume of water used** ($E_w = \gamma V h$)
>
> $V = \dfrac{E_w}{\gamma h}$
>
> $V = \dfrac{6.48 \times 10^{13}\ \text{J}}{(9810\ \text{N/m}^3)(100\ \text{m})}$
>
> $V = 6.6055 \times 10^{7}\ \text{m}^3$
>
> **Fall in level**
>
> $\Delta h = \dfrac{V}{A}$
>
> $\Delta h = \dfrac{6.6055 \times 10^{7}\ \text{m}^3}{50 \times 10^{6}\ \text{m}^2}$
>
> $\Delta h = 1.3211\ \text{m}$
>
> > [!success] Answer
> > $\boxed{\Delta h = 1.32\ \text{m}}$
>
> 50 km² $= 50 \times 10^6$ m². The 1.32 m fall is 1.3 % of the head, which justifies holding $h$ at 100 m.

> [!question]- Part 2 checkpoint. In Worked Example 2, why is $e_m$ found by dividing $e_o$ by $e_h$ and not by subtracting?
> > [!success]- Answer
> > The efficiencies **multiply** along the energy chain ($e_o = e_h e_m e_v$), because each one acts on what the previous stage left. So $e_m = e_o/(e_h e_v)$. Subtracting ($0.83 - 0.82$) has no physical meaning.

---

## Part 3. Turbine Design Numbers (about 60 min)

### 9. Turbine head equations (8 min)

The head a turbine works on is the total energy per unit weight at its inlet, measured above the tailwater.

| Turbine | Head equation | Terms |
|---|---|---|
| **Pelton (impulse)** | $h = \dfrac{P}{\gamma} + \dfrac{v^2}{2g}$ | Pressure head plus velocity head at the nozzle |
| **Reaction (Francis, Kaplan)** | $h = \dfrac{P}{\gamma} + z + \dfrac{v_1^2 - v_2^2}{2g}$[^reaction-head] | Pressure head, elevation $z$ of the gauge above tailwater, and the velocity head at inlet $v_1$ less that thrown away at the draft tube exit $v_2$ |

$P$ here is **pressure**, not power. *(Mallare Deck 6, slide 20)*

![[hydro-3h-14-francis-draft-tube.png|360]]
*Francis turbine with spiral casing, stay vanes, runner and draft tube; the elevation $z$ is measured from the casing gauge down to the tailwater. (Mallare Deck 6, slide 20)*

**Why $z$ appears only for reaction turbines.** A Pelton wheel discharges its water at atmospheric pressure from the buckets; any height between the jet and the tailwater is lost. A reaction turbine's draft tube keeps the water column continuous down to the tailwater, so that elevation is recovered as work.

### 10. Peripheral coefficient and specific speed (17 min)

#### 10.1 Peripheral coefficient

> [!info] Peripheral coefficient (speed ratio)
> The **peripheral coefficient** $\phi$ is the ratio of the runner's peripheral speed $u = \pi D N$ to the spouting velocity $\sqrt{2gh}$.
>
> Formula: $\phi = \dfrac{\pi D N}{\sqrt{2 g h}}$
>
> $D$ = runner diameter (m); $N$ = speed in **revolutions per second**; $h$ = head (m)
>
> Units: dimensionless. Pelton wheels run near $\phi \approx 0.43$ to 0.47 (Problem 4 uses 0.46).
>
> *(Mallare Deck 6, slide 24)*

**Why it is near 0.46 for a Pelton.** A bucket extracts the most energy when it moves at about half the jet speed: the water then leaves the bucket with nearly zero absolute velocity.

> [!warning]
> $N$ in the $\phi$ formula is in **rps**. Using rpm gives a diameter 60 times too small.

#### 10.2 Specific speed

> [!info] Specific speed
> **Specific speed** $N_s$ is the speed at which a geometrically similar runner would turn while developing unit power under unit head. It groups speed, power and head into one number that fixes the runner shape, and so the turbine type.
>
> Formula (hp, ft): $N_s = \dfrac{N \sqrt{\text{hp}}}{h^{5/4}}$
>
> Formula (kW, m, same number): $N_s = \dfrac{0.2623\, N \sqrt{\text{kW}}}{h^{5/4}}$
>
> $N$ = rotational speed (rpm); power is the shaft (brake) output **per runner**; $h$ = net head
>
> *(Mallare Deck 6, slide 25)*

**Where 0.2623 comes from.** It converts kW and metres into the hp and feet of the first formula, so both formulas give the same (English-unit) number:

$\dfrac{\sqrt{1/0.7457}}{3.2808^{5/4}} = \dfrac{1.1580}{4.4146} = 0.2623$

**Typical ranges** as printed in the deck:[^ns-table]

| Turbine | Specific speed |
|---|---|
| Pelton | 1 to 30 |
| Turgo | 20 to 70 |
| Cross-flow | 20 to 130 |
| Francis | 80 to 400 |
| Propeller or Kaplan | 340 to 1000 |

*(Mallare Deck 6, slide 25)*

> [!warning] Units of specific speed
> $N_s$ is not truly dimensionless;[^ns-dim] its value depends on the unit system. Metric $N_s = N\sqrt{\text{kW}}/h_m^{5/4}$ is **3.81 times** the English-unit value from the 0.2623 formula. Check which one a range or problem uses before comparing.

### 11. Runoff data, hydrograph and flow duration curve (7 min)

| Term | Definition |
|---|---|
| **Hydrograph** | Plot of river discharge against time (here, month by month) |
| **Mean flow** | Total volume over the year divided by total time |
| **Flow duration curve** | Plot of discharge against the percentage of time that discharge is **equalled or exceeded** |

*(Mallare Deck 6, slide 28)*

**How to build a flow duration curve.** List the monthly flows in descending order. For each value, count the months with flow at or above it, and divide by 12. Plot flow on the vertical axis against that percentage.

**What it is used for.** The power at mean flow is $\gamma Q_{\text{mean}} h e_o$. The flow available nearly all the time sets the firm (dependable) capacity of a run-of-river plant.

### 12. Worked examples for Part 3 (28 min)

> [!example] Worked Example 4. Pelton wheel design (Problem 4)
> A Pelton wheel is designed for 6000 kW, net head 300 m, speed 550 rpm. Jet diameter to wheel diameter ratio is 1/10. Overall efficiency 0.85, velocity coefficient $C_v = 0.98$, speed ratio $\phi = 0.46$. Find (a) quantity of water required, (b) wheel diameter, (c) jet diameter, (d) number of jets. *(Mallare Deck 6, slide 26)*
>
> **Basis:** 6000 kW is shaft output; $\phi$ is the peripheral coefficient of Section 10.1.
>
> **(a) Quantity of water**
>
> $P = \gamma Q h e_o$
>
> $Q = \dfrac{P}{\gamma h e_o}$
>
> $Q = \dfrac{6000\ \text{kW}}{(9.81\ \text{kN/m}^3)(300\ \text{m})(0.85)}$
>
> $Q = \dfrac{6000}{2501.55}\ \text{m}^3\text{/s}$
>
> $Q = 2.3985\ \text{m}^3\text{/s}$
>
> **Spouting velocity**
>
> $\sqrt{2gh} = \sqrt{2(9.81\ \text{m/s}^2)(300\ \text{m})}$
>
> $\sqrt{2gh} = 76.720\ \text{m/s}$
>
> **Jet velocity**
>
> $V = C_v \sqrt{2gh}$
>
> $V = (0.98)(76.720\ \text{m/s})$
>
> $V = 75.186\ \text{m/s}$
>
> **Bucket (peripheral) velocity**
>
> $u = \phi \sqrt{2gh}$
>
> $u = (0.46)(76.720\ \text{m/s})$
>
> $u = 35.291\ \text{m/s}$
>
> **(b) Wheel diameter** ($N = 550/60 = 9.1667$ rps)
>
> $u = \pi D N$
>
> $D = \dfrac{u}{\pi N}$
>
> $D = \dfrac{35.291\ \text{m/s}}{\pi (9.1667\ \text{rev/s})}$
>
> $D = 1.2255\ \text{m}$
>
> **(c) Jet diameter**
>
> $d = \dfrac{D}{10}$
>
> $d = \dfrac{1.2255\ \text{m}}{10}$
>
> $d = 0.12255\ \text{m}$
>
> **Discharge per jet**
>
> $q = \dfrac{\pi}{4} d^2 V$
>
> $q = \dfrac{\pi}{4}(0.12255\ \text{m})^2 (75.186\ \text{m/s})$
>
> $q = (0.011795\ \text{m}^2)(75.186\ \text{m/s})$
>
> $q = 0.88683\ \text{m}^3\text{/s}$
>
> **(d) Number of jets**
>
> $n = \dfrac{Q}{q}$
>
> $n = \dfrac{2.3985\ \text{m}^3\text{/s}}{0.88683\ \text{m}^3\text{/s}}$
>
> $n = 2.70$, round up to 3
>
> > [!success] Answer
> > (a) $\boxed{Q = 2.40\ \text{m}^3\text{/s}}$
> > (b) $\boxed{D = 1.226\ \text{m}}$
> > (c) $\boxed{d = 0.1226\ \text{m} = 122.6\ \text{mm}}$
> > (d) $\boxed{n = 3\ \text{jets}}$
>
> Jets are rounded **up**: two jets cannot pass 2.40 m³/s at this jet size. With three, the spear valves throttle each jet slightly.

> [!note] Check against the specific speed table
> Per jet the power is $6000/3 = 2000$ kW. Metric specific speed per jet:
>
> $N_s = \dfrac{N\sqrt{\text{kW}}}{h^{5/4}} = \dfrac{550\sqrt{2000}}{300^{5/4}} = \dfrac{24{,}597}{1248.5} = 19.7$
>
> This sits inside the Pelton range of the table, as expected for 300 m.

> [!example] Worked Example 5. Unit selection for a new station (Problem 5)
> A new hydel station has a head of 60 m and 33 m³/s of water available. Francis turbines of specific speed 28 are to run at 400 rpm with an overall efficiency of 82 %. Find the maximum power available and the number of units. *(Mallare Deck 6, slide 27)*
>
> **Basis:** $N_s = 28$ is the English-unit value (0.2623 formula, kW and m).[^p5-ns]
>
> **Maximum power available**
>
> $P_{\text{total}} = \gamma Q h e_o$
>
> $P_{\text{total}} = (9.81\ \text{kN/m}^3)(33\ \text{m}^3\text{/s})(60\ \text{m})(0.82)$
>
> $P_{\text{total}} = (19{,}423.8\ \text{kW})(0.82)$
>
> $P_{\text{total}} = 15{,}927.5\ \text{kW}$
>
> **Head term**
>
> $h^{5/4} = 60^{1.25}$
>
> $h^{5/4} = 166.989$
>
> **Power per unit from specific speed**
>
> $N_s = \dfrac{0.2623\, N \sqrt{P_u}}{h^{5/4}}$
>
> $\sqrt{P_u} = \dfrac{N_s h^{5/4}}{0.2623\, N}$
>
> $\sqrt{P_u} = \dfrac{(28)(166.989)}{(0.2623)(400)}$
>
> $\sqrt{P_u} = \dfrac{4675.70}{104.92}$
>
> $\sqrt{P_u} = 44.564$
>
> $P_u = 1986.0\ \text{kW}$
>
> **Number of units**
>
> $n = \dfrac{P_{\text{total}}}{P_u}$
>
> $n = \dfrac{15{,}927.5\ \text{kW}}{1986.0\ \text{kW}}$
>
> $n = 8.02$
>
> > [!success] Answer
> > $\boxed{P_{\text{max}} = 15{,}928\ \text{kW} \approx 15.93\ \text{MW}}$
> > $\boxed{n = 8\ \text{units}}$
>
> Eight units at 1986 kW give 15,888 kW, 0.25 % short of the water's 15,928 kW. A ninth machine to catch that 0.25 % would sit almost idle, so 8 is the answer. Each unit then takes $33/8 = 4.125$ m³/s.

> [!example] Worked Example 6. Runoff data and flow duration (Problem 6)
> Monthly mean discharges (millions of m³) are given below. (a) Draw the hydrograph and find the mean flow. (b) Draw the flow duration curve. (c) Find the power in MW at mean flow for a head of 80 m and overall efficiency 85 %. Take each month as 30 days. *(Mallare Deck 6, slide 28)*
>
> | Month | Volume (10⁶ m³) | Month | Volume (10⁶ m³) |
> |---|---|---|---|
> | Jan | 40 | Jul | 75 |
> | Feb | 25 | Aug | 100 |
> | Mar | 20 | Sep | 110 |
> | Apr | 10 | Oct | 60 |
> | May | 0 | Nov | 50 |
> | Jun | 50 | Dec | 40 |
>
> **Basis:** 30-day months, so one month $= 30 \times 86{,}400 = 2.592 \times 10^6$ s.
>
> **Total annual volume**
>
> $\Sigma V = 40+25+20+10+0+50+75+100+110+60+50+40$
>
> $\Sigma V = 580 \times 10^6\ \text{m}^3$
>
> **Mean monthly volume**
>
> $\bar V = \dfrac{580 \times 10^6\ \text{m}^3}{12}$
>
> $\bar V = 48.333 \times 10^6\ \text{m}^3\text{/month}$
>
> **(a) Mean flow**
>
> $Q_{\text{mean}} = \dfrac{48.333 \times 10^6\ \text{m}^3}{2.592 \times 10^6\ \text{s}}$
>
> $Q_{\text{mean}} = 18.647\ \text{m}^3\text{/s}$
>
> **Monthly flows** (each volume ÷ $2.592 \times 10^6$ s), sorted for the duration curve:
>
> | Flow (m³/s) | Months at or above | % of time |
> |---|---|---|
> | 42.44 (Sep) | 1 | 8.3 |
> | 38.58 (Aug) | 2 | 16.7 |
> | 28.94 (Jul) | 3 | 25.0 |
> | 23.15 (Oct) | 4 | 33.3 |
> | 19.29 (Jun, Nov) | 6 | 50.0 |
> | 15.43 (Jan, Dec) | 8 | 66.7 |
> | 9.65 (Feb) | 9 | 75.0 |
> | 7.72 (Mar) | 10 | 83.3 |
> | 3.86 (Apr) | 11 | 91.7 |
> | 0 (May) | 12 | 100 |
>
> **(c) Power at mean flow**
>
> $P = \gamma Q_{\text{mean}} h e_o$
>
> $P = (9.81\ \text{kN/m}^3)(18.647\ \text{m}^3\text{/s})(80\ \text{m})(0.85)$
>
> $P = (14{,}634.3\ \text{kW})(0.85)$
>
> $P = 12{,}439\ \text{kW}$
>
> > [!success] Answer
> > (a) $\boxed{Q_{\text{mean}} = 18.65\ \text{m}^3\text{/s}}$ (hydrograph below)
> > (b) flow duration curve below
> > (c) $\boxed{P = 12.44\ \text{MW}}$

![[hydro-3h-15-hydrograph-problem6.png|520]]
*Hydrograph for Worked Example 6: wet season July to October, zero flow in May; dashed line is the mean flow.*

![[hydro-3h-16-flow-duration-problem6.png|520]]
*Flow duration curve for Worked Example 6: the mean flow of 18.65 m³/s is equalled or exceeded only about half the year.*

> [!note]
> The duration curve shows the trap in designing on mean flow: a run-of-river plant sized for 18.65 m³/s would run below rating for about half the year. Storage is what lets the mean flow be used all year.

---

## 13. Self-checks (10 min, can be done the next day)

> [!question]- 1. A 3 MW site has 400 m of head. Which turbine, and would it need a draft tube?
> > [!success]- Answer
> > Above 300 m: **Pelton**. It discharges at atmospheric pressure from the buckets, so there is no draft tube; the height of the wheel above tailwater is simply lost.

> [!question]- 2. Gross head is 120 m and friction loss is 4 % of gross head. Find the net head and penstock efficiency.
> > [!success]- Answer
> > $h_f = 0.04(120) = 4.8$ m; $h_e = 120 - 4.8 = 115.2$ m; $e_p = 115.2/120 = 0.96$.

> [!question]- 3. Worked Example 4 runs at 550 rpm. Can a 60 Hz generator turn at exactly that speed?
> > [!success]- Answer
> > $P = 120f/N = 120(60)/550 = 13.09$, not an even integer. The nearest synchronous speeds are 600 rpm (12 poles) and 514.3 rpm (14 poles), so a real design would move to one of these and resize the wheel.

> [!question]- 4. A turbine has $e_h = 0.90$, $e_m = 0.95$, $e_v = 0.98$. Find the overall efficiency.
> > [!success]- Answer
> > $e_o = (0.90)(0.95)(0.98) = 0.8379 = 83.8\ \%$.

> [!question]- 5. A runner has English-unit $N_s = 28$. What is its metric (kW, m) specific speed, and what type does the deck's table suggest?
> > [!success]- Answer
> > $28/0.2623 = 106.7$. That falls in the **Francis** band (80 to 400), consistent with Worked Example 5.

> [!question]- 6. In the Pelton $\phi$ formula, a student uses $N = 550$ instead of 9.167. What diameter does he get?
> > [!success]- Answer
> > $D = 35.291/(\pi \times 550) = 0.0204$ m, about 60 times too small. Speed in $\phi = \pi DN/\sqrt{2gh}$ must be in rps.

> [!question]- 7. If reservoir area in Worked Example 3 were halved, what happens to the drawdown?
> > [!success]- Answer
> > The volume used is unchanged, so $\Delta h = V/A$ doubles to 2.64 m.

---

## Appendix A. Formula sheet

**Heads and flow**

| Quantity | Formula |
|---|---|
| Gross head | $h_g = \text{HWE} - \text{TWE} = h_w - h_z$ |
| Friction loss (Darcy) | $h_f = f L v^2 / (2gD)$ |
| Friction loss (Morse, Fanning $f$) | $h_f = 2 f L v^2/(gD)$ |
| Net head | $h_e = h_g - h_f$ |
| Penstock efficiency | $e_p = h_e/h_g$ |
| Gate velocity | $v = C_v\sqrt{2 g h_{gL}}$, $C_v$ = 0.97 to 0.99 |
| Discharge | $Q_w = A v$ |

**Power and efficiency**

| Quantity | Formula |
|---|---|
| Water power | $WP = \gamma Q h$ (kW with kN/m³, m³/s, m) |
| Brake power | $BP = \gamma Q h e_t$ |
| Electric power | $EP = \gamma Q h e_t e_g$ |
| Overall turbine efficiency | $e_o = e_h e_m e_v$ |
| Hydraulic efficiency | $e_h = h_u/h_e = 1 - h_{gL}/h_e$ |
| Mechanical efficiency | $e_m = BP/\text{Blade power}$ |
| Volumetric efficiency | $e_v = 1 - Q_L/Q_w$ |
| Generator speed | $N = 120f/P$ (rpm, P even) |
| Energy from stored water | $E = \gamma V h$ |

**Turbine specifics**

| Quantity | Formula |
|---|---|
| Pelton head | $h = P/\gamma + v^2/2g$ |
| Reaction head | $h = P/\gamma + z + (v_1^2 - v_2^2)/2g$ |
| Peripheral coefficient | $\phi = \pi D N/\sqrt{2gh}$, $N$ in rps |
| Specific speed (hp, ft) | $N_s = N\sqrt{\text{hp}}/h^{5/4}$ |
| Specific speed (kW, m, same value) | $N_s = 0.2623 N\sqrt{\text{kW}}/h^{5/4}$ |
| Metric specific speed | $N_{s,\text{metric}} = N\sqrt{\text{kW}}/h^{5/4} = N_s/0.2623$ |
| Pelton jet | $V = C_v\sqrt{2gh}$; $q = (\pi/4) d^2 V$; jets $= Q/q$ rounded up |

## Appendix B. Board traps

1. **Plant head classes vs turbine head ranges.** Plants: 30 m and 100 m breaks. Turbines: 30 m and 300 m breaks.
2. **Friction as % of gross head** comes off $h_g$, not $h_e$.
3. **Use net head** for turbine power unless the problem names gross head.
4. **$\gamma$ in kN/m³** gives kW directly; in N/m³ it gives W.
5. **Efficiencies multiply**; never add or subtract them.
6. **Mechanical efficiency** is BP over blade power, not over water power.
7. **Peripheral coefficient uses rps**, specific speed uses rpm.
8. **Specific speed unit system.** English-unit (0.2623 formula) values are 3.81 times smaller than metric kW-m values.
9. **Specific speed uses power per runner** (per jet for multi-jet Pelton when comparing ranges).
10. **Number of jets or units**: round jets up; round units to the nearest whole machine that uses the water, and check the shortfall.
11. **Poles are even.** A speed that gives an odd or fractional pole count is not synchronous.
12. **Gauge elevation $z$** is counted for reaction turbines (draft tube), not for Pelton.
13. **$P$ in turbine head equations is pressure**; in $N = 120f/P$ it is poles.
14. **Reservoir problems**: km² to m² is $\times 10^6$; kWh to J is $\times 3.6 \times 10^6$.
15. **Month length**: use the 30 days the problem states, not calendar days.

## Appendix C. Source index

| Slide | Content | Section |
|---|---|---|
| 1 | Title | not used (title) |
| 2 | Energy conversion and working principle | 1 |
| 3 | Classification by flow; run-of-river figure | 2.1 |
| 4 | Classification by flow; storage dam figure | 2.1 |
| 5 | Classification by flow; pumped storage figure | 2.1 |
| 6 | Classification by load and head | 2.2, 2.3 |
| 7 | Components of a hydel plant | 3 |
| 8 | Impulse vs reaction | 4.1 |
| 9 | Direction of flow | 4.2 |
| 10 | Classification by head; Pelton, Francis, Kaplan sections | 4.3 |
| 11 | Turbine selection chart and rule | 4.4 |
| 12 | Gross head | 5 |
| 13 | Friction loss | 5 |
| 14 | Net head | 5 |
| 15 | Discharge and velocity | 6 |
| 16 | Penstock efficiency | 5 |
| 17 | Water, brake, electric power | 7.1 |
| 18 | Generator speed; total efficiency | 7.2, 7.3 |
| 19 | Hydraulic, mechanical, volumetric efficiency | 7.3 |
| 20 | Turbine head equations; Francis figure | 9 |
| 21 | Problem 1 | 8, Worked Example 1 |
| 22 | Problem 2 | 8, Worked Example 2 |
| 23 | Problem 3 | 8, Worked Example 3 |
| 24 | Peripheral coefficient; Francis velocity triangles | 10.1 |
| 25 | Specific speed and table | 10.2 |
| 26 | Problem 4 | 12, Worked Example 4 |
| 27 | Problem 5 | 12, Worked Example 5 |
| 28 | Problem 6 | 11; 12, Worked Example 6 |
| 29 | End slide | not used (closing) |

## Appendix D. Problem readiness map

| Deck problem | Method sections | Worked example |
|---|---|---|
| 1 Run-of-river efficiency | 7.1 | 1 |
| 2 Francis head and power | 5, 7, 9 | 2 |
| 3 Reservoir drawdown | 7.1 | 3 |
| 4 Pelton design | 6, 10.1 | 4 |
| 5 Unit selection | 7.1, 10.2 | 5 |
| 6 Runoff and flow duration | 11 | 6 |

[^ror-load]: The deck lists run-of-river with pumped storage as peak-load plants. A run-of-river plant with no pondage must use the river flow as it arrives, so it normally runs as a **base-load** plant; only one with pondage (a small headpond filled overnight) can shift water into peak hours. *(Mallare Deck 6, slide 6)*

[^morse]: The deck gives both forms with the same symbol $f$ ("coefficient of friction"). They agree only if $f$ is the Darcy factor in the first and the Fanning factor ($f_{\text{Fanning}} = f_{\text{Darcy}}/4$) in the second: $4 f_F L v^2/(2gD) = 2 f_F L v^2/(gD)$. Using the same numerical $f$ in both gives a fourfold difference. *(Mallare Deck 6, slide 13)*

[^em]: The deck prints $e_m = \dfrac{BP}{\text{Blade power}} = \dfrac{BP - FP}{\text{Blade power}}$. Since brake power is blade power less friction power ($BP = \text{Blade power} - FP$), the second form should read $(\text{Blade power} - FP)/\text{Blade power}$. *(Mallare Deck 6, slide 19)*

[^p1-head]: Problem 1 gives no head. Basing the input on the stream's kinetic energy ($v^2/2g$, equivalently $\tfrac{1}{2}\rho A v^3$) is the only reading the data allows, and it gives the standard answer of 43.4 %. *(Mallare Deck 6, slide 21)*

[^reaction-head]: The deck prints the velocity term as $(v_2^2 - v_1^2)/2g$ with $v_1$ at inlet and $v_2$ at outlet. With those labels the inlet velocity head would be subtracted, which is backwards: the turbine receives the inlet velocity head and loses the outlet one. The correct term is $(v_1^2 - v_2^2)/2g$. With the draft tube exit velocity neglected this becomes $+v_1^2/2g$, as used in Worked Example 2. *(Mallare Deck 6, slide 20)*

[^ns-table]: The table header labels the column $n_q$, which usually denotes the discharge-based specific speed $N\sqrt{Q}/h^{3/4}$. The ranges shown (Francis 80 to 400, Kaplan 340 to 1000) match the power-based metric specific speed $N\sqrt{\text{kW}}/h^{5/4}$ with $h$ in metres, which is 3.81 times the value from the deck's 0.2623 formula. *(Mallare Deck 6, slide 25)*

[^ns-dim]: The deck calls specific speed dimensionless, then gives its unit as rpm. As defined ($N\sqrt{P}/h^{5/4}$ without $\rho$ and $g$) it carries units, which is why the numerical value changes with the unit system and why the 0.2623 constant is needed. *(Mallare Deck 6, slide 25)*

[^p5-ns]: With the metric form $N\sqrt{\text{kW}}/h^{5/4}$, $N_s = 28$ would give 136.6 kW per unit and 117 units, and 28 would lie outside the Francis band of the table. Read as an English-unit value (0.2623 formula), it gives 1986 kW per unit, 8 units, and a metric equivalent of 106.7, inside the Francis band. The English-unit reading is the consistent one. *(Mallare Deck 6, slides 25 and 27)*
