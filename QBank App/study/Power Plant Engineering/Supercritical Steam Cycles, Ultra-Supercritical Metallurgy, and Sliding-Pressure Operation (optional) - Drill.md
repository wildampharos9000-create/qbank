---
type: drill-set
generated: drill_to_md
drill: ppe-supercritical-steam-cycles
area: Power and Industrial Plant Engineering (PIPE)
subject: Power Plant Design with Renewable Energy
semester: 4th Year - 1st Semester
topic: "Supercritical Steam Cycles, Ultra-Supercritical Metallurgy, and Sliding-Pressure Operation (optional)"
companion: "[[Supercritical Steam Cycles, Ultra-Supercritical Metallurgy, and Sliding-Pressure Operation (optional)]]"
tags:
  - drill
---
# Supercritical Steam Cycles, Ultra-Supercritical Metallurgy, and Sliding-Pressure Operation (optional) - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Supercritical Steam Cycles, Ultra-Supercritical Metallurgy, and Sliding-Pressure Operation (optional)]].

## Formulas from memory

> [!question]- SCF1. Critical point of water (pressure, temperature, density)
> $P_{\text{crit}} = 22.064\text{ MPa}$, $T_{\text{crit}} = 373.946\ ^\circ\text{C}$, $\rho_{\text{crit}} = 322\text{ kg/m}^3$, $h_{fg} = 0$

> [!question]- SCF2. Mean temperature of heat addition
> $T_{\text{m,in}} = \dfrac{q_{\text{in}}}{\Delta s_{\text{in}}}$ (K)

> [!question]- SCF3. Single-reheat Rankine cycle efficiency
> $\eta_{\text{cycle}} = \dfrac{(h_1 - h_2) + (h_3 - h_4) - w_p}{(h_1 - h_6) + (h_3 - h_2)}$

> [!question]- SCF4. Net plant efficiency and net heat rate
> $\eta_{\text{net}} = \eta_{\text{cycle}}\,\eta_b\,\eta_{mg}$; $\text{HR}_{\text{net}} = \dfrac{3600}{\eta_{\text{net}}}$ (kJ/kWh)

> [!question]- SCF5. Spiral-wound waterwall tube count and mass flux
> $N_{\text{spiral}} = \dfrac{\text{Perimeter}\cdot\sin\theta}{p}$; $G = \dfrac{4\dot{m}}{N\pi d_i^2}$

> [!question]- SCF6. ASME Section I (PG-27) thick-wall pipe thickness
> $t = \dfrac{P D_o}{2 S E + 2 y P} + C_a$

> [!question]- SCF7. Larson-Miller Parameter for creep rupture
> $\text{LMP} = T(\log_{10} t_r + C)$, with $T$ in K, $t_r$ in h, $C \approx 20$

> [!question]- SCF8. Stodola cone law (high pressure ratio, constant inlet temp.)
> $\dfrac{\dot{m}}{\dot{m}_0} = \dfrac{P_1}{P_{1,0}}\sqrt{\dfrac{T_{1,0}}{T_1}} \approx \dfrac{P_1}{P_{1,0}}$

> [!question]- SCF9. Boiler feed pump shaft power
> $\dot{W}_{\text{BFP}} = \dfrac{\dot{m}\,v_{\text{fw}}(P_{\text{disch}} - P_{\text{in}})}{\eta_{\text{BFP}}}$

> [!question]- SCF10. Specific CO2 emissions from net plant efficiency
> $e_{\text{CO}_2} = \dfrac{e_{\text{fuel}}}{\eta_{\text{net}}}$ ($e_{\text{fuel}} \approx 340.6\text{ kg CO}_2/\text{MWh}_{\text{th}}$ for bituminous coal, LHV)


## Problems with fresh numbers

### SCA1

An ultra-supercritical single-reheat steam cycle has $h_1 = 3465.7$ kJ/kg, $h_2 = 3049$ kJ/kg, $h_3 = 3730$ kJ/kg, $h_4 = 2417.3$ kJ/kg, condenser exit $h_5 = 173.9$ kJ/kg, and actual feed pump work $w_p = 30$ kJ/kg. The boiler efficiency is 0.91, mechanical-generator efficiency is 0.985, net plant output is 660 MW, and coal LHV is 24000 kJ/kg.

> [!question]- Part 1. Find the cycle thermal efficiency.
> **Hint**
>
> $\eta_{\text{cycle}} = [(h_1 - h_2) + (h_3 - h_4) - w_p] / [(h_1 - h_6) + (h_3 - h_2)]$
>
> **Work**
>
> $w_{\text{net}} = 1,699.40$ kJ/kg; $q_{\text{in}} = 3,942.80$ kJ/kg; $\eta_{\text{cycle}} = 43.10$ %
>
> **Answer:** $eta_cycle = 43.10$ %

> [!question]- Part 2. Find the net plant efficiency and net heat rate.
> **Hint**
>
> $\eta_{\text{net}} = \eta_{\text{cycle}}\eta_b\eta_{mg}$; $\text{HR} = 3600/\eta_{\text{net}}$
>
> **Work**
>
> $\eta_{\text{net}} = 38.63$ %; $\text{HR}_{\text{net}} = 9,318.2$ kJ/kWh
>
> **Answer:** $eta_net = 38.63$ %; $HR_net = 9,318.2$ kJ/kWh

> [!question]- Part 3. Find the coal firing rate in metric tons per hour.
> **Hint**
>
> $\dot{m}_{\text{coal}} = P_{\text{net}}(\text{kW}) \times \text{HR} / \text{LHV} / 1000$
>
> **Work**
>
> $\dot{m}_{\text{coal}} = 256.25$ t/h
>
> **Answer:** $m_coal = 256.25$ t/h

### SCA2

A supercritical once-through furnace has a perimeter of 60 m and carries 500 kg/s of water through tubes of inside diameter 0.026 m at a pitch of 0.05 m. The spiral-wound wall is inclined at 20 degrees from horizontal.

> [!question]- Part 1. Find the internal mass flux if the tubes were arranged vertically.
> **Hint**
>
> $N_{\text{vert}} = \text{Perimeter}/p$; $G = \dot{m}/(N A_i)$
>
> **Work**
>
> $N_{\text{vert}} = 1,200$; $G_{\text{vert}} = 784.8$ kg/(m^2*s)
>
> **Answer:** $G_vert = 784.8$ kg/(m^2*s)

> [!question]- Part 2. Find the spiral-wound tube count and internal mass flux.
> **Hint**
>
> $N_{\text{spiral}} = \text{Perimeter}\cdot\sin\theta / p$
>
> **Work**
>
> $N_{\text{spiral}} = 410$; $G_{\text{spiral}} = 2,296.9$ kg/(m^2*s)
>
> **Answer:** $N_spiral = 410.0$ tubes; $G_spiral = 2,296.9$ kg/(m^2*s)

### SCA3

A seamless USC main steam pipe ($E = 1.0$, $y = 0.7$, $C_a = 0$, $\rho = 7800$ kg/m^3) has outside diameter $D_o = 355.6$ mm, design pressure $P = 30$ MPa, and ASME Section II-D allowable stress $S = 68$ MPa at 600 deg C.

> [!question]- Part 1. Find the minimum required wall thickness per ASME Section I (PG-27).
> **Hint**
>
> $t = P D_o / (2 S E + 2 y P)$
>
> **Work**
>
> $t = 59.93$ mm; $D_i = 235.73$ mm
>
> **Answer:** $t = 59.93$ mm

> [!question]- Part 2. Find the pipe mass per meter.
> **Hint**
>
> $m' = \rho (\pi/4)(D_o^2 - D_i^2)$
>
> **Work**
>
> $m' = 434.2$ kg/m
>
> **Answer:** $m_per_m = 434.2$ kg/m

### SCA4

A P91 superheater header is designed for 100,000 hours of creep rupture life at 590 deg C ($C = 20$). Oxide scaling raises its sustained metal temperature by 15 deg C at the same stress.

> [!question]- Part 1. Find the design Larson-Miller Parameter (in K).
> **Hint**
>
> $\text{LMP} = (T_1 + 273.15)(\log_{10} 100000 + C)$
>
> **Work**
>
> $\text{LMP} = 21,578.75$ K
>
> **Answer:** $LMP = 21,578.8$ K

> [!question]- Part 2. Find the reduced creep rupture life in hours and years.
> **Hint**
>
> $\log_{10} t_2 = \text{LMP}/T_2 - C$
>
> **Work**
>
> $\log_{10} t_2 = 4.5730$; $t_2 = 37,408$ h ($4.27$ yr)
>
> **Answer:** $t_r = 37,408$ h; $years = 4.270$ yr

### SCA5

A supercritical unit has full-load steam flow 500 kg/s at 24 MPa and full-load boiler friction drop 2.5 MPa (scaling with flow squared). Feedwater ($v = 0.001108$ m^3/kg) enters the BFP at 0.8 MPa ($\eta_p = 0.84$). Load drops to a flow fraction of 0.6 at constant main steam temperature.

> [!question]- Part 1. Find the sliding-pressure boiler pressure (Stodola law).
> **Hint**
>
> $P_{\text{sp}} = P_0 \times (\dot{m}/\dot{m}_0)$
>
> **Work**
>
> $P_{\text{sp}} = 14.40$ MPa
>
> **Answer:** $P_sp = 14.40$ MPa

> [!question]- Part 2. Find the BFP shaft power under constant-pressure throttling and pure sliding pressure (MW), and the power saved.
> **Hint**
>
> $\dot{W}_{\text{BFP}} = \dot{m} v (P_{\text{boiler}} + \Delta P_{\text{fric}} - P_{\text{in}}) / \eta_p$
>
> **Work**
>
> $\dot{W}_{\text{cp}} = 9.54$ MW; $\dot{W}_{\text{sp}} = 5.74$ MW; saved $3.80$ MW ($39.8$ %)
>
> **Answer:** $W_cp = 9.537$ MW; $W_sp = 5.738$ MW; $W_saved = 3.799$ MW

### SCA6

A bituminous coal plant ($e_{\text{fuel}} = 340.6$ kg CO2/MWh_th, LHV basis) upgrades from a subcritical unit at 35 % net efficiency to an ultra-supercritical unit at 44 % net efficiency.

> [!question]- Part 1. Find the specific CO2 emissions (kg/MWh_e) for both units and the percentage reduction.
> **Hint**
>
> $e_{\text{CO}_2} = e_{\text{fuel}} / \eta_{\text{net}}$
>
> **Work**
>
> Subcritical: $973.1$ kg/MWh; USC: $774.1$ kg/MWh; reduction: $20.5$ %
>
> **Answer:** $CO2_sub = 973.1$ kg/MWh; $CO2_USC = 774.1$ kg/MWh; $reduction = 20.45$ %


## Terms

> [!question]- SCT1. Critical point of water
> The state ($22.064$ MPa, $373.95$ deg C) above which distinct liquid and vapor phases do not coexist and $h_{fg} = 0$.

> [!question]- SCT2. Pseudo-critical temperature ($T_{pc}$)
> The temperature at a fixed supercritical pressure where isobaric specific heat $c_p$ reaches its peak and fluid density drops rapidly.

> [!question]- SCT3. Once-through (Benson) steam generator
> A drumless boiler where the feed pump drives water in a single continuous pass through economizer, waterwall, and superheater with no recirculation above minimum load.

> [!question]- SCT4. Heat-transfer deterioration (HTD)
> Supercritical wall overheating caused by a low-density, low-conductivity vapor-like boundary layer forming when wall temperature exceeds $T_{pc}$ at low mass flux.

> [!question]- SCT5. Spiral-wound furnace waterwall
> Furnace tubes inclined $15$ to $25$ degrees from horizontal to reduce parallel tube count, raise internal mass flux, and equalize radiant heat absorption across all four walls.

> [!question]- SCT6. 100,000-hour creep rupture strength
> The sustained stress that causes creep fracture after 100,000 hours (11.4 years) at a given metal temperature; USC alloy screening uses a 100 MPa benchmark.

> [!question]- SCT7. Type IV weld cracking
> Premature creep cavitation concentrated in the soft fine-grained heat-affected zone (FGHAZ) of 9-12% Cr ferritic-martensitic steel welds (P91/P92).

> [!question]- SCT8. Solid-particle erosion (SPE)
> Mechanical erosion of HP turbine first-stage nozzles and blades by hard magnetite/spinel oxide scale exfoliated from superheater tube inner walls.

> [!question]- SCT9. Stodola's cone law (ellipse law)
> The relation showing that multistage turbine mass flow varies proportionally with inlet pressure and inversely with the square root of inlet absolute temperature when valves are wide open.

> [!question]- SCT10. Hybrid (modified) sliding-pressure operation
> Sliding boiler pressure with load while keeping turbine governor valves slightly throttled (85-90% open) to retain 5-10% immediate spinning reserve for grid frequency control.


## Theory check

> [!question]- SCQ1. Why can a natural-circulation drum boiler not operate at 25 MPa?
> Above 22.064 MPa there is no liquid-vapor phase boundary ($h_{fg} = 0$), so gravity cannot separate steam in a drum and no two-phase buoyancy head exists.

> [!question]- SCQ2. Why do supercritical plants always require at least single reheat?
> Expanding 28 MPa, 600 deg C steam directly to condenser pressure yields roughly 18-19% exhaust moisture, which destroys LP last-stage blades; reheat keeps moisture below 10-12%.

> [!question]- SCQ3. Why are austenitic steels (Super304H) used for thin superheater tubes but not thick USC headers?
> Austenitic steels have ~40% higher thermal expansion and ~35% lower thermal conductivity than P91/P92, causing severe thermal-fatigue cracking in thick-walled headers.

> [!question]- SCQ4. Why does a Benson once-through boiler require full-flow condensate polishing (TDS < 20 ppb)?
> Because it has no steam drum and zero blowdown; any dissolved solids entering the boiler either plate out in the furnace tubes or deposit on the HP turbine blades.

> [!question]- SCQ5. How does boiler feed pump power scale with load under pure sliding pressure versus constant-pressure throttling?
> Under sliding pressure, both flow and discharge pressure fall linearly with load, so BFP power scales roughly with load squared (25% power at 50% load vs. ~50% under constant pressure).

> [!question]- SCQ6. What happens to HP turbine first-stage temperature during constant-pressure throttling at 50% load?
> Isenthalpic throttling of real high-pressure steam from 25 MPa to 12.5 MPa cools it by over 40 deg C (Joule-Thomson effect), imposing thermal fatigue on the HP rotor.
