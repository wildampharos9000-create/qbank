---
type: drill-set
generated: drill_to_md
drill: ppe-chimney-alco
area: Power and Industrial Plant Engineering (PIPE)
subject: Power Plant Design with Renewable Energy
semester: 4th Year - 1st Semester
topic: "Draft Systems and Chimneys (Agulan, Capote & ALCO)"
companion: "[[Draft Systems and Chimneys]]"
tags:
  - drill
---
# Draft Systems and Chimneys - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Draft Systems and Chimneys]].

## Formulas from memory

> [!question]- CHF1. Air and gas density
> $\rho = P/(RT)$, $P$ in kPa, $T$ in K, $R_{air} = 0.287$

> [!question]- CHF2. Draft head in kg/m² (mm of water)
> $h_w = H(\rho_a - \rho_g)$

> [!question]- CHF3. Draft head in kPa
> $\Delta P = 0.00981\,H(\rho_a - \rho_g)$

> [!question]- CHF4. Height for a given draft
> $H = h_w/(\rho_a - \rho_g)$ with $h_w$ in kg/m²

> [!question]- CHF5. Draft as a column of gas, theoretical velocity
> $h_g = h_w/\rho_g$; $V_t = \sqrt{2g\,h_g}$

> [!question]- CHF6. Chimney diameter
> $D = \sqrt{4\dot V/(\pi V)}$, $\dot V = \dot m_g R T/P$

> [!question]- CHF7. Gas mass with ash
> $\dot m_g = \dot m_a + \dot m_f - \dot m_{ash}$

> [!question]- CHF8. Units of draft
> 1 cm of water = 10 kg/m² = 0.0981 kPa

> [!question]- CHF9. Mean molecular weight, by mass and by volume
> by mass $1/M = \sum w_i/M_i$; by volume $M = \sum y_i M_i$

> [!question]- CHF10. Required and theoretical draft with friction fraction f
> theoretical = required$/(1 - f)$

> [!question]- CHF11. Altitude scaling for stack height and diameter (constant temperatures and velocity)
> $H_2 = H_1(P_1/P_2)$; $D_2 = D_1\sqrt{P_1/P_2}$

> [!question]- CHF12. Draft fan power and exit velocity (SI units)
> $P_{\text{fan}} = Q\,\Delta P_t / \eta_{\text{fan}}$, $\Delta P_t = \rho_w g(h_s + h_v)$; $V = \sqrt{2\Delta P_v/\rho}$

> [!question]- CHF13. Air horsepower in Capote gravitational units
> $\text{HP} = Q\,\Delta P / 450$ (metric hp, $Q$ in m³/min, $\Delta P$ in cm H₂O)

> [!question]- CHF14. Available draft per 30 m of chimney height
> $D_{30} = k(\rho_a - \rho_g) - 0.007578\,\rho_g\sqrt{V^5/Q_g}$ cm H₂O ($k = 2.7$ brick, $2.4$ steel)


## Problems with fresh numbers

### CHA1

The gas entering a chimney has a mass flow of 40000 kg/h at 25 °C and 101.325 kPa ($R$ = 0.287 kJ/kg·K). The actual gas velocity is 7.5 m/s.

> [!question]- Part 1. Find the volume flow of gas.
> **Hint**
>
> $PV = mRT$
>
> **Work**
>
> $\dot V = 9.38$ m³/s
>
> **Answer:** $V = 9.379$ m³/s

> [!question]- Part 2. Find the chimney diameter.
> **Hint**
>
> $D = \sqrt{4\dot V/(\pi v)}$
>
> **Work**
>
> $D = 1.262$ m
>
> **Answer:** $D = 1.262$ m

### CHA2

A boiler burns 2500 kg/h of coal with 15.5 kg of air per kg of coal at 101.325 kPa. 0.15 of the coal leaves as ash. The flue gas has $M$ = 30 and temperature 260 °C; the allowable velocity is 8 m/s.

> [!question]- Part 1. Find the mass flow of flue gas.
> **Hint**
>
> air + fuel − ash
>
> **Work**
>
> $\dot m_g = 40,875$ kg/h
>
> **Answer:** $m_g = 40,875$ kg/h

> [!question]- Part 2. Find the chimney diameter.
> **Hint**
>
> $R = 8.314/M$; $\dot V = \dot m_g RT/P$
>
> **Work**
>
> $\dot V = 16.55$ m³/s; $D = 1.623$ m
>
> **Answer:** $D = 1.623$ m

### CHA3

Ambient air is at 96.53 kPa and 25 °C. Flue gas of $R_g$ = 0.275 kJ/kg·K at a mean 180 °C flows at 4 kg/s. The driving pressure is 0.2 kPa; the actual velocity is 0.5 of the theoretical.

> [!question]- Part 1. Find the stack height.
> **Hint**
>
> $H = \Delta P/[0.00981(\rho_a - \rho_g)]$
>
> **Work**
>
> $\rho_a = 1.129$; $\rho_g = 0.775$; $H = 57.6$ m
>
> **Answer:** $H = 57.63$ m

> [!question]- Part 2. Find the theoretical and actual velocities.
> **Hint**
>
> $V_t = \sqrt{2g\,h_g}$, $h_g = \Delta P/(0.00981\rho_g)$
>
> **Work**
>
> $h_g = 26.31$ m of gas; $V_t = 22.72$; $V_a = 11.36$ m/s
>
> **Answer:** $V_t = 22.72$ m/s; $V_a = 11.36$ m/s

> [!question]- Part 3. Find the stack diameter.
> **Hint**
>
> $\dot V = \dot m/\rho_g$
>
> **Work**
>
> $\dot V = 5.162$ m³/s; $D = 0.761$ m
>
> **Answer:** $D = 0.7606$ m

### CHA4

The draft loss through an economizer and air heater is 25 cm of water. The stack gases are at 250 °C, the air at 26 °C and 101.3 kPa; the gas constant is that of air.

> [!question]- Part 1. Find the draft in kg/m².
> **Hint**
>
> 1 cm of water = 10 kg/m²
>
> **Work**
>
> $h_w = 250.0$ kg/m²
>
> **Answer:** $h_w = 250.0$ kg/m²

> [!question]- Part 2. Find the stack height needed with no fan.
> **Hint**
>
> $H = h_w/(\rho_a - \rho_g)$
>
> **Work**
>
> $\rho_a = 1.180$; $\rho_g = 0.675$; $H = 494.5$ m
>
> **Answer:** $H = 494.5$ m

### CHA5

The actual draft required for a furnace is 6.239 cm of water. Friction in the stack takes 0.15 of the theoretical draft. Flue gas averages 170 °C with $M$ = 30; the air is at 30 °C and 101.325 kPa.

> [!question]- Part 1. Find the theoretical draft in cm of water.
> **Hint**
>
> required = theoretical × (1 − f)
>
> **Work**
>
> $h_w = 7.340$ cm
>
> **Answer:** $h_w = 7.340$ cm

> [!question]- Part 2. Find the required stack height.
> **Hint**
>
> $H = 10h_w/(\rho_a - \rho_g)$
>
> **Work**
>
> $\rho_a = 1.165$; $\rho_g = 0.825$; $H = 216.0$ m
>
> **Answer:** $H = 216.0$ m

### CHA6

A theoretical draft of 2.5 cm of gauge fluid of density 1000 kg/m³ is needed at the base of a chimney. The outside air is at 28 °C and the flue gas in the chimney at 220 °C (flue gas taken as air, 101.325 kPa).

> [!question]- Part 1. Find the draft in kg/m².
> **Hint**
>
> column height × fluid density
>
> **Work**
>
> $h_w = 25.00$ kg/m²
>
> **Answer:** $h_w = 25.00$ kg/m²

> [!question]- Part 2. Find the chimney height.
> **Hint**
>
> $H = h_w/(\rho_a - \rho_g)$
>
> **Work**
>
> $\rho_a = 1.173$; $\rho_g = 0.716$; $H = 54.7$ m
>
> **Answer:** $H = 54.73$ m

### CHA7

A boiler stack must supply 3 cm of water draft at sea level (101.325 kPa, air at 15.5 °C). Flue gas enters at 45.36 kg/s with sea-level density 0.75 kg/m³ and design velocity 8 m/s. The plant is also evaluated at an altitude where the barometer reads 90 kPa (same temperatures and velocity).

> [!question]- Part 1. Find the stack height and diameter at sea level.
> **Hint**
>
> $H_1 = h_w/(\rho_a - \rho_g)$; $D_1 = \sqrt{4Q_1/(\pi V)}$
>
> **Work**
>
> $\rho_a = 1.2231$ kg/m³; $H_1 = 63.4$ m; $D_1 = 3.10$ m
>
> **Answer:** $H_1 = 63.41$ m; $D_1 = 3.103$ m

> [!question]- Part 2. Find the required stack height and diameter at altitude.
> **Hint**
>
> $H_2 = H_1(P_1/P_2)$; $D_2 = D_1\sqrt{P_1/P_2}$
>
> **Work**
>
> $P_2/P_1 = 0.8882$; $H_2 = 71.4$ m; $D_2 = 3.29$ m
>
> **Answer:** $H_2 = 71.39$ m; $D_2 = 3.292$ m

### CHA8

A forced draft fan handles air at 101.325 kPa and 30 °C under a static head of 165 mm H₂O and a velocity head of 12 mm H₂O. Shaft power input is 60 kW at a fan efficiency of 0.65 (local $g = 9.67$ m/s²).

> [!question]- Part 1. Find the volume flow of air handled by the fan.
> **Hint**
>
> $\Delta P_t = \rho_w g(h_s + h_v)$; $Q = \eta P_{\text{in}}/\Delta P_t$
>
> **Work**
>
> $\Delta P_t = 1,711.6$ Pa; $Q = 22.79$ m³/s
>
> **Answer:** $Q = 22.79$ m³/s

> [!question]- Part 2. Find the discharge air velocity (initial velocity negligible).
> **Hint**
>
> $\Delta P_v = \rho_w g h_v = \frac{1}{2}\rho V^2$
>
> **Work**
>
> $\rho = 1.1646$ kg/m³; $V = 14.12$ m/s
>
> **Answer:** $V = 14.12$ m/s

### CHA9

A chimney ($k = 2.4$) operates at 101.325 kPa with ambient air at 32 °C and flue gas at 300 °C ($R_a = R_g = 0.287$ kJ/kg·K). The gas velocity is 8.5 m/s and volume flow is 10 m³/s.

> [!question]- Part 1. Find the available draft per 30 m of chimney height using Capote's formula.
> **Hint**
>
> $D_{30} = k(\rho_a - \rho_g) - 0.007578\,\rho_g\sqrt{V^5/Q_g}$
>
> **Work**
>
> Draft term $= 1.298$ cm; friction $= 0.311$ cm; $D_{30} = 0.99$ cm H₂O
>
> **Answer:** $D_30 = 0.9874$ cm H₂O


## Terms

> [!question]- CHT1. Draft
> The pressure difference that moves air and flue gas through the boiler.

> [!question]- CHT2. Theoretical draft
> The draft of the full chimney height, before friction.

> [!question]- CHT3. Actual velocity
> 30 to 50 % of the theoretical; ALCO No. 6 takes 40 %.

> [!question]- CHT4. Gravimetric analysis
> Analysis by mass.

> [!question]- CHT5. Gauge fluid
> The liquid of a draft gauge; the draft is height times its density.

> [!question]- CHT6. Chimney and stack
> Chimney: brick or concrete. Stack: steel.

> [!question]- CHT7. Forced, induced, balanced draft
> Furnace above, below, slightly below atmospheric.

> [!question]- CHT8. Breeching and baffles
> Breeching is the duct connecting the boiler gas outlet to the chimney; baffles direct hot flue gas across the water tubes.

> [!question]- CHT9. Required draft versus available draft
> Required draft is the pressure needed to overcome all system resistances; available draft is what the chimney and fans can produce.

> [!question]- CHT10. Three types of flue gas cleaning equipment in Capote & Mandawe
> Gravitational separators (settling chambers), inertial separators (baffle, louvre, cyclone) and electrical precipitators (ESP).


## Theory check

> [!question]- CHQ1. Why does a plant with an economizer need a fan?
> The cooler gas gives less buoyancy and the equipment adds resistance (ALCO No. 7 needs about 550 m without one).

> [!question]- CHQ2. Which barometric pressure for an altitude plant?
> The one given in the stem, for both densities.

> [!question]- CHQ3. What happens to the ash in the gas mass?
> It is left behind; subtract it from the fuel.

> [!question]- CHQ4. What temperature for the gas density when entering and leaving values are given?
> The mean.

> [!question]- CHQ5. A draft in cm of water meets a density difference in kg/m³. What first?
> Multiply by 10 to get kg/m².

> [!question]- CHQ6. Why use the actual velocity for the diameter?
> The draft left after the resistances is what pushes the gas; the theoretical velocity is never reached.

> [!question]- CHQ7. Why does a brick chimney (k = 2.7) yield more available draft per 30 m than a steel stack (k = 2.4)?
> Thick brick masonry insulates the rising flue gas better than thin steel plate, so the gas cools less and retains more buoyancy.

> [!question]- CHQ8. Why is the thermal efficiency of a natural-draft chimney typically under 0.2 %?
> A natural chimney must reject large amounts of sensible heat in hot flue gas just to create a few hundred pascals of buoyancy work.
