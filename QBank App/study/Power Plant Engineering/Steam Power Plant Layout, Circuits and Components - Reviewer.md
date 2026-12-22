---
type: reviewer
area: Power and Industrial Plant Engineering
subject: Power Plant Design with Renewable Energy
topic: "Boilers & steam generators"
drill: ppe-steam-cycles-alco
board-subject: PIPE
tags:
  - power-plant-engineering
  - boilers-and-steam-generators
  - steam-cycles
  - reviewer
---

# Steam Power Plant Layout, Circuits and Components - Reviewer

> [!abstract] What this lesson asks for
> - Trace the five-stage energy conversion chain and the four main plant circuits in equipment order.
> - Identify each major component and heat-recovery unit, its function, and its main types.
> - Compute overall station efficiency, heat rate, daily coal rate, condenser heat load, and cooling-water flow.
> - Calculate generator synchronous speed and pole count, condenser efficiency, and cooling tower range and approach.
> - Solve board-style Rankine, reheat (ideal and actual), single-open-heater regenerative, and cogeneration cycles.

Full treatment, derivations, and complete worked steps: [[Steam Power Plant Layout, Circuits and Components]].

## 1. Terms

- **Steam (thermal) power plant:** Station using pressurized steam on a modified Rankine cycle (superheat, reheat, regeneration) to convert fuel chemical energy into electricity or process steam.
- **Energy conversion chain:** Fuel chemical energy $\to$ furnace heat $\to$ boiler steam enthalpy $\to$ turbine shaft work $\to$ generator electrical energy.
- **Four main circuits:**
  - **Coal and ash:** Yard/bunkers $\to$ feeders $\to$ pulverizers $\to$ furnace burners; bottom ash drops to the ash hopper and fly ash is caught by electrostatic precipitators (ESPs).
  - **Air and flue gas (draught):** Air: FD fan $\to$ air preheater $\to$ furnace. Flue gas: furnace $\to$ superheater/reheater $\to$ economizer $\to$ air preheater $\to$ ESP $\to$ ID fan $\to$ chimney.[^1]
  - **Feedwater and steam:** Hot well $\to$ condensate extraction pump $\to$ LP heaters $\to$ deaerator $\to$ boiler feed pump $\to$ HP heaters $\to$ economizer $\to$ drum $\to$ superheater $\to$ HP turbine $\to$ reheater $\to$ IP/LP turbines $\to$ condenser.
  - **Cooling water:** Pump $\to$ condenser tubes $\to$ cooling tower (closed loop) or river/sea (once-through).

![[9.2-06-four-circuit-layout.webp|420]]
*Four-circuit layout of a steam power plant: coal and ash, air and flue gas, feedwater and steam, and cooling water. Agulan L2.0, slide 30.*

- **Boiler (steam generator):** Transfers combustion heat to water to generate high-pressure steam. **Fire-tube** units pass hot gas inside tubes in a large shell (low pressure, industrial heating); **water-tube** units pass water inside small tubes (high pressure, all modern utility plants).
- **Subcritical vs. supercritical boiler:** Subcritical units operate below $22.06\text{ MPa}$ with boiling and a steam drum. Supercritical units operate above $22.06\text{ MPa}$ with no phase change, so they are once-through and have no drum.[^2]

![[9.2-18-subcritical-vs-supercritical-ts.webp|420]]
*Subcritical cycle across the vapor dome versus supercritical cycle above 22.06 MPa and 374.1 °C. Mallare Deck 2, slide 11.*

- **Superheater and reheater:** Tube banks in the hottest gas path. The superheater heats saturated drum steam above $T_{\text{sat}}$; the reheater reheats HP-turbine exhaust before the IP/LP stages to limit exhaust moisture.

![[9.2-33-superheater-and-reheater-ts.webp|420]]
*Superheater and reheater placement on the T-s cycle and along the boiler flue-gas path.*

- **Steam turbine:** Expands steam through nozzles and blades. **Impulse** stages drop pressure only in fixed nozzles; **reaction** stages drop pressure across both fixed and moving blades.
- **Generator cooling:** Air (small units), hydrogen (medium/large; $1/14$ air density lowers windage loss, $7\times$ thermal conductivity), or water-cooled stator with hydrogen rotor (largest units).
- **Condenser:** Holds sub-atmospheric turbine exhaust pressure (first purpose: more turbine work) and recovers pure condensate (second purpose). **Surface** condensers separate steam and cooling water across tubes (standard); **jet** condensers mix them directly.
- **Cooling tower:** Cools warm condenser water by partial evaporation over fill. **Natural draught** uses a hyperbolic chimney (high capital, zero fan power); **mechanical draught** uses forced or induced fans.
- **Condensate pump vs. boiler feed pump (BFP):** The condensate extraction pump lifts water from the hot well through LP heaters to the deaerator; the multistage centrifugal BFP (motor- or turbine-driven) boosts water from the elevated deaerator tank through HP heaters to boiler pressure.
- **Draught system:** Natural (chimney, negative furnace pressure), forced (FD fan, positive), induced (ID fan, negative), and **balanced draught** (FD + ID fans holding the furnace at $-1$ to $-5\text{ mm H}_2\text{O}$ so flame and CO cannot leak out).
- **Heat-recovery equipment:**

| Equipment | Heated fluid | Heat source | Key types / rule |
| :---- | :---- | :---- | :---- |
| Economizer | Feedwater | Flue gas | Bare tube (coal) or finned tube (clean gas); $+6\ ^\circ\text{C}$ gives $\approx +1\%$ boiler efficiency |
| Air preheater | Combustion air | Flue gas | Recuperative or rotary regenerative (Ljungstrom); $+20\ ^\circ\text{C}$ gives $\approx +1\%$ boiler efficiency; cold end stays above 120 to 150 °C acid dew point |
| Deaerator | Feedwater | Bled steam | Spray or tray type; open FWH venting dissolved $\text{O}_2$ and $\text{CO}_2$ ahead of the BFP |
| Feedwater heaters | Feedwater | Bled steam | Open (direct contact, pump after each) or closed (shell-and-tube, one BFP serves several stages) |

![[9.2-34-open-vs-closed-feedwater-heater.webp|420]]
*Open (direct-contact) versus closed (shell-and-tube) feedwater heater arrangements.*

- **Plant tradeoffs:** Cheap coal, continuous base-load output, and process-steam supply; offset by emissions, long start-up, 30 to 40 % overall efficiency, and heavy cooling-water demand ($\approx 36\text{ kg/s}$ per MW).

## 2. Formulas

**Overall efficiency, heat rate, and fuel flow**

$$\eta_o=\frac{P_e}{\dot m_f\text{HV}}=\eta_b\eta_{\text{cycle}}\eta_m\eta_g, \qquad \text{HR}=\frac{3600}{\eta_o}, \qquad \dot m_f=\frac{P_e}{\eta_o\text{HV}}, \qquad \frac{\dot m_f}{P_e}=\frac{\text{HR}}{\text{HV}}$$

- Units: $P_e$ in kW, $\dot m_f$ in kg/s, $\text{HV}$ in kJ/kg, $\text{HR}$ in kJ/kWh ($1\text{ kWh}=3600\text{ kJ}=3412\text{ Btu}$). Multiply kg/s by $86.4$ for t/day.

**Condenser, cooling tower, and generator**

$$\dot Q_A=\eta_b\dot m_f\text{HV}, \qquad \dot Q_R=\dot Q_A-P_e=\dot m_{cw}c_p(T_{cw,\text{out}}-T_{cw,\text{in}})$$

$$\eta_{\text{cond}}=\frac{T_{cw,\text{out}}-T_{cw,\text{in}}}{T_{\text{sat}}-T_{cw,\text{in}}}, \qquad \text{Range}=T_{\text{hot}}-T_{\text{cold}}, \qquad \text{Approach}=T_{\text{cold}}-T_{wb}, \qquad N=\frac{120f}{p}$$

- Units: $c_p=4.187\text{ kJ/(kg}\cdot{}^\circ\text{C)}$, temperatures in °C, $N$ in rpm, $f=60\text{ Hz}$ (Philippines), $p$ even integer.

**Steam cycles (Rankine, reheat, regenerative, cogeneration)**

![[9.2-14-feedwater-steam-circuit-and-ts.webp|420]]
*Feedwater and steam circuit and T-s diagram for a steam power cycle. Mallare Deck 2, slide 8.*

$$x_2=\frac{s_1-s_f}{s_{fg}}, \qquad h_2=h_f+x_2h_{fg}, \qquad w_p=v_f(P_{\text{high}}-P_{\text{low}}), \qquad h_{2a}=h_1-\eta_T(h_1-h_{2s})$$

- **Rankine:** $\eta=(w_T-w_p)/q_A$. **Reheat:** $w_T=(h_1-h_{2a})+(h_3-h_{4a})$, $q_A=(h_1-h_6)+(h_3-h_{2a})$.
- **Single open FWH:** $m=(h_6-h_5)/(h_2-h_5)$, $w_T=(h_1-h_2)+(1-m)(h_2-h_3)$, $w_p=(1-m)(h_5-h_4)+(h_7-h_6)$, $q_A=h_1-h_7$.
- **Cogeneration:** $\eta_{\text{cog}}=(w_T+q_{\text{process}})/q_{\text{fuel}}$, with $q_{\text{fuel}}=(h_1-h_4)/\eta_b$.
- Units: $h$ in kJ/kg, $s$ in $\text{kJ/(kg}\cdot\text{K)}$, $v_f$ in $\text{m}^3/\text{kg}$, $P$ in kPa so $w_p$ is in kJ/kg.

## 3. Worked answers

**1. Overall efficiency, heat rate, and 400 MW cooling-water flow (Worked Examples 1 to 3)** Part A: $\eta_b=0.88$, $\eta_{\text{cycle}}=0.42$, $\eta_m=0.98$, $\eta_g=0.98$, $\text{HV}=25{,}000\text{ kJ/kg}$. $\eta_o=(0.88)(0.42)(0.98)(0.98)=0.35496=\boxed{35.50\%}$ $\text{HR}=(3600\text{ kJ/kWh})/0.35496=\boxed{10{,}142\text{ kJ/kWh}}$ $\dot m_f/P_e=(10{,}142\text{ kJ/kWh})/(25{,}000\text{ kJ/kg})=\boxed{0.406\text{ kg/kWh}}$

Part B: $P_e=400{,}000\text{ kW}$, $\eta_o=0.35$, $\eta_b=0.88$, $\text{HV}=20{,}000\text{ kJ/kg}$, $\Delta T_{cw}=10\ ^\circ\text{C}$. $\dot Q_f=(400{,}000\text{ kW})/0.35=1{,}142{,}857\text{ kW}$ $\dot m_f=(1{,}142{,}857\text{ kJ/s})/(20{,}000\text{ kJ/kg})=57.143\text{ kg/s}$ $m_{f,\text{day}}=(57.143\text{ kg/s})(86.4\text{ t}\cdot\text{s/(kg}\cdot\text{day)})=\boxed{4937\text{ t/day}}$ $\dot Q_R=(0.88)(1{,}142{,}857\text{ kW})-400{,}000\text{ kW}=605{,}714\text{ kW}=\boxed{605.7\text{ MW}}$ $\dot m_{cw}=(605{,}714\text{ kJ/s})/[(4.187\text{ kJ/(kg}\cdot{}^\circ\text{C)})(10\ ^\circ\text{C})]=\boxed{14{,}467\text{ kg/s}}$

**2. Generator speed and cooling-tower shift (Worked Examples 4 and 5)** Given: $f=60\text{ Hz}$ (2-pole, 4-pole, 300 rpm hydro); condenser $10\text{ kPa}$ ($T_{\text{sat}}=45.81\ ^\circ\text{C}$), $T_{cw,\text{in}}=30\ ^\circ\text{C}$, $T_{cw,\text{out}}=38\ ^\circ\text{C}$, $T_{wb}=26\ ^\circ\text{C}$; then $T_{wb}\to 29\ ^\circ\text{C}$ at constant approach, load, flow, and $\eta_{\text{cond}}$. $N_2=120(60\text{ Hz})/2=\boxed{3600\text{ rpm}}$ $N_4=120(60\text{ Hz})/4=\boxed{1800\text{ rpm}}$ $p=120(60\text{ Hz})/(300\text{ rpm})=\boxed{24\text{ poles}}$ $\text{Range}=38\ ^\circ\text{C}-30\ ^\circ\text{C}=\boxed{8\ ^\circ\text{C}}$ $\text{Approach}=30\ ^\circ\text{C}-26\ ^\circ\text{C}=\boxed{4\ ^\circ\text{C}}$ $\eta_{\text{cond}}=(38-30)/(45.81-30)=\boxed{50.60\%}$ $T_{cw,\text{in},2}=29\ ^\circ\text{C}+4\ ^\circ\text{C}=33\ ^\circ\text{C}$ $T_{\text{sat},2}=33\ ^\circ\text{C}+(8\ ^\circ\text{C})/0.5060=48.81\ ^\circ\text{C}$ Table A-4 ($9.5953\text{ kPa}$ at $45\ ^\circ\text{C}$, $12.352\text{ kPa}$ at $50\ ^\circ\text{C}$): $P_{\text{sat},2}=9.5953+0.762(2.7567)=\boxed{11.70\text{ kPa}}$

**3. Ideal Rankine cycle with pump work (ALCO Nos. 2 and 4)** Given: $4.10\text{ MPa}$, $440\ ^\circ\text{C}$ ($h_1=3305.7\text{ kJ/kg}$, $s_1=6.8911\text{ kJ/(kg}\cdot\text{K)}$) to $0.105\text{ MPa}$ ($s_f=1.3181$, $s_{fg}=6.0249$, $h_f=423.24$, $h_{fg}=2254.4$, $v_f=0.0010443\text{ m}^3/\text{kg}$). $x_2=(6.8911-1.3181)/6.0249=0.9250$ $h_2=423.24+0.9250(2254.4)=2508.55\text{ kJ/kg}$ $w_p=(0.0010443\text{ m}^3/\text{kg})(4100-105)\text{ kPa}=\boxed{4.172\text{ kJ/kg}}$ $h_4=423.24+4.172=427.41\text{ kJ/kg}$ $\eta=[(3305.7-2508.55)-4.172]/(3305.7-427.41)=792.98/2878.29=\boxed{27.55\%}$

**4. Actual reheat cycle with 75 % stage efficiency (ALCO No. 13)** Given: $13{,}850\text{ kPa}$, $540\ ^\circ\text{C}$ ($h_1=3434.1$, $h_{2s}=2974.91$ at $2800\text{ kPa}$); reheat $2800\text{ kPa}$, $540\ ^\circ\text{C}$ ($h_3=3548.5$, $s_3=7.3810$); condenser $3.4\text{ kPa}$ ($s_f=0.384$, $s_{fg}=8.1488$, $h_f=109.84$, $h_{fg}=2439.5$, $v_f=0.0010032$); $\eta_T=0.75$ per stage. $x_{4s}=(7.3810-0.384)/8.1488=0.8587$ $h_{4s}=109.84+0.8587(2439.5)=2204.53\text{ kJ/kg}$ $h_{2a}=3434.1-0.75(3434.1-2974.91)=3089.71\text{ kJ/kg}$ $h_{4a}=3548.5-0.75(3548.5-2204.53)=2540.52\text{ kJ/kg}$ $w_p=0.0010032(13{,}850-3.4)=13.89\text{ kJ/kg}$ $h_6=109.84+13.89=123.73\text{ kJ/kg}$ $w_T=(3434.1-3089.71)+(3548.5-2540.52)=1352.37\text{ kJ/kg}$ $q_A=(3434.1-123.73)+(3548.5-3089.71)=3769.16\text{ kJ/kg}$ $\eta=(1352.37-13.89)/3769.16=\boxed{35.51\%}$[^3]

**5. Ideal regenerative cycle with one open FWH (ALCO No. 14)** Given: $5.4\text{ MPa}$, $600\ ^\circ\text{C}$ ($h_1=3663.3$, $s_1=7.2206$); bleed $0.6\text{ MPa}$ ($h_2=2977.78$, $h_6=670.56$, $v_6=0.0011006$); condenser $31\ ^\circ\text{C}$ ($4.496\text{ kPa}$, $s_f=0.4507$, $s_{fg}=7.9822$, $h_f=129.97$, $h_{fg}=2428.1$, $v_f=0.0010046$). $x_3=(7.2206-0.4507)/7.9822=0.8481$ $h_3=129.97+0.8481(2428.1)=2189.30\text{ kJ/kg}$ $h_5=129.97+0.0010046(600-4.496)=130.57\text{ kJ/kg}$ $h_7=670.56+0.0011006(5400-600)=675.84\text{ kJ/kg}$ $m=(670.56-130.57)/(2977.78-130.57)=0.1897$ $w_T=(3663.3-2977.78)+(1-0.1897)(2977.78-2189.30)=1324.46\text{ kJ/kg}$ $w_p=(1-0.1897)(0.60)+5.28=5.77\text{ kJ/kg}$ $q_A=3663.3-675.84=2987.46\text{ kJ/kg}$ $\eta=(1324.46-5.77)/2987.46=\boxed{44.14\%}$

## 4. Traps

1. **Two different feedwater pumps:** The condensate extraction pump lifts water from the hot well to the deaerator; the boiler feed pump delivers water from the deaerator to the boiler.
2. **Three efficiencies, two denominators:** Cycle efficiency divides by steam heat input, boiler efficiency divides by boiler fuel energy, and only overall efficiency $\eta_o$ divides by station fuel energy and gives $\text{HR}=3600/\eta_o$. Multiply series efficiencies; never average them.
3. **Heat-exchanger pairing:** Economizer heats feedwater with flue gas; air preheater heats combustion air with flue gas; feedwater heaters heat feedwater with bled steam; superheater heats drum steam; reheater reheats HP exhaust.
4. **Supercritical boilers have no drum:** Above $22.06\text{ MPa}$ there is no boiling interface to separate.
5. **Approach uses wet-bulb temperature:** $\text{Approach}=T_{\text{cold}}-T_{wb}$, never dry-bulb. Constant $\eta_{\text{cond}}$ does not mean constant vacuum: higher $T_{wb}$ raises $T_{\text{cold}}$ and raises condenser pressure.
6. **Reheat heat uses actual HP exit $h_{2a}$:** With stage efficiency $\eta_T$, compute $h_{2a}=h_1-\eta_T(h_1-h_{2s})$ before taking $q_{\text{reheat}}=h_3-h_{2a}$.
7. **Isentropic quality cannot exceed 1:** If $(s_1-s_f)/s_{fg}>1$, the steam is superheated; read $h$ from the superheat table.
8. **Mixed units and tons:** Convert MPa to kPa before $w_p=v_f\Delta P$, convert $\text{kcal/kg}$ with $4.187\text{ kJ/kcal}$, and check whether a board item uses metric tons ($1000\text{ kg}$, ALCO No. 6) or short tons ($907\text{ kg}$, ALCO No. 8).
9. **Bleed-cycle mass fractions:** In a single-open-FWH cycle, the condenser and LP turbine carry $(1-m)$ while the boiler and BFP carry $1$.

[^1]: Agulan L2.0 slide 30 places the dust collector ahead of the economizer (hot-side precipitator). Modern pulverized-coal units normally place the ESP after the air preheater and ahead of the ID fan (Agulan L2.0 PS, p. 14).

[^2]: Mallare Deck 2 slide 11 says supercritical water "flashes directly to steam." No flashing or phase change occurs above 22.06 MPa; properties vary continuously across the pseudo-critical region.

[^3]: ALCO Steam Cycles No. 13 prints 34.46 % because it computes reheat heat from isentropic $h_{2s}$ ($q_A=3883.97\text{ kJ/kg}$) instead of actual $h_{2a}$.
