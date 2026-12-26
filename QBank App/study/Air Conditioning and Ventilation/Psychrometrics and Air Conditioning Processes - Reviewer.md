---
type: reviewer
area: "Power and Industrial Plant Engineering"
subject: "Air-conditioning and Ventilation Systems"
topic: "Psychrometrics"
drill: acv-psychrometrics-and-air-conditioning
board-subject: PIPE
tags:
  - air-conditioning-and-ventilation
  - reviewer
  - psychrometrics
  - cooling-tower
---

# Psychrometrics and Air Conditioning Processes - Reviewer

> [!abstract] What this lesson asks for
> - Compute moist-air properties ($P_v$, $w$, $\text{RH}$, $t_{\text{dp}}$, $v$, $h$, $\mu$) at any barometric pressure.
> - Identify the eight basic psychrometric processes and their chart directions.
> - Separate sensible and latent loads, compute $\text{SHF}$, and solve supply airflow or room temperature.
> - Solve adiabatic mixing, room cooling capacity ($\text{TR}$), and ventilation load ($Q_v$).
> - Compute single-row and multi-row coil bypass factor ($\text{BF}$) using apparatus dew point ($\text{ADP}$).
> - Calculate cooling tower range, approach, efficiency, water flow, air flow, and make-up percentage.
> - Solve dryer solid and moisture balances (wet vs. dry basis) and fan capacity.

Full treatment, derivations, and worked steps: [[Psychrometrics and Air Conditioning Processes]].

## 1. Terms

- **Moist air:** Binary mixture of dry air and water vapor. **Saturated air** condenses vapor on any temperature drop; **unsaturated air** holds superheated vapor.
- **Humidity ratio ($w$):** Mass of vapor per mass of dry air ($\text{kg/kg}$ dry air). All properties ($w$, $v$, $h$) use $1\text{ kg}$ dry air as the basis because dry-air mass stays constant across processes.
- **Relative humidity ($\text{RH}$):** Ratio of actual vapor pressure $P_v$ to saturation pressure $P_{\text{sat}}$ at dry-bulb temperature $t_{\text{db}}$.
- **Dew point ($t_{\text{dp}}$):** Saturation temperature at $P_v$, where constant-pressure cooling first condenses moisture.
- **Wet-bulb depression:** $t_{\text{db}}-t_{\text{wb}}$. At saturation ($100\%\text{ RH}$), $t_{\text{db}}=t_{\text{wb}}=t_{\text{dp}}$.
- **Degree of saturation ($\mu$):** Ratio $w/w_{\text{sat}}$ at the same $t_{\text{db}}$ and total pressure.
- **Psychrometric chart:** Plots $w$ (vertical) against $t_{\text{db}}$ (horizontal), bounded top left by the saturation curve, with lines of constant $\text{RH}$, $t_{\text{wb}}$, $h$, and $v$.

![[ac-01-psychro-processes.png|420]]
*Eight basic psychrometric processes from start state O on a simplified chart (Capote Ch. 6, p. VI-4).*

| Process | Direction | Constant quantity |
| :---- | :---- | :---- |
| Sensible heating | Right | $w$, $t_{\text{dp}}$ ($\text{RH}$ falls) |
| Sensible cooling | Left | $w$ until saturation ($\text{RH}$ rises) |
| Humidifying | Up | $t_{\text{db}}$ (approximate) |
| Dehumidifying | Down | $t_{\text{db}}$ (approximate) |
| Heating & humidifying | Up-right | None |
| Cooling & dehumidifying | Down-left | None |
| Cooling & humidifying | Up-left | $t_{\text{wb}}$ (evaporative cooling) |
| Heating & dehumidifying | Down-right | Near constant $h$ (chemical dehumidifier) |

- **Sensible heat factor ($\text{SHF}$ or $\text{SHR}$):** Ratio of sensible to total load. High $\text{SHF}$ (near $1$) means dry cooling (office); low $\text{SHF}$ means heavy latent load (theater, kitchen). $\text{SHF}$ fixes the room ratio line slope.
- **Adiabatic mixing:** Blending two streams in an insulated plenum. Mass, $h$, and $w$ balances are exact; the mixed point lies on the straight line between states, nearer the heavier stream.

![[ac-03-adiabatic-mixing.png|420]]
*Adiabatic mixing plenum and lever-rule mixing point on the chart (Capote Ch. 6, p. VI-5).*

- **Ventilation load ($Q_v$):** Coil load caused solely by conditioning outside air from outdoor state $3$ to supply state $1$.

![[ac-05-room-outside-air.png|420]]
*Room cooling loop with $20\%$ outside air and $80\%$ recirculated air entering the coil (ALCO No. 22).*

- **Apparatus dew point ($\text{ADP}$) and bypass factor ($\text{BF}$):** $\text{ADP}$ is the idealized uniform coil surface temperature (mean coil temperature) on the saturation curve. $\text{BF}$ is the untouched air fraction; **contact factor** is $1-\text{BF}$. Commercial coils run near $10\%\text{ BF}$; residential coils run near $35\%$.

![[ac-02-coil-bypass.png|420]]
*Cooling and dehumidifying coil process line pointing to the apparatus dew point (ADP).*

- **Cooling tower:** Cools hot condenser or jacket water ($t_3$) to cold water ($t_4$) by evaporating a small fraction into air entering at $t_{\text{wb1}}$. **Range** $=t_3-t_4$; **approach** $=t_4-t_{\text{wb1}}$ (always positive).

![[ac-04-cooling-tower.png|420]]
*Cooling tower flows and temperature scale for range and approach (Capote Ch. 6, pp. VI-6 to VI-7).*

- **Dryer moisture terms:** **Bone-dry weight** is dry solid mass after complete drying. **Regain** (dry basis) is moisture over bone-dry weight (can exceed $100\%$). **Moisture content** (wet basis) is moisture over gross weight (below $100\%$). Dryer types: rotary (copra, sand, wood chips), tower (palay, grain), hearth (copra, coal), centrifugal (salt, sugar), tray (grain, leaves), and infrared (painted articles).

## 2. Formulas

### Moist-air properties

$P_t,P_a,P_v,P_{\text{sat}}$ in $\text{kPa}$; $T$ in $\text{K}$; $R_a=0.287\text{ kJ/(kg}\cdot\text{K)}$; $t$ in ${}^\circ\text{C}$; $h_g$ in $\text{kJ/kg}$.

$$P_t=P_a+P_v \qquad w=0.622\frac{P_v}{P_t-P_v} \qquad P_v=\frac{P_t w}{0.622+w}$$

$$\text{RH}=\frac{P_v}{P_{\text{sat}}(t_{\text{db}})} \qquad v=\frac{R_a T}{P_t-P_v} \qquad \rho=\frac{1}{v} \qquad \mu=\frac{w}{w_{\text{sat}}}$$

$$h=1.0t+wh_g \quad (\text{board}) \qquad h=1.006t+w(2501+1.86t) \quad (\text{ASHRAE})$$

> [!tip] Quick fact The constant $0.622$ is the water-to-air molar mass ratio ($18/29$). Board and ASHRAE enthalpies agree within $0.3\%$ at room conditions.

### Room load, mixing, and coil bypass

$m_s,m_r,m_o$ in $\text{kg/s}$ dry air; $h$ in $\text{kJ/kg}$; $Q$ in $\text{kW}$; $c_p=1.0\text{ kJ/(kg}\cdot\text{K)}$ (board) or $1.005$ to $1.0062$; $h_v\approx 2442\text{ kJ/kg}$; $1\text{ TR}=3.516\text{ kW}$.

$$Q_s=m_s c_p(t_2-t_1) \qquad Q_L=m_s(w_2-w_1)h_v \qquad Q_T=Q_s+Q_L=m_s(h_2-h_1)$$

$$\text{SHF}=\frac{Q_s}{Q_s+Q_L} \qquad \dot{m}_{\text{cond}}=m_s(w_1-w_2) \qquad \dot{V}=m_s v_1$$

$$m_1+m_2=m_3 \qquad m_1 h_1+m_2 h_2=m_3 h_3 \qquad m_1 w_1+m_2 w_2=m_3 w_3$$

Constant-$c_p$ approximation: $m_1 t_1+m_2 t_2=m_3 t_3$. Room with $m_r=m_s-m_o$ mixed before coil (state $4$):

$$Q_{\text{coil}}=m_s(h_4-h_1) \qquad Q_v=m_o(h_3-h_1)$$

Bypass factor for $1$ row and $n$ identical rows (temperatures in ${}^\circ\text{C}$ or ${}^\circ\text{F}$):

$$\text{BF}=\frac{t_2-t_{\text{ADP}}}{t_1-t_{\text{ADP}}}=\frac{t_m-t_{\text{out}}}{t_m-t_{\text{in}}} \qquad \text{BF}_n=(\text{BF}_1)^n$$

### Cooling tower and dryers

$t_3$ hot water in, $t_4$ cold water out, $t_{\text{wb1}}$ entering wet bulb; $c_{pw}=4.187\text{ kJ/(kg}\cdot\text{K)}$; $m_a$ dry air flow; $m_5$ make-up water.

$$\text{Range}=t_3-t_4 \qquad \text{Approach}=t_4-t_{\text{wb1}} \qquad e=\frac{t_3-t_4}{t_3-t_{\text{wb1}}}=\frac{\text{Range}}{\text{Range}+\text{Approach}}$$

$$m_a(h_2-h_1)=m_w c_{pw}(t_3-t_4) \qquad m_5=m_a(w_2-w_1)$$

Dryer balances (wet feed $m_4$, dried product $m_5$, heated air $w_2$, exhaust $w_3$):

$$\text{Dry solid in}=\text{Dry solid out} \qquad m_4-m_5=m_a(w_3-w_2) \qquad \dot{V}_{\text{fan}}=m_a v$$

## 3. Worked answers

**1. Humidity ratio and enthalpy (ALCO Nos. 31, 34).** (a) Given $t=30\ {}^\circ\text{C}$, $\text{RH}=70\%$, $P_t=100\text{ kPa}$, $P_{\text{sat}}=4.246\text{ kPa}$. Find $w$. $$P_v=0.70(4.246\text{ kPa})=2.972\text{ kPa}$$ $$w=0.622\frac{2.972\text{ kPa}}{100\text{ kPa}-2.972\text{ kPa}}=\boxed{0.0191\text{ kg/kg}}$$ *(ALCO No. 31 prints $0.01879$ using $101.325\text{ kPa}$ instead of the stated $100\text{ kPa}$; both round to $0.019$.)*

(b) Given $t=35\ {}^\circ\text{C}$, $\text{RH}=60\%$, $P_t=102\text{ kPa}$, $P_{\text{sat}}=5.628\text{ kPa}$, $h_g=2565.3\text{ kJ/kg}$. Find $h$. $$P_v=0.60(5.628\text{ kPa})=3.377\text{ kPa}$$ $$w=0.622\frac{3.377\text{ kPa}}{102\text{ kPa}-3.377\text{ kPa}}=0.0213\text{ kg/kg}$$ $$h=1.0(35)+0.0213(2565.3)=\boxed{89.6\text{ kJ/kg}}$$

**2. Sensible load and SHF (ALCO Nos. 24, 7).** (a) Room $25\ {}^\circ\text{C}$; supply $5\text{ m}^3\text{/s}$ at $15\ {}^\circ\text{C}$, $100\text{ kPa}$. Find $Q_s$. $$m_s=\frac{(100\text{ kPa})(5\text{ m}^3\text{/s})}{(0.287\text{ kJ/(kg}\cdot\text{K)})(288\text{ K})}=6.049\text{ kg/s}$$ $$Q_s=(6.049\text{ kg/s})(1.005\text{ kJ/(kg}\cdot\text{K)})(25-15)\text{ K}=\boxed{60.8\text{ kW}}$$ *(ALCO No. 24 writes $c_p=1.003$ yet prints $60.80\text{ kW}$, which matches $c_p=1.005$.)*

(b) $Q_s=120\text{ kW}$, $Q_L=47\text{ kW}$. Find $\text{SHF}$. $$\text{SHF}=\frac{120\text{ kW}}{120\text{ kW}+47\text{ kW}}=\boxed{0.7186\ (71.86\%)}$$

**3. Adiabatic mixing (ALCO No. 5).** $8\text{ kg/s}$ recirculated ($53\text{ kJ/kg}$) + $2\text{ kg/s}$ outside ($90\text{ kJ/kg}$); supply $42\text{ kJ/kg}$. Find $Q$. $$h_{\text{mix}}=\frac{(8\text{ kg/s})(53\text{ kJ/kg})+(2\text{ kg/s})(90\text{ kJ/kg})}{10\text{ kg/s}}=60.4\text{ kJ/kg}$$ $$Q=(10\text{ kg/s})(60.4-42)\text{ kJ/kg}=\boxed{184\text{ kW}}$$

**4. Room with 20% outside air (ALCO No. 22).** Hall $26\ {}^\circ\text{C}$ ($h_2=53\text{ kJ/kg}$), supply $15\ {}^\circ\text{C}$, $Q_s=150\text{ kW}$, $Q_L=51.3\text{ kW}$, $20\%$ outside air ($h_3=86.5\text{ kJ/kg}$). Find capacity ($\text{TR}$) and $Q_v$. $$m_s=\frac{150\text{ kW}}{(1.0\text{ kJ/(kg}\cdot\text{K)})(26-15)\text{ K}}=13.636\text{ kg/s}$$ $$h_1=53\text{ kJ/kg}-\frac{150\text{ kW}+51.3\text{ kW}}{13.636\text{ kg/s}}=38.24\text{ kJ/kg}$$ $$m_o=0.20(13.636\text{ kg/s})=2.727\text{ kg/s}, \quad m_r=10.909\text{ kg/s}$$ $$h_4=\frac{2.727(86.5)+10.909(53)}{13.636}=59.70\text{ kJ/kg}$$ $$Q=(13.636\text{ kg/s})(59.70-38.24)\text{ kJ/kg}=292.6\text{ kW}=\frac{292.6\text{ kW}}{3.516\text{ kW/TR}}=\boxed{83.2\text{ TR}}$$ $$Q_v=(2.727\text{ kg/s})(86.5-38.24)\text{ kJ/kg}=\boxed{131.6\text{ kW}}$$

**5. Coil bypass factor.** Air in $60\ {}^\circ\text{F}$, out $80\ {}^\circ\text{F}$, mean coil $130\ {}^\circ\text{F}$; also $4$ rows at $\text{BF}_1=1/3$. $$\text{BF}=\frac{130\ {}^\circ\text{F}-80\ {}^\circ\text{F}}{130\ {}^\circ\text{F}-60\ {}^\circ\text{F}}=\boxed{0.714} \qquad \text{BF}_4=\left(\frac{1}{3}\right)^4=\boxed{0.0123}$$

**6. Cooling tower efficiency and make-up (ALCO Nos. 11, 20).** (a) Approach $10\ {}^\circ\text{C}$, $e=60\%$, $t_4=37\ {}^\circ\text{C}$. Find $t_3$. $$t_{\text{wb1}}=37\ {}^\circ\text{C}-10\ {}^\circ\text{C}=27\ {}^\circ\text{C}$$ $$0.60=\frac{t_3-37}{t_3-27}\implies t_3=\frac{37-0.60(27)}{0.40}=\boxed{52\ {}^\circ\text{C}}$$

(b) $250{,}000\text{ kg/h}$ water cooled $35\ {}^\circ\text{C}$ to $17.5\ {}^\circ\text{C}$; air $h_1=23.0$, $w_1=0.0032$ to $h_2=89.0\text{ kJ/kg}$, $w_2=0.0232$. Find $\%$ make-up. $$m_a=\frac{(250{,}000\text{ kg/h})(4.187\text{ kJ/(kg}\cdot\text{K)})(35-17.5)\text{ K}}{(89.0-23.0)\text{ kJ/kg}}=277{,}547\text{ kg/h}$$ $$m_5=(277{,}547\text{ kg/h})(0.0232-0.0032)=5{,}551\text{ kg/h}$$ $$\%\text{ make-up}=\frac{5{,}551\text{ kg/h}}{250{,}000\text{ kg/h}}\times 100\%=\boxed{2.22\%}$$

**7. Dryer balance and fan capacity (ALCO Nos. 25, 26, 27).** (a) Copra enters at $60\%$ water ($40\%$ solid), leaves at $5\%$ water ($95\%$ solid). Per $1\text{ lb}$ original feed: $$0.95x=0.40\text{ lb}\implies x=0.421\text{ lb final}$$ $$\text{Per lb original}=1-0.421=\boxed{0.579\text{ lb}} \qquad \text{Per lb final}=\frac{0.579}{0.421}=\boxed{1.375\text{ lb}}$$

(b) $1{,}000\text{ kg/h}$ feed enters at $3\text{ kg/kg}$ dry solid, leaves at $0.10\text{ kg/kg}$. Air enters at $w_2=0.016$, leaves saturated at $60\ {}^\circ\text{C}$, $101.325\text{ kPa}$ ($P_{\text{sat}}=19.94\text{ kPa}$). Find fan flow. $$m_{\text{solid}}=\frac{1{,}000\text{ kg/h}}{1+3}=250\text{ kg/h}, \quad m_{\text{moist}}=(3-0.10)(250\text{ kg/h})=725\text{ kg/h}$$ $$w_3=0.622\frac{19.94}{101.325-19.94}=0.1524\text{ kg/kg}, \quad m_a=\frac{725\text{ kg/h}}{0.1524-0.016}=5{,}315\text{ kg/h}$$ $$P_{v2}=\frac{101.325(0.016)}{0.622+0.016}=2.541\text{ kPa}, \quad v_2=\frac{0.287(333.15\text{ K})}{101.325-2.541}=0.968\text{ m}^3\text{/kg}$$ $$\dot{V}_{\text{fan}}=\frac{5{,}315\text{ kg/h}}{60\text{ min/h}}(0.968\text{ m}^3\text{/kg})=85.75\text{ m}^3\text{/min}\approx\boxed{86\text{ m}^3\text{/min}}$$

## 4. Traps

- **Barometric pressure:** Use the exact total pressure stated ($100$, $101$, $101.2$, or $101.325\text{ kPa}$); do not default to $101.325\text{ kPa}$.
- **Dew point uses $P_v$, not $P_{\text{sat}}$:** Always compute $P_v=\text{RH}\times P_{\text{sat}}(t_{\text{db}})$ before finding $t_{\text{dp}}$.
- **Ton of refrigeration:** Use $1\text{ TR}=3.516\text{ kW}$ ($12{,}000\text{ Btu/h}$ at $1\text{ Btu}=1.055\text{ kJ}$), never $3.5\text{ kW}$.
- **Air $c_p$ convention:** Board keys use $1.0\text{ kJ/(kg}\cdot\text{K)}$; Capote uses $1.0062$; ASHRAE uses $1.006$; some keys use $1.005$. Choices absorb this $0.6\%$ spread.
- **Outside-air basis:** "$20\%$ of room supply" gives $m_o=0.20m_s$, while "$25\%$ of recirculated air" gives $m_o=0.25m_r$ ($m_o+4m_o=m_s$).
- **Multi-row bypass factor:** Rows multiply exponentially, $\text{BF}_n=(\text{BF}_1)^n$. Eight rows at $\text{BF}_1=0.8$ give $0.8^8=0.168$, not $0.80$.
- **Cooling tower efficiency and approach:** Tower "efficiency" is $\text{Range}/(\text{Range}+\text{Approach})$. Approach always uses the **entering-air wet bulb** ($t_4-t_{\text{wb1}}$), never dry bulb. Capote p. VI-6 misprints $t_4$ as "cool water entering"; $t_4$ is the cold water leaving the tower.
- **Chart wet-bulb drift:** Chart readings for $32\ {}^\circ\text{C}$, $70\%\text{ RH}$ range from $27.35$ to $27.5\ {}^\circ\text{C}$ (exact $27.32\ {}^\circ\text{C}$). Keep supplied chart digits; choices absorb third-digit drift.
- **Dryer basis:** Separate wet basis (moisture over gross feed) from dry basis (regain, moisture per kg dry solid), and verify whether the answer is per unit of **original wet feed** or **final dried product**.
