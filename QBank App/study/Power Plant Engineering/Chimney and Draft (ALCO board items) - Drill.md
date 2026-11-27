---
type: drill-set
generated: drill_to_md
drill: ppe-chimney-alco
area: Power and Industrial Plant Engineering
subject: Power Plant Engineering
semester: 4th Year - 1st Semester
topic: "ALCO Chimney 3 to 9"
companion: "[[P4C.6 Draft Systems and Chimneys]]"
board-subject: PIPE
tags:
  - drill
---
# Chimney and Draft (ALCO board items) - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[P4C.6 Draft Systems and Chimneys]].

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
