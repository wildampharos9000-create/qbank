---
type: drill-set
generated: drill_to_md
drill: ref-cold-storage-ice-plants-and
area: Power and Industrial Plant Engineering (PIPE)
subject: Refrigeration Systems
semester: 3rd Year - 2nd Semester
topic: "Cold Storage, Ice Plants, and Refrigeration Load Estimation"
companion: "[[Cold Storage, Ice Plants, and Refrigeration Load Estimation - Reviewer]]"
tags:
  - drill
---
# Cold Storage, Ice Plants, and Refrigeration Load Estimation - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Cold Storage, Ice Plants, and Refrigeration Load Estimation - Reviewer]].

## Formulas from memory

> [!question]- CS1F1. Composite plane-wall transmission heat gain $\dot{Q}_{\text{tr}}$ and overall heat transfer coefficient $U$
> $$\dot{Q}_{\text{tr}} = U A (t_o - t_i), \quad U = \left(\frac{1}{h_o} + \sum_j \frac{x_j}{k_j} + \frac{1}{h_i}\right)^{-1}$$ with $\dot{Q}_{\text{tr}}$ in W, $U$ in $\text{W/(m}^2\cdot\text{K)}$, $A$ in $\text{m}^2$, $x_j$ in m, and $k_j$ in $\text{W/(m}\cdot\text{K)}$.

> [!question]- CS1F2. 24-hour cold-room infiltration load $Q_{\text{inf,24h}}$ by the air-change method
> $$Q_{\text{inf,24h}} = V_{\text{room}} \cdot N_{\text{ac}} \cdot \Delta h_{\text{vol}}$$ where $V_{\text{room}}$ is internal volume ($\text{m}^3$), $N_{\text{ac}}$ is air changes per 24 hours, and $\Delta h_{\text{vol}} = (h_o - h_i)/v_i$ ($\text{kJ/m}^3$).

> [!question]- CS1F3. ASHRAE correlation for average occupant heat gain $q_p$ inside a cold storage room at $t_i$ ($^\circ\text{C}$)
> $$q_p = 272 - 6\,t_i \quad (\text{W/person})$$ Active workers release more heat as room temperature drops (e.g., $260\text{ W}$ at $2\,^\circ\text{C}$ and $392\text{ W}$ at $-20\,^\circ\text{C}$).

> [!question]- CS1F4. Heat gain $\dot{Q}_{\text{motor}}$ from an evaporator fan motor located inside the refrigerated space vs. outside
> Motor and fan inside space: $$\dot{Q}_{\text{motor}} = \frac{P_{\text{shaft}}}{\eta_m}$$ Motor outside wall (only shaft/fan inside): $\dot{Q}_{\text{motor}} = P_{\text{shaft}}$.

> [!question]- CS1F5. Required refrigeration equipment capacity $\dot{Q}_{\text{equip}}$ (kW) from a 24-hour load $Q_{24\text{h}}$ with safety factor $f_{\text{SF}}$ and compressor runtime $N_{\text{op}}$
> $$\dot{Q}_{\text{equip}} = \frac{Q_{24\text{h}} (1 + f_{\text{SF}})}{N_{\text{op}} \times 3,600}$$ with $Q_{24\text{h}}$ in kJ/day, $f_{\text{SF}} \approx 0.10$, and $N_{\text{op}} = 16$ to $20\text{ h/day}$.

> [!question]- CS1F6. Three-stage food product freezing heat removal $Q_{\text{prod}}$ from $t_1 > t_f$ down to $t_2 < t_f$
> $$Q_{\text{prod}} = m\left[c_1(t_1 - t_f) + L + c_2(t_f - t_2)\right]$$ where $c_1$ is specific heat above freezing, $L$ is latent heat of fusion, and $c_2$ is specific heat below freezing. Omit $L$ and $c_2$ if $t_2 > t_f$.

> [!question]- CS1F7. Heat absorbed per kilogram of ice $q_{\text{ice}}$ in an ice bunker (ice at $t_{\text{ice}} < 0\,^\circ\text{C}$ draining as meltwater at $t_b > 0\,^\circ\text{C}$)
> $$q_{\text{ice}} = c_{\text{ice}}(0 - t_{\text{ice}}) + L_f + c_w(t_b - 0)$$ Setting $m_{\text{ice}} q_{\text{ice}} = Q_{\text{load}}$ gives the required mass of ice.

> [!question]- CS1F8. Specific heat removed to manufacture subcooled ice at $t_{\text{ice}} < 0\,^\circ\text{C}$ from makeup water at $t_w > 0\,^\circ\text{C}$
> $$q_{\text{ice}} = 4.187(t_w - 0) + 335 + 2.093(0 - t_{\text{ice}}) \quad (\text{kJ/kg})$$ Multiply by $(1 + f_{\text{loss}})$ for tank and harvesting losses ($15\%$ to $25\%$).

> [!question]- CS1F9. Sensible cooling load $\dot{Q}_b$ of a circulating brine loop in SI units using volumetric flow $\dot{V}_b$ and specific gravity $\text{SG}$
> $$\dot{Q}_b = \dot{m}_b c_b (t_{b,\text{in}} - t_{b,\text{out}}) = (\rho_b \dot{V}_b)\, c_b\, \Delta t_b$$ where $\rho_b = \text{SG} \times 1,000\text{ kg/m}^3 = \text{SG} \times 1.0\text{ kg/L}$.

> [!question]- CS1F10. Tons of refrigeration (TR) conversion and ammonia mass flow rate $\dot{m}_{\text{ref}}$ for a combined cold storage and ice plant
> $$\text{TR} = \frac{\dot{Q}\text{ (kW)}}{3.516}, \quad \dot{m}_{\text{ref}} = \frac{\dot{Q}_{\text{cs}} + \dot{Q}_{\text{ice}}}{h_1 - h_4}$$ with $1\text{ TR} = 3.516\text{ kW} = 12,000\text{ Btu/h}$ and $h_1 - h_4$ in kJ/kg.


## Problems with fresh numbers

### CS1P1

A freezer room measuring 11 m by 7 m by 3.5 m high is held at -25 $^\circ\text{C}$. Ambient air outside the walls is 30 $^\circ\text{C}$, the sunlit attic above the ceiling is 36 $^\circ\text{C}$, and the ground beneath the floor is 22 $^\circ\text{C}$. Every surface has 150 mm concrete ($k_1 = 1.4\text{ W/(m}\cdot\text{K)}$), 170 mm polyurethane foam ($k_2 = 0.026\text{ W/(m}\cdot\text{K)}$), and 15 mm interior cement plaster ($k_3 = 0.72\text{ W/(m}\cdot\text{K)}$), with $h_o = 22\text{ W/(m}^2\cdot\text{K)}$ and $h_i = 8\text{ W/(m}^2\cdot\text{K)}$.

> [!question]- Part 1. Find the overall heat transfer coefficient $U$ in $\text{W/(m}^2\cdot\text{K)}$.
> **Hint**
>
> $R_{\text{tot}} = 1/h_o + x_1/k_1 + x_2/k_2 + x_3/k_3 + 1/h_i$ and $U = 1/R_{\text{tot}}$.
>
> **Work**
>
> $R_{\text{tot}} = 1/22 + 0.150/1.4 + 0.170/0.026 + 0.015/0.72 + 1/8 = 6.8369\text{ m}^2\cdot\text{K/W}$, so $U = 1/6.8369 = 0.1463\text{ W/(m}^2\cdot\text{K)}$.
>
> **Answer:** $U = 0.1463$ W/(m^2*K)

> [!question]- Part 2. Find the total transmission heat gain $\dot{Q}_{\text{tr}}$ in kW across all six surfaces.
> **Hint**
>
> Sum $\dot{Q} = U A \Delta t$ for the four walls ($A = 2(L+W)H$), ceiling ($LW$), and floor ($LW$), then divide by 1,000.
>
> **Work**
>
> $A_{\text{walls}} = 126.0\text{ m}^2$, $A_{\text{ceil}} = A_{\text{floor}} = 77.0\text{ m}^2$; $\dot{Q}_{\text{tr}} = (1,013.6 + 687.0 + 529.3)/1000 = 2.230\text{ kW}$.
>
> **Answer:** $Q_tr = 2.230$ kW

### CS1P2

A walk-in apple cooler ($V = 100\text{ m}^3$, total surface area $A = 140\text{ m}^2$, $U = 0.24\text{ W/(m}^2\cdot\text{K)}$) is held at 4 $^\circ\text{C}$ against 30 $^\circ\text{C}$ ambient air. Daily infiltration is 10 air changes/day with $\Delta h_{\text{vol}} = 82\text{ kJ/m}^3$. Incoming apples are 3500 kg/day cooled from 26 $^\circ\text{C}$ to 4 $^\circ\text{C}$ ($c_p = 3.65\text{ kJ/(kg}\cdot\text{K)}$), and 12,000 kg of stored apples respire at $0.015\text{ W/kg}$. Internal loads are 400 W of LED lights on 8 h/day, 2 workers inside 4 h/day ($q_p = 272 - 6\,t_i\text{ W/person}$), and an inside evaporator fan motor with 1.10 kW shaft power ($\eta_m = 0.80$) running 24 h/day. Size the plant for 16 h/day operation with a 10% safety factor.

> [!question]- Part 1. Find the 24-hour design heat load $Q_{\text{design,24h}}$ (including the 10% safety factor) in kJ/day.
> **Hint**
>
> Convert transmission W to kJ/day by multiplying by 86.4, add infiltration, product chilling, respiration, lights, workers, and fan motor ($P_{\text{shaft}}/\eta_m$), then multiply by 1.10.
>
> **Work**
>
> $Q_{\text{sub,24h}} = 75,479 + 82,000 + 281,050 + 15,552 + 11,520 + 7,142 + 118,800 = 591,543\text{ kJ/day}$; $Q_{\text{design,24h}} = 1.10(591,543) = 650,698\text{ kJ/day}$.
>
> **Answer:** $Q_design,24h = 650,698$ kJ/day

> [!question]- Part 2. Find the required equipment capacity in kW and TR.
> **Hint**
>
> $\dot{Q}_{\text{equip}} = Q_{\text{design,24h}} / (N_{\text{op}} \times 3,600)$ and $\text{TR} = \dot{Q}_{\text{equip}} / 3.516$.
>
> **Work**
>
> $\dot{Q}_{\text{equip}} = 650,698/(16 \times 3600) = 11.30\text{ kW}$; $\text{TR} = 11.30/3.516 = 3.21\text{ TR}$.
>
> **Answer:** $Q_equip = 11.30$ kW; $Capacity = 3.213$ TR

### CS1P3

A blast freezer cools and freezes 550 kg of lean beef from 22 $^\circ\text{C}$ down to -22 $^\circ\text{C}$ in 10 hours. Use $t_f = -2.2\,^\circ\text{C}$, $c_1 = 3.23\text{ kJ/(kg}\cdot\text{K)}$, $c_2 = 1.68\text{ kJ/(kg}\cdot\text{K)}$, and $L = 233\text{ kJ/kg}$.

> [!question]- Part 1. Find the total heat removed $Q$ in kJ.
> **Hint**
>
> $Q = m[c_1(t_1 - t_f) + L + c_2(t_f - t_2)]$. Watch the minus signs on $t_f$ and $t_2$.
>
> **Work**
>
> $Q_1 = 42,991.3\text{ kJ}$, $Q_2 = 128,150.0\text{ kJ}$, $Q_3 = 18,295.2\text{ kJ}$, so $Q = 189,436.5\text{ kJ}$.
>
> **Answer:** $Q = 189,436.5$ kJ

> [!question]- Part 2. Find the average product cooling load $\dot{Q}$ in kW.
> **Hint**
>
> $\dot{Q} = Q / (\tau \times 3,600)$.
>
> **Work**
>
> $\dot{Q} = 189,436.5/(10 \times 3600) = 5.26\text{ kW}$.
>
> **Answer:** $Q_dot = 5.262$ kW

### CS1P4

A dairy plant chills 20000 L of milk ($\text{SG} = 1.05$, $c_p = 3.9\text{ kJ/(kg}\cdot\text{K)}$) from 28 $^\circ\text{C}$ to 3 $^\circ\text{C}$ in 6 hours, allowing 10% for miscellaneous losses.

> [!question]- Part 1. Find the total required refrigeration load $\dot{Q}_{\text{tot}}$ in kW.
> **Hint**
>
> First find mass $m = V \times \text{SG}$ (kg), compute sensible cooling rate $\dot{Q}_{\text{net}} = m c_p (t_1 - t_2)/(\tau \times 3,600)$, then multiply by $(1 + \text{loss fraction})$.
>
> **Work**
>
> $m = 20000(1.05) = 21,000\text{ kg}$; $\dot{Q}_{\text{net}} = 94.79\text{ kW}$; $\dot{Q}_{\text{tot}} = (1 + 10/100)(94.79) = 104.27\text{ kW}$.
>
> **Answer:** $Q_tot = 104.27$ kW

> [!question]- Part 2. Convert the required capacity to tons of refrigeration (TR).
> **Hint**
>
> $\text{TR} = \dot{Q}_{\text{tot}} / 3.516$.
>
> **Work**
>
> $\text{TR} = 104.27/3.516 = 29.66\text{ TR}$.
>
> **Answer:** $Capacity = 29.66$ TR

### CS1P5

Ice entering at -6 $^\circ\text{C}$ cools 170 kg of vegetables ($c_{\text{veg}} = 3.35\text{ kJ/(kg}\cdot\text{K)}$) from 29 $^\circ\text{C}$ to an average ice-bunker temperature of 8 $^\circ\text{C}$ (also the meltwater drain temperature). Wall heat gain equals 20% of the vegetable cooling load. Use $c_{\text{ice}} = 1.9387\text{ kJ/(kg}\cdot\text{K)}$, $L_f = 335\text{ kJ/kg}$, and $c_w = 4.2292\text{ kJ/(kg}\cdot\text{K)}$.

> [!question]- Part 1. Find the heat absorbed per kilogram of ice $q_{\text{ice}}$ in kJ/kg.
> **Hint**
>
> $q_{\text{ice}} = c_{\text{ice}}(0 - t_{\text{ice}}) + L_f + c_w(t_b - 0)$.
>
> **Work**
>
> $q_{\text{ice}} = 1.9387(0 - (-6)) + 335 + 4.2292(8) = 380.47\text{ kJ/kg}$.
>
> **Answer:** $q_ice = 380.47$ kJ/kg

> [!question]- Part 2. Find the required mass of ice $m_{\text{ice}}$ in kg.
> **Hint**
>
> $Q_{\text{load}} = (1 + \text{wall fraction}) m_{\text{veg}} c_{\text{veg}} (t_1 - t_b)$ and $m_{\text{ice}} = Q_{\text{load}} / q_{\text{ice}}$.
>
> **Work**
>
> $Q_{\text{load}} = 14,351.4\text{ kJ}$, so $m_{\text{ice}} = 14,351.4/380.47 = 37.72\text{ kg}$.
>
> **Answer:** $m_ice = 37.72$ kg

### CS1P6

An ammonia simple saturation cycle ($h_1 = 1,437.2\text{ kJ/kg}$, $h_2 = 1,735.0\text{ kJ/kg}$, $h_3 = h_4 = 366.1\text{ kJ/kg}$) drives a commercial ice plant that manufactures 5000 kg of ice at -10 $^\circ\text{C}$ from 24 $^\circ\text{C}$ water in 18 hours, with 20% miscellaneous losses. Use $c_w = 4.187\text{ kJ/(kg}\cdot\text{K)}$, $L_f = 335\text{ kJ/kg}$, and $c_{\text{ice}} = 2.094\text{ kJ/(kg}\cdot\text{K)}$.

> [!question]- Part 1. Find the required evaporator load $\dot{Q}_e$ in kW and TR.
> **Hint**
>
> $q_{\text{act}} = (1 + f_{\text{loss}})[4.187 t_w + 335 + 2.094(0 - t_{\text{ice}})]$, then $\dot{Q}_e = m_{\text{ice}} q_{\text{act}}/(\tau \times 3,600)$.
>
> **Work**
>
> $q_{\text{theo}} = 456.43\text{ kJ/kg}$, $q_{\text{act}} = 547.71\text{ kJ/kg}$; $\dot{Q}_e = 42.26\text{ kW} = 12.02\text{ TR}$.
>
> **Answer:** $Q_e = 42.26$ kW; $Capacity = 12.02$ TR

> [!question]- Part 2. Find the ammonia mass flow rate $\dot{m}$ (kg/s) and isentropic compressor power $W_c$ (kW).
> **Hint**
>
> $\dot{m} = \dot{Q}_e / (h_1 - h_4)$ and $W_c = \dot{m}(h_2 - h_1)$.
>
> **Work**
>
> $\dot{m} = 42.26/(1437.2 - 366.1) = 0.0395\text{ kg/s}$; $W_c = 0.0395(1735.0 - 1437.2) = 11.75\text{ kW}$.
>
> **Answer:** $m_dot = 0.03946$ kg/s; $W_c = 11.75$ kW

### CS1P7

A meat-packing plant uses cold salt brine ($c_b = 3.76\text{ kJ/(kg}\cdot\text{K)}$, $\text{SG}_b = 1.08$) with a 4.0 K temperature rise to chill 125 metric tons of beef ($c_{\text{beef}} = 3.14\text{ kJ/(kg}\cdot\text{K)}$) from 42 $^\circ\text{C}$ to 5 $^\circ\text{C}$ in 16 hours.

> [!question]- Part 1. Find the beef chilling load $\dot{Q}_{\text{beef}}$ in kW.
> **Hint**
>
> Convert metric tons to kg ($\times 1,000$), then $\dot{Q}_{\text{beef}} = m c_{\text{beef}} (t_1 - t_2)/(\tau \times 3,600)$.
>
> **Work**
>
> $\dot{Q}_{\text{beef}} = (125 \times 1000)(3.14)(42 - 5)/(16 \times 3600) = 252.13\text{ kW}$.
>
> **Answer:** $Q_beef = 252.13$ kW

> [!question]- Part 2. Find the required brine mass flow rate $\dot{m}_b$ (kg/s) and volumetric flow rate $\dot{V}_b$ (L/s).
> **Hint**
>
> $\dot{m}_b = \dot{Q}_{\text{beef}}/(c_b \Delta t_b)$ and $\dot{V}_b = \dot{m}_b / \rho_b$ where $\rho_b = \text{SG}_b \times 1.0\text{ kg/L}$.
>
> **Work**
>
> $\dot{m}_b = 252.13/(3.76 \times 4.0) = 16.76\text{ kg/s}$; $\dot{V}_b = 16.76/1.08 = 15.52\text{ L/s}$.
>
> **Answer:** $m_b = 16.76$ kg/s; $V_b = 15.52$ L/s

### CS1P8

In a freezing test, removing 41,220 kJ of total heat cools and freezes 120 kg of meat from 22 $^\circ\text{C}$ down to -22 $^\circ\text{C}$. Given $c_1 = 3.23\text{ kJ/(kg}\cdot\text{K)}$ above freezing, $c_2 = 1.68\text{ kJ/(kg}\cdot\text{K)}$ below freezing, and $L = 233\text{ kJ/kg}$.

> [!question]- Part 1. Solve for the freezing temperature $t_f$ in $^\circ\text{C}$ (include the minus sign).
> **Hint**
>
> Expand $Q/m = c_1(t_1 - t_f) + L + c_2(t_f - t_2)$ and isolate $t_f$: $t_f = (c_1 t_1 + L - c_2 t_2 - Q/m)/(c_1 - c_2)$.
>
> **Work**
>
> $t_f = [3.23(22) + 233 - 1.68(-22) - 41,220/120]/(3.23 - 1.68) = -1.60\,^\circ\text{C}$.
>
> **Answer:** $t_f = -1.600$ degC


## Terms

> [!question]- CS1T1. Transmission load ($Q_{\text{tr}}$) and sun-effect temperature allowance
> Steady conduction and convection heat gain across walls, ceiling, and floor ($\dot{Q}_{\text{tr}} = UA\Delta t$). Direct sunlight adds roughly $4$ to $6\,^\circ\text{C}$ to $t_o$ for dark walls and $8$ to $11\,^\circ\text{C}$ for flat dark roofs.

> [!question]- CS1T2. Closed-cell cold-storage insulation materials and typical thicknesses for coolers vs. freezers
> Rigid polyurethane foam (PUF, $k = 0.022$ to $0.026\text{ W/(m}\cdot\text{K)}$), XPS ($0.028$ to $0.034$), EPS ($0.035$ to $0.040$), and corkboard ($0.040$ to $0.045$). Coolers ($0$ to $4\,^\circ\text{C}$) use $75$ to $100\text{ mm}$ PUF; freezers ($-18$ to $-25\,^\circ\text{C}$) use $150$ to $200\text{ mm}$.

> [!question]- CS1T3. Vapor barrier (purpose and placement rule)
> An impermeable layer (metal facing, polyethylene sheet, or bituminous mastic) installed on the warm (exterior) side of cold-storage insulation so humid outdoor air cannot diffuse in, condense at the dew point, and freeze.

> [!question]- CS1T4. Frost heave (cause and prevention)
> Lifting and cracking of freezer floor slabs caused by subsoil groundwater freezing into expanding ice lenses beneath the floor. Prevented by under-floor warm glycol or electric heating pipes, ventilated air ducts, or a raised crawl space.

> [!question]- CS1T5. Infiltration (air-change) load and doorway mitigation devices
> Sensible and latent heat carried into a cold room by warm, humid air rushing through open doors and cracks. Reduced using PVC strip curtains, high-speed doors, air curtains, or a refrigerated anteroom (vestibule).

> [!question]- CS1T6. Heat of respiration
> Metabolic heat released by living fresh fruits and vegetables as they consume oxygen and oxidize stored sugars into $\text{CO}_2$ and water; it rises steeply with temperature. Meat, dairy, and frozen foods have zero respiration heat.

> [!question]- CS1T7. Freezer burn and chilled-produce humidity target
> Freezer burn is surface dehydration and discoloration of frozen food when surface ice sublimes into dry room air. Chilled produce and unpackaged meat are held at $85\%$ to $95\%$ RH to prevent moisture loss and shrinkage.

> [!question]- CS1T8. Three industrial commercial ice-making systems
> Can (block) ice plant (galvanized cans in $-10$ to $-12\,^\circ\text{C}$ brine, $24$ to $48\text{ h}$ freeze, warm-water dip tank), flake ice machine (water sprayed on a refrigerated rotating drum and scraped at $1.5$ to $3\text{ mm}$), and tube/plate ice maker (water frozen on vertical evaporator tubes/plates and harvested by hot-gas defrost).

> [!question]- CS1T9. Indirect refrigeration system (brine loop)
> A system where the primary refrigerant stays in the machine room to chill a liquid secondary refrigerant (brine) pumped to cold rooms or tanks. It isolates toxic $\text{NH}_3$ from occupied areas at the cost of a $5$ to $8\,^\circ\text{C}$ approach (lower COP) and pump heat load.

> [!question]- CS1T10. Eutectic point and eutectic limits of $\text{NaCl}$ and $\text{CaCl}_2$ brines
> The unique salt concentration giving the lowest freezing temperature. $\text{NaCl}$ reaches its eutectic at $23.3\%$ mass ($-21.1\,^\circ\text{C}$); $\text{CaCl}_2$ reaches its eutectic at $29.9\%$ mass ($-55.0\,^\circ\text{C}$).


## Theory check

> [!question]- CS1C1. Why do designers divide a cold room's 24-hour design load by $16$ to $20\text{ h/day}$ instead of $24\text{ h/day}$ when sizing the compressor?
> Compressors need off-cycle time for coil defrosting, maintenance, and peak pull-down margin. Dividing by 24 hours undersizes the refrigeration plant.

> [!question]- CS1C2. What happens over time if a contractor installs the vapor barrier on the cold interior side of a freezer wall instead of the warm exterior side?
> Humid outside air diffuses into the insulation, condenses at the dew point, and freezes inside the wall because the interior barrier traps it. Waterlogged and iced foam loses thermal resistance and can buckle the panels.

> [!question]- CS1C3. Why does a commercial ice plant require $1.5$ to $2.0\text{ TR}$ per ton of ice per day instead of $1.0\text{ TR}$?
> One TR only covers latent freezing of 1 short ton of $0\,^\circ\text{C}$ water to $0\,^\circ\text{C}$ ice in 24 hours. Real plants must also cool warm makeup water ($22$ to $30\,^\circ\text{C}$), subcool ice to $-8$ to $-12\,^\circ\text{C}$, and absorb $15\%$ to $25\%$ tank and harvesting losses.

> [!question]- CS1C4. How does a metric ton compare to a short ton in ice-plant board problems?
> A metric ton (tonne) is $1,000\text{ kg}$, while a short ton is $2,000\text{ lb} = 907.18\text{ kg}$. For the same nominal tonnage, a metric-ton ice plant requires about $10.2\%$ higher refrigeration capacity.

> [!question]- CS1C5. What is the purpose of bubbling low-pressure oil-free air into galvanized ice cans during block-ice freezing?
> Air agitation sweeps dissolved air bubbles and concentrated mineral impurities away from the inward-advancing freezing front, preventing an opaque, brittle white core and producing clear, dense crystal ice.

> [!question]- CS1C6. Why does mixing a $\text{CaCl}_2$ brine above $29.9\%$ concentration backfire in a brine cooler?
> Past the $29.9\%$ eutectic point, the crystallization temperature rises steeply and solid salt precipitates out first, risking plugged evaporator tubes while also lowering specific heat $c_b$ and raising viscosity and pump power.

> [!question]- CS1C7. Why is $\text{CaCl}_2$ brine never used in direct-contact food chilling, and what secondary refrigerants are used instead?
> $\text{CaCl}_2$ is bitter and inedible, so it is restricted to indirect tanks and coils. Direct-contact or food-zone loops use food-grade $\text{NaCl}$ brine (down to about $-18\,^\circ\text{C}$) or propylene glycol.

> [!question]- CS1C8. Why must evaporator fan shaft power be divided by motor efficiency ($P_{\text{shaft}}/\eta_m$) when calculating internal room heat load?
> When the electric motor sits inside the refrigerated airstream, both the shaft work (dissipated as air friction) and the motor's electrical heat losses enter the cold space, so total electrical input becomes cooling load.
