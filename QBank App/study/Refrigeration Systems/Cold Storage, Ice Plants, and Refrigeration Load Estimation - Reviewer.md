---
type: reviewer
area: "Power and Industrial Plant Engineering"
subject: Refrigeration Systems
topic: "Cold storage & ice plants"
drill: ref-cold-storage-ice-plants-and
board-subject: PIPE
tags:
  - refrigeration-systems
  - reviewer
  - cold-storage
  - ice-plants
  - load-estimation
  - brines
---

# Cold Storage, Ice Plants, and Refrigeration Load Estimation - Reviewer

> [!abstract] What this lesson asks for
> - Compute composite-wall $U$-values and transmission loads, and place vapor barriers and frost-heave protection correctly.
> - Build a 24-hour cold storage cooling budget and size plant capacity with safety factor and compressor runtime.
> - Solve three-stage food freezing (forward load and reverse freezing point), liquid chilling with specific gravity, and ice-bunker cooling.
> - Size commercial ice plants (metric ton vs. short ton) and link ice-making loads to ammonia vapor-compression cycles.
> - Select brines using eutectic limits and compute brine mass flow, volume flow, and sensible cooling load.

Full treatment, derivations, and self-checks: [[Cold Storage, Ice Plants, and Refrigeration Load Estimation]].

## 1. Terms

- **Transmission load ($Q_{\text{tr}}$):** Steady heat gain through walls, ceiling, and floor. Sunlit dark walls add $4$ to $6,^\circ\text{C}$ and flat dark roofs add $8$ to $11,^\circ\text{C}$ to $t_o$.
- **Insulation:** Closed-cell foams provide $90\%$ to $96\%$ of wall resistance: PUF ($k=0.022$ to $0.026\text{ W/(m}\cdot\text{K)}$), XPS ($0.028$ to $0.034$), EPS ($0.035$ to $0.040$), and corkboard ($0.040$ to $0.045$). Coolers ($0$ to $4,^\circ\text{C}$) use $75$ to $100\text{ mm}$ PUF; freezers ($-18$ to $-25,^\circ\text{C}$) use $150$ to $200\text{ mm}$.
- **Vapor barrier:** Impermeable layer (metal facing, polyethylene, mastic) placed on the **warm (exterior) side** of insulation so humid air cannot condense at the dew point and freeze inside the wall.

![[csip-02-composite-wall-vapor-barrier.webp|420]]
*Composite freezer wall temperature drop, dew-point crossing, and warm-side vapor barrier placement.*

- **Frost heave:** Lifting and cracking of freezer floor slabs from freezing subsoil groundwater; prevented by under-floor warm glycol or electric heating pipes, ventilated air ducts, or a raised crawl space.
- **Infiltration ($Q_{\text{inf}}$):** Sensible and latent heat from warm humid air entering open doors; cut by PVC strip curtains, high-speed doors, air curtains, or a refrigerated anteroom.
- **Internal loads ($Q_{\text{int}}$):** Heat from occupants, lights, forklifts, defrost heaters, and evaporator fan motors inside the room.
- **Heat of respiration:** Metabolic heat from living fresh fruits and vegetables oxidizing sugars into $\text{CO}_2$ and water; rises steeply with temperature. Meat, dairy, and frozen foods have zero respiration heat.
- **Freezer burn:** Surface dehydration of frozen food when ice sublimes into dry air. Chilled produce and unpackaged meat require $85\%$ to $95\%$ RH against shrinkage.
- **Commercial ice systems:**
  - **Can (block) ice plant:** Galvanized cans in agitated $-10$ to $-12,^\circ\text{C}$ brine cooled by an $\text{NH}_3$ evaporator ($24$ to $48\text{ h}$ freeze; $t_{\text{freeze}} \propto \delta^2/(0 - t_{\text{brine}})$). Low-pressure air agitation removes trapped bubbles for clear ice; a warm-water dip tank releases blocks.
  - **Flake ice machine:** Water sprays on a refrigerated rotating drum; a blade scrapes $1.5$ to $3\text{ mm}$ flakes continuously without a brine tank.
  - **Tube or plate ice maker:** Water freezes on vertical evaporator tubes or plates and harvests by hot-gas defrost.

![[csip-04-block-ice-plant-schematic.webp|420]]
*Indirect brine-tank commercial can (block) ice plant with submerged ammonia evaporator, air agitation, and warm-water dip tank.*

- **Indirect refrigeration system:** Primary refrigerant stays in the machine room to chill a liquid **secondary refrigerant (brine)** pumped to loads. Isolates toxic $\text{NH}_3$, but adds a $5$ to $8,^\circ\text{C}$ approach (lower COP) and pump heat load.
- **Eutectic point:** Unique salt concentration giving the lowest freezing point. Below eutectic, ice freezes out first; above eutectic, solid salt precipitates out first and raises the crystallization temperature.
- **Common brines:** $\text{NaCl}$ (eutectic $23.3\%$, $-21.1,^\circ\text{C}$; food-safe, practical limit $-18,^\circ\text{C}$); $\text{CaCl}_2$ (eutectic $29.9\%$, $-55.0,^\circ\text{C}$; ice tanks, bitter and inedible); propylene glycol (food-safe, viscous when cold, $\approx -50,^\circ\text{C}$ at $60\%$); ethylene glycol (toxic, non-food HVAC). Hold brine freezing point $5$ to $8,^\circ\text{C}$ below evaporator temperature and pH at $7.5$ to $8.5$ with corrosion inhibitors.

![[csip-05-brine-eutectic-phase.webp|420]]
*Freezing-point curves and eutectic limits for $\text{NaCl}$ and $\text{CaCl}_2$ brines.*

## 2. Formulas

### Cold storage load and equipment sizing

![[csip-01-cold-storage-load-paths.webp|420]]
*Cold storage control-volume energy balance showing the six heat-load paths and equipment capacity sizing.*

$$\dot{Q}_{\text{tr}} = U A (t_o - t_i), \qquad U = \left(\frac{1}{h_o} + \sum_j \frac{x_j}{k_j} + \frac{1}{h_i}\right)^{-1}$$

$$Q_{\text{inf,24h}} = V_{\text{room}} N_{\text{ac}} \Delta h_{\text{vol}}, \qquad q_p = 272 - 6,t_i \text{ (W/person)}, \qquad \dot{Q}_{\text{motor}} = \frac{P_{\text{shaft}}}{\eta_m}$$

$$\dot{Q}_{\text{equip}} = \frac{Q_{24\text{h}}(1 + f_{\text{SF}})}{N_{\text{op}} \times 3,600}, \qquad \text{TR} = \frac{\dot{Q}\text{ (kW)}}{3.516}$$

- $U$ in $\text{W/(m}^2\cdot\text{K)}$, $A$ in $\text{m}^2$, $x_j$ in $\text{m}$, $k_j$ in $\text{W/(m}\cdot\text{K)}$, $V_{\text{room}}$ in $\text{m}^3$, $\Delta h_{\text{vol}}$ in $\text{kJ/m}^3$.
- Use $\dot{Q}_{\text{motor}} = P_{\text{shaft}}/\eta_m$ when the motor sits inside the room; use $P_{\text{shaft}}$ only if mounted outside.
- $Q_{24\text{h}}$ in $\text{kJ/day}$, $f_{\text{SF}} = 0.10$ typical, runtime $N_{\text{op}} = 16$ to $18\text{ h/day}$ (coolers) or $18$ to $20\text{ h/day}$ (freezers).
- Board constant: $1\text{ TR} = 3.516\text{ kW} = 211\text{ kJ/min} = 12,000\text{ Btu/h} = 200\text{ Btu/min}$.

### Product freezing, ice plants, and brines

![[csip-03-product-freezing-curve.webp|420]]
*Three-stage temperature versus cumulative heat removed curve for lean beef.*

$$Q_{\text{prod}} = m\left[c_1(t_1 - t_f) + L + c_2(t_f - t_2)\right]$$

$$q_{\text{ice}} = 4.187(t_w - 0) + 335 + 2.093(0 - t_{\text{ice}}) \text{ (kJ/kg)}$$

$$q_{\text{bunker}} = c_{\text{ice}}(0 - t_{\text{ice}}) + L_f + c_w(t_b - 0)$$

$$\dot{Q}_b = \dot{m}_b c_b \Delta t_b = (\rho_b \dot{V}_b) c_b \Delta t_b, \qquad \dot{m}_{\text{ref}} = \frac{\dot{Q}_e}{h_1 - h_4}$$

- Omit $L$ and $c_2$ if $t_2 > t_f$. Siebel estimate: $L \approx 335,w$ ($w =$ water mass fraction).
- Liquid density: $\rho_b = \text{SG} \times 1,000\text{ kg/m}^3 = \text{SG} \times 1.0\text{ kg/L}$.
- US customary brine load: $\dot{Q}_b\text{ (Btu/min)} = (\text{gpm})(8.33)(\text{SG})(c_b)(\Delta t_b)$.
- Ice tonnage: $1\text{ metric ton} = 1,000\text{ kg}$; $1\text{ short ton} = 2,000\text{ lb} = 907.18\text{ kg}$.

>
> [!tip] Quick fact Commercial ice plants require $1.5$ to $2.0\text{ TR}$ per ton of ice per day (never $1.0\text{ TR/ton}$) due to warm makeup water, subcooling below $0,^\circ\text{C}$, and $15\%$ to $25\%$ tank and harvest losses.

## 3. Worked answers

**1. Freezer composite wall $U$ and transmission load** Given: $8 \times 6 \times 3.5\text{ m}$ freezer at $-20,^\circ\text{C}$; ambient $32,^\circ\text{C}$, attic $38,^\circ\text{C}$, ground $24,^\circ\text{C}$; $150\text{ mm}$ concrete ($k=1.4$), $150\text{ mm}$ PUF ($k=0.024$), $15\text{ mm}$ plaster ($k=0.72$); $h_o=22$, $h_i=8\text{ W/(m}^2\cdot\text{K)}$. $$R_{\text{tot}} = \frac{1}{22} + \frac{0.150}{1.4} + \frac{0.150}{0.024} + \frac{0.015}{0.72} + \frac{1}{8} = 6.5484\text{ m}^2\cdot\text{K/W}$$ $$U = \frac{1}{6.5484\text{ m}^2\cdot\text{K/W}} = \boxed{0.1527\text{ W/(m}^2\cdot\text{K)}}$$ $$\dot{Q}_{\text{tr}} = 0.1527\left[(98\text{ m}^2)(52\text{ K}) + (48\text{ m}^2)(58\text{ K}) + (48\text{ m}^2)(44\text{ K})\right] = 1,525.9\text{ W} = \boxed{1.526\text{ kW}}$$

**2. 24-hour cold storage load and 18-hour sizing** Given: $V=90\text{ m}^3$, $A=126\text{ m}^2$, $t_i=2,^\circ\text{C}$, $t_o=32,^\circ\text{C}$, $U=0.24\text{ W/(m}^2\cdot\text{K)}$; $N_{\text{ac}}=12$/day, $\Delta h_{\text{vol}}=82\text{ kJ/m}^3$; $3,000\text{ kg}$ apples ($22 \to 2,^\circ\text{C}$, $c_p=3.65$); $12,000\text{ kg}$ stored ($0.015\text{ W/kg}$); $400\text{ W}$ LEDs ($8\text{ h}$), $2$ workers ($4\text{ h}$, $q_p=260\text{ W}$), $0.75\text{ kW}$ fan inside ($\eta_m=0.80$, $24\text{ h}$); $10\%$ SF, $N_{\text{op}}=18\text{ h/day}$. $$Q_{24\text{h}} = 78,382_{\text{tr}} + 88,560_{\text{inf}} + 219,000_{\text{prod}} + 15,552_{\text{resp}} + 100,008_{\text{int}} = 501,502\text{ kJ/day}$$ $$Q_{\text{design,24h}} = 1.10(501,502\text{ kJ/day}) = 551,652\text{ kJ/day}$$ $$\dot{Q}_{\text{equip}} = \frac{551,652\text{ kJ/day}}{(18\text{ h/day})(3,600\text{ s/h})} = \boxed{8.51\text{ kW}}$$ $$\text{TR} = \frac{8.51\text{ kW}}{3.516\text{ kW/TR}} = \boxed{2.42\text{ TR}}$$

**3. Lean beef freezing and reverse freezing point (Sta. Maria Ex. 11-1; ALCO Ref. 23)** Given: $110\text{ kg}$ beef, $20 \to -18,^\circ\text{C}$, $t_f = -2.2,^\circ\text{C}$, $c_1=3.23$, $c_2=1.68\text{ kJ/(kg}\cdot\text{K)}$, $L=233\text{ kJ/kg}$. $$Q = 110\left[3.23(22.2) + 233 + 1.68(15.8)\right] = 7,887.7 + 25,630.0 + 2,919.8 = \boxed{36,438\text{ kJ}}$$ $$\frac{36,437\text{ kJ}}{110\text{ kg}} = 3.23(20 - t_f) + 233 + 1.68(t_f + 18) = 327.84 - 1.55,t_f$$ $$t_f = \frac{327.84 - 331.245}{1.55} = \boxed{-2.20,^\circ\text{C}}$$

**4. Ice-bunker vegetable cooling (Sta. Maria Ex. 11-3)** Given: $114\text{ kg}$ vegetables ($29 \to 7,^\circ\text{C}$, $c=3.35\text{ kJ/(kg}\cdot\text{K)}$), $30\%$ wall gain; ice at $-4,^\circ\text{C}$ drains at $7,^\circ\text{C}$ ($c_{\text{ice}}=1.9387$, $L_f=335$, $c_w=4.2292$). $$q_{\text{bunker}} = 1.9387(4) + 335 + 4.2292(7) = 372.36\text{ kJ/kg}$$ $$Q_{\text{load}} = 1.30(114\text{ kg})(3.35\text{ kJ/(kg}\cdot\text{K)})(22\text{ K}) = 10,922.3\text{ kJ}$$[^1] $$m_{\text{ice}} = \frac{10,922.3\text{ kJ}}{372.36\text{ kJ/kg}} = \boxed{29.33\text{ kg}}$$

**5. Ice plant coupled to ammonia cycle (Sta. Maria Ex. 2-6)** Given: $5,000\text{ kg}$ ice at $-12,^\circ\text{C}$ from $29,^\circ\text{C}$ water in $20\text{ h}$, $20\%$ losses ($c_{\text{ice}}=2.094$); $\text{NH}_3$: $h_1=1,437.2$, $h_2=1,735$, $h_3=h_4=366.1\text{ kJ/kg}$. $$q_{\text{act}} = 1.20\left[4.187(29) + 335 + 2.094(12)\right] = 577.86\text{ kJ/kg}$$ $$\dot{Q}_e = \frac{(5,000\text{ kg})(577.86\text{ kJ/kg})}{(20\text{ h})(3,600\text{ s/h})} = 40.13\text{ kW}$$ $$\dot{m} = \frac{40.13\text{ kW}}{(1,437.2 - 366.1)\text{ kJ/kg}} = \boxed{0.03747\text{ kg/s}}$$ $$\dot{Q}_c = (0.03747\text{ kg/s})(1,735 - 366.1)\text{ kJ/kg} = \boxed{51.29\text{ kW}}$$ $$W_c = (0.03747\text{ kg/s})(1,735 - 1,437.2)\text{ kJ/kg} = \boxed{11.16\text{ kW}}$$

**6. Beef chilling via salt brine (Capote Ch. 5 Prob. 27)** Given: $250,000\text{ kg}$ beef ($40 \to 5,^\circ\text{C}$ in $18\text{ h}$, $c=3.14\text{ kJ/(kg}\cdot\text{K)}$); brine $0 \to 3,^\circ\text{C}$ ($c_b=3.76\text{ kJ/(kg}\cdot\text{K)}$, $\text{SG}=1.05$). $$\dot{Q}_{\text{beef}} = \frac{(250,000\text{ kg})(3.14\text{ kJ/(kg}\cdot\text{K)})(35\text{ K})}{(18\text{ h})(3,600\text{ s/h})} = 424.00\text{ kW}$$ $$\dot{m}_b = \frac{424.00\text{ kW}}{(3.76\text{ kJ/(kg}\cdot\text{K)})(3\text{ K})} = \boxed{37.59\text{ kg/s}}$$ $$\dot{V}_b = \frac{37.59\text{ kg/s}}{1.05\text{ kg/L}} = \boxed{35.80\text{ L/s}}$$[^2]

## 4. Traps

- **Metric ton vs. short ton:** Metric ton is $1,000\text{ kg}$ (Capote); short ton is $2,000\text{ lb} = 907.18\text{ kg}$ (ALCO). Mixing them shifts loads by $10.2\%$.
- **Assuming $1\text{ ton ice/day} = 1\text{ TR}$:** Real ice plants require $1.5$ to $2.0\text{ TR}$ per ton of ice per day.
- **Dividing 24-hour load by $24\text{ h}$ instead of runtime $N_{\text{op}}$:** Divide $Q_{24\text{h}}(1 + f_{\text{SF}})$ by $N_{\text{op}} \times 3,600$, not $86,400$.
- **Sign slips on negative temperatures:** Write $[-2.2 - (-18)] = +15.8\text{ K}$, not $20.2\text{ K}$.
- **Omitting specific gravity ($\text{SG}$):** Multiply milk or brine volume by $\rho = \text{SG} \times 1,000\text{ kg/m}^3$ (or $\text{SG} \times 1.0\text{ kg/L}$) before multiplying by $c_p$.
- **Stopping at $\text{kg/s}$ instead of $\text{L/s}$:** Because $\text{SG} > 1$, $\dot{V}_b$ in $\text{L/s}$ is slightly smaller numerically than $\dot{m}_b$ in $\text{kg/s}$. Check choice units.
- **Mixing $\text{kcal}$ and $\text{kJ}$:** Specific heats near $0.7$ and $0.3$ are in $\text{kcal/(kg}\cdot\text{K)}$; multiply total $\text{kcal}$ by $4.187\text{ kJ/kcal}$ before dividing by time.
- **Cold-side vapor barrier:** Always install the vapor barrier on the **warm (exterior)** side of cold-room insulation.
- **Over-concentrating brine:** Above the eutectic point ($23.3\%$ $\text{NaCl}$, $29.9\%$ $\text{CaCl}_2$), adding salt raises the crystallization temperature and precipitates solid salt.
- **$\text{CaCl}_2$ in direct-contact food chilling:** $\text{CaCl}_2$ is bitter and inedible; use $\text{NaCl}$ brine or propylene glycol for food contact.
- **Dropping fan motor efficiency:** For a fan motor inside the cold room, heat gain is $P_{\text{shaft}}/\eta_m$, not $P_{\text{shaft}}$.
- **Dropping meltwater warming in ice bunkers:** Ice at $-4,^\circ\text{C}$ draining at $7,^\circ\text{C}$ absorbs three terms: ice warming, latent melting ($335\text{ kJ/kg}$), and meltwater warming.

[^1]: Sta. Maria (p. 183) prints `10,992 kJ` on the multiplication line but uses `10,922 kJ` on the next line to obtain $29.33\text{ kg}$.

[^2]: Capote & Mandawe (p. V-47) asks for $\text{L/s}$ but stops at $\dot{m}_b = 37.59\text{ kg/s}$ and prints `37.59 kg/s` as choice `a`.
