---
type: drill-set
generated: drill_to_md
drill: bosh-fire-protection-and-industrial
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Basic Occupational Safety and Health
semester: 4th Year - 2nd Semester
topic: "Fire protection & industrial safety"
companion: "[[Fire protection & industrial safety - Reviewer]]"
tags:
  - drill
---
# Fire protection & industrial safety - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Fire protection & industrial safety - Reviewer]].

## Formulas from memory

> [!question]- FPF1. Minimum water-solution discharge flow rate $Q$ for a special-hazard sprinkler area
> $$Q = d_{\text{min}} A$$ with $d_{\text{min}}$ in $\text{gpm/ft}^2$, $A$ in $\text{ft}^2$, and $Q$ in $\text{gpm}$ (convert via $1\text{ US gal} = 3.78541\text{ L}$).

> [!question]- FPF2. Fire water reserve volume $V$ for a required discharge duration $t$
> $$V = Q \cdot t$$ with $Q$ in $\text{gpm}$ (or $\text{m}^3/\text{min}$) and $t$ in $\text{min}$ ($1\text{ US gal} = 0.00378541\text{ m}^3$).

> [!question]- FPF3. Static hydrostatic pressure rise $\Delta P_{\text{static}}$ across a standpipe or sprinkler elevation rise $H$
> $$\Delta P_{\text{static}} = \gamma_w H$$ with $\gamma_w = 9.81\text{ kN/m}^3$, $H$ in $\text{m}$, and $\Delta P_{\text{static}}$ in $\text{kPa}$ (convert via $1\text{ psi} = 6.89476\text{ kPa}$).

> [!question]- FPF4. Ground-floor fire pump base discharge pressure $P_{\text{base}}$ and the maximum sprinkler-head pressure cap
> $$P_{\text{base}} = P_{\text{top}} + \Delta P_{\text{static}} + \Delta P_f$$ Sprinkler heads must never be subjected to more than $175\text{ psi}$ ($1,207\text{ kPa}$), requiring vertical pressure zones or listed PRVs if exceeded.

> [!question]- FPF5. Maximum workroom occupancy $N_{\max}$ under the Philippine Mechanical Engineering Code
> $$N_{\max} = \left\lfloor \frac{V_{\text{room}}}{12\text{ m}^3} \right\rfloor = \left\lfloor \frac{V_{\text{room, ft}^3}}{424\text{ ft}^3} \right\rfloor$$ with $V_{\text{room}} = LWH$ and minimum ceiling height $H \ge 3,000\text{ mm}$ ($3.0\text{ m}$).

> [!question]- FPF6. Factor of safety $FS$ in ductile bending with a stress concentration factor $K_t$
> $$FS = \frac{S_y}{\sigma_{\max}} = \frac{S_y}{K_t \sigma_{\text{nom}}}, \quad \sigma_{\text{nom}} = \frac{M}{Z}$$ with $S_y$ and $\sigma$ in $\text{MPa}$ (or $\text{psi}$), $M$ in $\text{N}\cdot\text{m}$, and $Z$ in $\text{m}^3$.

> [!question]- FPF7. Cantilever end-load bending moment $M$ and section modulus $Z$ of a square bar of side $b$
> $$M = FL = mgL, \quad Z = \frac{b^3}{6}$$ with $g = 9.81\text{ m/s}^2$, $L$ and $b$ in $\text{m}$, $M$ in $\text{N}\cdot\text{m}$, and $Z$ in $\text{m}^3$.

> [!question]- FPF8. Factor of safety $FS$ and maximum torsional shear stress $\tau$ for a solid circular shaft in pure torsion
> $$\tau = \frac{16T}{\pi d^3}, \quad FS = \frac{S_{su}}{\tau}$$ with $T$ in $\text{in.}\cdot\text{lb}$ (or $\text{N}\cdot\text{m}$), $d$ in $\text{in.}$ (or $\text{m}$), and $S_{su}, \tau$ in $\text{psi}$ (or $\text{Pa}$).

> [!question]- FPF9. Shaft torque $T$ (in $\text{in.}\cdot\text{lb}$) from transmitted horsepower $P_{\text{hp}}$ and rotational speed $N_{\text{rpm}}$
> $$T = \frac{63,025\,P_{\text{hp}}}{N_{\text{rpm}}} \approx \frac{63,000\,P_{\text{hp}}}{N_{\text{rpm}}}$$ (the standard board approximation $63,000$ gives clean integer torque values).

> [!question]- FPF10. Required set-screw holding force $F_h$ with factor of safety $FS$ on a shaft of diameter $d$
> $$F_h = FS \cdot F_t = FS \cdot \frac{T}{r} = FS \cdot \frac{2T}{d}$$ where $r = d/2$ is the shaft radius and $F_t$ is the tangential force at the shaft surface.


## Problems with fresh numbers

### FPP1

A $2000\text{ ft}^2$ aircraft servicing bay is protected by an overhead closed-head foam-water sprinkler system with a minimum discharge rate of $0.16\text{ gpm/ft}^2$. Take $1\text{ US gal} = 3.78541\text{ L} = 0.00378541\text{ m}^3$.

> [!question]- Part 1. Find the minimum required water-solution flow rate in $\text{gpm}$ and in $\text{L/min}$.
> **Hint**
>
> $Q = d_{\text{min}} A$ and $Q_{\text{SI}} = Q \times 3.78541$.
>
> **Work**
>
> $Q = (0.16)(2000) = 320.0\text{ gpm}$; $Q_{\text{SI}} = (320.0)(3.78541) = 1,211.3\text{ L/min}$
>
> **Answer:** $Q (gpm) = 320.0$ gpm; $Q (L/min) = 1,211.3$ L/min

> [!question]- Part 2. Find the total solution volume required for a 45-minute discharge duration in $\text{US gal}$ and in $\text{m}^3$.
> **Hint**
>
> $V = Q \cdot t$ and $V_{\text{SI}} = V_{\text{gal}} \times 0.00378541$.
>
> **Work**
>
> $V = (320.0)(45) = 14,400\text{ US gal}$; $V_{\text{SI}} = (14,400)(0.00378541) = 54.51\text{ m}^3$
>
> **Answer:** $V (US gal) = 14,400$ US gal; $V (m^3) = 54.51$ m^3

### FPP2

A $800\text{ ft}^2$ storage room for cellulose nitrate (pyroxylin) plastic articles is protected by an approved automatic sprinkler system requiring a minimum discharge rate of $1.66\text{ gpm/ft}^2$. Take $1\text{ US gal} = 3.78541\text{ L}$.

> [!question]- Part 1. Find the minimum required sprinkler flow rate in $\text{gpm}$ and in $\text{L/min}$.
> **Hint**
>
> $Q = d_{\text{min}} A$ and multiply $\text{gpm}$ by $3.78541$ to convert to $\text{L/min}$.
>
> **Work**
>
> $Q = (1.66)(800) = 1,328.0\text{ gpm}$; $Q_{\text{SI}} = (1,328.0)(3.78541) = 5,027.0\text{ L/min}$
>
> **Answer:** $Q (gpm) = 1,328.0$ gpm; $Q (L/min) = 5,027.0$ L/min

### FPP3

A 23-storey business office building has a uniform floor-to-floor height of $3.2\text{ m}$. A Class I wet standpipe requires $65\text{ psi}$ residual pressure at the top outlet, and pipe friction loss at design flow is $14\text{ psi}$. Take $\gamma_w = 9.81\text{ kN/m}^3$ and $1\text{ psi} = 6.89476\text{ kPa}$.

> [!question]- Part 1. Find the static hydrostatic pressure rise from the ground-floor pump to the top outlet in $\text{psi}$.
> **Hint**
>
> Compute total height $H = n \cdot h_{\text{floor}}$, $\Delta P_{\text{static}} = \gamma_w H$ in $\text{kPa}$, then divide by $6.89476$.
>
> **Work**
>
> $H = (23)(3.2) = 73.6\text{ m}$; $\Delta P_{\text{static}} = (9.81)(73.6) = 722.02\text{ kPa} = 104.72\text{ psi}$
>
> **Answer:** $dP_static = 104.72$ psi

> [!question]- Part 2. Find the required ground-floor pump discharge pressure $P_{\text{base}}$ and the amount by which it exceeds the $175\text{ psi}$ sprinkler-head limit (both in $\text{psi}$).
> **Hint**
>
> $P_{\text{base}} = P_{\text{top}} + \Delta P_{\text{static}} + \Delta P_f$, and excess $= P_{\text{base}} - 175$.
>
> **Work**
>
> $P_{\text{base}} = 65 + 104.72 + 14 = 183.72\text{ psi}$; excess $= 183.72 - 175 = 8.72\text{ psi}$
>
> **Answer:** $P_base = 183.72$ psi; $Excess over 175 psi = 8.720$ psi

### FPP4

A factory maintenance shop measures $24.0\text{ m}$ long by $10.0\text{ m}$ wide with a clear floor-to-ceiling height of $3.0\text{ m}$ (meeting the $3,000\text{ mm}$ PME Code minimum).

> [!question]- Part 1. Find the workroom air volume in $\text{m}^3$ and the maximum number of workers permitted under the $12\text{ m}^3/\text{person}$ PME Code rule.
> **Hint**
>
> $V_{\text{room}} = L \times W \times H$ and $N_{\max} = V_{\text{room}} / 12$.
>
> **Work**
>
> $V_{\text{room}} = (24.0)(10.0)(3.0) = 720.0\text{ m}^3$; $N_{\max} = 720.0 / 12 = 60\text{ persons}$
>
> **Answer:** $V_room = 720.0$ m^3; $N_max = 60.00$ persons

### FPP5

A $2.2\text{ m}$ long, $12\text{ cm} \times 12\text{ cm}$ square steel bar is held firmly at one end (cantilever) and supports a $2000\text{ kg}$ load at its free end. The steel has a yield strength $S_y = 350\text{ MPa}$, and the stress concentration factor at the fixed support is $K_t = 1.1$. Take $g = 9.81\text{ m/s}^2$.

> [!question]- Part 1. Find the peak bending stress $\sigma_{\max}$ at the fixed support in $\text{MPa}$.
> **Hint**
>
> $F = mg$, $M = FL$, $Z = b^3/6$ (with $b$ in $\text{m}$), and $\sigma_{\max} = K_t(M/Z)$.
>
> **Work**
>
> $M = (2000)(9.81)(2.2) = 43,164.0\text{ N}\cdot\text{m}$; $\sigma_{\text{nom}} = M/Z = 149.88\text{ MPa}$; $\sigma_{\max} = (1.1)(149.88) = 164.86\text{ MPa}$
>
> **Answer:** $sigma_max = 164.86$ MPa

> [!question]- Part 2. Determine the factor of safety $FS$ used in the design.
> **Hint**
>
> $FS = S_y / \sigma_{\max}$.
>
> **Work**
>
> $FS = 350 / 164.86 = 2.12$
>
> **Answer:** $FS = 2.123$

### FPP6

A $3.00\text{ in.}$ diameter solid steel shaft has a rated shear strength basis of $S_{su} = 45000\text{ psi}$ and transmits a steady torque $T = 52500\text{ in.}\cdot\text{lb}$.

> [!question]- Part 1. Find the maximum torsional shear stress $\tau$ in $\text{psi}$ and the factor of safety $FS$.
> **Hint**
>
> $\tau = 16T / (\pi d^3)$ and $FS = S_{su} / \tau$.
>
> **Work**
>
> $\tau = 16(52500) / [\pi (3.00)^3] = 9,903.0\text{ psi}$; $FS = 45000 / 9,903.0 = 4.54$
>
> **Answer:** $tau = 9,903.0$ psi; $FS = 4.544$

### FPP7

A set screw fastens a pulley to a $2.0\text{ in.}$ diameter shaft transmitting $6\text{ hp}$ at $200\text{ rpm}$. Use the standard board torque relation $T = 63,000 P_{\text{hp}} / N_{\text{rpm}}$ and a factor of safety $FS = 3$.

> [!question]- Part 1. Find the transmitted torque $T$ in $\text{in.}\cdot\text{lb}$ and the required set-screw holding force $F_h$ in $\text{lb}$.
> **Hint**
>
> $T = 63,000 P_{\text{hp}} / N_{\text{rpm}}$, $F_t = T / (d/2)$, and $F_h = FS \cdot F_t$.
>
> **Work**
>
> $T = 63,000(6) / 200 = 1,890.0\text{ in.}\cdot\text{lb}$; $F_t = 1,890.0 / 1.00 = 1,890.0\text{ lb}$; $F_h = (3)(1,890.0) = 5,670.0\text{ lb}$
>
> **Answer:** $T = 1,890.0$ in-lb; $F_h = 5,670.0$ lb

### FPP8

An eccentric is fastened to a $3.0\text{ in.}$ diameter shaft by a set screw. The eccentric center is $0.75\text{ in.}$ from the shaft center when a tensile rod force of $1900\text{ lb}$ acts perpendicular to the line of centers. Take $FS = 6$.

> [!question]- Part 1. Find the tangential force $F_t$ at the shaft surface and the required set-screw holding force $F_h$ (both in $\text{lb}$).
> **Hint**
>
> $T = F_{\text{rod}} \cdot e$, $F_t = T / (d/2)$, and $F_h = FS \cdot F_t$.
>
> **Work**
>
> $T = (1900)(0.75) = 1,425.0\text{ in.}\cdot\text{lb}$; $F_t = 1,425.0 / 1.50 = 950.00\text{ lb}$; $F_h = (6)(950.00) = 5,700.0\text{ lb}$
>
> **Answer:** $F_t = 950.00$ lb; $F_h = 5,700.0$ lb


## Terms

> [!question]- FPT1. Fire tetrahedron and its four extinguishing mechanisms
> The four elements of flaming combustion are fuel, oxygen, heat at ignition temperature, and an uninhibited free-radical chain reaction. Removing them corresponds to starvation (fuel), smothering (oxygen, $< 15\%$), cooling (heat), and chemical inhibition (chain reaction).

> [!question]- FPT2. Starvation (in fire protection)
> The process of separating or removing burning or combustible material from the neighborhood of the fire (such as closing a fuel-oil/LPG shutoff valve or clearing stacked pallets).

> [!question]- FPT3. Fire wall
> A structural wall designed to prevent the spread of fire from one side to the other, having a fire-resistance rating of not less than $4\text{ hours}$ and remaining standing even if framing on one side fails.

> [!question]- FPT4. Non-combustible material (code criterion)
> A material, commodity, or packaging that will not ignite, burn, or liberate flammable gases when heated to $745\ ^\circ\text{C}$ (printed as $749\ ^\circ\text{C}$ or $1,380\ ^\circ\text{F}$ on older sheets) for $5\text{ minutes}$.

> [!question]- FPT5. Means of egress and occupant load
> Means of egress is a continuous, unobstructed route of exit from any point in a building to a public way. Occupant load is the maximum number of persons allowed to occupy a particular building or floor area.

> [!question]- FPT6. Horizontal channel (warehouse fire storage)
> Any uninterrupted space in excess of $1,524\text{ mm}$ ($5\text{ ft}$ or $1.524\text{ m}$) in length between horizontal layers of stored commodities.

> [!question]- FPT7. Clean agent (NFPA 2001)
> An electrically non-conducting, volatile, or gaseous fire extinguishant that does not leave a residue upon evaporation (replaces ozone-depleting Halon 1301 in occupied data centers and control rooms).

> [!question]- FPT8. Wet-chemical extinguishing agent (NFPA 17A)
> A solution of water and potassium carbonate, potassium acetate, or both; on Class K cooking oils it triggers saponification, forming a soapy foam blanket that cools the oil and seals out oxygen.

> [!question]- FPT9. Retard chamber (on a wet-pipe sprinkler alarm check valve)
> A small holding tank with a restricted bottom drain on a wet-pipe alarm check valve. Brief water-main pressure surges drain harmlessly before the chamber fills, minimizing spurious (false) alarms.

> [!question]- FPT10. Nuisance alarm (NFPA 72) and Impairment Coordinator (NFPA 25)
> A nuisance alarm is an alarm caused by mechanical failure, malfunction, improper installation, poor maintenance, or an undetermined cause. An Impairment Coordinator is the designated person responsible for maintaining a fire protection system and managing out-of-service impairments.

> [!question]- FPT11. Chain guards
> Fixed-mounted or movable hood guards covering the length of run of power chains to prevent operator contact with sprockets/links and whip injury if a chain snaps.

> [!question]- FPT12. Downtime (in industrial plant safety and maintenance)
> Production time lost due to equipment breakdowns, waiting for tools or materials, minor accidents, and unplanned interruptions.


## Theory check

> [!question]- FPC1. Classify Fire Classes A through K and explain why water is prohibited on Class B, C, and D fires.
> A = ordinary solids (wood, paper, cloth, rubber, plastics); B = flammable liquids and gases (oil, gasoline, LPG; foam is most effective for oil); C = energized electrical; D = combustible metals (Mg, Na, K, Ti); K = cooking oils/fats. Water spreads burning oil by sinking and boiling (Class B), conducts electricity to the operator (Class C), and reacts with burning metals to release explosive $\text{H}_2$ (Class D).

> [!question]- FPC2. Why are fixed $\text{CO}_2$ extinguishing systems (NFPA 12) prohibited in normally occupied spaces, and what system should be used instead?
> Extinguishing concentrations of $\text{CO}_2$ ($\ge 34\%$ by volume) displace oxygen and cause rapid asphyxiation. Specify an NFPA 2001 clean agent system, which is electrically non-conductive, residue-free, and safe for occupied spaces at design concentration.

> [!question]- FPC3. State the mandatory inspection/renewal intervals for dry-chemical systems, $\text{CO}_2$ systems, high-pressure $\text{CO}_2$ cylinders, and unused refrigeration helmet canisters.
> Dry-chemical systems: every $6\text{ months}$; high-pressure $\text{CO}_2$ cylinder weighing and hydrostatic-test verification: every $6\text{ months}$; full $\text{CO}_2$ system operational test: every $12\text{ months}$; unused refrigeration helmet canisters: renewed at least once every $2\text{ years}$ (discard immediately once used or unsealed).

> [!question]- FPC4. Compare the four automatic sprinkler architectures (wet-pipe, dry-pipe, pre-action, deluge) and their primary applications.
> Wet-pipe holds pressurized water for fastest response (Philippine standard). Dry-pipe holds pressurized air/$\text{N}_2$ for freezers/cold storage. Pre-action requires a separate detector to open the valve before heat opens a closed head (data centers, museums). Deluge uses open heads that all spray at once upon detection (transformers, fuel racks, aircraft hangars).

> [!question]- FPC5. List the key RA 9514 / PME Code automatic sprinkler triggers and limits (head pressure, business height, open-plan exit travel, low-rise exception, extinguisher height).
> Maximum sprinkler-head pressure: $175\text{ psi}$ ($1,207\text{ kPa}$); business occupancy height trigger: over $15\text{ m}$; flexible/open-plan exit travel trigger: over $46\text{ m}$ ($150\text{ ft}$); exterior-access guest-suite exception: up to and including $3\text{ storeys}$; portable extinguisher mounting height: $1,500\text{ mm}$ ($5\text{ ft}$) to top (bottom $\ge 100\text{ mm}$ off floor).

> [!question]- FPC6. Distinguish Standpipe Classes I, II, and III, manual dry vs. manual wet standpipes, and the 8-storey building threshold.
> Class I = $2\frac{1}{2}\text{ in.}$ ($65\text{ mm}$, fire department; wet required in underground buildings); Class II = $1\frac{1}{2}\text{ in.}$ ($38\text{ mm}$, occupants); Class III = both. Manual dry has no water supply; manual wet stays filled to avoid delay, yet both require a BFP pumper at the FDC. Dry standpipes stop at $8\text{ storeys}$; buildings over $8\text{ storeys}$ require wet standpipes.

> [!question]- FPC7. State the PME Code workroom dimensions, machine-guarding height envelope, and remote lubrication clearance.
> Workroom floor-to-ceiling height $\ge 3,000\text{ mm}$ ($3.0\text{ m}$); workspace air volume $\ge 12\text{ m}^3/\text{person}$ ($424\text{ ft}^3/\text{person}$); indoor standard railings $\ge 1,000\text{ mm}$ ($42\text{ in.}$ on exposed building sides). Exposed flywheels, belts, pulleys, clutches, chains, and screw conveyors within $2,100\text{ mm}$ ($7\text{ ft}$) of the floor must be guarded; lubrication points on running machines must sit $\ge 300\text{ mm}$ from dangerous moving parts.

> [!question]- FPC8. State the key boiler room clearances, mandatory shop signage, and critical precautions when pouring molten Babbitt metal.
> Boiler rooms require at least $2$ exits, $\ge 3\text{ m}$ setback from non-fire-resistive walls, $\ge 2,130\text{ mm}$ overhead boiler-to-ceiling clearance ($\ge 915\text{ mm}$ above valve stems), $\ge 455\text{ mm}$ catwalks, and $\ge 2$ safety valves above $46.5\text{ m}^2$ heating surface or $910\text{ kg/h}$. Machine/welding/foundry shops require safety notices in markers/boards; pouring Babbitt requires PPE, well-ventilated workspace, and drying/preheating the shell and ladle to prevent steam explosions.

> [!question]- FPC9. List the five levels of the Hierarchy of Hazard Controls and the four stages of the High Air Pollution Alert Warning System in order.
> Hierarchy of Controls (most to least reliable): 1. Elimination, 2. Substitution, 3. Engineering controls, 4. Administrative controls, 5. PPE. High Air Pollution Alert Warning System (lowest to highest severity): 1. Forecast, 2. Alert, 3. Warning, 4. Emergency.

> [!question]- FPC10. Recall the standard board-tested industrial factors of safety ($FS$) for light springs, set screws, soil bearing, boilers, leather belts, and cast-iron flywheels.
> Springs (light service): $1.5$; set screws (steady): $3$ (up to $6$ for shock/eccentric); machine foundation soil bearing: $4$; existing power boilers: $4.5$ minimum ($9$ for HRT lap seams $> 3,650\text{ mm}$); reinstalled boilers: $5$ (butt/double-strap) or $6$ (lap-riveted); leather belts: $10$; cast-iron flywheels: $10$ to $13$.
