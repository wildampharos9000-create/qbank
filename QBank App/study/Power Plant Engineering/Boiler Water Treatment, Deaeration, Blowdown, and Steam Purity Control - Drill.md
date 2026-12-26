---
type: drill-set
generated: drill_to_md
drill: ppe-boiler-water-treatment
area: Power and Industrial Plant Engineering (PIPE)
subject: Power Plant Design with Renewable Energy
semester: 4th Year - 1st Semester
topic: "Boiler Water Treatment, Deaeration, Blowdown, and Steam Purity Control"
companion: "[[Boiler Water Treatment, Deaeration, Blowdown, and Steam Purity Control]]"
tags:
  - drill
---
# Boiler Water Treatment, Deaeration, Blowdown, and Steam Purity Control - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Boiler Water Treatment, Deaeration, Blowdown, and Steam Purity Control]].

## Formulas from memory

> [!question]- F1. Reverse osmosis recovery fraction $R$, salt rejection $\text{SR}$, and reject concentration $C_r$
> $$R = \frac{Q_p}{Q_f}, \qquad \text{SR} = 1 - \frac{C_p}{C_f}, \qquad C_r = \frac{Q_f C_f - Q_p C_p}{Q_r}$$
> where $Q_r = Q_f - Q_p$.

> [!question]- F2. Mixed-bed ion-exchange resin run length $t_{\text{run}}$ between regenerations
> $$t_{\text{run}} = \frac{V_{\text{resin}} \cdot \text{Cap}}{Q_p C_p \times 10^{-3}}$$
> with $V_{\text{resin}}$ in $\text{m}^3$, $\text{Cap}$ in $\text{kg CaCO}_3/\text{m}^3$, $Q_p$ in $\text{m}^3/\text{h}$, and $C_p$ in $\text{mg/L}$ as $\text{CaCO}_3$.

> [!question]- F3. Steady-flow heating steam flow $\dot m_s$ required by a pressurized thermal deaerator (including vent steam $\dot m_v$)
> $$\dot m_s = \frac{\dot m_{fw}(h_{f,\text{da}} - h_c) + \dot m_v(h_{g,\text{da}} - h_c)}{h_s - h_c}$$
> and incoming condensate plus makeup is $\dot m_c = \dot m_{fw} + \dot m_v - \dot m_s$.

> [!question]- F4. Available NPSH and minimum static elevation $Z_{\text{da}}$ of a pressurized deaerator above the boiler feed pump
> $$\text{NPSH}_A = Z_{\text{da}} - h_{\text{loss}} \ge \text{NPSH}_R + \Delta Z_{\text{margin}}$$
> Because the stored feedwater is saturated ($p_{\text{da}} = p_v$), the pressure-head margin $(p_{\text{da}} - p_v)/(\rho g)$ is zero.

> [!question]- F5. Stoichiometric oxygen-scavenging ratios for sodium sulfite ($\text{Na}_2\text{SO}_3$) and hydrazine ($\text{N}_2\text{H}_4$)
> - Sodium sulfite: $7.88\text{ mg Na}_2\text{SO}_3 / \text{mg O}_2$ ($2\text{Na}_2\text{SO}_3 + \text{O}_2 \to 2\text{Na}_2\text{SO}_4$, max $\approx 6.2\text{ MPa}$)
> - Hydrazine: $1.00\text{ mg N}_2\text{H}_4 / \text{mg O}_2$ ($\text{N}_2\text{H}_4 + \text{O}_2 \to \text{N}_2 + 2\text{H}_2\text{O}$, adds zero solids)

> [!question]- F6. Cycles of concentration ($\text{COC}$), blowdown fraction $b$, and blowdown mass flow $\dot m_{bo}$ from steam output $\dot m_s$
> $$\text{COC} = \frac{C_B}{C_F} = \frac{\dot m_{fw}}{\dot m_{bo}}, \qquad b = \frac{C_F}{C_B} = \frac{1}{\text{COC}}, \qquad \dot m_{bo} = \dot m_s \frac{b}{1 - b} = \frac{\dot m_s}{\text{COC} - 1}$$

> [!question]- F7. Unrecovered blowdown heat loss $\dot Q_{bo}$ and useful steam boiler efficiency $\eta_{b,\text{useful}}$
> $$\dot Q_{bo} = \dot m_{bo}(h_{f,\text{drum}} - h_{fw}), \qquad \eta_{b,\text{useful}} = \frac{\dot m_s(h_s - h_{fw})}{\dot m_f Q_h}$$

> [!question]- F8. Flash steam fraction $x_f$ in an isenthalpic blowdown flash tank
> $$x_f = \frac{h_{f,\text{drum}} - h_{f,\text{fl}}}{h_{fg,\text{fl}}}, \qquad \dot m_{\text{flash}} = x_f \dot m_{bo}, \qquad \dot m_{\text{drain}} = (1 - x_f)\dot m_{bo}$$

> [!question]- F9. Total steam silica carryover combining mechanical moisture carryover and vaporous volatility
> $$C_{s,\text{total}} = C_{s,\text{mech}} + C_{s,\text{vap}} = (m_c + K_{\text{SiO}_2}) C_{B,\text{SiO}_2}$$
> where $m_c$ is the mechanical moisture carryover fraction and $K_{\text{SiO}_2}$ is the silica distribution ratio.

> [!question]- F10. Final superheated steam TDS after interstage spray attemperation
> $$C_{s,\text{final}} = (1 - f_{\text{spray}}) C_{s,\text{drum}} + f_{\text{spray}} C_{\text{spray}}$$
> 100% of dissolved solids in the attemperator spray water enter the main steam.


## Problems

### P1. RO and mixed-bed demineralizer sizing

A steam plant requires $Q_p = 20.0\text{ m}^3/\text{h}$ of demineralized make-up water. Clarified feedwater has an ionic load of $C_f = 280\text{ mg/L}$ as $\text{CaCO}_3$. An RO skid runs at recovery $R = 75\%$ and salt rejection $\text{SR} = 96.0\%$, feeding a mixed-bed polisher with $V_{\text{resin}} = 2.0\text{ m}^3$ of resin rated at $35\text{ kg CaCO}_3/\text{m}^3$.

> [!question]- Part 1. Find the required RO feed flow $Q_f$ ($\text{m}^3/\text{h}$) and permeate concentration $C_p$ ($\text{mg/L}$ as $\text{CaCO}_3$).
> **Hint**
>
> Use $Q_f = Q_p / R$ and $C_p = C_f(1 - \text{SR})$.
>
> **Work**
>
> $Q_f = 20.0 / 0.75 = 26.67\text{ m}^3/\text{h}$; $C_p = 280(1 - 0.960) = 11.20\text{ mg/L}$.
>
> **Answer:** $Q_f = 26.67$ m^3/h; $C_p = 11.20$ mg/L

> [!question]- Part 2. Find the mixed-bed polisher run length $t_{\text{run}}$ in hours between regenerations.
> **Hint**
>
> Convert $C_p$ in $\text{mg/L}$ to $\text{kg/m}^3$ by multiplying by $10^{-3}$, then divide total resin capacity $V_{\text{resin}} \cdot \text{Cap}$ by $Q_p C_p \times 10^{-3}$.
>
> **Work**
>
> Ionic load $= 20.0 \times 11.20 \times 10^{-3} = 0.2240\text{ kg/h}$; $t_{\text{run}} = (2.0 \times 35) / 0.2240 = 312.5\text{ h}$.
>
> **Answer:** $t_{\text{run}} = 312.5$ h

### P2. Pressurized deaerator balance and BFP static elevation

A pressurized deaerator at $0.40\text{ MPa abs}$ ($h_{f,\text{da}} = 604.72\text{ kJ/kg}$, $h_{g,\text{da}} = 2{,}738.06\text{ kJ/kg}$) supplies $\dot m_{fw} = 60\text{ kg/s}$ of saturated feedwater. Extraction steam enters with $h_s = 2,860\text{ kJ/kg}$, incoming condensate enters with $h_c = 314\text{ kJ/kg}$, and vent steam is $0.25\%$ of $\dot m_{fw}$. The boiler feed pump requires $\text{NPSH}_R = 7.0\text{ m}$, suction losses are $1.8\text{ m}$, and the transient margin is $2.0\text{ m}$.

> [!question]- Part 1. Calculate the required extraction steam flow $\dot m_s$ ($\text{kg/s}$).
> **Hint**
>
> Eliminate $\dot m_c = \dot m_{fw} + \dot m_v - \dot m_s$ from the steady-flow energy balance.
>
> **Work**
>
> $\dot m_v = 0.1500\text{ kg/s}$; $\dot m_s = [60(604.72 - 314) + 0.1500(2738.06 - 314)] / (2,860 - 314) = 6.99\text{ kg/s}$.
>
> **Answer:** $\dot m_s = 6.994$ kg/s

> [!question]- Part 2. Find the required design static elevation $Z_{\text{design}}$ ($\text{m}$) of the deaerator water level above the BFP centerline.
> **Hint**
>
> Because stored water is saturated ($p_{\text{da}} = p_v$), $Z_{\text{design}} = \text{NPSH}_R + h_{\text{loss}} + \Delta Z_{\text{margin}}$.
>
> **Work**
>
> $Z_{\text{design}} = 7.0 + 1.8 + 2.0 = 10.8\text{ m}$.
>
> **Answer:** $Z_{\text{design}} = 10.80$ m

### P3. Chemical oxygen scavenger dosing

A medium-pressure boiler uses $\dot m_{fw} = 50,000\text{ kg/h}$ of feedwater continuously ($24\text{ h/day}$). Residual dissolved oxygen leaving the deaerator is $20\text{ ppb}$ ($0.020\text{ mg/kg}$). Sodium sulfite ($\text{Na}_2\text{SO}_3$, stoichiometric ratio $7.878\text{ mg/mg O}_2$) is dosed at $10\%$ excess, and hydrazine ($\text{N}_2\text{H}_4$, stoichiometric ratio $1.002\text{ mg/mg O}_2$) is evaluated at $15\%$ excess.

> [!question]- Part 1. Find the daily sodium sulfite requirement ($\text{kg/day}$).
> **Hint**
>
> Dose in $\text{ppm}$ $= \text{O}_2(\text{ppm}) \times 7.878 \times (1 + \text{excess})$; multiply by daily feedwater mass ($\text{kg/day}$) and $10^{-6}$.
>
> **Work**
>
> Dose $= 0.020 \times 7.878 \times (1 + 10/100) = 0.1733\text{ ppm}$; daily mass $= 50,000 \times 24 \times 0.1733 \times 10^{-6} = 0.208\text{ kg/day}$.
>
> **Answer:** $m_{\text{Na}_2\text{SO}_3} = 0.2080$ kg/day

> [!question]- Part 2. Find the daily hydrazine requirement ($\text{kg/day}$).
> **Hint**
>
> Repeat with stoichiometric ratio $1.002$ and the hydrazine excess percentage.
>
> **Work**
>
> Dose $= 0.020 \times 1.002 \times (1 + 15/100) = 0.0230\text{ ppm}$; daily mass $= 50,000 \times 24 \times 0.0230 \times 10^{-6} = 0.0277\text{ kg/day}$.
>
> **Answer:** $m_{\text{N}_2\text{H}_4} = 0.02766$ kg/day

### P4. Multi-constraint continuous blowdown and heat loss

A $4.0\text{ MPa}$ boiler generates $\dot m_s = 20,000\text{ kg/h}$ of steam ($h_s = 3{,}261.36\text{ kJ/kg}$) from feedwater at $h_{fw} = 548.92\text{ kJ/kg}$ ($h_{f,\text{drum}} = 1{,}087.43\text{ kJ/kg}$). Feedwater has $\text{TDS} = 120\text{ ppm}$ (drum limit $2{,}000\text{ ppm}$) and silica $\text{SiO}_2 = 3.5\text{ ppm}$ (drum limit $30\text{ ppm}$).

> [!question]- Part 1. Determine the governing Cycles of Concentration ($\text{COC}_{\text{gov}}$) and minimum continuous blowdown rate $\dot m_{bo}$ ($\text{kg/h}$).
> **Hint**
>
> Compute $\text{COC}$ for both TDS and silica, pick the smaller value, then use $\dot m_{bo} = \dot m_s / (\text{COC}_{\text{gov}} - 1)$.
>
> **Work**
>
> $\text{COC}_{\text{TDS}} = 16.67$, $\text{COC}_{\text{SiO}_2} = 8.57$, so $\text{COC}_{\text{gov}} = 8.57$ and $\dot m_{bo} = 20,000 / (8.57 - 1) = 2,641.5\text{ kg/h}$.
>
> **Answer:** $\text{COC}_{\text{gov}} = 8.571$; $\dot m_{bo} = 2,641.5$ kg/h

> [!question]- Part 2. Compute the unrecovered blowdown heat loss $\dot Q_{bo}$ in $\text{kW}$.
> **Hint**
>
> $\dot Q_{bo} = \dot m_{bo}(h_{f,\text{drum}} - h_{fw}) / 3{,}600$.
>
> **Work**
>
> $\dot Q_{bo} = 2,641.5(1{,}087.43 - 548.92) / 3{,}600 = 395.1\text{ kW}$.
>
> **Answer:** $\dot Q_{bo} = 395.1$ kW

### P5. Two-stage blowdown flash tank and heat exchanger recovery

Continuous blowdown of $\dot m_{bo} = 2,800\text{ kg/h}$ leaves a $4.0\text{ MPa}$ drum ($h_{f,\text{drum}} = 1{,}087.43\text{ kJ/kg}$) and throttles into a $0.25\text{ MPa}$ flash tank ($h_{f,\text{fl}} = 535.35\text{ kJ/kg}$, $h_{g,\text{fl}} = 2{,}716.50\text{ kJ/kg}$, $h_{fg,\text{fl}} = 2{,}181.15\text{ kJ/kg}$). The remaining flash drain cools in a blowdown heat exchanger to $45\ ^\circ\text{C}$ ($h_{\text{out}} = 188.65\text{ kJ/kg}$) against cold make-up water entering at $25\ ^\circ\text{C}$ ($h_{mu,\text{in}} = 105.07\text{ kJ/kg}$) at $\dot m_{mu} = 7,200\text{ kg/h}$ ($c_p = 4.184\text{ kJ/(kg}\cdot\text{K)}$).

> [!question]- Part 1. Calculate the flash steam flow rate $\dot m_{\text{flash}}$ ($\text{kg/h}$) and total recovered heat $\dot Q_{\text{rec}}$ ($\text{kW}$).
> **Hint**
>
> Find $x_f = (h_{f,\text{drum}} - h_{f,\text{fl}}) / h_{fg,\text{fl}}$, then sum $\dot Q_{\text{flash}}$ and $\dot Q_{\text{hx}}$.
>
> **Work**
>
> $x_f = 0.2531$; $\dot m_{\text{flash}} = 708.7\text{ kg/h}$; $\dot Q_{\text{flash}} = 514.1\text{ kW}$, $\dot Q_{\text{hx}} = 201.4\text{ kW}$, so $\dot Q_{\text{rec}} = 715.5\text{ kW}$.
>
> **Answer:** $\dot m_{\text{flash}} = 708.7$ kg/h; $\dot Q_{\text{rec}} = 715.5$ kW

> [!question]- Part 2. Find the preheated make-up water exit temperature $T_{mu,\text{out}}$ ($^\circ\text{C}$).
> **Hint**
>
> $T_{mu,\text{out}} = 25 + (\dot Q_{\text{hx}} \times 3{,}600) / (\dot m_{mu} c_p)$.
>
> **Work**
>
> $T_{mu,\text{out}} = 25.0 + (201.4 \times 3{,}600) / (7,200 \times 4.184) = 49.07\ ^\circ\text{C}$.
>
> **Answer:** $T_{mu,\text{out}} = 49.07$ ^\circ C

### P6. Steam silica carryover and attemperator spray purity

A $10.0\text{ MPa}$ utility boiler operates with drum water $\text{TDS} = 70\text{ ppm}$ and $\text{SiO}_2 = 1.6\text{ ppm}$. Mechanical moisture carryover is $m_c = 0.04\%$ and the silica vaporous distribution ratio is $K_{\text{SiO}_2} = 0.8\%$. An interstage spray attemperator injects $f_{\text{spray}} = 4.0\%$ of total main steam flow using spray water containing $C_{\text{spray}} = 0.1\text{ ppm}$ TDS.

> [!question]- Part 1. Find the total steam silica concentration leaving the drum in $\text{ppb}$.
> **Hint**
>
> $C_{s,\text{SiO}_2} = (m_c + K_{\text{SiO}_2}) C_{B,\text{SiO}_2}$; multiply $\text{ppm}$ by $1{,}000$ to convert to $\text{ppb}$.
>
> **Work**
>
> $C_{s,\text{SiO}_2} = (0.0004 + 0.008) \times 1.6 \times 1{,}000 = 13.44\text{ ppb}$.
>
> **Answer:** $C_{s,\text{SiO}_2} = 13.44$ ppb

> [!question]- Part 2. Find the final superheated steam TDS entering the turbine in $\text{ppb}$.
> **Hint**
>
> Blend drum mechanical TDS ($m_c C_{B,\text{TDS}}$) with spray-water TDS at mass fraction $f_{\text{spray}}$.
>
> **Work**
>
> $C_{s,\text{drum}} = 0.0280\text{ ppm}$; $C_{s,\text{final}} = [(1 - 0.04)(0.0280) + 0.04(0.10)] \times 1{,}000 = 30.9\text{ ppb}$.
>
> **Answer:** $C_{s,\text{final}} = 30.88$ ppb


## Terms and hardware

> [!question]- T1. Inverse solubility
> The property of scale-forming salts ($\text{CaSO}_4$, $\text{MgSO}_4$, $\text{CaCO}_3$) whose solubility in water *decreases* as temperature rises, causing hard scale to precipitate on the hottest furnace tubes.

> [!question]- T2. Steam blanket (in a pressurized deaerator)
> A pressurized layer of pure steam held above the stored deaerated water surface so the partial pressure of $\text{O}_2$ stays near zero and released oxygen cannot redissolve.

> [!question]- T3. Feed-stop valve vs. feed-check valve order
> The **feed-stop valve** is mounted closest to the boiler; the **feed-check valve** sits upstream (pump side) to stop reverse flow while allowing isolation for check-valve repair.

> [!question]- T4. Salinometer cock
> A dedicated boiler-water sampling valve routed through a **sample cooler** to draw a cooled liquid sample for pH, TDS, and salinity testing without steam flashing.

> [!question]- T5. Neutralizing amines vs. filming amines
> **Neutralizing amines** (morpholine, cyclohexylamine) chemically neutralize $\text{H}_2\text{CO}_3$ to raise condensate pH; **filming amines** (octadecylamine) form a hydrophobic barrier film on pipe walls.

> [!question]- T6. Coordinated / congruent phosphate-pH control
> Internal high-pressure drum chemistry that holds the $\text{Na}:\text{PO}_4$ molar ratio between $2.6$ and $2.8$ so **zero free $\text{NaOH}$** exists, avoiding both caustic gouging and acid-phosphate attack.

> [!question]- T7. Foaming vs. priming
> **Foaming** is persistent surface froth caused by *chemical* factors (high TDS, alkalinity, suspended solids, oil). **Priming** is violent water-slug carryover caused by *mechanical/operational* upsets (sudden load swings, high water level).

> [!question]- T8. Primary cyclone separators and secondary chevron dryers
> Steam-drum internals: **cyclone separators** spin out bulk water droplets centrifugally; **chevron dryers** force steam through corrugated zig-zag plates to coalesce fine mist before the superheater.


## Theory check

> [!question]- Q1. Why does sodium-zeolite softening NOT reduce continuous blowdown rate?
> Sodium-zeolite ion exchange replaces $\text{Ca}^{2+}$ and $\text{Mg}^{2+}$ with $\text{Na}^{+}$ ions in solution; it removes hardness but leaves total dissolved solids (TDS) essentially unchanged.

> [!question]- Q2. What is the PSME Code baseline hardness and alkalinity target for ground or surface boiler water, and why is an unpressurized feed tank heated to about $85\ ^\circ\text{C}$?
> Hardness $0$ to $10\text{ ppm}$ and alkalinity $\text{pH } 10$ to $11$ (centered near $10.5$). Heating a feed tank to $\approx 85\ ^\circ\text{C}$ reduces dissolved gas content ($\text{O}_2$, $\text{CO}_2$) by lowering gas solubility.

> [!question]- Q3. What is the best time to operate the intermittent bottom blowdown valve, and where must it discharge?
> At the boiler's **lightest load** (when sludge has settled to the mud drum and waterwall circulation is not starved), discharging into a **vented blowdown tank**, never straight to a sewer or continuous HX.

> [!question]- Q4. Why can carbon steel survive inside a $300\ ^\circ\text{C}$ boiler drum at $\text{pH } 10.5$, and what two failure modes happen outside $\text{pH } 9.5$ to $11.5$?
> At $\text{pH } 9.5$ to $11.5$, steel forms an adherent protective **magnetite ($\text{Fe}_3\text{O}_4$)** film. Below $\text{pH } 7$ under deposits, acid attack causes brittle **hydrogen damage**; above $\text{pH } 12$ with free $\text{NaOH}$, magnetite dissolves, driving **caustic gouging** and **caustic embrittlement**.

> [!question]- Q5. Why is sodium sulfite prohibited in boilers operating above roughly $6.2\text{ MPa}$ ($900\text{ psig}$)?
> It adds dissolved solids ($\text{Na}_2\text{SO}_4$) and thermally decomposes above $\approx 278\ ^\circ\text{C}$ into corrosive $\text{SO}_2$ and $\text{H}_2\text{S}$ gases that attack turbine blades and condensate lines.

> [!question]- Q6. Why must spray attemperator water be taken from pure demineralized feedwater or condensate rather than softened or phosphate-dosed boiler water?
> Attemperator spray is injected directly into superheated steam, bypassing the steam drum completely; 100% of its dissolved solids evaporate into the steam and deposit on superheater tubes and turbine blades.
