---
type: drill-set
generated: drill_to_md
drill: acv-psychrometrics-and-air-conditioning
area: Power and Industrial Plant Engineering (PIPE)
subject: Air Conditioning and Ventilation
semester: 4th Year - 1st Semester
topic: "Psychrometrics and Air Conditioning Processes"
companion: "[[Psychrometrics and Air Conditioning Processes - Reviewer]]"
tags:
  - drill
---
# Psychrometrics and Air Conditioning Processes - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Psychrometrics and Air Conditioning Processes - Reviewer]].

## Formulas from memory

> [!question]- PSY1F1. Dalton's law of partial pressures for moist air
> $$P_t = P_a + P_v$$ where $P_t$ is total barometric pressure, $P_a$ is partial pressure of dry air, and $P_v$ is partial pressure of water vapor (all in kPa).

> [!question]- PSY1F2. Humidity ratio $w$ in terms of vapor pressure $P_v$ and total pressure $P_t$
> $$w = 0.622\,\frac{P_v}{P_t - P_v}$$ in kg vapor per kg dry air (0.622 is the molecular mass ratio $18/29$).

> [!question]- PSY1F3. Vapor partial pressure $P_v$ solved from humidity ratio $w$ and total pressure $P_t$
> $$P_v = \frac{P_t\,w}{0.622 + w}$$ in the same pressure units as $P_t$ (kPa).

> [!question]- PSY1F4. Relative humidity $\mathrm{RH}$ and degree of saturation $\mu$
> $$\mathrm{RH} = \frac{P_v}{P_{sat}} \qquad \mu = \frac{w}{w_{sat}}$$ where $P_{sat}$ and $w_{sat}$ are evaluated at the dry-bulb temperature $t_{db}$.

> [!question]- PSY1F5. Specific volume $v$ of moist air per kg of dry air
> $$v = \frac{R_a T}{P_a} = \frac{R_a T}{P_t - P_v}$$ with $R_a = 0.287\text{ kJ/(kg}\cdot\text{K)}$, $T$ in K, and pressures in kPa (gives $\text{m}^3/\text{kg dry air}$).

> [!question]- PSY1F6. Specific enthalpy $h$ of moist air (board exam convention and ASHRAE form)
> Board convention: $$h = 1.0\,t + w\,h_g$$ ASHRAE form: $$h = 1.006\,t + w(2501 + 1.86\,t)$$ in kJ/kg dry air, with $t$ in $^{\circ}\text{C}$ and $h_g$ at $t_{db}$.

> [!question]- PSY1F7. Room sensible heat $Q_s$, latent heat $Q_L$, total heat $Q_T$, and Sensible Heat Factor ($\mathrm{SHF}$)
> $$Q_s = m_s c_p (t_2 - t_1), \quad Q_L = m_s (w_2 - w_1) h_v, \quad Q_T = Q_s + Q_L = m_s(h_2 - h_1), \quad \mathrm{SHF} = \frac{Q_s}{Q_s + Q_L}$$ with $h_v \approx 2442\text{ kJ/kg}$ and $c_p \approx 1.0$ to $1.0062\text{ kJ/(kg}\cdot\text{K)}$.

> [!question]- PSY1F8. Adiabatic mixing balances for two moist-air streams (1 and 2) forming stream 3
> $$m_1 + m_2 = m_3, \qquad m_1 h_1 + m_2 h_2 = m_3 h_3, \qquad m_1 w_1 + m_2 w_2 = m_3 w_3$$ plus the close dry-bulb approximation $m_1 t_1 + m_2 t_2 \approx m_3 t_3$.

> [!question]- PSY1F9. Air-conditioning coil capacity, moisture removed, ventilation load $Q_v$, and ton of refrigeration
> $$Q = m_s(h_4 - h_1), \quad \dot{m}_w = m_s(w_4 - w_1), \quad Q_v = m_o(h_3 - h_1), \quad 1\text{ TR} = 3.516\text{ kW}$$ (12,000 Btu/h at 1 Btu = 1.055 kJ).

> [!question]- PSY1F10. Coil bypass factor ($\mathrm{BF}$), contact factor, and $n$-row bypass factor
> $$\mathrm{BF} = \frac{t_2 - t_{ADP}}{t_1 - t_{ADP}}, \qquad \text{Contact factor} = 1 - \mathrm{BF}, \qquad \mathrm{BF}_n = (\mathrm{BF}_1)^n$$ where $t_1$ is on-coil, $t_2$ is off-coil, and $t_{ADP}$ is apparatus dew point (mean coil temperature).

> [!question]- PSY1F11. Cooling tower range, approach, and efficiency $e$
> $$\text{Range} = t_3 - t_4, \qquad \text{Approach} = t_4 - t_{wb1}, \qquad e = \frac{t_3 - t_4}{t_3 - t_{wb1}} = \frac{\text{Range}}{\text{Range} + \text{Approach}}$$ where $t_3$ is hot water in, $t_4$ is cold water out, and $t_{wb1}$ is entering-air wet bulb.

> [!question]- PSY1F12. Cooling tower heat balance, make-up water balance, and dryer moisture balance
> Tower heat: $$m_a(h_2 - h_1) = m_w c_p (t_3 - t_4)$$ ($c_p = 4.187\text{ kJ/(kg}\cdot\text{K)}$). Tower make-up: $$m_5 = m_a(w_2 - w_1)$$ Dryer moisture removed: $$m_4 - m_5 = m_a(w_3 - w_2)$$ with bone-dry solid mass conserved.


## Problems with fresh numbers

### PSY1P1

Moist air is at 25 °C dry-bulb and 60% relative humidity at a barometric pressure of 100 kPa. At 25 °C, the saturation pressure is $P_{sat} = 3.169$ kPa and saturated-vapor enthalpy is $h_g = 2,546.8$ kJ/kg. Use the board convention $h = 1.0\,t + w\,h_g$.

> [!question]- Part 1. Find the vapor partial pressure $P_v$ in kPa and the humidity ratio $w$ in kg vapor/kg dry air.
> **Hint**
>
> $P_v = \mathrm{RH}\,P_{sat}$ and $w = 0.622\,P_v/(P - P_v)$.
>
> **Work**
>
> $P_v = (60/100)(3.169) = 1.901\text{ kPa}$; $w = 0.622(1.901)/(100 - 1.901) = 0.0121\text{ kg/kg}$.
>
> **Answer:** $Pv = 1.901$ kPa; $w = 0.01206$ kg/kg

> [!question]- Part 2. Find the specific enthalpy $h$ of the moist air in kJ/kg dry air.
> **Hint**
>
> $h = 1.0\,t + w\,h_g$.
>
> **Work**
>
> $h = 25 + (0.0121)(2,546.8) = 55.70\text{ kJ/kg}$.
>
> **Answer:** $h = 55.70$ kJ/kg

### PSY1P2

A room is maintained at 25 °C db. Supply air enters at 4.5 $\text{m}^3/\text{s}$ and 12 °C db at a barometric pressure of 101 kPa. The room also has a latent heat load of 24 kW. Take $R_a = 0.287$ kJ/(kg·K), $T = t + 273$, and $c_p = 1.005$ kJ/(kg·K).

> [!question]- Part 1. Find the sensible heat absorbed $Q_s$ in kW.
> **Hint**
>
> Find mass flow $m = P\dot{V}/(R_a T_1)$, then $Q_s = m c_p (t_2 - t_1)$.
>
> **Work**
>
> $m = (101)(4.5)/(0.287 \times 285) = 5.557\text{ kg/s}$; $Q_s = (5.557)(1.005)(25 - 12) = 72.60\text{ kW}$.
>
> **Answer:** $Qs = 72.60$ kW

> [!question]- Part 2. Find the Sensible Heat Factor (SHF) in percent.
> **Hint**
>
> $\mathrm{SHF} = Q_s/(Q_s + Q_L) \times 100\%$.
>
> **Work**
>
> $\mathrm{SHF} = 100 \times 72.60/(72.60 + 24) = 75.15\%$.
>
> **Answer:** $SHF = 75.15$ %

### PSY1P3

In an air-handling unit, 16 kg/s of recirculated air at 23 °C db ($h_r = 48$ kJ/kg) mixes adiabatically with 1.5 kg/s of outside air at 36 °C db ($h_o = 90$ kJ/kg) before entering the cooling coil. Conditioned air leaves the coil at $h_s = 38$ kJ/kg.

> [!question]- Part 1. Find the mixed-air dry-bulb temperature $t_{mix}$ in °C and mixed enthalpy $h_{mix}$ in kJ/kg.
> **Hint**
>
> Use mass-weighted averages: $t_{mix} = (m_r t_r + m_o t_o)/m_s$ and $h_{mix} = (m_r h_r + m_o h_o)/m_s$.
>
> **Work**
>
> $m_s = 16 + 1.5 = 17.5\text{ kg/s}$; $t_{mix} = (16 \times 23 + 1.5 \times 36)/17.5 = 24.11\text{ }^\circ\text{C}$; $h_{mix} = (16 \times 48 + 1.5 \times 90)/17.5 = 51.60\text{ kJ/kg}$.
>
> **Answer:** $tmix = 24.11$ °C; $hmix = 51.60$ kJ/kg

> [!question]- Part 2. Find the required conditioner cooling capacity $Q$ in kW.
> **Hint**
>
> $Q = m_s(h_{mix} - h_s)$.
>
> **Work**
>
> $Q = (17.5)(51.60 - 38) = 238.00\text{ kW}$.
>
> **Answer:** $Q = 238.00$ kW

### PSY1P4

An assembly hall is held at 25 °C db ($h_2 = 54$ kJ/kg) and supplied with air at 13 °C db. The room has a sensible load of 160 kW and a latent load of 50 kW. Outside air at $h_3 = 86$ kJ/kg makes up 15% by mass of the total supply air, with the balance recirculated from the room. Use $c_p = 1.0$ kJ/(kg·K) and $1\text{ TR} = 3.516\text{ kW}$.

> [!question]- Part 1. Find the supply air mass flow $m_s$ in kg/s and the supply enthalpy $h_1$ in kJ/kg.
> **Hint**
>
> Find $m_s = Q_s/[1.0(t_2 - t_1)]$, then $h_1 = h_2 - (Q_s + Q_L)/m_s$.
>
> **Work**
>
> $m_s = 160/(25 - 13) = 13.333\text{ kg/s}$; $h_1 = 54 - 210/13.333 = 38.25\text{ kJ/kg}$.
>
> **Answer:** $ms = 13.333$ kg/s; $h1 = 38.25$ kJ/kg

> [!question]- Part 2. Find the refrigeration capacity in TR and the ventilation load $Q_v$ in kW.
> **Hint**
>
> $h_4 = (m_o h_3 + m_r h_2)/m_s$, $Q = m_s(h_4 - h_1)/3.516$, and $Q_v = m_o(h_3 - h_1)$.
>
> **Work**
>
> $m_o = (15/100)(13.333) = 2.000\text{ kg/s}$; $h_4 = 58.80\text{ kJ/kg}$; $Q = (13.333)(58.80 - 38.25)/3.516 = 77.93\text{ TR}$; $Q_v = (2.000)(86 - 38.25) = 95.50\text{ kW}$.
>
> **Answer:** $Q = 77.93$ TR; $Qv = 95.50$ kW

### PSY1P5

Air enters a single-row cooling coil at 28 °C db and leaves at 23 °C db. The apparatus dew point (mean coil surface temperature) is 9 °C.

> [!question]- Part 1. Find the single-row bypass factor $\mathrm{BF}_1$ and contact factor $\mathrm{CF}_1$.
> **Hint**
>
> $\mathrm{BF}_1 = (t_2 - t_{ADP})/(t_1 - t_{ADP})$ and $\mathrm{CF}_1 = 1 - \mathrm{BF}_1$.
>
> **Work**
>
> $\mathrm{BF}_1 = (23 - 9)/(28 - 9) = 0.737$; $\mathrm{CF}_1 = 1 - 0.737 = 0.263$.
>
> **Answer:** $BF1 = 0.7368$; $CF1 = 0.2632$

> [!question]- Part 2. If 5 identical rows are placed in series, find the overall bypass factor $\mathrm{BF}_n$.
> **Hint**
>
> $\mathrm{BF}_n = (\mathrm{BF}_1)^n$.
>
> **Work**
>
> $\mathrm{BF}_n = (0.737)^5 = 0.2172$.
>
> **Answer:** $BFn = 0.2172$

### PSY1P6

A cooling tower with 65% efficiency cools hot condenser water entering at 55 °C when the entering-air wet-bulb temperature is 23 °C. The condenser rejects 1000 kW to the circulating water ($c_p = 4.187$ kJ/(kg·K)).

> [!question]- Part 1. Find the cold water leaving temperature $t_4$ in °C and the approach in °C.
> **Hint**
>
> $\text{Range} = e(t_3 - t_{wb1})$, $t_4 = t_3 - \text{Range}$, and $\text{Approach} = t_4 - t_{wb1}$.
>
> **Work**
>
> $\text{Range} = (65/100)(55 - 23) = 20.80\text{ }^\circ\text{C}$; $t_4 = 55 - 20.80 = 34.20\text{ }^\circ\text{C}$; $\text{Approach} = 34.20 - 23 = 11.20\text{ }^\circ\text{C}$.
>
> **Answer:** $t4 = 34.20$ °C; $Approach = 11.20$ °C

> [!question]- Part 2. Find the required circulating water mass flow rate $m_w$ in kg/s.
> **Hint**
>
> $Q = m_w c_p (t_3 - t_4)$ with $c_p = 4.187$ kJ/(kg·K).
>
> **Work**
>
> $m_w = 1000/(4.187 \times 20.80) = 11.48\text{ kg/s}$.
>
> **Answer:** $mw = 11.48$ kg/s

### PSY1P7

A cooling tower cools 120000 kg/h of water from 38 °C to 18 °C ($c_p = 4.187$ kJ/(kg·K)). Air enters at $h_1 = 34$ kJ/kg, $w_1 = 0.0040$ kg/kg and leaves at $h_2 = 92$ kJ/kg, $w_2 = 0.0280$ kg/kg.

> [!question]- Part 1. Find the required dry-air mass flow rate $m_a$ in kg/h.
> **Hint**
>
> Equate water heat lost and air heat gained: $m_w c_p (t_3 - t_4) = m_a(h_2 - h_1)$.
>
> **Work**
>
> $m_a = (120000)(4.187)(38 - 18)/(92 - 34) = 173,255.2\text{ kg/h}$.
>
> **Answer:** $ma = 173,255.2$ kg/h

> [!question]- Part 2. Find the make-up water flow $m_5$ in kg/h and the percent of water flow lost as make-up.
> **Hint**
>
> $m_5 = m_a(w_2 - w_1)$ and $\%\text{ make-up} = 100\,m_5/m_w$.
>
> **Work**
>
> $m_5 = (173,255.2)(0.0280 - 0.0040) = 4,158.1\text{ kg/h}$; $\%\text{ make-up} = 100(4,158.1)/120000 = 3.47\%$.
>
> **Answer:** $m5 = 4,158.1$ kg/h; $Make-up = 3.465$ %

### PSY1P8

Wet copra enters a dryer at 1500 kg/h with 70% moisture content (wet basis) and leaves with 10% moisture content (wet basis). Drying air enters the chamber at $w_2 = 0.020$ kg/kg and exhausts at $w_3 = 0.100$ kg/kg.

> [!question]- Part 1. Find the water removed per kg of original wet feed and per kg of final dried product.
> **Hint**
>
> Keep dry solid constant: per 1 kg feed, final product $x = (1 - \mathrm{mc}_1)/(1 - \mathrm{mc}_2)$, water removed $= 1 - x$, and per kg final $= (1 - x)/x$.
>
> **Work**
>
> Dry solid per kg feed $= 0.30$ kg; final product $x = 0.30/(1 - 10/100) = 0.333$ kg; water per kg original $= 1 - 0.333 = 0.667$ kg/kg; water per kg final $= 0.667/0.333 = 2.000$ kg/kg.
>
> **Answer:** $Per original = 0.6667$ kg/kg; $Per final = 2.000$ kg/kg

> [!question]- Part 2. Find the required dry-air mass flow rate $m_a$ in kg/h.
> **Hint**
>
> Total moisture removed is $m_f \times (1 - x)$, then $m_a = m_w/(w_3 - w_2)$.
>
> **Work**
>
> $m_w = (1500)(0.667) = 1,000.0\text{ kg/h}$; $m_a = 1,000.0/(0.100 - 0.020) = 12,500.0\text{ kg/h}$.
>
> **Answer:** $ma = 12,500.0$ kg/h


## Terms

> [!question]- PSY1T1. Moist air, saturated air, and unsaturated air
> Moist air is a binary mixture of dry air and water vapor. Saturated air holds saturated vapor so any temperature drop condenses moisture; unsaturated air holds superheated vapor.

> [!question]- PSY1T2. Humidity ratio ($w$)
> The mass of water vapor per unit mass of dry air in a moist-air mixture (kg vapor/kg dry air).

> [!question]- PSY1T3. Relative humidity ($\mathrm{RH}$)
> The ratio of the actual partial pressure of water vapor $P_v$ to the saturation pressure $P_{sat}$ at the same dry-bulb temperature.

> [!question]- PSY1T4. Dew-point temperature ($t_{dp}$)
> The saturation temperature corresponding to the actual vapor partial pressure $P_v$, where moisture begins to condense upon constant-pressure cooling.

> [!question]- PSY1T5. Wet-bulb depression
> The difference between dry-bulb and wet-bulb temperatures ($t_{db} - t_{wb}$). It drops to zero at saturation, where $t_{db} = t_{wb} = t_{dp}$.

> [!question]- PSY1T6. Sensible Heat Factor ($\mathrm{SHF}$) and room ratio line
> $\mathrm{SHF}$ is the ratio of sensible heat load to total heat load, $Q_s/(Q_s + Q_L)$. A fixed room $\mathrm{SHF}$ sets the slope of the room ratio line on the psychrometric chart, on which the supply state must lie.

> [!question]- PSY1T7. Apparatus Dew Point ($\mathrm{ADP}$) and Bypass Factor ($\mathrm{BF}$)
> ADP is the idealized uniform surface temperature (mean coil temperature) of a cooling coil on the saturation line; BF is the fraction of air passing through the coil untouched.

> [!question]- PSY1T8. Cooling tower Range and Approach
> Range is the water temperature drop across the tower ($t_3 - t_4$). Approach is how close the leaving cold water gets to the entering-air wet bulb ($t_4 - t_{wb1}$), always positive in practice.

> [!question]- PSY1T9. Cooling tower make-up water
> The fresh water added to replace water evaporated into the airstream ($m_5 = m_3 - m_4 = m_a(w_2 - w_1)$), typically 1% to 3% of the circulating water flow.

> [!question]- PSY1T10. Bone-dry weight, Regain, and Moisture content (in dryers)
> Bone-dry weight is the constant solid mass after complete drying. Regain is moisture over bone-dry weight (dry basis, can exceed 100%); moisture content is moisture over gross weight (wet basis, always below 100%).


## Theory check

> [!question]- PSY1C1. Why does relative humidity rise during sensible cooling even though humidity ratio $w$ does not change?
> Vapor partial pressure $P_v$ stays fixed because $w$ is constant, while saturation pressure $P_{sat}$ falls as dry-bulb temperature drops, so $\mathrm{RH} = P_v/P_{sat}$ rises until it hits 100% at the dew point.

> [!question]- PSY1C2. On a psychrometric chart, which direction does each process move: sensible heating, cooling and dehumidifying, evaporative cooling (cooling and humidifying), and chemical dehumidification (heating and dehumidifying)?
> Sensible heating moves right (constant $w$); cooling and dehumidifying moves down and left; evaporative cooling moves up and left (near constant wet bulb); chemical dehumidification moves down and right.

> [!question]- PSY1C3. In an adiabatic mixing plenum, which balances are exact and why is the dry-bulb temperature balance only approximate?
> Dry-air mass, energy ($h$), and moisture ($w$) balances are exact. The dry-bulb temperature average is approximate because the specific heat $c_p$ of moist air varies slightly with humidity ratio $w$.

> [!question]- PSY1C4. How does a high SHF (near 1) compare to a low SHF in real buildings?
> A high SHF indicates a mostly dry sensible cooling job such as an office, whereas a low SHF indicates a large latent moisture load such as a theater or kitchen.

> [!question]- PSY1C5. What is the trap between '20% of extracted/supply air is outside air' and 'outside air is 25% of recirculated air'?
> They use different mass bases: 20% of supply air means $m_o = 0.20\,m_s$, whereas 25% of recirculated air means $m_o = 0.25\,m_r$, so $m_s = m_o + 4 m_o = 5 m_o$ (also 20% of supply).

> [!question]- PSY1C6. How does adding identical rows to a cooling coil change its bypass factor, and how do commercial and residential BF values compare?
> Each row multiplies the bypass fraction, so $n$ rows give $\mathrm{BF}_n = (\mathrm{BF}_1)^n$, lowering BF and improving coil contact. Large commercial coils run about 10% BF, while residential units run about 35%.

> [!question]- PSY1C7. Why can a cooling tower cool water below the entering air's dry-bulb temperature, but never below its wet-bulb temperature?
> Evaporative cooling drives the water temperature toward the entering air's wet-bulb temperature, not the dry bulb. Because approach ($t_4 - t_{wb1}$) is always positive in practice, tower efficiency stays below 100%.

> [!question]- PSY1C8. In dryer calculations, why is water removed per kg of final dried product larger than water removed per kg of original wet feed?
> The final dried product weighs less than the original wet feed (only the bone-dry solid plus small residual moisture remains), so dividing the same removed water mass by the smaller final product mass gives a larger ratio.
