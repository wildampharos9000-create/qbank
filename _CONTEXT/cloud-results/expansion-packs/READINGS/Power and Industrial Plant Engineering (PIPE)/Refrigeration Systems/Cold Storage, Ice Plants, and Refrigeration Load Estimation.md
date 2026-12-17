---
type: reading-pack
area: Power and Industrial Plant Engineering
subject: Refrigeration Systems
topic: "Cold storage & ice plants"
subtopic: "Ice making, brines and secondary refrigerants, cold storage and refrigeration load estimation"
concepts:
  - refrigeration load estimation
  - cold storage transmission load
  - vapor barrier and frost heave
  - infiltration and air change load
  - product chilling and freezing load
  - heat of respiration
  - internal heat loads and runtime factor
  - commercial ice plants
  - metric ton vs short ton of ice
  - ice skating rink thermal balance
  - brines and secondary refrigerants
  - eutectic point and freezing-point depression
sources:
  - "Sta. Maria, H. B. — Refrigeration and Air Conditioning (Ch. 2 Ex. 2-6, Ch. 11 pp. 181–183)"
  - "Capote, R. S. & Mandawe, J. A. — Prime's Industrial Plant Engineering Reviewer (Ch. 1 Prob. 59; Ch. 5 pp. V-1 to V-2, Probs. 10, 11, 18, 27, 74)"
  - "ALCO PIPE Reviewer — Heat Transfer Nos. 2, 8; Refrigeration Nos. 23, 43–44"
  - "ASHRAE Handbook — Refrigeration & Stoecker, W. F. and Jones, J. W. — Refrigeration and Air Conditioning (standard load estimation, insulation, and brine property reference)"
status: unread
board-subject: PIPE
tags:
  - reading-pack
  - refrigeration-systems
  - pipe
  - cold-storage
  - ice-plants
  - load-estimation
  - brines
semester: 3rd Year - 2nd Semester
needs:
  - "[[Vapor Compression Refrigeration]]"
  - "[[Conduction, Convection, Radiation and Heat Exchangers]]"
---

# Cold Storage, Ice Plants, and Refrigeration Load Estimation

> [!abstract] Overview
> A vapor-compression machine only moves thermal energy from a cold space to a warm sink; before you can size a compressor, evaporator, or condenser, you have to account for every path by which heat enters the space or leaves the product. This reading pack develops the complete cooling-load budget for cold storage warehouses (transmission through insulated walls, air infiltration, three-stage product cooling and freezing, respiration, and internal loads), applies those balances to commercial ice plants and skating rinks, and explains how brines and secondary refrigerants transfer cooling safely between the primary evaporator and the load.

**Sources.** Primary board problems and data are drawn from Sta. Maria (*Refrigeration and Air Conditioning*, Ch. 2 and Ch. 11), Capote & Mandawe (*Prime's Industrial Plant Engineering Reviewer*, Ch. 1 and Ch. 5), and the ALCO *PIPE Reviewer* (Heat Transfer and Refrigeration sections). The full six-component cold storage load framework, vapor-barrier design, and brine eutectic phase behavior follow standard ASHRAE Refrigeration and Stoecker & Jones engineering practice.

**How to read this pack.** Read Sections 1 through 3 together to see how a cold room's total 24-hour heat gain turns into an equipment capacity in tons of refrigeration. Section 4 expands the product-freezing equation into food preservation, respiration, and ice-bunker cooling. Section 5 connects load estimation directly to commercial ice plants, skating rinks, and combined facilities, and Section 6 closes with indirect brine loops and eutectic limits. Work the seven folded self-checks in Section 7 before moving to the under-3-minute Board-Exam Solving Guide.

**Assumed background.** This pack builds directly on [[Vapor Compression Refrigeration]] (especially the definition of $1\text{ TR} = 3.516\text{ kW} = 12,000\text{ Btu/h}$, standard cycle enthalpies $h_1$ through $h_4$, and the introductory three-stage freezing balance in Section 7) and on [[Conduction, Convection, Radiation and Heat Exchangers]] (composite plane-wall thermal resistance $U$ and overall heat transfer $Q = U A \Delta t$).

---

## 1. Why refrigeration load estimation comes first

Every refrigeration plant sits between two questions: how much heat must be removed per unit time, and how efficiently can the machinery pump that heat to the ambient surroundings? [[Vapor Compression Refrigeration]] answers the second question. This pack answers the first.

Think of a cold storage room as a thermodynamic control volume held at a steady low temperature $t_i$, surrounded by warm tropical air at $t_o$. Heat leaks continuously into the room across the walls, roof, and floor. Whenever a forklift drives through the doorway, cold dense air spills out along the floor and warm humid air rushes in near the top. Fresh meat, fish, or produce brought in from outside gives up sensible heat, latent heat if it freezes, and metabolic heat if it is still biologically alive. Lights, workers, and the evaporator's own circulation fans all release energy inside the insulated shell.

To keep the room temperature steady, the refrigeration evaporator must remove the sum of every one of these gains:

1. **Transmission load ($Q_{\text{tr}}$):** steady conduction and convection heat gain through walls, ceiling, and floor.
2. **Infiltration or air-change load ($Q_{\text{inf}}$):** sensible and latent heat brought in by warm outside air entering through door openings and cracks.
3. **Product load ($Q_{\text{prod}}$):** sensible chilling above freezing, latent heat of freezing, sensible subcooling below freezing, container cooling, and (for fresh fruits and vegetables) heat of respiration.
4. **Internal or miscellaneous loads ($Q_{\text{int}}$):** heat dissipated by occupants, lighting fixtures, electric motors and evaporator fans, forklifts, and periodic coil defrosting.

Engineers normally total these loads over a **24-hour design day** ($Q_{24\text{h}}$ in $\text{kJ/day}$), add a **safety factor** (typically $10\%$ to cover unmeasured losses and aging insulation), and divide by the compressor's planned daily **operating time** $N_{\text{op}}$ rather than by 24 hours. A refrigeration compressor is not sized to run 24 hours a day at full design load; it needs off-cycle time for defrosting and margin for peak pulls.

$$
\dot{Q}_{\text{equip}} = \frac{Q_{24\text{h}} \times (1 + f_{\text{SF}})}{N_{\text{op}} \times 3600}
$$

Here $Q_{24\text{h}}$ is in $\text{kJ/day}$, $f_{\text{SF}}$ is the safety factor (usually $0.10$), $N_{\text{op}}$ is the daily running time in hours ($16$ to $18\text{ h/day}$ for coolers above freezing; $18$ to $20\text{ h/day}$ for freezers with forced defrost), and $\dot{Q}_{\text{equip}}$ comes out in $\text{kW}$. Dividing $\dot{Q}_{\text{equip}}$ by $3.516\text{ kW/TR}$ gives the required plant capacity in tons of refrigeration.

![[csip-01-cold-storage-load-paths.webp|480]]
*Figure 1. Control-volume energy balance of a cold storage room showing the six heat-load paths and the 24-hour to equipment-capacity sizing relation.*

> [!tip] Quick fact
> In Philippine ME board problems, $1\text{ TR} = 3.516\text{ kW} = 211\text{ kJ/min} = 12,000\text{ Btu/h} = 200\text{ Btu/min}$. Some textbook chapters (such as Sta. Maria Ch. 11) round this to $3.52\text{ kW/TR}$, which shifts answers by about $0.1\%$. Use $3.516\text{ kW/TR}$ as your default unless a problem states otherwise.

---

## 2. Transmission load and moisture control

The steady heat gain through any flat wall, ceiling, or floor of a cold storage room follows the composite plane-wall law established in [[Conduction, Convection, Radiation and Heat Exchangers]]:

$$
\dot{Q}_{\text{tr}} = U A (t_o - t_i)
$$

where $A$ is the exterior surface area in $\text{m}^2$, $t_o$ is the outside (or adjacent-space) temperature in $^\circ\text{C}$, $t_i$ is the cold-room air temperature in $^\circ\text{C}$, and the overall heat transfer coefficient $U$ in $\text{W/(m}^2\cdot\text{K)}$ comes from summing the convective and conductive thermal resistances in series:

$$
U = \frac{1}{\dfrac{1}{h_o} + \displaystyle\sum_{j} \frac{x_j}{k_j} + \dfrac{1}{h_i}}
$$

In a well-insulated cold room, the insulation layer accounts for $90\%$ to $96\%$ of the total thermal resistance. Structural concrete, brick, and plaster provide mechanical strength and fire protection while contributing very little thermal resistance.

### Practical insulation materials and sun-effect allowance

Cold storage panels and built-up walls rely on closed-cell foams because trapped gas pockets give very low thermal conductivity $k$ and resist liquid water uptake:

| Insulation Material | Typical $k$ ($\text{W/(m}\cdot\text{K)}$) | Typical Use in Cold Storage |
| :--- | :---: | :--- |
| Rigid polyurethane foam (PUF) | $0.022\text{–}0.026$ | Prefabricated insulated sandwich panels (modern standard) |
| Extruded polystyrene (XPS) | $0.028\text{–}0.034$ | Sub-floor load-bearing insulation and wall boards |
| Expanded polystyrene (EPS) | $0.035\text{–}0.040$ | Economical cooler panels and pipe covers |
| Corkboard | $0.040\text{–}0.045$ | Legacy cold storage walls and older board-exam problems |

As a design rule of thumb, medium-temperature coolers ($0\,^\circ\text{C}$ to $4\,^\circ\text{C}$) use $75$ to $100\text{ mm}$ of polyurethane insulation, while low-temperature freezers ($-18\,^\circ\text{C}$ to $-25\,^\circ\text{C}$) use $150$ to $200\text{ mm}$.

When a roof or exterior wall faces direct sunlight, its outer surface rises well above the shade dry-bulb air temperature. ASHRAE load tables account for this by adding a **sun-effect temperature allowance** to $t_o$: roughly $4$ to $6\,^\circ\text{C}$ for dark sunlit walls and $8$ to $11\,^\circ\text{C}$ for flat dark roofs in tropical climates.

### Vapor barriers and sub-floor frost heave

Temperature is not the only thing trying to cross a cold storage wall. Warm outdoor air in the Philippines holds a much higher water-vapor partial pressure than cold, dry air inside a $-20\,^\circ\text{C}$ freezer. Water vapor diffuses through porous masonry and insulation down that partial-pressure gradient, from the warm exterior toward the cold interior.

If moist outside air enters the insulation, its temperature drops along the wall profile until it crosses the ambient **dew point**, where vapor condenses into liquid water. Deeper inside a freezer wall, the temperature crosses $0\,^\circ\text{C}$, and that trapped water freezes into ice. Liquid water has a thermal conductivity about $25$ times higher than polyurethane foam, and ice is about $90$ times higher. A waterlogged wall loses its insulating value and can physically buckle as ice expands.

> [!info] Vapor Barrier Rule
> A **vapor barrier** (metal facing, polyethylene sheet, or bituminous mastic) must always be installed on the **warm side** of the insulation. For a cold storage room, the warm side is the **exterior** face of the insulation. Installing a vapor barrier on the cold interior side traps migrating moisture inside the insulation instead of keeping it out.

![[csip-02-composite-wall-vapor-barrier.webp|480]]
*Figure 2. Temperature profile across a freezer composite wall (Example 2.1). Nearly the entire temperature drop occurs across the polyurethane foam, so the vapor barrier must sit on the warm outer face of the foam before the temperature falls below the ambient dew point.*

A related moisture hazard occurs beneath freezer floors built directly on soil. Even with $150\text{ mm}$ of floor insulation, slow heat loss over months can push the $0\,^\circ\text{C}$ isotherm into the damp subsoil beneath the concrete slab. Groundwater freezes into expanding ice lenses that lift and crack the concrete floor, a failure called **frost heave**. Engineers prevent frost heave under freezers by installing under-floor heating pipes (warm glycol or electric resistance cables), ventilated under-floor air ducts, or a raised ventilated crawl space beneath the insulated slab.

> [!example] Example 2.1 — Composite Wall $U$-Value and Freezer Transmission Load
> *Original worked example applying the composite-wall framework of [[Conduction, Convection, Radiation and Heat Exchangers]] to a cold storage freezer.*
>
> A freezer room measuring $8\text{ m} \times 6\text{ m} \times 3.5\text{ m}$ high is maintained at $t_i = -20\,^\circ\text{C}$. The surrounding ambient air is $32\,^\circ\text{C}$, the attic above the ceiling is $38\,^\circ\text{C}$ (including sun effect), and the ground beneath the floor is $24\,^\circ\text{C}$. Every surface has the same composite construction: $150\text{ mm}$ concrete ($k_1 = 1.4\text{ W/(m}\cdot\text{K)}$), $150\text{ mm}$ polyurethane foam ($k_2 = 0.024\text{ W/(m}\cdot\text{K)}$), and $15\text{ mm}$ interior cement plaster ($k_3 = 0.72\text{ W/(m}\cdot\text{K)}$). Take $h_o = 22\text{ W/(m}^2\cdot\text{K)}$ and $h_i = 8\text{ W/(m}^2\cdot\text{K)}$. Find the overall heat transfer coefficient $U$ and the total transmission heat gain in $\text{kW}$.
>
> **Solution.**
>
> 1. Compute total thermal resistance $R_{\text{tot}}$ per square meter:
> $$R_{\text{tot}} = \frac{1}{h_o} + \frac{x_1}{k_1} + \frac{x_2}{k_2} + \frac{x_3}{k_3} + \frac{1}{h_i}$$
> $$R_{\text{tot}} = \frac{1}{22} + \frac{0.150}{1.4} + \frac{0.150}{0.024} + \frac{0.015}{0.72} + \frac{1}{8} = 0.04545 + 0.10714 + 6.25000 + 0.02083 + 0.12500 = 6.5484\text{ m}^2\cdot\text{K/W}$$
> Notice that the polyurethane layer alone ($6.250\text{ m}^2\cdot\text{K/W}$) provides $95.4\%$ of the total thermal resistance.
>
> 2. Overall heat transfer coefficient:
> $$U = \frac{1}{6.5484\text{ m}^2\cdot\text{K/W}} = 0.1527\text{ W/(m}^2\cdot\text{K)}$$
>
> 3. Surface areas and transmission loads:
> - Four walls: $A_{\text{walls}} = 2(8 + 6)(3.5) = 98\text{ m}^2$, $\Delta t_{\text{walls}} = 32 - (-20) = 52\text{ K}$:
> $$\dot{Q}_{\text{walls}} = (0.1527\text{ W/(m}^2\cdot\text{K)})(98\text{ m}^2)(52\text{ K}) = 778.2\text{ W}$$
> - Ceiling: $A_{\text{ceil}} = 8 \times 6 = 48\text{ m}^2$, $\Delta t_{\text{ceil}} = 38 - (-20) = 58\text{ K}$:
> $$\dot{Q}_{\text{ceil}} = (0.1527\text{ W/(m}^2\cdot\text{K)})(48\text{ m}^2)(58\text{ K}) = 425.1\text{ W}$$
> - Floor: $A_{\text{floor}} = 8 \times 6 = 48\text{ m}^2$, $\Delta t_{\text{floor}} = 24 - (-20) = 44\text{ K}$:
> $$\dot{Q}_{\text{floor}} = (0.1527\text{ W/(m}^2\cdot\text{K)})(48\text{ m}^2)(44\text{ K}) = 322.5\text{ W}$$
>
> 4. Total transmission load:
> $$\dot{Q}_{\text{tr}} = 778.2 + 425.1 + 322.5 = 1,525.9\text{ W} = 1.526\text{ kW}$$
>
> > [!success] Answer
> > $U = 0.1527\text{ W/(m}^2\cdot\text{K)}$ and $\dot{Q}_{\text{tr}} = 1.526\text{ kW}$.

---

## 3. Infiltration and internal heat loads

Even a perfectly insulated box gains substantial heat the moment a worker opens the door. Cold air inside a $-20\,^\circ\text{C}$ room is roughly $20\%$ denser than $32\,^\circ\text{C}$ outdoor air, so gravity drives a strong convective exchange across any open doorway: cold air pours out along the bottom half while warm, humid outside air enters along the top half.

### Air-change method for infiltration

Infiltrating outside air imposes both a **sensible** load (cooling the dry air and water vapor from $t_o$ to $t_i$) and a **latent** load (condensing the moisture and, in a freezer, freezing it as frost on the evaporator coil). Because both sensible and latent changes are captured by the enthalpy difference between outside and inside air, the daily infiltration load is:

$$
Q_{\text{inf,24h}} = V_{\text{room}} \cdot N_{\text{ac}} \cdot \Delta h_{\text{vol}}
$$

where $V_{\text{room}}$ is the internal room volume in $\text{m}^3$, $N_{\text{ac}}$ is the number of air changes per 24 hours, and $\Delta h_{\text{vol}} = (h_o - h_i)/v_i$ is the enthalpy difference per cubic meter of cold-room air ($\text{kJ/m}^3$, typically $60\text{–}90\text{ kJ/m}^3$ for tropical ambient air entering a cooler, and $95\text{–}130\text{ kJ/m}^3$ entering a freezer). Alternatively, if the infiltration mass flow rate $\dot{m}_a$ is known directly, $\dot{Q}_{\text{inf}} = \dot{m}_a (h_o - h_i)$.

Smaller rooms experience more air changes per day because one door opening replaces a larger fraction of the room volume:

| Room Volume ($\text{m}^3$) | Cooler ($> 0\,^\circ\text{C}$) Air Changes / 24 h | Freezer ($< 0\,^\circ\text{C}$) Air Changes / 24 h |
| :---: | :---: | :---: |
| $20$ | $22\text{–}28$ | $16\text{–}22$ |
| $100$ | $10\text{–}13$ | $8\text{–}10$ |
| $500$ | $4.5\text{–}6.0$ | $3.5\text{–}4.5$ |
| $2,000$ | $2.2\text{–}3.0$ | $1.8\text{–}2.4$ |

To cut infiltration and frost buildup in busy warehouses, designers add PVC strip curtains, high-speed automatic doors, air curtains, or an intermediate refrigerated **anteroom (vestibule)** that forms a thermal airlock.

### Internal and miscellaneous heat loads

Every watt of electrical or metabolic power released inside the insulated envelope ends up as heat that the evaporator must remove:

Workers inside cold rooms dress warmly and stay active, so their metabolic heat release rises as room temperature drops. The ASHRAE correlation for average heat emission per worker at room temperature $t_i$ ($^\circ\text{C}$) is:

$$
q_p = 272 - 6\,t_i \quad (\text{W/person})
$$

At $t_i = 2\,^\circ\text{C}$, each worker adds $260\text{ W}$; at $t_i = -20\,^\circ\text{C}$, each worker adds $392\text{ W}$.

All lighting electrical power converts into heat inside the room, giving $Q_{\text{light,24h}} = P_{\text{light}} \times t_{\text{on}} \times 3,600$ (in $\text{kJ/day}$ with $P_{\text{light}}$ in $\text{kW}$ and $t_{\text{on}}$ in hours). Modern cold stores use LED fixtures to keep this contribution small.

When both an electric motor and its driven evaporator fan sit inside the refrigerated space, the entire electrical input enters the room as heat (shaft work dissipates through air friction, and electrical losses warm the motor casing):

$$
\dot{Q}_{\text{motor}} = \frac{P_{\text{shaft}}}{\eta_m}
$$

If the motor is mounted outside the insulated wall and only the drive shaft penetrates the room, only $P_{\text{shaft}}$ enters the space. In freezers, periodic electric or hot-gas defrosting also releases a fraction of its heat into the room air and adds to the 24-hour budget.

> [!tip] Quick fact
> Evaporator fan motors run nearly continuously and often represent the largest internal load in a cold storage room. Because the motor sits inside the refrigerated airstream, divide rated shaft power by motor efficiency ($\dot{Q}_{\text{fan}} = P_{\text{shaft}}/\eta_m$) to get the true heat gain.

### Sizing equipment from the 24-hour load

Once you compute the 24-hour totals for transmission, infiltration, product (covered in detail in Section 4), and internal loads, sum them, apply the $10\%$ safety factor, and divide by the planned compressor operating hours ($N_{\text{op}}$) to size the equipment.

> [!example] Example 3.1 — Complete 24-Hour Cold Storage Load and Equipment Sizing
> *Original worked example demonstrating the complete ASHRAE six-component cold storage load sheet.*
>
> A walk-in apple cooler measures $6\text{ m} \times 5\text{ m} \times 3\text{ m}$ high ($V = 90\text{ m}^3$, total surface area $A = 126\text{ m}^2$) and is held at $2\,^\circ\text{C}$ against $32\,^\circ\text{C}$ ambient air. Estimate the required refrigeration capacity in $\text{kW}$ and $\text{TR}$ for $18\text{ h/day}$ compressor operation with a $10\%$ safety factor, given:
> - Envelope overall coefficient $U = 0.24\text{ W/(m}^2\cdot\text{K)}$ across all six surfaces.
> - Infiltration: $N_{\text{ac}} = 12\text{ air changes/day}$ with $\Delta h_{\text{vol}} = 82\text{ kJ/m}^3$.
> - Daily incoming product: $3,000\text{ kg}$ of fresh apples entering at $22\,^\circ\text{C}$, chilled to $2\,^\circ\text{C}$ ($c_p = 3.65\text{ kJ/(kg}\cdot\text{K)}$).
> - Stored inventory respiration: $12,000\text{ kg}$ of stored apples with respiration rate $0.015\text{ W/kg}$.
> - Internal loads: $400\text{ W}$ of LED lights on $8\text{ h/day}$; $2$ workers inside $4\text{ h/day}$; one evaporator fan with $0.75\text{ kW}$ shaft power and $\eta_m = 0.80$ running $24\text{ h/day}$ inside the room.
>
> **Solution.**
>
> 1. **Transmission load ($24\text{ h}$):**
> $$\dot{Q}_{\text{tr}} = U A \Delta t = (0.24\text{ W/(m}^2\cdot\text{K)})(126\text{ m}^2)(32 - 2)\text{ K} = 907.2\text{ W} = 0.9072\text{ kW}$$
> $$Q_{\text{tr,24h}} = (0.9072\text{ kJ/s})(86,400\text{ s/day}) = 78,382\text{ kJ/day}$$
>
> 2. **Infiltration load ($24\text{ h}$):**
> $$Q_{\text{inf,24h}} = V N_{\text{ac}} \Delta h_{\text{vol}} = (90\text{ m}^3)(12\text{ /day})(82\text{ kJ/m}^3) = 88,560\text{ kJ/day}$$
>
> 3. **Product sensible chilling and respiration ($24\text{ h}$):**
> $$Q_{\text{prod,24h}} = m c_p (t_1 - t_2) = (3,000\text{ kg})(3.65\text{ kJ/(kg}\cdot\text{K)})(22 - 2)\text{ K} = 219,000\text{ kJ/day}$$
> $$Q_{\text{resp,24h}} = (12,000\text{ kg})(0.015\text{ W/kg})(86.4\text{ kJ/(W}\cdot\text{day)}) = 15,552\text{ kJ/day}$$
>
> 4. **Internal loads ($24\text{ h}$):**
> - Lighting: $Q_{\text{light}} = (0.400\text{ kW})(8\text{ h})(3,600\text{ s/h}) = 11,520\text{ kJ/day}$
> - People: $q_p = 272 - 6(2) = 260\text{ W/person} = 0.260\text{ kW/person}$, so
> $$Q_{\text{people}} = (2)(0.260\text{ kW})(4\text{ h})(3,600\text{ s/h}) = 7,488\text{ kJ/day}$$
> - Evaporator fan motor (inside space): $\dot{Q}_{\text{fan}} = 0.75 / 0.80 = 0.9375\text{ kW}$, so
> $$Q_{\text{fan}} = (0.9375\text{ kW})(24\text{ h})(3,600\text{ s/h}) = 81,000\text{ kJ/day}$$
> - Subtotal internal: $Q_{\text{int,24h}} = 11,520 + 7,488 + 81,000 = 100,008\text{ kJ/day}$.
>
> 5. **24-hour subtotal, safety factor, and 18-hour equipment capacity:**
> $$Q_{\text{sub,24h}} = 78,382 + 88,560 + 219,000 + 15,552 + 100,008 = 501,502\text{ kJ/day}$$
> $$Q_{\text{design,24h}} = 1.10 \times 501,502 = 551,652\text{ kJ/day}$$
> $$\dot{Q}_{\text{equip}} = \frac{551,652\text{ kJ/day}}{(18\text{ h/day})(3,600\text{ s/h})} = 8.51\text{ kW}$$
> $$\text{TR} = \frac{8.51\text{ kW}}{3.516\text{ kW/TR}} = 2.42\text{ TR}$$
>
> > [!success] Answer
> > Required equipment capacity is $8.51\text{ kW}$ ($2.42\text{ TR}$).

In this room budget, incoming product chilling ($43.7\%$) is the largest single load, followed by internal loads ($19.9\%$, mostly the fan motor), infiltration ($17.7\%$), transmission ($15.6\%$), and respiration ($3.1\%$).

---

## 4. Product load and food preservation

[[Vapor Compression Refrigeration]] Section 7 introduced the three-stage product freezing equation. Here we unpack why food behaves the way it does as it freezes, how water content sets its thermal properties, and how board problems test variations of this balance.

### Three-stage freezing behavior of food

Fresh meat, fish, fruits, and vegetables are mostly water ($65\%$ to $92\%$ by mass) containing dissolved salts, sugars, and proteins. Dissolved solutes depress the freezing point of water, so foods begin to freeze between $-0.5\,^\circ\text{C}$ and $-3\,^\circ\text{C}$ rather than at $0\,^\circ\text{C}$.

When a product of mass $m$ enters at $t_1 > t_f$ and is frozen and cooled to storage temperature $t_2 < t_f$, heat leaves in three distinct stages:

$$
Q_{\text{prod}} = Q_1 + Q_2 + Q_3 = m\left[c_1(t_1 - t_f) + L + c_2(t_f - t_2)\right]
$$

where $c_1$ is the specific heat above freezing ($\text{kJ/(kg}\cdot\text{K)}$), $L$ is the latent heat of fusion ($\text{kJ/kg}$), and $c_2$ is the specific heat below freezing ($\text{kJ/(kg}\cdot\text{K)}$). Notice two physical facts that let you sanity-check any food-property table immediately:

1. **Above freezing, $c_1$ is roughly twice $c_2$.** Liquid water has $c_w = 4.187\text{ kJ/(kg}\cdot\text{K)}$, whereas ice has $c_{\text{ice}} \approx 2.093\text{ kJ/(kg}\cdot\text{K)}$. Because food is mostly water, freezing its water cuts its specific heat nearly in half.
2. **Latent heat $L$ scales directly with water content.** Siebel's empirical approximation estimates $L \approx 335\,w$ (where $w$ is the water mass fraction), so $70\%$-water lean beef has $L \approx 233\text{ kJ/kg}$. That single freezing plateau typically accounts for $65\%$ to $75\%$ of the total energy removed.

![[csip-03-product-freezing-curve.webp|480]]
*Figure 3. Three-stage temperature versus heat-removed curve for lean beef (Example 4.1). The latent freezing plateau at $-2.2\,^\circ\text{C}$ absorbs $70.3\%$ of the total energy.*

### Reference thermal properties and storage conditions

| Commodity | Freezing Point $t_f$ ($^\circ\text{C}$) | $c_1$ above $t_f$ ($\text{kJ/(kg}\cdot\text{K)}$) | $c_2$ below $t_f$ ($\text{kJ/(kg}\cdot\text{K)}$) | Latent Heat $L$ ($\text{kJ/kg}$) | Typical Storage |
| :--- | :---: | :---: | :---: | :---: | :--- |
| Pure water / ice | $0.0$ | $4.187$ | $2.093$ | $335$ | $-10\,^\circ\text{C}$ to $-12\,^\circ\text{C}$ (ice storage) |
| Lean beef | $-2.2$ | $3.23$ | $1.68$ | $233$ | $0\,^\circ\text{C}$ chilled; $-18\,^\circ\text{C}$ frozen |
| Poultry | $-2.8$ to $-5.0$ | $3.18$ | $1.55$ | $246$ | $-18\,^\circ\text{C}$ frozen |
| Fish (average) | $-2.2$ to $-3.0$ | $2.93\text{–}3.60$ | $1.26\text{–}1.88$ | $232\text{–}276$ | $-18\,^\circ\text{C}$ to $-25\,^\circ\text{C}$ frozen |
| Whole milk | $-0.6$ | $3.89\text{–}3.93$ | $2.05$ | $290$ | $2\,^\circ\text{C}$ to $4\,^\circ\text{C}$ chilled |
| Fresh vegetables / apples | $-1.1$ to $-2.0$ | $3.35\text{–}3.85$ | $1.80\text{–}1.95$ | $280\text{–}300$ | $0\,^\circ\text{C}$ to $4\,^\circ\text{C}$, $85\text{–}95\%$ RH |

Two food-preservation mechanisms matter on board conceptual questions:

Fresh fruits and vegetables remain living tissues after harvest. They consume oxygen and oxidize stored sugars into $\text{CO}_2$, water, and heat. This **heat of respiration** increases steeply with temperature (often doubling or tripling for every $10\,^\circ\text{C}$ rise), so rapid pre-cooling cuts both spoilage and long-term cooling load. Meat, dairy, and frozen foods have zero respiration heat.

Humidity control is equally important during storage. Chilled produce and unpackaged meat require high relative humidity ($85\%$ to $95\%$ RH) so moisture does not evaporate from the product and cause weight shrinkage or wilting. In frozen storage, poor packaging or wide temperature swings let surface ice sublime directly into the room air; that dehydration leaves dry, discolored patches called **freezer burn**.

> [!example] Example 4.1 — Lean Beef Freezing and Reverse Freezing-Point Check
> *Source: Sta. Maria, Ch. 11 Example (11-1), p. 182; reverse form in ALCO PIPE Reviewer, Refrigeration No. 23, p. 401.*
>
> **(a)** Compute the total heat removed from $110\text{ kg}$ of lean beef cooled from $20\,^\circ\text{C}$ to $4\,^\circ\text{C}$, then frozen and subcooled to $-18\,^\circ\text{C}$. Given: $c_1 = 3.23\text{ kJ/(kg}\cdot\text{K)}$, $c_2 = 1.68\text{ kJ/(kg}\cdot\text{K)}$, $t_f = -2.2\,^\circ\text{C}$, and $L = 233\text{ kJ/kg}$.
> **(b)** In the reverse board phrasing (ALCO No. 23), if the total heat removed is $36,437\text{ kJ}$ and $t_f$ is unknown, solve for the freezing temperature $t_f$.
>
> **Solution.**
>
> **(a)** The intermediate $4\,^\circ\text{C}$ stop does not change the total heat removed from $20\,^\circ\text{C}$ down to $-2.2\,^\circ\text{C}$ because specific heat $c_1$ is constant above freezing:
> $$Q_1 = (110\text{ kg})(3.23\text{ kJ/(kg}\cdot\text{K)})[20 - (-2.2)]\text{ K} = 7,887.7\text{ kJ}$$
> $$Q_2 = (110\text{ kg})(233\text{ kJ/kg}) = 25,630.0\text{ kJ}$$
> $$Q_3 = (110\text{ kg})(1.68\text{ kJ/(kg}\cdot\text{K)})[-2.2 - (-18)]\text{ K} = 2,919.8\text{ kJ}$$
> $$Q = 7,887.7 + 25,630.0 + 2,919.8 = 36,437.5\text{ kJ} \approx 36,438\text{ kJ}$$
>
> **(b)** Reverse solve with $Q = 36,437\text{ kJ}$:
> $$36,437 = 110\left[3.23(20 - t_f) + 233 + 1.68(t_f - (-18))\right]$$
> $$331.245 = 64.60 - 3.23\,t_f + 233 + 1.68\,t_f + 30.24 = 327.84 - 1.55\,t_f$$
> $$t_f = \frac{327.84 - 331.245}{1.55} = -2.20\,^\circ\text{C}$$
>
> > [!success] Answer
> > **(a)** $Q = 36,438\text{ kJ}$. **(b)** $t_f = -2.20\,^\circ\text{C}$.

> [!example] Example 4.2 — Dairy Plant Milk Chilling with Specific Gravity and Losses
> *Source: Capote & Mandawe, Ch. 5 Problem 10, p. V-35.*
>
> A dairy plant chills $20,000\text{ L}$ of milk from $29\,^\circ\text{C}$ to $2\,^\circ\text{C}$ in $5\text{ hours}$. The specific heat of milk is $3.9\text{ kJ/(kg}\cdot\text{K)}$ and its specific gravity is $1.05$. Allowing $10\%$ for miscellaneous losses, find the required refrigeration capacity in $\text{TR}$.
>
> **Solution.**
>
> 1. Convert milk volume to mass using $\rho_{\text{milk}} = \text{SG} \times 1.0\text{ kg/L} = 1.05\text{ kg/L}$:
> $$m = (20,000\text{ L})(1.05\text{ kg/L}) = 21,000\text{ kg}$$
> 2. Sensible cooling rate (no freezing since $2\,^\circ\text{C} > t_f$):
> $$\dot{Q}_{\text{net}} = \frac{m c_p (t_1 - t_2)}{\Delta \tau} = \frac{(21,000\text{ kg})(3.9\text{ kJ/(kg}\cdot\text{K)})(29 - 2)\text{ K}}{(5\text{ h})(3,600\text{ s/h})} = 122.85\text{ kW}$$
> 3. Add $10\%$ losses and convert to $\text{TR}$:
> $$\dot{Q}_{\text{tot}} = 1.10 \times 122.85\text{ kW} = 135.14\text{ kW}$$
> $$\text{TR} = \frac{135.14\text{ kW}}{3.516\text{ kW/TR}} = 38.43\text{ TR}$$[^1]
>
> > [!success] Answer
> > Required capacity is $135.14\text{ kW}$ ($38.43\text{ TR}$; nearest board choice $38.5\text{ TR}$).

[^1]: Capote & Mandawe (p. V-35) rounds the mass flow rate $21,000/18,000 = 1.1667\text{ kg/s}$ early to $1.17\text{ kg/s}$, which gives $135.52\text{ kW} = 38.54\text{ TR}$ (choice `a: 38.5 TOR`). Keeping full precision gives $38.43\text{ TR}$.

### Ice-bunker cooling

In remote cold boxes, insulated trucks, or classic board problems, melting ice supplies the refrigeration instead of a mechanical evaporator. Ice entering at $t_{\text{ice}} < 0\,^\circ\text{C}$ and draining as meltwater at bunker temperature $t_b > 0\,^\circ\text{C}$ absorbs heat in three reverse stages: warming the ice to $0\,^\circ\text{C}$, melting at $0\,^\circ\text{C}$, and warming the meltwater from $0\,^\circ\text{C}$ to $t_b$:

$$
q_{\text{ice}} = c_{\text{ice}}(0 - t_{\text{ice}}) + L_f + c_w(t_b - 0)
$$

Setting the ice cooling capacity $m_{\text{ice}} q_{\text{ice}}$ equal to the total bunker heat load gives the required ice mass.

> [!example] Example 4.3 — Ice Bunker Cooling Vegetables
> *Source: Sta. Maria, Ch. 11 Example (11-3), pp. 182–183 (US customary twin in ALCO Ref. No. 44, p. 414).*
>
> Ice at $-4\,^\circ\text{C}$ is used to cool $114\text{ kg}$ of vegetables from $29\,^\circ\text{C}$ to an average bunker temperature of $7\,^\circ\text{C}$ over $24\text{ hours}$. Heat gained through the bunker walls equals $30\%$ of the vegetable cooling load. Using Sta. Maria's given properties ($c_{\text{veg}} = 3.35\text{ kJ/(kg}\cdot\text{K)}$, $c_{\text{ice}} = 1.9387\text{ kJ/(kg}\cdot\text{K)}$, $L_f = 335\text{ kJ/kg}$, $c_w = 4.2292\text{ kJ/(kg}\cdot\text{K)}$), find the required mass of ice.
>
> **Solution.**
>
> 1. Heat absorbed per kilogram of ice warming from $-4\,^\circ\text{C}$ to $7\,^\circ\text{C}$ meltwater:
> $$q_{\text{ice}} = (1.9387)[0 - (-4)] + 335 + (4.2292)(7 - 0) = 7.75 + 335.0 + 29.60 = 372.36\text{ kJ/kg}$$
> 2. Total heat load (vegetables plus $30\%$ bunker wall gain):
> $$Q_{\text{load}} = 1.30 \times (114\text{ kg})(3.35\text{ kJ/(kg}\cdot\text{K)})(29 - 7)\text{ K} = 10,922.3\text{ kJ}$$[^2]
> 3. Required mass of ice:
> $$m_{\text{ice}} = \frac{10,922.3\text{ kJ}}{372.36\text{ kJ/kg}} = 29.33\text{ kg}$$
>
> > [!success] Answer
> > Required ice mass is $29.33\text{ kg}$ per 24 hours.

[^2]: Sta. Maria (p. 183) prints a typographical slip `10,992 kJ` on the multiplication line but uses the exact value `10,922 kJ` on the very next division line to obtain the correct answer $29.33\text{ kg}$.

---

## 5. Commercial ice plants and ice refrigeration

An ice plant is a specialized freezing plant whose product is pure water. Because water has an unusually high latent heat of fusion ($L_f = 335\text{ kJ/kg}$) and high liquid specific heat ($c_w = 4.187\text{ kJ/(kg}\cdot\text{K)}$), making ice demands far more refrigeration per ton of product than most students expect.

### Refrigeration required per ton of ice

One ton of refrigeration ($1\text{ TR} = 3.516\text{ kW}$) is defined historically as the rate of heat removal needed to freeze **1 short ton ($2,000\text{ lb} = 907.18\text{ kg}$)** of liquid water **already at $0\,^\circ\text{C}$** into solid ice **at $0\,^\circ\text{C}$** in 24 hours (latent heat only).

A real commercial ice plant never starts with $0\,^\circ\text{C}$ water and never stops at $0\,^\circ\text{C}$ ice. In the Philippines, makeup water enters at $22\,^\circ\text{C}$ to $30\,^\circ\text{C}$, the finished block is subcooled to $-8\,^\circ\text{C}$ to $-12\,^\circ\text{C}$ so it survives handling and transport, and the insulated brine tank, agitator, air blower, and warm-water dip tank add $15\%$ to $25\%$ miscellaneous losses. Together, these extra terms push the real plant requirement to **$1.5$ to $2.0\text{ TR}$ per ton of ice produced per day**.

> [!tip] Quick fact
> Watch the word **ton** in every ice-plant problem. A **metric ton (tonne)** is $1,000\text{ kg}$; a **short ton** (US customary) is $2,000\text{ lb} = 907.18\text{ kg}$ (often rounded to $907\text{ kg}$). Metric-ton problems (common in Capote & Mandawe) give roughly $10.2\%$ higher loads than short-ton problems (common in ALCO) for the same nominal tonnage.

### Commercial ice-making systems

Three industrial ice-making designs appear across plant engineering practice and board questions:

| System Type | Freezing Mechanism | Typical Operating Details | Primary Industrial Use |
| :--- | :--- | :--- | :--- |
| **Can (Block) Ice Plant** | Galvanized steel cans filled with fresh water sit immersed in an agitated $-10\,^\circ\text{C}$ to $-12\,^\circ\text{C}$ brine tank cooled by an $\text{NH}_3$ evaporator coil. | Freezing takes $24\text{–}48\text{ h}$ depending on block thickness ($t_{\text{freeze}} \propto \delta^2 / (0 - t_{\text{brine}})$). Overhead crane lifts cans to a warm-water dip tank to release blocks. | Ice depots, fishing ports, long-distance transport |
| **Flake Ice Machine** | Water sprays onto the surface of a refrigerated rotating drum; a stationary blade scrapes off dry subcooled ice ($1.5\text{–}3\text{ mm}$ thick). | Continuous production, compact footprint, no brine tank, high surface area for rapid product contact cooling. | Fish and poultry packing, supermarkets, concrete cooling |
| **Tube / Plate Ice Maker** | Water falls down the inside of vertical shell-and-tube evaporator pipes (or across vertical plates); hot discharge gas periodically thaws and releases ice cylinders. | Automatic harvest cycle; hollow cylindrical cubes are sanitary and free-flowing. | Food and beverage service, commercial bagged ice |

In a block ice plant, water freezes inward from all four can walls. As pure ice crystals grow, dissolved air and mineral salts get pushed toward the center. Without agitation, those trapped bubbles freeze into an opaque, brittle white core. Bubbling clean, low-pressure oil-free air down a thin drop tube into the center of each can washes bubbles off the freezing front and produces clear, dense crystal ice.

![[csip-04-block-ice-plant-schematic.webp|480]]
*Figure 4. Indirect brine-tank commercial can (block) ice plant showing the submerged ammonia evaporator, brine agitator, galvanized ice cans, low-pressure air-agitation header, harvesting crane, and warm-water dip tank.*

> [!example] Example 5.1 — Commercial 10 Metric Tons/Day Ice Plant
> *Source: Capote & Mandawe, Ch. 5 Problem 11, pp. V-35 to V-36.*
>
> Determine the refrigeration capacity in $\text{TR}$ required to manufacture $10\text{ metric tons}$ of ice per day at $-10\,^\circ\text{C}$ from water initially at $22\,^\circ\text{C}$, allowing $15\%$ for miscellaneous tank and harvesting losses.
>
> **Solution.**
>
> 1. Heat removed per kilogram of ice ($c_w = 4.187\text{ kJ/(kg}\cdot\text{K)}$, $L_f = 335\text{ kJ/kg}$, $c_{\text{ice}} = 2.093\text{ kJ/(kg}\cdot\text{K)}$):
> $$q = 4.187(22 - 0) + 335 + 2.093[0 - (-10)] = 92.11 + 335.0 + 20.93 = 448.04\text{ kJ/kg}$$
> 2. Net refrigeration rate for $10\text{ metric tons/day} = 10,000\text{ kg/day}$:
> $$\dot{Q}_{\text{net}} = \frac{(10,000\text{ kg/day})(448.04\text{ kJ/kg})}{86,400\text{ s/day}} = 51.86\text{ kW}$$
> 3. Include $15\%$ losses and convert to $\text{TR}$:
> $$\dot{Q}_{\text{tot}} = 1.15 \times 51.86\text{ kW} = 59.64\text{ kW}$$
> $$\text{TR} = \frac{59.64\text{ kW}}{3.516\text{ kW/TR}} = 16.96\text{ TR} \approx 17\text{ TR}$$
> Notice the ratio: $16.96\text{ TR} / 10\text{ metric tons} = 1.70\text{ TR per metric ton of ice}$. (Had the problem specified $10$ *short* tons of $907.18\text{ kg}$ each, the answer would drop to $15.39\text{ TR}$.)
>
> > [!success] Answer
> > Required plant capacity is $59.64\text{ kW}$ ($16.96\text{ TR}$, or $17\text{ TR}$).

### Linking an ice plant to the ammonia cycle

Once you have the total ice-making evaporator load $\dot{Q}_e$ (including losses), you link directly back to [[Vapor Compression Refrigeration]] via $\dot{m}_{\text{ref}} = \dot{Q}_e / (h_1 - h_4)$ to size the compressor and condenser.

> [!example] Example 5.2 — Ice Plant Coupled to an Ammonia Vapor-Compression Cycle
> *Source: Sta. Maria, Ch. 2 Example (2-6), pp. 23–24.*
>
> An ammonia simple saturation cycle operates between $-20\,^\circ\text{C}$ evaporator ($h_1 = 1,437.2\text{ kJ/kg}$) and $35\,^\circ\text{C}$ condenser ($h_3 = h_4 = 366.1\text{ kJ/kg}$, isentropic discharge $h_2 = 1,735\text{ kJ/kg}$). The plant produces $5,000\text{ kg}$ of ice at $-12\,^\circ\text{C}$ from $29\,^\circ\text{C}$ water in $20\text{ hours}$, with $20\%$ heat losses. Find (a) the ammonia mass flow rate, (b) the condenser heat rejection, and (c) the compressor power.
>
> **Solution.**
>
> 1. Theoretical and actual heat removed per kilogram of ice ($c_{\text{ice}} = 2.094\text{ kJ/(kg}\cdot\text{K)}$ as given in Sta. Maria):
> $$q_{\text{theo}} = 4.187(29 - 0) + 335 + 2.094[0 - (-12)] = 121.42 + 335.0 + 25.13 = 481.55\text{ kJ/kg}$$
> $$q_{\text{act}} = 1.20 \times 481.55 = 577.86\text{ kJ/kg}$$
> 2. Evaporator refrigeration load over $20\text{ hours}$:
> $$\dot{Q}_e = \frac{(5,000\text{ kg})(577.86\text{ kJ/kg})}{(20\text{ h})(3,600\text{ s/h})} = 40.13\text{ kW} \quad (11.41\text{ TR})$$
> 3. **(a)** Ammonia mass flow rate:
> $$\dot{m} = \frac{\dot{Q}_e}{h_1 - h_4} = \frac{40.13\text{ kW}}{(1,437.2 - 366.1)\text{ kJ/kg}} = 0.03747\text{ kg/s}$$
> 4. **(b)** Condenser heat rejection:
> $$\dot{Q}_c = \dot{m}(h_2 - h_3) = (0.03747\text{ kg/s})(1,735 - 366.1)\text{ kJ/kg} = 51.29\text{ kW}$$
> 5. **(c)** Compressor power (and energy-balance check: $\dot{Q}_e + W_c = 40.13 + 11.16 = 51.29\text{ kW} = \dot{Q}_c$):
> $$W_c = \dot{m}(h_2 - h_1) = (0.03747\text{ kg/s})(1,735 - 1,437.2)\text{ kJ/kg} = 11.16\text{ kW}$$
>
> > [!success] Answer
> > **(a)** $\dot{m} = 0.03747\text{ kg/s}$, **(b)** $\dot{Q}_c = 51.29\text{ kW}$, **(c)** $W_c = 11.16\text{ kW}$.

### Ice skating rinks and combined plants

Two favorite PIPE board problems combine heat transfer, ice freezing, and multi-load refrigeration plants in a single calculation.

> [!example] Example 5.3 — Ice Skating Rink Combined Freezing and Heat-Transfer Load
> *Source: Capote & Mandawe, Ch. 5 Problem 18, pp. V-39 to V-40.*
>
> Calculate the tons of refrigeration required to freeze a $3\text{ mm}$ layer of $10\,^\circ\text{C}$ water to $-6\,^\circ\text{C}$ in $4\text{ hours}$ on a skating rink measuring $61\text{ m} \times 30\text{ m}$. Ground temperature is $10\,^\circ\text{C}$ ($U_{\text{ground}} = 0.3402\text{ W/(m}^2\cdot\text{K)}$ to $-6\,^\circ\text{C}$ ice) and arena air above the rink is $16\,^\circ\text{C}$ ($h_{\text{air}} = 6.8\text{ W/(m}^2\cdot\text{K)}$ to $0\,^\circ\text{C}$ ice surface).
>
> **Solution.**
>
> 1. Surface area and water mass:
> $$A = (61\text{ m})(30\text{ m}) = 1,830\text{ m}^2$$
> $$m_w = A \cdot \delta \cdot \rho_w = (1,830\text{ m}^2)(0.003\text{ m})(1,000\text{ kg/m}^3) = 5,490\text{ kg}$$
> 2. Three-stage freezing load over $4\text{ h} = 14,400\text{ s}$ (using $c_{\text{ice}} = 2.098\text{ kJ/(kg}\cdot\text{K)}$ as in Capote):
> $$\dot{Q}_1 = \frac{(5,490)(4.187)(10 - 0)}{14,400} = 15.96\text{ kW}$$
> $$\dot{Q}_2 = \frac{(5,490)(335)}{14,400} = 127.72\text{ kW}$$
> $$\dot{Q}_3 = \frac{(5,490)(2.098)[0 - (-6)]}{14,400} = 4.80\text{ kW}$$
> 3. Steady heat gains from overhead air and warm ground:
> $$\dot{Q}_4 = h_{\text{air}} A (t_{\text{air}} - 0) = (6.8)(1,830)(16 - 0) = 199,104\text{ W} = 199.10\text{ kW}$$
> $$\dot{Q}_5 = U_{\text{ground}} A [t_{\text{ground}} - (-6)] = (0.3402)(1,830)(10 + 6) = 9,961\text{ W} = 9.96\text{ kW}$$
> 4. Total capacity:
> $$\dot{Q}_T = 15.96 + 127.72 + 4.80 + 199.10 + 9.96 = 357.55\text{ kW}$$
> $$\text{TR} = \frac{357.55\text{ kW}}{3.516\text{ kW/TR}} = 101.69\text{ TR}$$
>
> > [!success] Answer
> > Required refrigeration capacity is $357.55\text{ kW}$ ($101.69\text{ TR}$).

> [!example] Example 5.4 — Combined Ice Plant and Cold Storage Facility
> *Source: Capote & Mandawe, Ch. 5 Problem 74, pp. V-85 to V-86.*
>
> A combined ice and cold storage plant handles $25\text{ tons of ice per day}$ (with a given refrigeration factor of $1.925\text{ TR per ton of ice}$) plus a cold storage room load of $137,000\text{ kJ/h}$. If the central ammonia plant has an evaporator refrigerating effect of $h_1 - h_4 = 1,427.7 - 383.5 = 1,044.2\text{ kJ/kg}$, find the total refrigeration load in $\text{kW}$ and the required ammonia mass flow rate.
>
> **Solution.**
>
> 1. Convert both loads to $\text{kW}$:
> $$\dot{Q}_{\text{cs}} = \frac{137,000\text{ kJ/h}}{3,600\text{ s/h}} = 38.06\text{ kW}$$
> $$\dot{Q}_{\text{ice}} = (25\text{ ton ice/day})(1.925\text{ TR/ton ice})(3.516\text{ kW/TR}) = 169.21\text{ kW}$$
> 2. Total evaporator load and ammonia flow rate:
> $$\dot{Q}_T = 38.06 + 169.21 = 207.27\text{ kW} \quad (58.95\text{ TR})$$
> $$\dot{m}_{\text{NH}_3} = \frac{207.27\text{ kW}}{1,044.2\text{ kJ/kg}} = 0.1985\text{ kg/s}$$
>
> > [!success] Answer
> > Total load is $207.27\text{ kW}$ ($58.95\text{ TR}$) and $\dot{m}_{\text{NH}_3} = 0.1985\text{ kg/s}$.

---

## 6. Brines and secondary refrigerants

In many industrial plants, pumping primary refrigerant directly to every cold room or tank is risky or impractical. Ammonia ($\text{NH}_3$) is toxic and flammable, so piping it through occupied food-processing halls, supermarkets, or under a skating rink floor poses a safety hazard. Long refrigerant suction lines also suffer pressure drops and oil-return trouble.

The engineering solution is an **indirect refrigeration system**: the primary refrigerant stays confined inside a compact machine room where it chills a liquid **secondary refrigerant (brine)** inside a shell-and-tube brine cooler, and centrifugal pumps circulate that cold liquid out to the ice tank, air-cooling coils, or product chillers.

The trade-off is thermodynamic. Adding a second heat exchanger introduces an extra temperature approach ($\Delta T$ of $5$ to $8\,^\circ\text{C}$), forcing the primary evaporator to run colder (which lowers COP), and the brine circulation pumps add shaft power that ultimately becomes a heat load on the cooler.

### Secondary refrigerants and the eutectic point

Pure water freezes at $0\,^\circ\text{C}$, so sub-zero indirect systems dissolve a salt or glycol in water to depress its freezing point:

| Secondary Refrigerant | Eutectic Concentration (% mass) | Eutectic Freezing Point | Key Advantages & Limits |
| :--- | :---: | :---: | :--- |
| **Sodium chloride ($\text{NaCl}$)** | $23.3\%$ | $-21.1\,^\circ\text{C}$ ($-6\,^\circ\text{F}$) | Cheap, non-toxic, food-compatible (brine spray meat chillers); practical minimum operating temp about $-18\,^\circ\text{C}$. |
| **Calcium chloride ($\text{CaCl}_2$)** | $29.9\%$ | $-55.0\,^\circ\text{C}$ ($-67\,^\circ\text{F}$) | Very low freezing point; standard for block ice tanks and low-temp industry; bitter and inedible (never direct-contact food). |
| **Propylene glycol (PG)** | $60\%$ (practical min.) | $\approx -50\,^\circ\text{C}$ | Food-grade, low toxicity, low corrosion; higher viscosity at cold temperatures (higher pump power). |
| **Ethylene glycol (EG)** | $60\%$ (practical min.) | $\approx -50\,^\circ\text{C}$ | Lower viscosity and better heat transfer than PG; toxic (restricted to HVAC and non-food industrial loops). |

> [!info] Eutectic Point
> The **eutectic point** of a salt-water brine is the unique concentration that produces the lowest possible freezing temperature. Below the eutectic concentration, cooling causes pure ice crystals to freeze out first. Above the eutectic concentration, cooling causes solid salt to precipitate out first, so **adding more salt past the eutectic point actually raises the crystallization temperature** and risks clogging evaporator tubes with salt slush.

![[csip-05-brine-eutectic-phase.webp|480]]
*Figure 5. Freezing-point curves for $\text{NaCl}$ and $\text{CaCl}_2$ brines. Operating points must stay inside the liquid brine zone above the curve with a $5\text{–}8\,^\circ\text{C}$ safety margin; exceeding the eutectic concentration causes salt precipitation.*

Because higher salt concentration reduces the brine's specific heat $c_b$ and increases both density and viscosity (requiring more mass flow and pumping power for the same cooling duty), plant operators never mix brine stronger than needed. They select the lowest concentration whose freezing point sits $5$ to $8\,^\circ\text{C}$ below the coldest evaporator temperature, and they control corrosion by maintaining a slightly alkaline pH ($7.5$ to $8.5$), keeping air out of the tank, and dosing chemical corrosion inhibitors (historically sodium dichromate; in modern plants, nitrite- or molybdate-based inhibitors).

### Brine heat-transfer and circulation balance

Because a brine remains single-phase liquid throughout its loop, its thermal duty is purely sensible:

$$
\dot{Q}_b = \dot{m}_b c_b (t_{b,\text{in}} - t_{b,\text{out}}) = (\rho_b \dot{V}_b)\, c_b\, \Delta t_b
$$

where $\rho_b = \text{SG} \times 1,000\text{ kg/m}^3 = \text{SG} \times 1.0\text{ kg/L}$. In US customary units (common in ALCO problems), the volumetric flow rate in gallons per minute ($\text{gpm}$) connects via $\dot{m}_b\text{ (lb/min)} = (\text{gpm})(8.33\text{ lb/gal})(\text{SG})$.

> [!example] Example 6.1 — Brine Cooler Refrigeration Capacity
> *Source: ALCO PIPE Reviewer, Heat Transfer No. 8, p. 241.*
>
> A brine cooler circulates $60\text{ m}^3\text{/h}$ of brine entering at $-10\,^\circ\text{C}$ and leaving at $-16\,^\circ\text{C}$. If the brine specific heat is $1.072\text{ kJ/(kg}\cdot\text{K)}$ and its specific gravity is $1.1$, determine the cooling load in $\text{kW}$ and $\text{TR}$.
>
> **Solution.**
>
> 1. Density and mass flow rate of brine:
> $$\rho_b = (1.1)(1,000\text{ kg/m}^3) = 1,100\text{ kg/m}^3$$
> $$\dot{m}_b = \left(\frac{60\text{ m}^3}{3,600\text{ s}}\right)(1,100\text{ kg/m}^3) = 18.333\text{ kg/s}$$
> 2. Brine cooling load and tonnage:
> $$\dot{Q}_b = \dot{m}_b c_b \Delta t_b = (18.333\text{ kg/s})(1.072\text{ kJ/(kg}\cdot\text{K)})[-10 - (-16)]\text{ K} = 117.92\text{ kW}$$
> $$\text{TR} = \frac{117.92\text{ kW}}{3.516\text{ kW/TR}} = 33.54\text{ TR}$$
>
> > [!success] Answer
> > Brine cooler load is $117.92\text{ kW}$ ($33.54\text{ TR}$).

> [!example] Example 6.2 — Beef Chilling via Cold Salt Brine Circulation
> *Source: Capote & Mandawe, Ch. 5 Problem 27, p. V-47.*
>
> Cold salt brine entering at $0\,^\circ\text{C}$ and leaving at $3\,^\circ\text{C}$ is used in a meat-packing plant to chill $250\text{ metric tons}$ ($250,000\text{ kg}$) of beef from $40\,^\circ\text{C}$ to $5\,^\circ\text{C}$ in $18\text{ hours}$. Given $c_{\text{beef}} = 3.14\text{ kJ/(kg}\cdot\text{K)}$, $c_b = 3.76\text{ kJ/(kg}\cdot\text{K)}$, and $\text{SG}_b = 1.05$, determine the required brine mass flow rate ($\text{kg/s}$) and volumetric flow rate ($\text{L/s}$).
>
> **Solution.**
>
> 1. Beef chilling load:
> $$\dot{Q}_{\text{beef}} = \frac{(250,000\text{ kg})(3.14\text{ kJ/(kg}\cdot\text{K)})(40 - 5)\text{ K}}{(18\text{ h})(3,600\text{ s/h})} = 424.0\text{ kW}$$
> 2. Brine mass flow rate (energy balance $\dot{Q}_b = \dot{Q}_{\text{beef}}$):
> $$\dot{m}_b = \frac{424.0\text{ kW}}{(3.76\text{ kJ/(kg}\cdot\text{K)})(3 - 0)\text{ K}} = 37.59\text{ kg/s}$$
> 3. Brine volumetric flow rate ($\rho_b = 1.05\text{ kg/L}$):
> $$\dot{V}_b = \frac{\dot{m}_b}{\rho_b} = \frac{37.59\text{ kg/s}}{1.05\text{ kg/L}} = 35.80\text{ L/s}$$[^3]
>
> > [!success] Answer
> > Brine mass flow rate is $37.59\text{ kg/s}$ and volumetric flow rate is $35.80\text{ L/s}$.

[^3]: Capote & Mandawe (p. V-47) asks for the volume flow in liters per second and writes $\dot{V}_{\text{brine}} = \dot{m}_{\text{brine}} / \rho_{\text{brine}}$, but stops after solving $\dot{m}_b = 37.59\text{ kg/s}$ and lists `37.59 kg/s` as answer choice `a`. Always check the units on the answer choices in multiple-choice board problems.

---

## 7. Self-checks

Work each item on scratch paper before unfolding the answer.

> [!question]- Self-check 1 — Poultry freezing rate (Sta. Maria Ex. 11-4)
> Four hundred kilograms of poultry enter a blast freezer at $6\,^\circ\text{C}$ and are frozen and subcooled to $-16\,^\circ\text{C}$ in $12\text{ hours}$. Given $t_f = -3\,^\circ\text{C}$, $c_1 = 3.18\text{ kJ/(kg}\cdot\text{K)}$, $c_2 = 1.55\text{ kJ/(kg}\cdot\text{K)}$, and $L = 246\text{ kJ/kg}$, find the average product cooling load in $\text{kW}$.
>
> > [!success]- Answer
> > $Q_1 = 400(3.18)[6 - (-3)] = 11,448\text{ kJ}$, $Q_2 = 400(246) = 98,400\text{ kJ}$, $Q_3 = 400(1.55)[-3 - (-16)] = 8,060\text{ kJ}$. Total $Q = 117,908\text{ kJ}$, so $\dot{Q} = 117,908 / (12 \times 3,600) = 2.73\text{ kW}$.

> [!question]- Self-check 2 — Fish freezing with kcal units (Sta. Maria Ex. 11-2)
> A cold storage receives $10,000\text{ kg}$ of fish at $20\,^\circ\text{C}$ to be cooled and frozen to $-10\,^\circ\text{C}$ in $10\text{ hours}$. Given $t_f = -3\,^\circ\text{C}$, $c_1 = 0.7\text{ kcal/(kg}\cdot\text{K)}$, $c_2 = 0.3\text{ kcal/(kg}\cdot\text{K)}$, and $L = 55.5\text{ kcal/kg}$, find the required plant capacity in $\text{TR}$.
>
> > [!success]- Answer
> > $Q = 10,000[0.7(23) + 55.5 + 0.3(7)] = 737,000\text{ kcal}$. Converting via $4.187\text{ kJ/kcal}$: $\dot{Q} = (737,000 \times 4.187)/(10 \times 3,600) = 85.72\text{ kW}$, which equals $24.38\text{ TR}$ using $3.516\text{ kW/TR}$ (or $24.35\text{ TR}$ using Sta. Maria's $3.52\text{ kW/TR}$).

> [!question]- Self-check 3 — Vapor barrier placement
> A contractor accidentally installs the metal vapor barrier on the *interior* (cold) side of a $-20\,^\circ\text{C}$ freezer wall instead of the exterior side. What happens over the next few months?
>
> > [!success]- Answer
> > Warm humid outside air diffuses inward into the insulation until it reaches its dew point, condenses, and freezes inside the foam because the cold-side barrier blocks it from escaping into the room. Waterlogged and iced insulation loses its thermal resistance, transmission load spikes, and ice expansion can damage the wall panels.

> [!question]- Self-check 4 — Runtime scaling
> A cold storage room has a 24-hour design load (already including the $10\%$ safety factor) of $1,296,000\text{ kJ/day}$. What equipment capacity in $\text{kW}$ and $\text{TR}$ is needed if the compressor is sized for $18\text{ h/day}$ operation?
>
> > [!success]- Answer
> > $\dot{Q}_{\text{equip}} = 1,296,000 / (18 \times 3,600) = 20.00\text{ kW} = 5.69\text{ TR}$. (Dividing by 24 hours instead of 18 hours would undersize the plant at $15.0\text{ kW}$.)

> [!question]- Self-check 5 — Brine cooler load (Capote Ch. 1 Prob. 59)
> Brine enters a cooler at $50\text{ m}^3\text{/h}$ at $15\,^\circ\text{C}$ and leaves at $1\,^\circ\text{C}$. With $c_b = 1.07\text{ kJ/(kg}\cdot\text{K)}$ and $\text{SG} = 1.1$, find the heat transferred in $\text{kW}$.
>
> > [!success]- Answer
> > $\dot{m}_b = (50/3,600)(1,100) = 15.278\text{ kg/s}$, so $\dot{Q}_b = (15.278)(1.07)(15 - 1) = 228.86\text{ kW}$ ($65.09\text{ TR}$).

> [!question]- Self-check 6 — Over-concentrating a brine
> A technician mixes a $33\%$ by mass $\text{CaCl}_2$ brine thinking "more salt means a lower freezing point." Why does this backfire?
>
> > [!success]- Answer
> > The eutectic concentration of $\text{CaCl}_2$ is $29.9\%$ (freezing point $-55\,^\circ\text{C}$). Above $29.9\%$, the crystallization curve climbs steeply back up (at $33\%$, solid salt starts precipitating around $-12\,^\circ\text{C}$ to $-15\,^\circ\text{C}$), risking plugged heat-exchanger tubes while also lowering $c_b$ and raising viscosity.

> [!question]- Self-check 7 — Why air agitation is used in block ice cans
> What is the purpose of bubbling low-pressure air into galvanized ice cans during freezing?
>
> > [!success]- Answer
> > Air agitation sweeps dissolved air bubbles and concentrated impurities away from the advancing ice-water interface, preventing an opaque, brittle white core and producing clear, solid crystal ice blocks.

---

## Board-Exam Solving Guide (Under 3 Minutes)

1. **Identify the problem family in 10 seconds.**
   - *Product chilling/freezing:* Check whether $t_2 < t_f$. If yes, use all three terms ($Q_1 + Q_2 + Q_3$); if $t_2 > t_f$, use sensible chilling $Q_1 = m c_1 (t_1 - t_2)$ only.
   - *Ice plant:* Always start with $q = 4.187(t_w - 0) + 335 + 2.093(0 - t_{\text{ice}})$, then check **metric ton ($1,000\text{ kg}$) vs. short ton ($907.18\text{ kg}$)** and multiply by $(1 + \text{loss fraction})$.
   - *Full cold room:* Sum the 24-hour loads ($Q_{\text{tr}} + Q_{\text{inf}} + Q_{\text{prod}} + Q_{\text{resp}} + Q_{\text{int}}$), multiply by $1.10$ if a $10\%$ safety factor is requested, and divide by $(N_{\text{op}} \times 3,600)$.
   - *Brine cooler / chiller:* Convert volume flow to mass flow first using $\rho_b = \text{SG} \times 1,000\text{ kg/m}^3$ (or $1.0\text{ kg/L}$), then apply $\dot{Q}_b = \dot{m}_b c_b \Delta t_b$.
2. **Watch the time denominator.**
   - "Per day" means $86,400\text{ s}$ for continuous loads, unless an equipment runtime ($16$, $18$, or $20\text{ h/day}$) is specified.
   - Batch chilling in $N$ hours divides by $N \times 3,600\text{ s}$.
3. **Run a 5-second sanity check before picking a choice.**
   - Ice plants always land between **$1.4$ and $2.0\text{ TR}$ per ton of ice per day** (never below $1.0\text{ TR/ton}$).
   - In any freezing problem, $Q_2$ (latent heat) should be much larger than $Q_1$ or $Q_3$ (typically $65\%$ to $75\%$ of total).
   - For brines, $\text{SG} > 1.0$, so $\dot{V}_b$ in $\text{L/s}$ is always slightly *smaller* numerically than $\dot{m}_b$ in $\text{kg/s}$.

---

## Appendix A. Formula sheet

| Quantity | Formula | Units / Notes |
| :--- | :--- | :--- |
| Composite wall transmission | $\dot{Q}_{\text{tr}} = U A (t_o - t_i)$, $U = \left(\dfrac{1}{h_o} + \sum \dfrac{x_j}{k_j} + \dfrac{1}{h_i}\right)^{-1}$ | $\text{W}$; $U$ in $\text{W/(m}^2\cdot\text{K)}$ |
| Infiltration (air-change method) | $Q_{\text{inf,24h}} = V_{\text{room}} N_{\text{ac}} \Delta h_{\text{vol}}$ | $\text{kJ/day}$; $\Delta h_{\text{vol}}$ in $\text{kJ/m}^3$ |
| Occupant heat gain (ASHRAE) | $q_p = 272 - 6\,t_i$ | $\text{W/person}$; $t_i$ in $^\circ\text{C}$ |
| Motor heat gain (inside space) | $\dot{Q}_{\text{motor}} = P_{\text{shaft}} / \eta_m$ | $\text{kW}$; $P_{\text{shaft}}$ only if motor is outside |
| Three-stage product freezing | $Q = m\left[c_1(t_1 - t_f) + L + c_2(t_f - t_2)\right]$ | $\text{kJ}$; omit $L$ and $c_2$ if $t_2 > t_f$ |
| Ice-making specific heat removal | $q_{\text{ice}} = 4.187(t_w - 0) + 335 + 2.093(0 - t_{\text{ice}})$ | $\text{kJ/kg}$ |
| Equipment capacity (with SF & runtime) | $\dot{Q}_{\text{equip}} = \dfrac{Q_{24\text{h}}(1 + f_{\text{SF}})}{N_{\text{op}} \times 3,600}$ | $\text{kW}$; $N_{\text{op}} = 16\text{–}20\text{ h/day}$ |
| Ton of refrigeration conversion | $\text{TR} = \dfrac{\dot{Q}\text{ (kW)}}{3.516}$ | $1\text{ TR} = 3.516\text{ kW} = 12,000\text{ Btu/h}$ |
| Brine sensible load | $\dot{Q}_b = \dot{m}_b c_b \Delta t_b = (\rho_b \dot{V}_b) c_b \Delta t_b$ | $\rho_b = \text{SG} \times 1,000\text{ kg/m}^3$ |
| Brine flow (US customary) | $\dot{Q}_b\text{ (Btu/min)} = (\text{gpm})(8.33)(\text{SG})(c_b)(\Delta t_b)$ | $c_b$ in $\text{Btu/(lb}\cdot^\circ\text{F)}$ |
| Combined plant ammonia flow | $\dot{m}_{\text{ref}} = \dfrac{\dot{Q}_{\text{cs}} + \dot{Q}_{\text{ice}}}{h_1 - h_4}$ | $\text{kg/s}$; links to VCR cycle |

---

## Appendix B. Board traps

1. **Metric ton vs. short ton in ice plants.** A metric ton is $1,000\text{ kg}$; a short ton is $2,000\text{ lb} = 907.18\text{ kg}$. Check whether the problem says "metric tons" (Capote) or "tons" in a US-customary context (ALCO).
2. **Assuming 1 ton of ice per day equals 1 TR.** Real ice plants require $1.5$ to $2.0\text{ TR}$ per ton of ice per day because of warm entering water, subcooling below $0\,^\circ\text{C}$, and $15\text{–}25\%$ losses.
3. **Dividing a 24-hour load by 24 hours instead of compressor runtime.** If a problem specifies $16$, $18$, or $20\text{ h/day}$ operation, divide $Q_{24\text{h}}$ by $N_{\text{op}} \times 3,600$, not $86,400$.
4. **Sign errors with negative temperatures.** In $t_1 - t_f$ and $t_f - t_2$, write $[-2.2 - (-18)] = +15.8\text{ K}$. Dropping a minus sign turns $15.8\text{ K}$ into $20.2\text{ K}$ or $-20.2\text{ K}$.
5. **Forgetting specific gravity ($\text{SG}$) on milk or brine.** Volumes in $\text{L}$ or $\text{m}^3$ must be multiplied by $\rho = \text{SG} \times 1,000\text{ kg/m}^3$ (or $\text{SG} \times 1.0\text{ kg/L}$) before multiplying by $c_p$.
6. **Stopping at $\text{kg/s}$ when the problem asks for $\text{L/s}$ (or vice versa).** As seen in Capote Prob. 27, double-check whether the choices are in $\text{kg/s}$ or $\text{L/s}$ before dividing by $\text{SG}$.
7. **Mixing $\text{kcal}$ and $\text{kJ}$.** When food specific heats are given as $0.7$ and $0.3$ (typical $\text{kcal/(kg}\cdot\text{K)}$ or $\text{Btu/(lb}\cdot^\circ\text{F)}$ values), multiply the total $\text{kcal}$ by $4.187\text{ kJ/kcal}$ before converting to $\text{kW}$.
8. **Putting the vapor barrier on the cold side.** The vapor barrier always goes on the **warm side** (exterior) of cold-storage insulation so humid outdoor air stays blocked before it can reach its dew point inside the wall.
9. **Thinking more salt always lowers a brine's freezing point.** Above the eutectic point ($23.3\%$ for $\text{NaCl}$, $29.9\%$ for $\text{CaCl}_2$), the freezing/crystallization curve rises sharply and precipitates solid salt.
10. **Using $\text{CaCl}_2$ brine in direct-contact food chilling.** $\text{CaCl}_2$ is bitter and inedible; direct-contact food chillers use food-grade $\text{NaCl}$ brine or propylene glycol.
11. **Forgetting motor efficiency when the evaporator fan motor is inside the cold room.** Divide shaft power by motor efficiency ($\dot{Q}_{\text{fan}} = P_{\text{shaft}}/\eta_m$) because motor electrical losses also enter the room as heat.
12. **Forgetting the intermediate meltwater warming term in ice-bunker problems.** Ice at $-4\,^\circ\text{C}$ leaving as $7\,^\circ\text{C}$ drain water absorbs three terms: warming ice to $0\,^\circ\text{C}$, melting ($335\text{ kJ/kg}$), and warming meltwater to $7\,^\circ\text{C}$.

---

## Appendix C. Source index

### Source mapping

| Section / Example | Primary Source | Location |
| :--- | :--- | :--- |
| Sections 1–3 (Load estimation, vapor barrier, frost heave, runtime, Ex. 2.1, Ex. 3.1) | ASHRAE Handbook — Refrigeration; Stoecker & Jones; [[Conduction, Convection, Radiation and Heat Exchangers]] | Standard load estimation & composite wall chapters |
| Section 4 theory & Example 4.1 | Sta. Maria, *Refrigeration and Air Conditioning*; ALCO *PIPE Reviewer* | Ch. 11 pp. 181–182 (Ex. 11-1); Refrigeration No. 23, p. 401 |
| Example 4.2 (Milk chilling) | Capote & Mandawe, *Prime's IPE Reviewer* | Ch. 5 Problem 10, p. V-35 |
| Example 4.3 (Ice bunker vegetables) | Sta. Maria, *Refrigeration and Air Conditioning* (twin in ALCO) | Ch. 11 Example (11-3), pp. 182–183 (ALCO Ref. No. 44, p. 414) |
| Section 5 theory & Example 5.1 (10 metric tons ice) | Capote & Mandawe, *Prime's IPE Reviewer* | Ch. 5 pp. V-1 to V-2; Problem 11, pp. V-35 to V-36 |
| Example 5.2 (Ice plant + $\text{NH}_3$ cycle) | Sta. Maria, *Refrigeration and Air Conditioning* | Ch. 2 Example (2-6), pp. 23–24 |
| Example 5.3 (Ice skating rink) | Capote & Mandawe, *Prime's IPE Reviewer* | Ch. 5 Problem 18, pp. V-39 to V-40 |
| Example 5.4 (Combined ice + cold storage) | Capote & Mandawe, *Prime's IPE Reviewer* | Ch. 5 Problem 74, pp. V-85 to V-86 |
| Section 6 theory & Example 6.1 (Brine cooler) | ASHRAE / Stoecker & Jones; ALCO *PIPE Reviewer* | Heat Transfer No. 8, p. 241 |
| Example 6.2 (Salt brine beef chilling) | Capote & Mandawe, *Prime's IPE Reviewer* | Ch. 5 Problem 27, p. V-47 |
| Self-checks 1, 2, 5 | Sta. Maria Ch. 11 (Ex. 11-4, Ex. 11-2); Capote Ch. 1 (Prob. 59) | pp. 182–183; Ch. 1 Heat Transfer Prob. 59 |

### Figure inventory

| Figure | Filename | Description |
| :---: | :--- | :--- |
| Figure 1 | `csip-01-cold-storage-load-paths.webp` | Cold storage control volume showing all six heat-load paths and equipment sizing formula |
| Figure 2 | `csip-02-composite-wall-vapor-barrier.webp` | Freezer composite wall temperature drop, dew-point crossing, and warm-side vapor barrier |
| Figure 3 | `csip-03-product-freezing-curve.webp` | Three-stage temperature vs. cumulative heat removed curve for lean beef (Example 4.1) |
| Figure 4 | `csip-04-block-ice-plant-schematic.webp` | Indirect brine-tank commercial can (block) ice plant with air agitation and dip tank |
| Figure 5 | `csip-05-brine-eutectic-phase.webp` | Freezing-point phase curves and eutectic limits for $\text{NaCl}$ and $\text{CaCl}_2$ brines |
